# Hero Plate Generation — AI Handover (31 December 2026)

> Purpose: hand the canary-wharf-night hero plate work to another AI
> with the rules, lessons, tools, credentials-by-path and current
> blocker stated in one place. Read this document in full before
> generating or editing any hero imagery.
> Language: British Professional English throughout.

---

## 1. Mandatory first reads (in this order)

1. `AGENTS.md` → points to the golden master
   `../vunderland/settings/AGENTS.md`. Read the golden master in full.
2. `AGENTS.local.md` — binding local policies:
   - Policy 1: British Professional English in everything.
   - Policy 4: never commit secrets, personal data or machine-local
     operational files. Review `git diff --cached` line by line before
     every commit and run `scripts/verify_no_private_data.py`.
   - Policy 5: hero plates must follow
     `docs/HERO_IMAGE_CONSISTENCY_RULES.md` and pass
     `scripts/verify_hero_image_consistency.py`.
3. `docs/HERO_IMAGE_CONSISTENCY_RULES.md` — the binding numeric and
   visual rulebook. New rules added this session (uncommitted in
   working tree): §3 rules 11–13 (orientation and hero pose), §7
   rule 11 (no tower split by a mullion), §13.2 rule 0 (model choice
   is Nano Banana unless operator names another), §13.7 (generation
   chain, photographic realism, real backgrounds ruling, matte
   integrity, critic rule and protocol link).
4. `docs/HERO_IMAGE_REPEATABLE_PROTOCOL.md` (new, uncommitted) — the
   non-regressive iteration protocol.
5. `docs/HERO_PLATE_SPECIFICATIONS.md` (new, uncommitted) — per-plate
   specifications; §4 is `canary-wharf-night` Act 1 desktop hero.
6. `.opencode/agents/hero-plate.md` (new, uncommitted) — a primary
   OpenCode agent `hero-plate` implementing these rules. The
   operator may run this work under that agent.

## 2. Operator's standing instructions (do not break these)

1. MODEL CHOICE: `google/gemini-nano-banana-3` (Nano Banana 3) ONLY,
   unless the operator names another model in the current turn.
   Do not switch to FLUX or OpenAI on your own judgement or research
   rankings. (A FLUX trial was run on a research recommendation and
   reverted after operator objection.)
2. CRITIQUE EVERY IMAGE BEFORE SHOWING: every generated candidate
   (draft, edit or composite) must be critiqued by critic subagents
   before the operator sees it. Promotion to presentation requires
   two independent acceptances under the non-regressive protocol
   below — never show unreviewed candidates.
3. REPEATABLE METHOD REQUIRED: the operator explicitly wants a
   repeatable method that iterates without going backwards, not
   another lucky single pick. Even `canary_D1_lipfix.png` (which two
   critics accepted, brand 8/10) was declined by the operator in
   favour of establishing this method. Do not push one-off picks at
   him; follow `docs/HERO_IMAGE_REPEATABLE_PROTOCOL.md`.
4. OPERATOR REVIEW BEFORE INSTALL / COMMIT / PUSH: never install a
   master over `upscaled_4x/` without backing it up and having the
   operator approve that specific candidate. Never `git commit` or
   `git push` without explicit instruction in the current turn.
5. KEYS BY PATH ONLY: read keys from files outside the repository
   (`~/vunderland/keys/...`). Never print, echo, log, write into
   repo files or paste a key value in chat.

## 3. Non-regressive method in one page (summary of the protocol doc)

Why previous work went backwards: Nano Banana via OpenRouter has
no mask and no seed and redraws every pixel on every edit. Fixing
the desk lip lost the glass reflections (S1 → S1-fix); fixing the
size lost the text zone (W3 → W3-fix). My deterministic background
fills behind a moved box left ghost shadows because masks did not
include cast shadows and model harmonisation was skipped. Critics
gave contradictory verdicts because they judged absolute scores
with drifting definitions.

