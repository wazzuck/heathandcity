#!/usr/bin/env python3
"""
==============================================================================
FILE: scripts/verify_responsive.py
==============================================================================

PURPOSE:
Automated static link integrity, viewport metadata, and desktop/mobile
horizontal-overflow verification suite for heathandcity.com. Uses the Python
standard library and optionally prefers Playwright Chromium when installed,
falling back to a raw Chrome DevTools Protocol (CDP) socket over headless
Chrome.

WHAT THIS FILE IS NOT FOR:
- Does not modify website files or connect to external internet hosts.
- Does not require third-party pip packages (Playwright is optional).

INVARIANTS:
1. Exits 0 only when all pages return HTTP 200, carry responsive viewport
   metadata, have zero broken local links/assets, and pass 1280px/360px
   horizontal overflow checks when Chrome is available.
2. Every comment wraps at or below 80 columns in British English.
==============================================================================
"""

import base64
import functools
import hashlib
import http.server
import json
import os
from pathlib import Path
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time
from typing import List, Optional, Tuple
import urllib.parse
import urllib.request

REPO_ROOT = Path(__file__).resolve().parent.parent

# Canonical list of static HTML pages audited by this suite.
HTML_PAGES = [
    "index.html",
    "features/index.html",
    "demo/index.html",
    "local-ai-london-guide/index.html",
    "barristers-chambers-london/index.html",
    "insurance-brokers-city-london/index.html",
    "medical-consultants-harley-street/index.html",
    "family-offices-london/index.html",
    "accountants-tax-advisers-london/index.html",
    "estate-agents-prime-london/index.html",
    "stockbrokers-wealth-managers-london/index.html",
    "it-support-msp-london/index.html",
    "authors-composers-creative-london/index.html",
    "art-galleries-dealers-london/index.html",
    "insights/index.html",
    "insights/legal-professional-privilege-cloud-ai-uk/index.html",
    "insights/air-gapped-workstation-architecture-london/index.html",
    "insights/stopping-bank-change-fraud-local-email-guardrails/index.html",
    "insights/microsoft-copilot-vs-local-ai-uk/index.html",
    "insights/chatgpt-enterprise-vs-local-ai-uk/index.html",
    "insights/harvey-ai-alternatives-small-uk-chambers/index.html",
    "tools/index.html",
    "tools/local-ai-cost-calculator/index.html",
    "tools/uk-ai-privacy-check/index.html",
    "tools/uk-practice-ai-glossary/index.html",
    "locations/index.html",
    "locations/hampstead-nw3/index.html",
    "locations/city-of-london-ec2-ec3/index.html",
    "locations/harley-street-marylebone-w1/index.html",
    "locations/mayfair-st-johns-wood/index.html",
    "insights/ai-data-processing-checklist-uk-boards/index.html",
    "insights/uk-local-ai-hardware-benchmarks-2026/index.html",
    "insights/local-ai-vs-azure-openai-aws-bedrock-uk/index.html",
    "locations/temple-lincolns-inn-wc2/index.html",
    "insights/uk-gdpr-dpia-local-ai-guide/index.html",
]

# Representative routes checked in headless Chrome at 1280px and 360px.
CHROME_ROUTES = [
    "/",
    "/features/",
    "/demo/",
    "/local-ai-london-guide/",
    "/insights/",
    "/barristers-chambers-london/",
    "/accountants-tax-advisers-london/",
    "/insights/legal-professional-privilege-cloud-ai-uk/",
    "/insights/microsoft-copilot-vs-local-ai-uk/",
    "/tools/",
    "/tools/local-ai-cost-calculator/",
    "/tools/uk-ai-privacy-check/",
    "/tools/uk-practice-ai-glossary/",
    "/locations/",
    "/locations/hampstead-nw3/",
    "/insights/ai-data-processing-checklist-uk-boards/",
    "/insights/uk-local-ai-hardware-benchmarks-2026/",
    "/insights/local-ai-vs-azure-openai-aws-bedrock-uk/",
    "/locations/temple-lincolns-inn-wc2/",
    "/insights/uk-gdpr-dpia-local-ai-guide/",
]

