# Project Status: Hampstead & North West London Consulting

## 1. Done

1. Committed repository governance (`AGENTS.md`). The local strategy
   brief and founder background notes first committed here were
   removed on 17 November 2026 as personal data under policy 18.
2. Built the static, single-page showcase website (`index.html`,
   `css/styles.css`, `js/config.js`, `js/gpu-scene.js`, `js/app.js`) ready for
   GitHub Pages and Cloudflare Pages with zero reliance on `SharedArrayBuffer`,
   Cross-Origin Opener Policy (COOP), or Cross-Origin Embedder Policy (COEP)
   headers.
3. Implemented the Multi-Scene Interactive Three-Dimensional (3D) visual
   centrepiece using Web Graphics Processing Unit (WebGPU) hardware probing,
   Three.js Web Graphics Library (WebGL) custom shaders, a self-contained
   Two-Dimensional (2D) Canvas 3D fallback, and reduced-motion support.
4. Added interactive "One Clean Daily Screen" simulations for North West (NW)
   London verticals (Insurance Brokers, Surgeons/Medico-Legal, King's Counsel
   and Law Partners, and Family Offices/Property Principals), a Return on
   Investment (ROI) estimator, and senior readability controls (`A+` text size
   and Warm Paper theme).
5. Recorded architecture and legal/licence compliance in `docs/ARCHITECTURE.md`
   and verified all checks via `scripts/verify_site.py`.
6. Configured production domain `heathandcity.com` (`CNAME`), synchronised
   repository remotes to `wazzuck/heathandcity`, and updated package metadata.
7. Configured Spaceship Domain Name System (DNS) apex A records and www CNAME
   record; confirmed live HTTPS serving on `https://heathandcity.com`.
8. Authored the comprehensive NHS client acquisition, legal, UK GDPR, Caldicott
   Principles, DSPT, and DTAC compliance guide in
   `docs/NHS_CLIENT_ACQUISITION_AND_COMPLIANCE_GUIDE.md`.
9. Updated the principal contact telephone number to `+44 20 4520 9114` in
   the centralised brand configuration and the static contact fallback.
10. Rewrote the landing page for time-poor principals: barristers, insurance
    and stock brokers, composers, and surgeons. Plain-English hero, three
    promises, four-practice demo, fixed-fee pricing, and a collapsed technical
    panel (`index.html`, `css/styles.css`, `js/config.js`, `js/app.js`).
11. Removed the animated Three.js and WebGPU visual, its engine module
    (`js/gpu-scene.js`), the `three` dependency, and the matching checks in
    `scripts/verify_site.py`. The page is now static text and layout only.
12. Shortened the hero label to "TECHNOLOGY FOR PRIVATE PRACTICES"
    (`js/config.js`, `index.html`).
13. Reworded the hero label to "STATE-OF-THE-ART TECHNOLOGY FOR SMALL
    PRIVATE PRACTICES" (`js/config.js`, `index.html`).
14. Renamed the brand to "Heath & City Technology" in the header, footer,
    page title and README (`js/config.js`, `index.html`, `README.md`).
15. Replaced the header "Book a coffee" button with the telephone number
    (`index.html`).
16. Header button now reads "Book an in-person coffee" with the telephone
    number (`index.html`).
17. Search and AI-assistant visibility (phases 1 and 2): static HTML for
    JavaScript-built content, FAQ, structured data, canonical and Open
    Graph tags, `robots.txt`, `sitemap.xml`, `llms.txt`, and verifier
    checks.
18. Added About the Founder section with portrait image
    (`img/neville-bryce.jpg`), verified 17+ years low-latency financial
    systems background from LinkedIn, credibility chips, and Schema.org
    `Person` JSON-LD entity.
19. Redesigned desktop layout: widened container to 92% (1600px cap) and
    added root scroll-padding-top clearance for the sticky header.
20. Refined opening hero & brand identity:
    - Updated primary headline to "Your information automated. Your time back."
    - Refined sales pitch copy with 50% larger typography.
    - Streamlined hero by moving coffee booking button to About section and
      removing practice standard card and secondary demo button.
    - Symmetrical vertical spacing above and below hero copy.
    - Replaced 'Promise 01-03' card headers with 'No Disruption', 'Privacy',
      and 'Continuity'.
    - Integrated labyrinth & seedling brand logo into header and browser
      favicon.
21. Refined brand emblem artwork and framing:
    - Removed tight inner labyrinth wall to open central sanctuary courtyard.
    - Enlarged golden leaf by 1.85x with anti-aliased smooth contours.
    - Made upper golden maze wall continuous and anchored stem flush to base.
    - Framed header emblem as crisp 56px square with 1px black rim border.
22. Added high-impact practice automations section & polished copy:
    - Added "If you have the data, we can build it" section with a vertical
      stack of three focused practice use cases (shared inbox matter tracking,
      100% private offline AI, and automated fee reconciliation).
    - Removed all orange pill badges across the entire site for cleaner visual
      hierarchy.
    - Retitled About section to "The Person Behind Heath & City" with a clean,
      grounded name label.
23. Refined layout alignment, section themes, typography, and copy:
    - Removed jump links from sticky top header banner.
    - Left-aligned opening hero narrative with 1600px main container.
    - Replaced "Hampstead Village" with "Hampstead" across all copy and configs.
    - Implemented alternating section background colours (light and darker)
      from top to bottom.
    - Added crisp 1px black borders around practice automation example cards.
    - Added business postal address (Flat 25, Corringham Court, Corringham
      Road, London NW11 7BY) to Direct contact card, footer, and configs.
    - Widened hero subtitle measure to 86ch for a clean two-line flow.
    - Updated hero pitch to "We work with you in person to quietly automate
      what makes sense..."
    - Updated practice automation card copy and retitled to "Email organisation
      and task tracking".
    - Added founder BSc (Hons) Software Engineering credential and redesigned
      all four founder credentials from cards into a vertical hairline ledger.
    - Standardised "City-Grade" chip and eliminated Americanisms ("rigor" ->
      "rigour", "catalog" -> "catalogue").
    - Enforced British English in AGENTS.md and automated check in
      verify_site.py.
24. Refined practice automations copy, section headers, and founder typography:
    - Retitled Card 2 to "Private document classification" with human-centred
      copy.
    - Retitled Card 3 to "Preparation of financial accounts" with grounded
      copy.
    - Set single-line gap above "A few examples of automation:" in styles.css.
    - Shortened about heading to "Behind Heath & City".
    - Updated founder credential chips to "BofA" and "SOTA Computing".
    - Increased founder name ("Neville Bryce") font size by 50% to 1.425rem.
25. Refined card hierarchy, terminology dictionaries, address, and credentials:
    - Retitled Card 2 to "Private document management" and moved to top of
      stack.
    - Highlighted custom practice dictionaries for nuanced terminology.
    - Removed "bespoke" from use-cases footer note.
    - Simplified address to "Corringham Court, Corringham Road" (removed
      Flat 25) across index.html, js/config.js, llms.txt, and llms-full.txt.
    - Removed redundant "Base" line from direct contact card and LLM specs.
    - Updated founder credential chips to "Algorithmic Trading & High
      Performance Computing" and standardised Title Case across all chips.
26. Added governance section, rebrand, and founder/header refinements:
    - Added "Contractual safeguards & the small print" section (Data
      Processing Agreement, Non-Disclosure Agreement, Technical and
      Organisational Measures, right to independent scrutiny).
    - Renamed the company to "Heath & City Technology Hampstead" across
      the page, metadata, config, robots.txt and llms files.
    - Reworded the founder bio in plain language and removed
      "ultra-low-latency"; edited card and footer-note copy.
    - Styled the LinkedIn button in LinkedIn blue; aligned and equalised
      the founder action buttons.
    - Aligned the header logo with the page content edge.
    - Direct line button now pulses between white and the section
      background colour (stops for reduced-motion readers).

27. Streamlined page architecture, expanded vertical suite & appliance spec:
    - Standardised "private UK data vault" across index.html, js/config.js,
      llms-full.txt, and local strategy documentation.
    - Refined core promise cards: removed redundant uppercase badges, reworded
      continuity card to support team without singling out PAs, and bolded
      "nothing to train anyone on".
    - Replaced button gradients with solid brand gold and removed header phone
      button background colour oscillation.
    - Removed redundant Section 6 (services-by-vertical) and Section 7
      (specialist-roles) to create a lean 9-section infomercial flow.
    - Separated Insurance Brokers and Stockbrokers, and expanded The Morning
      Screen to 9 distinct practices in a balanced 3x3 desktop grid:
      Barristers & KCs, Family Offices, Surgeons, Estate Agents, Insurance
      Brokers, Stockbrokers, Accountants & Tax, Authors & Composers & Talent,
      and Art Galleries & Fine Art.
    - Updated ROI Practice Recovery Estimator and Contact Form dropdowns to
      support all 9 practice verticals.
    - Added module cache-busting query parameters to ensure fresh browser asset
      hydration.
    - Codified AI Discoverability & LLM Sync Policy into AGENTS.md rule 4.
    - Synchronised llms.txt, llms-full.txt, and Schema.org JSON-LD structured
      data across all 9 target practices.
    - Authored comprehensive on-premises appliance technical architecture
      specification in docs/PRODUCT_SPECIFICATION.md.
    - Added Section 5 (Implementation Blueprint & AI Build Instructions)
      to docs/PRODUCT_SPECIFICATION.md, providing target directory structure,
      prerequisites setup script, five phased build milestones, automated test
      criteria, and copy-paste AI master build prompt for the Lenovo
      ThinkCentre M720q Tiny prototype.

28. Implemented sovereign practice automation prototype (~/practice-vault/):
    - Provisioned host prerequisites (Tesseract OCR, Poppler, CIFS, Ollama).
    - Pulled local models (llama3.2:3b and nomic-embed-text) via Ollama.
    - Built multi-format document parser (backend/app/ingest.py) supporting
      PDF, DOCX, XLSX, and TXT with local OCR fallback and chunking.
    - Implemented LanceDB vector indexing with BM25 Reciprocal Rank Fusion
      (backend/app/indexer.py) and verified CPU AVX2 acceleration.
    - Built deterministic RAG question answering engine (backend/app/rag.py)
      enforcing strict source and page citations with refusal guards.
    - Created autonomous correspondence triage clerk (backend/app/triage.py)
      staging pre-drafted replies in a mandatory human-approval queue.
    - Built REST API endpoints and single-page dashboard (frontend/) in pure
      ES6 JavaScript and CSS with zero external content delivery network calls.
    - Created test suites (backend/tests/) and acceptance criteria verification
      script (scripts/verify_prototype.py), passing all 5 acceptance checks.
    - Configured production runners, share mounting scripts, and operational
      runbook (~/practice-vault/README.md).

29. Added Google Workspace OAuth2 login & synchronization (~/practice-vault/):
    - Implemented Google Workspace OAuth2 service in backend/app/google_sync.py
      with read-only access scopes for Gmail and Google Drive / Docs.
    - Added RESTful endpoints in backend/app/api.py for login authorization,
      callback token exchange, status inspection, and live synchronization.
    - Added RFC-822 .eml and Google Takeout .mbox format parsers to
      backend/app/ingest.py.
    - Built 'Google Login & Workspace' dashboard tab in frontend/ with live
      connection status, client credential setup, and sync triggers.
    - Expanded automated unit test suite (backend/tests/test_google_sync.py),
      passing all 7 unit checks cleanly.