The method:
- Lock an approved master checkpoint M_k. A candidate M_(k+1) may
  differ from M_k ONLY inside a declared edit mask plus its narrow
  feather. Paste the edited patch back locally so pixels outside are
  bit-identical by construction.
- Use HARD MASKS (native Nano Banana hard-mask editing via Google's
  direct API — see section 4) or crop → edit → paste back locally
  (fallback where no mask is available). Grow the mask past cast
  shadows and reflections BEFORE feathering; use two masks (hard
  edit region vs feathered paste-back mask).
- Code measures hard gates (`scripts/hero_gates.py`, frozen hashed
  config). Critics never estimate numbers. Thresholds are frozen
  and never loosened to make a candidate pass.
- Subjective promotion is pairwise challenger vs incumbent (the
  last approved plate), each judge asked in both image orders with
  neutral labels and no prior scores. On any tie, position flip or
  ambiguity, KEEP THE INCUMBENT. Iteration then cannot regress.
- Restart every failed attempt from the last approved checkpoint,
  never from a rejected candidate.

## 4. Generation routes, keys and current blocker

### 4.1 OpenRouter (working now, but full-frame redraws)

- Key file: `~/vunderland/keys/openrouter.txt` (read by path only).
- Endpoint: `POST https://openrouter.ai/api/v1/images`, JSON
  `{model, prompt, n:1, input_references, aspect_ratio, resolution}`
  (`input_references` entries `{type:"image_url", image_url:{url:"data:image/png;base64,..."}}`).
- Working helper module:
  `~/.cache/heathandcity-hero-assets/scratch/city_v20/gen_v20.py`
  (`read_api_key`, `credits`, `ref_obj`, `call_plate`).
  Note: its `credits after` is read immediately and can under-report
  until settlement; use a later `/credits` lookup for true balances.
- Model: `google/gemini-nano-banana-3`. No `mask`, no `seed` in its
  OpenRouter `/images` schema; do not send `temperature` (text-only
  on chat route; not on `/images`).
- Credit floor: check `GET https://openrouter.ai/api/v1/credits`
  before EVERY paid call. Balance must be at least $1.50. Stop
  immediately on HTTP 402 (seven failed calls once happened at a
  $0.68 balance due to ~$0.98 pre-authorisation). Log per-call cost
  and balances.
- References resized before upload: desktop at most 1536 px wide on
  OpenRouter (strict rulebook §13.2 rule 3; 2720 px was tried for
  FLUX only and is not the standard).
- OpenRouter balance at handover: **$3.53** (about $4.74 of image
  generation spend occurred this session). Roughly $2.03 is usable
  above the $1.50 floor.

### 4.2 Direct Google Gemini API — Nano Banana native features (preferred once billing active)

Google direct unlocks native Nano Banana 3 features that OpenRouter
strips out, verified against official docs (`ai.google.dev`):

1. Hard mask-based editing (v1beta Interactions API):
   - White mask pixels = editable; black = preserved by the model.
   - Tag base image with `annotations:[{"type":"image_metadata","reference_type":"base_image"}]`
     and a same-size binary PNG mask with `reference_type:"mask"`.
   - Base image lossless RGB/RGBA PNG at exact mask pixel size
     (EXIF-oriented), ≤2K recommended (mask docs specify base ≤2K;
     upscale after). Opaque PNG, mask ≥1 white pixel.
   - Use `thinking_level: "minimal"` for tight background lock and
     `response_format: {"type":"image","mime_type":"image/png","image_size":"1K"|"2K"|"4K"}`.
   - Google warns boundary pixels may still blend — for absolute
     identity outside the region, ALSO paste the result back locally
     through a feathered mask and verify with `hero_gates.py`.
2. Direct upsampling (composition-preserving finish — replaces the
   drifting 4K "recreate" edit):
   `generation_config={"image_config":{"task":"upscale"}}`,
   `input` = image-only, `response_format={"type":"image","image_size":"4K","mime_type":"image/png"}`.
   Preserves composition and aspect ratio; verify dimensions and
   measure constants on the returned file.

