#!/usr/bin/env python3
"""
==============================================================================
FILE: scripts/verify_site.py
==============================================================================

PURPOSE:
Automated quality, architecture, and policy verification script for the
Hampstead and North West (NW) London consulting showcase website.

WHAT THIS FILE IS NOT FOR:
- Does not modify or format source files in place.
- Does not require external third-party Python packages outside the standard
  library.

INVARIANTS:
1. Exits with status code 0 only when all structural, hosting, content, and
   80-column documentation checks pass.
2. Exits with status code 1 and prints a diagnostic report if any check fails.
==============================================================================
"""

import html
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from typing import List, Set, Tuple

# Maximum line width allowed for Markdown documentation and code comments per
# the golden master's policy 6.
# Value: 80 characters. Consumed by: check_line_lengths().
MAX_DOC_COLUMNS = 80

# Root directory of the repository checkout.
# Consumed by: main() and all verification helpers.
REPO_ROOT = Path(__file__).resolve().parent.parent


class ShowcaseHTMLValidator(HTMLParser):
    """
    Lightweight HTML parser that records element identifiers in index.html.

    Attributes:
        element_ids (Set[str]): Set of all id="..." values encountered.
    """

    def __init__(self) -> None:
        """Initialise the HTML validator state."""
        super().__init__()
        self.element_ids: Set[str] = set()

    def handle_starttag(
        self, tag: str, attrs: List[Tuple[str, str | None]]
    ) -> None:
        """
        Inspect each opening HTML tag and record its id attribute.

        Args:
            tag: Lowercase HTML tag name.
            attrs: List of (attribute_name, attribute_value) pairs.
        """
        attr_map = dict(attrs)
        el_id = attr_map.get("id")
        if el_id:
            self.element_ids.add(el_id)


def check_required_files() -> List[str]:
    """
    Verify that all required static website and documentation files exist.

    Returns:
        List of error messages (empty if all files exist).
    """
    errors: List[str] = []
    required_paths = [
        "index.html",
        "css/styles.css",
        "js/config.js",
        "js/app.js",
        "package.json",
        "docs/ARCHITECTURE.md",
        "docs/HERO_VIDEO_PIPELINE.md",
        "README.md",
        "robots.txt",
        "sitemap.xml",
        "llms.txt",
        "img/neville-bryce.jpg",
        "features/index.html",
        "features/features.css",
        "features/features.js",
        "css/subpages.css",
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
        "tools/tools.css",
        "tools/local-ai-cost-calculator/index.html",
        "tools/local-ai-cost-calculator/calculator.js",
        "tools/hardware-matcher/index.html",
        "tools/hardware-matcher/matcher.js",
        "tools/uk-ai-privacy-check/index.html",
        "tools/uk-ai-privacy-check/privacy-check.js",
        "tools/uk-practice-ai-glossary/index.html",
        "tools/uk-practice-ai-glossary/glossary.js",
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
        "img/hero-workstation.webp",
        "img/hero-office-desktop.mp4",
        "img/hero-office-mobile.mp4",
        "img/hero-office-poster-desktop.webp",
        "img/hero-office-poster-mobile.webp",
        "img/hero-canary-wharf-desktop.mp4",
        "img/hero-canary-wharf-mobile.mp4",
        "img/hero-canary-wharf-poster-desktop.webp",
        "img/hero-canary-wharf-poster-mobile.webp",
        "img/hero-hampstead-garden-desktop.mp4",
        "img/hero-hampstead-garden-mobile.mp4",
        "img/hero-hampstead-garden-poster-desktop.webp",
        "img/hero-hampstead-garden-poster-mobile.webp",
        "img/hero-mayfair-evening-desktop.mp4",
        "img/hero-mayfair-evening-mobile.mp4",
        "img/hero-mayfair-evening-poster-desktop.webp",
        "img/hero-mayfair-evening-poster-mobile.webp",
        "img/hero-harley-street-desktop.mp4",
        "img/hero-harley-street-mobile.mp4",
        "img/hero-harley-street-poster-desktop.webp",
        "img/hero-harley-street-poster-mobile.webp",
        "demo/demos-data.js",
        "demo/demos-suite.css",
        "demo/demos-suite.js",
        "scripts/build_hero_demo.py",
        "scripts/hero_scenes.py",
        "img/og-card.png",
        "feed.xml",
        ".well-known/security.txt",
        "scripts/build_glossary_page.py",
        "scripts/build_og_card.py",
        "scripts/submit_indexnow.py",
        "scripts/check_visibility.py",
        "google4314506949118db6.html",
        "docs/OFFSITE_VISIBILITY_PLAYBOOK.md",
        "docs/OUTREACH_AND_DIRECTORY_PACK.md",
        "scripts/verify_responsive.py",
    ]
    # 1. Iterate through each required relative path and check existence.
    for rel_path in required_paths:
        full_path = REPO_ROOT / rel_path
        if not full_path.is_file():
            errors.append(f"Missing required file: {rel_path}")
        elif full_path.stat().st_size == 0:
            errors.append(f"Required file is empty: {rel_path}")
    return errors


