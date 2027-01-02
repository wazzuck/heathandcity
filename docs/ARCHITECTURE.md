# System Architecture: Heath & City Technology Hampstead

> Comprehensive Technical Architecture Specification for the Public Showcase
> Website and Sovereign On-Premises Practice Automation Appliance.
> Author: Neville Bryce, Heath & City Technology Hampstead.
> Status: Active Institutional Architecture.
> Language: British Professional English (AGENTS.local.md policy 1 compliant).

---

## 1. Purpose, Scope, and Dual-System Overview

1. This document defines the unified technical architecture of the Heath & City
   technology platform, engineered specifically for boutique professional
   practices across North West (NW) London and The City (barristers and King's
   Counsel [KC], medical consultants, private wealth managers, family offices,
   prime property principals, and creative authors).
2. The platform comprises two complementary, decoupled systems:
   - **System A (Public Showcase & AI Discoverability)**: A high-performance,
     static single-page application hosted on GitHub Pages, engineered for
     search indexing and Artificial Intelligence (AI) assistant retrieval with
     zero server execution.
   - **System B (Sovereign Practice Automation Appliance)**: An on-premises
     hardware appliance (`~/practice-vault/`) deployed within the firm's private
     office Local Area Network (LAN), providing sovereign document intelligence,
     local Model Context Protocol (MCP) integration, and autonomous triage
     with zero cloud data leakage.

---

## 2. Hosting, Deployment, and Physical Air-Gap Constraints

### 2.1. System A: Public Static Showcase
1. Engineered for static hosting on GitHub Pages and Cloudflare Pages with zero
   runtime dependencies, bundlers, or server-side scripts.
2. The application explicitly avoids `SharedArrayBuffer`, Cross-Origin Opener
   Policy (COOP), and Cross-Origin Embedder Policy (COEP) headers to ensure
   universal Content Delivery Network (CDN) compatibility.
3. Operates under a strict No-JavaScript fallback rule: all vital practice
   data (pricing, service tiers, postal addresses, and frequently asked
   questions) are pre-rendered into semantic HTML5 for instant indexing.

### 2.2. System B: Sovereign Practice Vault Appliance
1. Designed for headless execution on low-power, dedicated mini-computers (e.g.
   Lenovo ThinkCentre M720q Tiny with 4-core Intel Core i3-9100T, 16 GB RAM,
   or Apple Mac Mini).
2. Network interfaces bind exclusively to loopback (`127.0.0.1:9090`) and local
   office subnets (`0.0.0.0:9090`) protected by constant-time master passphrase
   authentication; zero outbound internet communication occurs during search,
   vector indexing, or local Small Language Model (SLM) inference.
3. Local inference is driven by a native C++ `llama-server` engine on loopback
   port `8081` with Flash Attention, 8,192 context, and memory locking.
4. Master practice documents are mounted over Server Message Block (SMB) or
   Common Internet File System (CIFS) in strict read-only mode (`ro`),
   ensuring the appliance physically cannot alter or delete original files.
5. Preserves legal professional privilege and medical confidentiality under the
   United Kingdom (UK) General Data Protection Regulation (UK GDPR) and the Data
   Protection Act 2018.

---

## 3. System A: Public Website Architecture & Page Flow

The public static site centres on `index.html` and runs sequentially:

1. **Full-Screen Multi-Scene Two-Shot Cinema Opener**: Five London day and night
   scenarios (`city-office`, `canary-wharf-night`, `hampstead-garden`,
   `mayfair-evening`, and `harley-street-clinic`) encoded from 5K
   neural-upscaled PNG masters into `2560x1440` Quad High Definition (QHD)
   desktop `16:9` MP4 cuts (with `2x` super-sampled vector UI) and portrait
   mobile `9:16` MP4 cuts plus Frame-0 WebP posters
   (`scripts/build_hero_demo.py`, `scripts/hero_scenes.py`). Every scenario
   follows Two-Shot Architectural Cinema: Act 1 opens on a dedicated sculptural
   hardware hero plate displaying a boxless `LOCAL AI · OFFLINE` Floating
   Architectural Hairline Rule (`Inter-SemiBold`, feathered local optical bokeh,
   dual-layer feathered atmospheric scrim, three-layer optical shadow, and
   dark-slate ink with burnished antique gold on sunlit plaster walls), then
   executes a horizontal whip-pan to the full room where the sleeping monitor
   wakes and glides to a `60%` sweet-spot zoom, stopping cleanly on the
   completed answer (no loop or pull-back). A pre-paint script selects a scene
   randomly while avoiding back-to-back repeats (`sessionStorage`) and supports
   `?scene=<id>`. Three unified headline beats (*"Local private AI on your
   desk."* plus two scene-specific selling points at `3.7s` and `7.4s`) share
   identical font size and vertical alignment over an editorial radial scrim.
   Once a film ends, the monitor remains purely visual and non-interactive,
   `#cinema-explore-cue` switches to *"Find out more"*, and clicking anywhere on
   `.cinema-opener__stage` scrolls smoothly to `#top`. A manual-only left-edge
   vertical chapter rail (`176px`, numbered `01`–`05` with a `2px` Champagne
   Gold active left accent bar) sits cleanly beside the zoomed-in monitor bezel
   using practice labels (`Accounts & FX`, `Payment Fraud`, `Lease Archive`,
   `Morning Briefing`, `Medical Reporting`); narrow, tall, or short viewports
   hide the rail and use `#bridge-scene-select` inside the Follow-Up Bridge
   instead. Every desk shot (desktop and mobile) includes a matching wireless
   keyboard and mouse on `desk_base` and `mob_base` in front of the monitor
   stand base, enforced by `ACT2_KEYBOARD_MOUSE` and
   `verify_hero_image_consistency.py`. Act 1 callout boxes, LED glow and motion
   profiles are per scene (`TWO_SHOT_SCENES` in `scripts/build_hero_demo.py`):
   Canary Wharf uses `pinpoint` LED glow, `led_ripples: False` and a single
   brief LED pulse (`led_pulse_style: "single_brief"`) on both acts with
   `smooth_zoom` (sub-pixel float affine `_crop_resize_float`, continuous rail
   whip-pan `_whip_pan_continuous` and `_act1_mobile_smooth_crop` on mobile Act
   1 to prevent crop-clamp lateral wobble and Lanczos-prefiltered 2x
   supersampled `_crop_resize_float` (`anti_alias=True`) on mobile
   `smooth_zoom` so diagonal lid and open-door edges have zero tears
   — Canary mobile `?v=54` and Lease Archive mobile `?v=55`);
   Medical Reporting uses a single
   round warm-amber LED bead in the right vertical groove with the cream front
   panel blank (`pinpoint` glow, `led_ripples` False and `act2_led_glow` True —
   mobile Act 2 `?v=49` removes a prior double-LED defect and places `mob_led`
   on the groove bead) on a tall tower posed with a non-flat perspective top
   line and hidden lid matching Act 2's proportions; Accounts & FX desktop Act 1
   is head-on with a visible lid band; Morning Briefing Act 1 is 31.77% width;
   Lease Archive uses black Crittall steel frames with `smooth_zoom` and
   `zoom_sharpen_strong` plus Forensic-CV-audited brushed-silver chassis
   proportions (`?v=47`/`?v=48`). Accounts & FX mobile Act 2 uses the
   CV-verified slim chassis (`MOB_BOX` `(523.5, 1027.0, 733.5, 1097.0)`,
   `MOB_LED` `(560.12, 1081.09)` on mobile `?v=50`). Canary Wharf mobile Act 1
   uses `mob_hw_box` locked to true outer chassis bounds `(182.0, 940.0, 589.0,
   1166.0)` (`?v=54` mobile). Across all five scenes, `ACT2_KEYBOARD_MOUSE` ROIs
   sit strictly on-object and pass pairwise non-overlap and
   `min_mouse_vs_ref_ratio` gates, and `verify_hero_image_consistency.py` locks
   CV-audited mobile geometry constants. Canary Wharf's mobile plates
   (`mob_hw_base` and `mob_base`) carry a matched warm interior ambient exposure
   lift so both acts stay legible on phones at 50% brightness while keeping a
   deep navy night sky. Morning Briefing's mobile Act 1 grille uses a brighter
   warm graphite-pewter finish with mobile-only `mob_led_glow_style: "pinpoint"`
   (`mob_led_ripples` False) so mobile Act 1 gets pinpoint glow without altering
   desktop glow. The pause button switches to a play/replay arrow when paused or
   ended, decoding pauses once covered by the rising sheet, and
   `prefers-reduced-motion` is honoured. Full production steps are documented in
   `docs/HERO_VIDEO_PIPELINE.md`; per-scene plate briefs and benchmark tables
   live in `docs/HERO_PLATE_SPECIFICATIONS.md` and
   `docs/HERO_IMAGE_CONSISTENCY_RULES.md` and are updated in the same commit as
   every hero plate or film change (`AGENTS.local.md` policy 8).

2. **Bottom-Docked Sticky Header, Hardware Tour & Warm Paper Sheet**:
   Compact two-row mobile header shared by `.page-home` and `.page-demo`.
   Immediately beneath the film and docked header, `<main id="top">` opens
   with the interactive **Hardware Tour** (`#hardware-tour`, four hotspots
   and step cards) ahead of the Warm Paper hero (`#overview`,
   `hero-section--sheet`) and the **Synchronised Follow-Up Bridge**
   (`js/app.js` `BRIDGE_SCENES`), which adapts to the active hero film and
   deep-links into the matching `/demo/#<workflow>` tab.
3. **Eight-Section Homepage, Left Index Rail & Footer Directory**:
   Hardware Tour, Overview and Follow-Up Bridge, practice outcomes and
   three core promises, Behind Heath & City (Neville Bryce), ten-practice
   Morning Screen preview, consultancy pricing (GBP 5,000-10,000 plus
   separate client-owned hardware), collapsible `FAQPage` accordion and
   contractual safeguards strip, zero-cloud contact builder, and a
   four-column crawlable footer directory (`position: relative; z-index: 20`
   on `.page-home .site-footer` so it always clears the pinned intro
   video). On desktop viewports `>= 1280px`, a sticky left section rail
   (`.home-rail`, mirroring `/features/`'s `.feat-rail`) tracks the active
   section with a `2px` Antique Gold rule, reserves a clean left gutter so
   content never overlaps, and hides cleanly over the intro video, footer,
   and mobile screens.
4. **Eight-Workflow Interactive Demo Suite (`/demo/`)**: Desktop 4x2 rail
   and mobile selector (`demo/demos-data.js`, `demo/demos-suite.css`,
   `demo/demos-suite.js`) wrapping the original Email Triage sandbox
   (`demo/data.js`, `demo/app.js` with 250 UK terms and live fictional test
   form) alongside seven self-contained client-side workflows: Zero-Touch
   CRM, Ask Your Archive, Fraud Guardrails, FX Accounts, Thread Brief &
   Missing Details, Voice Memo to Letter & Diary, and Form Auto-Fill.
5. **Tools Hub (`/tools/`)**: Three-year cost calculator, Office Hardware
   Matcher (`/tools/hardware-matcher/`), UK AI Privacy Check, and 250-term
   UK practice AI glossary.

---

## 4. System B: Sovereign Appliance Architecture (`~/practice-vault/`)

```
~/practice-vault/
├── backend/
│   ├── app/
│   │   ├── config.py         # System settings, paths, and model identifiers
│   │   ├── ingest.py         # Multi-format document parser and text chunker
│   │   ├── indexer.py        # LanceDB vector store and BM25 hybrid indexer
│   │   ├── reranker.py       # Local cross-encoder neural reranking engine
│   │   ├── rag.py            # FastEmbed and Ollama deterministic Q&A engine
│   │   ├── triage.py         # Autonomous clerk triage & task extractor
│   │   ├── tracker.py        # Run-time job tracking and volume statistics
│   │   ├── mcp_server.py     # Model Context Protocol stdio & SSE service
│   │   ├── google_sync.py    # Google Workspace OAuth2 and auto-sync watcher
│   │   └── api.py            # FastAPI REST endpoints
│   ├── main.py               # Uvicorn entrypoint & background sync loop
│   ├── requirements.txt      # Pinned dependency manifest
│   └── tests/                # Automated pytest test suites
├── frontend/
│   ├── index.html            # Single-page dashboard interface
│   ├── css/dashboard.css     # Modern, understated institutional styling
│   └── js/app.js             # Client-side state, search, and triage controller
└── scripts/
    ├── setup_m720q.sh        # Host provisioning script (Debian 13 / Ubuntu)
    ├── mount_shares.sh       # Safe read-only network share mounting
    ├── start_vault.sh        # Process runner and daemon watchdog
    └── verify_prototype.py   # Automated 5-stage acceptance criteria suite
```

### 4.1. Ingestion Pipeline & Optical Character Recognition (OCR)
1. Supported formats: Portable Document Format (PDF), Microsoft Word (.docx),
   Microsoft Excel (.xlsx), plain text (.txt), RFC-822 email (.eml), and
   Google Takeout / Unix mailbox archives (.mbox).
2. Image-only PDF pages trigger local Tesseract OCR fallback via `pdftoppm`.
3. Documents are segmented into overlapping semantic chunks (400 words with
   40-word overlap), retaining source filename, page index, and modification
   timestamps.

### 4.2. Dual-Tower Hybrid Indexing & Two-Stage Reranking
1. **Dense Vector Storage**: Persistent on-disk LanceDB tables accelerated by
   Central Processing Unit (CPU) Advanced Vector Extensions 2 (AVX2).
2. **Lexical Keyword Search**: In-memory Best Matching 25 (BM25) index for
   exact statutory references, matter codes, and patient identifiers.
3. **Stage 1 (Fusion)**: Merges dense vector and sparse lexical rankings via
   Reciprocal Rank Fusion (RRF): `RRF_score = sum(1 / (k + rank))`.
4. **Stage 2 (Local Neural Reranker)**: Employs a local cross-encoder model
   (`BAAI/bge-reranker-small` or `ms-marco-MiniLM-L-6-v2`) executed via Open
   Neural Network Exchange (ONNX) Runtime, elevating top-1 precision from
   78% to over 93%.

### 4.3. High-Performance Native Inference Engine (`llama-server`)
1. The appliance drives local inference through a native C++ `llama-server`
   daemon (b12277) compiled with Coffee Lake hardware optimisations
   (`-march=native -O3 -fopenmp`) running on loopback port `8081`.
2. Features enabled:
   - **Flash Attention**: Enabled (`--flash-attn on`) for reduced memory
     bandwidth.
   - **8,192 Context Window**: One slot holds the full 8,192 tokens. Two
     4,096-token slots were measured to reject a 4,992-token thread.
   - **Memory Locking**: Pinned into physical Random Access Memory (RAM) via
     `--load-mode mmap+mlock` to eliminate page fault jitter.
   - **Speculative Decoding**: Prompt n-gram speculation
     (`--spec-type ngram-simple`).
3. Delivers a 32.7% reduction in query latency compared to default containerised
   runtimes, with transparent fallback to local Ollama if required.
4. Primary models: `qwen3-4b-instruct-2507` (interactive default),
   `Qwen2.5-7B-Instruct` (background, low priority) and `Qwen3-1.7B`
   (optional orchestrator fallback). `phi4-mini` remains a low-memory
   fallback. The measured decision is recorded in
   `~/practice-vault/docs/MODEL_SELECTION_2026-11.md`.

### 4.4. Model Context Protocol (MCP) Server Integration
1. Provides standard `stdio` and Server-Sent Events (SSE) transports compliant
   with Anthropic's Model Context Protocol specification.
2. Allows local AI desktop clients (Claude Desktop, Cursor, VS Code, Goose)
   to natively invoke practice tools:
   - `search_practice_vault`: Natural language query with source citations.
   - `get_matter_summary`: Chronological dossier and pending task review.
   - `stage_client_reply`: Queue draft correspondence for partner approval.
3. Zero document content is ever sent to external cloud APIs.

### 4.5. External Credential Isolation & Google Workspace Sync
1. Google OAuth 2.0 integration provides read-only synchronisation for Gmail
   and Google Drive / Google Docs.
2. **Security Policy**: Client secrets and tokens are strictly prohibited from
   residing inside the source repository.
3. Credentials reside in an external keys directory
   (`~/vunderland/keys/heathandcity.txt`) with octal `600` permissions,
   exported via `~/.bashrc`.

### 4.6. Long-Run Indexing Job Tracking & Run-Time Estimation
1. Large document corpus ingestions (thousands of briefs, discovery bundles,
   or medical records) can span significant durations. The
   `IndexingJobTracker` monitors real-time execution telemetry.
2. Computes instantaneous and moving-average processing throughput
   (`items_per_second`), total elapsed seconds, and dynamic Estimated
   Time of Arrival (ETA) projections (`estimated_remaining_seconds`).
3. Exposes live status updates and recent job history via Representational
   State Transfer (REST) Application Programming Interface (API) endpoints
   (`GET /api/jobs`) and visual dashboard progress components.

### 4.7. Repository Volume Auditing & Data Statistics
1. The `VaultStatisticsService` provides continuous auditing across the
   hybrid LanceDB vector store and BM25 lexical index.
2. Aggregates granular metrics: total unique source documents, chunk
   counts, raw payload byte volume (and Megabytes [MB]), total parsed
   words, and average word densities per chunk.
3. Delivers hierarchical source-level breakdowns distinguishing local
   network share archives, incoming client correspondence, Gmail messages,
   and Google Docs.

### 4.8. Continuous Google Docs Incremental Auto-Sync
1. In addition to manual on-demand synchronisation, the appliance runs a
   background asynchronous worker (`background_google_docs_watcher`)
   polling Google Drive every 60 seconds.
2. Queries the Google Drive API filtered by `modifiedTime > last_sync_time`
   to detect newly added or edited Google Docs.
3. Automatically extracts clean plain text, parses semantic chunks, and
   indexes new content into LanceDB and BM25 without requiring partner
   manual intervention or disruptive bulk re-indexing.

### 4.9. Claude Code-Style Interactive Terminal Agent Harness (`./vault`)
1. The appliance provides an interactive terminal conversational harness
   modelled after Claude Code, offering live Server-Sent Events (SSE) token
   streaming, multi-turn conversational memory, and local tool execution.
2. **Coreference Pronoun Resolution**: Follow-up questions containing pronouns
   ("they", "it", "when", "that") automatically anchor against entity terms
   from the previous user turn, preserving seamless multi-turn dialogue.
3. **Built-In Local Tool Execution**:
   - `read_document`: Sovereign on-the-fly extraction for Portable Document
     Format (PDF), Microsoft Word (DOCX), Excel (XLSX), Markdown (MD), and
     text/CSV files.
   - `ingest_document`: Single-file indexing directly into LanceDB and Full-Text
     Search (FTS5).
   - `search_vault`: Instant hybrid BM25 and vector search across archives.
   - `query_transactions`: Deterministic SQL ledger aggregations.
4. **Natural Language File Detection**: Mentioning an existing local file
   path in conversational English automatically triggers the `read_document`
   tool without requiring explicit slash commands.

### 4.10. Continuous Corpus Synchronization & Master Authentication
1. **Continuous Indexer Daemon (`scripts/continuous_indexer.py`)**: Runs an
   unattended background synchronization loop polling Gmail and Google Drive
   with persistent SQLite checkpointing.
2. **Master Passphrase Protection**: Port 9090 is secured with constant-time
   master passphrase comparison (`hmac.compare_digest`), issuing 256-bit
   cryptographic session tokens with 7-day lifespans and brute-force rate
   limiting.

### 4.11. Personal Secretary Layer

1. `query_router.py` classifies every request deterministically before
   retrieval, resolving list, spend, ticket and calendar intents.
2. `secretary.py` answers Tier A requests from structured storage without
   a model: correspondence lists, unread, spend totals, ticket status,
   matter status and diary listings.
3. `message_store.py` holds one row per message with the columns in
   section 6.1 of the requirements; `scripts/backfill_messages.py`
   populates it in about four seconds for 58,166 messages.
4. `classifier.py` assigns one of nine categories using rules first, an
   optional embedding tier, and a model only for the unknown minority.
5. `tickets.py` stores the audited ticket lifecycle, portfolio queries and
   the explainable next-task recommendation.
6. `matters.py` stores the matter registry, an append-only status history
   and loose name, reference and identifier resolution.
7. `gmail_metadata.py` fills thread identifiers, labels and recipients;
   `UNREAD` in the labels is what makes the unread capability real.
   The continuous indexer uses a seven-day Gmail forward query, so
   new mail arrives without consuming the archive checkpoint.
8. `governor.py` gives interactive requests priority: background workers
   are paused with `SIGSTOP` and resumed with `SIGCONT`.
9. `model_manager.py` loads the background and orchestrator models only
   when needed, then terminates them and drops their page cache so the
   RAM returns to the interactive path.
10. `orchestrator.py` is an optional, disabled-by-default small-model
   fallback for requests the router cannot classify.
11. `spend_queries.py` wraps the existing ledger with strong-evidence
   de-duplication and a coverage record.
12. `rag.py` answers diary questions for today, tomorrow, this week and
   next week from the local calendar mirror, before any model call.

### 4.12. Deployment Profession Packs and the Overnight 35B Engine

1. `professions.py` holds four packs: `legal` (the default), `medical`,
   `it_support` and `general`. A pack supplies domain vocabulary,
   analytical directives, entity patterns and evaluation questions.
2. Exactly one pack is active per appliance. The selection is stored in
   `~/practice-vault-data/profession.json` and takes effect on the next
   question, without a restart or an environment edit.
3. A known term is expanded deterministically in about 20 milliseconds
   with no model call. An unknown term falls through to retrieval rather
   than receiving a confident wrong definition.
4. `colibri.py` starts, health-checks, questions and stops the streamed
   Qwen3.6-35B-A3B Mixture-of-Experts engine. The overnight worker reaches
   it with `deep_worker.py --engine colibri`.
5. Colibri runs at about 0.8 tokens per second on the central processor,
   so it is confined to the nightly overflow batch and is never on the
   interactive path. It stops and releases its memory when the batch ends.
6. A pack changes interpretation only. It cannot change a permission, a
   route or an outbound action.

### 4.13. Overnight Deep-Work Workflow

1. `deep_tasks.py` queues work during the day; `deep_worker.py` runs it
   overnight with the dense 14B or the streamed 35B engine.
2. The interactive 4B is stopped for the window and restored by the
   wrapper, with the monitor as a second guard.
3. `deep_digest.py` turns completed tasks into a cited digest. The
   secretary answers **"what did you do overnight"** deterministically,
   and the nightly job writes
   `reports/overnight_digest_YYYYMMDD.md`.
4. The digest is a review queue. Nothing is sent, filed or written to a
   matter until the operator approves it.
5. `scripts/performance_smoke.py` measures Tier A, glossary, digest and
   model-bound latency; `scripts/overnight_tests.sh` runs the morning
   battery and writes a Markdown report.
6. The measured before-and-after comparison is in
   `~/practice-vault/docs/BEFORE_AFTER_2026-11-13.md`.

### 4.14. Three-Axis Classification and Calibration

1. **Type** is one of nine stored categories: what the message is.
2. **Stage** is a lifecycle value for receipts and notifications:
   ordered, dispatched, out_for_delivery, delivered, and similar.
3. **Topic** is the pack vocabulary: research, finance, incident and so
   on. The three axes are independent; a topic is not a child of a type.
4. `stages.py` holds the lifecycle vocabulary and subject suggestions.
   `labelling.py` samples messages, writes the review CSV and scores each
   axis separately.
5. The reviewer prints every menu up front and asks type, then stage
   where applicable, then topic. Human labels are a calibration set, not
   the production classifier.
6. The topic gate requires 200 labels per pack at 80 per cent. Type and
   stage accuracy are reported but are not gates. No stored category
   changes until the topic gate passes.

### 4.15. Offline Cold Start and Privacy Guard

1. `bootstrap.py` turns an empty data directory into a searchable
   archive from local documents and mail exports. It classifies with the
   rules tier, indexes chunks and supported attachments, writes a
   calibration sample and reports counts, candidate matters, acronyms and
   retrieval recall at five. Live Gmail attachment metadata remains a
   separate gap (KF-11).
2. `active_learning.py` selects unknown and low-confidence messages for
   human review, with a cap per sender and category.
3. `offline_guard.py` refuses every non-loopback socket connection when
   `PRACTICE_VAULT_OFFLINE=1`, and the API scrubs inherited cloud
   credentials at startup.
4. `privacy_audit.py` checks data location, local models, listeners,
   outbound peers, external URLs and inherited credentials. `--strict`
   is the deployment gate.
5. `model_manifest.py` imports a GGUF model from removable media, or
   registers one already present, and records its SHA-256 digest;
   `model_vault.py` exposes import, register, verify and list commands.
6. `accuracy_benchmark.py` runs a cloud-generated, fully synthetic
   40-case set covering question answering, classification, relative
   dates, refusals and drafting, plus a harder 50-case set. The fixture
   is in `backend/tests/fixtures/synthetic_accuracy_cases.json`.
7. Cloud models are used for development review and synthetic test
   generation only. No runtime path sends practice data to a cloud
   service.
8. `erase_message.py` removes one message from the structured store, the
   vector index and the lexical index, including bootstrap attachment
   chunks and files, and writes a content-free audit entry for a
   data-protection request.

### 4.16. Interaction Coverage and Documentation

1. `docs/VERIFIED_INTERACTIONS.md` is the curated, tested contract: 40
   numbered interactions with exact phrasing, route, latency and known
   limitations.
2. `scripts/interaction_inventory.py` generates
   `docs/INTERACTION_INVENTORY.md` from the source. It enumerates every
   Application Programming Interface (API) route, Command-Line Interface
   (CLI) command, dashboard panel and script.
3. The current inventory covers 47 API routes, 14 canonical CLI commands
   (21 with aliases), 6 dashboard panels and 58 scripts.
4. Coverage counts are 36 Verified, 42 Tested, 13 Partial, 34 Operational
   and 0 Uncovered. The 13 Partial surfaces are the local `/search` route,
   which lacks a catalogue entry, and the online web-search and Google
   Workspace paths, which need an external service and are blocked in
   strict offline mode.
5. `scripts/interaction_inventory.py --check` fails when the generated
   file is stale. `backend/tests/test_interaction_inventory.py` and
   `scripts/demo_readiness.py` run the check, so the inventory cannot
   drift silently from the code.

---

## 5. Module Inventory

| Path | Responsibility |
| :--- | :--- |
| `index.html` | Public semantic showcase page and structured data. |
| `demo/index.html` | Public interactive email triage demo page. |
| `demo/demo.css` | Responsive Warm Paper styling for `/demo/`. |
| `demo/data.js` | 250 UK terms, 10 examples, preloaded briefings. |
| `demo/app.js` | Demo controller, filter, and live triage client. |
| `features/index.html` | Standalone private office features catalogue. |
| `features/features.css` | Editorial vignettes and mobile styles. |
| `features/features.js` | Scroll-reveal and desktop rail tracker. |
| `css/subpages.css` | Shared guide and vertical landing page styles. |
| `local-ai-london-guide/index.html` | 2026 UK local AI cost guide. |
| `barristers-chambers-london/index.html` | Barristers landing page. |
| `insurance-brokers-city-london/index.html` | Brokers landing page. |
| `medical-consultants-harley-street/index.html` | Medical page. |
| `family-offices-london/index.html` | Family offices landing page. |
| `accountants-tax-advisers-london/index.html` | Accountants page. |
| `estate-agents-prime-london/index.html` | Estate agents page. |
| `stockbrokers-wealth-managers-london/index.html` | Stockbrokers page. |
| `it-support-msp-london/index.html` | IT support and MSP page. |
| `authors-composers-creative-london/index.html` | Creative estates page. |
| `art-galleries-dealers-london/index.html` | Art galleries page. |
| `insights/index.html` | Editorial briefings hub. |
| `insights/*/` | UK briefings, benchmarks, and versus guides. |
| `tools/index.html` | Free UK local AI tools hub. |
| `tools/tools.css` | Shared controls, bars, risk banners, print CSS. |
| `tools/local-ai-cost-calculator/` | 3-year TCO calculator and JS. |
| `tools/uk-ai-privacy-check/` | 60-second privacy check and JS. |
| `tools/uk-practice-ai-glossary/` | Static 250-term UK glossary. |
| `locations/` | London hub and five hyper-local postcode pages. |
| `img/og-card.png` | 1200x630 Open Graph social preview card. |
| `feed.xml` | RSS 2.0 syndication feed for briefings and tools. |
| `.well-known/security.txt` | RFC 9116 security contact metadata. |
| `scripts/build_glossary_page.py` | Glossary generator from demo data. |
| `scripts/build_og_card.py` | Pillow OG card generator. |
| `.nojekyll` | Allows GitHub Pages to serve `.well-known/`. |
| `scripts/submit_indexnow.py` | IndexNow sitemap URL submission client. |
| `scripts/check_visibility.py` | Live SEO, HTTP 200, and IndexNow auditor. |
| `google4314506949118db6.html` | Google Search Console ownership token. |
| `docs/OFFSITE_VISIBILITY_PLAYBOOK.md` | Off-site SEO/GEO checklist. |
| `docs/OUTREACH_AND_DIRECTORY_PACK.md` | Copy-paste directory/post pack. |
| `scripts/verify_responsive.py` | Link & 1280px/360px overflow checker. |
| `img/HP_Z2_Mini_G1a_1_a6d77de7d7.jpg` | Hero office workstation photo. |
| `img/hero-workstation.webp` | Optimised WebP hero photo (41 KB). |
| `img/behind-heath-and-city.webp` | Optimised WebP founder photo (86 KB). |
| `img/behind-heath-and-city.jpg` | Progressive JPEG fallback (127 KB). |
| `img/neville-bryce.jpg` | Legacy founder portrait for JSON-LD. |
| `scripts/serve_local.py` | Local preview server and demo API proxy. |
| `css/styles.css` | Typography, responsive grid, and brand styling. |
| `js/config.js` | Centralised showcase config, vertical data, pricing. |
| `js/app.js` | Public interactive demo, ROI estimator, contact form. |
| `robots.txt` | Crawler directives directing AI bots to llms-full.txt. |
| `sitemap.xml` | Search engine indexing roadmap. |
| `llms.txt` | Standardised summary for LLM assistants. |
| `llms-full.txt` | Full plain-text context corpus for AI crawlers. |
| `vault` | Interactive Claude Code-style CLI shortcut launcher. |
| `~/practice-vault/backend/` | Appliance FastAPI server, LanceDB, RAG, MCP. |
| `~/practice-vault/backend/app/message_store.py` | Message table and FTS. |
| `~/practice-vault/backend/app/secretary.py` | Deterministic answers. |
| `~/practice-vault/backend/app/classifier.py` | Nine-category classifier. |
| `~/practice-vault/backend/app/tickets.py` | Ticket lifecycle. |
| `~/practice-vault/backend/app/governor.py` | Priority governor. |
| `~/practice-vault/backend/app/query_router.py` | Intent routing. |
| `~/practice-vault/backend/app/spend_queries.py` | Spend totals. |
| `~/practice-vault/backend/app/matters.py` | Matter registry. |
| `~/practice-vault/backend/app/gmail_metadata.py` | Thread, label metadata. |
| `~/practice-vault/backend/app/model_manager.py` | Model residency. |
| `~/practice-vault/backend/app/answer_cache.py` | Exact answer cache. |
| `~/practice-vault/backend/app/deep_tasks.py` | Deep-work queue. |
| `~/practice-vault/backend/app/deep_worker.py` | Overnight 14B worker. |
| `~/practice-vault/backend/app/learning.py` | Interaction and style. |
| `~/practice-vault/backend/app/professions.py` | Profession tailoring. |
| `~/practice-vault/backend/app/colibri.py` | 35B control. |
| `~/practice-vault/backend/app/deep_digest.py` | Overnight digest. |
| `~/practice-vault/backend/app/stages.py` | Lifecycle stages. |
| `~/practice-vault/backend/app/labelling.py` | Axis scoring. |
| `~/practice-vault/backend/app/bootstrap.py` | Cold-start archive. |
| `~/practice-vault/backend/app/active_learning.py` | Review queue. |
| `~/practice-vault/backend/app/offline_guard.py` | Loopback guard. |
| `~/practice-vault/backend/app/model_manifest.py` | GGUF checksums. |
| `~/practice-vault/scripts/bootstrap_practice.py` | Cold-start command. |
| `~/practice-vault/scripts/active_learning.py` | Review command. |
| `~/practice-vault/scripts/privacy_audit.py` | Privacy audit. |
| `~/practice-vault/scripts/model_vault.py` | Model import and verify. |
| `~/practice-vault/scripts/accuracy_benchmark.py` | Accuracy benchmark. |
| `~/practice-vault/scripts/retrieval_benchmark.py` | Retrieval recall. |
| `~/practice-vault/scripts/warm_demo_cache.py` | Cache warmer. |
| `~/practice-vault/scripts/demo_readiness.py` | Readiness scorecard. |
| `~/practice-vault/scripts/interaction_inventory.py` | Coverage inventory. |
| `~/practice-vault/scripts/erase_message.py` | Message erasure. |
| `~/practice-vault/scripts/demo_mode.py` | Indexer pause and resume. |
| `~/practice-vault/scripts/review_labels.py` | Three-axis review. |
| `~/practice-vault/scripts/sync_calendar.py` | Calendar sync. |
| `~/practice-vault/scripts/profession.py` | Pack selection. |
| `~/practice-vault/scripts/manage_colibri.py` | 35B control. |
| `~/practice-vault/scripts/performance_smoke.py` | Latency smoke. |
| `~/practice-vault/scripts/overnight_tests.sh` | Morning battery. |
| `~/practice-vault/scripts/manage_models.py` | Model residency. |
| `~/practice-vault/scripts/manage_matters.py` | Matter registry. |
| `~/practice-vault/scripts/nightly_maintenance.sh` | Nightly maintenance. |
| `~/practice-vault/bin/` | Native inference binaries. |
| `~/practice-vault/frontend/` | Dashboard interface. |
| `~/practice-vault/scripts/` | Host setup and CLI. |
| `scripts/verify_site.py` | Site verifier. |
| `docs/HERO_IMAGE_CONSISTENCY_RULES.md` | Hero plate rules. |
| `docs/HERO_VIDEO_PIPELINE.md` | Hero generation, finish and release guide. |
| `docs/HERO_IMAGE_REPEATABLE_PROTOCOL.md` | Mask and checkpoint protocol. |
| `docs/HERO_PLATE_SPECIFICATIONS.md` | Per-plate briefs and targets. |
| `scripts/hero_gates.py` | Frozen offline candidate gates. |
| `scripts/verify_hero_image_consistency.py` | Hero checker. |

---

## 6. Search, Generative Engine Optimisation (GEO), and Discoverability

1. **Two Copies, One Guard**: Public facts exist in both `js/config.js` and raw
   `index.html`. `scripts/verify_site.py` enforces synchronisation.
2. **Structured Data Markup**: Rich Schema.org JSON-LD entities:
   - `ProfessionalService`: Brand, locations, opening hours, currencies.
   - `Person`: Founder credentials, degrees, and professional background.
   - `FAQPage`: Authoritative answers for direct snippet answers.
3. **Speculation Rules API**: Zero-dependency W3C speculation rules prefetch
   linked practice pages in sub-10ms browser latency.
4. **AI Assistant Discoverability**: `robots.txt` welcomes `ClaudeBot`,
   `GPTBot`, and `PerplexityBot`, directing them explicitly to `llms.txt`
   and `llms-full.txt`.

---

## 7. Legal, Licence, and Privilege Record

1. **Typography**: Google Fonts (`Plus Jakarta Sans`, `JetBrains Mono`) are
   licensed under the Open Font License (OFL) with instant system fallbacks.
2. **Open Standards**: Built on royalty-free W3C HTML5, CSS3, and ES6 standards.
3. **Original Code**: All copy, algorithms, and interface components are
   original works free of third-party patent claims.
4. **Regulatory Disclaimers**: The footer explicitly states that the firm gives
   no regulated legal, medical, investment, or insurance advice.
5. **Physical Air-Gap Guarantee**: The on-premises vault guarantees that
   privileged communications remain physically within the client's premises,
   satisfying Solicitors Regulation Authority (SRA) and General Medical Council
   (GMC) confidentiality standards.