REST endpoint (no SDK required — `google-genai` Python package is
not installed on this machine):
`POST https://generativelanguage.googleapis.com/v1beta/interactions`
with header `x-goog-api-key: <key>` and JSON body:
```json
{
  "model": "gemini-nano-banana-3",
  "input": [ "...image parts or text..." ],
  "response_modalities": ["text", "image"],
  "response_format": { "type": "image", "mime_type": "image/png", "image_size": "2K" },
  "generation_config": { "thinking_level": "minimal" }
}
```
Response image bytes: `output_image.data` (base64), or in `outputs[]`
entries with `type == "image"`. Always save as PNG.

Pricing (Google direct, cheaper than OpenRouter): $0.0336 per 1K
image, $0.0504 per 2K image, $0.113 per 4K image.

- Key file: `~/vunderland/keys/google.txt` (`GEMINI_API_KEY` env var
  is also set to a working key). `GET /v1beta/models` works and lists
  `gemini-nano-banana-3`.
- CURRENT BLOCKER: the key is on the Free Tier — a test image call
  returned `HTTP 429: Rate limit exceeded for model gemini-nano-banana-3
  (limit: 0 requests per day on Free Tier)`. No charge occurred.

### 4.3 Operator is linking Developer Program credits (handover item)

The operator has Google Developer Program credits to link to paid
Gemini API usage. Give them this exact guidance if they ask:

- Must be done in browser by the operator (do not attempt logins or
  billing changes yourself):
  1. Sign into `https://aistudio.google.com` with the personal
     `@gmail.com` account holding the credits (Google Workspace
     accounts are ineligible for Developer Program monthly API credits).
  2. Left menu → `Claim monthly credits` (or `Redeem` card).
  3. Choose the project and API key whose key is in
     `~/vunderland/keys/google.txt` (check `https://aistudio.google.com/api-keys`
     to see which project that key belongs to). Import the project
     first (`Projects` → `Import projects`) if it is not listed.
     Key choice condition: AI Studio only shows keys unrestricted or
     restricted to the Gemini API, and Gemini rejects unrestricted
     standard keys — so pick or create a key restricted to the
     Gemini API in that project.
  4. `Set up billing`: link the Cloud Billing account that holds the
     credits, and make the initial Prepay deposit (usually $5;
     minimum shown on screen). CRITICAL: Prepay balance must be > $0
     before promotional credits apply; promotional credits are then
     consumed first and the deposit is untouched until credits run out.
  5. `Redeem and Continue` (leave auto-apply ticked if offered),
     then `Select key` to link the paid key to that billing account.
- Gotchas: $300 Cloud Free Trial credits do NOT cover the Gemini API
  in AI Studio. If the operator uses a different key, ask them to
  save it directly to a file under `~/vunderland/keys/` (e.g.
  overwrite `google.txt` or write `google_gemini.txt`) and tell you
  the file path only — never paste it in chat.
- Once the operator confirms it is linked: run ONE $0.0336 1K native
  hard-mask test call to confirm paid tier, then verify with code
  (`scripts/hero_gates.py` protected-region checks) that pixels
  outside the mask are unchanged. Log cost.

## 5. Operator's visual requirements for canary-wharf-night Act 1 desktop

Distilled from explicit operator feedback during this session (all
recorded in `HERO_IMAGE_CONSISTENCY_RULES.md` and
`HERO_PLATE_SPECIFICATIONS.md`):

1. Composition: exact same composition as the installed plates —
   same office viewpoint, mullion positions and desk horizon, and
   the cityscape at roughly the same close distance and scale.
2. City backdrop: darker, moody, subdued night skyline — the D1/S1
   dark navy backdrop (`canary_D1_dark_navy.jpg`) was preferred over
   brighter/glowier skylines. Rulebook §13.7 rule 3 records that the
   original installed/re-rendered canary skyline is ruled "like an
   AI painting" and must not be reused. Legible bank logos (Citi,
   HSBC) are undesirable. Note: real CC BY photographs were tried
   as backgrounds (composite method) and rejected as looking pasted
   or garbled; from-scratch dark Nano Banana skylines were better
   received (S1 photorealism 7.5, glass 8.0).