def check_html_structure() -> List[str]:
    """
    Parse index.html and confirm all mandatory section identifiers, interactive
    controls, and strategy content markers are present.

    Returns:
        List of error messages (empty if valid).
    """
    errors: List[str] = []
    html_path = REPO_ROOT / "index.html"
    if not html_path.is_file():
        return ["index.html not found"]

    # 1. Read and parse index.html.
    content = html_path.read_text(encoding="utf-8")
    validator = ShowcaseHTMLValidator()
    validator.feed(content)

    # 2. Check mandatory section and control IDs.
    required_ids = {
        "about",
        "daily-screen",
        "pricing",
        "contact",
        "audit-enquiry-form",
    }
    missing_ids = required_ids - validator.element_ids
    for mid in sorted(missing_ids):
        errors.append(f"Missing required HTML element id='{mid}'")

    # 3. Verify strategy coverage across verticals and pricing in HTML + config.
    config_text = (REPO_ROOT / "js/config.js").read_text(encoding="utf-8")
    combined_text = content + "\n" + config_text
    required_phrases = [
        "NW3",
        "NW6",
        "NW8",
        "NW11",
        "N6",
        "Two-Tower",
        "itoldyouso.tech",
        "£5,000",
        "£10,000",
        "features/",
        "Outlook",
    ]
    for phrase in required_phrases:
        if phrase not in combined_text:
            errors.append(f"Missing strategy phrase: '{phrase}'")

    return errors


def _plain_text(markup: str) -> str:
    """
    Reduce HTML or JSON text to comparable plain text.

    Args:
        markup: Raw text that may contain HTML entities and tags.

    Returns:
        The text with tags removed, entities decoded and runs of white space
        collapsed to single spaces.
    """
    # 1. Drop tags, 2. decode entities such as &amp;, 3. collapse spacing.
    no_tags = re.sub(r"<[^>]+>", " ", markup)
    return re.sub(r"\s+", " ", html.unescape(no_tags)).strip()


