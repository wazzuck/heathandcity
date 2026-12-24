#!/usr/bin/env python3
"""
==============================================================================
FILE: scripts/submit_indexnow.py
==============================================================================

PURPOSE:
Submits every URL listed in sitemap.xml directly to the official IndexNow
endpoint (https://api.indexnow.org/indexnow), which notifies Bing, Microsoft
Copilot, DuckDuckGo, Yandex, Seznam, and downstream search indexes used by
Artificial Intelligence (AI) assistants.

INVARIANTS:
1. Uses only the Python standard library.
2. Reads the public 32-hex IndexNow ownership marker file at the repository
   root (not a secret credential; required by IndexNow to be world-readable).
3. Every comment wraps at or below 80 columns in British English.
==============================================================================
"""

import json
from pathlib import Path
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET

REPO_ROOT = Path(__file__).resolve().parent.parent
SITEMAP_PATH = REPO_ROOT / "sitemap.xml"
HOST = "heathandcity.com"
INDEXNOW_ENDPOINT = "https://api.indexnow.org/indexnow"
HEX_KEY_RE = re.compile(r"^[0-9a-f]{32}\.txt$")


def find_indexnow_key() -> tuple[str, str]:
    """Locate the public 32-hex IndexNow verification file at repo root."""
    matches = sorted(
        p for p in REPO_ROOT.iterdir() if p.is_file() and HEX_KEY_RE.match(p.name)
    )
    if not matches:
        raise FileNotFoundError("No 32-hex IndexNow .txt file found at root.")
    key_file = matches[0]
    key = key_file.read_text(encoding="utf-8").strip()
    if key != key_file.stem:
        raise ValueError(f"IndexNow file content does not match {key_file.name}")
    return key, key_file.name


def load_sitemap_urls() -> list[str]:
    """Parse every <loc> URL from sitemap.xml in document order."""
    tree = ET.parse(SITEMAP_PATH)
    root = tree.getroot()
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    return [
        el.text.strip()
        for el in root.findall("sm:url/sm:loc", ns)
        if el.text and el.text.strip()
    ]


def submit_urls(key: str, key_filename: str, urls: list[str]) -> int:
    """POST the URL list to api.indexnow.org and report the HTTP status."""
    payload = {
        "host": HOST,
        "key": key,
        "keyLocation": f"https://{HOST}/{key_filename}",
        "urlList": urls,
    }
    req = urllib.request.Request(
        INDEXNOW_ENDPOINT,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": "HeathAndCity-IndexNow/1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            print(f"INDEXNOW_STATUS={resp.status} SUBMITTED={len(urls)}")
            return 0 if resp.status in (200, 202) else 1
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")[:300]
        print(f"INDEXNOW_ERROR={exc.code} BODY={body}")
        return 1


def main() -> int:
    """Discover key, load sitemap URLs, and submit to IndexNow."""
    key, key_filename = find_indexnow_key()
    urls = load_sitemap_urls()
    if not urls:
        print("No URLs found in sitemap.xml.")
        return 1
    return submit_urls(key, key_filename, urls)


if __name__ == "__main__":
    sys.exit(main())