3. Glass: a totally glazed flat frontal wall WITH interior ceiling /
   cove reflections like the older plates — no corner window, no
   angled side walls, no matte computer-graphics panes.
4. Top edge: dark soffit, NO white/cream border along the top (thin
   warm cove lines at the edges beside glass are fine).
5. Cuboid pose: mainly front-facing with a slight turn — front face
   ~60–70% of visible width, narrow side face ~30–40%, full flat top
   face including its back corner visible. Dead front-on AND corner-on
   are both defects. Unbranded matte-black cuboid with horizontal
   slot grille low on front face and tiny unlit amber LED pin-light
   (builder renders the glow at `hw_led`).
6. Box size/position: centre x=50%, LED inside box. Size history:
   confirmed target ~195–205×125–135 logical px (14.5–15.3% ×
   16.5–17.9%), bottom contact ~87%; brand critics found ~15% wide
   reads too small on the desk, and accepted boxes around 17–18%
   wide with bottom ~89–90%. Treat exact size bands in the spec as
   negotiable with the operator — agree the target in §4 before
   generating, and keep bottom lip-free.
7. Desk: walnut wood runs cleanly to the bottom border — NO dark
   front lip or apron band. (Nano Banana from-scratch outputs almost
   always render a lip at rows ~729–755; plan to remove it via a
   mask-locked edit on the bottom rows, not whole-frame edits.)
8. Mullions: plumb, in gaps between towers — never cutting a tower
   down its centre, and no mullion behind the cuboid (wide central
   pane).
9. Text zone: a calm dark band directly above the lid (for white
   headline + `LOCAL AI · OFFLINE` callout). Dark water below the
   skyline works very well (S1/D1/W3 layouts achieved mean luminance
   ~14–19 there). Headline sits 10 px above the callout capital top,
   which sits above the box lid (`hw_box`).

## 6. Repository and working-tree state

- Branch `main`, HEAD `916df2d` at handover. Shipped MP4s, WebPs,
  `index.html`, `js/app.js` and `scripts/build_hero_demo.py` are
  UNCHANGED from HEAD. No commit or push was made for any plate work.
- Uncommitted/untracked files in the repo (all belong to this
  handover — do not discard them):
  - `M docs/HERO_IMAGE_CONSISTENCY_RULES.md` (rules added this session)
  - `?? docs/HERO_PLATE_SPECIFICATIONS.md` (per-plate specs)
  - `?? docs/HERO_IMAGE_REPEATABLE_PROTOCOL.md` (non-regressive protocol)
  - `?? .opencode/agents/hero-plate.md` (the hero-plate mode)
  - `?? scripts/hero_gates.py` (frozen code gates — tested offline)
  - `?? docs/HERO_PLATE_AI_HANDOVER.md` (this file — commit requested
    by operator for this file only; others remain uncommitted).
- Master PNGs (outside git) at `~/.cache/heathandcity-hero-assets/upscaled_4x/`:
  `canary_wharf_night_hw_hero_4x.png` and `..._hw_mob_4x.png` had
  filesystem modification times of 18:56–18:57 (AFTER this session's
  17:32 revert — modified by an external process/session, not this
  session). Builder constants still describe the original box and
  `verify_hero_image_consistency.py` returns `RESULT: PASS` with
  shipped `?v=18` MP4s intact. Pre-session original masters are saved
  at `~/.cache/heathandcity-hero-assets/upscaled_4x_bak_stageA_pre_angle/`
  (5376×3024) — check them before trusting those two external files.

## 7. Builder constants and commands

