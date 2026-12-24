#!/usr/bin/env python3
"""
==============================================================================
FILE: scripts/build_glossary_page.py
==============================================================================

PURPOSE:
Generates tools/uk-practice-ai-glossary/index.html directly from the canonical
250-term UK practice dictionary inside demo/data.js so search engines and
Artificial Intelligence (AI) assistants index every term statically without
executing JavaScript.

WHAT THIS FILE IS NOT FOR:
- Does not modify demo/data.js.
- Does not require third-party Python packages (uses stdlib + node).

INVARIANTS:
1. All generated customer-facing copy uses British Professional English.
2. Emits valid DefinedTermSet and FAQPage Schema.org JSON-LD matching visible
   FAQ text verbatim.
3. Every comment wraps at or below 80 columns.
==============================================================================
"""

from collections import defaultdict
import html
import json
from pathlib import Path
import re
import subprocess
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_JS = REPO_ROOT / "demo" / "data.js"
OUT_HTML = REPO_ROOT / "tools" / "uk-practice-ai-glossary" / "index.html"

# Normalise any stray American spelling inside glossary definitions so the
# static page always passes strict British Professional English checks.
UK_SPELLING_MAP = {
    r"\bbehavior\b": "behaviour",
    r"\bbehaviors\b": "behaviours",
    r"\bcustomize\b": "customise",
    r"\bcustomized\b": "customised",
    r"\bcustomizing\b": "customising",
    r"\borganize\b": "organise",
    r"\borganized\b": "organised",
    r"\borganizing\b": "organising",
    r"\bprioritize\b": "prioritise",
    r"\bprioritized\b": "prioritised",
    r"\bprioritizing\b": "prioritising",
    r"\bsummarize\b": "summarise",
    r"\bsummarized\b": "summarised",
    r"\bsummarizing\b": "summarising",
    r"\banalyze\b": "analyse",
    r"\banalyzed\b": "analysed",
    r"\banalyzing\b": "analysing",
    r"\brigor\b": "rigour",
    r"\bcatalog\b": "catalogue",
}


def to_british(text: str) -> str:
    """Convert common American spellings in a string to British English."""
    out = text
    for pattern, repl in UK_SPELLING_MAP.items():
        out = re.sub(pattern, repl, out, flags=re.I)
    return out


def load_glossary() -> list[dict]:
    """Load DEMO_DATA.glossary from demo/data.js via node."""
    script = (
        "const fs=require('fs'),vm=require('vm');"
        "const src=fs.readFileSync(process.argv[1],'utf8');"
        "const ctx={window:{}};"
        "vm.runInNewContext(src,ctx);"
        "process.stdout.write(JSON.stringify(ctx.window.DEMO_DATA.glossary));"
    )
    res = subprocess.run(
        ["node", "-e", script, str(DATA_JS)],
        check=True,
        capture_output=True,
        text=True,
    )
    return json.loads(res.stdout)