def check_discoverability() -> List[str]:
    """
    Check the signals that let search engines and AI assistants find, read
    and cite the page: crawler files, canonical and Open Graph tags,
    structured data, and content that exists without JavaScript.

    Returns:
        List of error messages (empty if every signal is present).
    """
    errors: List[str] = []
    raw = (REPO_ROOT / "index.html").read_text(encoding="utf-8")
    page_text = _plain_text(raw)

    # 1. robots.txt must allow crawling and point at the sitemap.
    robots = (REPO_ROOT / "robots.txt").read_text(encoding="utf-8")
    if "Sitemap: https://heathandcity.com/sitemap.xml" not in robots:
        errors.append("robots.txt must link to the sitemap")
    if re.search(r"(?im)^\s*Disallow:\s*/\s*$", robots):
        errors.append("robots.txt must not block the whole site")

    # 2. Canonical link and Open Graph title must be in the head.
    if 'rel="canonical"' not in raw:
        errors.append("index.html is missing a canonical link")
    if 'property="og:title"' not in raw:
        errors.append("index.html is missing Open Graph tags")

    # 3. JSON-LD must parse, and name the business and the FAQ.
    blocks = re.findall(
        r'<script type="application/ld\+json">(.*?)</script>', raw, re.S
    )
    if len(blocks) != 1:
        return errors + ["index.html needs exactly one JSON-LD block"]
    try:
        graph = json.loads(blocks[0]).get("@graph", [])
    except ValueError as exc:
        return errors + [f"JSON-LD is invalid JSON: {exc}"]
    kinds = {node.get("@type") for node in graph}
    for needed in ("ProfessionalService", "FAQPage", "Person"):
        if needed not in kinds:
            errors.append(f"JSON-LD is missing a {needed} entry")

    # 4. Every FAQ question and answer in the JSON-LD must be visible text.
    for node in graph:
        if node.get("@type") != "FAQPage":
            continue
        for question in node.get("mainEntity", []):
            answer = question["acceptedAnswer"]["text"]
            for text in (question["name"], answer):
                if text not in page_text:
                    errors.append(f"FAQ text not visible on page: {text[:50]}")

    # 5. Content filled by JavaScript must also exist in the raw HTML, so
    #    crawlers that do not run scripts can read it.
    config = (REPO_ROOT / "js/config.js").read_text(encoding="utf-8")
    keys = r"(?:price|role|title)"
    wanted = re.findall(rf'^\s+{keys}:\s*"([^"]+)"', config, re.M)
    wanted += re.findall(r'^\s+"([^"]+\(N[W0-9]+\))",?$', config, re.M)
    for value in wanted:
        if value not in page_text:
            errors.append(f"Config text missing from raw HTML: {value}")

    # 6. Validate JSON-LD parses cleanly and matches visible FAQ text on the
    #    guide and London vertical landing pages.
    subpages = [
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
        "tools/hardware-matcher/index.html",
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
    for rel_path in subpages:
        sub_raw = (REPO_ROOT / rel_path).read_text(encoding="utf-8")
        sub_text = _plain_text(sub_raw)
        sub_blocks = re.findall(
            r'<script type="application/ld\+json">(.*?)</script>',
            sub_raw,
            re.S,
        )
        if len(sub_blocks) != 1:
            errors.append(f"{rel_path} needs exactly one JSON-LD block")
            continue
        try:
            sub_graph = json.loads(sub_blocks[0]).get("@graph", [])
        except ValueError as exc:
            errors.append(f"{rel_path} has invalid JSON-LD: {exc}")
            continue
        for node in sub_graph:
            if node.get("@type") != "FAQPage":
                continue
            for question in node.get("mainEntity", []):
                answer = question["acceptedAnswer"]["text"]
                for text in (question["name"], answer):
                    if text not in sub_text:
                        errors.append(
                            f"{rel_path} FAQ text not visible: {text[:45]}"
                        )

    # 7. Check meta descriptions (50..160 chars), unique <title> tags
    #    (25..68 chars), OG card, Twitter Card, RSS auto-discovery, and
    #    BreadcrumbList JSON-LD across every public HTML page.
    meta_pages = ["index.html", "features/index.html", "demo/index.html",
                  "privacy-policy/index.html"] + subpages
    meta_re = re.compile(
        r'<meta\s+name="description"\s+content="([^"]*)"', re.I
    )
    title_re = re.compile(r"<title>(.*?)</title>", re.S | re.I)
    seen_titles = {}
    for rel_path in meta_pages:
        page_raw = (REPO_ROOT / rel_path).read_text(encoding="utf-8")
        match = meta_re.search(page_raw)
        if not match:
            errors.append(f"{rel_path} is missing meta description")
        else:
            desc = html.unescape(match.group(1))
            if not (50 <= len(desc) <= 160):
                errors.append(
                    f"{rel_path} meta description length {len(desc)} "
                    f"outside 50..160 chars"
                )
        tmatch = title_re.search(page_raw)
        if not tmatch:
            errors.append(f"{rel_path} is missing <title>")
        else:
            title_text = re.sub(
                r"\s+", " ", html.unescape(tmatch.group(1))
            ).strip()
            if not (25 <= len(title_text) <= 68):
                errors.append(
                    f"{rel_path} title length {len(title_text)} "
                    f"outside 25..68 chars"
                )
            if title_text in seen_titles:
                errors.append(
                    f"{rel_path} duplicates title from "
                    f"{seen_titles[title_text]}"
                )
            seen_titles[title_text] = rel_path
        if "og-card.png" not in page_raw:
            errors.append(f"{rel_path} is missing og-card.png social image")
        if 'name="twitter:card"' not in page_raw:
            errors.append(f"{rel_path} is missing twitter:card meta tag")
        if "application/rss+xml" not in page_raw:
            errors.append(f"{rel_path} is missing RSS auto-discovery link")
        if rel_path != "index.html":
            blocks = re.findall(
                r'<script type="application/ld\+json">(.*?)</script>',
                page_raw,
                re.S,
            )
            if len(blocks) != 1:
                errors.append(
                    f"{rel_path} needs 1 JSON-LD block for BreadcrumbList"
                )
            else:
                try:
                    pgraph = json.loads(blocks[0]).get("@graph", [])
                    if not any(
                        n.get("@type") == "BreadcrumbList" for n in pgraph
                    ):
                        errors.append(
                            f"{rel_path} is missing BreadcrumbList JSON-LD"
                        )
                except ValueError as exc:
                    errors.append(f"{rel_path} invalid JSON-LD: {exc}")

    return errors


def check_british_english() -> List[str]:
    """
    Verify that all customer-facing text strictly adheres to British
    Professional English spelling conventions per AGENTS.local.md
    policy 1.

    Returns:
        List of error messages describing any American spellings detected.
    """
    errors: List[str] = []
    # List of common American spellings that must not appear in customer copy.
    american_words = [
        "behavior",
        "behaviors",
        "customize",
        "customized",
        "customizing",
        "organize",
        "organized",
        "organizing",
        "prioritize",
        "prioritized",
        "prioritizing",
        "summarize",
        "summarized",
        "summarizing",
        "analyze",
        "analyzed",
        "analyzing",
        "rigor",
        "catalog",
    ]

    html_pages = [
        "index.html",
        "features/index.html",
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
        "tools/hardware-matcher/index.html",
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
    for html_rel in html_pages:
        raw = (REPO_ROOT / html_rel).read_text(encoding="utf-8")
        page_text = _plain_text(raw).lower()
        for word in american_words:
            if re.search(rf"\b{word}\b", page_text):
                errors.append(
                    f"American English spelling '{word}' detected in "
                    f"{html_rel}; use British English spelling instead."
                )

    return errors


def check_hosting_constraints() -> List[str]:
    """
    Verify that the JavaScript modules avoid SharedArrayBuffer and that the
    package manifest is valid, so the site stays deployable on static hosts.

    Returns:
        List of error messages (empty if valid).
    """
    errors: List[str] = []

    # 1. Confirm .nojekyll exists so GitHub Pages serves .well-known/.
    if not (REPO_ROOT / ".nojekyll").is_file():
        errors.append("Missing .nojekyll (needed for .well-known/security.txt)")

    # 2. Ensure SharedArrayBuffer is never instantiated in code.
    for js_rel in ["js/config.js", "js/app.js"]:
        js_lines = (REPO_ROOT / js_rel).read_text(encoding="utf-8").splitlines()
        for lineno, line in enumerate(js_lines, start=1):
            stripped = line.strip()
            if stripped.startswith("//") or stripped.startswith("*"):
                continue
            if "SharedArrayBuffer" in stripped:
                errors.append(
                    f"{js_rel}:{lineno} uses forbidden SharedArrayBuffer"
                )

    # 3. Validate package.json is valid JSON.
    try:
        json.loads((REPO_ROOT / "package.json").read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"package.json is invalid JSON: {exc}")

    return errors


def check_line_lengths() -> List[str]:
    """
    Verify that documentation files and code comment lines wrap at or below
    MAX_DOC_COLUMNS (80 characters), exempting standalone unbreakable links.

    Returns:
        List of error messages (empty if all lines comply).
    """
    errors: List[str] = []

    # 1. Check Markdown documentation files crafted for this project.
    md_files = ["docs/ARCHITECTURE.md", "docs/HERO_VIDEO_PIPELINE.md", "README.md"]
    if (REPO_ROOT / "STATUS.md").is_file():
        md_files.append("STATUS.md")
    if (REPO_ROOT / "docs/OFFSITE_VISIBILITY_PLAYBOOK.md").is_file():
        md_files.append("docs/OFFSITE_VISIBILITY_PLAYBOOK.md")
    if (REPO_ROOT / "docs/OUTREACH_AND_DIRECTORY_PACK.md").is_file():
        md_files.append("docs/OUTREACH_AND_DIRECTORY_PACK.md")

    for rel_path in md_files:
        lines = (REPO_ROOT / rel_path).read_text(encoding="utf-8").splitlines()
        for lineno, line in enumerate(lines, start=1):
            if len(line) > MAX_DOC_COLUMNS and "http" not in line:
                errors.append(
                    f"{rel_path}:{lineno} exceeds {MAX_DOC_COLUMNS} cols "
                    f"({len(line)} chars)"
                )

    # 2. Check comment lines in JavaScript, CSS, and Python files.
    code_files = [
        "js/config.js",
        "js/app.js",
        "css/styles.css",
        "css/subpages.css",
        "features/features.css",
        "features/features.js",
        "tools/tools.css",
        "tools/local-ai-cost-calculator/calculator.js",
        "tools/hardware-matcher/matcher.js",
        "tools/uk-ai-privacy-check/privacy-check.js",
        "tools/uk-practice-ai-glossary/glossary.js",
        "scripts/build_glossary_page.py",
        "scripts/build_og_card.py",
        "scripts/submit_indexnow.py",
        "scripts/check_visibility.py",
        "scripts/verify_site.py",
        "scripts/verify_responsive.py",
        "scripts/verify_legal_compliance.py",
        "demo/demos-data.js",
        "demo/demos-suite.css",
        "demo/demos-suite.js",
        "scripts/build_hero_demo.py",
        "scripts/hero_scenes.py",
    ]
    for rel_path in code_files:
        lines = (REPO_ROOT / rel_path).read_text(encoding="utf-8").splitlines()
        for lineno, line in enumerate(lines, start=1):
            stripped = line.strip()
            is_comment = (
                stripped.startswith("//")
                or stripped.startswith("/*")
                or stripped.startswith("*")
                or stripped.startswith("#")
            )
            if is_comment and len(line) > MAX_DOC_COLUMNS:
                if "http://" not in line and "https://" not in line:
                    errors.append(
                        f"{rel_path}:{lineno} comment exceeds "
                        f"{MAX_DOC_COLUMNS} cols ({len(line)} chars)"
                    )

    return errors


def main() -> int:
    """
    Execute all verification steps and report the outcome.

    Returns:
        0 if all checks pass, or 1 if any check fails.
    """
    all_errors: List[str] = []
    # 1. Run file existence checks.
    all_errors.extend(check_required_files())
    # 2. Run HTML and strategy coverage checks.
    all_errors.extend(check_html_structure())
    # 3. Run static hosting constraint checks.
    all_errors.extend(check_hosting_constraints())
    # 4. Run 80-column documentation and comment checks.
    all_errors.extend(check_line_lengths())
    # 5. Run search and AI-assistant discoverability checks.
    all_errors.extend(check_discoverability())
    # 6. Run British Professional English spelling compliance checks.
    all_errors.extend(check_british_english())

    if all_errors:
        print("VERIFICATION FAILED:")
        for err in all_errors:
            print(f"  - {err}")
        return 1

    print("ALL VERIFICATION CHECKS PASSED (files, HTML, hosting, 80-col, "
          "discoverability, British English).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