Current canary Act 1 constants in `scripts/build_hero_demo.py`
(`TWO_SHOT_SCENES["canary-wharf-night"]`), logical space 1344×756:
- `hw_base`: `canary_wharf_night_hw_hero_4x.png` (master 5376×3024)
- `hw_box`: `(502.0, 460.0, 842.0, 660.0)`, `hw_led`: `(695.0, 589.0)`
- Act 2 constants in `scripts/hero_scenes.py` (`NEW_SCENES`):
  `desk_scr` `(503,359,839,549)`, `desk_box` `(854,530,980,610)`,
  `desk_led` `(964.0,586.0)`, `orig_desk_size` `(1344,756)`.
- `js/app.js` map `ACT1_DESKTOP_BOX_TOP_MP4` must mirror
  `hw_box[1] * (1440/756)` (canary currently `876.19`) in the same
  commit as any `hw_box` change.

When a plate is approved by the operator, run in order:
1. Back up masters to `upscaled_4x_bak_<ver>_pre_<change>/` outside
   the repository before overwriting.
2. Pair-coherent grading with Act 2 if backgrounds changed (rulebook
   §7 rule 2, §13.4). Measure `hw_box`, `hw_led` (and `hw_led` strictly
   inside `hw_box`), update `TWO_SHOT_SCENES` and
   `ACT1_DESKTOP_BOX_TOP_MP4` in the same change. Verify with magenta
   box / cyan LED overlay at 100%.
3. Rebuild only this scene and form factor:
   `python3 scripts/build_hero_demo.py --scene canary-wharf-night --desktop-only
   --assets-dir ~/.cache/heathandcity-hero-assets/upscaled_4x`
4. Bump `?v=` on `hero-canary-wharf` desktop URLs in `index.html`
   (and `js/app.js?v=` in `index.html` if `js/app.js` changed).
5. Pass all checks before committing:
   - `python3 scripts/verify_hero_image_consistency.py`
   - `python3 scripts/verify_site.py`
   - `python3 scripts/verify_no_private_data.py`
   - `ffprobe` on `img/hero-canary-wharf-desktop.mp4`: 2560×1440, ≤3.5 MB,
     duration 10.125 s unchanged by Act 1-only change.
6. Record pipeline item in `docs/HERO_VIDEO_PIPELINE.md` and entry in
   `STATUS.md`, plus `docs/HERO_PLATE_SPECIFICATIONS.md` updates, then
   present evidence to the operator. Commit only on explicit instruction.

## 8. Candidate archive and gate tool

All trial outputs are in:
`~/.cache/heathandcity-hero-assets/candidates_canary_stageB/`
(outside the repository — nothing needs cleaning in the repo for them).

Key candidates and verdicts:
- `canary_S1_boxlead.jpg`: from-scratch S1 — photorealism 7.5, glass
  8.0, pose passed; failed box size (26%), bottom (91%) and desk lip.
- `canary_D1_dark_navy.jpg` / `canary_D1_lipfix.png`: dark moody
  backdrop the operator liked (sky luminance ~15.8); lip-free in
  `lipfix` by deterministic bottom-row extension; two critic
  acceptances (brand 8/10, numeric all pass), declined by operator
  in favour of a repeatable method.
- `canary_W3_waterband_wide.jpg` / `canary_W3_lipfix.png`: layout with
  skyline in upper half and dark water band below for text zone;
  brand accepted original W3 (7/10); box 17.3% wide.
- `critic_round/`, `critic_round2/`: deterministic real-photo
  composites — all rejected by critics (cut-out boxes, mullion
  artefacts, seams). Do not return to full deterministic box
  pasting without harmonisation.

Code gates tool (offline, tested):
`python3 scripts/hero_gates.py --candidate <img> [--parent <M_k>
--edit-mask <mask.png> --line-roi x0,y0,x1,y1] [--config cfg.json]`
- Prints measured JSON plus `gate_config_hash` and exits 0 on pass.
- Default config covers top edge and bottom lip; supply `--config`
  with `text_zone_roi` set for the plate's agreed text band (freeze
  thresholds once calibrated — never edit mid-loop).
- Pass an explicit `--edit-mask` when comparing against a parent so
  non-regression checks run on protected pixels and mullion lines.