# Viewports inspected for horizontal overflow (width, height).
VIEWPORTS = [(1280, 800), (360, 800)]


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    """HTTP handler that suppresses per-request access logs."""

    def log_message(self, format: str, *args) -> None:
        """Silence default stderr request logging."""


def _find_free_port() -> int:
    """Return an ephemeral TCP port bound on loopback."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def _page_url(rel_path: str) -> str:
    """Map a relative HTML path to its clean directory route."""
    if rel_path == "index.html":
        return "/"
    if rel_path.endswith("/index.html"):
        return "/" + rel_path[: -len("index.html")]
    return "/" + rel_path


def _check_static_and_links(base_url: str) -> List[str]:
    """Verify HTTP 200, viewport meta, and local relative href/src targets."""
    errors: List[str] = []
    attr_re = re.compile(r'\b(?:href|src)="([^"]+)"')

    for rel_path in HTML_PAGES:
        route = _page_url(rel_path)
        full_url = base_url + route
        try:
            with urllib.request.urlopen(full_url, timeout=10) as resp:
                if resp.status != 200:
                    errors.append(f"{route} returned HTTP {resp.status}")
                    continue
                body = resp.read().decode("utf-8", errors="replace")
        except Exception as exc:
            errors.append(f"{route} failed to load: {exc}")
            continue

        # 1. Confirm responsive viewport metadata is declared.
        if 'name="viewport"' not in body:
            errors.append(f"{rel_path} is missing viewport meta tag")

        # 2. Check every local relative href/src resolves on disk.
        for raw_target in attr_re.findall(body):
            target = raw_target.split("#", 1)[0].split("?", 1)[0].strip()
            if not target:
                continue
            if target.startswith(("http://", "https://", "mailto:", "tel:", "data:")):
                continue
            if target.startswith("/"):
                resolved = REPO_ROOT / target.lstrip("/")
            else:
                resolved = (REPO_ROOT / rel_path).parent / target
            resolved = resolved.resolve()
            if not resolved.exists():
                errors.append(f"{rel_path} broken local target: {raw_target}")

    return errors


def _cdp_ws_send_recv(
    sock: socket.socket, payload: dict, msg_id: int
) -> dict:
    """Send one JSON-RPC message over a plain RFC 6455 client socket."""
    raw = json.dumps(payload).encode("utf-8")
    mask = os.urandom(4)
    header = bytearray([0x81])
    length = len(raw)
    if length < 126:
        header.append(0x80 | length)
    elif length < 65536:
        header.append(0x80 | 126)
        header.extend(struct.pack("!H", length))
    else:
        header.append(0x80 | 127)
        header.extend(struct.pack("!Q", length))
    header.extend(mask)
    masked = bytes(b ^ mask[i % 4] for i, b in enumerate(raw))
    sock.sendall(bytes(header) + masked)

    def read_exact(n: int) -> bytes:
        buf = bytearray()
        while len(buf) < n:
            chunk = sock.recv(n - len(buf))
            if not chunk:
                raise ConnectionError("CDP WebSocket closed")
            buf.extend(chunk)
        return bytes(buf)

    while True:
        b1, b2 = read_exact(2)
        frame_len = b2 & 0x7F
        if frame_len == 126:
            frame_len = struct.unpack("!H", read_exact(2))[0]
        elif frame_len == 127:
            frame_len = struct.unpack("!Q", read_exact(8))[0]
        frame_data = read_exact(frame_len)
        if (b1 & 0x0F) != 0x1:
            continue
        msg = json.loads(frame_data.decode("utf-8"))
        if msg.get("id") == msg_id:
            return msg


def _open_cdp_socket(ws_url: str) -> socket.socket:
    """Connect to Chrome's local CDP WebSocket endpoint via stdlib socket."""
    parsed = urllib.parse.urlparse(ws_url)
    host = parsed.hostname or "127.0.0.1"
    port = parsed.port or 9222
    path = parsed.path
    key = base64.b64encode(os.urandom(16)).decode("ascii")
    sock = socket.create_connection((host, port), timeout=10)
    req = (
        f"GET {path} HTTP/1.1\r\n"
        f"Host: {host}:{port}\r\n"
        "Upgrade: websocket\r\n"
        "Connection: Upgrade\r\n"
        f"Sec-WebSocket-Key: {key}\r\n"
        "Sec-WebSocket-Version: 13\r\n\r\n"
    )
    sock.sendall(req.encode("ascii"))
    resp = b""
    while b"\r\n\r\n" not in resp:
        chunk = sock.recv(1024)
        if not chunk:
            break
        resp += chunk
    if b"101" not in resp.split(b"\r\n", 1)[0]:
        sock.close()
        raise RuntimeError(f"CDP handshake failed: {resp!r}")
    return sock