30. Provisioned Google Cloud OAuth 2.0 credentials for the Practice Vault
    appliance (operational task, no repository changes):
    - Enabled the Gmail API and the Google Drive API in Cloud project
      `marketcalc`.
    - Created the Google Auth Platform configuration (app name "Heath & City
      Practice Vault", External user type, testing mode) with the
      `gmail.readonly` and `drive.readonly` scopes and the operator account
      registered as a test user.
    - Created the Web application OAuth client "Practice Vault Local Web
      Client" with authorised redirect URI
      `http://127.0.0.1:8080/api/google/callback`.
    - Stored the Client ID and Client Secret outside the repository at
      `~/vunderland/keys/heathandcity.txt` (mode 600), sourced from `~/.bashrc`.
    - Redirected the appliance token store outside the repository by symlink,
      so no key material exists in any tracked or untracked repository file.
    - Verified `GET /api/google/status` returns `is_configured: true` and
      `is_connected: true`, and `GET /api/google/auth-url` returns a valid
      Google authorisation URL.

31. Configured host Debian 13 (Trixie) environment for Practice Vault:
    - Updated documentation (`docs/PRODUCT_SPECIFICATION.md`,
      `~/practice-vault/README.md`,
      `~/practice-vault/scripts/setup_m720q.sh`) to
      designate Debian 13 (Trixie) as the tested host Operating System (OS).
    - Configured systemd logind and sleep drop-ins
      (`/etc/systemd/logind.conf.d/zz-always-on.conf` and
      `/etc/systemd/sleep.conf.d/zz-always-on.conf`) and masked sleep/suspend
      targets to enforce always-on continuous operation without sleep or
      hibernation.
    - Preserved graphical login session (`graphical.target` via LightDM).
    - Verified dynamic Central Processing Unit (CPU) scaling under Intel
      Hardware P-States (HWP) and enabled dynamic boost: turbo boost
      activates up to 3.4-3.7 GHz across all cores during vector embedding
      and Artificial Intelligence (AI) inference, returning immediately to
      sub-1.6 GHz power-efficient idle when waiting for requests.
    - Fixed test isolation in `~/practice-vault/backend/app/google_sync.py` and
      verified full unit test and acceptance criteria suites.

32. Conducted full-repository API key and secret security audit:
    - Scanned working tree, untracked files, and Git commit history across 13
      secret regex classes (Google API keys, OAuth secrets, OpenAI, Anthropic,
      AWS, GitHub tokens, Slack tokens, Stripe keys, and private key blocks).
    - Neutralised a legacy third-party Google Maps browser key embedded in a
      client mock-up, since removed from this repository.
    - Verified zero active API keys or credentials exist within the working
      tree or repository.
    - Verified that Google Workspace OAuth credentials remain strictly isolated
      in external storage at ~/vunderland/keys/heathandcity.txt.

33. Updated unified system architecture specification (`docs/ARCHITECTURE.md`):
    - Restructured into a decoupled dual-system architecture: System A (Public
      Showcase & AI Discoverability) and System B (Sovereign Practice Vault
      Appliance).
    - Codified Model Context Protocol (MCP) server integration (`stdio` and SSE)
      enabling Claude Desktop, Cursor, and IDE assistants to query private
      practice records securely.
    - Added multi-model local Small Language Model (SLM) routing
      (`llama3.2:3b`, `qwen2.5:3b`, `deepseek-r1:1.5b`) for specialised JSON
      extraction and step-by-step statutory limitation audits.
    - Added Stage 2 local neural cross-encoder reranking specification (ONNX
      Runtime) to elevate top-1 retrieval precision from 78% to over 93%.
    - Codified Speculation Rules API and targeted crawler routing directives.
    - Verified all 80-column line limits and British English rules.

34. Implemented Indexing Job Tracker, Volume Auditing & Google Docs Auto-Sync:
    - Built `IndexingJobTracker` (`backend/app/tracker.py`) tracking elapsed
      run-times, processing velocity (items/sec), and dynamic Estimated Time
      of Arrival (ETA) projections with persistent job history.
    - Built `VaultStatisticsService` (`backend/app/tracker.py`) calculating
      total tracked documents, indexed chunks, byte and megabyte volumes,
      word counts, and source breakdown.
    - Implemented background asynchronous watcher
      (`background_google_docs_watcher` in `backend/main.py`) polling Google
      Drive every 60 seconds with incremental ingestion of new/modified docs.
    - Updated dashboard User Interface (UI) (`frontend/index.html`,
      `css/dashboard.css`, `js/app.js`) with live statistics cards, active job
      progress bar, ETA timer, and manual auto-sync trigger.
    - Documented all features in `docs/ARCHITECTURE.md` (Sections 4.6-4.8).
    - Verified all 11 pytest checks and 5/5 prototype acceptance suite stages.

35. Evaluated Small Language Model (SLM) scaling and provisioned Qwen 3:
    - Conducted Central Processing Unit (CPU) latency and token throughput
      benchmarks across Qwen 2.5 (3B and 7B) and Llama 3.2 (3B), validating
      11.2 tok/s on 3B versus 4.5 tok/s on 7B.
    - Confirmed architectural decoupling of vector and lexical indexes from
      model inference: swapping base models requires zero re-indexing of
      the accumulated vault corpus (19,991 chunks / 9.2 million words).
    - Initiated local Ollama provisioning of `qwen3:latest` (5.2 GB)
      as the recommended next-generation reasoning candidate.
    - Codified model operational routing: Qwen 2.5 (3B) / Qwen 3 (4B) for
      interactive low-latency conversational queries (<3.5s response) and
      Qwen 2.5 (7B) / Qwen 3 (8B) for complex multi-document legal synthesis.

36. Built Sovereign Command-Line Interface (CLI) and Terminal REPL (`./vault`):
    - Implemented `~/practice-vault/scripts/vault_cli.py` and root launcher
      `./vault` supporting interactive terminal REPL and direct scriptable
      queries.
    - Added sub-second hybrid search mode (`./vault -s <query>`) returning
      ranked matches with cross-encoder neural scores in 0.02-0.8s.
    - Added plain-English Retrieval-Augmented Generation (RAG) query mode
      (`./vault "<question>"`) generating synthesised answers with verified
      source citations and execution telemetry.
    - Added appliance status inspection (`./vault --status`) and Google
      Workspace synchronisation inspection (`./vault --sync`).
    - Integrated interactive Read-Eval-Print Loop (REPL) with command history,
      on-the-fly model switching (`/model <tag>`), and ANSI styling.
    - Increased backend HTTP client timeout to 180s in `backend/app/rag.py`
      and enabled dynamic model overrides in `backend/app/api.py`.

37. Provisioned and Benchmarked Qwen 3 (4B) Reasoning Model (`qwen3:4b`):
    - Downloaded and verified `qwen3:4b` (2.5 GB, 4.0B parameters, 262k
      context) into local Ollama runtime.
    - Benchmarked raw token generation velocity at 9.42 tokens/sec on host
      quad-core CPU.
    - Identified architectural thinking behaviour: Qwen 3 natively emits
      chain-of-thought tokens (`<think> ... </think>`) before producing
      final syntheses.
    - Validated live Retrieval-Augmented Generation (RAG) execution via
      `./vault -m qwen3:4b -k 1`, returning factual summary with source
      citations in 71.8 seconds.
    - Confirmed operational recommendation: `qwen2.5:3b` remains optimal
      for low-latency interactive conversational search (~24-28s on CPU),
      while `qwen3:4b` is available for deep legal deliberation.

38. Advanced Corpus Ingestion to 42,700 Chunks:
    - Ingested historical Gmail messages in persistent batches, expanding
      corpus to 42,442+ documents and 42,700 chunks across LanceDB and
      SQLite FTS5.
    - Checkpointed sync state safely preserved in external appliance storage
      (`~/practice-vault-data/google_sync_state.json`).

39. Provisioned and Benchmarked SOTA Small Language Models (SLMs):
    - Researched latest open-weight models in the 3B-9B class; downloaded and
      verified `qwen3.5:4b` (3.3 GB), `qwen3.5:9b` (6.6 GB), and
      `phi4-mini:latest` (2.5 GB, Microsoft 3.8B SOTA) into local Ollama.
    - Deployed Ollama systemd override (`override.conf`) restricting concurrency
      to 1 model, setting 8192 context, 4 CPU threads, and 5-minute keep-alive.
    - Automated comparative benchmark matrix across candidates on host quad-core
      CPU: `phi4-mini:latest` delivered 2.05s warm latency (11.2 tok/s, 100%
      citation compliance); `qwen3.5:4b` with `think: false` delivered 4.70s
      warm latency (9.1 tok/s, 100% citation compliance).

40. Built Path B Structured Transaction Pipeline (`transactions.py`):
    - Offloaded exhaustive multi-document financial inquiries from SLMs to
      deterministic SQLite queries, eliminating arithmetic hallucinations.
    - Scanned indexed email database and extracted 1,607 verified transactions
      into `~/practice-vault-data/transactions.db` (£696,344.78 ledger spend).
    - Answering aggregation inquiries ("What did I buy last year?") in 0.02s
      with exact figures (108 orders, £2,160.34, merchant breakdown, itemised
      table, email citations), and "What did I buy from Amazon?" (725 orders,
      £15,255.52).

41. Hardened Ingestion Pipeline & Reduced Memory Footprint:
    - Upgraded `google_sync.py` to extract HTML email bodies using `lxml.html`,
      parse true email dates via `internalDate` into ISO8601 UTC strings, and
      chunk long emails (>400 words) with sliding windows and preserved headers.
    - Added automatic 35-second backoff and retry on Google API HTTP 403 / 429
      per-minute quota limits.
    - Replaced in-memory vector table deserialisation in `indexer.py` and
      `tracker.py` with direct SQLite FTS5 queries and incremental stat updates;
      backend memory RSS reduced to 586 MB.
    - All 15 unit tests passing in `~/practice-vault/backend/tests/`.

42. Launched Overnight Continuous Ingestion Daemon:
    - Initiated background indexer daemon (`scripts/continuous_indexer.py`)
      running continuously with controlled 12-second inter-batch pauses to
      ingest remaining historical Gmail messages to complete mailbox archive.
    - Corpus expanded to 55,171+ chunks across 54,885+ Gmail messages and 268
      Google Docs (22.55 million words, 232.5 MB storage).

43. Designed Ambiguity Testing Harness & Institutional Query Governance:
    - Catalogued 5 primary semantic ambiguity failure modes: under-specified
      references, false presuppositions, chronological version conflicts,
      homonym name collisions, and partial keyword scope traps.
    - Built comprehensive evaluation harness in
      `~/practice-vault/scripts/test_ambiguity_scenarios.py`.
    - Proved `qwen3.5:4b` under enhanced prompt achieved 5/5 flawless results
      (enumerated multiple distinct matters, refuted contradictory premises,
      isolated superseded rates, disambiguated homonyms, and guarded domain).
    - Integrated Enhanced Institutional Ambiguity-Aware prompt directives and
      dynamic reference date injection into production `rag.py`.
    - Optimised `main.py` startup using `asyncio.to_thread` and persistent
      statistics caching, maintaining sub-700 MB RSS memory usage.
    - Authored exhaustive architecture report in
      `docs/PRACTICE_VAULT_AMBIGUITY_AND_QUERY_GOVERNANCE.md`.
    - All 15 unit tests pass cleanly.

44. Commercial Open-Source Licensing & Legal Compliance Audit Suite:
    - Built automated legal audit suite (`scripts/verify_legal_compliance.py`)
      verifying zero copyleft contamination across all 65 installed packages,
      United Kingdom General Data Protection Regulation (UK GDPR) 127.0.0.1
      loopback isolation, zero cloud AI egress, and National Health Service
      (NHS) Caldicott Principles compliance.
    - Added binding compliance gate to `AGENTS.md` (Policy 4 and Section 9.5).
    - Authored comprehensive commercial sale and regulatory governance guide in
      `docs/COMMERCIAL_SALE_AND_REGULATORY_COMPLIANCE.md`.
    - Unit test `test_legal_compliance.py` passing in test suite.

45. Sovereign Audio Dictation, Speaker Diarisation & Person Tagging:
    - Integrated Faster-Whisper (`tiny.en` int8 on CPU) with Silero Voice
      Activity Detection (VAD) for fast local audio transcription.
    - Implemented multi-speaker acoustic feature clustering (Spectral Centroid,
      Root Mean Square energy, Zero-Crossing Rate) in
      `~/practice-vault/backend/app/audio.py` for CPU-efficient speaker turn
      separation.
    - Implemented person tagging API and UI allowing users to map speaker IDs
      to human roles (e.g. Counsel, Medical Consultant, Client).
    - Added automated Attendance Note synthesis and direct vault indexing.
    - Complies with Investigatory Powers Act 2016 statutory recording consent
      requirements.

46. Financial Ledger Exploration Dashboard & Structured Audit:
    - Added dedicated Expenditure & Ledger Audit view (`tab-ledger`) in
      `~/practice-vault/frontend/` with macro key performance metrics, annual
      spend filters (2021-2026), interactive merchant search, and CSV export.
    - Added REST endpoints `GET /api/transactions/summary` and `GET
      /api/transactions/ledger` in `~/practice-vault/backend/app/api.py`.

47. Advanced SOTA RAG Optimisations & Complete Test Suite:
    - Added Neural Cross-Encoder Refusal Gate (Corrective RAG) in `rag.py`
      achieving ~30ms instant refusal for out-of-domain queries.
    - Added Anthropic-style Contextual Retrieval header prepending in
      `ingest.py`.
    - Added legal and accounting synonym expansion in `indexer.py` SQLite FTS5.
    - Expanded test suite to 19 unit tests across
      `~/practice-vault/backend/tests/` (all 19 passing).

48. Sovereign Performance Tuning & In-Memory Retrieval Optimisation:
    - Configured SQLite Full-Text Search 5 (FTS5) with high-performance RAM
      PRAGMAs (64 MB page cache, 256 MB memory-mapped I/O, write-ahead logging).
    - Added in-memory Least Recently Used (LRU) query embedding cache (2,048
      entries) eliminating redundant inference for repeated searches.
    - Implemented concurrent dual-tower retrieval in `search_hybrid()`
      dispatching LanceDB vector search and SQLite FTS5 in parallel threads
      using `ThreadPoolExecutor(max_workers=2)`, halving retrieval latency.
    - Pre-warmed Ollama SLM in memory with 24-hour residency
      (`keep_alive: "24h"`, `num_thread: 4`, `num_predict: 512`), eliminating
      cold-load latency.

49. Advanced Nuance Handling, Aspect Decomposition & Interface Enhancements:
    - Implemented sub-aspect query decomposition in `_decompose_query()` and
      multi-aspect candidate fusion in `search_aspects()` with coverage bonuses.
    - Added multi-year financial variance comparison (`compare_years()` and
      `format_comparison_response()`) resolving comparative ledger inquiries.
    - Added deterministic merchant exclusions (`exclude_merchant`) and monetary
      threshold filters (`min_amount`, `max_amount`) for complex constraints.
    - Enhanced frontend Document Intelligence UI (`tab-search`): formatted
      Markdown table and list rendering, Nuanced Query Starters chips, query
      latency and attribution badge, and keyboard shortcuts (`Ctrl+Enter`, `/`,
      `Esc`).
    - Expanded test suite to 22 unit tests across
      `~/practice-vault/backend/tests/` (all 22 passing).

50. Configured Social Preview Metadata & Confirmed Multi-Domain SSL:
    - Added `og:image` and `twitter:image` tags in `index.html` referencing
      the brand emblem (`https://heathandcity.com/img/logo-square.png`).
    - Confirmed automated GitHub Pages multi-domain Transport Layer Security
      (TLS) certificate active across both `heathandcity.com` (HTTP/2 200) and
      `www.heathandcity.com` (HTTP/2 301 canonical redirect).

51. Native C++ Inference Engine & Real-Time Streaming Migration:
    - Compiled native upstream `llama-server` (b12277) targeting Coffee Lake
      AVX2/FMA/F16C (`-march=native -O3 -fopenmp`) and deployed to `bin/`.
    - Configured native runner (`scripts/start_llama_server.sh`) on loopback
      port 8081 with Flash Attention, 8,192 context window, `--parallel 2`
      execution slots, mmap+mlock memory pinning, and prompt n-gram
      speculative decoding.
    - Integrated real-time Server-Sent Events (SSE) token streaming via
      `POST /api/query/stream`, context compression (`_prune_context`),
      Hypothetical Document Embeddings (`_apply_hyde`), and GBNF
      grammar-constrained JSON decoding.

52. 100% Practice Correspondence Archive Ingestion:
    - Fully ingested 68,685 Gmail messages and 268 Google Docs into
      quarantined LanceDB and SQLite FTS5 storage (`practice-vault-data/`).
    - Total indexed volume reached 69,163 chunks with sub-second retrieval.
    - Reconciled 2,337 practice financial transaction records (£2,055,080.74).

53. Claude Code-Style Interactive Conversational Agent CLI (`./vault`):
    - Upgraded terminal interface into an interactive conversational agent
      modelled after Claude Code.
    - Renders user badges (`● You`), assistant headers (`╭─ Practice Clerk`),
      tool status cards, and source citation summaries using Rich.
    - Added multi-turn conversation dialogue history and automatic coreference
      pronoun resolution for retrieval.
    - Added root `./vault` executable delegating to local authenticated
      appliance daemon.

54. Built-In Local Tool Execution Engine:
    - Integrated `read_document`: parses external PDF, Word (DOCX), Excel
      (XLSX), Markdown (MD), and text/CSV on the fly without pre-indexing.
    - Integrated `ingest_document`: indexes single external documents into
      LanceDB and SQLite FTS5.
    - Integrated `search_vault` and `query_transactions`.
    - Added natural language file reference detection: mentioning an existing
      document path in conversational English triggers the tool automatically.
    - Test suite expanded to 30 unit tests (all 30 passing).
    - 4-gate commercial regulatory auditor verified (all 4 gates passing).

55. Executive Interface Usability, Ambiguity & Longitudinal Tracker:
    - Formulated comprehensive executive interface architecture tailored for
      time-poor, non-technical HNW principals, King's Counsel, and surgeons
      (`~/practice-vault/docs/EXECUTIVE_CLI_AND_INTERACTION_CATALOG_PLAN.md`).
    - Established persistent longitudinal testing framework and defect log
      (`~/practice-vault/docs/REAL_WORLD_USER_INTERACTION_TRACKER.md`) tracking
      response tightness, proactive ambiguity handling, and active memory.
    - Initialised 25-interaction catalog with initial baseline tests passed
      (clinical fact retrieval, coreference anchoring, document parsing,
      negative refusal).
56. Exported Cloudflare Worker setup handover for the Kay demonstration:
    - Authored `docs/CLOUDFLARE_WORKER_SETUP.md`, a self-contained
      specification for an external Artificial Intelligence (AI) agent to
      provision the proxy that protects the OpenRouter credential.
    - Recorded that the key cannot be held by GitHub Pages, because System A
      has zero server execution, and that a private repository cannot serve a
      credential at request time.
    - Documented the Worker as the sole role: store the secret, accept one
      route, forward to OpenRouter, return a stable JSON shape.
    - Verified free-plan limits against Cloudflare pricing (October and
      November 2026): 100,000 requests per day, 10 milliseconds Central
      Processing Unit (CPU) time per invocation, subrequests unbilled.
    - Recorded that OpenRouter inference remains chargeable separately, and
      that the free plan is described as unsuited to business-critical use.
    - Made rotation of the plaintext OpenRouter credential a binding
      prerequisite, with the key found tracked at `HEAD` in `wazzuck/vunderland`
      across five commits at mode `664`.
    - Included a complete origin-allow-listed Worker, its narrative
      walkthrough, endpoint verification commands, rollback, and an
      execution record table for completion during deployment.
    - Reported 29 further credential files tracked under `keys/` in the same
      repository as findings for the operator.
    - Verified `scripts/verify_site.py` and `scripts/verify_legal_compliance.py`
      both pass, and confirmed the embedded Worker source parses under
      `node --check`.

57. Provisioned and deployed the Kay classification Cloudflare Worker
    (operational task, Worker kept outside this repository at
    `~/kay-worker`):
    - Installed `wrangler` 4.86.0 (MIT OR Apache-2.0, permissive) and
      authorised it through the operator's browser; recorded Cloudflare
      account `bb26d0a4c5bcf535f66597313ab3c8c7`.
    - Chose hostname Option A (`workers.dev`) per `STATUS.md` entry 7
      (DNS remains at Spaceship); registered the account subdomain
      `heathandcity` through the Cloudflare Representational State
      Transfer (REST) API.
    - Deployed Worker `kay-classify` at
      `https://kay-classify.heathandcity.workers.dev` with the
      origin-allow-listed source from `docs/CLOUDFLARE_WORKER_SETUP.md`
      Section 8, storing `OPENROUTER_API_KEY` only in Cloudflare's
      secret store.
    - Substituted model `openai/gpt-6-luna` because the specification's
      `openai/gpt-luna-latest` is rejected by OpenRouter (HTTP 400).
    - Verified all four endpoint checks (404 root, 403 disallowed
      origin, 200 happy path returning department `placement` at 0.96
      confidence, zero `sk-or-` occurrences in any response).
    - Recorded execution details and deviations in
      `docs/CLOUDFLARE_WORKER_SETUP.md` Section 13.
    - Decisions recorded: free plan retained; demonstration accepts
      real client correspondence, with lawful basis, processor
      arrangement and international transfer safeguard still to be
      defined; OpenRouter key rotation deferred by operator decision.

58. Published the Kay demonstration on the website, identical to the
    Kay project's own demo (`harness/standalone_classifier`):
    - Copied `index.html`, `style.css` and `app.js` verbatim into
      `clients/kay/`; `style.css` is byte-identical to the Kay
      project, and `app.js` differs only by a Worker base-URL
      constant plus the two fetch paths it prefixes.
    - Extended the Worker with the two routes the demo calls:
      `GET /api/classifier/data` (14 buckets, 77-term glossary and
      12 scenario emails, exported from the Kay project by a
      regeneration script rather than hand-copied) and
      `POST /api/classifier/classify` (dual Jev and Luna pipeline).
    - Ported the classification half of `kayharness/classifier.py`
      to JavaScript in `~/kay-worker/src/pipeline.js`: identical
      prompts, scoring rules and deterministic fallbacks. Verified
      by running the Python original and the port side by side on
      the default scenario with live calls disabled: the outputs are
      canonically identical.
    - Verified live dual classification through OpenRouter: Jev
      `typesafe/jev-1.14` returned `risk` at 0.77 (High) and Luna
      (alias `~openai/gpt-luna-latest`, served by `gpt-6-luna`)
      returned a full briefing with 13 recognised terms.
    - Kept the page `noindex,nofollow`, excluded from `sitemap.xml`,
      and deliberately unlinked from `index.html`, `robots.txt` and
      the `llms*` files.
    - Retained the client-side access gate (user `kay`) comparing a
      SHA-256 digest rather than plaintext, and the credential link
      form (`#<user>:<password>`) whose fragment is never sent to
      the server and is stripped from the address bar on arrival.
      Recorded that static hosting cannot authenticate, so this is
      a soft gate, not a security boundary.
    - Fixed a defect in the specification's Worker: it answered the
      Cross-Origin Resource Sharing (CORS) preflight `OPTIONS`
      request with 405, which would have blocked every browser
      request. The Worker now answers preflights with 204 for the
      approved origin and 403 for any other.
    - Verified the handover's Section 10 checks still pass (404
      root, 403 foreign origin, 200 legacy `/classify`, zero
      `sk-or-` occurrences), plus 80-column wrapping, `node --check`
      on every script, and British Professional English spelling.

59. Built and verified the Practice Vault personal secretary on branch
    merged into `master` (412 tests):
    - Requirements, 34 functional requirements, a 100-task catalogue and
      simulation gates in `docs/PRACTICE_VAULT_SECRETARY_REQUIREMENTS.md`.
    - Structured message store: 58,166 messages backfilled in 4.2 s;
      newest-20 query p95 0.96 ms; topic search through the full-text
      index with relevance ranking.
    - Deterministic router and secretary path: list, spend, ticket and
      clarification questions answered before retrieval, fixing the
      original "recent emails" defect.
    - Rules-first classifier: 58,166 messages in 12.8 s, 84.3 per cent
      assigned; an optional overnight model pass covers the unknown
      minority.
    - Ticket engine with an audited lifecycle, portfolio queries, hygiene
      proposals and an explainable next-task recommendation.
    - Interactive-priority governor: background workers are paused with
      `SIGSTOP` and resumed with `SIGCONT`; verified with a real process.
    - Quota watcher every five minutes, pausing background work below
      five per cent remaining.
    - Offline simulation harness: 7/7 scenarios pass gates G1, G2, G3, G8
      and G9 at p95 107 ms.
    - Model bake-off and adoption: Qwen3-4B interactive, Qwen2.5-7B
      background, Qwen3-1.7B optional orchestrator; Phi-4-mini retained
      as the low-memory fallback.
    - MPL-2.0 accepted for `certifi`; the full licence text ships at
      `licences/MPL-2.0.txt`, and the legal gate now reports it.
    - Matter registry with status-by-matter answers, a diary listing for
      today, tomorrow, this week and next week, and nightly maintenance
      scheduled at 02:15 daily.
    - Qwen3-4B is live on port 8081 with one 8,192-token slot, and over
      18,000 messages carry thread, label and recipient metadata.
    - Model residency manager loads the background 7B on demand and evicts
      it afterwards, dropping its page cache so the RAM returns. A 0.6B
      draft model measured slower and was rejected.
    - Exact-answer cache serves a repeated 105.65-second answer in 0.02
      seconds, invalidated by any ingest.
    - Deep-task queue: a 14B model completed a cited summary while the 4B
      stayed resident, then was evicted.
    - Behavioural learning records interactions and feedback, learns a
      style profile and warms repeated slow questions overnight.
    - Monthly spend, the verified interaction catalogue and its checker.
    - Colibri overnight path: the 35B Mixture-of-Experts model completed
      a cited summary with six citations at about 0.8 tokens per second,
      then the worker stopped the engine and returned its memory.
    - Deployment profession packs for legal, medical, IT support and
      general practice. Selection is recorded per appliance; glossary
      answers take about 0.02 s and call no model. The measured IT support
      case extracted three ticket families and 27 distinct IP addresses
      from 5,000 messages.
    - IT and software support added to the website's practice types, the
      fee calculator, `llms.txt`, `llms-full.txt` and the structured data.
    - OAuth consent restored at 20:24 UTC; Gmail and Drive verified live.
      The Google Calendar API was enabled on 14 November at 03:16 UTC; the
      sync imported 558 events from seven calendars at 03:42, preserved
      the manual entry, and the nightly job now refreshes the diary.
    - Overnight digest workflow: the secretary answers "what did you do
      overnight" from the deep queue, and a cited Markdown digest is
      written nightly. The before/after analysis is in
      `~/practice-vault/docs/BEFORE_AFTER_2026-11-13.md`.
    - Background 7B fixed: the model manager now exports
      `LD_LIBRARY_PATH`; the morning battery starts and unloads the 7B to
      confirm it.
    - Calendar sync live: the API is enabled, 558 events from seven
      calendars are imported, the manual entry is preserved, and the
      nightly job records `last_calendar_sync`. The diary separates timed
      commitments from all-day reminders.
    - Quality comparison: the 4B was fastest but missed the Corringham
      completion date, the 14B was most complete, and the 35B was most
      precise but 3.5 times slower. The report is in
      `~/practice-vault/docs/QUALITY_COMPARISON_2026-11-14.md`.
    - Morning briefing: `/briefing` now leads with today's commitments
      and the last 24 hours of deep work, then matters, relationships and
      finance. It is deterministic and takes about 0.1 s.
    - Diary cleanup: repeated all-day task reminders are collapsed into
      one list, while holidays and timed commitments keep their dates.
    - Spend honesty: no-match and empty-period answers are explicit, and a
      genuinely mixed merchant gets a per-currency breakdown.
    - 465 tests pass (up from 412); the morning battery passed all
      functional checks, including the 7B start after the library-path fix.
    - Forward Gmail sync fetches the last seven days and indexed 66 new
      messages, without consuming the archive checkpoint.

60. Restored durable Google Workspace OAuth authorisation for the Practice
    Vault appliance (handover `docs/GOOGLE_OAUTH_BROWSER_AGENT_HANDOVER.md`):
    - Published the OAuth consent screen for project `marketcalc` from
      Testing to **In production** (user type External), after adding the
      required Branding fields: home page, privacy policy link and the
      authorised domain `heathandcity.com`.
    - Published a new public privacy notice at
      `https://heathandcity.com/privacy-policy/` (repository page
      `privacy-policy/index.html`, added to `sitemap.xml`) to satisfy
      Google's Application privacy policy link requirement.
    - Added redirect URI `http://127.0.0.1:9090/api/google/callback` to
      the OAuth client; the pre-existing `8080` URI was left untouched.
      The handover's claim that `9090` was already registered was wrong.
    - Re-consented through the browser: a fresh token was written at
      2026-11-13T20:24:34Z with `refresh_token_expires_in` **absent**,
      so the seven-day expiry no longer applies.
    - `GET /api/google/status` reports `is_connected: true` for
      the operator's Gmail account; `last_gmail_sync` advanced from 19:21 to
      20:27Z and 68,874 messages are ingested (one new message).
    - Restarted the continuous Gmail indexer with `start_indexer.sh`
      (supervisor 160885); the server process still runs with
      `START_INDEXER=0`, so a service restart would drop it again.

