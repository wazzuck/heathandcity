# Repository-Local Guidelines for AI Coding Agents (Heath & City)

> Repository-specific rules and project facts for `heathandcity`.
> Shared Artificial Intelligence (AI) coding agent rules live in the
> golden master, `../vunderland/settings/AGENTS.md`; this repository's
> `AGENTS.md` is a pointer to that file and holds no rules of its own.
> Keep all `heathandcity`-specific rules here; common cross-repo rules
> belong in the golden master, never in this file or in `AGENTS.md`.
> Where this file refines or extends a common policy, both apply; if
> there is a conflict, stop and ask the operator.

---

## 1. Repository-specific policies

These four rules were carried out of the old in-repository copy of
`AGENTS.md`, where they were policies 15 to 18. Policies 1 to 14 of
that copy matched the golden master exactly, so the golden master now
supplies them. Renumbering below is local to this file.

1. **Use British Professional English at all times** (refines golden
   master policy 15, which covers customer-facing text only; this
   rule is stricter and covers everything).
   - This site and repository must at all times use British
     Professional English conventions for all customer-facing copy,
     User Interface (UI) text, marketing copy, documentation, code
     comments, and docstrings (for example: "summarisation",
     "prioritisation", "categorisation", "customisation",
     "synchronise", "dialogue", "colour", "behaviour", "licence" for
     noun, "practice" for noun, "modelling", "centre", "programme").
   - Tone must remain institutional, understated, authoritative, and
     professionally tailored for senior partners and principals.
   - Code identifiers, external library Application Programming
     Interface (API) names, protocol constants or JSON keys specified
     by external standards remain verbatim.
   - When drafting or editing Graphical User Interface (GUI) copy,
     prompts, reports, documentation or commit messages, standardise
     on British Professional English spelling, grammar, and idioms at
     all times without exception.

2. **Mandatory offline counterpart for all system improvements.**
   - Whenever an enhancement, capability, intelligence builder or
     feature is found (including capabilities that leverage online
     tools, web research or external APIs), an offline implementation
     must also be found, architected, implemented, and rigorously
     tested.
   - The appliance must remain 100% operational, self-contained, and
     capable of fulfilling its intelligence functions in a completely
     air-gapped, offline environment.
   - Any external web intelligence gathered during research or
     enrichment must be crystallised and persisted into local offline
     storage (for example SQLite fact stores, episodic databases or
     vector indices) so subsequent operations execute
     deterministically without live internet connectivity.
   - Verify that both the online enrichment pipeline and the
     sovereign offline counterpart pass all regression tests and
     verification gates.

3. **Delegate long-running jobs to a subagent.**
   - If a job will occupy the session for minutes or more (a full
     test suite, a large refactor, a build, a migration, a bulk edit,
     or extended research), launch it as a subagent rather than
     running it in the main session.
   - The main session is the operator's channel: it must stay
     responsive so the operator can keep working while the job runs.
   - Say in one line that the job was delegated and what it will do,
     then move on to other work. Do not sit idle waiting for it.
   - The subagent owns the job end to end. Give it the full task, the
     files it may touch, and the checks it must run, so it follows
     the same rules as this file.
   - When the subagent reports back, inspect its diff and run the
     checks yourself under the golden master's policy 14 before
     treating the job as done.
   - Delegate only whole, self-contained jobs. Never split one file
     or one change between the main session and a subagent.