def _check_playwright_overflow(base_url: str) -> Optional[List[str]]:
    """Run overflow and header checks via optional Playwright Chromium.

    Returns:
        List of error strings when Playwright is installed, or None when it is
        unavailable so the caller falls back to raw Chrome CDP.
    """
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return None

    errors: List[str] = []
    # Step 1: Launch headless Chromium once and inspect every viewport/route.
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        try:
            for width, height in VIEWPORTS:
                ctx = browser.new_context(
                    viewport={"width": width, "height": height}
                )
                page = ctx.new_page()
                for route in CHROME_ROUTES:
                    page.goto(base_url + route, wait_until="domcontentloaded")
                    page.wait_for_timeout(250)
                    metrics = page.evaluate(
                        """(vw) => {
                          const btns = Array.from(
                            document.querySelectorAll('header a, header button')
                          );
                          const bad = btns.filter((e) => {
                            const r = e.getBoundingClientRect();
                            return r.width > 0 &&
                              (r.left < -1 || r.right > vw + 1);
                          }).map((e) => ({
                            t: (e.innerText || '').trim().slice(0, 24),
                            l: Math.round(e.getBoundingClientRect().left),
                            r: Math.round(e.getBoundingClientRect().right),
                          }));
                          return {
                            sw: document.documentElement.scrollWidth,
                            iw: window.innerWidth,
                            bad,
                          };
                        }""",
                        width,
                    )
                    sw = int(metrics.get("sw", 0))
                    iw = int(metrics.get("iw", 0))
                    bad = metrics.get("bad", [])
                    # Compare against requested viewport width so mobile
                    # zoom-out cannot mask horizontal overflow.
                    if sw > width + 1 or iw > width + 1:
                        errors.append(
                            f"Horizontal overflow on {route} at "
                            f"{width}x{height}: scrollWidth={sw}, "
                            f"innerWidth={iw}, viewport={width}"
                        )
                    for item in bad:
                        errors.append(
                            f"Header control offscreen on {route} at "
                            f"{width}x{height}: '{item['t']}' "
                            f"(left={item['l']}, right={item['r']})"
                        )
                ctx.close()
        finally:
            browser.close()
    return errors