61. Enabled the Google Calendar API (handover
    `docs/GOOGLE_CALENDAR_API_ENABLE_HANDOVER.md`):
    - Confirmed the console project was `marketcalc`, number
      `840262346134`, then clicked **Enable** on the Google Calendar API
      (`calendar-json.googleapis.com`) once at 2026-11-14T03:16:18Z.
    - The console then showed Status **Enabled** with a **Disable API**
      button and no warning banner. No other API, credential, scope,
      redirect URI, consent screen or billing setting was changed.
    - On the appliance host, the Calendar list returned HTTP 200 with
      seven calendars (the handover expected one), and the event fetch
      for 2026 returned five events.
    - No Calendar warning appeared in
      `~/practice-vault-data/vault-server.log`, and no operator
      intervention was required.
    - The sync caller then imported 558 events from seven calendars with
      source `google_calendar`, recorded `last_calendar_sync` at 03:42
      UTC, and
      preserved the manual Chambers Advisory Conference entry. The nightly
      maintenance now calls the sync.
    - The local diary table is unchanged: `calendar_events.db` holds one
      row with source `manual_diary`.
    - The developer container's token lacks the Calendar scope and gives
      `insufficientPermissions`; the durable token on the appliance host
      carries the scope, so verification ran there.

62. Completed the overnight accuracy, offline cold-start and privacy
    programme (15 November 2026):
    - Fixed live demo failures: weekday completion dates resolve
      deterministically in under a second; drafting no longer returns a
      timeout stub; transient and time-sensitive answers are not cached;
      matter status agrees with the briefing; unread mail hides bulk noise
      and puts human correspondence first; compound ticket-and-matter
      questions answer both halves.
    - Added `bootstrap.py` and `bootstrap_practice.py`: an empty appliance
      can parse local documents and mail exports, classify with rules,
      index the text and supported attachments, and write a calibration
      sample and readiness report with no network call. Live Gmail
      attachment metadata remains a separate gap (KF-11).
    - Added `active_learning.py`: unknown and low-confidence messages form
      a small, diverse review queue.
    - Added `offline_guard.py` and `privacy_audit.py`: offline mode refuses
      non-loopback sockets, the API scrubs inherited cloud credentials,
      and `/api/offline/status` reports the guard.
    - Added `model_manifest.py` and `model_vault.py`: a GGUF model imported
      from removable media is recorded with its SHA-256 digest and
      verified before deployment. The five live models are registered and
      verify cleanly.
    - Added `scripts/erase_message.py`: one message can be removed from the
      structured store, the vector index and the lexical index, including
      bootstrap attachment chunks and files, with a content-free audit
      entry.
    - Added `scripts/demo_mode.py` to pause the indexer and warm the cache
      for a guided demonstration, then resume indexing afterwards.
    - Added a cloud-generated, fully synthetic 40-case accuracy benchmark.
      The local run passes 40 of 40 after product guards (39 of 40 raw). A
      separate retrieval benchmark passes 29 of 29 with recall 1.0 at
      five. A harder 50-case set passes 50 of 50 after product guards (49
      of 50 raw). No real
      practice data was sent to a cloud model.
    - Performance: five model-bound demo answers are warmed in the local
      exact-answer cache and return in under half a second through the
      streaming interface. The cache uses a logical evidence revision, so
      routine re-indexing does not evict it.
    - Added `scripts/interaction_inventory.py`, which generates
      `docs/INTERACTION_INVENTORY.md` from the source. The inventory
      enumerates 47 API routes, 14 canonical CLI commands (21 with
      aliases), 6 dashboard panels and 58 scripts, with 36 Verified, 42
      Tested, 13 Partial, 34 Operational and 0 Uncovered surfaces. The 13
      Partial entries are the local `/search` route, which lacks a
      catalogue entry, and the online web-search and Google Workspace
      paths, which need an external service.
    - Added `backend/tests/test_interaction_inventory.py` and a readiness
      check so a stale inventory fails the build and the demonstration
      gate.
    - 548 tests pass; 20 of 20 verified interactions pass; the fast demo
      benchmark is 8 of 8; the legal gates pass. The full report is
      `~/practice-vault/docs/OVERNIGHT_2026-11-15.md`.
    - Added `~/practice-vault/docs/HANDOVER_OUTSTANDING_TASKS_2026-11-15.md`,
      a prioritised queue for the next AI session with acceptance
      criteria, verification commands and the human gates that must not
      be crossed.

---

63. **Separated the Practice Vault into its own repository.** The
    appliance code that previously lived under `practice-vault/` now
    lives in the private `wazzuck/datavault` repository at
    `~/practice-vault/`, with all runtime and personal data in
    `~/practice-vault-data/` outside every Git repository. Removed
    from this repository in the same change: the `practice-vault/`
    tree (40 files), `neville_background.txt` and
    `hampstead_local_consulting_strategy.md` (personal data under
    policy 18), and the operator's e-mail address from the OAuth
    handover and this log. `scripts/verify_legal_compliance.py` and
    the root `vault` launcher now point at `~/practice-vault/`. The
    policy 18 history purge of the removed files is proposed
    separately and awaits explicit operator approval; it is
    tracked as `docs/URGENT_WEBSITE_HISTORY_PURGE.md`, as the
    first item under "Next", and as the fourth entry under
    "Blocked".

64. **Hero hardware showcase and public email triage demo (23 December
    2026):**
    - Added a responsive two-column hero pairing the updated private
      on-desk Artificial Intelligence (AI) headline and air-gapped copy
      with `img/HP_Z2_Mini_G1a_1_a6d77de7d7.jpg` and hardware caption.
    - Added a subtle Deep Oxford Navy (`#1e3a8a`) "Try it out" pill
      button in the header with a hover arrow glide linking to `/demo/`.
    - Replaced the Behind Heath & City portrait with optimised 3:2
      `img/behind-heath-and-city.webp` (86 KB) and progressive JPEG
      fallback (127 KB) via `<picture>` (raw 6.6 MB file excluded).
    - Removed the "What could you get back each year?" ROI estimator
      section from `index.html` and added a line break in the
      `.principal-lead` paragraph.
    - Built `demo/` (`index.html`, `demo.css`, `data.js`, `app.js`) in
      the site's Warm Paper design language: 250 UK practice terms
      across all 10 office types, custom term input, 10 read-only
      pre-classified examples, and a dedicated "Try Your Own Email" live
      form with the Kay-style left-panel blue processing animation.
    - Added `scripts/serve_local.py` (local loopback proxy) and
      `POST /api/demo/triage` in `~/kay-worker/src/public_demo.js`
      (two-stage dictionary pre-filter, `max_tokens: 2600`,
      white-labelled JSON response).
    - Updated `sitemap.xml`, `robots.txt` (added modern AI search
      crawlers), `llms.txt`, `llms-full.txt` (replaced Qdrant note with
      LanceDB + SQLite FTS5), `docs/ARCHITECTURE.md`, and
      `docs/CLOUDFLARE_WORKER_SETUP.md`.

65. **Consultancy pricing redesign and standalone features catalogue
    (23 December 2026):**
    - Replaced the legacy `£750 / £3,000 / £350` `#pricing` cards with a
      value-first two-column consultancy layout highlighting five
      principal-consultancy commitments followed by the `£5,000 –
      £10,000` typical initial email classification guide, separate
      client-owned compact mini workstation hardware note, and unlimited
      local Artificial Intelligence (AI) expansion path.
    - Synchronised `js/config.js` (`CONSULTANCY_PRICING`), `js/app.js`,
      JavaScript Object Notation for Linked Data (JSON-LD), visible
      Frequently Asked Questions (FAQ), enquiry dropdown, `llms.txt`,
      `llms-full.txt`, `sitemap.xml`, and `scripts/verify_site.py`.
    - Styled the header `Features` button in British Racing Teal-Emerald
      (`#115e59`) with a 2x2 grid icon alongside the Deep Oxford Navy
      `Try it out` button on `index.html` and `demo/index.html`, keeping
      `Back to home` understated on `features/index.html`.
    - Added the standalone Warm Paper features catalogue (`features/`
      with `index.html`, `features.css`, and `features.js`) showcasing
      ten universal private office capabilities plus four expansion
      tracks, desktop sticky index rail, and reduced-motion support.

66. **On-site SEO and Generative Engine Optimisation (GEO) programme
    (24 December 2026):**
    - Retargeted `index.html` `<title>`, meta descriptions, Open Graph,
      and Schema.org `ProfessionalService` JSON-LD (`hasOfferCatalog`,
      `areaServed: London`, and local AI topics) for "Local AI London"
      and "Private AI London".
    - Added the `#guides` internal link block to `index.html` and shared
      responsive styling in `css/subpages.css` (with `.table-wrap`
      horizontal scrolling for mobile 360px safety).
    - Published five dedicated static pages with verbatim-matched
      `FAQPage` JSON-LD: `local-ai-london-guide/`,
      `barristers-chambers-london/`, `insurance-brokers-city-london/`,
      `medical-consultants-harley-street/`, and `family-offices-london/`.
    - Synchronised `features/index.html`, `demo/index.html`,
      `sitemap.xml`, `llms.txt`, `llms-full.txt`,
      `docs/ARCHITECTURE.md`, and `scripts/verify_site.py` (extended to
      audit all seven HTML pages and subpage FAQ JSON-LD).
    - Added `docs/OFFSITE_VISIBILITY_PLAYBOOK.md` with canonical Name,
      Address, and Telephone (NAP) copy, Search Console/Bing/Apple
      setup, and direct `/demo/` outreach templates.

67. **Visibility Phase 3 completion, insights hub, responsive suite and
    Legal Gate 1 fix (24 December 2026):**
    - Added the six remaining London vertical landing pages
      (`accountants-tax-advisers-london/`,
      `estate-agents-prime-london/`,
      `stockbrokers-wealth-managers-london/`, `it-support-msp-london/`,
      `authors-composers-creative-london/`, and
      `art-galleries-dealers-london/`), all with verbatim `FAQPage`
      JSON-LD.
    - Published `/insights/` and three UK authority briefings
      (Legal Professional Privilege vs. cloud AI, air-gapped compact
      workstation architecture, and local bank-change fraud guardrails).
    - Added `.guides-more` internal link pills on `index.html`, synced
      `sitemap.xml`, `llms.txt`, `llms-full.txt`, `docs/ARCHITECTURE.md`,
      and `scripts/verify_site.py` across all 18 HTML pages.
    - Added `docs/OUTREACH_AND_DIRECTORY_PACK.md` (Google Business
      Profile, LinkedIn Company Page + six fortnightly posts, directory
      blurbs, and GitHub benchmark README draft).
    - Added `scripts/verify_responsive.py` checking HTTP 200, viewport
      metadata, local links, and headless-Chrome horizontal overflow at
      1280px and 360px.
    - Fixed `scripts/verify_legal_compliance.py` Legal Gate 1 to inspect
      structured PEP 639/classifier/first-line licence metadata instead
      of raw bundled NOTICE prose.
    - Deployed Worker `kay-classify` via Cloudflare `wrangler`
      (Version ID `545abf1b-e93f-48b3-be90-b35017331977`) and verified
      live `POST /api/demo/triage`.

68. **High-volume comparison briefings and zero-login interactive tools
    (24 December 2026):**
    - Published three balanced United Kingdom (UK) comparison articles
      under `insights/`: `microsoft-copilot-vs-local-ai-uk/`,
      `chatgpt-enterprise-vs-local-ai-uk/`, and
      `harvey-ai-alternatives-small-uk-chambers/`.
    - Published the zero-login `/tools/` hub with `tools/tools.css`
      (responsive + print-ready), `tools/local-ai-cost-calculator/`
      (3-year Total Cost of Ownership (TCO) calculator), and
      `tools/uk-ai-privacy-check/` (60-second sovereignty self-check).
    - Cross-linked from `index.html`, `insights/index.html`,
      `sitemap.xml`, `llms.txt`, `llms-full.txt`, `docs/ARCHITECTURE.md`,
      `scripts/verify_site.py`, and `scripts/verify_responsive.py`
      (now auditing all 24 HTML pages).

69. **Glossary, London location pages, social card, RSS feed and
    RFC 9116 security metadata (24 December 2026):**
    - Generated static, indexable `tools/uk-practice-ai-glossary/` (250
      terms, `DefinedTermSet` + `FAQPage` JSON-LD) directly from
      `demo/data.js` via `scripts/build_glossary_page.py`, with instant
      client-side filtering (`glossary.js`).
    - Published `/locations/` hub plus four hyper-local postcode pages
      (`hampstead-nw3/`, `city-of-london-ec2-ec3/`,
      `harley-street-marylebone-w1/`, `mayfair-st-johns-wood/`) and the
      12-question `insights/ai-data-processing-checklist-uk-boards/`.
    - Generated `img/og-card.png` (1200x630 via
      `scripts/build_og_card.py`) and upgraded Open Graph/Twitter cards
      to `summary_large_image`.
    - Added `feed.xml` (RSS 2.0) with `<link rel="alternate">` discovery
      and `.well-known/security.txt` (RFC 9116).
    - Synchronised `sitemap.xml`, `llms.txt`, `llms-full.txt`,
      `docs/ARCHITECTURE.md`, `scripts/verify_site.py`, and
      `scripts/verify_responsive.py` across all 31 HTML pages.

70. **GitHub Pages `.nojekyll` fix and IndexNow automation
    (24 December 2026):**
    - Added empty `.nojekyll` at the repository root so GitHub Pages
      serves `.well-known/security.txt` without ignoring dot-directories.
    - Added public 32-hex IndexNow ownership marker file
      (`099ce88111df4007af01d6c22031d0aa.txt`) and
      `scripts/submit_indexnow.py` to submit all `sitemap.xml` URLs to
      `api.indexnow.org` (Bing, Copilot, DuckDuckGo, and AI indexes).

71. **Google Search Console verification, IndexNow submission, and live
    audit close-out (24 December 2026):**
    - Verified Google Search Console (GSC) ownership via
      `google4314506949118db6.html`, guarded it inside
      `scripts/verify_site.py`, and documented it in
      `docs/ARCHITECTURE.md`.
    - Submitted `sitemap.xml` (35 pages) and `feed.xml` (13 pages) with
      status `Success` in GSC, and confirmed `Indexing requested` for
      seven priority Uniform Resource Locators (URLs): `/`,
      `/local-ai-london-guide/`, `/features/`, `/demo/`,
      `/tools/local-ai-cost-calculator/`, `/tools/uk-ai-privacy-check/`,
      and `/tools/uk-practice-ai-glossary/`.
    - Recorded live IndexNow acceptance (HTTP 202, 35 URLs), live
      production HTTP 200 audit across all 39/39 checked URLs and
      assets, and the saved Bing Places draft (`Verify later` at Mail
      Personal Identification Number (PIN)).

72. **Bing Webmaster Tools import, meta description fix, and 2026 UK
    benchmark briefing (24 December 2026):**
    - Imported `https://heathandcity.com/` into Bing Webmaster Tools via
      Google Search Console (GSC), with `sitemap.xml` and `feed.xml`
      active (0 errors, 0 warnings) and `/` confirmed indexed on Bing.
    - Tightened `<meta name="description">` across all 32 existing HTML
      pages (including regenerating the 250-term glossary via
      `scripts/build_glossary_page.py`) to 139–156 decoded characters,
      fixing Bing's `Meta Description too long or too short` error, and
      added a 50–160 character verifier guard in `scripts/verify_site.py`.
    - Published `/insights/uk-local-ai-hardware-benchmarks-2026/` with
      measured 4-core CPU inference speeds, hybrid retrieval timings,
      client-owned UK hardware tiers, and matched `FAQPage` JSON-LD;
      registered across `sitemap.xml` (36 URLs), `feed.xml`, `llms.txt`,
      `llms-full.txt`, `insights/index.html`, and verifier suites.

73. **Technical SEO sweep and private-cloud comparison briefing
    (24 December 2026):**
    - Tightened all 14 overly long `<title>` tags across the site to
      49–62 characters (unique across all 34 public HTML pages).
    - Standardised `og:image` (`og-card.png`), Twitter `summary_large_image`
      cards, RSS auto-discovery (`feed.xml`), and `BreadcrumbList` JSON-LD
      across every public subpage (including updating
      `scripts/build_glossary_page.py` and regenerating the glossary, plus
      adding canonical/OG tags to `demo/index.html`).
    - Published `/insights/local-ai-vs-azure-openai-aws-bedrock-uk/` with
      balanced residency, DevOps overhead, and three-year cost comparison
      tables; cross-linked in `insights/`, `index.html`, `sitemap.xml`
      (37 URLs), `feed.xml` (14 items), `llms.txt`, and `llms-full.txt`.
    - Extended `scripts/verify_site.py` to guard unique `<title>` lengths,
      meta description lengths, `og-card.png`, `twitter:card`, RSS links,
      and `BreadcrumbList` JSON-LD across all 34 HTML pages.

74. **Hero WebP optimisation, Dataset markup, Temple/DPIA pages, and live
    visibility auditor (24 December 2026):**
    - Generated `img/hero-workstation.webp` (41 KB vs. 373 KB JPEG, 88.9%
      smaller) and wrapped the hero workstation `<img>` inside `<picture>`
      on `index.html` while preserving the original JPEG fallback.
    - Added Schema.org `Dataset` JSON-LD to
      `/insights/uk-local-ai-hardware-benchmarks-2026/` describing the
      measured benchmark variables.
    - Published `/locations/temple-lincolns-inn-wc2/` (Legal London WC2)
      and `/insights/uk-gdpr-dpia-local-ai-guide/` (UK GDPR Article 35
      DPIA guide); cross-linked across hubs, `sitemap.xml` (39 URLs),
      `feed.xml` (15 items), `llms.txt`, `llms-full.txt`, and verifiers.
    - Added `scripts/check_visibility.py` (stdlib live HTTP 200, metadata,
      and optional IndexNow auditor) and extended `verify_site.py` and
      `verify_responsive.py` (35 pages).

75. **Mobile header banner layout fix and hardened overflow guard
    (24 December 2026):**
    - Fixed `.site-header__actions` overflowing offscreen on phones by
      allowing header wrapping under 1000px and converting mobile headers
      (<=720px) into a balanced two-row CSS grid inside `css/styles.css`
      (`?v=20` cache-busted across all public pages and glossary builder).
    - Hardened `scripts/verify_responsive.py` to compare `scrollWidth` and
      `window.innerWidth` against requested viewport width and check that
      every visible header link/button stays inside screen bounds.
    - Fixed `.governance-grid` `minmax(360px, 1fr)` overflow on 360px
      phones (`minmax(min(100%, 320px), 1fr)`) caught by the new guard.

76. **Bing scan completion, Bing Places PIN, GBP decision, and public
    GitHub benchmark repository (24 December 2026):**
    - Confirmed `Heath & City Initial Scan` completed in Bing Webmaster
      Tools (`33` pages scanned, `0` errors, `0` warnings) with `39/39`
      URLs submitted directly via URL Submission.
    - Recreated the Bing Places listing with full unit delivery address
      (`bizid=e7643c43-3a1f-473e-9cf1-5cde264fd83d`) and requested the
      postal Personal Identification Number (PIN) (`Verification in
      progress`, estimated `5-6 business days`).
    - Recorded the operator decision to skip a duplicate Google Business
      Profile (GBP) for now to protect verified `IToldYouSo Computing` on
      the shared office line, keeping Apple Business Connect and LinkedIn
      excluded as requested.
    - Published public GitHub benchmark repository
      `https://github.com/wazzuck/uk-local-ai-office-benchmarks`
      (`a70fda7`, MIT Licence, 10 topics, canonical homepage link).

