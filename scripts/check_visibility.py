#!/usr/bin/env python3
"""
==============================================================================
FILE: scripts/check_visibility.py
==============================================================================

PURPOSE:
Repeatable production visibility and technical Search Engine Optimisation
(SEO) audit script for https://heathandcity.com/. Checks live Hypertext
Transfer Protocol (HTTP) 200 status across every sitemap Uniform Resource
Locator (URL) plus trust/verification assets, validates key HTML head tags,
and optionally pushes every live sitemap URL to IndexNow.

WHAT THIS FILE IS NOT FOR:
- Does not modify repository files or local HTML pages.
- Does not require any third-party package outside the Python standard
  library.

INVARIANTS:
1. Exits with status code 0 only when every audited URL returns HTTP 200,
   every audited HTML page passes title/description/canonical/social-card
   checks, and (when requested) IndexNow returns HTTP 200 or 202.
2. Uses the public 32-hex IndexNow ownership marker file published at the
   repository root; stores zero private credentials.
==============================================================================
"""

import argparse
import html
import json
from pathlib import Path
import re
import sys
from typing import List, Tuple
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET

# Canonical production host audited by default.
# Consumed by: main(), audit_urls(), and submit_indexnow().
SITE_HOST = "heathandcity.com"

# Live sitemap URL fetched when --local is not specified.
SITEMAP_URL = f"https://{SITE_HOST}/sitemap.xml"

# Public 32-hex IndexNow verification token matching the root marker file.
INDEXNOW_KEY = "099ce88111df4007af01d6c22031d0aa"

# Extra non-sitemap trust, social, and verification assets checked live.
EXTRA_ASSETS = [
    f"https://{SITE_HOST}/.well-known/security.txt",
    f"https://{SITE_HOST}/img/og-card.png",
    f"https://{SITE_HOST}/img/hero-workstation.webp",
    f"https://{SITE_HOST}/google4314506949118db6.html",
    f"https://{SITE_HOST}/{INDEXNOW_KEY}.txt",
]

# Repository root used when --local reads sitemap.xml from disk.
REPO_ROOT = Path(__file__).resolve().parent.parent

# Request timeout in seconds for each HTTP probe and IndexNow POST.
REQUEST_TIMEOUT_SECONDS = 15


def load_sitemap_urls(use_local: bool) -> List[str]:
    """
    Parse every <loc> entry from either local or live sitemap.xml.

    Args:
        use_local: Read REPO_ROOT/sitemap.xml when True, else fetch live URL.

    Returns:
        Ordered list of absolute URLs declared inside sitemap.xml.

    Raises:
        RuntimeError: When sitemap.xml cannot be retrieved or parsed.
    """
    # 1. Read sitemap XML bytes from disk or production HTTPS.
    if use_local:
        xml_bytes = (REPO_ROOT / "sitemap.xml").read_bytes()
    else:
        req = urllib.request.Request(
            SITEMAP_URL,
            headers={"User-Agent": "HeathAndCityVisibilityCheck/1.0"},
        )
        with urllib.request.urlopen(
            req, timeout=REQUEST_TIMEOUT_SECONDS
        ) as resp:
            if resp.status != 200:
                raise RuntimeError(f"sitemap.xml returned HTTP {resp.status}")
            xml_bytes = resp.read()

    # 2. Extract every <loc> element under the standard sitemap namespace.
    root = ET.fromstring(xml_bytes)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = [el.text.strip() for el in root.findall(".//sm:loc", ns) if el.text]
    if not urls:
        raise RuntimeError("No <loc> URLs found in sitemap.xml")
    return urls


def inspect_head_tags(url: str, body: str) -> List[str]:
    """
    Validate key Search Engine Optimisation (SEO) and social meta tags inside
    a fetched HTML document.

    Args:
        url: Absolute URL being audited (used in diagnostic messages).
        body: Decoded UTF-8 HTML document text.

    Returns:
        List of error strings (empty when all checks pass).
    """
    issues: List[str] = []

    # 1. Check decoded <title> length stays within 25..68 characters.
    t_match = re.search(r"<title>(.*?)</title>", body, re.S | re.I)
    if not t_match:
        issues.append(f"{url}: missing <title>")
    else:
        title = re.sub(r"\s+", " ", html.unescape(t_match.group(1))).strip()
        if not (25 <= len(title) <= 68):
            issues.append(
                f"{url}: title length {len(title)} outside 25..68 chars"
            )

    # 2. Check decoded meta description stays within 50..160 characters.
    d_match = re.search(
        r'<meta\s+name="description"\s+content="([^"]*)"', body, re.I
    )
    if not d_match:
        issues.append(f"{url}: missing meta description")
    else:
        desc = html.unescape(d_match.group(1))
        if not (50 <= len(desc) <= 160):
            issues.append(
                f"{url}: meta description length {len(desc)} outside 50..160"
            )

    # 3. Check canonical link and Open Graph social preview card.
    if 'rel="canonical"' not in body:
        issues.append(f"{url}: missing canonical link")
    if "og-card.png" not in body:
        issues.append(f"{url}: missing og-card.png social preview")

    return issues