4. **Never commit private or personal data (binding mandate).**
   - This repository is published on a public remote. Treat every
     commit as permanent and world-readable: Git history cannot be
     edited cheaply once pushed, and public hosts retain unreachable
     objects until they are purged on request.
   - Never stage, commit or push any of the following, in any branch
     or any point in history:
     - Personal data of identified or identifiable living individuals
       under the United Kingdom (UK) General Data Protection
       Regulation (UK GDPR): names paired with roles or biographies,
       dates of birth, photographs, home or work addresses, personal
       telephone numbers, personal email addresses, national
       identifiers (for example General Medical Council (GMC)
       reference numbers, NHS numbers, National Insurance numbers).
     - Client or third-party business records: correspondence,
       dossiers, rosters, contact lists, financial records, medical
       or patient data, contract drafts.
     - Credentials and secrets: passwords, Application Programming
       Interface (API) keys, OAuth client secrets, access tokens,
       refresh tokens, private keys, certificate files, connection
       strings.
     - Machine-local operational data: virtual environments, vector
       indexes, parsed document stores, caches, logs, and anything
       under `~/practice-vault-data/`.
   - Working rules that keep the mandate true:
     1. Review `git diff --cached` line by line before every commit;
        read the content, not only the file names.
     2. Add ignore rules to `.gitignore` in the same change that
        introduces any new local data directory.
     3. Run `scripts/verify_no_private_data.py` before every commit
        and in Continuous Integration (CI); a hit blocks the commit.
     4. Sample documents committed for tests must be synthetic,
        clearly fictional, and must not reproduce a real person,
        practice or client.
     5. Credentials live outside the repository (for example
        `~/vunderland/keys/`) and are referenced by path, never by
        value.
   - If private data is ever found in history: stop immediately, tell
     the operator, rotate any credential involved, and propose a
     history rewrite (`git filter-repo`) plus a support request to the
     host to purge cached copies. Do not attempt the rewrite without
     explicit operator approval.
   - This mandate applies to this repository's website code,
     documentation, commit messages, and branch names alike. The
     appliance code lives in its own repository (`datavault`) and
     carries the same mandate as its `AGENTS.local.md` policy 4.