77. **Homepage simplification, 8-workflow demo suite, 5-scene 5K cinema
    opener, and polish pass (24-26 December 2026, localhost only):**
    - Streamlined `index.html` to 7 sections plus a 4-column footer
      directory and added the static Office Hardware Matcher tool at
      `/tools/hardware-matcher/` (added to `sitemap.xml`, `llms.txt`, and
      `llms-full.txt`).
    - Built the 8-workflow interactive `/demo/` workspace
      (`demo/demos-data.js`, `demo/demos-suite.css`, `demo/demos-suite.js`)
      wrapping untouched `demo/data.js` and `demo/app.js` with Zero-Touch
      CRM, Ask Your Archive, Fraud Guardrails, FX Accounts, Thread Brief &
      Missing Details, Voice Memo, and Guided Form Auto-Fill, plus 12
      deep-links from `/features/`.
    - Built 5 full-screen London Cinema Opener scenarios (`city-office`,
      `canary-wharf-night`, `hampstead-garden`, `mayfair-evening`, and
      `harley-street-clinic` private doctor's consulting lounge) encoded
      from 5K neural-upscaled PNG masters into dual `16:9` desktop and
      `9:16` portrait mobile MP4s with WebP posters, random non-repeating
      selection, Pause-to-right-arrow button toggling, scroll auto-pause,
      and a synchronised Follow-Up Bridge (`BRIDGE_SCENES`).
    - Completed a 3-agent design/UX/code audit polish pass fixing
      guardrails data-leak call-outs, live Form Field 10 gate pills,
      CRM strike-throughs, Archive full-text fallback, Voice timer cleanup,
      Warm Paper hairline borders, and pruning dead CSS/JS plus 13.3 MB of
      unreferenced legacy hero assets (`hero-office-demo.gif/.webp` and
      `hero-office-static.webp`).
    - Synchronised `docs/ARCHITECTURE.md`, `README.md`, `sitemap.xml`,
      `llms.txt`, `llms-full.txt`, and `scripts/verify_site.py` checks.
    - Added `docs/HERO_VIDEO_PIPELINE.md` documenting the full 5-scene 5K
      hero video creation pipeline, website integration steps, and handover
      specification for the next video pass (prominent opening AI-box glow,
      stay zoomed in on completion, and 5 distinct unbranded generic
      mini-PC and studio-sized boxes).

78. **Unbranded generic hardware boxes, opening AI-box glow, and zoomed-in
    non-looping hero finish (29 December 2026):**
    - Regenerated all 10 hero base images across the five London scenes
      (upscaled 4x to 5K outside Git under
      `~/.cache/heathandcity-hero-assets/upscaled_4x/`) replacing all Apple
      and Mac Studio silhouettes with five distinct unbranded generic
      devices mixing mini-PCs and studio-sized boxes across silver, white,
      and black: brushed-silver mini-PC (`city-office`), angular matte-black
      cuboid (`canary-wharf-night`), slim matte-white mini-PC
      (`hampstead-garden`), two-tone silver/black horizontal studio box
      (`mayfair-evening`), and warm-white/silver upright studio tower
      (`harley-street-clinic`).
    - Upgraded `scripts/build_hero_demo.py` and `scripts/hero_scenes.py` to
      resolve `ffmpeg`, Roboto fonts, and `--assets-dir` portably, composite
      a photographic masked amber-gold opening glow (ambient backlight halo,
      under-glow desk bounce, and three-ring Light-Emitting Diode (LED)
      flare) across `54` desktop / `48` mobile opening frames, and end every
      video cleanly zoomed in on the completed answer (no pull-back zoom).
    - Removed `loop` from `<video id="hero-cinema-video">` in `index.html`
      (`?v=3` assets, `js/app.js?v=20261229a`), updated `initCinemaOpener()`
      to hold the zoomed-in final frame on `ended` without restarting on
      scroll, and enabled clean replay via `#cinema-pause-btn` (`"Replay
      office film"`) and `.hero-replay-link`.
    - Synchronised `docs/HERO_VIDEO_PIPELINE.md`, `docs/ARCHITECTURE.md`,
      and `README.md` (corrected "four-scene" to "five-scene").

79. **Complete desk peripherals and manual-only bottom hero video selector
    (29 December 2026):**
    - Added matching unbranded matte-black wireless keyboards and mice to
      the five hero shots previously missing them: regenerated
      `hampstead-garden` desktop (`1344x756`, 4x-upscaled to 5K) and
      composited 5K-to-5K with largest-component wood-keyed extraction and
      soft contact shadows onto `hampstead-garden` mobile,
      `canary-wharf-night` mobile, `harley-street-clinic` mobile, and
      `city-office` mobile (mouse only beside existing keyboard).
    - Re-encoded the four affected scenes (`city-office`,
      `canary-wharf-night`, `hampstead-garden`, and `harley-street-clinic`)
      and bumped all hero asset URLs to `?v=4`.
    - Added a responsive dark-glass manual video selector
      (`<nav class="cinema-scene-selector">`) at the bottom of
      `#cinema-top` (`index.html`, `css/styles.css?v=29`,
      `js/app.js?v=20261229b`) with full desktop labels and compact phone
      labels (`City`, `Wharf`, `NW3`, `Mayfair`, `Harley`). Random initial
      selection is preserved; scenes never auto-advance or change unless a
      visitor clicks a selector pill, which also syncs the Follow-Up
      Bridge via `updateFollowupBridge()`.
    - Updated `docs/HERO_VIDEO_PIPELINE.md` and `docs/ARCHITECTURE.md`.

80. **Hide hero animation selector on mobile (29 December 2026):**
    - Hidden `.page-home .cinema-scene-selector` on mobile and portrait
      video viewports (`@media (max-width: 720px), (max-aspect-ratio: 3/4)`)
      in `css/styles.css` (`?v=30` in `index.html`) and removed the unused
      `@media (max-width: 560px)` selector rules.
    - Updated `docs/HERO_VIDEO_PIPELINE.md` and `docs/ARCHITECTURE.md`.

81. **Hero communication polish: cycling headline, interactive end dock,
    workflow labels, and bridge switcher (29 December 2026):**
    - Added `#cinema-headline` (large, understated display typography,
      never duplicating `<h1>`) cycling two shared beats across all five
      opening shots (*"Private AI on your desk."* / *"Nothing leaves your
      office."*) and fading smoothly as the zoom begins (`t >= 4.1s`),
      with a poster-fallback interval when autoplay is blocked.
    - Added `#cinema-end-overlay` when `video.ended` fires with three
      clickable prompts backed by `BRIDGE_SCENES`, a Warm Paper inline
      answer panel, dismiss button, and `#cinema-explore-cue` switching to
      `"Continue this conversation"` on completion.
    - Updated desktop selector labels to `Example:` plus workflow names
      (`Accounts & FX`, `Payment Fraud`, `Lease Archive`, `8am Briefing`,
      `Harley St Clinic`) while keeping the selector hidden on mobile and
      portrait video viewports.
    - Added `#bridge-scene-select` inside the Warm Paper Follow-Up Bridge
      for bidirectional example switching on mobile and desktop.
    - Bumped `css/styles.css?v=32` and `js/app.js?v=20261229c`; updated
      `docs/HERO_VIDEO_PIPELINE.md` and `docs/ARCHITECTURE.md`.

82. **Live on-screen interactive monitor hand-off (29 December 2026):**
    - Replaced the floating `#cinema-end-overlay` modal pop-up with
      `#cinema-live-screen` inside `.cinema-opener__stage`, projected onto
      each scene's exact zoomed-in monitor rectangle on desktop (`1440x810`)
      and mobile (`540x960`) with viewport clamping so bottom controls are
      never overlapped.
    - Matched each scene's Warm Paper summary UI (`MONITOR_SCENES`: sidebar
      recents, status pill, query bubble, FX table or badged cards, and
      gold summary banner) so the hand-off from the final video frame is
      seamless.
    - Added subtle interactive cues (`LIVE DEMO` pulsing teal indicator,
      finite two-pulse wake-up rings on the three follow-up buttons, hover
      lift, and gliding arrows), a brief `350ms` local thinking state,
      inline cited answers from `BRIDGE_SCENES`, `<- Back to summary`,
      footer demo deep-link, and synchronisation with the Follow-Up Bridge
      below.
    - Bumped `css/styles.css?v=33` and `js/app.js?v=20261229d`; updated
      `docs/HERO_VIDEO_PIPELINE.md` and `docs/ARCHITECTURE.md`.

83. **2560x1440 QHD desktop sharpness & fully interactive monitor UI
    (29 December 2026):**
    - Upgraded all five desktop hero MP4s and Frame-0 WebP posters to
      native `2560x1440` Quad High Definition (QHD, H.264 High Level 5.0,
      `+faststart`) from the 5K masters with `2x` (`2880x1620`)
      super-sampled vector desktop UI (`ScaledDraw`), scaled glow radii,
      and subtle optical unsharp filtering so wide and zoomed frames stay
      sharp on large monitors (`?v=5` desktop URLs; mobile `?v=4` intact).
    - Made every control inside `#cinema-live-screen` interactive: all
      five `RECENT` sidebar threads per scene (20 local threads across
      `MONITOR_SCENES`), `+ New private chat` session view with four
      starter cards, top-right status pill and bottom-left privacy badge
      opening the on-site status popover, clickable summary table/card
      rows, interactive bottom prompt composer with upward send button
      and keyword-matched local replies, and follow-up chips.
    - Bumped `css/styles.css?v=35` and `js/app.js?v=20261229f`; updated
      `docs/HERO_VIDEO_PIPELINE.md` and `docs/ARCHITECTURE.md`.

84. **Coherent interaction model & three-register affordance redesign
    (29 December 2026):**
    - Applied a three-register material system across
      `#cinema-live-screen` separating flat chrome, verified local
      evidence (including a unified mobile ledger sheet), and tactile
      Deep British Racing Teal (`#115e59`) interactive controls with
      visible resting affordances (`+`, `›`, `▾`, `ⓘ`, `→`, `↑`),
      docked follow-up actions above the composer, an editorial
      `INTERACTIVE` topbar tag, and a single calm display-unlock
      wake-up sequence (`prefers-reduced-motion` compliant).
    - Engineered a coherent finite-state interaction model with 17
      dedicated per-row drill-downs (`rowDetails`), valid accessible
      table-row button triggers, instantaneous `RECENT` thread switching
      with contextual workspace action chips, spatially anchored
      status/privacy popovers (`status-top-right` vs
      `privacy-bottom-left`) with `document` dismissal and focus return,
      a mobile `+` New Chat button, static mobile brand header, disabled
      empty composer send button, and a four-stage honest local composer
      (seven Heath & City practice intents, stop-word-filtered scene
      matching, cross-scene switch suggestions, and honest browser-
      preview fallback).
    - Reconciled domain copy and arithmetic across all five scenarios
      (`68.7%` USD/EUR share, complete 4-date NW3 lease chronology,
      expanded acronyms, user-voice `How can we reduce currency
      exposure?`, British `vs`, and consultant-appropriate Harley Street
      wording); bumped `css/styles.css?v=36` and `js/app.js?v=20261229g`.

85. **Simplify finished hero film to click-to-continue
    (29 December 2026):**
    - Removed `#cinema-live-screen` and all onscreen monitor interactivity
      from `index.html`, `css/styles.css`, and `js/app.js` so the completed
      `2560x1440` Quad High Definition (QHD) monitor frame stays purely
      visual and crisp.
    - Renamed the ended `#cinema-explore-cue` label from
      `"Continue this conversation"` to `"Find out more"`.
    - Wired clicks anywhere on `.cinema-opener__stage` once `video.ended`
      fires (`.is-ended`, `cursor: pointer`) to trigger the same smooth
      scroll action as `"Find out more"`.
    - Kept `2560x1440` desktop (`?v=5`) and mobile (`?v=4`) videos,
      headline beats, manual selector, and Warm Paper Follow-Up Bridge
      intact; bumped `css/styles.css?v=37` and `js/app.js?v=20261229h`.

86. **Fix stretched ultrawide mobile monitors to 16:9
    (29 December 2026):**
    - Measured all five mobile 5K masters and confirmed three had
      ultrawide screens (`canary-wharf-night` `2.24:1`, `hampstead-garden`
      `2.48:1`, `mayfair-evening` `2.26:1`) causing horizontal UI stretch.
    - Extended those three matte-black monitor bezels upward on the 5K
      masters to exact `16:9` (`1.780:1`, `1.776:1`, `1.775:1`), updated
      `mob_scr` in `scripts/hero_scenes.py`, added `--mobile-only` to
      `scripts/build_hero_demo.py`, and re-encoded all three mobile MP4s
      and Frame-0 WebP posters (`?v=5` in `index.html`).
    - Updated `docs/HERO_VIDEO_PIPELINE.md`.

87. **Switch intro video headlines to single big line at a time
    (29 December 2026):**
    - Removed `.cinema-headline__eyebrow` from `index.html` and
      `css/styles.css` so strictly one large display line appears on
      screen at a time across all five scenarios.
    - Folded all four concepts across the full `~9s` film timeline:
      `"Private AI on your desk."` (`0.0–2.1s`),
      `"On-premises. Zero cloud."` (`2.1–4.2s`),
      `"Client-owned hardware."` (`4.2–6.4s`, `.is-zoomed`), and
      `"Nothing leaves your office."` (`>= 6.4s` and ended,
      `.is-zoomed`).
    - Added `.cinema-headline.is-zoomed` styling so Beats 2 and 3 sit
      cleanly inside the top safe margin above the monitor bezel on
      desktop and mobile, with a short-phone (`max-height: 700px`) fade
      guard; updated `startPosterHeadlineCycle()` to cycle all four
      beats every `2.8s`.
    - Bumped `css/styles.css?v=38` and `js/app.js?v=20261229i`, and
      updated `docs/HERO_VIDEO_PIPELINE.md`.

88. **Rotate two single-line headlines per video (29 December 2026):**
    - Narrowed `#cinema-headline` playback to strictly two calm lines
      per video, rotating between Pair 0 (`"Private AI on your desk."`
      -> `"Nothing leaves your office."`) and Pair 1 (`"On-premises.
      Zero cloud."` -> `"Client-owned hardware."`) on every scene switch
      and session refresh (`sessionStorage.hc_last_headline_pair`).
    - Handed off from Line 1 to Line 2 at `3.8s` (just after zoom
      completes) with `.is-zoomed` top-margin bezel framing intact;
      updated poster fallback cycling to alternate the active pair every
      `3.2s`.
    - Bumped `js/app.js?v=20261229j` and updated
      `docs/HERO_VIDEO_PIPELINE.md`.

89. **Unify headline font size and add unique pairs per video
    (29 December 2026):**
    - Removed the `.is-zoomed` font-size reduction in `css/styles.css`
      so Line 1 and Line 2 render at the exact same font size on both
      desktop (`clamp(1.85rem, 3.6vw, 3.5rem)`) and mobile
      (`clamp(1.22rem, 5.4vw, 2.05rem)`), keeping `.is-zoomed` padding
      strictly for top-margin bezel clearance.
    - Assigned five unique two-line selling-point pairs across `SCENES`
      in `index.html` (`city-office`, `canary-wharf-night`,
      `hampstead-garden`, `mayfair-evening`, `harley-street-clinic`)
      with a pre-paint inline sync script.
    - Replaced `HEADLINE_PAIRS` rotation in `js/app.js` with
      `applySceneHeadlines()`; bumped `css/styles.css?v=39` and
      `js/app.js?v=20261229k`, and updated
      `docs/HERO_VIDEO_PIPELINE.md`.

90. **Align headline Line 1 and Line 2 vertically (29 December 2026):**
    - Removed the `.is-zoomed` padding shift in `css/styles.css` so
      Line 1 and Line 2 sit at the exact same `top` and `bottom` pixel
      coordinates on both desktop and mobile with zero vertical jump.
    - Bumped `css/styles.css?v=40` and updated
      `docs/HERO_VIDEO_PIPELINE.md`.

91. **Re-frame hero zoom headroom and add frosted headline plaque
    (29 December 2026):**
    - Updated `scripts/build_hero_demo.py` desktop zoom framing across
      all five scenes (`target_h = scr_h / 0.54`,
      `target_cy = sy0_b + 0.235 * target_h`) for `26.5%` top headroom
      and `19.5%` bottom margin, and expanded mobile `pad_top` from `82`
      to `108` in `scripts/build_hero_demo.py` and
      `scripts/hero_scenes.py`.
    - Re-encoded all five desktop (`2560x1440` QHD) and five mobile
      (`540x960`) MP4s and Frame-0 WebP posters (`?v=6`).
    - Styled `.cinema-headline__beat` in `css/styles.css?v=41` as a
      frosted obsidian-slate architectural plaque (`12px` radius,
      burnished-gold hairline border, `blur(14px)`) over unobstructed
      office views, biased video framing to `object-position: center
      46%`, bumped `js/app.js?v=20261229l`, and updated
      `docs/HERO_VIDEO_PIPELINE.md`.

92. **Replace boxed headline with editorial radial scrim and 60% zoom
    (29 December 2026):**
    - Removed the dark frosted box and gold border from
      `.cinema-headline__beat` in `css/styles.css?v=42`, replacing them
      with an invisible elliptical radial scrim behind the letters, a
      3-layer optical `text-shadow`, and warm off-white type (`#f8f7f3`)
      for clean separation without heavy container edges.
    - Tightened desktop zoom slightly in `scripts/build_hero_demo.py`
      from `54%` to `60%` (`target_h = scr_h / 0.60`,
      `target_cy = sy0_b + 0.270 * target_h`, `23.0%` top headroom) and
      re-encoded all five desktop `2560x1440` QHD MP4s (`--desktop-only`,
      `?v=7`; mobile `?v=6` unchanged).
    - Bumped `js/app.js?v=20261229m` and updated
      `docs/HERO_VIDEO_PIPELINE.md`.

93. **Add shared local private AI opening line to all intro videos
    (29 December 2026):**
    - Updated `SCENES` and `#cinema-headline` in `index.html` so every
      one of the five videos opens on `"Local private AI on your desk."`
      (`0.0–2.7s`) before its two unique selling-point lines (`2.7–5.8s`
      and `>= 5.8s` / ended), adding `"Instant answers."` as the middle
      beat for `city-office`.
    - Updated `applySceneHeadlines()`, `syncHeadline()`, and
      `startPosterHeadlineCycle()` in `js/app.js?v=20261229p` (keeping
      `.is-zoomed` at `3.8s` for the short-phone fade guard), and
      updated `docs/HERO_VIDEO_PIPELINE.md`.

94. **Update Mayfair Evening intro video headlines (29 December 2026):**
    - Updated `mayfair-evening` (`8am Briefing`) in `index.html` to
      `"Works while you sleep."` -> `"Reports ready before breakfast."`
      and bumped `js/app.js?v=20261229p`.
    - Updated `docs/HERO_VIDEO_PIPELINE.md`.

95. **Update Canary Wharf and Harley Street headlines
    (29 December 2026):**
    - Updated `canary-wharf-night` to `"On-premises. Zero cloud."` ->
      `"Zero monthly fees."` and `harley-street-clinic` to
      `"Customised to your needs."` -> `"Installed in person."` in
      `index.html`, bumping `js/app.js?v=20261229q`.
    - Updated `docs/HERO_VIDEO_PIPELINE.md`.

96. **Refine Canary Wharf Line 3 headline (29 December 2026):**
    - Changed `canary-wharf-night` Line 3 in `index.html` from
      `"Zero monthly fees."` to `"No monthly fees. Owned outright."`
      and bumped `js/app.js?v=20261229r`.
    - Updated `docs/HERO_VIDEO_PIPELINE.md`.

97. **Rename 8am Briefing label to Morning Briefing
    (29 December 2026):**
    - Renamed `"8am Briefing"` to `"Morning Briefing"` in the desktop
      selector button and mobile `#bridge-scene-select` option in
      `index.html`.
    - Updated `docs/ARCHITECTURE.md` and `docs/HERO_VIDEO_PIPELINE.md`.

98. **Rename Harley St Clinic label to Medical Reporting
    (29 December 2026):**
    - Renamed `"Harley St Clinic"` to `"Medical Reporting"` in the
      desktop selector button and `"Harley Street · Private Clinic"` to
      `"Harley Street · Medical Reporting"` in `#bridge-scene-select` in
      `index.html`.
    - Updated `docs/ARCHITECTURE.md` and `docs/HERO_VIDEO_PIPELINE.md`.

99. **Add sleeping monitor wake-up and subtle LOCAL AI device cue
    (29 December 2026):**
    - Added `_render_sleeping_screen()`, `_apply_device_cue()`, and
      `_opening_wake_and_cue()` to `scripts/build_hero_demo.py` so all
      five desktop and mobile openers start with the monitor screen
      asleep (matte charcoal glass) while the glowing Mini-PC draws
      focus with two slow concentric gold LED ripples and a minimalist
      `LOCAL AI` hairline callout.
    - Faded the cue out smoothly as the screen wakes to Warm Paper right
      before the single zoom glide; re-encoded all 10 MP4s and Frame-0
      WebP posters (`?v=8` desktop, `?v=7` mobile,
      `js/app.js?v=20261229s`).
    - Updated `docs/HERO_VIDEO_PIPELINE.md`.

100. **Animate LOCAL AI cue progressively from Mini-PC
     (29 December 2026):**
     - Added `_draw_partial_polyline()` and `_rounded_rect_halves()` in
       `scripts/build_hero_demo.py` so Frame 0 opens cleanly on the
       sleeping monitor and glowing Mini-PC (no disconnected tag).
     - Animated the burnished-gold hairline radiating outward from the
       Mini-PC, then splitting symmetrically to trace the rounded
       `LOCAL AI` border as its dark-slate fill and copy unfurl, before
       fading out as the monitor wakes to Warm Paper.
     - Re-encoded all 10 MP4s and Frame-0 WebP posters (`?v=9` desktop,
       `?v=8` mobile, `js/app.js?v=20261229t`) and updated
       `docs/HERO_VIDEO_PIPELINE.md`.

101. **Switch LOCAL AI callout tag to high-contrast Warm Paper
     (29 December 2026):**
     - Updated `_apply_device_cue()` in `scripts/build_hero_demo.py` to
       use a Warm Paper ivory pill (`#faf9f6`) with Deep Slate
       (`#0f172a`) copy, a burnished-gold status dot and border trace,
       and a subtle drop shadow composited behind the tag so it lifts
       cleanly off both dark rooms and pale oak desks.
     - Re-encoded all five desktop Quad High Definition (QHD) and five
       mobile MP4s plus Frame-0 WebP posters (`?v=10` desktop, `?v=9`
       mobile, `js/app.js?v=20261229u`) and updated
       `docs/HERO_VIDEO_PIPELINE.md`.

102. **Fix mobile "Find out more" overlap on typing prompt
     (29 December 2026):**
     - Switched portrait/mobile hero video and poster framing
       (`max-width: 720px` or `max-aspect-ratio: 3/4`) in
       `css/styles.css` from `object-fit: cover` to
       `object-fit: contain` (`object-position: center top`, `12px`
       bottom reserve) so shorter phone viewports with browser address
       bars never crop the dark lower bezel behind `#cinema-explore-cue`
       or `#cinema-pause-btn`.
     - Tightened mobile `.cinema-headline` padding (`0.85rem 0.75rem
       1.5rem`) and bottom control offset (`0.45rem`, preserving `44px`
       touch targets), lowered the short-phone headline fade guard to
       `max-height: 540px`, bumped `css/styles.css?v=43` in `index.html`,
       and updated `docs/HERO_VIDEO_PIPELINE.md`.

103. **Prototype Wes Anderson lateral pan on city-office & remove
     sleeping-screen glare (29 December 2026):**
     - Removed the diagonal reflection polygon from
       `_render_sleeping_screen()` in `scripts/build_hero_demo.py` so
       powered-off monitors render as calm flat matte charcoal.
     - Generated and 4x-upscaled `city_office_pano_4x.png` (`5376x3024`)
       with the lone unbranded Mini-PC isolated in the left bay and the
       flat matte monitor, keyboard, and mouse in the right bay across a
       continuous level oak desk.
     - Added `ease_in_out_quint()` and the panoramic Act-1 -> dead-level
       lateral-pan -> zoom pipeline in `scripts/build_hero_demo.py`,
       re-encoded `city-office` desktop and mobile MP4s plus Frame-0 WebP
       posters (`?v=11` desktop, `?v=10` mobile,
       `js/app.js?v=20261229v`), and updated
       `docs/HERO_VIDEO_PIPELINE.md`.

104. **Ship Mayfair Evening Two-Shot Architectural Cinema prototype &
     interactive Hardware Tour (29 December 2026):**
     - Generated and 4x-upscaled `mayfair_evening_hw_hero_4x.png`
       (`5376x3024`, sculptural unbranded workstation alone on the
       walnut desk with the full-height Georgian twilight study behind
       it), and exported `img/hardware-appliance-tour.webp` (`1280x720`,
       `76.3 KB`).
     - Added `TWO_SHOT_SCENES`, directional 8-frame whip-pan blur
       (`_horizontal_motion_blur()`, `_whip_pan_frame()`), motion-gated
       sharpening, `-preset slow`, and a live blurred-room mobile UI
       backdrop (`backdrop_bg` in `scripts/hero_scenes.py`) inside
       `scripts/build_hero_demo.py`. Re-encoded `mayfair-evening`
       desktop and mobile (`?v=11` / `?v=10`).
     - Added the self-paced `#hardware-tour` section below the hero in
       `index.html`, `css/styles.css?v=44`, and
       `js/app.js?v=20261229w` (interactive hotspots, four cards, step
       controls covering offline Artificial Intelligence (AI), security
       updates, reading emails/documents/transcripts, and client-owned
       hardware), synced headline cutoffs to `2.6s` / `6.0s`, and
       updated `docs/HERO_VIDEO_PIPELINE.md`.

105. **Smooth LOCAL AI pointer edges & extend Mayfair Act-1 linger
     (29 December 2026):**
     - Upgraded `_apply_device_cue()` in `scripts/build_hero_demo.py` to
       render the anchor dot, hairline leader, Warm Paper pill,
       status dot, monospace copy, and border on a 4x supersampled
       region of interest downsampled with Lanczos filtering (using
       `rounded_rectangle` once closed and `20`-step corner arcs during
       progressive tracing) so pointer and tag edges stay silky-smooth.
     - Extended `mayfair-evening` Act-1 hardware linger by `+1.5s`
       (`84` frames = `3.50s` desktop, `80` frames = `3.33s` mobile)
       and added per-scene `SCENE_BEAT_TIMINGS` in
       `js/app.js?v=20261229x` (`3.7s` / `7.4s` for Mayfair).
     - Re-encoded `mayfair-evening` desktop and mobile MP4s (`?v=12` /
       `?v=11`) and updated `docs/HERO_VIDEO_PIPELINE.md`.

106. **Roll out Two-Shot Architectural Cinema across all five scenes
     (30 December 2026):**
     - Generated and 4x-upscaled sculptural Act-1 hardware hero plates
       (`5376x3024`, stored outside Git) for `city-office`,
       `canary-wharf-night`, `hampstead-garden`, and
       `harley-street-clinic`, preserving 100% floor-to-ceiling London
       architecture behind each unbranded device.
     - Added all four to `TWO_SHOT_SCENES` and added
       `_build_two_shot_city_videos()` plus live blurred-room mobile
       `backdrop_bg` support in `render_mobile_ui()` inside
       `scripts/build_hero_demo.py`.
     - Unified `DEFAULT_BEAT_TIMINGS` to `3.7s` / `7.4s` (`z=5.5s`) in
       `js/app.js?v=20261229y`, re-encoded all eight MP4s and Frame-0
       WebP posters so all five scenes serve `?v=12` desktop / `?v=11`
       mobile, and updated `docs/HERO_VIDEO_PIPELINE.md`.

107. **Redesign LOCAL AI callout as Floating Architectural Hairline Rule
     (30 December 2026):**
     - Replaced the boxed monospace Warm Paper pill inside
       `_apply_device_cue()` (`scripts/build_hero_demo.py`) with a
       boxless Floating Architectural Hairline Rule matching the hero
       headline typography: uppercase `Inter-Medium` (`FONT_EDITORIAL`)
       with wide `0.22` tracking, warm alabaster lettering, a subtle
       champagne-gold anchor dot, vertical stem, and symmetrical
       baseline rule over a wide feathered radial scrim and tight
       optical glyph shadow (4x Region of Interest (ROI) Lanczos
       supersampling).
     - Tuned per-scene `cue_scrim` opacity (`48` for the smooth cream
       wall in `harley-street-clinic`; `195` over the illuminated
       skyline in `canary-wharf-night`) so contrast remains crisp
       without a visible background smudge.
     - Re-encoded all five desktop Quad High Definition (QHD) and five
       mobile MP4s (all under `3.5 MB` desktop / `1.5 MB` mobile),
       bumped cache-busters to `?v=13` desktop, `?v=12` mobile, and
       `js/app.js?v=20261229z`, and updated
       `docs/HERO_VIDEO_PIPELINE.md`.

108. **Move interactive Hardware Tour to top of main body
     (30 December 2026):**
     - Moved `#hardware-tour` inside `<main id="top">` so it opens
       immediately beneath the intro video and docked header, ahead of
       `.hero-section--sheet`, with `loading="eager"` on
       `img/hardware-appliance-tour.webp?v=1` and an upward
       `.hero-tour-link` arrow (`&uarr;`).
     - Updated `.hardware-tour` in `css/styles.css?v=45` to use
       `var(--bg-primary)` (replacing undefined `var(--bg-paper)`), a
       bottom hairline divider, and matching desktop/mobile vertical
       padding.
     - Updated `docs/HERO_VIDEO_PIPELINE.md` (Section 6 and Section 7
       item 26).

109. **Upgrade boxless LOCAL AI callout contrast over complex scenes
     (30 December 2026):**
     - Upgraded `_apply_device_cue()` in `scripts/build_hero_demo.py`
       with `Inter-SemiBold.otf` (`FONT_EDITORIAL`, `16.5` desktop /
       `12.2` mobile), feathered local optical bokeh (scaled by
       `fill_a * cue_alpha` so backgrounds sharpen cleanly before the
       whip-pan), a dual-layer feathered atmospheric scrim, a
       three-layer optical glyph shadow for light ink, and a dark-slate
       plus burnished-gold variant (`cue_tone: "dark"`) for sunlit
       plaster (`city-office`, `harley-street-clinic`).
     - Re-encoded `city-office` (`2788 KB` desktop, `532 KB` mobile)
       and `canary-wharf-night` (`3324 KB` desktop, `612 KB` mobile)
       at `?v=14` desktop / `?v=13` mobile (both verified via `ffprobe`
       and `t = 2.0s` / `t = 3.4s` frames). The remaining three scenes
       remain on `?v=13` / `?v=12` per operator instruction ("Just do
       one scene") and can be re-encoded on demand.

110. **Add sticky left section rail to homepage & fix footer stacking
     (30 December 2026):**
     - Added `<nav class="home-rail" aria-label="Page sections">` to
       `index.html` mirroring `/features/`'s `.feat-rail` (right-aligned
       labels, `2px` Antique Gold active rule) linking to Hardware,
       Overview (`#overview`), How It Works, Founder, Morning Screen,
       Pricing, Questions, and Contact.
     - Styled `.home-rail` in `css/styles.css?v=46` (desktop
       `>= 1280px` only, hidden on mobile, clean left gutter reserve so
       Warm Paper content never overlaps) and wired `initHomeRail()` in
       `js/app.js?v=20261230a` with scroll-spy visibility hiding over
       the intro cinema film and footer.
     - Added `position: relative; z-index: 20;` on
       `.page-home .site-footer` so the pinned `#cinema-top` video
       (`z-index: 1`) never paints over the footer.

111. **Complete boxless LOCAL AI contrast re-encode across all five scenes
     (30 December 2026):**
     - Re-encoded the remaining three hero scenes (`hampstead-garden`:
       `3240 KB` desktop / `920 KB` mobile; `mayfair-evening`:
       `3188 KB` desktop / `680 KB` mobile; `harley-street-clinic`:
       `2948 KB` desktop / `532 KB` mobile) using the upgraded boxless
       `LOCAL AI · OFFLINE` contrast parameters in
       `scripts/build_hero_demo.py`.
     - Verified H.264 `24` frames per second (fps) output via `ffprobe`
       and inspected `t = 2.0s` (desktop and mobile) plus `t = 3.4s`
       (desktop) frames for all three scenes; unified all five scenes
       on `?v=14` desktop / `?v=13` mobile in `index.html`.

112. **Unify shared CSS cache-buster & harden responsive checker
     (30 December 2026):**
     - Updated `css/styles.css` query strings across all 36 subpage HTML
       files (`?v=21`, `?v=27`, `?v=4`) to `?v=46` so visitors reuse the
       same cached stylesheet already loaded by `index.html`.
     - Upgraded `scripts/verify_responsive.py` with an optional
       Playwright Chromium fast path (`_check_playwright_overflow`)
       ahead of the raw Chrome DevTools Protocol (CDP) fallback, added
       `--disable-dev-shm-usage` / `--remote-allow-origins=*`, and
       switched profile cleanup to `shutil.rmtree(..., ignore_errors=True)`.

113. **Synchronise architecture, README, and pipeline documentation
     (30 December 2026):**
     - Updated `docs/ARCHITECTURE.md` (Section 3) to reflect Two-Shot
       Architectural Cinema, the boxless contrast upgrade, the
       interactive Hardware Tour, the eight-section homepage, the
       sticky desktop left rail (`.home-rail`), and footer stacking.
     - Updated `README.md` with the Hardware Tour, left section rail,
       `scripts/verify_responsive.py` quick-start check, and current
       hero video rebuild command.
     - Updated `docs/HERO_VIDEO_PIPELINE.md` (Section 6 and Section 7
       item 27) with unified `?v=14` / `?v=13` versions and all five
       verified MP4 sizes.

114. **Move hero Example Picker to left Floating Chapter Rail
     (30 December 2026):**
     - Replaced the bottom-centre pill selector (which overlapped the
       zoomed-in monitor bezel and prompt bar on `1366x660` and
       `1440x740` laptop viewports) with a `176px` vertical frosted
       obsidian-slate chapter rail docked on the left margin
       (`left: 1.15rem; top: 50%`), featuring numbered `01`–`05`
       chapters and a `2px` Champagne Gold active left accent bar.
     - Hides cleanly on narrow, tall, or short viewports
       (`max-width: 1099px`, `max-aspect-ratio: 4/3`, or
       `max-height: 480px`), deferring to `#bridge-scene-select` below
       the film.
     - Unified `css/styles.css?v=47` across `index.html` and all 36
       subpage HTML files, and verified live zoomed-in end frames on
       `1366x660`, `1440x740`, and `1920x930` plus hidden rail on
       `1024x768` and `390x844`.

115. **Scale up mobile LOCAL AI callout across all five scenes
     (30 December 2026):**
     - Enlarged the mobile-only branch of `_apply_device_cue()` in
       `scripts/build_hero_demo.py` to `21px` `Inter-SemiBold` (`0.15`
       tracking, `1.8px` hairline rule, `3.2px` dot, proportionally
       padded bokeh and scrim) while leaving desktop geometry unchanged.
     - Re-encoded all five `540x960` mobile MP4s (`--mobile-only`,
       H.264 `24` frames per second (fps)): `city-office` `536 KB`,
       `canary-wharf-night` `628 KB`, `hampstead-garden` `928 KB`,
       `mayfair-evening` `688 KB`, and `harley-street-clinic` `536 KB`.
     - Verified all five `t = 2.0s` mobile frames visually and bumped
       mobile hero query strings to `?v=14` (`js/app.js?v=20261230b`).

116. **Site-wide mobile aesthetic audit & refinements
     (30 December 2026):**
     - Promoted the sleek `103px` 12-column two-row mobile header
       (exact 50/50 `42px` row-2 pills) across all 36 pages with action
       buttons using `.site-header__inner:has(.site-header__actions)`,
       reclaiming `62px` of above-the-fold height on subpages while
       leaving `/privacy-policy/` untouched.
     - Fixed `.digest-badge` inline wrapping and rounded multi-line
       `.eyebrow` pills, corrected homepage mobile `<h1>` (`31.2px`)
       vs. `<h2>` (`25.6px`) hierarchy, made `.hero-actions` buttons
       full-width on `<= 560px`, added footer link touch padding, and
       tightened mobile vertical spacing in `features/features.css?v=2`.
     - Unified `css/styles.css?v=48` across all 37 HTML files and
       verified at `390x844` and `360x800` with `0` horizontal overflow.

117. **Upgrade City of London (`city-office`) hero via hybrid 4K
     pipeline (30 December 2026):**
     - Replaced all three `city-office` source masters with
       photographic London-accurate plates generated via OpenRouter's
       Unified Image Application Programming Interface (API):
       `openai/gpt-image-2.6-sunburst` composition locked with
       `google/gemini-nano-banana-3` native `4K` (`5440x3060` desktop)
       and `2K` (`1530x2720` mobile).
     - Updated screen, hardware box, and Light-Emitting Diode (LED)
       coordinates plus `act1_breath: 0.0`, `cue_tone: "light"`,
       `cue_scrim: 185`, and `desk_crf: 24` in
       `scripts/build_hero_demo.py`.
     - Re-encoded `img/hero-office-desktop.mp4` (`3114 KB`,
       `2560x1440`), `img/hero-office-mobile.mp4` (`866 KB`,
       `540x960`), and both WebP posters (`?v=15`,
       `js/app.js?v=20261230c`), and updated
       `docs/HERO_VIDEO_PIPELINE.md` (Section 7 item 30).

118. **Rebuild warm clear-sky `city-office` & fix mobile Act-1 blur
     bands (30 December 2026):**
     - Replaced overcast pale `city-office` masters with warm
       golden-sunlit clear-blue-sky City of London plates via
       OpenRouter (`openai/gpt-image-2.6-sunburst` to
       `google/gemini-nano-banana-3`, native `4K`/`2K`), including a
       dedicated full-bleed `9:16` mobile Act-1 plate
       (`city_office_hw_mob_4x.png`).
     - Added native `mob_hw_base` edge-to-edge rendering in
       `comp_hw_mob()` inside `scripts/build_hero_demo.py`, removing
       blurred top and bottom letterbox bands on mobile portrait.
     - Re-encoded `img/hero-office-desktop.mp4` (`3417.0 KB`,
       `2560x1440`), `img/hero-office-mobile.mp4` (`1032.1 KB`,
       `540x960`), and both WebP posters (`?v=16`,
       `js/app.js?v=20261230d`), and updated
       `docs/HERO_VIDEO_PIPELINE.md` (Section 7 item 31).

119. **Natural daylight `city-office` & zero-blur editorial straight
     cut (30 December 2026):**
     - Relit all four `city-office` plates (`5440x3060` desktop,
       `1530x2720` mobile) to realistic `10:30 AM` clear-sky London
       daylight via OpenRouter (`google/gemini-nano-banana-3`),
       removing orange sunset glare and over-warm tones while keeping
       the other four scenes untouched.
     - Replaced `_whip_pan_frame()` inside
       `_build_two_shot_city_videos()` only with the recommended
       `150`-frame (`6.25 s`) zero-blur editorial straight cut, still
       workstation hold with subtle amber Light-Emitting Diode (LED)
       hand-off, `18`-frame stationary monitor wake, `36`-frame quintic
       `smootherstep` approach, and clean post-zoom mobile UI handover.
     - Added `SCENE_BEAT_TIMINGS["city-office"]` (`b1: 3.75`,
       `b2: 8.25`, `z: 6.25`) in `js/app.js?v=20261230e`, bumped
       `city-office` assets to `?v=17` (`2908.8 KB` desktop,
       `905.2 KB` mobile, `10.375 s`), and updated
       `docs/HERO_VIDEO_PIPELINE.md` (Section 7 item 32).

120. **Redesign `city-office` with bespoke hardware, optical-centre
     Act 1 & calm skyline bokeh (30 December 2026):**
     - Replaced the plain brushed-silver slab with a bespoke satin
       dark-bronze, fluted smoked-walnut, and brushed-brass appliance
       designed via Google AI Pro and rendered across four matched
       native `4K`/`2K` plates via OpenRouter
       (`google/gemini-nano-banana-3`, `10:30 AM` clear daylight,
       creamy `f/1.8` skyline bokeh), keeping the other four scenes
       untouched.
     - Centred the appliance optically in Act 1 and coordinated Act 2
       with a stitched dark-espresso leather mat, dark-bronze studio
       display, executive mechanical keyboard with brass rotary dial,
       and sculpted mouse with brass scroll wheel.
     - Re-encoded `city-office` with the zero-blur editorial straight
       cut (`1936.6 KB` desktop, `563.0 KB` mobile, `10.375 s`;
       `?v=18`, `js/app.js?v=20261230f`), updated `alt` copy, and
       updated `docs/HERO_VIDEO_PIPELINE.md` (Section 7 item 33).

121. **Real `4K` City of London backdrop & hero builder acceleration
     (`city-office`, 30 December 2026):**
     - Replaced the synthetic skyline behind all four `city-office`
       window panes with a real `4032x3024` City of London photograph
       by Matt Brown (5 October 2024, Creative Commons Attribution 2.0
       (`CC BY 2.0`), zero AI regeneration) via deterministic Pillow
       and NumPy compositing with linear-light circular disc bokeh,
       exact outer masks for appliance lid, monitor bezel, tapered
       stand, and ceramic mug rim, and a discreet footer credit in
       `index.html`.
     - Added static Act-1/Act-2 plate caching, `4`-core
       `ThreadPoolExecutor` zoom rendering, and optional `--fast` Intel
       Video Acceleration Application Programming Interface (VA-API)
       encoding (`h264_vaapi` on `/dev/dri/renderD128`) in
       `scripts/build_hero_demo.py` while keeping `libx264 -preset
       slow` for production (`2m42s` vs. `3m39s` baseline).
     - Re-encoded `city-office` (`1738.5 KB` desktop `2560x1440` Quad
       High Definition (QHD), `144.8 KB` poster; `604.0 KB` mobile
       `540x960`, `38.3 KB` poster; `24` frames per second (fps),
       `10.375 s`; `?v=19`, `js/app.js?v=20261230g`), leaving the
       other four scenes untouched, and updated
       `docs/HERO_VIDEO_PIPELINE.md` (Section 7 item 34).

122. **Full `i3-9100T` hero builder optimisation & `city-office` v20
     handover (30 December 2026):**
     - Added thread-safe Region of Interest (ROI) LRU caches to
       `_apply_box_glow()` and `_apply_device_cue()`, an asynchronous
       `_AsyncFrameWriter` queue overlapping Pillow and `ffmpeg`, and
       `4`-core `ThreadPoolExecutor` rendering across Act 1, Act 2
       wake, Act 3 zoom, and Act 4 User Interface (UI) frames in
       `scripts/build_hero_demo.py`.
     - Benchmarked single-scene `city-office` builds down from `3m39s`
       baseline to **`32.9 s`** (`--fast` Intel Video Acceleration
       Application Programming Interface (VA-API), `6.6x` speedup) and
       **`38.4 s`** (production `libx264 -preset slow`, `5.7x`
       speedup) with zero visual regression.
     - Updated `docs/HERO_VIDEO_PIPELINE.md` (Section 7 item 35) and
       wrote `docs/CITY_OFFICE_V20_HANDOVER.md` for the next session
       to regenerate and critique `city-office` (`?v=20`). Also masked
       `kay-mail.service` (plus `start_kay_demo.sh` guard `9f9a8f9` in
       `wazzuck/kay`) and `kay-fara.service` (deleted weights, saving
       `3.31 GiB` disk).
123. **`city-office` `?v=20` low-desk regeneration (30 December
     2026):**
     - Regenerated the four `city-office` plates (low walnut desk at
       about `83%` desktop and `78%` mobile, locked Act 1/Act 2
       cameras, mullions within `0.05%`) and composited the real
       `CC BY 2.0` City of London photograph into the window glass
       with calibrated highlights and a sky-only saturation lift.
     - Updated `DESK_SCR/BOX/LED`, `MOB_SCR/BOX/LED`, `TWO_SHOT_SCENES`
       boxes and cue settings (`cue_scrim` `115`, `cue_blur` `3.0`)
       in `scripts/build_hero_demo.py`; production `city-office`
       build took `39 s`. Rebuilt desktop and mobile assets, bumped
       `?v=19` to `?v=20` (`js/app.js?v=20261230i`), and updated
       `docs/HERO_VIDEO_PIPELINE.md` (Section 7 item 36).
124. **`city-office` `?v=21` elevated-skyline regeneration (30
     December 2026):**
     - Replaced the ground-level skyline with an elevated St Paul's
       Cathedral photograph (LittleRoamingChief, `CC BY 2.0`), trimmed
       to remove low-rise foreground.
     - Generated four new office plates with
       `openai/gpt-5.4-image-2` via OpenRouter using the trimmed photo
       as backdrop, upscaled with Real-ESRGAN, remeasured screen,
       appliance and LED coordinates, and updated
       `scripts/build_hero_demo.py`.
     - Rebuilt `1854.6 KB` desktop and `823.6 KB` mobile assets
       (`38 s`), bumped `?v=20` to `?v=21`
       (`js/app.js?v=20261230j`), updated footer attribution and
       `docs/HERO_VIDEO_PIPELINE.md` (Section 7 item 37).
125. **`city-office` `?v=22` transition and screen-edge fix (30
     December 2026):**
     - Replaced the Act 1/Act 2 straight cut with the same 8-frame
       directional whip-pan used by the other four scenes.
     - Corrected the UI paste to the inner monitor rectangle inside
       the bezel groove and added rounded-corner clipping.
     - Rebuilt assets (`2201.4 KB` desktop, `956.1 KB` mobile),
       bumped `?v=21` to `?v=22` (`js/app.js?v=20261230k`), and
       updated `docs/HERO_VIDEO_PIPELINE.md` (Section 7 item 38).
126. **`city-office` `?v=23` straight-verticals skyline fix (30
     December 2026):**
     - Replaced the repainted, upscaled skyline (whose facade lines
       warped visibly in the zoom) with the exact approved St Paul's
       photograph composited into the v21 office plates at full
       resolution.
     - Rebuilt assets (`1722.3 KB` desktop, `630.4 KB` mobile),
       bumped `?v=22` to `?v=23` (`js/app.js?v=20261230l`), and
       updated `docs/HERO_VIDEO_PIPELINE.md` (Section 7 item 39).
127. **`city-office` `?v=24` revert with straight verticals (30
     December 2026):**
     - Reverted the skyline to the liked OpenAI-generated v21
       plates, upscaled with plain Lanczos and mild `UnsharpMask`
       instead of Real-ESRGAN (which caused the warped verticals).
     - Kept the `?v=22` whip-pan transition and bezel screen fit.
     - Rebuilt assets (`1976.9 KB` desktop, `899.7 KB` mobile),
       bumped `?v=23` to `?v=24` (`js/app.js?v=20261230m`), and
       updated `docs/HERO_VIDEO_PIPELINE.md` (Section 7 item 40).
128. **`city-office` `?v=25` native-resolution skyline finish (30
     December 2026):**
     - Finished the liked OpenAI-generated plates to native `4K`/`2K`
       with `google/gemini-nano-banana-3` via OpenRouter so the
       desktop zoom is sharp (previously only `1536x864` stretched
       to `2560x1440`).
     - Kept the `?v=22` whip-pan and bezel screen fit; adjusted
       `DESK_SCR` by ~1 px logical to match the inner bezel groove.
     - Rebuilt assets (`2085.1 KB` desktop, `872.4 KB` mobile),
       bumped `?v=24` to `?v=25` (`js/app.js?v=20261230n`), and
       updated `docs/HERO_VIDEO_PIPELINE.md` (Section 7 item 41).
129. **`city-office` `?v=26` layered photo background (30 December
     2026):**
     - Placed the original high-quality St Paul's photograph in the
       background, scaled to match the liked composition, with the
       AI-generated office matted out and layered in front (desktop
       native `4K` foregrounds, mobile Act 2 native `2K`).
     - Kept the whip-pan transition and bezel screen fit; rebuilt
       assets (`2012.7 KB` desktop, `656.4 KB` mobile), bumped
       `?v=25` to `?v=26` (`js/app.js?v=20261230o`), updated footer
       attribution and `docs/HERO_VIDEO_PIPELINE.md` item 42.
130. **`city-office` `?v=27` eye-level horizon and plumb-vertical fix (31
     December 2026):**
     - Selected Martin Pettitt's `The Shard, The View From The Viewing
       Platform` photograph (`6000x4000`, Creative Commons
       Attribution 2.0 (`CC BY 2.0`)), shot from The Shard viewing
       platform at about `244 m` with natural blue sky and white
       clouds, replacing the low-elevation St Paul's backdrop; zero
       Artificial Intelligence (AI) regeneration over the photo and
       `$0` OpenRouter spend (fully offline local compositing).
       Rejected the Horizon 22 Shard candidate for its twin-spire
       stitch ghost and hazy sky.
     - Kept exact `?v=25` foreground office plates and `?v=26` alpha
       masks so all monitor, appliance and light-emitting diode (LED)
       overlay coordinates in `scripts/build_hero_demo.py` are
       unchanged. Rectified roll and vertical vanishing point and
       locked the distant horizon to `48.92%` desktop and `49.01%`
       mobile.
     - Measured horizon-to-desk vanishing-point gap fell from `29%`
       to `0.47%` (gate `<= 4%`); rectangular tower vertical lean
       `0.584°` (gate `<= 1°`); glass sky 98th percentile below
       `190/255`; `verify_v27.py` passed independently.
     - Rebuilt only `city-office` assets (`2333.4 KB` desktop
       `2560x1440` and `725.2 KB` mobile `540x960`, 24 frames per
       second, `10.375 s`); bumped `?v=26` to `?v=27`
       (`js/app.js?v=20261231a`), updated footer photograph
       attribution with change note and `docs/HERO_VIDEO_PIPELINE.md`
       item 43; other four scenes untouched. Verified live browser
       frames at `1920x930` and `390x664` with `0 px` horizontal
       overflow; `verify_site.py` and `verify_no_private_data.py`
       pass (legal compliance gates 1 and 4 pass; gates 2 and 3 are
       pre-existing environment failures on clean `main` because
       `~/practice-vault/` is absent on this host).

131. **Google AI credits to OpenCode handover document
     (31 December 2026):**
     - Added `docs/GOOGLE_CREDITS_OPENCODE_HANDOVER.md`, a
       self-contained handover for the next Artificial
       Intelligence (AI) session: the Welcome credit is
       excluded from Gemini API and Vertex AI, the Google
       Developer Program monthly credit (£7.63) is eligible
       for paid keys, both existing keys are Free tier, and
       the steps are to upgrade one project to paid Tier 1,
       load the minimum Prepay balance, and connect the paid
       key in OpenCode. No full API key or payment detail
       is recorded (key suffixes and project names only);
       the operator instructed the commit of this document.

132. **`city-office` `?v=28` Nano Banana close City skyline (31 December
     2026):**
     - Operator rejected item `130`'s `?v=27` real-photo backdrop as
       too zoomed out; superseded by a new close City of London
       skyline generated with Nano Banana
       (`google/gemini-nano-banana-3` via OpenRouter), styled to sit
       consistently alongside `canary-wharf-night`,
       `hampstead-garden`, `mayfair-evening` and
       `harley-street-clinic`.
     - Generated two pure unobstructed skyline plates (`4K` desktop
       `5440x3060`, `2K` mobile `1530x2720`) and composited the exact
       `?v=25` clean foregrounds with `?v=26` alpha masks — no
       object-box patching, identical background within each act pair
       (maximum difference `0` outside masks), builder overlay
       coordinates unchanged (`scripts/build_hero_demo.py`
       untouched). Total OpenRouter generation cost for all
       accepted and derivation plates plus the two pure skyline
       plates was `$0.6531` after top-up (seven earlier
       pre-authorisation `402` responses cost `$0`); final balance
       `$10.0281`.
     - Verified gates (`verify_v28.py` independent re-run pass):
       horizon `48.92%` desktop and `49.01%` mobile, gap to Act 2
       desk vanishing point `0.17%` (gate `<= 4%`), rectangular
       tower vertical median lean `<= 0.37°` (mullions `~0.034°`),
       glass sky 98th percentile `<= 207/255`.
     - Rebuilt `city-office` only (`2431.1 KB` desktop `2560x1440`
       and `857.7 KB` mobile `540x960`, 24 frames per second,
       `10.375 s`); bumped to `?v=28` (`js/app.js?v=20261231b`),
       updated `alt` text and the footer Artificial Intelligence
       (AI) visualisation note, and logged
       `docs/HERO_VIDEO_PIPELINE.md` item 44; the other four scenes
       are untouched.
     - Live Chromium checks at `1920x930` and `390x664` pass
       (`0 px` horizontal overflow); `verify_site.py` and
       `verify_no_private_data.py` pass.

133. **`city-office` `?v=29` mobile Act 1 sky-trim and image consistency rules
     (31 December 2026):**
     - Operator noted mobile Act 1 Artificial Intelligence (AI)
       appliance box looked small (`8%` height, `35.7%` width) under
       too much blank sky compared with other examples, and
       instructed to trim out the sky and document per-image
       consistency rules. Cropped mobile Act 1 master to its clean
       centre glass pane (`x=326..1196`, top `y=960`) to `1530x2720`;
       `mob_hw_box` and `mob_hw_led` remapped exactly (`(140.77,
       953.26, 616.09, 1143.56)` and `(188.57, 1085.35)`).
     - Resulting box prominence: width `62.8%`, height `14.1%`,
       dead-centred (`50.06%`), skyline onset `4.30%` from top instead
       of `25.03%` sky field; `LOCAL AI · OFFLINE` callout and
       light-emitting diode glow verified aligned in live Chromium
       frames. Rebuilt mobile only (`--mobile-only`, `9.1 s`) so desktop
       video and poster bytes are unchanged; mobile MP4 `879.2 KB`
       (`540x960`, 24 frames per second, `10.375 s`). Bumped
       `city-office` URLs to `?v=29` (`js/app.js?v=20261231c`).
     - Desktop consistency check across all five installed desktop
       MP4s (`t=1.5 s` and `t=4.72 s` frames): desktop Act 1 `hw_box`
       height `15.3%` matches `hampstead-garden`'s low-profile hero and
       desktop Act 2 matches set grammar, so desktop image deliberately
       unchanged (full-height glazed suite recorded as allowed scene
       signature in rulebook).
     - Added `docs/HERO_IMAGE_CONSISTENCY_RULES.md` (four image roles,
       cross-pair and constant-sync rules, failure register),
       executable `scripts/verify_hero_image_consistency.py`
       (positive control pass on trimmed master, negative control
       exit `1` on pre-trim master), binding policy 5 in
       `AGENTS.local.md`, `docs/ARCHITECTURE.md` inventory rows and
       `docs/HERO_VIDEO_PIPELINE.md` item `45.`. `verify_site.py`,
       `verify_no_private_data.py` and checker pass; task worktree and
       branch removed at close-out.

134. **Mobile Act 1 blur bands removed on other four scenes (31
     December 2026):**
     - Operator asked to remove the distracting blur bands at
       the tops and bottoms of the other four examples' mobile
       Act 1 frames. Root cause: those scenes had no native
       portrait Act 1 plate, so the builder feathered a desktop
       slice over a blurred, darkened room backdrop.
     - Generated four native `9:16` portrait plates with Nano
       Banana (`google/gemini-nano-banana-3`, `$0.2568` total
       spend, final balance `$9.7713`), then removed Nano
       Banana's remaining dark desk-lip rows via exact `9:16`
       deterministic crops (zero stretch, zero extra cost) and
       hand-verified `mob_hw_box` and `mob_hw_led` overlays.
       Wired `mob_hw_base` and measured coordinates for the four
       scenes in `scripts/build_hero_demo.py` (fixing a
       pre-existing latent `mob_hw_static` `NameError` and making
       cue bokeh cache keys scene-unique).
     - Rebuilt mobile only (`634.6 KB` canary, `978.7 KB`
       hampstead, `746.4 KB` mayfair, `563.4 KB` harley, all
       `540x960` at 24 frames per second, durations unchanged
       from prior cuts); `city-office` and all desktop files
       unchanged. Bumped only the eight mobile URLs from
       `?v=14` to `?v=15` in `index.html`.
     - Updated `docs/HERO_IMAGE_CONSISTENCY_RULES.md` (native
       full-bleed portraits mandatory for all five scenes;
       top/bottom blur and lip bands prohibited), extended
       `scripts/verify_hero_image_consistency.py` with
       cross-scene box gates and a blurred-backdrop
       mean-absolute-difference gate (`>= 20.0`), and logged
       `docs/HERO_VIDEO_PIPELINE.md` item `46.`. Checker
       passes all five scenes and fails both negative
       controls; Chromium checks confirm sharp tops and
       bottoms, light-emitting diode (LED) glow on physical
       LEDs, legible callouts and `0 px` overflow.
       `STATUS.md` updated on `main` at close-out.

135. **Mobile headline fixed near box through Act 2 (31 December 2026):**
     - Operator noted the top-pinned mobile headline created a
       second focal point far from the box at the bottom, then
       asked to keep the text in the same place through Act 2
       as an overlay that disappears before the interaction
       animation, so the reader's eyes never shift.
     - Pure overlay change (`js/app.js`, `css/styles.css`; zero
       video or poster files changed): on portrait and mobile
       viewports the opening headline "Local private AI on your
       desk." sits 10 pixels above `LOCAL AI · OFFLINE` and stays
       at the exact same pixel position through Act 2 (measured
       0.00 px drift, no beat swaps), then fades over 0.5 s
       ending at `activeTimings.z - 0.2` (6.05 s city-office,
       5.30 s others), invisible before the screen cursor and
       query typing. Opacity is derived purely from
       `currentTime`, so replay and scrubbing behave
       deterministically.
     - Desktop cadence unchanged pending operator review;
       stylesheet and script cache tags bumped to
       `styles.css?v=49` and `js/app.js?v=20261231d` in
       `index.html`, while all media version tags stay
       unchanged.
     - Added headline map and offset sync gates to
       `scripts/verify_hero_image_consistency.py` (positive
       and negative tests pass), updated
       `docs/HERO_IMAGE_CONSISTENCY_RULES.md` and
       `docs/HERO_VIDEO_PIPELINE.md` item `47.`. Independent
       main-session Chromium checks on all five mobile scenes
       passed (0.00 px position drift, opacity 0 at fade end,
       0 px overflow, zero page errors), and `verify_site.py`
       and `verify_no_private_data.py` pass.

136. **Critique fixes: mobile headline wake fade, Harley
     contrast and disclosure (31 December 2026):**
     - Four independent design critiques (brand trust, visual
       hierarchy, mobile motion, accessibility) scored the
       opener `5-6/10` and converged on a ship-blocking mobile
       defect: the fixed near-box headline held through Act 2
       sat white-on-white across the waking monitor in
       canary-wharf/hampstead, while harley-street's white
       headline was illegible on cream panelling and the
       travelling gradient scrim read as a smudge band.
       Operator approved P0+P1 fixes.
     - Mobile overlay treatment now fades during the wake
       (`5.55-6.05 s` replaced by wake windows ending `4.71 s`
       city-office / `4.29 s` others) with position unchanged
       (`0.00 px` measured drift Act 1 to wake probe), reaching
       opacity `0` before zoom handover, cursor frames and
       query typing. Localised pill scrim replaces the
       travelling radial band; harley-street gets dark ink on a
       pale pill matching its baked cue tone.
     - Edge paths tidied in the same change: reduced-motion
       visitors now see the static poster and opening headline
       instead of no hero, poster fallback groups the headline
       using poster geometry, a visually-hidden film-text
       summary serves screen readers, short-landscape opener
       height is capped so controls stay in frame, and the
       headline may wrap instead of clipping under text zoom.
       Footer disclosure now covers all generated office scenes
       and city alt text says "generated ... visualisation".
     - Pure overlay/docs change with zero video or poster
       binaries changed (stylesheet and script cache tags
       `styles.css?v=50` and `js/app.js?v=20261231e` only);
       desktop cadence unchanged pending operator review.
       Extended `scripts/verify_hero_image_consistency.py`
       (wake-fade sync and presence checks with negative
       controls), updated
       `docs/HERO_IMAGE_CONSISTENCY_RULES.md` and
       `docs/HERO_VIDEO_PIPELINE.md` item `48.`. Independent
       main-session Chromium checks pass on all five scenes plus
       reduced-motion and poster fallback; `verify_site.py`,
       `verify_no_private_data.py` and the consistency checker
       pass.

137. **Act 1 dead space trimmed on mobile and reviewed scenes on desktop
     (31 December 2026):**
     - Operator reported too much dead space above the
       focal point on mobile and asked for less
       distraction plus a desktop review; separately
       flagged the pale white pill behind the Harley
       headline as a distracting white text box
       inconsistent with the rest.
     - Mobile Act 1 masters trimmed with exact `9:16`
       crops centred on each box (canary `y0=700`,
       hampstead `790`, mayfair `300`, harley `110`;
       city-office deliberately uncropped as already
       sky-trimmed with tower peak ~4% from top),
       resized back to `1530x2720` with
       `mob_hw_box`/`mob_hw_led` and the script box-top
       map remapped by the crop transform. Box tops
       now `55.0-74.5%` (was up to `81.9%`) with heights
       `19.7-35.0%`; only mobile videos rebuilt for
       those four scenes.
     - Desktop review across all five Act 1 plates:
       cropped only city-office and hampstead-garden
       desktop masters (box tops were `71.8%`/`71.7%`,
       now `67.6%`/`67.4%`); canary-wharf, mayfair and
       harley left uncropped with measurements recorded
       (tops `60.9%`/`54.5%`/`47.0%`, frames already
       filled). Desktop videos rebuilt only for the two
       cropped scenes; all durations preserved and
       untouched assets byte-identical. Also fixed a
       latent desktop cue-cache variable bug and made
       its key scene-unique (single-scene rebuild
       hash-identical).
     - Harley headline pale pill fill removed entirely
       (dark ink with soft pale halo only, transparent
       background confirmed live) for consistency with
       its scrim-0 baked cue; other scenes keep subtle
       dark pills. Checker gained dead-space top gates
       and harley no-fill assertions; rules/pipeline
       item `49` updated. Independent main-session
       Chromium spot checks pass (headline gaps ~10
       pixels, Harley transparent background, `0`
       pixels overflow); site, private-data and
       consistency checks pass.

138. **All headline text one colour in every scene
     (31 December 2026):**
     - Operator instructed that all headline text be
       the same colour, noting the recently changed
       Harley box had black text when the others are
       white.
     - Retired the Harley dark-ink headline variant
       entirely (script class and stylesheet rule
       removed): every scene's HTML headline is now
       the shared near-white (`#f8f7f3`) on the shared
       dark translucent pill, so Harley stays legible
       on its cream wall from the pill behind white
       text with no pale fill returning. Baked
       `LOCAL AI - OFFLINE` caption tone may still
       adapt per scene for legibility; the one-colour
       rule governs the HTML headline (recorded in
       `docs/HERO_IMAGE_CONSISTENCY_RULES.md` section
       5.3).
     - Pure overlay change with zero media binaries
       changed (cache tags `styles.css?v=52` and
       `js/app.js?v=20261231g` only); desktop cadence
       and colours unchanged. Checker now fails if
       the dark variant returns or the shared
       pill/base colour changes (positive and
       negative tests pass); independent main-session
       Chromium spot checks confirm identical
       computed colour and pill background on
       city-office and harley-street-clinic with
       `0 px` overflow. `verify_site.py`,
       `verify_no_private_data.py` and the consistency
       checker pass; logged in
       `docs/HERO_VIDEO_PIPELINE.md` item `50.`.

139. **Desktop Act 1 headline brought into centre view near the box
     (31 December 2026):**
     - Operator asked for desktop images to have text
       brought into the centre view as well; desktop
       review found the same split focal problem as
       mobile had (top-pinned headline far above the
       appliance box at bottom), while desktop box
       prominence itself already matched the other
       scenes so no desktop images were recropped.
     - Desktop beat 0 now sits ten pixels above the
       baked `LOCAL AI - OFFLINE` capitals using
       per-scene desktop box tops
       (`ACT1_DESKTOP_BOX_TOP_MP4`, cap offset `124.11`
       pixels) with the same one-colour white text and
       shared dark pill as mobile. Position is held
       pixel-fixed through the whip-pan and fades during
       the monitor wake (ending `4.71 s` city-office and
       `4.29 s` others); beats 1 and 2 then resume at
       the top for the zoom and final answer, so desktop
       selling-point cadence after the wake is unchanged
       apart from beat 1 starting at fade end instead of
       mid-wake.
     - Pure script change with zero media binaries
       changed (cache tag `js/app.js?v=20261231h` only;
       stylesheet stays `styles.css?v=52`). Poster
       fallback groups the headline over the static
       plate, resize across the mobile/desktop
       breakpoint recomputes cleanly with no stale
       state, and mobile grouping/fade behaviour is
       unchanged.
     - Documented in
       `docs/HERO_IMAGE_CONSISTENCY_RULES.md` and
       `docs/HERO_VIDEO_PIPELINE.md` item `51.`, with
       desktop map/offset sync gates added to
       `scripts/verify_hero_image_consistency.py`.
       Independent main-session Chromium checks pass
       (desktop Act 1 headline centred above callout and
       box, beat 1 clean at top after fade, mobile
       regression unchanged, `0` pixels overflow, zero
       page errors) and site, private-data and
       consistency checks pass.

140. **City-office background warm saturation regrade (`?v=31`) (31 December
     2026):**
     - Operator reported that the city and St Paul's
       background lighting looked bleached out and
       colourless against the warm, vibrant foreground,
       and asked for it to look better while keeping
       high resolution.
     - Deterministic native-resolution regrade of the
       existing pure skyline plates (zero Artificial
       Intelligence (AI) regeneration or network spend;
       script `regrade_city_v31.py` in the hero-assets
       scratch): zoned grade with the sky at x1.00 and rooftops
       x1.30 saturation (luminance preserved),
       warm balance
       (Red x1.06, Blue x0.93, stronger below horizon),
       gentle rooftop contrast, softer highlight
       shoulder with
       a per-form exposure ladder (desktop x0.81,
       mobile x0.84) holding glass 98th percentile at
       or below 205, a warm-neutral veil replacing the
       cool veil, and mild clarity before the standard
       gentle blur. Same horizon lock (y1497 desktop,
       y1333 mobile), pair identity and foreground
       pixels unchanged.
     - Measured warmth restored where it was missing:
       desktop rooftops saturation 0.152 to 0.281 (now
       Red-Green-Blue (RGB) ordering R>G>B, warm) and
       mobile rooftops 0.149 to 0.249, with skies kept
       pale so towers stay separated from them (checker
       skyline onset restored to 4.30%); final glass
       p98 desktop [190,185,199] and mobile
       [193,184,191]. Pre-grade masters backed up at
       `upscaled_4x_bak_v31_pre_grade/`.
     - Rebuilt city-office only (desktop 2,637.4
       kilobytes, mobile 978.0 kilobytes, both 24
       frames per second for 10.375 s); bumped city
       desktop and mobile addresses to `?v=31` in
       `index.html` and `js/app.js` with script cache
       tag `js/app.js?v=20261231i`; the other four
       scenes were untouched. Documented in
       `docs/HERO_IMAGE_CONSISTENCY_RULES.md` section 7
       rule 4 and `docs/HERO_VIDEO_PIPELINE.md` item
       `52.`. Site, private-data and consistency
       checks pass.
141. **Resource-aware parallel scene builds in the hero builder (31 December
     2026):**
     - Full hero rebuilds ran scenes strictly sequentially
       even with idle host capacity (operator resource
       inspection during a rebuild: 4 cores, load about
       2.0, about 8 gibibytes of memory available).
     - `scripts/build_hero_demo.py` gains `--jobs` (default
       0 = auto): full rebuilds run up to two scene builds
       concurrently only when at least 4 cores, load below
       75 per cent of cores and at least 6 gibibytes of
       memory are available; a replayed log line records
       the decision; `--jobs 1` forces the previous
       sequential path and single-scene builds are
       unaffected. The cap rationale is recorded
       (per-scene thread pools and encoder threads already
       parallelise internally).
     - Verified: decision-table unit cases pass (auto pass,
       low-memory, high-load, two-core and single-task
       cases, plus explicit override); a smoke test of the
       harley-street and mayfair mobile builds ran 48.6 s
       sequential versus 28.8 s parallel (1.69 times), with
       identical dimensions and durations. Documented in
       `docs/HERO_IMAGE_CONSISTENCY_RULES.md` section 11 and
       `docs/HERO_VIDEO_PIPELINE.md` item `55.`. Site,
       private-data and consistency checks pass.

     142. **Act 1 scale matched to Act 2 on four scenes and canary focus
     bokeh
     (31 December 2026):**
     -  Operator approved city-office (`?v=31`/`?v=32`) and reported
     oversized Act 1 boxes on Lease Archive (`hampstead-garden`),
     Morning Briefing (`mayfair-evening`), Medical Reporting
     (`harley-street-clinic`) and earlier Canary Wharf, plus
     lumpy canary window blobs in the zoomed background; ordered
     immediate push to `main` for review later.
     -  Eight new Act 1 masters generated with Nano Banana locked to
     Act 2 camera/desk scale (spend USD 1.1409, final balance
     USD 8.6304), replacing the four non-city pairs. Frame-0
     box width ratios versus Act 2 are now `0.75–1.12x` (was
     `2.4–5x`), with per-scene push-in after a 0.42 s hold growing
     each box into a prominent view and the headline tracking
     above the callout. City-office untouched (`?v=32`).
     -  Canary focus-pull bokeh defocuses only the exterior outside
     the monitor bezel during zoom and push-in (`zoom` 0
     unchanged), with CRF tuned so all eight non-city videos sit
     below strict size caps (all `3,485,770` B or smaller desktop
     and `1,349,772` B or smaller mobile) with durations kept.
     Non-city URLs bumped to `?v=33`, script `?v=20261231k`.
     -  Rulebook scale-ratio and bokeh rules and checker gates
     updated (scale ratios vs Act 2, per-scene breath/centre map
     sync, master sizes from Act 2 room sizes), pipeline item `56`.
     Checker, site and private-data checks pass; pushed to `main`
     for operator review on port 9098 (now serving `main`).

143. **Non-city examples restored to `77652fe` for one-at-a-time critique
      (31 December 2026):**
      - Operator review of the scale-matched batch preferred
        `Accounts & FX` (`city-office`) and rejected the new
        versions for the other four examples. Restored the four
        non-city examples (canary, hampstead, mayfair, harley)
        to their exact pre-scale-match `77652fe` state: 16
        MP4/WebP files, 8 Act 1 master PNGs from backup, builder
        constants, script maps, checker and rulebook sync.
      - City-office masters, MP4s and posters verified
        byte-identical (`?v=32` unchanged); `?v=31` warm
        regrade and city headline grouping retained.
      - Fresh non-city cache tags `?v=18` (16 URLs) and script
        tag `js/app.js?v=20261231m` prevent browsers serving
        the reverted preview. Added a binding rulebook rule:
        scale or push-in changes are trialled one scene at a
        time on preview (logged as pipeline item `57.`).
        Checker, site and private-data checks pass.
144. **Canary Wharf night hero W3 4K + pair-matched Act 2 + single brief
     LED pulse (1 January 2027):**
     - Operator-approved W3 (`turn03_conversation_0.png`, 23.51%w hero
       scale, warm low-key night artificial lighting, LED on right side
       of front face, dimmed ceiling reflections) finished at 4K via
       chained Google Nano Banana 3 `upscale` (`previous_interaction_id`
       wire-verified on every step) into `canary_wharf_night_hw_hero_4x.png`
       (`5376×3024`). Pair-matched Act 2 built on the same background
       (monitor centred, matching appliance on the right) and finished
       at 4K into `canary_wharf_night_desktop_4x.png` (`5376×3024`).
     - Multi-turn anti-drift guardrails in code: `nb_hero_session.py`
       enforces auto-chaining before `build_request` (fixing the earlier
       build-before-guardrail bug that left requests unchained on the
       wire), `reject` blocks branching from rejected turns, and
       `verify_hero_lineage.py` (exit 0 on both 4K masters) verifies
       exact model output SHA-256, wire ancestry free of rejected turns
       and 3 distinct critic ACCEPT votes on the exact hash.
     - Single brief LED pulse in Act 1 AND Act 2 (`led_pulse_style:
       "single_brief"`, `led_glow_style: "pinpoint"`, `led_ripples: False`),
       one unimodal swell peaking in Act 1 at frame 22 and in Act 2 at
       frame 106 with calm settle — verified on encoded MP4 pixels and
       live Chromium at 1920×930 and 390×664.
     - Constants and cache-busters synced (`hw_box`, `hw_led`, `desk_scr`,
       `desk_box`, `desk_led`, `ACT1_DESKTOP_BOX_TOP_MP4` `978.1`, desktop
       `?v=34` URLs, `js/app.js?v=20270101a`); rebuilt only `--scene
       canary-wharf-night --desktop-only` (MP4 3,080,432 bytes, 10.125 s;
       mobile unchanged). `verify_hero_image_consistency.py`,
       `verify_site.py` and `verify_no_private_data.py` all pass.
       Full evidence in `docs/HERO_VIDEO_PIPELINE.md`.

145. **Canary Wharf smooth zoom and continuous rail whip-pan
     (1 January 2027, `?v=35`):**
     - Fixed non-smooth zoom reported on W3 installation by enabling
       `smooth_zoom` on `canary-wharf-night`: floating-point affine
       crops (`_crop_resize_float`, no integer PIL crop rounding), a
       true sliding rail whip-pan (`_whip_pan_continuous`, replacing
       the static crossfade-flash) and one continuous 46-frame
       smootherstep glide from wake into the 60% sweet-spot (halving
       peak travel from 86.5 to 42 px/frame).
     - Other scenes verified bit-identical; frame count and 10.125 s
       duration unchanged; `desk_crf` 29 keeps MP4 at 3.08 MB;
       desktop URLs bumped to `?v=35`, mobile unchanged.
     - `verify_hero_image_consistency.py` (`RESULT: PASS`),
       `verify_site.py` and `verify_no_private_data.py` pass.

146. **Morning Briefing (`mayfair-evening`) Act 1 hero scale reduced
     (`?v=36`, 1 January 2027):**
     - Operator approved M2 (`Yes that's better`) after reducing the
       oversized 37.65%w Act 1 box to 31.77%w (hero scale preserved,
       consistent with other non-St Paul's heroes). Generated via
       policy-7 multi-turn `converse` then chained 4K `upscale` on
       Google direct (`verify_hero_lineage.py` exit 0, 4 critic
       ACCEPTs on exact SHA-256, no Python compositing).
     - Updated `hw_box` `(463.25, 432.75, 890.25, 628.75)`, `hw_led`
       `(845.38, 497.72)`, `ACT1_DESKTOP_BOX_TOP_MP4` `824.29` and
       desktop `?v=36` URLs (`js/app.js?v=20270101b`); rebuilt Mayfair
       desktop only (MP4 3.35 MB); mobile unchanged.
     - `verify_hero_image_consistency.py`, `verify_site.py`,
       `verify_no_private_data.py` and live Chromium checks pass.

147. **Canary Wharf mobile corner-room replacement (`?v=36` mobile,
     1 January 2027):**
     - Replaced both corner-room / mismatched mobile masters with native
       9:16 2K (`1530×2720`) flat-frontal room masters matching W3:
       `turn06_conversation_0.png` (Act 1) and `turn08_conversation_0.png`
       (pair-matched Act 2), installed byte-identically (MAE = 20.75).
     - Generated via policy-7 wire-verified multi-turn `converse` on
       Google direct; `verify_hero_lineage.py` exit 0 with 3 critic
       ACCEPTs (night lighting PASS). `smooth_zoom` extended to mobile
       curves/whip-pan preserving exact 235-frame 9.7917s duration and
       UI blend timing; `mob_crf` 26 keeps MP4 at 1.29 MB (<1.5 MB).
     - Synced `mob_hw_box`, `mob_hw_led`, `mob_scr`, `mob_box`, `mob_led`,
       `ACT1_MOBILE_BOX_TOP_MP4` `634.94` and mobile `?v=36` URLs
       (`js/app.js?v=20270101c`); desktop MP4/URLs unchanged (`?v=35`).
       All checkers and live 390×664 Chromium checks pass.

148. **Cross-scene Act 2 keyboard and mouse rule + Canary Act 2 fix
     (`?v=37`, 1 January 2027):**
     - Operator rule: keyboard and mouse required in front of the screen
       in Act 2 across the board. Rulebook section 3.1 and
       `AGENTS.local.md` policy 5 updated, with code gate
       `check_act2_keyboard_and_mouse_rule` in
       `scripts/verify_hero_image_consistency.py` (geometry + pixel
       micro-contrast checks across all 10 Act 2 masters; verified to
       fail bare-desk controls and pass all compliant scenes).
     - Added keyboard and mouse via wire-chained `converse` on Canary
       desktop Act 2 (`turn13`, native 4K, turn 12 rejected and excluded
       from lineage) and mobile Act 2 (`turn09`, native 2K, MAE 21.09).
       Both passed `verify_hero_lineage.py` (3 critic ACCEPTs each) and
       installed byte-identically. Rebuilt desktop and mobile MP4s for
       `canary-wharf-night` (`?v=37` on both). All checkers pass.

149. **Accounts & FX (`city-office`) desktop Act 1 lid angle fix
     (`?v=38` desktop, 1 January 2027):**
     - Operator: desktop Act 1 device lacked angle to show top lid;
       keep head-on front like mobile and show some of the top lid
       (mobile is fine and unchanged).
     - Regenerated via policy-7 multi-turn `converse` (Turn 2 1K
       pose edit chained to Turn 1 anchor on current master + mobile
       angle reference, then Turn 3 native 4K `converse` at 5440×3060)
       on Google direct. `verify_hero_lineage.py` exit 0 (3 critic
       ACCEPTs on exact SHA-256). Installed byte-identically.
     - New `hw_box` `(435.07, 510.92, 908.19, 644.33)` and `hw_led`
       `(482.26, 588.0)` with ~10 logical px of top lid visible above
       bevel (was ~2 px), head-on front face, mullions/mug/skyline
       preserved and desk back edge within 0.065% of old master.
       Synced `ACT1_DESKTOP_BOX_TOP_MP4` `973.18`, `desk_crf` 25
       (MP4 3.34 MB < 3.5 MB, 10.375s), desktop `?v=38` and
       `js/app.js?v=20270101d`. All checkers and live browser checks pass.

150. **Lease Archive (`hampstead-garden`) door framing and zoom sharpness
     (`?v=39` desktop, 2 January 2027):**
     - Replaced bare yellow pine door frames and ceiling beams with slim
       matte-black Crittall-style steel framing and off-white plaster
       returns and ceiling (matching real black steel glazed door
       installations). Added keyboard and mouse in front of monitor.
     - Sharper zoomed desktop view via deep-focus botanical/brick texture
       reference in 4K `converse` plus `smooth_zoom` and opt-in
       `zoom_sharpen_strong` on this scene (`desk_crf` 27, MP4 3.35 MB).
     - Both 4K `converse` masters passed `verify_hero_lineage.py` exit 0
       with 3 critic ACCEPTs each and identical background alignment
       (desk back edge 72.61% on both). Synced `hw_box`, `hw_led`,
       `desk_scr`, `desk_box`, `desk_led`, `ACT2_KEYBOARD_MOUSE` and
       `ACT1_DESKTOP_BOX_TOP_MP4` (`989.64`); mobile unchanged (`?v=18`).
       All checkers and live browser checks pass.

151. **Medical Reporting single metallic-strip LED and pinpoint glow
     (`?v=42` intermediate, superseded same day by `?v=44` in item 152,
     2 January 2027):**
     - Operator: only one glowing LED on right side, and it must sit ON the
       vertical metallic trim strip on the right side of the box (cream
       front panel completely blank); remove the tear-shaped "drop of
       lava" glow on Act 1. Also remove the extra LED on Act 2.
     - Regenerated via chained `converse` on Google direct (chains `1→3→5→6`
       and `1→2→3→5→6`, all native `conversation` 4K turns, rejected and
       sibling branches excluded; both passed `verify_hero_lineage.py`
       exit 0 with 3 critic ACCEPTs each). Installed byte-identically.
     - `hw_led` `(755.67, 596.54)` and `desk_led` `(947.6, 583.04)` on the
       metallic strip; `led_glow_style` `pinpoint`, `led_ripples` False,
       opt-in `act2_led_glow` True (default False elsewhere).
       `ACT1_DESKTOP_BOX_TOP_MP4`
       `677.71`, desktop `?v=42` (MP4 rebuilt cleanly and verified on encoded
       pixels), mobile unchanged (`?v=18`).
       All checkers and live Chromium checks pass. (Geometry, top angle
       and strip finish later revised on 2 January 2027 — see item 152
       below for the current installed `?v=44` master and constants.)

152. **Medical Reporting `?v=44` desktop top angle / Act-2 proportions / solid
    dark strip, and Canary Wharf `?v=39` mobile smooth-zoom wobble fix +
    50%-brightness relight (plus policy 8 doc policy, 2 January 2027):**
    - Medical Reporting desktop Act 1 (`turn13_conversation_0.png` from
      `medical-top-angle-2027-01-02`, `5440×3060` native 4K `conversation`,
      chain `1→5→6→11→13`, wire-verified `previous_interaction_id`, rejected
      Turn 3 excluded; `verify_hero_lineage.py` exit 0 with 3 critic ACCEPTs;
      installed byte-identically): natural peaked top edge with top lid hidden
      (was ruler-flat), slender Act-2-matched proportions (`front/height` ~0.48
      vs old 0.38), and solid uniform matte dark metallic trim strip (`RGB
      ~[92,85,76]`, no reflection gradient) with ONE round LED on the strip
      (`hw_led` `(755.44, 596.1)`), cream panel blank. `hw_box` `(569.96,
      325.87, 772.8, 643.34)` (15.09%w × 41.99%h, centre 49.95%, bottom 85.10%),
      `ACT1_DESKTOP_BOX_TOP_MP4` `620.7`, `pinpoint` glow, `led_ripples` False,
      `act2_led_glow` True. Desktop `?v=44` (MP4 3,173,319 bytes, duration 9.833
      s — cream-panel amber pixels verified 0 and strip lum uniform on encoded
      MP4); mobile unchanged (`?v=18`).
    - Canary Wharf mobile (`?v=39` — combines wobble fix and brightness relight;
      desktop untouched at `?v=37`): (a) Added `_act1_mobile_smooth_crop` for
      `smooth_zoom` mobile Act 1 to eliminate `_act1_crop` left-edge
      clamp-release reversal (old `?v=37` had 13/54 wrong-direction push frames;
      `?v=39` has 0/54 and 0 reversals measured on encoded MP4). Enforced by
      `check_smooth_mobile_act1_no_wobble` in
      `verify_hero_image_consistency.py`. (b) Relit both mobile Act 1 and mobile
      Act 2 via multi-turn `converse` with visual exposure target guides
      (`canary-mob-bright-act1-2027-01-02` `turn07` SHA `2207a5101ac1d7…`, chain
      `1→2→5→6→7`, and `canary-mob-bright-act2-2027-01-02` `turn02` SHA
      `888701ce6ae7bb…`, chain `1→2` — both `1530×2720` `conversation`, lineage
      exit 0 with 3 critic ACCEPTs each, installed byte-identically). Frame
      median luminance lifted from ~34 to ~65 (mean ~79–82) for 50%
      phone-brightness legibility while keeping deep navy night sky and crisp
      windows. `mob_hw_led` `(451.72, 1029.94)`, `mob_led` `(685.13, 1002.75)`,
      `mob_scr` `(70.40, 798.15, 437.49, 1007.43)`; `mob_hw_box` and
      `ACT1_MOBILE_BOX_TOP_MP4` `634.94` unchanged. MP4 1,244,539 bytes,
      duration 9.792 s, `top_strip_mae` 20.815 (≥20 gate). Live Chromium
      verified at 50% simulated brightness.
    - New policy 8 in `AGENTS.local.md` (operator verbatim: "When complete
      update all documentation for the different movies. Make this a policy when
      working with the movies / images."): all movie/image docs
      (`HERO_IMAGE_CONSISTENCY_RULES.md` benchmark tables and rules,
      `HERO_PLATE_SPECIFICATIONS.md` per-scene briefs and §3.1 current values,
      `HERO_VIDEO_PIPELINE.md` rebuild record,
      `HERO_IMAGE_REPEATABLE_PROTOCOL.md` §10 lessons log, `ARCHITECTURE.md`,
      `STATUS.md` and handover files) updated and committed in the same push.
      `js/app.js` script tag bumped to `?v=20270102g`. All checkers
      (`verify_hero_image_consistency.py`, `verify_site.py`,
      `verify_no_private_data.py`) pass.


153. **Medical Reporting mobile sunrise glow along the Act 1 top line removed
     (`?v=45` mobile only, desktop `?v=44` untouched, 2 January 2027):**
     - Root cause proven on pixels: `?v=18` mobile MP4 (encoded 31 December,
       never rebuilt during the `--desktop-only` LED/pinpoint passes) still used
       legacy `halo` glow in `_apply_box_glow` — a wide amber ellipse around
       `box_px` with an inner cutout that leaves a warm arc hugging the box's
       top edge and pulsing in sync with the LED (`halo` changed 8,437 top-band
       pixels at 540×960 vs 0 for `pinpoint`). The old mobile master also had
       two LEDs (cream dot at `(434.8, 1130.5)` and strip slit at `(507.5,
       1133)`) and `mob_hw_led` `(434.65, 1134.41)` pointed at the cream-panel
       dot.
     - Fixed on mobile: new master `turn02_conversation_0.png` (`1530×2720`
       native 2K `conversation`, chain `1→2` in
       `medical-mob-top-glow-2027-01-02`, SHA-256 `6f490dbbdcb00c09…`,
       rejected-branch siblings 3–4 excluded; 3 critic ACCEPTs and
       `verify_hero_lineage.py` exit 0) installed byte-identically — cream panel
       blank, one round LED on the metallic strip at `mob_hw_led` `(508.94,
       1132.59)` (FWHM 4.94×4.94 logical px). `mob_hw_box` updated to `(222.85,
       741.18, 533.65, 1200.21)` and `ACT1_MOBILE_BOX_TOP_MP4` to `529.41`.
       Rebuilt `--mobile-only` sequentially; desktop MP4 SHA-256 verified
       unchanged (`?v=44`).
     - Verification: encoded mobile MP4 (713,864 bytes, 9.500 s, `mob_crf` 20)
       has top-band warmth excess within [-0.26, +0.20] (no sunrise glow), no
       cream-panel glow and a single pin-point glow on the strip LED;
       `top_strip_mae` 43.176 (≥20 gate). Verified in Chromium on a Pixel 7
       Android viewport (412×915, DPR 2.625) playing `?v=45` at four timestamps.
       Fresh mobile `?v=45` tag bypasses Android's cached `?v=18` video;
       `js/app.js` bumped to `?v=20270102h`. Policy 8 documentation updated in
       the same commit.

154. **Morning Briefing mobile Act 1 brighter grille (`?v=46` mobile only,
     desktop `?v=36` untouched, 2 January 2027):**
     - Operator: "I think the morning briefing act 1 device mobile image needs
       to be brighter too." On the old mobile master the dark ribbed front
       grille had mean luminance 13.8 and median 15.3 (`p10` 1.0 out of 255)
       under its bright silver lid — unreadable at 50% phone brightness.
     - New mobile master `turn06_conversation_0.png` from
       `mayfair-mob-bright-act1-2027-01-02` (`1530×2720` native 2K
       `conversation`, chain `1→2→3→6` wire-verified, zero rejected turns,
       SHA-256 `915224055e157ac4…`, 3 critic ACCEPTs and
       `verify_hero_lineage.py` exit 0) installed byte-identically. Grille
       finish lifted to warm graphite-pewter anodised metal (mean 52.8, median
       60.6, crisp vertical ribs), blue-hour sky and silver lid preserved. Act 2
       unchanged (critic-verified modest whip-pan fall into the dark-monitor
       room keeps the white-screen wake beat).
     - Glow and geometry: `mob_hw_box` `(84.74, 867.35, 671.49, 1165.56)` and
       `ACT1_MOBILE_BOX_TOP_MP4` `619.54` unchanged (`mob_hw_led` updated to
       `(595.11, 1003.09)`). Added mobile-only `mob_led_glow_style: "pinpoint"`
       and `mob_led_ripples: False` via `mob_led_glow_style`/`mob_led_ripples`
       override keys in `comp_hw_mob` (prevents legacy halo top-line ring and
       ripple rings on mobile; desktop `led_glow_style` stays unset so desktop
       `?v=36` MP4 and poster SHA-256 verified bit-identical).
     - Encoded mobile MP4 verified (1,092,960 bytes, 9.500 s, `mob_crf` 20;
       grille mean lum 51.7 / median 58.3 on encoded pixels; frame mean
       87.5–88.8). Live Chromium mobile verified at `?v=46` including simulated
       50% brightness. Fresh mobile `?v=46` tag, `js/app.js?v=20270102i`, and
       full policy 8 docs updated in the same commit.

155. **Lease Archive (`hampstead-garden`) brushed-silver features,
     white-triangle fix and CV-verified chassis proportion parity (`?v=47`
     desktop, `?v=48` mobile, 2 January 2027):**
     - Scope Lease Archive only (other 4 scenes untouched). Added realistic
       unbranded brushed-silver features on all four plates (satin lid with no
       white polygon triangle, parting seam, two USB-C ports + SD slot at real
       scale, base louvre intake, single amber LED on front-right) based on
       CC-licensed real Mac Studio / Mac mini reference photographs used only as
       `--ref-image` on `converse`.
     - Forensic CV caught "2 different pairs of sizes": an independent
       Canny/Hough + sub-pixel Sobel audit proved our first draft set had
       desktop `FbH/Fw` ~0.39–0.44 vs mobile ~0.32–0.335 (23–25% 3D chassis
       split masked by 2D bounding `W/H` 2.07 vs 2.27 due to lid depth).
       Regenerated all 4 from one pinhole 3D cuboid model and replaced a lone
       `mob_a2` outlier (`turn02` rejected → `turn03` passed CV). Final four
       verified as one chassis (`FbH/Fw` 0.289/0.289/0.257/0.257).
     - Installed all 4 masters byte-identically (chains `1→2`, `1→2`, `1→2`,
       `1→3` wire-verified `conversation`, all `verify_hero_lineage.py` exit 0
       with 3 critic ACCEPTs each on exact SHA-256). `hw_box` `(506.45, 485.95,
       835.75, 644.58)` (`ACT1_DESKTOP_BOX_TOP_MP4` `925.62`), `mob_hw_box`
       `(138.95, 961.43, 615.71, 1210.8)` (`ACT1_MOBILE_BOX_TOP_MP4` `686.74`),
       `desk_box` `(875.32, 528.53, 1048.43, 614.89)`, `mob_box` `(476.2, 995.2,
       610.0, 1080.1)` and all 4 LED positions synced; `ACT2_KEYBOARD_MOUSE`
       ROIs recalibrated tight on-object.
     - Rebuilt sequentially. Removed a duplicate `desk_crf` key so `desk_crf` 31
       takes effect (desktop MP4 2,633,537 bytes < 3.5 MB, 9.833 s; mobile MP4
       2,191,486 bytes, 9.500 s). Added `check_hampstead_act_pair_proportions`
       to `verify_hero_image_consistency.py` (`RESULT: PASS`). Verified live in
       Chromium on desktop `?v=47` and mobile `?v=48`, `js/app.js?v=20270102j`,
       and policy 8 docs in the same commit. Cross-scene proportion audit of the
       other four scenes follows next.

156. **Cross-scene device proportion audit and mobile fixes for City, Canary and
     Harley (`?v=50` City mobile, `?v=51` Canary mobile, `?v=49` Harley mobile,
     2 January 2027):**
     - Ran the same native-pixel CV proportion audit across the other four
       scenes (operator: *"Once finished do the same anylsis on the other
       devices and fix any ratio issues"*), cross-checking sloped Canny/Sobel
       line fits, interior planar feature ratios (grille black-slit `H/W` ),
       lid-homography 3D front back-projection with focal sensitivity, and
       `Hb/W_outer` yaw-invariant ratios so yaw differences were never mistaken
       for chassis mismatches.
     - Findings and master fixes: City desktop pair and Mayfair and Canary
       masters and Harley chassis proportions verified CLEAN (no Mayfair
       master/film touched). Replaced two mobile Act 2 masters with `converse`
       `role: conversation` outputs, each passing `verify_hero_lineage.py` exit
       0 with 3 critic ACCEPTs on exact SHA-256: City
       `city_office_mobile_4x.png` (`city-prop-mob-a2-v2-2027-01-02` `turn02` ,
       SHA `b373a34a…` , chain `1 → 2` ) fixing a +16% `Hb_seam/Wf` mismatch
       (0.275 → ~0.22) while preserving live wide-angle cloudy skyline to MAE
       0.66; Harley `harley_street_clinic_mobile_4x.png`
       (`harley-ledfix-mob-a2-2027-01-02` `turn03` , SHA `4cdc1163…` , chain
       `1 → 2 → 3` ) removing a second baked cream-panel LED dot and placing
       `mob_led` `(564.28, 1067.93)` on the single round groove bead.
     - Constants and `?v=` tags: City `MOB_BOX` `(523.5, 1027.0, 733.5, 1097.0)`
       and `MOB_LED` `(560.12, 1081.09)` ; Canary stale `mob_hw_box`
       `(149.22, 888.92, 588.99, 1181.44)` corrected to true outer chassis
       `(182.0, 940.0, 589.0, 1166.0)` with `ACT1_MOBILE_BOX_TOP_MP4` `671.43`
       (so `LOCAL AI` sits above the lid; wobble and headline sync gates pass) —
       Canary master PNGs unchanged, rebuilt `--mobile-only` to `?v=51` . Harley
       `mob_led` `(564.28, 1067.93)` , rebuilt `--mobile-only` to `?v=49` . City
       mobile bumped to `?v=50` . All three desktop films (`?v=38` City, `?v=37`
       Canary, `?v=44` Harley) and Hampstead `?v=47` /`?v=48` and Mayfair
       `?v=36` /`?v=46` remain byte-identical (SHA-256 verified). `js/app.js`
       script tag `?v=20270102k` .
     - Recalibrated false-pass `ACT2_KEYBOARD_MOUSE` ROIs (`mouse` on numpad
       keys, `wood_ref` on stand base/mat/wood edges) across City, Canary,
       Mayfair and Harley to tight on-object rectangles verified via `read` on
       native overlays; since `ACT2_KEYBOARD_MOUSE` is checker-only, desktop
       films needed no rebuild. Added `wood_ref` pairwise non-overlap,
       `min_mouse_vs_ref_ratio` (default 1.2) and
       `check_cross_scene_mobile_geometry_locks` to
       `verify_hero_image_consistency.py` (`RESULT: PASS`), `verify_site.py`
       pass. Verified encoded MP4 pixels with `ffmpeg` decode and live Chromium
       at 1920×930 desktop, 390×844 mobile and Pixel 7 412×915. Rules and all
       Policy 8 docs updated in the same commit (including binding
       proportion/ROI rule in `AGENTS.local.md` policy 5 and Rulebook §12).
     - Skipped external check note (`scripts/verify_legal_compliance.py`, golden
       master policy 14): fails on this machine independent of this commit — it
       hard-codes `~/practice-vault` (absent here; the backend repository on
       this machine is `~/datavault` ) and, when `~/practice-vault` is
       temporarily symlinked to `~/datavault` , its Gate 2 (`127.0.0.1` default
       string) and Gate 3 (verbatim refusal phrase) fail against current
       `datavault` backend code. Gates 1 (licences) and 4 (Caldicott) pass. None
       of our changed files touch `datavault` backend code.

157. **Mobile `smooth_zoom` anti-aliasing fix for Canary Wharf and Lease Archive
diagonal
'tears' (`?v=54` Canary mobile, `?v=55` Hampstead mobile, 2 January 2027):** -
Addressed operator reports (verbatim): *"On some of the mobile images for the
devices I can see 'tears' or jagged edges on diagonal lines on the edges of the
devices"*, *"I can see this on the canary wharf device"* and *"And the garden
background where the door are open"*. - Root cause found in renderer, not
masters: both `canary-wharf-night` and `hampstead-garden` use `smooth_zoom` True
on mobile Act 1 and Act 3, which
called `_crop_resize_float` using Pillow `Image.transform(AFFINE, BICUBIC)` —
point-sampling with no area anti-aliasing (`transform`
does not support LANCZOS). When minifying 1530×2720 masters to 540×960, diagonal
lid edges and open Crittall door mullions broke into staircase teeth on encoded
MP4 frames. Confirmed `Image.resize(box=...)` truncates float box bounds to
integers (would cause
wobble), so instead implemented `anti_alias=True` path in `_crop_resize_float`:
half-size Lanczos
pre-filtered master (cached once) → exact float affine BICUBIC into 2×
supersampled target (`tx = vx0/2`, 0.000 px phase error, pure magnification so
zero
aliasing) → Lanczos 2× downsample. Base crops pre-warmed on 4 threads via
`mob_aa_base_cache`
with sequential deterministic compositing. Desktop `smooth_zoom` and all
masters/box
constants unchanged. - Rebuilt `--mobile-only` sequentially (masters SHA-256
verified
unchanged; other 8 MP4s byte-identical to HEAD): Canary
`hero-canary-wharf-mobile.mp4` 715,637 bytes
(0.72 MB), 9.791667 s, `mob_crf` 26, bumped `?v=51 → ?v=54` (desktop stays
`?v=37`); Hampstead
`hero-hampstead-garden-mobile.mp4` 1,566,673 bytes (1.57 MB), 9.500000 s,
`mob_crf` 20, bumped `?v=48 → ?v=55` (desktop
stays `?v=47`). `js/app.js` script tag `?v=20270102l` (script unchanged). -
Independent critic
(`ses_d28dd8f3effeeJyb9RTVDbXX8H`) returned ACCEPT on decoded MP4 pixels:
staircase tears replaced by
continuous edges while door sharpness Laplacian ratio stayed 0.94–0.99, max
horizontal reversal over push frames 0–68 was 0.0005 px Canary and 0.0054 px
Hampstead (better than pre-fix 0.0006/0.0232 px), callout/LED/UI/durations
unchanged. Added offline gate `check_mobile_smooth_zoom_anti_alias` in
`verify_hero_image_consistency.py` (`RESULT: PASS` — synthetic diagonal RMS
0.0431 px AA vs 0.1231 px non-AA), `verify_site.py` pass, verified live Chromium
on Pixel 7
412×915 (`?v=54`/`?v=55` loaded, zero overflow). Rules (`AGENTS.local.md` policy
5 and Rulebook
§12 Rule 7) and all Policy 8 docs updated in the same commit.
## 2. Next

1. **URGENT (21 November 2026): purge the website repository
   history.** The working tree is clean, but all 179 public
   commits still serve the two personal files removed on
   17 November, the old `practice-vault/` fixtures that name
   real correspondents, the master passphrase written as a
   literal, and the operator's e-mail address in every author
   identity. Policy 18 forbids the rewrite without explicit
   operator approval. The 155 tested replacement rules are
   staged at `/home/neville/backups/replace_text_website.txt`.
   Follow `docs/URGENT_WEBSITE_HISTORY_PURGE.md` the moment
   approval is given, then open the GitHub Support request for
   unreachable objects and cached copies. Treat as urgent: this
   data stays world-readable until the purge and the Support
   request both complete.

2. **URGENT: purge unreachable Git objects on GitHub.** The removed
   third-party client work (dossier, mock-up, legacy Maps key) was
   purged from all history and both branches were force-pushed on
   17 November 2026, but GitHub still serves the old commits by their
   original SHA: the dossier is retrievable at commit `d81ec67`. Until
   GitHub Support deletes the unreachable objects and cached copies,
   the data remains world-readable. Open a GitHub Support request
   (Settings > Contact GitHub Support, or
   https://support.github.com/contact) quoting the repository, the
   force-push date, and the old commit SHAs `d81ec67`, `dc2dbd6`,
   `cb530ac`, `52d0b5e`. Ask explicitly for unreachable object and
   cache purging. Also rotate the legacy Google Maps browser key,
   which was exposed in that history.
3. **Standing Activity: Real-World Usability & Interaction Testing**:
   - Iteratively execute and verify catalog interactions against live archives.
   - Refine response tightness to direct bottom-line conclusions
     (maximum 3 bullets).
   - Implement proactive disambiguation router presenting 2–3 numbered choices.
   - Implement 4-stage Active Practice Memory for permanent self-correction.
4. Deploy appliance hardware image to production Lenovo ThinkCentre M720q
   appliances for commercial partner trials.
5. Extend the deployment profession packs when a partner trial demands a
   new practice type; each pack is one entry plus a test.
6. Visibility phase 4 (remaining off-page steps): enter Bing Places
   postal PIN upon arrival (then hide street address and add email and
   description), optional UK/B2B directory listings (Trustpilot, Clutch,
   Crunchbase, Yell) and verified client reviews, and Day 7 / Day 30
   ranking and AI citation checks.
7. Rotate the OpenRouter credential (deferred operator decision) and
   update the secret stored by Worker `kay-classify`; also report the 29
   credential files tracked under `keys/` in `wazzuck/vunderland`.
8. Define and record the lawful basis, the OpenRouter processor
   arrangement, and the international transfer safeguard required before
   the Kay demonstration handles real client correspondence.
12. Restart the Practice Vault service to load the merged
   interactive-priority code and the Qwen3-4B interactive model, and
   set `START_INDEXER=1` for it so the Gmail indexer survives that
   restart.
13. Run the 200-topic calibration set per pack; require 80 per cent
    topic agreement before storing topics or wiring the batch classifier.
    A 50-row high-value queue is ready at
    `~/practice-vault-data/reports/active_learning_queue.csv`.
14. Rotate the local OpenCode service password, which was printed into
    a session transcript during diagnostics.
15. Resume the continuous indexer after the demonstration with
    `~/practice-vault/scripts/demo_mode.py stop`; new mail will invalidate
    the warmed cache, which is correct.

---

## 3. Blocked

1. **Appliance network binding.** The service is currently loopback-only,
   but the router still forwards port 9090. Remove the forward, then
   decide whether the service returns to the Local Area Network (LAN) or
   stays on loopback behind a Virtual Private Network (VPN).
2. **Offline or connected deployment.** `PRACTICE_VAULT_OFFLINE=1`
   enforces strict loopback-only egress and blocks Google Workspace
   sync. A human must choose strict offline or connected sync for each
   appliance.
3. **Pre-existing wide lines.** Resolved: `scripts/verify_site.py` now
   passes after the module-table descriptions were shortened.

4. **Website history purge awaiting operator approval (policy 18).**
   The rewrite cannot start until the operator replies with
   explicit approval. The prepared rules and the full execution
   steps are in `docs/URGENT_WEBSITE_HISTORY_PURGE.md`. Until
   then the removed personal files remain readable in the public
   commit history.

---

## 4. Known failures and deferred fixes

The authoritative appliance register is Section 5 of
`~/practice-vault/STATUS.md`. This section records the cross-repository
actions that need an operator or a site change.

1. **KF-01: resolved on 14 November 2026.** The Google Calendar API is
   enabled in project `840262346134`, the Calendar list returns HTTP 200
   with seven calendars, and the event fetch returns five. The diary can
   now be read on demand. The record is in
   `docs/GOOGLE_CALENDAR_API_ENABLE_HANDOVER.md`, Section 10.
2. **KF-02: resolved on 14 November 2026.** `scripts/sync_calendar.py`
   imported 558 events from seven calendars with source
   `google_calendar` at 03:42 UTC,
   recorded `last_calendar_sync`, and the nightly maintenance now calls
   it. The manual entry was preserved.
3. **KF-03: restart stops the forward indexer.** The running service
   carries `START_INDEXER=0`; restart it with `START_INDEXER=1`.
   Severity: medium.
4. **KF-04: OpenCode password.** It appeared in a diagnostic transcript
   and should be rotated. Severity: medium.
5. **Resolved on 13 November:** the Legal Gate 1 false positives for
   `scipy`, `pandas` and `docutils` no longer reproduce. The gate passes
   all four checks, so the earlier sale-readiness block is lifted.
6. **No real IT support deployment yet.** The website and the appliance
   pack are ready, but the measured case used the operator's own archive,
   not a client practice. A partner trial is still required.