def audit_urls(urls: List[str]) -> Tuple[int, List[str]]:
    """
    Fetch every URL in sequence, asserting HTTP 200 and validating HTML head
    tags on text/html responses.

    Args:
        urls: Full list of sitemap URLs plus extra trust/asset URLs.

    Returns:
        Tuple of (ok_count, error_messages).
    """
    ok_count = 0
    errors: List[str] = []

    # 1. Request each URL using GET so HTML head tags can be audited cleanly.
    for url in urls:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "HeathAndCityVisibilityCheck/1.0"},
        )
        try:
            with urllib.request.urlopen(
                req, timeout=REQUEST_TIMEOUT_SECONDS
            ) as resp:
                status = resp.status
                ctype = resp.headers.get("Content-Type", "").lower()
                if status != 200:
                    errors.append(f"{url}: HTTP {status}")
                    continue
                ok_count += 1
                if "text/html" in ctype and not url.endswith(
                    "google4314506949118db6.html"
                ):
                    text = resp.read().decode("utf-8", errors="replace")
                    errors.extend(inspect_head_tags(url, text))
        except urllib.error.HTTPError as exc:
            errors.append(f"{url}: HTTP {exc.code}")
        except Exception as exc:
            errors.append(f"{url}: error {exc}")

    return ok_count, errors


def submit_indexnow(urls: List[str]) -> int:
    """
    Submit every sitemap URL to IndexNow so Bing, Copilot, and participating
    search indexes refresh changed pages promptly.

    Args:
        urls: Absolute URLs on SITE_HOST drawn from sitemap.xml.

    Returns:
        HTTP status code returned by api.indexnow.org (200 or 202 expected).
    """
    # 1. Construct the standard IndexNow JSON payload.
    payload = json.dumps(
        {
            "host": SITE_HOST,
            "key": INDEXNOW_KEY,
            "keyLocation": f"https://{SITE_HOST}/{INDEXNOW_KEY}.txt",
            "urlList": urls,
        }
    ).encode("utf-8")

    # 2. Dispatch POST request to api.indexnow.org.
    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow",
        data=payload,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=REQUEST_TIMEOUT_SECONDS) as resp:
        return resp.status


def main() -> int:
    """
    Parse command-line flags, run the visibility audit, and optionally notify
    IndexNow.

    Returns:
        0 if every check passes, or 1 if any URL or tag check fails.
    """
    parser = argparse.ArgumentParser(
        description="Audit live SEO, HTTP 200 status, and optional IndexNow."
    )
    parser.add_argument(
        "--local",
        action="store_true",
        help="Read URL list from local sitemap.xml instead of live HTTPS.",
    )
    parser.add_argument(
        "--submit-indexnow",
        action="store_true",
        help="POST all sitemap URLs to api.indexnow.org after auditing.",
    )
    args = parser.parse_args()

    # 1. Load sitemap URLs and append extra trust/asset checks.
    sitemap_urls = load_sitemap_urls(use_local=args.local)
    all_targets = sitemap_urls + EXTRA_ASSETS

    # 2. Audit HTTP 200 availability and HTML metadata across live pages.
    ok_count, errors = audit_urls(all_targets)
    print(f"HTTP 200: {ok_count}/{len(all_targets)}")

    # 3. Abort before IndexNow notification if any live URL or tag failed.
    if errors:
        print("VISIBILITY AUDIT FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    # 4. Optionally notify IndexNow once every live page is confirmed healthy.
    if args.submit_indexnow:
        code = submit_indexnow(sitemap_urls)
        print(f"INDEXNOW_STATUS={code} SUBMITTED={len(sitemap_urls)}")
        if code not in (200, 202):
            return 1

    print("VISIBILITY AUDIT PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