5. **Hero film plate consistency rules (binding).**
   - Any session adding, replacing, cropping, upscaling or
     compositing any hero film plate (an `upscaled_4x/`
     master or hero geometry in `scripts/build_hero_demo.py`)
     must read and follow
     `docs/HERO_IMAGE_CONSISTENCY_RULES.md` in full before
     editing, and must follow its MUST rules without
     exception.
   - The session must remeasure the builder constants in
     the same commit as any master change, so constants
     never go stale against the pixels they describe.
   - The session must run
     `python3 scripts/verify_hero_image_consistency.py`
     and pass it before committing. A failing checker
     blocks the commit; fix the cause, not the checker.
   - The session must record the rebuild and verification
     evidence in `docs/HERO_VIDEO_PIPELINE.md` and in
     `STATUS.md` in the same change.
   - `canary-wharf-night` LED behaviour (operator, 1 Jan 2027):
     subtle `pinpoint` glow, no concentric ripple rings,
     LED pin-light off to one side on the front face, and
     a SINGLE brief LED pulse in Act 1 AND a single brief
     LED pulse in Act 2 on the workstation appliance LED
     (not a repeating double-swell; rulebook section 3
     rule 14 and section 4 rules apply).
   - Act 2 keyboard and mouse across all scenes (operator,
     1 January 2027: *"in act two there is no keyboard /
     mouse in front of the screen... This should be a
     rule across the board"*): every Two-Shot Act 2 room
     master (`desk_base` and `mob_base` — desktop and
     mobile) MUST show a compact keyboard and a mouse on
     the desk in front of the monitor's stand base and
     clear of the appliance (`desk_box` / `mob_box`) and
     screen rectangle. A bare desk with only a monitor
     and appliance fails this rule. Verified in
     `scripts/verify_hero_image_consistency.py`.
    - **Cross-scene chassis proportion and on-object ROI rule (operator, 2
      January 2027: *"Once finished do the same anylsis on the other devices and
      fix any ratio issues"*):** (a) Verify proportions across acts and form
      factors on native master pixels by edge detection (Canny/Hough + sub-pixel
      Sobel line fits and consistent interior-feature ratios such as
      seam-to-bottom body height divided by front-face width, or grille
      black-slit `H/W`), never by builder `box` constants or 2D bounding `W/H`
      alone. Before regenerating a plate for an alleged ratio mismatch, account
      for camera yaw and elevation (an oblique view compresses projected front
      width `Wf` and inflates `Hb/Wf` while `Hb/W_outer` stays constant) and
      discard non-perspective AI lid planes. Only regenerate masters with a
      confirmed 3D ratio mismatch; never restyle clean products.
    - (b) Every `ACT2_KEYBOARD_MOUSE` ROI (`keyboard`, `mouse` and `wood_ref`)
      must sit strictly on its named object verified on an annotated
      native-pixel overlay (`read` inspection) — never `mouse` on keyboard
      numpad keys or `keyboard` on desk/mouse-mat. All three ROIs must be
      pairwise disjoint and clear of `box` and `scr`; `mouse` must also exceed
      `wood_ref` micro-contrast by `min_mouse_vs_ref_ratio` (default 1.2).
      `ACT2_KEYBOARD_MOUSE` is checker-only — recalibrating ROIs alone never
      requires a film rebuild.
    - (c) Each appliance must carry exactly one LED matching its sibling plates
      (position, round bead shape and groove/panel placement); `box` and `led`
      constants must be measured on physical body edges and the bright LED bead
      (never on a power-button rim glint or an extra baked dot) and updated in
      the same commit as the master.
    - Mobile smooth-zoom anti-aliasing rule (operator, 2 January 2027:
      *"On some of the mobile images for the devices I can see 'tears'
      or jagged edges on diagonal lines on the edges of the devices"*,
      *"I can see this on the canary wharf device"* and *"And the
      garden background where the door are open"*): never minify
      hero masters with bare `Image.transform(AFFINE, BICUBIC)` —
      Pillow `transform` has no LANCZOS support and point-samples,
      producing staircase tears on diagonal edges. Mobile
      `smooth_zoom` scenes must use `_crop_resize_float(...,
      anti_alias=True)` (half-size Lanczos pre-filter + 2x
      supersampled float affine BICUBIC + Lanczos downsample, with
      exact float offset `vx0 / 2` so push-in has zero integer-box
      wobble). Never use `Image.resize(box=...)` for push-in/zoom
      because Pillow truncates `box` bounds to integer pixels.
      Enforced by `check_mobile_smooth_zoom_anti_alias` in
      `scripts/verify_hero_image_consistency.py`.

6. **Image-generation session state and handover notes (binding).**
   - Standing operator instruction (1 January 2027): when
     working on images, take note of ALL session details so
     work can continue later at a different time.
   - Every image generation or iteration session MUST keep
     a persistent, human-readable `HANDOVER.md` and
     machine-readable `session.json` (updated after every
     paid call, mask edit, composite step, gate run or
     critic verdict — never left only in chat memory).
   - Minimum recorded details:
     - Exact model and endpoint, key file path (path only,
       never a key value), date/time (UTC), and total spend
       (per call and running total, tokens and USD).
     - Every API `interaction_id`, `previous_interaction_id`
       used, and parent checkpoint mapping so any branch
       can be resumed on the server or locally.
     - Exact verbatim prompts, `response_format` and
       `generation_config` (`thinking_level`, sizes) per
       turn, input reference image paths, roles, source
       URLs and licences, mask paths (binary vs feathered
       paste-back), dilation and feather values, and crop
       or placement transforms (exact numbers).
     - Checkpoint lineage (`M_bg`, `M0`, `M_k` image file
       paths and SHA-256 hashes), what was accepted or
       rejected in each round and WHY (operator verbatim
       feedback, critic verdicts and caveats).
     - Frozen gate config JSON path and hash, measured
       constants (`hw_box`, `hw_led`, desk back edge, pose
       shares, shares in %) and which gates pass or fail
       (never hide a failing gate).
     - Builder, script or CSS changes made in the working
       tree (file paths and purpose), uncommitted state,
       running preview servers and ports.
     - Explicit NEXT STEPS to resume immediately (exact
       next command or prompt, what needs critic review or
       operator final approval, and what must NOT be done).
   - Location and privacy: keep full local state and
     reference assets under
     `~/.cache/heathandcity-hero-assets/sessions/` (outside
     Git) and also record the current state summary and
     `HANDOVER.md` path in `docs/HERO_VIDEO_PIPELINE.md`
     (or a committed handover document in `docs/`) when
     pausing or ending a task so a fresh session finds it
     in the repository without relying on chat. Never write
     secrets, personal data or API key values into any file.
   - Resume rule: any new session continuing image work must
     read the latest `HANDOVER.md` and `session.json` first,
     verify on-disk master hashes before trusting them (in
     case another process touched files), and continue from
     recorded approved checkpoints and `interaction_id`s
     rather than starting blind from scratch.

7. **Mandatory stateful multi-turn API guardrails (binding).**
   - Standing operator instruction (1 January 2027), after
     V6–V8 drifted away from multi-turn features: never drift
     from Google's multi-turn features when iterating images.
     Policy alone failed once; these rules are enforced by
     code.
   - ALL hero plate iterations MUST run through
     `scripts/nb_hero_session.py` on Google's direct Gemini API
     (`gemini-nano-banana-3`) and use stateful `converse` turns
     chained via `previous_interaction_id` (`store: true`,
     resending `response_format` and `generation_config` on
     every turn). Session directories for a hero run must use
     one dedicated `--out-dir` per scene candidate line.
   - Runner-enforced hard blocks (in `nb_hero_session.py`,
     tested offline):
     - Non-root `converse` and `upscale` calls with no explicit
       `--previous-interaction-id` automatically chain to
       `active_approved_interaction_id` — never run stateless.
     - Passing a `previous_interaction_id` belonging to a
       REJECTED turn (`rejected_interaction_ids`) raises
       `ValueError` before any paid API call. Rejected turns
       are marked with `nb_hero_session.py reject --out-dir ...`
       (accepting a turn number or `interaction_id`). Approved
       branch points are set with `approve`.
     - Standalone `mask-edit` or `cutout` calls after Turn 1
       without `--previous-interaction-id` are blocked unless
       `--allow-standalone-reason` is given — and any such asset
       is asset-only and NEVER promotable as a candidate.
     - Hard binary `mask-edit` calls must NOT be used to relight
       a scene or adjust shadows/lighting harmony: use `converse`
       soft-mask semantic relighting (prose or drawn markup on a
       copy) with `thinking_level: "medium"`, as Google recommends
       for lighting/shadow adjustments.
   - NO Python compositing, cutout placement, splicing, synthetic
     Gaussian shadow drawing or pixel-level pasting into a
     candidate hero plate. The candidate PNG you review, run
     gates on and show to critics or the operator MUST be a
     direct unmodified output file saved by
     `scripts/nb_hero_session.py` (`turnNN_conversation_*.png`
     or a chained direct `upscale` output). If a tiny local
     fix is needed, ask the model via a chained `converse` turn
     (soft-mask prose or visual markup) — never in PIL/NumPy.
     (Pure offline measurement, gate scripts and adding overlay
     markers on SEPARATE preview copies are allowed, never
     saved over the candidate.)
   - Pre-presentation gate (`scripts/verify_hero_lineage.py`)
     MUST PASS before any candidate is shown to the operator
     for final approval:
     `python3 scripts/verify_hero_lineage.py --candidate <PNG> --session-dir <DIR>`
     It verifies by SHA-256 hash that the candidate is an exact
     unmodified model output of a chained `conversation` turn,
     that its `previous_interaction_id` ancestry chain contains
     zero rejected or broken turns and zero model mixing, and
     that at least 3 distinct critic session IDs have recorded
     `ACCEPT` (via `nb_hero_session.py record-critic`) for that
     exact SHA-256 hash with zero `REJECT` votes.
   - Critic review requirement: critic subagents review the
     actual `turnNN_conversation_*.png` file produced by the
     model (and separate annotated overlay copies if helpful,
     never edited files). Each critic's verdict MUST be recorded
     in `session.json` with its real subagent session ID and a
     pass/fail on night artificial lighting coherence where a
     scene is night-time.

---


8. **Mandatory full movie/image documentation update on completion
   (binding, operator instruction 2 January 2027).**
   - Operator verbatim: *"When complete update all documentation for
     the different movies. Make this a policy when working with the
     movies / images."*
   - Whenever work on any hero/movie image (`hw_base`, `desk_base`,
     `mob_hw_base`, `mob_base` masters), hero geometry (`hw_box`,
     `hw_led`, `desk_*`, `mob_*` constants), glow/LED or motion curves
     in `scripts/build_hero_demo.py`, film MP4s/posters in `img/`, or
     film timing/headline maps in `js/app.js` / `index.html` is
     completed (and especially whenever any change is committed or
     pushed), the session MUST update ALL of the following in the
     same commit / push:
     1. `docs/HERO_IMAGE_CONSISTENCY_RULES.md` — new or changed visual,
        lighting, LED, size, angle, framing and motion rules in the
        relevant sections and benchmark tables (replace stale
        reference measurements with current measured values).
     2. `docs/HERO_PLATE_SPECIFICATIONS.md` — per-scene brief for the
        affected scene(s) (`city-office`, `canary-wharf-night`,
        `hampstead-garden`, `mayfair-evening`, `harley-street-clinic`):
        background, pose, LED position and glow, box size/angle,
        keyboard/mouse, defects corrected and acceptance evidence.
     3. `docs/HERO_VIDEO_PIPELINE.md` — rebuild record with master
        hashes, lineage chain IDs, measurements, constants, CRF,
        file sizes, durations and verification evidence.
     4. `docs/HERO_IMAGE_REPEATABLE_PROTOCOL.md` — if generation
        method, multi-turn guardrails, critic loop or prompts changed
        or produced a reusable lesson (add the lesson to the log).
     5. `docs/ARCHITECTURE.md` and `STATUS.md` — reflect current hero
        film state and itemised completed-work record.
     6. Session `HANDOVER.md` and
        `~/.cache/heathandcity-hero-assets/sessions/LATEST_HANDOVER.md`
        (standing policy 6) plus `docs/HERO_VIDEO_PIPELINE.md` active
        session pointer when a session is still open.
   - Never leave `HERO_PLATE_SPECIFICATIONS.md` or benchmark tables
     describing a superseded master after a plate change; update or
     mark superseded explicitly in the same commit. Verify
     `python3 scripts/verify_site.py` (80-col rule) and
     `python3 scripts/verify_hero_image_consistency.py` pass before
     committing.

## 2. Project facts (Heath & City)

1. **Language & Tone (Strict British Professional English):** This
   site and every page in this repository must at all times use
   British Professional English conventions across all
   customer-facing copy, HTML headings, body paragraphs, code
   comments, and documentation without exception (for example: "-ise"
   endings like "organise", "prioritise", "customise"; "colour",
   "behaviour", "centre", "programme", "licence" for noun, "practice"
   for noun; and adverbial "in person" without a hyphen). American
   English spellings or idioms are defects and will fail verification.
2. **Target Audience:** Established boutique professional practices,
   senior partners, King's Counsel (KC), medical consultants, and
   principals across North West (NW) London and The City.
3. **Core Tech:** Static HTML5/CSS3/ES6 JavaScript, Three.js, WebGPU
   with WebGL and 2D Canvas fallbacks, zero server or COOP/COEP
   dependencies.
4. **AI Discoverability & LLM Policy (`llms.txt`, `llms-full.txt`,
   JSON-LD):** Whenever services, target verticals, pricing,
   credentials, or core technical claims are added, modified, or
   removed from `index.html` or `js/config.js`, the corresponding
   Artificial Intelligence (AI) crawler files (`llms.txt` and
   `llms-full.txt`) and the JSON-LD structured data block in
   `index.html` must be updated in the same change. Search crawlers,
   AI assistants, and Large Language Models (LLMs) rely on these
   documents as their canonical ground truth; stale AI documentation
   is a defect.
5. **Commercial Sale & Legal Verification**
   (`scripts/verify_legal_compliance.py`): This software is
   engineered for commercial sale and deployment to regulated
   solicitors, King's Counsel (KC), and medical consultants. Every
   session adding features, APIs, or dependencies must run
   `scripts/verify_legal_compliance.py` to confirm zero copyleft
   licensing contamination (GPL/AGPL), strict 100% on-premises UK
   GDPR sovereignty, preservation of Legal Professional Privilege,
   and NHS Caldicott information governance compliance.
6. **Verified Interaction Catalogue:** The Practice Vault keeps
   `docs/VERIFIED_INTERACTIONS.md` and
   `scripts/verify_interactions.py` as its tested contract. Whenever a
   capability, route, model or supported phrasing changes, update both
   in the same commit and run the checker against the live appliance.
   A stale catalogue is a defect; the next session will trust it.
7. **Deployment Profession Pack**: The Practice Vault serves one
   practice per appliance and selects one pack from
   `~/practice-vault/backend/app/professions.py`. The choice is
   recorded in `~/practice-vault-data/profession.json`. A pack changes
   interpretation and vocabulary only, never a permission, route or
   outbound action. Update the pack, its test, its evaluation and the
   verified interaction catalogue in the same commit.
8. **Three-Axis Classification**: The Practice Vault classifies a
   message by stored type, optional lifecycle stage and pack topic.
   The axes are independent; never make a topic a child of a type.
   Human labels are a calibration set, not the production classifier.
   Do not store topic or stage labels until the 200-label, 80 per cent
   topic gate passes.
9. **Offline cold start and privacy**: Every new capability must have
   a fully offline path. `scripts/bootstrap_practice.py` builds an
   archive from local files; `scripts/active_learning.py` selects a
   small review queue; `PRACTICE_VAULT_OFFLINE=1` enforces
   loopback-only egress; and `scripts/privacy_audit.py --strict` is
   the deployment gate. Never make a cloud service a runtime
   dependency.