def _check_chrome_overflow(base_url: str) -> Tuple[List[str], Optional[str]]:
    """Measure scrollWidth <= innerWidth in Playwright or headless Chrome."""
    pw_errors = _check_playwright_overflow(base_url)
    if pw_errors is not None:
        return pw_errors, None

    chrome = (
        shutil.which("google-chrome")
        or shutil.which("chromium")
        or shutil.which("chromium-browser")
    )
    if not chrome:
        return [], "Skipped Chrome overflow check (no Chrome binary found)."

    debug_port = _find_free_port()
    tmp_profile = tempfile.TemporaryDirectory(prefix="hc-chrome-")
    proc = subprocess.Popen(
        [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--disable-dev-shm-usage",
            "--no-sandbox",
            "--remote-allow-origins=*",
            f"--user-data-dir={tmp_profile.name}",
            f"--remote-debugging-port={debug_port}",
            "about:blank",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    errors: List[str] = []
    sock: Optional[socket.socket] = None
    try:
        # 1. Wait briefly for CDP HTTP endpoint to bind.
        target_ws = None
        for _ in range(40):
            try:
                with urllib.request.urlopen(
                    f"http://127.0.0.1:{debug_port}/json/list", timeout=2
                ) as resp:
                    targets = json.loads(resp.read().decode("utf-8"))
                    page = next(
                        (t for t in targets if t.get("type") == "page"), None
                    )
                    if page and page.get("webSocketDebuggerUrl"):
                        target_ws = page["webSocketDebuggerUrl"]
                        break
            except Exception:
                time.sleep(0.15)
        if not target_ws:
            return ["Headless Chrome CDP endpoint did not start."], None

        sock = _open_cdp_socket(target_ws)
        msg_id = 1
        _cdp_ws_send_recv(sock, {"id": msg_id, "method": "Page.enable"}, msg_id)

        # 2. Check each representative route at desktop and phone viewports.
        for width, height in VIEWPORTS:
            msg_id += 1
            _cdp_ws_send_recv(
                sock,
                {
                    "id": msg_id,
                    "method": "Emulation.setDeviceMetricsOverride",
                    "params": {
                        "width": width,
                        "height": height,
                        "deviceScaleFactor": 1,
                        "mobile": width <= 480,
                    },
                },
                msg_id,
            )
            for route in CHROME_ROUTES:
                msg_id += 1
                _cdp_ws_send_recv(
                    sock,
                    {
                        "id": msg_id,
                        "method": "Page.navigate",
                        "params": {"url": base_url + route},
                    },
                    msg_id,
                )
                time.sleep(0.28)
                msg_id += 1
                res = _cdp_ws_send_recv(
                    sock,
                    {
                        "id": msg_id,
                        "method": "Runtime.evaluate",
                        "params": {
                            "expression": (
                                "JSON.stringify((() => {"
                                "const btns = Array.from("
                                "document.querySelectorAll("
                                "'header a, header button'));"
                                "const bad = btns.filter(e => {"
                                "const r = e.getBoundingClientRect();"
                                "return r.width > 0 && "
                                "(r.left < -1 || r.right > "
                                f"{width} + 1);"
                                "}).map(e => ({"
                                "t: (e.innerText || '').trim().slice(0, 24),"
                                "l: Math.round(e.getBoundingClientRect().left),"
                                "r: Math.round(e.getBoundingClientRect().right)"
                                "}));"
                                "return {"
                                "sw: document.documentElement.scrollWidth,"
                                "iw: window.innerWidth, bad};"
                                "})())"
                            ),
                            "returnByValue": True,
                        },
                    },
                    msg_id,
                )
                val_str = (
                    res.get("result", {}).get("result", {}).get("value", "{}")
                )
                metrics = json.loads(val_str)
                sw = int(metrics.get("sw", 0))
                iw = int(metrics.get("iw", 0))
                bad = metrics.get("bad", [])
                # Compare against requested viewport width so mobile zoom-out
                # cannot mask horizontal overflow.
                if sw > width + 1 or iw > width + 1:
                    errors.append(
                        f"Horizontal overflow on {route} at {width}x{height}: "
                        f"scrollWidth={sw}, innerWidth={iw}, viewport={width}"
                    )
                for item in bad:
                    errors.append(
                        f"Header control offscreen on {route} at "
                        f"{width}x{height}: '{item['t']}' "
                        f"(left={item['l']}, right={item['r']})"
                    )
    finally:
        if sock is not None:
            sock.close()
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait(timeout=5)
        # Ignore races if Chrome child processes still release profile files.
        shutil.rmtree(tmp_profile.name, ignore_errors=True)

    return errors, None


def main() -> int:
    """Start ephemeral server, run link and Chrome overflow checks."""
    handler = functools.partial(QuietHandler, directory=str(REPO_ROOT))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    base_url = f"http://127.0.0.1:{port}"
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()

    try:
        errors = _check_static_and_links(base_url)
        overflow_errors, skip_note = _check_chrome_overflow(base_url)
        errors.extend(overflow_errors)
    finally:
        server.shutdown()
        server.server_close()

    if skip_note:
        print(skip_note)
    if errors:
        print("RESPONSIVE CHECK FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(
        f"RESPONSIVE CHECK PASSED ({len(HTML_PAGES)} pages, local links, "
        f"viewport meta, Chrome overflow at 1280px & 360px)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