def slugify(value: str) -> str:
    """Create a deterministic HTML id fragment from a category name."""
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def build_html(glossary: list[dict]) -> str:
    """Render the complete static indexable UK practice glossary page."""
    grouped: dict[str, list[dict]] = defaultdict(list)
    for item in glossary:
        cat = to_british(str(item.get("category", "General")).strip())
        term = to_british(str(item.get("term", "")).strip())
        defn = to_british(str(item.get("definition", "")).strip())
        if term and defn:
            grouped[cat].append({"term": term, "definition": defn, "category": cat})

    total_terms = sum(len(v) for v in grouped.values())
    total_cats = len(grouped)

    # 1. Build category option elements and jump pills.
    cat_options = ['<option value="">All 10 practice categories</option>']
    jump_links = []
    sections = []
    term_entries = []

    for cat, items in grouped.items():
        cid = "cat-" + slugify(cat)
        cat_esc = html.escape(cat)
        cat_options.append(f'<option value="{cid}">{cat_esc} ({len(items)})</option>')
        jump_links.append(
            f'<a href="#{cid}" class="guide-pill-link">{cat_esc} ({len(items)})</a>'
        )
        rows = []
        for entry in items:
            t_esc = html.escape(entry["term"])
            d_esc = html.escape(entry["definition"])
            rows.append(
                f'          <div class="gloss-item" data-cat="{cid}">\n'
                f'            <dt>{t_esc}</dt>\n'
                f'            <dd>{d_esc}</dd>\n'
                f'          </div>'
            )
            term_entries.append(
                {
                    "@type": "DefinedTerm",
                    "name": entry["term"],
                    "description": entry["definition"],
                }
            )
        sections.append(
            f'        <section id="{cid}" class="gloss-group" data-group="{cid}">\n'
            f'          <h2 class="gloss-group__title">{cat_esc}</h2>\n'
            f'          <dl class="gloss-list">\n'
            + "\n".join(rows)
            + "\n          </dl>\n"
            f"        </section>"
        )

    faqs = [
        (
            "How are these 250 practice terms used in private office AI?",
            "Local email classification systems use domain dictionaries so terms "
            "such as PPW, CT600, EICR, or LPP are recognised accurately inside "
            "your office without sending client emails to public cloud AI.",
        ),
        (
            "Can a practice add its own internal acronyms and jargon?",
            "Yes. During in person onboarding we add your firm's own matter "
            "codes, insurer names, supplier abbreviations, and internal labels. "
            "You can also test custom terms inside our live browser demo.",
        ),
        (
            "Does this glossary cover all ten London target professions?",
            "Yes. It spans Barristers and King's Counsel, Family Offices, "
            "Surgeons and Consultants, Prime Estate Agents, Insurance Brokers, "
            "Stockbrokers, Accountants and Tax Advisers, IT Support and MSPs, "
            "Authors and Composers, and Art Galleries and Dealers.",
        ),
    ]

    ld_graph = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "DefinedTermSet",
                "name": "UK Professional Practice AI Glossary (250 Terms)",
                "description": (
                    f"Reference glossary of {total_terms} United Kingdom "
                    f"terminology entries across {total_cats} London "
                    "professional practice categories."
                ),
                "url": "https://heathandcity.com/tools/uk-practice-ai-glossary/",
                "hasDefinedTerm": term_entries,
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in faqs
                ],
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": "Home",
                        "item": "https://heathandcity.com/",
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": "Tools",
                        "item": "https://heathandcity.com/tools/",
                    },
                    {
                        "@type": "ListItem",
                        "position": 3,
                        "name": f"{total_terms}-Term UK Practice AI Glossary",
                        "item": (
                            "https://heathandcity.com/tools/"
                            "uk-practice-ai-glossary/"
                        ),
                    },
                ],
            },
        ],
    }

    faq_html = "\n".join(
        f'          <div class="faq-item">\n'
        f'            <h3>{html.escape(q)}</h3>\n'
        f'            <p>{html.escape(a)}</p>\n'
        f'          </div>'
        for q, a in faqs
    )

    ld_json = json.dumps(ld_graph, ensure_ascii=False, indent=2)
    return f"""<!DOCTYPE html>
<!--
==============================================================================
FILE: tools/uk-practice-ai-glossary/index.html
==============================================================================
GENERATED BY: scripts/build_glossary_page.py (do not hand-edit).
Source of truth: demo/data.js (DEMO_DATA.glossary).
==============================================================================
-->
<html lang="en-GB">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>
    {total_terms}-Term UK Practice AI Glossary (10 London Sectors) | Heath &amp; City
  </title>
  <meta
    name="description"
    content="Searchable glossary of {total_terms} UK legal, medical, insurance, finance, property, accounting, IT, and creative terms for local private AI triage."
  />
  <link rel="canonical" href="https://heathandcity.com/tools/uk-practice-ai-glossary/" />
  <link
    rel="alternate"
    type="application/rss+xml"
    href="https://heathandcity.com/feed.xml"
    title="Heath &amp; City London Local AI Briefings"
  />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="Heath &amp; City Technology Hampstead" />
  <meta property="og:title" content="{total_terms}-Term UK Practice AI Glossary | Heath &amp; City" />
  <meta
    property="og:description"
    content="Browse {total_terms} specialist UK terms across {total_cats} London professions—and test them live inside our email triage sandbox."
  />
  <meta property="og:url" content="https://heathandcity.com/tools/uk-practice-ai-glossary/" />
  <meta property="og:image" content="https://heathandcity.com/img/og-card.png" />
  <meta property="og:locale" content="en_GB" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:image" content="https://heathandcity.com/img/og-card.png" />
  <meta name="robots" content="index, follow" />
  <link rel="icon" type="image/x-icon" href="../../favicon.ico" />
  <link rel="icon" type="image/png" sizes="192x192" href="../../img/favicon-192.png" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link
    href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap"
    rel="stylesheet"
  />
  <link rel="stylesheet" href="../../css/styles.css?v=19" />
  <link rel="stylesheet" href="../../css/subpages.css?v=1" />
  <link rel="stylesheet" href="../tools.css?v=1" />
  <style>
    .gloss-controls {{
      display: grid;
      grid-template-columns: minmax(0, 1.3fr) minmax(0, 0.9fr);
      gap: 0.9rem;
      margin-bottom: 1rem;
    }}
    .gloss-count {{
      font-family: var(--font-mono);
      font-size: 0.8rem;
      color: var(--text-muted);
      margin: 0 0 1rem;
    }}
    .gloss-group {{
      margin-top: 2.2rem;
    }}
    .gloss-group__title {{
      font-size: 1.35rem;
      font-weight: 800;
      margin: 0 0 0.9rem;
      padding-bottom: 0.45rem;
      border-bottom: 2px solid var(--border-strong);
      color: var(--text-primary);
    }}
    .gloss-list {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 0.85rem;
      margin: 0;
    }}
    .gloss-item {{
      background: var(--bg-card);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-sm);
      padding: 0.95rem 1.05rem;
      box-shadow: var(--shadow-card);
    }}
    .gloss-item dt {{
      font-weight: 800;
      font-size: 1rem;
      color: #1e3a8a;
      margin: 0 0 0.25rem;
    }}
    .gloss-item dd {{
      margin: 0;
      font-size: 0.94rem;
      line-height: 1.5;
      color: var(--text-secondary);
    }}
    @media (max-width: 780px) {{
      .gloss-controls,
      .gloss-list {{
        grid-template-columns: 1fr;
      }}
    }}
  </style>
  <script type="application/ld+json">
{ld_json}
  </script>
</head>
<body>
  <header class="site-header" role="banner">
    <div class="container site-header__inner">
      <a href="../../" class="brand-lockup">
        <img
          src="../../img/logo-square.png"
          alt="Heath &amp; City Technology Hampstead logo"
          class="brand-logo"
          width="56"
          height="56"
        />
        <span class="brand-text">
          <span class="brand-text__name">Heath &amp; City Technology Hampstead</span>
          <span class="brand-text__meta">NW3 · NW6 · NW8 · NW11 · N6 · The City</span>
        </span>
      </a>
      <div class="site-header__actions">
        <a href="../../features/" class="btn btn--secondary header-features-btn">
          <span class="header-features-btn__icon" aria-hidden="true">
            <svg width="14" height="14" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round">
              <rect x="1.5" y="1.5" width="5" height="5" rx="1"></rect>
              <rect x="9.5" y="1.5" width="5" height="5" rx="1"></rect>
              <rect x="1.5" y="9.5" width="5" height="5" rx="1"></rect>
              <rect x="9.5" y="9.5" width="5" height="5" rx="1"></rect>
            </svg>
          </span>
          Features
        </a>
        <a href="../../demo/" class="btn btn--primary header-demo-btn">
          Try it out
          <span class="header-demo-btn__arrow" aria-hidden="true">&rarr;</span>
        </a>
        <a href="tel:02045209114" class="header-phone-btn">
          <span class="header-phone-btn__icon" aria-hidden="true">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"></path>
            </svg>
          </span>
          <span class="header-phone-btn__label">Direct Line</span>
          <span class="header-phone-btn__number">020 4520 9114</span>
        </a>
      </div>
    </div>
  </header>

  <main id="top">
    <section class="sub-hero" aria-labelledby="gloss-title">
      <div class="container">
        <nav class="sub-breadcrumb" aria-label="Breadcrumb">
          <a href="../../">Home</a>
          <span aria-hidden="true">/</span>
          <a href="../">Tools</a>
          <span aria-hidden="true">/</span>
          <span>UK Practice AI Glossary</span>
        </nav>
        <p class="sub-hero__eyebrow">{total_terms} TERMS &middot; {total_cats} LONDON SECTORS</p>
        <h1 id="gloss-title" class="sub-hero__title">
          UK professional practice <em>AI terminology glossary</em>
        </h1>
        <p class="sub-hero__lead">
          Every specialist acronym and office term loaded inside our private
          email classification sandbox—published statically for easy reference
          across legal, medical, insurance, finance, property, accounting, IT,
          creative, and gallery practices.
        </p>
        <div class="sub-hero__actions">
          <a href="../../demo/" class="btn btn--primary header-demo-btn">
            Test these {total_terms} terms live <span aria-hidden="true">&rarr;</span>
          </a>
          <a href="../../local-ai-london-guide/" class="btn btn--secondary">
            UK buyer's guide
          </a>
        </div>
      </div>
    </section>

    <section class="section section--alt">
      <div class="container">
        <div class="gloss-controls">
          <input
            id="gloss-search"
            type="search"
            class="tool-select"
            placeholder="Search terms or definitions (e.g. CT600, PPW, EICR, LPP)..."
            aria-label="Search UK practice glossary"
          />
          <select id="gloss-category" class="tool-select" aria-label="Filter by category">
            {chr(10).join("            " + o for o in cat_options)}
          </select>
        </div>
        <p id="gloss-count" class="gloss-count">Showing {total_terms} of {total_terms} terms</p>
        <div class="guides-more">
          {chr(10).join("          " + ln for ln in jump_links)}
        </div>
{chr(10).join(sections)}
      </div>
    </section>

    <section id="faq" class="section" aria-labelledby="faq-heading">
      <div class="container">
        <h2 id="faq-heading" class="section-title">About this glossary</h2>
        <div class="faq-list">
{faq_html}
        </div>
      </div>
    </section>
  </main>

  <footer class="site-footer" role="contentinfo">
    <div class="container site-footer__inner">
      <div>
        <strong>Heath &amp; City Technology Hampstead</strong>
        <div class="sub-footer-links">
          <a href="../../">Home</a>
          <a href="../">All tools</a>
          <a href="../../demo/">Live demo</a>
          <a href="../../locations/">London locations</a>
          <a href="../../insights/">Insights</a>
        </div>
      </div>
      <p class="site-footer__disclaimer">
        Generated from the canonical demonstration dictionary. Technology and
        administrative reference only.
      </p>
    </div>
  </footer>
  <script src="glossary.js?v=1"></script>
</body>
</html>
"""


def main() -> int:
    """Load demo glossary and write the static indexable HTML page."""
    glossary = load_glossary()
    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    OUT_HTML.write_text(build_html(glossary), encoding="utf-8")
    print(f"WROTE {OUT_HTML} ({len(glossary)} terms)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
