# Hero Video Pipeline & Website Update Guide

> Canonical engineering guide for generating, upscaling, encoding, and >
integrating the full-screen London Cinema Opener videos on > `heathandcity.com`,
plus handover notes for the next iteration. > Language: British Professional
English (`AGENTS.local.md` policy 1).

---

## 1. Overview of the Five London Scenarios

Each scenario pairs a `16:9` desktop MP4 (`1440x810`) and a `9:16` portrait
mobile MP4 (`540x960`) with matching Frame-0 WebP posters:

1. **`city-office`** — Sunlit City executive office (Day) - Device: small
  brushed-silver unbranded generic mini-PC - Assets:
  `img/hero-office-{desktop,mobile}.mp4` and matching posters - On-screen
  workflow: FX Revenue Ledger (`GBP 2,478,660`) - Follow-Up Bridge link:
  `demo/#accounts` 2. **`canary-wharf-night`** — Canary Wharf glass corner
  office (Night) - Device: larger angular matte-black unbranded workstation
  cuboid - Assets: `img/hero-canary-wharf-{desktop,mobile}.mp4` and posters -
  On-screen workflow: Fraud Guardrails (`94/100` hold) - Follow-Up Bridge link:
  `demo/#guardrails` 3. **`hampstead-garden`** — Hampstead garden studio home
  office (Day) - Device: small slim matte-white unbranded generic mini-PC -
  Assets: `img/hero-hampstead-garden-{desktop,mobile}.mp4` and posters -
  On-screen workflow: Cited Lease Archive (3 PDFs) - Follow-Up Bridge link:
  `demo/#archive` 4. **`mayfair-evening`** — Georgian drawing-room study
  (Twilight) - Device: larger two-tone silver & black horizontal studio
  workstation - Assets: `img/hero-mayfair-evening-{desktop,mobile}.mp4` and
  posters - On-screen workflow: 08:00 Morning Briefing (`P0`/`P1`) - Follow-Up
  Bridge link: `demo/#threads` 5. **`harley-street-clinic`** — Harley Street
  doctor's lounge (Day) - Device: larger warm-white & silver upright studio
  tower - Assets: `img/hero-harley-street-{desktop,mobile}.mp4` and posters -
  On-screen workflow: Part 35 & Fee Check - Follow-Up Bridge link: `demo/#voice`

Preview any scene directly via `?scene=<scene-id>`. On normal visits, an inline
pre-paint script selects randomly while excluding
`sessionStorage.hc_last_hero_scene` so refreshes avoid back-to-back repeats.

---

## 2. Stage 1: Base Scene Image Generation & Framing Rules

Every base image (`1344x756` desktop, `756x1344` mobile) must satisfy strict
geometry so the animated UI sits flat inside the monitor bezel:

1. **Camera angle:** Perfectly straight-on eye level, symmetrical 1-point
  perspective, zero horizontal/vertical tilt or rotation. 2. **Monitor
  surface:** Slim matte-black bezel, strictly rectangular, parallel to the image
  borders, displaying a uniform solid dark-charcoal blank screen (`#1a1d22`)
  with zero text, icons, wallpaper, or reflections. 3. **Hardware placement:**
  Unbranded local AI mini workstation beside the monitor on the desk with one
  tiny amber front LED pin-light. 4. **Safe framing ratios:** - Desktop `16:9`:
  monitor spans roughly `26%–36%` of frame width so architectural/garden
  backgrounds frame all four sides cleanly. - Mobile `9:16`: monitor spans
  roughly `50%–75%` of frame width in the middle/lower-middle third, leaving
  tall background vista above. 5. **Privacy & tone:** Zero people, zero clutter,
  zero real client logos or readable personal information.

### 2.1 Nano Banana 3 API route and multi-turn iteration rules

All five hero scenes' plates are generated and iterated with Nano Banana 3
(model identifier `gemini-nano-banana-3` on Google direct, or
`google/gemini-nano-banana-3` on OpenRouter). The binding numeric and visual
gates live in `docs/HERO_IMAGE_CONSISTENCY_RULES.md` (sections 3 to 13.7) and
`docs/HERO_PLATE_SPECIFICATIONS.md` for the specific plate; the non-regressive
promotion method lives in `docs/HERO_IMAGE_REPEATABLE_PROTOCOL.md`. This
subsection records the binding Nano Banana 3 API and multi-turn rules so no
session accidentally drops conversation history or breaks a passing plate.

1. **Use Google's direct Gemini API for iterative work, not OpenRouter
  `/images`.** OpenRouter's `/images` endpoint exposes no
  `previous_interaction_id`, no native binary mask, no thought-signature state,
  no layer decomposition and no direct upsampling task — which is why earlier
  edits kept re-imagining the frame and breaking passing rules. For iterative
  hero-plate work, call: - `POST
  https://generativelanguage.googleapis.com/v1beta/interactions` with headers
  `x-goog-api-key` (read by path from `~/vunderland/keys/google.txt` — never
  print the key and never assume the `GEMINI_API_KEY` environment variable is
  the same key), `Content-Type: application/json` and `Api-Revision:
  2026-05-20`. - Model `"gemini-nano-banana-3"` on every turn of a chain (never
  mix models inside one multi-turn conversation — thought signatures are
  model-specific and mixing returns HTTP 400). - Free Tier quota for
  `gemini-nano-banana-3` is **zero**: Paid Tier billing with Prepay balance
  above $0 (and linked eligible credits) is required. Confirm Paid Tier with at
  most one cheap 1K smoke test ($0.0336) or an active Paid Tier confirmation in
  the current session, and stop immediately on HTTP 402 or HTTP 429 rather than
  retrying.

2. **Multi-turn chaining (`previous_interaction_id`) keeps prompts, rules and
  reasoning together.** - Turn 1 sets `store: true` (default) and returns `id`.
  Every conversational follow-up passes `"previous_interaction_id": "<prior
  approved turn id>"`, `"model": "gemini-nano-banana-3"`, and only the new
  instruction in `"input"`. Google manages prior images, prompt/rule history and
  `thought` steps with encrypted signatures server-side (retained 55 days on
  Paid Tier). - **Configuration is NOT inherited:** `response_format`,
  `generation_config`, `system_instruction` and `tools` apply to one request
  only. Resend `response_format` with `type` `"image"`, `mime_type`
  `"image/png"`, `image_size` `"1K"` or `"2K"` and `aspect_ratio` `"16:9"` (or
  `"9:16"` on mobile) and `generation_config` (`{"thinking_level":
  "minimal"|"medium"|"high"}`) explicitly on **every** follow-up turn. Omitting
  `image_size` on a 2K input drops output to 1K; omitting `aspect_ratio` on
  major scene changes risks a changed frame ratio. - **`store: false` disables
  `previous_interaction_id`.** If stateless mode is required, send the ordered
  `Step` history in `input` (`user_input`, `thought` with `signature`,
  `model_output`, then the new `user_input`) and never send a top-level `steps`
  field (HTTP 400). On legacy `generateContent` REST, append the entire prior
  model `Content` with every `thoughtSignature` verbatim — Nano Banana 3
  enforces thought signatures in multi-turn edits with HTTP 400, including at
  `minimal` thinking. - **Branch only from approved checkpoints:** to retry a
  failed change, point `previous_interaction_id` at the **approved
  checkpoint's** `interaction_id`, never a rejected candidate's ID. Persist
  `session.json` (outside Git, under
  `~/.cache/heathandcity-hero-assets/sessions/...`) atomically after every API
  response so the `interaction_id` chain, checkpoints, prompts, settings, gate
  hashes and costs survive context compaction or restarts.

3. **Parameter and format hard rules (HTTP 400 if broken).** - Never send
  `seed`, `temperature`, `top_p`, `top_k`, `logprobs` or `max_output_tokens` on
  Nano Banana 3. `thinking_level` is the only quality and latency lever:
  `"minimal"` for tight background preservation and straightforward local edits,
  `"medium"` (default) for lighting and shadow integration, `"high"` for complex
  spatial layouts and layer decomposition. - Always set `response_format`
  `mime_type` to `"image/png"` — omitting it defaults opaque outputs to
  `image/jpeg`, which degrades protected pixels. - Preset `image_size` values in
  `response_format` are `"1K"`, `"2K"`, `"4K"`, `"8K"` (uppercase `K`). Exact
  16:9 tiers are `1344x756` (1K), `2720x1530` (2K) and `5440x3060` (4K); exact
  9:16 tiers are `756x1344` (1K), `1530x2720` (2K — exact mobile master size)
  and `3060x5440` (4K). Exact preset `aspect_ratio` values are `16:9`, `9:16`
  and the other 12 listed in rulebook section 13.8.2. - Extract images from
  `steps` entries with `type == "model_output"` by collecting `content` items
  with `type == "image"` (multi-image tasks such as layer decomposition return
  multiple images — do not read only `output_image`). Check `status` / finish
  reason before saving bytes.

4. **Hard binary masks (`BASE_IMAGE` + `MASK`) for local fixes up to 2K.** - Use
  native binary masks (not whole-frame prompt edits) for local defects such as
  the bottom desk lip, a blemish in one sky patch, or replacing or re-posing the
  cuboid in place. - Pass three `input` blocks: base PNG tagged with
  `annotations` (`type: "image_metadata"`, `reference_type: "base_image"`), mask
  PNG with `reference_type: "mask"`, and a `{"type": "text", ...}` instruction.
  Always tag both images (mandatory when any extra reference image is present).
  - Constraints: base image fully opaque PNG between ~`512x512` and the 2K
  budget (~4.2 MP, up to `2720x1530` at 16:9); mask lossless `image/png` (JPEG
  fails HTTP 400), exact same `WxH` (EXIF-oriented first), binary white >127 =
  edit, black <=127 = keep, at least 1 white pixel. At most 1 `MASK` and 1
  `BASE_IMAGE` per turn; incompatible with `task: "upscale"`, `task:
  "svg_layering"` and `system_instruction`. - **Omit `image_size` and
  `aspect_ratio`** on masked edits: output pixels are always pinned to exact
  `BASE_IMAGE` dimensions (`"4K"`/`"8K"` returns HTTP 400;
  `"1K"`/`"2K"`/`aspect_ratio` are ignored). Verify returned `PIL.Image.size`
  equals the base dimensions. - Masks blend softly at the boundary and do not
  update shadows outside the mask: **dilate masks past cast shadows, reflections
  and spill**, use `thinking_level: "minimal"` first, and **paste the returned
  patch back into checkpoint `M_k` through a separate feathered paste-back
  mask** so pixels outside the feather are bit-identical by construction.

5. **Soft masks and visual markup when lighting must harmonise.** For edits
  needing natural cast-shadow or reflection changes (or above 2K), draw a bold
  circle/box/arrow on a copy of the frame (or pass clean Image 1 plus marked
  Image 2 with explicit roles: "Image 1 is the clean original; Image 2 marks
  where to edit — make only that change with no markup") and `thinking_level`
  set to `"medium"`. Give every reference image an explicit role (up to 14
  images per turn, 10 object references at high fidelity). Pair geometry
  requests with a labelled layout sketch and scene-relative prose — never bare
  percentages.

6. **Exact box size and clean backgrounds without polygon chopping.** -
  Transparent cutouts (`response_format` with `background: "transparent"` and
  `mime_type: "image/png"`, prompt for "original canvas position and scale")
  extract a clean RGBA cuboid so exact width, height, centre-x and
  bottom-contact row are set in code, with the lid back corner intact — followed
  by a masked harmonisation pass over cuboid and contact shadow only (treat
  `alpha < 16` as empty when measuring bounding boxes). - Layer decomposition
  (`thinking_level: "high"`, `mime_type: "image/png"`, omit `background` or set
  `"auto"` — setting `"transparent"` makes Layer 0 transparent too) returns
  Layer 0 = inpainted background plus foreground RGBA layers. Layer 0 is
  regenerated across the whole frame, so blend it into the original **only
  inside a dilated mask** of removed objects.

7. **Native 4K finish: direct upsampling, never a "recreate at 4K" prompt.** -
  Set `generation_config` to `{"image_config": {"task": "upscale"}}` and
  `response_format` to `type: "image"` with `image_size: "4K"` and `mime_type:
  "image/png"`, and pass `previous_interaction_id` of the approved checkpoint
  turn (1K or 2K) or 1 to 14 image-only inputs. - **Send NO text prompt, NO
  `aspect_ratio`, NO `system_instruction`, NO search tools and NO
  `BASE_IMAGE`/`MASK` annotations** — any of these returns HTTP 400.
  `thinking_level` is ignored (0 thinking tokens billed). Allow at least 300 s
  client timeout. - Output preserves composition and aspect ratio: a `2720x1530`
  2K 16:9 plate upscales to `5440x3060` at `"4K"`; a `1344x756` 1K plate
  upscales 4x to `5376x3024` (both established desktop master sizes in rulebook
  section 2 rule 5). `8K` requires an input of at least 2K-class (~2.1 MP or
  long side >=4096 px); go 1K -> 2K -> 8K if ever needed. - After upsampling,
  re-measure `hw_box`/`hw_led` from pixels and re-run all numeric gates and
  non-regression checks (section 8 rule 3) before install. - **Draft-then-finish
  economy (operator-approved workflow, 1 January 2027):** iterate composition
  cheaply at `"image_size": "1K"` first ($0.0336 per image — desktop 1K 16:9 is
  `1344x756`, literally the logical builder space, so pixel measurements equal
  logical constants directly), using 1K hard masks or small crop masks (base at
  least 512 px on both sides) for local fixes and `thinking_level: "minimal"`
  for tight follow-ups. Only step to a 2K (`"2K"`, $0.0504) refinement turn if
  finer material or lighting planning is needed — and re-gate and re-critic it,
  because switching `image_size` re-renders the image rather than merely
  enlarging it. Once the operator approves the composition checkpoint, pay once
  for the expensive high-quality finish via direct upsampling (`task: "upscale"`
  with `image_size` `"4K"`, `$0.1134`, chained with `previous_interaction_id`
  and **no text prompt**), which preserves the approved composition. Do **not**
  spend 4K prompts on trial-and-error composition, and do **not** ask for a
  prompt-based 4K re-creation as the default finish.

8. **Cost logging, gates and approval remain binding.** - Google direct Paid
  Tier unit prices: $0.0336 (1K), $0.0504 (2K), $0.1134 (4K) and $0.3402 (8K)
  per output image, plus $1.50 per 1M input tokens ($0.00168 per 1,120-token
  reference image) and $7.50 per 1M text/thinking tokens. Log token usage,
  computed cost and HTTP status per call in `session.json` and
  `docs/HERO_VIDEO_PIPELINE.md`. - Code gates (`hero_gates.py`, updated 1
  January 2027): box geometry, pose and LED gates are now implemented in
  `scripts/hero_gates.py` and `--config` merges partial JSON over defaults
  (rulebook section 13.8.8). Always supply `box_target_roi` tightly around the
  cuboid and enable `bottom_lip_inner_min_ratio: 0.75` (`bottom_lip_scan_rows:
  40`) to catch interior lip stripes at rows `h-30..h-16`, and still verify box,
  pose and LED on a magenta/cyan overlay and 100% crop (never exit code 0
  alone). Use `scripts/nb_hero_session.py` for API calls (locked session writes,
  key by path, no retries on HTTP 402/429). - Every candidate must pass frozen
  code gates and two independent critic ACCEPTs (plus pairwise
  champion-challenger promotion over `M_k`, with ties/flips keeping `M_k`)
  before being shown to the operator. Never install a master, overwrite
  `upscaled_4x/`, commit or push without master backup
  (`upscaled_4x_bak_<ver>_pre_<change>/`) and explicit operator approval in the
  current turn. Follow rulebook section 11 and section 13.6 for same-commit
  constant/`js/app.js` map sync, cache-busting `?v=` bumps, single-scene rebuild
  and verification.

---

## 3. Stage 2: Exact Pixel Bezel & LED Measurement

Before encoding any scene, measure two pixel coordinates on the base image:

- `SCR = (x0, y0, x1, y1)`: inner blank screen rectangle (strictly inside the
  bezel frame). Verify aspect ratio is close to `16:9` on desktop. - `LED = (lx,
  ly)`: centre pixel of the amber power pin-light on the front face of the AI
  hardware box (restrict search strictly inside the box face so desk reflections
  are not misdetected).

Draw a bright magenta rectangle over `SCR` and a cyan circle over `LED` onto a
scratch preview PNG and inspect visually before committing to upscaling or video
encoding.

---

## 4. Stage 3: 5K Neural Super-Resolution (Eliminating Zoom Grain)

Cropping a `~530x300` px region from a `1344x756` JPEG and upscaling `2.6x–2.7x`
during zoom produces visible JPEG blocks and coarse grain. To keep zoomed
backgrounds razor-sharp:

1. Store model weights and upscaled masters **outside** the Git repository
  (under `~/.cache/huggingface` and the conversation artifact directory). 2. Run
  tiled 4x neural super-resolution using `onnxruntime` CPU inference with
  `JoPmt/Real_Esrgan_x2_Onnx_Tflite_Tfjs` (`ano_test/realesr-general-x4v3.onnx`,
  `4.87 MB`, dynamic NCHW float32): - `tile = 256`, `overlap = 24`, linear ramp
  feathering on inner tile edges so zero tile seams appear. - Output lossless
  PNG masters: `5376x3024` desktop, `3024x5376` mobile. 3. Run at most 1
  sequential process on ARM64 CPU (~3.5 minutes per image) to avoid
  `onnxruntime` thread contention. 4. During `zoom = 1.0`, the compositor now
  **downscales** (`~0.68x`) from `~2116x1190` px to `1440x810` instead of
  upscaling from JPEG.

---

## 5. Stage 4: UI Compositing & MP4 / WebP Encoding

Primary scripts in the repository:

- `scripts/build_hero_demo.py`: portable Command-Line Interface (CLI) encoder
  (`--scene all|new|<scene-id>`, `--assets-dir`, `--scratch-dir`), Pillow vector
  User Interface (UI) engine (`Inter-Medium` for the boxless editorial callout
  plus `Roboto` and `DejaVuSansMono` resolved across ChromeOS and Debian paths),
  5K coordinate scaling, multi-layer amber-gold opening box glow
  (`_apply_box_glow`), and system `ffmpeg` piping (with `imageio-ffmpeg`
  fallback). - `scripts/hero_scenes.py`: structured configs and UI renderers for
  the four additional scenarios (`canary-wharf-night`, `hampstead-garden`,
  `mayfair-evening`, `harley-street-clinic`) with measured screen, box, and
  Light-Emitting Diode (LED) coordinates plus dynamic badge pill widths.

Key invariants:

1. **Coordinate scaling:** Store original `1344x756` / `756x1344` coordinates
  and scale automatically by `bw / orig_w` and `bh / orig_h`. 2. **Opening
  attention glow, sleeping monitor & editorial hairline cue:** Each video opens
  cleanly on the lone appliance glowing softly before whip-panning to the
  sleeping monitor (matte charcoal glass). A tiny champagne-gold anchor dot
  rises into a whisper-thin vertical hairline and symmetrical horizontal
  baseline rule as tracked uppercase `Inter-Medium` lettering (`LOCAL AI ·
  OFFLINE`) lifts into view over a wide, invisible feathered radial scrim and
  tight optical drop shadow (no boxed sticker), then fades gently before the
  transition. 3. **Zoomed-in finish (no pull-back, no loop):** Once zoomed in
  and the interaction and follow-up chips finish, hold `18 frames` (`0.75s`) on
  the sharp completed answer screen and end the MP4 cleanly there. 4. **Zoom
  safe margins:** Desktop uses a uniform `60%` sweet-spot zoom (`target_h =
  scr_h / 0.60`, `target_cy = sy0_b + 0.270 * target_h`, giving `23.0%` top
  headroom and `17.0%` bottom margin) so the editorial headline stays crisp
  above the monitor bezel across laptops and wide screens. Mobile uses
  `pad_top=108, pad_bot=92`. 5. **Encoding flags (`24 fps`, audio stripped, fast
  start):** - `libx264 -profile:v high -pix_fmt yuv420p -crf 20 -preset medium`
  - `-movflags +faststart -an` - Use `-crf 21` or `22` with `-preset slow` if
  dense foliage/architecture pushes desktop MP4 size over `2.5 MB` or mobile
  over `1.3 MB`. 6. **Frame-0 WebP posters:** Exported from the wide
  establishing shot at `quality=84..86, method=6` for instant paint before video
  buffering. 7. **Synthetic data only:** `.example` domains, Ofcom drama phone
  numbers (`020 7946 0xxx` / `07700 900xxx`), fictional names, zero GMC/NHS
  numbers.

Example command:

```bash
python3 scripts/build_hero_demo.py --scene all \ --assets-dir
~/.cache/heathandcity-hero-assets/upscaled_4x
```

---

## 6. Stage 5: Website Integration & Updating Pages

Files wired for the hero opener and companion demo suite:

1. **`index.html`:** - Non-looping `<video id="hero-cinema-video">` (no `loop`
  attribute) so every scenario stops cleanly zoomed in on the completed answer
  screen. - Pre-paint inline `<script>` inside `#cinema-top` defines `SCENES`,
  exposes `window.__HC_HERO_SCENES`, honours `?scene=<id|index>`, avoids
  consecutive repeats via `sessionStorage.hc_last_hero_scene`, updates
  `<picture>` and `<video>` sources (preserving `prefers-reduced-motion` media
  guards), calls `vid.load()`, and exposes `window.__HC_HERO_SCENE`. -
  Single-line headline (`#cinema-headline`) with no small eyebrow line, opening
  every video with `"Local private AI on your desk."` (`0.0–2.7s`) before two
  unique selling-point lines (`2.7–5.8s` and `>= 5.8s` / ended), all at
  identical font size and vertical position: - `city-office`: `"Instant
  answers."` -> `"Nothing leaves your office."` - `canary-wharf-night`:
  `"On-premises. Zero cloud."` -> `"No monthly fees. Owned outright."` -
  `hampstead-garden`: `"Every answer cited."` -> `"Your files. Your rules."` -
  `mayfair-evening`: `"Works while you sleep."` -> `"Reports ready before
  breakfast."` - `harley-street-clinic`: `"Customised to your needs."` ->
  `"Installed in person."` Never duplicates the single `<h1>`. - Purely visual
  end frame with click-to-continue: the monitor inside the hero video stays
  non-interactive. Once `video.ended` fires, `.cinema-opener__stage` gains
  `.is-ended` (`cursor: pointer`) and clicking anywhere on the animation
  performs the same action as clicking `#cinema-explore-cue` (scrolling smoothly
  to `#top`). - Explore cue (`#cinema-explore-cue`) switches to `"Find out
  more"` on `ended`. - Left-edge vertical chapter rail (`<nav
  class="cinema-scene-selector">`, `176px` frosted obsidian-slate panel anchored
  at `left: 1.15rem; top: 50%`) holds `Examples` plus numbered chapters
  `01`–`05` (`Accounts & FX`, `Payment Fraud`, `Lease Archive`, `Morning
  Briefing`, `Medical Reporting`) with a `2px` Champagne Gold active left accent
  bar. Sits cleanly in the left margin beside the zoomed-in monitor bezel and
  hides automatically on narrow, tall, or short viewports (`max-width: 1099px`,
  `max-aspect-ratio: 4/3`, or `max-height: 480px`), where visitors switch via
  `#bridge-scene-select` below the film. Videos never auto-advance or change
  unless a visitor clicks a selector. - Warm Paper Follow-Up Bridge includes
  `#bridge-scene-select` so mobile and desktop visitors reading below the film
  can switch examples. - `#cinema-pause-btn` holds both pause bars
  (`.cinema-icon-pause`) and a right-pointing play arrow (`.cinema-icon-play`).
  - Bump `?v=` query strings on updated desktop MP4/WebP (`?v=14` across all
  five scenes), mobile MP4/WebP (`?v=14` across all five scenes), CSS (`?v=48`
  unified across all 37 HTML files, `features.css?v=2`), and JS (`?v=20261230b`)
  URLs. 2. **`css/styles.css`:** - `.page-home` and `.page-demo` share the
  compact 2-row mobile header. - Explicit `.cinema-pause-btn.is-paused` /
  `:not(.is-paused)` SVG rules guarantee clean pause-bar vs. right-arrow
  toggling. - `@media (min-aspect-ratio: 12/5)` switches video/poster to
  `object-fit: contain` on ultrawide displays. - `@media (max-width: 720px),
  (max-aspect-ratio: 3/4)` switches portrait/mobile video and poster to
  `object-fit: contain` (`object-position: center top`, `12px` bottom reserve)
  so shorter phone viewports never crop the typing prompt behind bottom
  controls. - `@media (prefers-reduced-motion: reduce)` hides the opener and
  replay link so static Warm Paper copy renders immediately. 3. **`js/app.js`:**
  - `initCinemaOpener()`: loads each video's three-line sequence
  (`applySceneHeadlines()` — shared `"Local private AI on your desk."` opener
  followed by two unique selling points), switching at `3.7s` and `7.4s` with
  identical font size and vertical alignment (poster fallback cycles all three
  lines every `2.8s` when autoplay is blocked; `.is-zoomed` triggers at `3.8s`
  for the very-short-phone fade guard below `540px` viewport height); switches
  `#cinema-explore-cue` to `"Find out more"` and marks `.cinema-opener__stage`
  as `.is-ended` (`cursor: pointer`) on `ended` so clicking anywhere on the
  finished animation triggers the same scroll to `#top` (no onscreen monitor
  interactivity); wires manual-only `selectScene()` on the five desktop selector
  pills and bidirectional `#bridge-scene-select` (never auto-switches on `ended`
  or scroll); syncs `#cinema-pause-btn` on `play`, `playing`, `pause`, `ended`,
  and click (`"Replay office film"` on end, restarting from `currentTime = 0` on
  click or via `.hero-replay-link`); guards initial `video.play()` promise with
  `if (userPaused) video.pause()`; pauses decoding via passive scroll check when
  `.warm-paper-sheet` covers the docked header and never auto-restarts a
  finished video on scroll. - `BRIDGE_SCENES`: synchronises the Follow-Up Bridge
  heading, 3 prompts, and `/demo/#<workflow>` deep-link with the active hero
  scene. 4. **Companion pages:** - `/demo/` 8-workflow suite
  (`demo/demos-data.js`, `demo/demos-suite.css`, `demo/demos-suite.js`; leave
  `demo/data.js` and `demo/app.js` intact). - `/tools/hardware-matcher/` static
  Office Hardware Matcher tool. 5. **Mandatory checks after every update:**
  ```bash python3 scripts/verify_site.py python3
  scripts/verify_no_private_data.py python3 scripts/serve_local.py ``` Verify
  all changed routes at `1280x800` and `360x800` in headless Chrome for `0`
  console errors, `0` horizontal overflow, `readyState >= 3`, and clean visual
  rendering before committing.

---

## 7. Completed Video Iteration (29 December 2026)

All 5 hero scenarios were regenerated and re-encoded with:

1. **Prominent opening AI-box glow:** Multi-layer double-swell amber-gold glow
  (masked elliptical backlight halo, under-glow desk bounce, and radiant
  three-ring LED flare) across `54 frames` (`2.25s`) desktop and `48 frames`
  (`2.0s`) mobile before zooming smoothly into the monitor. 2. **Zoomed-in
  finish (no pull-back, no loop):** Removed the final pull-back zoom across all
  5 desktop and 5 mobile MP4s and removed `loop` from `<video>`. Each video
  holds cleanly on the completed answer screen until the visitor replays via
  `#cinema-pause-btn` or `.hero-replay-link`. 3. **Five distinct unbranded
  generic hardware boxes:** Replaced all Apple / Mac Studio silhouettes with
  five distinct unbranded housings mixing small mini-PCs and larger studio-sized
  boxes across silver, white, and black: brushed-silver mini-PC (`city-office`),
  angular matte-black cuboid (`canary-wharf-night`), slim matte-white mini-PC
  (`hampstead-garden`), two-tone silver/black horizontal studio box
  (`mayfair-evening`), and warm-white/silver upright studio tower
  (`harley-street-clinic`). 4. **Portable build pipeline:** System `ffmpeg`
  preferred with `imageio-ffmpeg` fallback, ChromeOS/Debian Roboto font
  resolution, and external `--assets-dir` / `--scratch-dir` options (5K masters
  kept out of Git under `~/.cache/heathandcity-hero-assets/upscaled_4x`). 5.
  **Complete desk peripherals & manual selector:** All 10 desktop and mobile
  shots now include matching unbranded matte-black wireless keyboards and mice
  (`hampstead-garden` desktop regenerated; four mobile shots composited 5K-to-5K
  with soft contact shadows from each scene's own desktop master). Added a
  manual-only bottom video selector synced with the Follow-Up Bridge (`?v=4`),
  hidden on mobile and portrait video viewports. 6. **Live on-screen interactive
  monitor hand-off:** Replaced the floating `#cinema-end-overlay` pop-up with
  `#cinema-live-screen`, a pixel-aligned Warm Paper interactive screen inside
  `.cinema-opener__stage` across all five desktop and mobile scenarios
  (`css/styles.css?v=36`, `js/app.js?v=20261229g`). 7. **2560x1440 QHD desktop
  sharpness & full monitor interactivity:** Upgraded all five desktop MP4s and
  Frame-0 WebP posters from `1440x810` to native `2560x1440` Quad High
  Definition (QHD) with High Profile Level 5.0 (`+faststart`), `2x`
  (`2880x1620`) super-sampled vector desktop UI (`ScaledDraw`), and subtle
  optical unsharp filtering (`UnsharpMask(radius=0.85, percent=42,
  threshold=2)`) so both wide establishing shots and zoomed-in frames stay crisp
  on large monitors (`?v=5` desktop URLs; mobile `?v=4` unchanged). Made every
  control inside `#cinema-live-screen` interactive: all five `RECENT` sidebar
  threads per scene, `+ New private chat` view with four starter prompts,
  on-site status/privacy popover, clickable summary rows/cards, live prompt
  composer with keyword-matched local replies, and follow-up buttons. 8.
  **Three-register affordance system & coherent interaction model:** Refined
  `#cinema-live-screen` with strict visual separation between flat chrome,
  verified local evidence (including a unified mobile ledger sheet), and tactile
  Deep British Racing Teal interactive controls with visible resting chevrons,
  info/disclosure glyphs, and a single calm display-unlock sweep
  (`prefers-reduced-motion` compliant). Added 17 dedicated per-row drill-downs
  (`rowDetails`), instantaneous `RECENT` thread switching (`0ms` spinner) with
  contextual workspace chips, spatially anchored status/privacy popovers with
  `document`-level dismissal and focus return, a mobile `+` New Chat button,
  disabled empty composer state, and a four-stage local composer resolver
  (practice overview intents, stop-word-filtered scene search, cross- scene
  switch hints, and honest browser-preview fallback). 9. **Simplified
  post-animation flow (29 December 2026):** Removed `#cinema-live-screen` and
  all onscreen monitor interactivity so the final zoomed-in video frame remains
  purely visual. Renamed the ended explore cue to `"Find out more"` and wired
  clicks anywhere on `.cinema-opener__stage` after `video.ended` to perform the
  same scroll action (`css/styles.css?v=37`, `js/app.js?v=20261229h`;
  `2560x1440` desktop `?v=5` assets unchanged). 10. **Mobile 16:9 monitor
  aspect-ratio correction (29 December 2026):** Extended the matte-black monitor
  bezels upward on the three mobile 5K masters that had ultrawide
  (`2.24–2.48:1`) screens (`canary-wharf-night` → `1.780:1`, `hampstead-garden`
  → `1.776:1`, `mayfair-evening` → `1.775:1`), updated `mob_scr` in
  `scripts/hero_scenes.py`, added `--mobile-only` to
  `scripts/build_hero_demo.py`, and re-encoded those three mobile MP4s and
  Frame-0 WebP posters (`?v=5`). 11. **Single-line four-beat intro headlines (29
  December 2026):** Removed `.cinema-headline__eyebrow` so only one large line
  of text appears at a time across all five scenarios. Folded all four messages
  (`"Private AI on your desk."`, `"On-premises. Zero cloud."`, `"Client-owned
  hardware."`, `"Nothing leaves your office."`) cleanly across the full `~9s`
  film with `.is-zoomed` top-margin framing and a short-phone fade guard
  (`css/styles.css?v=38`, `js/app.js?v=20261229i`). 12. **Two rotating
  single-line headlines per video (29 December 2026):** Narrowed each video to
  strictly two calm beats — Pair 0 (`[0, 3]`: `"Private AI on your desk."` then
  `"Nothing leaves your office."`) and Pair 1 (`[1, 2]`: `"On-premises. Zero
  cloud."` then `"Client-owned hardware."`) — handing off at `3.8s` and rotating
  on every video switch and session refresh (`hc_last_headline_pair`),
  preserving `.is-zoomed` bezel clearance (`js/app.js?v=20261229j`). 13.
  **Unified headline font size & unique per-video pairs (29 December 2026):**
  Removed the `.is-zoomed` font-size reduction so Line 1 and Line 2 render at
  the exact same size on desktop and mobile. Replaced the two-pair rotation with
  five unique two-line selling-point pairs defined per scene in `SCENES`, synced
  pre-paint in `index.html` and on scene switches via `applySceneHeadlines()`
  (`css/styles.css?v=40`, `js/app.js?v=20261229k`). 14. **Exact vertical
  alignment between Line 1 and Line 2 (29 December 2026):** Removed the
  `.is-zoomed` padding shift so Line 1 and Line 2 share the exact same vertical
  position on desktop and mobile with zero jump (`css/styles.css?v=40`). 15.
  **Looser zoom headroom & frosted gold-bordered headline plaque (29 December
  2026):** Re-framed all five desktop MP4s (`target_h = scr_h / 0.54`, `26.5%`
  top headroom, `19.5%` bottom margin) and expanded mobile `pad_top` to `108`
  (`scripts/build_hero_demo.py`, `scripts/hero_scenes.py`) so the headline never
  overlaps the zoomed-in monitor bezel across real laptop and desktop Chrome
  viewports. Styled `#cinema-headline` beats as frosted obsidian-slate
  architectural plaques (`12px` radius, burnished-gold hairline border,
  `backdrop-filter: blur(14px)`) with `object-position: center 46%` (`?v=6`
  assets, `css/styles.css?v=41`, `js/app.js?v=20261229l`). 16. **Editorial
  radial scrim & 60% sweet-spot zoom (29 December 2026):** Replaced the dark
  bordered headline box with the modern luxury editorial standard: an invisible
  soft elliptical radial scrim (`radial-gradient`) paired with a 3-layer optical
  `text-shadow` and warm off-white type (`#f8f7f3`), preserving bright edge
  architecture with zero harsh borders or cartoon-like outlines. Tightened
  desktop zoom slightly from `54%` to `60%` (`23.0%` top headroom, `17.0%`
  bottom margin) and re-encoded all five desktop QHD MP4s (`?v=7`,
  `css/styles.css?v=42`, `js/app.js?v=20261229m`). 17. **Shared local private AI
  opening line (29 December 2026):** Added `"Local private AI on your desk."` as
  the universal first line across all five intro videos ahead of each scene's
  two unique selling points (`0.0–2.7s`, `2.7–5.8s`, `>= 5.8s` / ended), with
  pre-paint sync and 3-beat poster fallback cycling (`js/app.js?v=20261229s`).
  18. **Sleeping monitor wake-up & subtle LOCAL AI focus cue (29 December
  2026):** Added `_render_sleeping_screen()`, `_apply_device_cue()`, and
  `_opening_wake_and_cue()` in `scripts/build_hero_demo.py` so every desktop and
  mobile opener starts with the monitor asleep while the Mini-PC draws focus via
  its warm amber glow, delicate concentric LED ripples, and a compact
  slate-and-gold `LOCAL AI` hairline callout. The cue fades cleanly as the
  monitor wakes smoothly to Warm Paper before the single zoom glide (`?v=8`
  desktop, `?v=7` mobile, `js/app.js?v=20261229s`). 19. **Progressive "Originate
  & Unfurl" LOCAL AI cue (29 December 2026):** Added `_draw_partial_polyline()`
  and `_rounded_rect_halves()` in `scripts/build_hero_demo.py` so Frame 0 opens
  cleanly on the sleeping monitor and glowing Mini-PC, then a gold hairline
  draws outward from the device and splits symmetrically to trace the rounded
  `LOCAL AI` border as its slate fill and copy unfurl before fading out as the
  monitor wakes (`?v=9` desktop, `?v=8` mobile, `js/app.js?v=20261229t`). 20.
  **Warm Paper contrast upgrade for LOCAL AI cue (29 December 2026):** Updated
  `_apply_device_cue()` in `scripts/build_hero_demo.py` from dark slate to Warm
  Paper ivory (`#faf9f6`) with Deep Slate (`#0f172a`) monospace copy, a
  burnished-gold status dot and symmetrical border trace, and a soft blurred
  drop shadow composited beneath the tag so the callout lifts cleanly off dark
  and light scenes alike. Re-encoded all five desktop Quad High Definition (QHD)
  and five mobile MP4s plus Frame-0 WebP posters (`?v=10` desktop, `?v=9`
  mobile, `js/app.js?v=20261229u`). 21. **Mobile portrait framing fix for bottom
  cue overlap (29 December 2026):** Switched portrait/mobile video and poster
  rules inside `@media (max-width: 720px), (max-aspect-ratio: 3/4)` to
  `object-fit: contain; object-position: center top;` with a `12px` bottom
  reserve, tightened mobile `.cinema-headline` padding (`0.85rem 0.75rem
  1.5rem`) and bottom control offset (`0.45rem`, keeping `44px` touch targets),
  and lowered the short-phone headline fade guard to `max-height: 540px`
  (`css/styles.css?v=43`). On phones with browser address bars, the typing
  prompt bar and `Office AI` header now remain completely uncropped and clear of
  `"Find out more"` and the pause/replay button. 22. **Wes Anderson lateral-pan
  prototype on city-office & flat matte sleeping screen (29 December 2026):**
  Removed the diagonal reflection polygon from `_render_sleeping_screen()` in
  `scripts/build_hero_demo.py` so powered-off monitors show clean flat matte
  charcoal. Generated and 4x-upscaled `city_office_pano_4x.png` (`5376x3024`,
  wide continuous oak desk separating the lone unbranded brushed-silver Mini-PC
  on the left from the monitor, keyboard, and mouse on the right). Added
  `ease_in_out_quint()`, `compose_pano_desktop_frame()`,
  `compose_pano_mobile_wide()`, and the panoramic Act-1 -> level lateral-pan ->
  Act-3 zoom pipeline for `city-office` (`?v=11` desktop, `?v=10` mobile,
  `js/app.js?v=20261229v`). 23. **Two-Shot Architectural Cinema on
  mayfair-evening & interactive Hardware Tour section (29 December 2026):**
  Generated and 4x-upscaled `mayfair_evening_hw_hero_4x.png` (`5376x3024`,
  unbranded sculptural workstation alone on the walnut desk beneath the
  full-height twilight Georgian study). Added `TWO_SHOT_SCENES`,
  `_horizontal_motion_blur()`, `_whip_pan_frame()`, motion-gated `UnsharpMask`,
  `-preset slow`, `LOCAL AI · OFFLINE` callout support, and a live blurred-room
  mobile UI backdrop (`backdrop_bg` in `scripts/hero_scenes.py`) inside
  `scripts/build_hero_demo.py`. Re-encoded `mayfair-evening` desktop and mobile
  (`?v=12` / `?v=11` after extending Act 1 to `3.50s` desktop / `3.33s` mobile
  and supersampling `_apply_device_cue()` at 4x with `rounded_rectangle` border
  completion and `20`-step arcs), added per-scene headline timings (`3.7s` /
  `7.4s` for Mayfair, `2.6s` / `6.0s` default), exported
  `img/hardware-appliance-tour.webp` (`1280x720`), and added the self-paced
  `#hardware-tour` section below the hero. 24. **Unified Two-Shot Architectural
  Cinema across all five scenes (30 December 2026):** Generated and 4x-upscaled
  dedicated sculptural Act-1 hardware hero plates (`5376x3024`, stored outside
  Git) for `city-office`, `canary-wharf-night`, `hampstead-garden`, and
  `harley-street-clinic`. Added all four to `TWO_SHOT_SCENES`, added
  `_build_two_shot_city_videos()` and blurred-room `backdrop_bg` support to
  `render_mobile_ui()`, unified `DEFAULT_BEAT_TIMINGS` in
  `js/app.js?v=20261229y` to `3.7s` / `7.4s` (`z=5.5s`), and re-encoded all four
  desktop Quad High Definition (QHD) and mobile MP4s plus Frame-0 WebP posters
  (`?v=12` desktop, `?v=11` mobile across all five scenes). 25. **Boxless
  Floating Architectural Hairline Rule callout (30 December 2026):** Replaced
  the boxed monospace Warm Paper sticker inside `_apply_device_cue()`
  (`scripts/build_hero_demo.py`) with a boxless Floating Architectural Hairline
  Rule matching the hero headline aesthetic: uppercase `Inter-Medium`
  (`FONT_EDITORIAL`) with wide tracking (`0.22`), warm alabaster ink, a delicate
  champagne-gold anchor dot and vertical stem sweeping into a symmetrical
  horizontal baseline rule, a wide feathered elliptical radial scrim (with
  per-scene `cue_scrim` tuning for `canary-wharf-night` and
  `harley-street-clinic`), and a tight optical glyph shadow rendered at 4x
  Region of Interest (ROI) supersampling with Lanczos downsampling. Re-encoded
  all five desktop Quad High Definition (QHD) and mobile MP4s (`?v=13` desktop,
  `?v=12` mobile, `js/app.js?v=20261229z`). 26. **Hardware tour moved to top of
  main body (30 December 2026):** Moved `#hardware-tour` to open `<main
  id="top">` immediately below the intro film and docked header, above
  `.hero-section--sheet`. Switched its image to `loading="eager"`, flipped
  `.hero-tour-link` to point upward (`&uarr;`), replaced undefined
  `var(--bg-paper)` with `var(--bg-primary)`, moved the divider rule to
  `border-bottom`, and matched desktop/mobile vertical padding
  (`css/styles.css?v=45`). 27. **Boxless callout contrast upgrade (30 December
  2026):** Upgraded `_apply_device_cue()` in `scripts/build_hero_demo.py` to
  keep the `LOCAL AI · OFFLINE` callout completely boxless while raising
  contrast over busy textures: switched `FONT_EDITORIAL` to `Inter-SemiBold.otf`
  (`16.5` desktop / `12.2` mobile, tracking `0.20`), added feathered local
  optical bokeh scaled by `fill_a * cue_alpha` so backgrounds return razor-sharp
  before the whip-pan, introduced a dual-layer feathered atmospheric scrim,
  added a three-layer optical glyph shadow for light ink, and added a dark-slate
  ink / burnished antique-gold variant (`cue_tone: "dark"`) for sunlit plaster
  walls (`city-office` and `harley-street-clinic`). Re-encoded all five scenes
  with verified H.264 `24` frames per second (fps) output inside size budgets
  (`city-office`: `2788 KB` desktop, `532 KB` mobile; `canary-wharf-night`:
  `3324 KB` desktop, `612 KB` mobile; `hampstead-garden`: `3240 KB` desktop,
  `920 KB` mobile; `mayfair-evening`: `3188 KB` desktop, `680 KB` mobile;
  `harley-street-clinic`: `2948 KB` desktop, `532 KB` mobile), unified on
  `?v=14` desktop / `?v=13` mobile. 28. **Left floating chapter rail replaces
  bottom selector (30 December 2026):** Moved `.cinema-scene-selector` off the
  bottom-centre of `.cinema-opener` (where it overlapped the zoomed-in monitor
  bezel and prompt bar on laptop/desktop browser viewports such as `1366x660`
  and `1440x740`) into a `176px` vertical frosted obsidian-slate chapter rail
  (`left: 1.15rem; top: 50%`) with numbered `01`–`05` buttons and a `2px`
  Champagne Gold active left accent bar (`css/styles.css?v=47` unified across
  all HTML pages). Hides cleanly on narrow/tall/short viewports (`max-width:
  1099px`, `max-aspect-ratio: 4/3`, or `max-height: 480px`), deferring to
  `#bridge-scene-select` below the film. 29. **Mobile callout scale-up &
  site-wide mobile aesthetic pass (30 December 2026):** Scaled up the
  mobile-only branch of `_apply_device_cue()` in `scripts/build_hero_demo.py` to
  `21px` `Inter-SemiBold` (`0.15` tracking, `1.8px` hairline rule, `3.2px` dot,
  proportionally padded bokeh/scrim; desktop geometry unchanged) and re-encoded
  all five `540x960` mobile MP4s (`?v=14`, `js/app.js?v=20261230b`:
  `city-office` `536 KB`, `canary-wharf-night` `628 KB`, `hampstead-garden` `928
  KB`, `mayfair-evening` `688 KB`, `harley-street-clinic` `536 KB`). Completed a
  site-wide mobile aesthetic audit (`390x844` and `360x800`), promoting the
  sleek `103px` 12-column two-row header across all 36 pages with action
  buttons, fixing `.digest-badge` and `.eyebrow` wrapping, correcting mobile
  `<h1>` vs. `<h2>` hierarchy, making `.hero-actions` full width on `<= 560px`,
  adding footer link touch padding, and tightening mobile spacing in
  `features/features.css?v=2` (`css/styles.css?v=48` unified across all 37 HTML
  files). 30. **Hybrid City of London master upgrade (`city-office`, 30 December
  2026):** Rebuilt all three `city-office` source plates (Act-1 hardware hero,
  Act-2/3 desktop workstation, and mobile portrait) via OpenRouter's Unified
  Image Application Programming Interface (API) using a two-stage hybrid
  workflow: `openai/gpt-image-2.6-sunburst` (`high`) for dead-level composition
  and accurate City of London landmarks (22 Bishopsgate, 122 Leadenhall Street /
  The Cheesegrater, 30 St Mary Axe / The Gherkin, classical Portland-stone
  rooftops and Wren spires), upgraded with `google/gemini-nano-banana-3` at
  native `4K` (`5440x3060` desktop) and `2K` (`1530x2720` mobile). Updated
  `DESK_SCR`, `DESK_BOX`, `DESK_LED`, `MOB_SCR`, `MOB_BOX`, `MOB_LED`, and
  `TWO_SHOT_SCENES["city-office"]` (`act1_breath: 0.0`, `cue_tone: "light"`,
  `cue_scrim: 185`, `desk_crf: 24`) in `scripts/build_hero_demo.py`, and
  re-encoded `hero-office` MP4s and posters (`3114 KB` desktop, `866 KB` mobile;
  `?v=15`, `js/app.js?v=20261230c`). 31. **Warm golden-sunlit `city-office`
  rebuild & full-bleed `9:16` mobile Act-1 fix (30 December 2026):** Replaced
  the overcast pale `city-office` plates with warm golden-morning clear-blue-sky
  City of London masters via the same two-stage OpenRouter pipeline
  (`openai/gpt-image-2.6-sunburst` followed by `google/gemini-nano-banana-3` at
  `5440x3060` desktop and `1530x2720` mobile), omitting the asymmetrical chair
  back from Act 1. Added a dedicated full-bleed `9:16` portrait Act-1 plate
  (`city_office_hw_mob_4x.png`) and native `mob_hw_base` handling in
  `comp_hw_mob()` inside both `_build_two_shot_city_videos()` and
  `_build_two_shot_scene_videos()`, eliminating the blurred top and bottom
  letterbox bands on mobile. Updated `city-office` coordinates, Light-Emitting
  Diode (LED) anchors, and `cue_blur: 12.0`, `mob_crf: 20` in
  `scripts/build_hero_demo.py`, and re-encoded `hero-office` MP4s and posters
  (`3417.0 KB` desktop, `1032.1 KB` mobile; `?v=16`, `js/app.js?v=20261230d`).
  32. **Natural `10:30 AM` daylight `city-office` & zero-blur editorial straight
  cut (30 December 2026):** Relit all four `city-office` masters (`5440x3060`
  desktop, `1530x2720` mobile) from overly warm golden-hour sunset to crisp,
  realistic late-morning clear-sky London daylight via OpenRouter
  (`google/gemini-nano-banana-3`), removing orange sunset flare and keeping
  restrained neutral silver, Portland stone, and oak tones. Replaced the
  `8`-frame horizontal whip-pan inside `_build_two_shot_city_videos()` only
  (leaving the other four scenes untouched) with a unified `150`-frame (`6.25
  s`) editorial straight cut at `24` frames per second (fps): locked-off
  `84`-frame Act 1 with `smoothstep` callout fade-out, `4`-frame micro-breath
  hold, instant cut at frame `88`, `8`-frame still room hold with subtle amber
  Light-Emitting Diode (LED) hand-off on the right-hand Mini-PC, `18`-frame
  stationary monitor wake (`0%` zoom), `36`-frame quintic `smootherstep` glide,
  and clean post-zoom mobile card handover (`2908.8 KB` desktop, `905.2 KB`
  mobile, `10.375 s`; `?v=17`, `SCENE_BEAT_TIMINGS["city-office"]` in
  `js/app.js?v=20261230e`). 33. **Bespoke City of London appliance,
  optical-centre Act 1 & bokeh redesign (`city-office`, 30 December 2026):**
  Designed a characterful, non-generic City of London appliance via Google AI
  Pro (`image-generator` subagent) and recomposed all four matched `city-office`
  plates in native `4K`/`2K` via OpenRouter (`google/gemini-nano-banana-3`,
  `5440x3060` desktop, `1530x2720` mobile). Act 1 centres a satin dark-bronze
  and fluted smoked-walnut appliance with brushed-brass upper bevel, knurled
  power button, pinhole amber Light-Emitting Diode (LED), and milled port bay at
  `y=45%-71%` against calm `f/1.8` London skyline bokeh in realistic `10:30 AM`
  daylight. Act 2 pairs it with a unique coordinated City workstation: stitched
  dark-espresso leather desk mat, dark-bronze studio display, executive
  dark-bronze mechanical keyboard with brass rotary dial, and matching sculpted
  mouse. Updated coordinates and `alt` copy, leaving the other four scenes
  untouched (`1936.6 KB` desktop, `563.0 KB` mobile; `?v=18`,
  `js/app.js?v=20261230f`). 34. **Real `4K` City of London skyline backdrop &
  builder acceleration (`city-office`, 30 December 2026):** Composited a real
  `4K` daytime City of London photograph (`cand4_2024_no_cranes.jpg`,
  `4032x3024`, Matt Brown, 5 October 2024, Creative Commons Attribution 2.0 (`CC
  BY 2.0`), zero ShareAlike or non-commercial restriction) deterministically
  behind all four `city-office` office windows using Pillow and NumPy with zero
  Artificial Intelligence (AI) regeneration over the photograph, preserving
  authentic skyscraper glass reflections. Applied gentle keystone straightening,
  restrained `10:30 AM` daylight grading, linear-light circular disc optical
  bokeh (`f/1.8` Act 1, `f/3.2` Act 2), exact outer polygon masks for the
  appliance lid, monitor bezel, tapered stand, and ceramic mug rim, and a
  discreet `CC BY 2.0` footer credit in `index.html`. Accelerated
  `scripts/build_hero_demo.py` with static Act-1/Act-2 plate caching, `4`-core
  `ThreadPoolExecutor` zoom rendering, and an optional `--fast` Intel Video
  Acceleration Application Programming Interface (VA-API) encoder (`h264_vaapi`
  on `/dev/dri/renderD128`) while keeping `libx264 -preset slow` as the
  production default (`2m42s` for both `--fast` and production vs. `3m39s`
  baseline, showing per-frame Python/Pillow Act-1 compositing is the next
  bottleneck). Production Quad High Definition (QHD) assets: `1738.5 KB` desktop
  (`2560x1440`, `144.8 KB` poster) and `604.0 KB` mobile (`540x960`, `38.3 KB`
  poster), `24` frames per second (fps), `10.375 s`; `?v=19`,
  `js/app.js?v=20261230g`; other four scenes untouched. 35. **Full Intel
  `i3-9100T` builder optimisation (`build_hero_demo.py`, 30 December 2026):**
  Eliminated full-frame `2560x1440` `RGBA` allocations and repeated
  `GaussianBlur` passes inside `_apply_box_glow()` and `_apply_device_cue()`
  using thread-safe Region of Interest (ROI) LRU caches (`_BOX_GLOW_CACHE`,
  `_CUE_BOKEH_CACHE`, `_CUE_SCRIM_CACHE`, `_CUE_TEXT_CACHE`, plus optional
  `static_bg_key` for locked-off Act-1 plates). Added `_AsyncFrameWriter`
  (bounded background queue overlapping Pillow rendering with `ffmpeg` encoding)
  and extended `4`-core `ThreadPoolExecutor` parallelism across Act 1 (`84`
  frames), Act 2 wake (`18` frames), Act 3 zoom (`36` frames), and Act 4 UI
  frames (with thread-local font loaders). Single-scene `city-office` benchmarks
  on the 4-core `i3-9100T` dropped from `3m39s` baseline (`2m42s` after initial
  caching) to **`32.9 s`** with `--fast` Intel VA-API (`6.6x` faster) and
  **`38.4 s`** with production `libx264 -preset slow` (`5.7x` faster). Visually
  verified zero regression in `city_ts_desk_cue.png` and `city_ts_mob_cue.png`;
  existing `?v=19` assets left intact pending `city-office` `?v=20` regeneration
  (`docs/CITY_OFFICE_V20_HANDOVER.md`). 36. **`city-office` `?v=20` low-desk,
  locked-camera regeneration (30 December 2026):** Regenerated the four
  `city-office` plates with `google/gemini-nano-banana-3` through OpenRouter
  (`8` generations, about `$0.85`): desktop anchors `B_v20_desk_4k.jpg` and
  mobile `C_v20_mob_desk_2k.jpg`, with `A_v20_hw_4k.jpg` and
  `D_v20_mob_hw_2k.jpg` derived with locked cameras. Desk back edge at about
  `83%` of height (`~17%` desk) on desktop and `78%` on mobile; mullions and
  desk edge match within `0.05%` between acts. Composited the real `4K` City of
  London photograph (`cand4_2024_no_cranes.jpg`, `CC BY 2.0`) with zero AI over
  the photo: no exposure lift, highlight shoulder keeping the 98th percentile at
  `204/255`, calibrated midtone lift, and a blue-sky-only saturation boost after
  both Critique Gate B reviewers judged the sky dull. Act 1 and Act 2 use
  identical source crops and destination rectangles. Updated `DESK_SCR/BOX/LED`,
  `MOB_SCR/BOX/LED`, `TWO_SHOT_SCENES` boxes and both `cue_*` settings
  (`cue_scrim` `115`, `cue_blur` `3.0`) in `scripts/build_hero_demo.py`.
  Production assets: `1646.7 KB` desktop (`2560x1440`, `178.1 KB` poster) and
  `632.2 KB` mobile (`540x960`, `42.0 KB` poster), `24` fps, `10.375 s`, built
  in `39 s`; `?v=20`, `js/app.js?v=20261230i`; other four scenes untouched. 37.
  **`city-office` `?v=21` elevated-skyline regeneration (30 December 2026):**
  Replaced the ground-level skyline with an elevated view from St Paul's
  Cathedral's gallery (LittleRoamingChief, `CC BY 2.0`, `5472x3648`), trimmed at
  `y=3137` to remove the low-rise foreground. Generated four new office plates
  with `openai/gpt-5.4-image-2` through OpenRouter (about `$0.17` total) using
  the trimmed photograph as backdrop, then upscaled with tiled Real-ESRGAN to
  `5440x3060` desktop and `1530x2720` mobile. Measured new screen, appliance and
  LED coordinates and updated `scripts/build_hero_demo.py`. Production assets:
  `1854.6 KB` desktop (`2560x1440`, `224.8 KB` poster) and `823.6 KB` mobile
  (`540x960`, `60.3 KB` poster), `24` fps, `10.375 s`, built in `38 s`; `?v=21`,
  `js/app.js?v=20261230j`; footer attribution updated; other four scenes
  untouched. 38. **`city-office` `?v=22` transition and screen-edge fix (30
  December 2026):** Replaced the editorial straight cut between Act 1 and Act 2
  with the same 8-frame directional whip-pan used by the other four scenes
  (`max_blur=130` desktop, `72` mobile). Corrected the v21 screen overlay to use
  the inner monitor rectangle inside the bezel groove (desktop
  `2101,1627,3343,2310`, mobile `440,1752,1029,2052`), added
  `_paste_screen_ui()` rounded-corner clipping, and rebuilt assets: `2201.4 KB`
  desktop and `956.1 KB` mobile, `24` fps, `10.375 s`; `?v=22`,
  `js/app.js?v=20261230k`; other four scenes untouched. 39. **`city-office`
  `?v=23` straight-verticals skyline fix (30 December 2026):** The v21/v22
  skyline was an image-model repaint upscaled with Real-ESRGAN; the upscaler
  exaggerated the model's uneven facade striping into visibly warped vertical
  lines in the Act 3 zoom. Replaced the glass area of the v21 office plates with
  the exact trimmed St Paul's photograph at full master resolution
  (pane-specific masks, per-plate desk horizons, identical world placement
  within each pair), keeping the generated office foreground. Tower verticals
  are now the photograph's own. Rebuilt assets: `1722.3 KB` desktop
  (`2560x1440`, `130.4 KB` poster) and `630.4 KB` mobile (`540x960`, `29.6 KB`
  poster), `24` fps, `10.375 s`; `?v=23`, `js/app.js?v=20261230l`; other four
  scenes untouched. 40. **`city-office` `?v=24` straight-verticals without
  Real-ESRGAN (30 December 2026):** `?v=23` replaced the skyline with the raw
  photograph, which the operator rejected. Reverted to the liked v21
  OpenAI-generated plates (`openai/gpt-5.4-image-2` via OpenRouter, generated
  using the trimmed St Paul's skyline as backdrop) and replaced the Real-ESRGAN
  4x upscale with plain Lanczos plus mild `UnsharpMask` (`radius=1.1`,
  `percent=45`, `threshold=2`). Side-by-side crops proved Real-ESRGAN, not the
  raw plate, caused the warped facade verticals. Result: the exact liked skyline
  with straight verticals, plus the whip-pan transition and bezel screen fit
  from `?v=22`. Rebuilt assets: `1976.9 KB` desktop (`200.3 KB` poster) and
  `899.7 KB` mobile (`61.0 KB` poster), `24` fps, `10.375 s`; `?v=24`,
  `js/app.js?v=20261230m`; other four scenes untouched. Operator's model
  reference for regenerating images on OpenRouter: - Latest elevated-skyline
  plates (`?v=21` to `?v=23`): generate with `openai/gpt-5.4-image-2` (about
  `$0.17` for four plates); avoid Real-ESRGAN on fine vertical facades (causes
  warping), or verify verticals after upscaling. - Earlier two-stage hybrid
  drafts (`?v=15` to `?v=16`): `openai/gpt-image-2.6-sunburst` at high quality,
  followed by `google/gemini-nano-banana-3` for the `4K`/`2K` finish. 41.
  **`city-office` `?v=25` native-resolution skyline finish (30 December 2026):**
  `?v=24` fixed the warped lines but the zoom was still soft and JPEG-artefacted
  because the OpenAI plates were only `1536x864` (`~572` source pixels across a
  `2560` zoomed frame). Finished the liked plates to native `4K`/`2K` with
  `google/gemini-nano-banana-3` (`4K` for desktop `B` and Act 1 `A`, `2K` for
  mobile Act 2 `C`), keeping identical framing and positions. Mobile Act 1 `D`
  remains the Lanczos-upscaled v21 plate because OpenRouter returned HTTP `402`
  on the fourth call. Updated `DESK_SCR` to `(519.56, 402.21, 825.42, 570.95)`.
  Rebuilt assets: `2085.1 KB` desktop (`2560x1440`, `205.5 KB` poster) and
  `872.4 KB` mobile (`540x960`, `61.0 KB` poster), `24` fps, `10.375 s`, `43 s`
  build; `?v=25`, `js/app.js?v=20261230n`; other four scenes untouched. 42.
  **`city-office` `?v=26` layered real-photo background and office foreground
  (30 December 2026):** Used the exact St Paul's photograph (trimmed, `0.95x`
  desktop / `0.83x` mobile placement aligned to the liked composition's tower
  positions) as the full-resolution background layer, with the AI-generated
  office (piers, mullions, desk, mug, monitor and appliance) matted out with
  object-shaped polygons and composited in front. Desktop foregrounds are the
  native `4K` gemini-nano- banana-3 finishes from `?v=25`; mobile Act 2 is
  native `2K`. Zero AI over the skyline photograph, straight photographic
  verticals, no rectangular cut-out gaps, identical placement within each Act
  1/Act 2 pair. Keeps the whip-pan transition and bezel screen fit. Rebuilt
  assets: `2012.7 KB` desktop (`179.4 KB` poster) and `656.4 KB` mobile (`36.2
  KB` poster), `24` fps, `10.375 s`; `?v=26`, `js/app.js?v=20261230o`; other
  four scenes untouched. 43. **`city-office` `?v=27` eye-level horizon and
  plumb-vertical fix (31 December 2026):** In `?v=26` the background
  photograph's true distant horizon sat at `77.5%` of frame height against Plate
  B's `48.9%` desk vanishing point (VP), about a `29%` conflict, with `+9.88°`
  upward camera tilt leaning `22 Bishopsgate` beside dead-plumb window mullions.

Strategy: Option A, an elevated real photograph. The initially calibrated
Horizon 22 candidate (`cand5_h22_stpauls`) was set aside because the source
panorama had a twin-spire stitch ghost on The Shard and flat milky haze needing
a synthetic blue-sky grade. Selected instead was Martin Pettitt's `The Shard,
The View From The Viewing Platform` (`File:The Shard, The View From The Viewing
Platform (9329576286).jpg`, `6000x4000`, Creative Commons Attribution 2.0 (`CC
BY 2.0`)), shot from The Shard viewing platform at about `244 m` elevation with
natural blue sky and white cumulus. Zero Artificial Intelligence (AI) over the
photograph, `$0` OpenRouter spend, and fully offline deterministic Pillow and
NumPy compositing (`composite_v27.py` and `verify_v27.py` stored outside the
repository in `~/.cache/heathandcity-hero-assets/scratch/city_v20/`). Active
`?v=26` masters backed up to
`~/.cache/heathandcity-hero-assets/upscaled_4x_bak_v26/`.

Reused the exact `?v=25` clean foreground plates (`A_v25_hw_4k.jpg`,
`B_v25_desk_4k.jpg`, `C_v25_mob_desk_2k.jpg`, and the clean pre-`v26` mobile
hardware plate from `upscaled_4x_bak_v25/city_office_hw_mob_4x.png`) with the
exact `?v=26` foreground alpha masks (recovered by background inversion and
verified to reproduce `?v=26` foregrounds with `0` max diff on the eroded
interior core). Consequently `DESK_SCR`, `DESK_BOX`, `DESK_LED`, `MOB_SCR`,
`MOB_BOX`, `MOB_LED` and `TWO_SHOT_SCENES["city-office"]` in
`scripts/build_hero_demo.py` are unchanged (zero diff in the builder);
foreground desk geometry matches `?v=25` and `?v=26` exactly.

Calibration used roll levelling (about `0.12°`) plus exact vertical VP
rectification (the VP placed below the frame from pinhole `24 mm` geometry, `vy`
positive, verified by the `3.64e-12 px` rectification spread identity), placing
the true distant horizon at `y_H = 1497` (`48.92%`) on desktop and `1333`
(`49.01%`) on mobile, with identical background placement within each Act 1 and
Act 2 pair so the skyline never jumps on the 8-frame whip-pan. Gherkin (`30 St
Mary Axe`) is framed wholly inside the left desktop pane; the left construction
crane jib is excluded by the source-window bounds (`min x_src` desktop `1239`
versus the hazard minimum `1200`); the mobile red crane mast is occluded behind
the right mullion (measured column `1209` inside mullion `1196-1230`).

Grade applied a hue-preserving highlight shoulder and a `2.5%` cool glazing
veil, plus a gentle Gaussian blur (`radius=1.0` desktop, `0.8` mobile),
identical within each act pair.

Verified measurements: `y_horizon_bg` desktop `1488 px` (`48.63%`, centre
corroboration `1512` = `49.41%`) and mobile `1369 px` (`50.33%`, right `1362` =
`50.07%`); the horizon-to-Act-2-desk-VP gap is `14 px` = `0.47%` (gate `<= 4%`,
down from `29%`); `vy_desk_act2` is programmatic `(2708, 1502)` (`49.1%`);
mullion mean lean is `0.070°` versus the rectangular white-tower vertical median
lean of `0.584°` (difference `0.514°`, gate `<= 1°`); glass `p98` in
Red-Green-Blue (RGB) is `[162, 164, 190]` desktop and `[157, 162, 179]` mobile
(gate `<= 210`); foreground preservation max abs diff is `0` on all four plates.
`verify_v27.py` re-run independently by the main session passed with exit code
`0`.

Rebuilt assets with `python3 scripts/build_hero_demo.py --scene city-office` in
`43.5 s`: desktop `2333.4 KB` (`2560x1440`, `24` frames per second (fps),
`10.375 s`, poster `237.6 KB`) and mobile `725.2 KB` (`540x960`, `24` fps,
`10.375 s`, poster `41.3 KB`), within the `<= 3.5 MB` and `<= 1.5 MB` gates.
Bumped `?v=26` to `?v=27` in `index.html` and `js/app.js`
(`js/app.js?v=20261231a`); footer attribution updated to Martin Pettitt (`CC BY
2.0`) with a change note; the other four scenes are untouched. Live browser
inspection at `1920x930` desktop and `390x664` mobile loaded the `?v=27` video
URLs and verified the Act 1 `LOCAL AI · OFFLINE` callout, the whip-pan midpoint,
Act 2 and the zoomed final frame, with `0 px` horizontal overflow and a clean
rounded-corner bezel User Interface (UI) fit. 44. **`city-office` `?v=28` Nano
Banana close City skyline (31 December 2026):** The operator rejected `?v=27`'s
real-photo backdrop as too zoomed out and directed a new City of London skyline
via Nano Banana on OpenRouter, then asked that it look consistent with the other
four scenes rather than standing out. Supersedes `?v=27`.

Model and generation: `google/gemini-nano-banana-3` via OpenRouter
`/api/v1/images`. Before the operator top-up, seven attempts at balance
`$0.6812` returned HTTP `402` pre-authorisation rejections at `$0` charge
(estimate ~`$0.98+`). After the operator top-up to `$10.6812`, office anchors
and hardware variants were generated (`4K` desktop `B`/`A`, `2K` mobile `C`
retry/`D`; total `$0.4698` for five calls including rejected mobile `C` attempt
1), followed by two dedicated pure unobstructed skyline plates
`S_v28_sky_desk_4k.jpg` (`5440x3060`, `$0.1237`) and `S_v28_sky_mob_2k.jpg`
(`1530x2720`, `$0.0596`) derived from the accepted close skyline. Total
OpenRouter spend was `$0.6531`, with final balance `$10.0281` verified. The key
was never printed or committed; scripts `gen_v28.py`, `composite_v28.py` and
`verify_v28.py` are in `~/.cache/heathandcity-hero-assets/scratch/city_v20/`
(outside the repository).

Composition without patching: early patching of monitor/appliance boxes into
backgrounds left visible seams above Act 1 appliances and was removed entirely.
Final `composite_v28.py` uses the pure unobstructed skyline plates alone as
background (Lanczos resize, pure vertical horizon lock with top sky reflection
fill inside uniform blue sky, seam-free at the `100%` check, the same
hue-preserving highlight grade and `2.5%` veil and Gaussian blur `1.0`/`0.8`),
composited with exact `?v=25` clean foregrounds and exact `?v=26` foreground
alpha masks. Identical background for desktop `A` and `B` and for mobile `C` and
`D` (pair identity max diff `0` outside mask unions), so the skyline never jumps
on the whip-pan. Close City cluster: 22 Bishopsgate, Gherkin,
Cheesegrater/Scalpel, Walkie-Talkie, church spire, rooftops and blue sky with
cumulus. `DESK_SCR/BOX/LED`, `MOB_*` and `TWO_SHOT_SCENES["city-office"]` in
`scripts/build_hero_demo.py` unchanged (zero builder diff); `?v=27` masters
backed up at `upscaled_4x_bak_v27/`; `?v=26` backup at `upscaled_4x_bak_v26/`.

Verified gates (`verify_v28.py` independently re-run by the main session, exit
`0`): horizon `y1497` (`48.92%`) desktop and `y1333` (`49.01%`) mobile;
horizon-to-Act-2-desk vanishing point (VP) gap `5 px` = `0.17%` (gate `<= 4%`,
`vy_desk_act2` programmatic `(2708, 1502)`); mullion leans `0.025°` and `0.043°`
(mean `0.034°`, clean-sky region of interest (ROI)); rectangular tower vertical
median lean `0.000°` and `0.363°` (gate `<= 1°`); glass `p98` Red-Green-Blue
(RGB) `[188, 188, 207]` desktop and `[184, 184, 200]` mobile (`<= 210`); upper
sky `B > G > R`; foreground preservation max diff `0` on all four plates.
Checked visually against `canary-wharf-night`, `hampstead-garden` and
`harley-street-clinic` (`compare_four_scenes.jpg`) and at `100%` zoom around Act
1 appliances (`act1_patch_zones_zoom.png`, zero seams, posts or ghosts).

Rebuilt `city-office` assets only: `python3 scripts/build_hero_demo.py --scene
city-office` in `42.2 s`: desktop `2431.1 KB` (`2560x1440`, poster `274.1 KB`)
and mobile `857.7 KB` (`540x960`, poster `54.4 KB`), `24` frames per second
(fps), `10.375 s` (within `<= 3.5 MB` and `<= 1.5 MB`). Bumped `?v=27` to
`?v=28` in `index.html` and `js/app.js` (`js/app.js?v=20261231b`); replaced the
footer Creative Commons Attribution (`CC BY`) 2.0 photo credit with a concise
Artificial Intelligence (AI) architectural visualisation note and updated the
`city-office` `alt` text to remove the "real" skyline claim; the other four
scenes are untouched. Live Chromium checks at `1920x930` and `390x664` loaded
`?v=28` URLs and verified Act 1 callout, the whip-pan, Act 2 and the final zoom,
with `0 px` horizontal overflow. 45. **`city-office` `?v=29` mobile Act 1
sky-trim and consistency rules (31 December 2026):** Operator critique: the
mobile Act 1 box looked too small and insignificant under too much sky, compared
with the other examples' mobile Act 1 images, where the box dominates and
scenery fills the glass. The operator directed "Trim out the sky" and asked for
documented consistency rules for every hero image and a desktop consistency
check.

Mobile Act 1 fix: cropped `city_office_hw_mob_4x.png` (`1530x2720`) to the exact
centre glass pane `(vx0=326.0, vy0=960.0, cw=870.0, ch=1546.67)`, giving
`(326.0, 960.0, 1196.0, 2506.67)` — clean glass edges, no half-mullions, side
mug excluded, tallest tower top now about `4.2%` below the top instead of about
`37.7%` pure-sky height before — resized via Lanczos to `1530x2720`.
`mob_hw_box` changed from `(241.13, 1016.4, 511.41, 1124.61)` to `(140.77,
953.26, 616.09, 1143.56)` and `mob_hw_led` from `(268.31, 1091.51)` to `(188.57,
1085.35)` by exact affine remap in `scripts/build_hero_demo.py` (only the mobile
Act 1 `city-office` constants changed; all `DESK_*`, `MOB_*` and desktop `hw_*`
constants unchanged). Box width `35.7%` to `62.8%`, height `8.0%` to `14.1%`,
horizontal centre `50.04%`, box top and bottom `70.9%` to `85.1%`, walnut desk
share about `23.1%`. Pre-trim `?v=28` masters backed up at
`upscaled_4x_bak_v28_pre_trim/`.

Rebuilt only the mobile assets via `python3 scripts/build_hero_demo.py --scene
city-office --mobile-only` in `9.1 s`; the desktop MP4 and desktop poster bytes
are untouched (`git status` shows no desktop binary changes). Mobile MP4 `879.2
KB` (`540x960`, `24` frames per second (fps), `10.375 s`, within the `<= 1.5 MB`
gate), mobile poster `66.8 KB`. Bumped all `city-office` URLs from `?v=28` to
`?v=29` in `index.html` and `js/app.js`, and `js/app.js?v=20261231c`. Live
Chromium checks at `1920x930` and `390x664` loaded `?v=29` on both profiles with
`0 px` horizontal overflow, and verified the LED glow on the physical left-front
LED, the callout cleanly above the lid and a clean whip-pan into Act 2. Note the
desktop MP4 and poster URLs were also bumped to `?v=29` for uniform
cache-busting, while desktop binary content is unchanged from `?v=28`.

Consistency documentation and enforcement added in this same change:
`docs/HERO_IMAGE_CONSISTENCY_RULES.md` (per-image-role rules, desktop
cross-scene benchmark, anti-patterns, constant sync and release gates);
executable `scripts/verify_hero_image_consistency.py` (positive control pass on
the trimmed master, skyline onset `4.30%`; negative control fail on the pre-trim
master, skyline onset `25.03%` against the `12%` gate; main session re-ran both
controls); `AGENTS.local.md` binding policy 5; and `docs/ARCHITECTURE.md` module
rows. The desktop cross-scene comparison found the desktop Act 1 box (`15.3%`
height) consistent with the `hampstead-garden` low-profile hero, and desktop Act
2 composition matching the set grammar, so the desktop image was left unchanged.
The `STATUS.md` close-out entry is added on `main`. 46. **Other four scenes'
mobile Act 1 blur bands removed; native portraits (`?v=15` mobile) (31 December
2026):** Operator request: remove the distracting blur at the tops and bottoms
of the other four examples' mobile Act 1 images. Root cause: those scenes had no
`mob_hw_base`, so `_build_two_shot_scene_videos` pasted a `mob_hw_x` slice of
the desktop Act 1 plate over `_make_blurred_room_backdrop` (`GaussianBlur(4.5)`
plus a dark scrim at alpha 84), feathered over 68 pixels, leaving blurred dark
top and bottom bands on every mobile Act 1 frame.

Generation: four native 9:16 `2K` portrait plates were generated with
`google/gemini-nano-banana-3` via OpenRouter, using each scene desktop hardware
hero and mobile room masters as references. Costs reported by the provider:
$0.0595 (canary-wharf), $0.0689 (hampstead), $0.0652 (mayfair) and $0.0631
(harley), total $0.2568, with a final verified balance of $9.7713. First-pass
plates still had dark desk-lip and bottom bands on three plates, with loose
automated box measurements. The main session removed the lip bands
deterministically with exact 9:16 crops from `y=0` to bottom rows `2390`
(canary), `2418` (hampstead), `2472` (mayfair) and `2490` (harley) of the
generated plates (`cw = vy1 * 1530/2720`, horizontally centred, Lanczos resize
to 1530x2720: zero stretch, zero extra Artificial Intelligence (AI) cost), and
verified the box and Light-Emitting Diode (LED) overlays visually. Installed as
NEW master files `<scene>_hw_mob_4x.png` (1530x2720) in `upscaled_4x/`; no
existing masters overwritten.

Builder changes in `scripts/build_hero_demo.py`: added `mob_hw_base`, measured
`mob_hw_box` and `mob_hw_led`, and `orig_mob_hw_size=(756.0, 1344.0)` to the
four `TWO_SHOT_SCENES` entries (`mob_hw_x` retained as fallback only); fixed a
pre-existing latent `NameError` (`mob_hw_static` undefined in
`_build_two_shot_scene_videos`, now `mob_hw_img`); and made `static_bg_key`
scene-unique (`f"{cfg['slug']}_hw_mob"`) so scene cue bokeh caches can never
collide. The `city-office` builder path and all desktop constants are untouched.

Rebuilt mobile only, via `--scene <id> --mobile-only` for each of the four
scenes: canary-wharf 634.6 kilobytes (KB) (649,829 bytes; poster 51.7 KB),
hampstead-garden 978.7 KB (1,002,148 bytes; poster 124.7 KB), mayfair-evening
746.4 KB (764,349 bytes; poster 56.0 KB) and harley-street-clinic 563.4 KB
(576,905 bytes; poster 25.3 KB). Every file is 540x960, 24 frames per second
(fps), H.264 MPEG-4 Part 14 (MP4) and under 1.5 megabytes (MB). Durations
verified identical to the previous cuts: 9.791667 s for canary-wharf and 9.5 s
for the other three, so pacing and headline cadence are unchanged. All
`city-office` MP4s and posters are byte-identical to before, and every desktop
MP4 and poster is byte-identical too.

Cache bump: only the eight mobile Uniform Resource Locators (URLs) of the four
scenes in `index.html` moved from `?v=14` to `?v=15`; `desktopPoster` and
`desktopVideo` stay at `?v=14`, `city-office` stays at `?v=29`, and `js/app.js`
is unchanged at `?v=20261231c`.

Verified in Chromium at 390x664 against the served `?v=15` MP4 bytes for all
four scenes. The local test server had no Hypertext Transfer Protocol (HTTP)
Range support, so the test harness loaded the served bytes into a blob URL to
seek cleanly; production GitHub Pages supports Range. Exact seeks to `t=1.5 s`
(Act 1) and `t=4.5 s` (Act 2) showed 0 px horizontal overflow, legible callouts
above the lids, LED glow on the physical LED dots, and sharp full-bleed tops and
bottoms with zero blurred bands and zero lip bands. The rulebook was updated and
the checker extended with the native portrait box gates and the no-blur mean
absolute error (MAE) gate at or above 20.0, with positive and negative controls
run. The `STATUS.md` close-out is recorded on `main`, with no specific item
number cited. 47. **Mobile headline fixed near box through Act 2 and faded
before UI interaction (31 December 2026):** Operator feedback, in sequence: the
mobile Act 1 headline at the top of the viewport sat too high, leaving two focal
points with the appliance box at the bottom; the operator then directed keeping
the same headline text in the same place through Act 2 so the eye never shifts,
as an overlay that disappears before the interaction animation.

Pure overlay change with zero video or poster binary changes: no MPEG-4 Part 14
(MP4) or poster was re-encoded. Only `css/styles.css?v=49` (from 48) and
`js/app.js?v=20261231d` (from `?v=20261231c`) moved in `index.html`; media URLs
are unchanged (`city-office` `?v=29`, the four other mobile scenes `?v=15`,
desktop `?v=14`).

Geometry, in `initCinemaOpener` in `js/app.js`: `ACT1_MOBILE_BOX_TOP_MP4` holds
box tops in 540x960 MP4 pixels (`city-office` 680.9, `canary-wharf-night`
747.11, `hampstead-garden` 786.11, `mayfair-evening` 657.09,
`harley-street-clinic` 545.54), each equal to
`TWO_SHOT_SCENES[sid]["mob_hw_box"][1] * (960.0 /` `1344.0)` rounded to two
decimals. `CALLOUT_CAP_OFFSET_MP4 = 75` is the `LOCAL AI` capital-top offset
above the box top (12 stem anchor + 36 stem + 11 gap + 16 capital height in
`_apply_device_cue`), and `HEADLINE_CALLOUT_GAP_PX = 10` Cascading Style Sheets
(CSS) pixels separates the headline foot from that capital top. `.page-home
.cinema-headline.act1-near-box` applies `transform: translate3d(0,
var(--act1-headline-dy,` `0px), 0)` with `transition: opacity 0.24s linear,`
`transform 0.45s ease`. `syncAct1HeadlinePosition` maps the fixed box top
through the video `object-fit` and `object-position` display mapping, then
subtracts the actually rendered `translateY` values read from the computed
transform matrices. Subtracting the rendered value, not the target shift, stops
a transition still in flight feeding back and oscillating; writes need a move
over 0.5 CSS pixels, and a 40 CSS pixel minimum text-top clamp guards short
viewports.

Fade windows derive from `activeTimings.z`: `hideEnd = z - 0.2` with a
0.5-second smoothstep fade before it, so `city-office` (`z = 6.25`) fades 5.55
to 6.05 seconds and the other four scenes (`z = 5.5`) fade 4.80 to 5.30 seconds.
These windows end strictly before every later cue on all five scenes:
`city-office` zoom ends 6.21 seconds, handover 6.25 seconds, typing 6.5 seconds;
the other four zoom ends 5.375 seconds, the user interface cursor 5.417 seconds,
typing 5.667 seconds. Mobile `syncHeadline` keeps beat 0, clears `is-hidden` and
`is-zoomed`, and sets opacity purely from `currentTime` (1 before the fade, 0 at
and after `hideEnd`, 1 in poster fallback), so seeking and replay restore
cleanly with no class latching.

Desktop is deliberately unchanged pending operator review: the desktop branch
clears the inline opacity and `--act1-headline-dy`, then runs the original timed
beat 0/1/2 logic at `b1` and `b2`.

Measured in Chromium (identical on two runs): at mobile 390x664 and `t=1.5 s`,
headline-foot to `LOCAL AI` capital-top gaps were 10.04 CSS pixels
(`city-office`), 9.96 (`canary-wharf-night`), 9.96 (`hampstead-garden`), 10.04
(`mayfair-evening`) and 10.03 (`harley-street-clinic`). Text-top difference
between `t=1.5 s` and Act 2 wake at `t=4.3 s` was 0.00 pixels on all five
scenes, with beat 0 and the text `"Local private AI on your desk."` unchanged.
Opacity was 1 at `t=4.4 s`, 0 at `hideEnd` and at `hideEnd + 0.35 s`, restored
to 1 with 0.00 pixels shift on seeking back to `t=1.0 s`; horizontal overflow 0
pixels on all scenes, with zero page errors and zero console errors. Desktop
1920x930 (`city-office`, `mayfair-evening`): `act1-near-box` absent, inline
opacity empty, beat 0 then beat 1 at the top (20.45 CSS pixels), so the cadence
is unchanged. The `mayfair-evening` desktop file could not seek on the local
no-Range server, so it was verified by natural playback paused past the beat
timestamps instead.

Enforcement added in the same change: `docs/HERO_IMAGE_CONSISTENCY_RULES.md`
section 5.3 states the single-focal-point, position-lock, disappearance, desktop
and constant-sync rules; `scripts/verify_hero_image_consistency.py` gains
`check_headline_map_sync`, which parses the `js/app.js` map relative to the
checker file and fails on any box top drifting over 0.05 MP4 pixels from
`mob_hw_box[1] * (960 / 1344)`, or on either scalar (75 and 10) drifting. The
`STATUS.md` close-out is recorded on `main`, with no specific item number cited.
48. **Mobile headline critique fixes: wake fade, pill scrim, dark** **Harley
Street variant, poster and accessibility tidy** **(31 December 2026):** Four
independent design critiques of the item 47 held headline (each lens scoring the
design 5, 6, 5 and 5) reached a ship-with-fixes consensus: the held text
overlapped the waking monitor white on white in some scenes, the travelling
radial scrim read as a grey smudge band, the Harley Street headline was
illegible on its pale wall, and several smaller traps (trailing opacity
transition, reduced-motion and poster fallback paths, silent screen-reader and
short landscape behaviour, clipped text under zoom, and a city-only disclosure)
needed tidying. The operator chose the P0 and P1 fix set in full. Pure overlay
change with zero video or poster binary changes: only `css/styles.css?v=50`
(from 49) and `js/app.js?v=20261231e` (from `?v=20261231d`) moved in
`index.html`; media URLs are unchanged.

Wake fade instead of zoom fade, in `syncHeadline` in `js/app.js`: opacity now
follows `ACT1_WAKE_FADE` ([4.21, 4.71] seconds for `city-office`, whose wake
runs frames 96 to 113, 4.00 to 4.75 seconds, with the zoom starting at frame
114; [3.79, 4.29] seconds for the other four, whose wake runs frames 88 to 103,
3.67 to 4.33 seconds, with the zoom starting at frame 104). Each fade completes
inside the wake, before the zoom and before every cursor and typing frame, with
the same deterministic smoothstep and poster-fallback full-opacity rule. The
grouped stylesheet rule no longer transitions opacity at all (transform only),
so nothing can trail past the fade end.

Scrim and per-scene ink, in `css/styles.css`: the grouped container switches its
radial-gradient background off, and legibility now comes from a localized pill
on the headline text itself (translucent dark background, fully-rounded corners,
`0.14em 0.5em` padding). Harley Street alone takes the dark variant
(`act1-headline-dark`, added by the script only for that scene in mobile
near-box mode and removed on every cleanup path): dark ink `#0f172a` on a pale
pill matching the baked-in callout ink.

Poster fallback, reduced motion and transport, in `js/app.js` and
`css/styles.css`: on a cold load where the film cannot play, grouping now
measures the poster plate geometry (the poster `img` shares the video box and
fitting rules and the mobile poster shares the finished-video coordinate space)
instead of lapsing to the top, keeping the already-applied shift only when no
usable poster geometry exists. Under reduced motion the opener stays up as a
static hero (poster shown, video hidden, beat zero shown, no cycling): the
stylesheet no longer hides the opener wholesale, the script already stops at
setup, and the poster cycle starter additionally declines to start its interval.
The pause button now stays visible during the poster fallback, synchronised
through `syncButtonUI`: its handler retries `video.play()` while paused, whose
failure simply re-enters the fallback idempotently, so the reader keeps a
working Play control instead of losing transport while beats cycle.

Accessibility and small viewports: a visually hidden summary
(`#cinema-headline-sr`, class `sr-only` in the stylesheet) now carries the three
scene headline lines plus the offline claim to assistive technology, refreshed
in `applySceneHeadlines` for the selected scene, because the visible headline
and video are aria-hidden. At viewport heights of at most 540 CSS pixels the
opener drops its minimum height and uses `100svh` at any width, keeping the
explore cue and pause controls above the fold on short landscape phones.
Headline text now wraps (`white-space: normal`) instead of clipping under
text-only zoom, while still fitting one line at design widths. The footer
disclosure now states that the office scenes in the film are generated
architectural visualisations composited with the office foregrounds (every
scene, superseding the city-skyline-only note), and the `city-office`
alternative text in both markup places now says "generated City of London
skyline visualisation"; the other scenes' alternative texts make no reality
claim and are unchanged. The short-phone `is-zoomed` stylesheet guard is now
redundant on mobile (the script clears it and the wake fade precedes the zoom
everywhere) but harmless, and is retained pending desktop review.

Enforcement added in the same change: `docs/HERO_IMAGE_CONSISTENCY_RULES.md`
section 5.3 rules 6 to 12 state the dark variant, reduced motion, poster
geometry, screen-reader summary, short-viewport, wrapping and disclosure rules,
with rules 1 to 3 and 5 updated for the pill, wake windows and cache versions;
`scripts/verify_hero_image_consistency.py` gains wake-fade window sync inside
`check_headline_map_sync` (exact pairs within 0.01 seconds) and a
`check_critique_presence` guard for the dark class, grouped transform rule
without an opacity transition, and the screen-reader summary marker.

Measured in Chromium: at mobile 390x664, headline-foot (pill foot) to `LOCAL AI`
capital-top gaps at `t=1.5 s` were 9.96 CSS pixels (`city-office`), 9.98
(`canary-wharf-night`), 9.98 (`hampstead-garden`), 9.97 (`mayfair-evening`) and
9.96 (`harley-street-clinic`). Text-top drift into the wake was 0.00 pixels on
all five scenes (last full-opacity wake moments `t=4.1 s` city-office and `t=3.7
s` for the other four, opacity 1 in each; position was still unchanged at the
later probe times `t=4.5 s` / `t=4.3 s`, by which the fade had brought
city-office to opacity 0.381 and the other four to 0). Opacity was 0 at each
fade end (4.71 seconds city-office, 4.29 seconds for the other four), restored
to 1 at the same position on seeking back to `t=1.0 s`; the Harley Street text
computed colour was `rgb(15, 23, 42)` against `rgb(248, 247, 243)` elsewhere;
horizontal overflow was 0 pixels with zero page errors throughout. Desktop
1920x930 (`city-office`, `mayfair-evening`, verified by natural playback paused
past the beat timestamps as in item 47): near-box and dark classes absent,
inline opacity empty, beat 0 then beat 1 at the top (20.45 CSS pixels). Reduced
motion (emulated): opener and poster displayed (poster height 544 CSS pixels at
390px width), video hidden and paused, beat zero visible and still beat zero
after 6 seconds with no cycling. Short landscape 844x390: explore cue and pause
button bottoms both at 375.61 CSS pixels, inside the 390 CSS pixel viewport,
opener height 390 CSS pixels. Poster fallback cold load (mobile film requests
blocked): the headline took the near-box class over the static poster plate with
text top at 305.19 CSS pixels and a 9.96 CSS pixel gap to the poster-geometry
callout top. The `STATUS.md` close-out is recorded on `main`, with no specific
item number cited. 49. **Act 1 dead-space trim: mobile crops on four scenes,**
**desktop crops on city-office and hampstead-garden** **(31 December 2026):**
Operator feedback: on mobile there is too much dead space above the focal point,
distracting from the appliance box and its grouped headline; desktop was also to
be reviewed. All ten Act 1 masters were backed up first to
`~/.cache/heathandcity-hero-assets/` `upscaled_4x_bak_v30_pre_deadspace/`
(hash-verified identical). Deterministic crops only; no generated imagery, no
OpenRouter spend.

Mobile crops (exact 9:16 windows from the 1530x2720 masters, bottom edge kept,
centred on the box, resized back to 1530x2720; box shares are
width/height/top/centre percentages before and after): `canary-wharf-night` crop
(197, 700, 1333, 2720): 55.79/19.25/77.82/50.00 to 75.14/25.92/70.14/50.00.
`hampstead-garden` crop (223, 790, 1309, 2720): 55.29/13.98/81.89/50.07 to
77.89/19.70/74.47/50.01; the width gate binds here, since a deeper crop would
breach the 80% native width gate before reaching a 70% top. `mayfair-evening`
crop (81, 300, 1442, 2720): 69.04/19.74/68.45/49.78 to 77.61/22.19/64.53/50.02.
`harley-street-clinic` crop (59, 110, 1527, 2720): 40.13/33.61/56.83/51.86 to
41.82/35.03/55.01/50.03; minimal by design, since the box is already tall and a
deeper crop would breach the 36% native height gate. Operator amendment recorded
here: the pale pill fill behind the Harley Street headline was flagged as a
conspicuous white box beside the white appliance and has been removed entirely
(transparent background; dark ink and soft pale halo only), matching its scrim-0
baked callout and the subtler dark-pill treatment elsewhere. `city-office`
mobile deliberately uncropped: it was already sky-trimmed in v29, its tower peak
sits about 4% below the top so any further top crop decapitates 22 Bishopsgate,
and its centre-pane edges (x 326 and 1196) leave no legal wider window; the
skyline scenery fills the frame to the top edge, so there is no dead expanse to
remove. Remapped builder constants (`mob_hw_box`/`mob_hw_led`): canary (93.98,
942.68, 662.02, 1291.0)/(419.93, 1167.01); hampstead (83.65, 1000.9, 672.53,
1265.67)/(633.49, 1143.44); mayfair (84.74, 867.35, 671.49, 1165.56)/(594.91,
1004.66); harley (220.13, 739.31, 536.29, 1210.13)/ (434.65, 1134.41). The
JavaScript box-top map follows: canary 747.11 to 673.34, hampstead 786.11 to
714.93, mayfair 657.09 to 619.54, harley 545.54 to 528.08 MP4 pixels;
city-office stays 680.9. Mobile URLs for the four recropped scenes moved `?v=15`
to `?v=16` (8 lines, asserted); city-office mobile stays `?v=29`, and no desktop
URL of those four scenes changed for the mobile crops.

Desktop review, measured from `hw_box` shares and full-frame previews:
`city-office` cropped (354, 400, 5083, 3060) from the 5440x3060 hero master
(exact 16:9, bottom kept, resized back): shares 30.53/15.29/71.83/49.97 to
35.12/17.59/67.60/50.00; the tallest tower peak near master row 650 keeps about
250 pixels of sky below the megacrop top, so no peak is decapitated.
`hampstead-garden` cropped (360, 400, 5025, 3024) from the 5376x3024 hero
master: 22.47/15.34/71.69/50.07 to 25.90/17.68/67.38/49.99. Remapped constants:
city `hw_box` (435.97, 511.02, 908.03, 644.02), `hw_led` (483.71, 587.75);
hampstead `hw_box` (497.84, 509.38, 845.87, 643.06), `hw_led` (825.13, 580.83).
Desktop URLs: city-office desktop poster and film `?v=29` to `?v=30` (4 lines in
`index.html`, plus 2 in the `js/app.js` fallback scene; city mobile unchanged at
`?v=29`); hampstead desktop `?v=14` to `?v=16` (2 lines). Deliberately left
uncropped, with measurements: canary-wharf-night desktop (top 60.85%, height
26.46%: the night glass office and skyline already fill the upper frame and the
box sits prominently central); mayfair-evening desktop (top 54.50%, width
37.65%, height 28.57%: already a close framing); harley-street-clinic desktop
(top 46.96%, height 38.49%: the tall box is itself the focal mass, and the pale
wall above it is the room setting, not dead space at this framing).

Rebuilds (only affected assets; pre-change specs recorded with ffprobe first):
mobile `--mobile-only` for canary-wharf-night (649829 to 669507 bytes, duration
9.791667 seconds preserved), hampstead-garden (1002148 to 991865, 9.5), mayfair-
evening (764349 to 761954, 9.5) and harley-street- clinic (576905 to 576984,
9.5); desktop `--desktop-only` for city-office (2489398 to 2523185, 10.375) and
hampstead-garden (3315063 to 3428716, 9.833333). Posters regenerated with each
film. Every rebuilt file kept its exact frame size (540x960 mobile, 2560x1440
desktop) and 24/1 frame rate and duration; `git status` shows exactly those
twelve binaries changed and every untouched scene asset byte-identical. One
pre-existing builder defect was fixed to unblock the hampstead desktop rebuild:
the new-scenes desktop helper referenced the city path variable `hw_desk_static`
instead of its own `hw_desk_cache` (present since f8adb3a, untouched by this
change).

Enforcement: rulebook section 5.3 rule 13 states the dead-space framing gates
and trim procedure; the checker gains a native mobile box-top hard gate at 76%
and a desktop `hw_box` top gate at 72% (preferred bands 55% to 70% mobile and
58% to 68% desktop in the rule text), with no existing gate weakened. Measured
in Chromium at mobile 390x664 and `t=1.5 s` after the rebuilds: headline foot to
`LOCAL AI` capital-top gaps (recomputed from the new box tops through the
displayed-picture mapping) within the agreed 4 to 18 CSS pixel band on all five
scenes, 0 pixels horizontal overflow and zero page errors; desktop spot checks
show the Light-Emitting Diode glow on the physical LED with the callout stem
anchored above the lid on both recropped desktop scenes. The `STATUS.md`
close-out is recorded on `main`, with no specific item number cited. 51.
**Desktop Act 1 headline brought into the centre view** **(31 December 2026):**
Operator feedback: the desktop images also need the text brought into the centre
view, the desktop headline having been pinned at the top of the frame far above
the appliance box — the same split focal point mobile had before item 47.
Desktop grouping was previously left unchanged pending this review (items 47 and
48); it is now implemented by generalising the mobile helper rather than by any
stylesheet change: the existing near-box transform and pill rules already apply
at desktop sizes, and `css/styles.css` is untouched in this change.

Geometry, in `initCinemaOpener` in `js/app.js`: `ACT1_DESKTOP_BOX_TOP_MP4` holds
box tops in 2560x1440 MP4 pixels (city-office 973.37, canary-wharf-night 876.19,
hampstead-garden 970.25, mayfair-evening 784.76, harley-street- clinic 676.19),
each recomputed from the live builder `hw_box[1] * (1440 / 756)` constants and
matching the agreed values exactly (the city and hampstead values use the item
49 dead-space- trimmed desktop boxes). The desktop callout capital offset is
124.11 MP4 pixels: `58 * (2560 / 1440) + 21`, being the builder stem anchor (10
scaled units), stem (38) and rule gap (10) in the lone-appliance desktop layout
of `_apply_device_cue`, plus the 21-pixel capital height measured with the
builder font at 29 pixels.

Behaviour timeline on desktop: beat 0 sits grouped 10 CSS pixels above the
callout capital through Act 1, fades during the wake over the same
`ACT1_WAKE_FADE` windows as mobile, and at the fade end the grouped inline
styles clear exactly once and the timed top beats resume — beat 1 from the fade
end until `b2`, beat 2 after `b2`. That handover is a deliberate timing shift:
beat 1 previously appeared at `b1` during the wake; now beat 0 holds and fades
through the wake and beat 1 takes over at the top for the zoom. In the poster
fallback desktop keeps beat 0 static grouped over the still plate at full
opacity, with no beat cycling while the fallback is active. The helper chooses
mobile or desktop mode from the phone media query, poster state and film time,
keeping the rendered-transform subtraction, half-pixel write tolerance and
safety floor identical; mobile behaviour is unchanged. Only `js/app.js?v=`
`20261231h` (from `?v=20261231g`) moved in `index.html`; the stylesheet tag
(`?v=52`) and every media URL are unchanged, with zero media binary changes.
Enforcement: rulebook section 3 rule 9 and section 5.3 rules 1 to 5 now state
the desktop grouping, offsets and handover; the checker asserts the desktop map
against `hw_box[1] * (1440 / 756)` within 0.05 MP4 pixels and the 124.11 offset
within 0.01, and both negative mutations (one desktop box top moved, the offset
moved) fail as required.

Measured in Chromium at desktop 1920x930 (served film URLs asserted before the
blob swap): at `t=1.5 s` the headline foot to `LOCAL AI` capital- top gaps were
10.02 CSS pixels (`city-office`, text top 448.55), 10.03 (`canary-wharf-night`,
top 375.65) and 10.03 (`harley-street-clinic`, top 225.65) — centred above each
box, never top- pinned — with opacity 1 and the one-colour white text on the
shared pill. Just before each fade end (4.5 seconds city-office, 4.0 seconds for
the other two) the text top was unchanged within 0.00 pixels while opacity fell
to 0.381 (city-office) and 0.619 (others). At the fade end plus 0.3 seconds (5.0
and 4.6 seconds) the grouped class and inline opacity were cleared and beat 1
sat at the top (20.45 CSS pixels: "Instant answers.", "On-premises. Zero
cloud.", "Customised to your needs."); at `t=10.2 s` city-office showed beat 2
at the top for the final zoom. Resizing across the breakpoint at `t=1.5 s`
flipped the geometry cleanly in both directions (mobile gap 9.96 CSS pixels,
desktop gap 10.02, mobile again 9.96, measured 800 ms after each resize and
again after reseeking), with 0 pixels horizontal overflow and zero page errors
throughout. The `STATUS.md` close-out is recorded on `main`, with no specific
item number cited. 50. **Headline one-colour rule: per-scene dark variant
retired** **(31 December 2026):** Operator instruction: "The text should all be
the same colour. Make this a rule as the recently changed box has black text
when the others are white." The Harley Street mobile headline had been rendering
dark navy through the per-scene dark variant introduced in the critique fixes
earlier the same day, while the other four scenes rendered near-white. That
variant is now retired entirely: every script toggle and check for it is removed
from `js/app.js` and its stylesheet rule is deleted from `css/styles.css`, so no
code path can add it. All five scenes now render the one base near-white
(`#f8f7f3`) over the same shared dark translucent pill (`rgba(11, 17, 29,
0.42)`) in near-box mode; legibility on the Harley Street cream wall comes from
that pill behind the white text, and the pale fill removed in item 49 does not
return (no white box). The baked-in `LOCAL AI · OFFLINE` caption ink may still
adapt per scene through `cue_tone`; that governs the film caption only, never
the HTML overlay headline. Cache tags only in `index.html`:
`css/styles.css?v=52` (from 51) and `js/app.js?v=20261231g` (from
`?v=20261231f`), with zero media changes.

Enforcement: rulebook section 5.3 rule 6 is now the binding one-colour rule,
recording the dark variant's same-day introduction and retirement;
`check_critique_presence` in the checker now asserts the dark-variant class
appears nowhere in `js/app.js` or `css/styles.css`, that the shared pill
background is intact, and that the base near-white colour is intact. Both
negative mutations fail as required: injecting the dark class into the script
text, and altering the pill background value in the stylesheet text.

Measured in Chromium at mobile 390x664 and `t=1.5 s`: computed text colour
`rgb(248, 247, 243)` and computed text background `rgba(11, 17, 29, 0.42)` on
all five scenes, the dark-variant class absent everywhere, headline-foot to
`LOCAL AI` capital-top gaps of 9.96 CSS pixels (`city-office`), 9.98
(`canary-wharf-night`), 10.05 (`hampstead-garden`), 9.99 (`mayfair-evening`) and
9.96 (`harley-street-clinic`), horizontal overflow 0 pixels and zero page
errors. Desktop spot checks (`city-office`, `harley-street-clinic` at 1920x930):
the same white text colour, no dark class, beat zero at the top (20.45 CSS
pixels), so desktop presentation is unchanged. The `STATUS.md` close-out is
recorded on `main`, with no specific item number cited. 52. **City-office
background warm saturation regrade (`?v=31`) (31 December 2026):** Operator
complaint: the city and St Paul's background looked bleached out and colourless
against the warm, vibrant foreground, and the operator asked for it to be
improved while keeping the high resolution. The regrade is deterministic, from
the existing native pure skyline plates (`S_v28_sky_desk_4k.jpg`, 5440x3060, and
`S_v28_sky_mob_2k.jpg`, 1530x2720): no regeneration, no network use and zero
Artificial Intelligence (AI) spend. Script:
`~/.cache/heathandcity-hero-assets/scratch/city_v20/regrade_city_v31.py`;
report:
`~/.cache/heathandcity-hero-assets/composited_v31_city/grade_report.txt`.

Grade, as a zoned blend: two full-frame grades blended by smoothstep over `y` in
[0.42H, 0.52H] — sky grade (saturation x1.00, warm balance at half strength R
x1.03, G x1.008, B x0.965, no contrast, the `?v=28` shoulder knee 0.60 slope
0.48 at exposure x0.96) and rooftop grade (saturation x1.30, warm balance R
x1.06, G x1.015, B x0.93, linear contrast x1.10 about 0.5, knee 0.72 slope 0.55,
ladder exposure desktop x0.81 / mobile x0.84, each passing at its first step) —
then one shared warm-neutral veil 1.0% [0.97, 0.94, 0.89], replacing the
previous 2.5% cool veil; and `UnsharpMask(radius=2,` `percent=35, threshold=3)`
before the standard Gaussian blur (1.0 desktop, 0.8 mobile).

Measured on mask-0 glass pixels (before to after, Hue-Saturation-Value (HSV)
saturation): desktop sky 0.367 to 0.328 and desktop rooftops 0.152 to 0.281,
with mean R > G > B; mobile sky 0.321 to 0.279 and mobile rooftops 0.149 to
0.249, with mean red and green within 0.003 of each other and both above blue.
Final background glass p98 is desktop Red-Green-Blue (RGB) [190, 185, 199] and
mobile [193, 184, 191] (composites [191, 187, 199] and [190, 184, 191]).
Correction history within the same unpushed `?v=31`: the first grade over-
saturated the sky (x1.45) until the towers blended into it and the checker
skyline onset failed at 23.48% (gate <= 12%); sky saturation x1.18 still read
23.48%; the final zoned grade above restores the pale sky and tower/sky
separation (49.3 by the script's tip-versus-adjacent-sky sampling) while keeping
rooftop warmth. The first regrade draft also omitted the `?v=29` mobile sky-trim
crop and the `?v=30` desktop dead-space crop on the Act 1 masters, leaving their
tower tips near 33% of frame height in the S-plate composites; applying those
exact historical crops (mobile `(326, 960, 1196, 2506.67)`, desktop `(354, 400,
5083, 3060)`) restores the checker skyline onset to 4.30% (pass, gate <= 12%)
with the full consistency checker passing on the installed masters.

Verification: the same horizon lock (+171 desktop to `y1497`, +65 mobile to
`y1333`), the same clean `?v=25` foregrounds and `?v=26` masks, identical
background within each act pair (pair identity max diff 0), foreground cores max
diff 0 and exact dimensions (5440x3060 desktop, 1530x2720 mobile). Pre-grade
`?v=30`-era city masters are backed up at
`~/.cache/heathandcity-hero-assets/upscaled_4x_bak_v31_pre_grade/`.

Rebuilt with `python3 scripts/build_hero_demo.py --scene city-office`: desktop
2642.5 KB (poster 307.1 KB) and mobile 962.8 KB (poster 61.6 KB), both `24`
frames per second (fps), `10.375 s`, at 2560x1440 desktop and 540x960 mobile.
City desktop and mobile URLs are both bumped to `?v=31` in `index.html` and the
`js/app.js` `fallbackScene` (desktop was `?v=30`, mobile was `?v=29`); the
script cache tag is `js/app.js?v=20261231i`. The other four scenes are
untouched. Rulebook section 7, rule 4 now records the `?v=31` constants and
targets. The `STATUS.md` close-out is recorded on `main`, with no specific item
number cited. 53. **Act 1 box-centred push-in with tracking headline (31
December 2026):** Every scene now pushes in during Act 1 in both form factors.
The builder crop (`_act1_crop`) is centred on the appliance box and clamped
inside the master; progress comes from `_act1_push_zoom` (smootherstep) over
frames 0 to 68 at 24 frames per second, with breath 0.1304 (`act1_breath`
desktop, `mob_act1_breath` mobile) in all five scenes, taking magnification from
1.00 to 1.15 by 2.833 seconds. The push therefore completes before the baked
callout fade (frame 72 desktop and city mobile; frame 68 generic mobile) and
holds through that fade and the whip-pan. Frame 0 is unpushed (scale 1.0), so
posters and every static hero gate are unchanged. Two wiring defects were fixed
on the way: the desktop loops used a linear `i / 83` zoom and both mobile loops
never passed zoom at all, so mobile Act 1 was static.

Headline tracking: `act1PushProgressAt` in `js/app.js` mirrors the builder
easing, and the pushed box top uses the bottom-anchored crop formula (every box
centre sits below the clamp limit; the checker gates centres at or above
56.52%). The poster fallback tracks at progress 0. While `0 < progress < 1` the
headline carries `act1-pushing`, whose rule
(`.cinema-headline.act1-near-box.act1-pushing`) drops the transform transition
so tracking writes land without lag; the class is removed at the hold and
cleared wherever grouping is cleared. Tracking is driven per animation frame
while playing: driven by `timeupdate` alone (a few times per second) the
headline trailed the box by about 8 CSS pixels at peak velocity on desktop
city-office in measurement, so a bounded requestAnimationFrame loop runs only
while pushing and playing, and stops at the hold.

Cap fix: the first `--scene all` rebuild breached the 3.5 MB desktop cap on two
scenes because every Act 1 frame now differs (canary-wharf-night 4820.9 KB at
CRF 21; hampstead-garden 4546.1 KB at CRF 24). Their `desk_crf` values alone
were raised (canary-wharf-night 21 to 25; hampstead-garden 24 to 28, recorded at
the constants) and those two desktop cuts rebuilt with `--desktop-only`.

Rebuilt with `python3 scripts/build_hero_demo.py --scene all` (then the two
desktop-only cap-fix rebuilds above). Sizes in KB (bytes / 1024): city-office
desktop 3364.6 (3,445,361 bytes), mobile 1317.8; canary-wharf-night desktop
3027.7, mobile 967.0; hampstead-garden desktop 2836.9, mobile 1454.4 (1,489,267
bytes); mayfair-evening desktop 3202.0, mobile 1017.0; harley-street-clinic
desktop 2934.3, mobile 692.5. Every desktop MP4 is at most 3,445,361 bytes and
every mobile MP4 at most 1,489,267 bytes, inside the 3.5 MB and 1.5 MB caps.
`ffprobe`: desktop 2560x1440 and mobile 540x960, all at 24 frames per second;
durations unchanged from the base films (city-office 10.375 seconds both forms;
canary-wharf-night 10.125 desktop and 9.792 mobile; the other three 9.833
desktop and 9.5 mobile).

URLs bumped in `index.html` (and the city-office `fallbackScene` in
`js/app.js`): city-office to `?v=32` (from `?v=31`); canary-wharf-night desktop
to `?v=15` and mobile to `?v=17`; hampstead-garden both to `?v=17`;
mayfair-evening and harley-street-clinic desktop to `?v=15` and mobile to
`?v=17`; stylesheet to `css/styles.css?v=53`; script tag to
`js/app.js?v=20261231j`.

Enforcement: rulebook section 1 item 2, section 3 rule 10, section 5.3 rules 1,
2 and 5 amended and new rule 14, and section 11 steps 4, 6 and 7. The checker
now asserts builder and script push-in breath (0.1304), window frames (0 to 68)
and frame rate (24), the script helper, class toggle and pushed-box-top formula,
the stylesheet pushing rule, and the bottom-anchor precondition for every scene
and form factor.

Measured in Chromium during natural playback (mobile 390x664, all five scenes;
desktop 1920x930, city-office and harley-street-clinic): at about `t=1.45 s` the
`act1-pushing` class was present with a 0 s transition duration and
headline-foot to callout-capital-top gaps of 9.77 (canary-wharf-night), 9.79
(city-office), 9.53 (hampstead-garden), 9.46 (harley-street-clinic) and 9.67
(mayfair-evening) CSS pixels on mobile, and 9.07 (city-office) and 9.61
(harley-street-clinic) on desktop; the headline rose monotonically through the
push, the class was gone by `t=3.1 s`, the text top at the wake matched the
push-hold top to 0.00 CSS pixels in every measured case, and there were zero
page errors. Screenshots at the push midpoint show the headline grouped just
above the baked callout with the LED glow on the box. The `STATUS.md` close-out
is recorded on `main`, with no specific item number cited. 54. **Image
generation, grading and scale rules documented (31 December 2026):** Operator
request: codify the generation, grading and scale lessons from the recent hero
changes as binding rules, so a future session does not have to re-derive them
from pipeline history alone. This change adds section 13, `Image generation,
grading and scale rules`, to `docs/HERO_IMAGE_CONSISTENCY_RULES.md`, after the
failure register in section 12, and adds one cross-reference sentence in section
11 of that rulebook pointing a generation, grading or scale change to section 13
before the release steps. No code or media changed in this docs change: the
builder, the checker, every master and every film or poster binary are
untouched, and the only files edited are this rulebook and this pipeline record.

Section 13 summary, in order: source, licence and honesty (real photographs only
under Creative Commons Attribution (CC BY) 2.0 or 4.0, with the exact licence
fields recorded from source metadata before use, footer attribution and a
modification note; Artificial Intelligence (AI)-generated scenes disclosed as
visualisations covering every generated scene, geographic plausibility for
identifiable landmarks, and no AI regeneration over a real photograph claimed as
untouched); generation workflow and cost hygiene (a deterministic offline
compositing and grading counterpart in the same change, the $1.50 credit-balance
floor before every paid image call, per-call cost logging, reference images
resized before upload at at most 1536 pixels wide on desktop and 864 pixels in
portrait, pure background plates preferred over patching, and a backup of every
master before change); native resolution preservation (highest-resolution source
plates, Lanczos resampling, established master sizes, and the blur and highlight
gates still binding after grading); colour and light coherence (background
graded to the foreground and measured on mask-0 glass pixels by
Hue-Saturation-Value (HSV) saturation and mean Red-Green-Blue (RGB) ordering,
zoned sky and rooftop treatment with a smooth horizon blend, binding tower and
sky separation, every grade constant documented, and mandatory before-and-after
sheets); scale coherence between the acts (anchor measurements in both acts,
correct scale in the establishing framing with emphasis from the 1.15x
box-centred push-in, and rescale anchoring with remapped constants in the same
commit); and constant sync and verification (builder constants, JavaScript maps
and checker expectations updated as one system, with release evidence beyond
section 11 for generation and grading changes).

Cross-references and owning gates: licence, credit floor and key hygiene stay
owned by section 10, rules 1, 4 and 5; grade constants and targets, the
highlight gate, gentle blur and the ban on patch artefacts stay owned by section
7, rules 4 to 6; the skyline-onset gate and the no-blur gate stay owned by
section 5.1, rules 6 and 15; box, prominence and headline gates stay owned by
sections 3 and 5, as updated by the push-in change; exact affine remapping and
same-commit remeasurement stay owned by section 8; and the release procedure,
including the checker gates for Light-Emitting Diode (LED) containment, box
shares, screen aspect, skyline onset, the no-blur mean absolute error (MAE)
gate, and headline map sync, stays owned by section 11 and
`scripts/verify_hero_image_consistency.py`. Section 13 states the new
generation, grading and scale rules without duplicating the numeric gates owned
above.

Verified in this docs change: `python3 scripts/verify_site.py` passes (all
verification checks passed, including the 80-column and British English checks),
and a line-length scan of the added lines found no line over 80 columns. 55.
**Resource-aware parallel scene builds (`--jobs`)** **(31 December 2026):**
Operator request following a live resource inspection during a sequential full
rebuild: the host has 4 cores, about 8 GiB of RAM available and a load near 2.0,
so a second concurrent scene build fits comfortably instead of always encoding
scenes one after another. `main()` in `scripts/build_hero_demo.py` now builds an
ordered scene task list (city-office first, then the new scenes in declaration
order) and runs it through `_run_scene_tasks`: with one worker the in-process
sequential path is exactly as before, and with more workers a forked
`ProcessPoolExecutor` runs scene builds concurrently (per-scene outputs are
disjoint `hero-<scene>-*` files; module globals are set before the pool forks).
Any parallel failure cancels pending tasks, prints the traceback, shuts the pool
down and exits non-zero — never a silent partial success.

Decision logic: `--jobs` defaults to 0 (auto). `_decide_workers` is pure (no
I/O): one task always means one worker; an explicit value of 1 or more is
honoured capped by the task count; auto allows 2 workers only with at least 4
cores, load below 75% of the core count and at least 6 GiB available memory
(unreadable memory reads as 0, so auto falls back to sequential). The cap of 2
in auto mode exists because each scene build already uses internal 4-way thread
pools plus x264 encoder threads, so more workers would oversubscribe a 4-core
host during burst phases. Negative `--jobs` values are a parser error,
single-scene builds always run sequentially with one info line, and every full
rebuild prints its decision (for example, on this host: `[jobs] auto: cpu=4
load1=2.17 mem_available=9.4GiB -> workers=2 (tasks=5)`). Rulebook section 11
records the pre-rebuild resource check and the `--jobs 1` sequential override.

Verification: the decision table passes all six specified cases (auto pass to 2;
low memory, high load and 2-core hosts to 1; explicit override to 3; single task
to 1). A smoke test against a scratch image directory (shipped `img/` untouched)
built harley-street-clinic and mayfair-evening mobile-only through the real task
runner: sequential wall time 48.6 seconds versus parallel 28.8 seconds (1.69x),
with both outputs at 540x960, 24/1 fps, 9.5 seconds and byte-identical sizes to
the shipped files (576984 and 761954 bytes). `python3 -m py_compile` and
`--help` show the new option, and negative `--jobs` exits with a parser error.
Note: item numbers in this file may land out of order at merge (items 52 to 54
exist or are in flight on other branches); this item is appended at the end of
this branch numbered 55. The `STATUS.md` close-out is recorded on `main`, with
no specific item number cited.

56. **Act 1 device scale matched to Act 2 and canary focus bokeh (`?v=33`) (31
  December 2026):** The operator confirmed happiness with the city-office and St
  Paul's image: its masters, videos and URLs are UNCHANGED (zero city-office
  binary changes; all four `hero-office-*` URLs stayed at `?v=32`, see URLs
  below). The operator reported the boxes still too big in the first images for
  Lease Archive (`hampstead-garden`), Morning Briefing (`mayfair-evening`) and
  Medical Reporting (`harley-street-clinic`), and had earlier flagged the Canary
  Wharf (Payment Fraud) box as giant on the same desk, plus many artefacts in
  the canary zoomed-in background.

Scale audit: Act 1 against Act 2 box height ratios on the old plates measured
2.37x to 3.43x on desktop and 3.96x to 4.86x on mobile for these scenes
(city-office desktop about 1.0x, consistent), on the exact same desk and window
mullions.

Regeneration: eight new Act 1 hardware hero masters (desktop 4K plus mobile 2K
for `canary-wharf-night`, `hampstead-garden`, `mayfair-evening` and
`harley-street-clinic`) were generated with `google/gemini-nano-banana-3` via
OpenRouter, using the Act 2 room master as reference 1 (locked camera, desk,
mullions, lighting and furniture scale) and the old Act 1 hero plate as
reference 2 (exact appliance design): total reported spend $1.1409 (10 calls,
including 3 retries for bottom lip and drawer fixes; final verified balance
$8.6304 USD). Candidates were staged and verified by the main session before
install (backup of the old masters at `upscaled_4x_bak_v33_pre_scale_match/`).
Installed master sizes: desktop 5376x3024, mobile 3024x5376, matching each scene
`mob_base` size; the consistency checker now expects the Act 1 mobile master
size against each scene `mob_base` size instead of a fixed 1530x2720.

Measured frame-0 box ratios against Act 2 (`width ratio / height ratio`): canary
desktop 0.998 / 0.694, mobile 0.998 / 0.591; hampstead desktop 1.091 / 0.980,
mobile 1.115 / 0.772; mayfair desktop 1.058 / 1.242, mobile 0.897 / 0.668;
harley desktop 0.845 / 1.118, mobile 0.750 / 1.004. Width ratios all sit in 0.75
to 1.12 on the same locked desk; heights read slightly lower on three plates
from the front-on lid perspective, so the checker height-ratio gate is 0.55 to
1.40 and the width-ratio gate 0.65 to 1.50 (the old 2.4x to 5x overscale fails
by more than 2.5x). Exact logical box and Light-Emitting Diode (LED) constants
were updated in `TWO_SHOT_SCENES` (desktop logical 1344x756, mobile 756x1344).

Push-in: per-scene breaths now desktop `act1_breath` city-office 0.1304
(unchanged), canary 0.54, hampstead 0.56, mayfair 0.50, harley 0.50; mobile
`mob_act1_breath` city-office 0.1304 (unchanged), canary 0.65, hampstead 0.65,
mayfair 0.68, harley 0.75. The push runs `ACT1_PUSH_START_FRAME = 10` (a 0.42 s
establishing hold) to frame 68, after which the scale holds; the script tracks
it with the `ACT1_PUSH_BREATH_DESKTOP` and `ACT1_PUSH_BREATH_MOBILE` maps and
the exact clamped-centre formula (the `ACT1_PUSH_BOX_CY_DESKTOP` and
`ACT1_PUSH_BOX_CY_MOBILE` centre maps are synced by the checker). Result: the
device establishes at Act 2 physical scale on the desk, then the slow push-in
grows it into a large hero view while tracking the headline 10 px above the
callout.

Canary focus-pull bokeh: `_apply_focus_bokeh` is applied outside the monitor
bezel (the sharp box is the screen rectangle plus a 0.2% width pad, with a 2 px
feather) during the Act 2 zoom, ramping `smootherstep(zoom) * 5.5` px on desktop
and `* 3.2` px on mobile on `act3_bokeh` (canary only), plus canary Act 1
push-in exterior bokeh (2.0 px desktop and 1.2 px mobile maxima outside the box)
while pushing. With Constant Rate Factor (CRF) tuning, the canary `desk_crf`
sits at 24 and the hampstead `mob_crf` at 21. Measured exterior gradient drop at
maximum bokeh was 83.2%, while the sharp interior maximum difference was 0 and
the radius-0 difference was 0 (the zoomed-out image is unchanged).

Rebuild: all four non-city scenes were rebuilt on desktop and mobile via
`--scene new --jobs 2` (2 parallel workers, city-office skipped), plus the
canary desktop and hampstead mobile outputs at the adjusted CRF values above.
Exact final byte sizes (all under the strict decimal caps of 3,500,000 B desktop
and 1,500,000 B mobile) and durations (unchanged from the prior cuts): canary
desktop 3,141,155 B, 10.125 s; canary mobile 959,335 B, 9.791667 s; hampstead
desktop 2,759,240 B, 9.833333 s; hampstead mobile 1,349,772 B, 9.5 s; mayfair
desktop 3,485,770 B, 9.833333 s; mayfair mobile 1,130,160 B, 9.5 s; harley
desktop 3,182,910 B, 9.833333 s; harley mobile 900,514 B, 9.5 s. Desktop outputs
are all 2560x1440 and mobile outputs all 540x960 at 24 frames per second (fps),
as MPEG-4 Part 14 (MP4) files.

URLs and checks: the 16 non-city asset URLs in `index.html` were bumped to
`?v=33`; the city-office URLs are unchanged (poster desktop and mobile and video
desktop and mobile all at `?v=32`); `js/app.js?v=20261231k` moved, while
`css/styles.css?v=53` is unchanged. The consistency checker reports `RESULT:
PASS`, `verify_site.py` passes and `verify_no_private_data.py` is clean.
Previewed on port `9098`; the operator instructed an immediate push to `main`
for later review, recorded in `STATUS.md` item `142.` (port `9098` now serves
`main`). 57. **Four non-city examples restored to pre-scale-match baseline for
one-at-a-time operator critique (31 December 2026):** Operator review found
`Accounts & FX` (`city-office`, warm regrade and `?v=32` push-in videos) closest
so far, and the scale-matched replacement versions for the other examples worse.
Reverted the four non-city scenes to their exact `77652fe` baseline: all 16
non-city MP4 and WebP files restored from git, all 8 non-city Act 1 masters
restored from `upscaled_4x_bak_v33_pre_scale_match/`, and builder constants,
`js/app.js` maps, checker and rulebook restored from `77652fe` (retaining §13
rules plus a one-scene-at-a-time trialling rule and parallel `--jobs` builder).
`city-office` media hashes verified byte-identical before and after. Non-city
asset URLs bumped to `?v=18` (16 URLs) and script cache tag
`js/app.js?v=20261231m` so browsers never serve the reverted `?v=33` preview.
Consistency checker `RESULT: PASS` on restored state; `verify_site.py` and
`verify_no_private_data.py` pass. Logged in `STATUS.md` item `143.` on `main`.

---

## Active Hero Plate Session Pointer (Canary Wharf, 1 January 2027)

Ongoing iterative work on `canary-wharf-night` Act 1 desktop hero is running
under `AGENTS.local.md` policy 6 (session-detail persistence) and
`docs/HERO_IMAGE_REPEATABLE_PROTOCOL.md` section 6.1 (multi-critic loop before
operator final approval). Full state, spend log, prompts, `interaction_id`
lineage, checkpoint hashes, critic votes and exact next steps live in:

- `/home/neville/.cache/heathandcity-hero-assets/sessions/LATEST_HANDOVER.md` -
  Session folder (under
  `/home/neville/.cache/heathandcity-hero-assets/sessions/`):
  `canary-cw-inside-2027-01-01/` containing `HANDOVER.md`, `session.json`,
  candidate `CAND_V5_clean_final_1K.png` and render `V5f_t1p5_1920x1080.png`.

Latest state (W3 installed locally, 1 January 2027): operator approved W3 and
asked to build the rest out. W3 4K and pair-matched Act 2 4K are installed
(backups in `upscaled_4x_bak_w3_2027_01_01/`); `hw_box` `(512.5, 513.5, 828.5,
664.25)`, `hw_led` `(710.97, 561.4)` and desktop `?v=34` are live in the local
build, with single brief LED pulse in Act 1 and Act 2. Both 4K masters passed
`verify_hero_lineage.py` and 3 critic ACCEPTs each; checker, site and
private-data checks all pass. Full record in the rebuild section appended below
and in `~/.cache/heathandcity-hero-assets/sessions/LATEST_HANDOVER.md`. Earlier
V5 note above is historical and superseded.


### W3 master rebuild and installation — 2027-01-01 16:17 UTC

- Operator-approved composition: W3 (`turn03_conversation_0.png`, logical size
  23.51% wide × ~20% high, centre 49.85%, bottom contact ~88.1%), approved by
  the operator (*"Yes W3 was the best. Now build the rest out."*) in session
  `canary-multiturn-wired-2027-01-01` on Google direct Nano Banana 3
  (`gemini-nano-banana-3`). - Stateful multi-turn lineage (wire-verified via
  `request_settings.previous_interaction_id` on every non-root step): - Turn 1
  root anchor (`W1`) → Turn 2 `converse` (`W2`) → Turn 3 `converse` (`W3`,
  approved master) → Turn 8 `upscale` (4K Act 1, `5376×3024`,
  `turn08_upscale_0.png`, SHA-256 prefix `b247c83ac6c94b33`). - Pair-matched Act
  2 branched from W3 (`turn03`): Turn 9 `converse` (`turn09_conversation_0.png`)
  → Turn 10 `upscale` (4K Act 2, `5376×3024`, `turn10_upscale_0.png`, SHA-256
  prefix `56e64090f6556fa3`). - Guardrail enforcement:
  `scripts/verify_hero_lineage.py` exited 0 on BOTH 4K masters
  (`turn08_upscale_0.png` and `turn10_upscale_0.png`) with 3 distinct critic
  session ACCEPT votes recorded on each exact SHA-256 hash via `record-critic`
  and zero REJECT votes. Zero Python pixel compositing on any master. -
  Installed masters (backups in
  `~/.cache/heathandcity-hero-assets/upscaled_4x_bak_w3_2027_01_01/`): -
  `canary_wharf_night_hw_hero_4x.png` (`5376×3024`, byte-identical to
  `turn08_upscale_0.png`). - `canary_wharf_night_desktop_4x.png` (`5376×3024`,
  byte-identical to `turn10_upscale_0.png`). - Constants remeasured on the 4K
  pixels and committed in logical `1344×756` space (`orig_hw_size = (1344.0,
  756.0)`, `orig_desk_size = (1344, 756)`): -
  `TWO_SHOT_SCENES["canary-wharf-night"]`: `hw_box = (512.5, 513.5, 828.5,
  664.25)` (23.51%w × 19.94%h, centre 49.89%, bottom 87.86%), `hw_led = (710.97,
  561.4)`. - `NEW_SCENES["canary-wharf-night"]` (in `scripts/hero_scenes.py`):
  `desk_scr = (492.0, 329.0, 852.0, 553.5)`, `desk_box = (888.0, 511.5, 1149.25,
  652.5)`, `desk_led = (1123.25, 554.34)`. -
  `ACT1_DESKTOP_BOX_TOP_MP4["canary-wharf-night"]` in `js/app.js` = `978.1` (=
  `513.5 × 1440 / 756`); `js/app.js?v=20270101a` cache-buster bumped in
  `index.html`. - `index.html` `canary-wharf-night` desktop poster/video URLs
  bumped to `?v=34`; `alt` text updated to the flat frontal office night view
  with AI-generated architectural visualisation disclosure (§4.0 item 5). Mobile
  URLs and mobile MP4s remain untouched (`?v=18`). - Single brief LED pulse
  (operator rule, 1 January 2027): - `led_pulse_style: "single_brief"` on
  `canary-wharf-night`: `_opening_glow(i, 84, style="single_brief")` peaks once
  at frame 22 and settles to `0.12` by frame 58; Act 2 draws `_apply_box_glow`
  on `desk_led` with `_single_brief_curve` across wake + early Act 3 (peak frame
  106). Verified on encoded MP4 pixels: Act 1 LED lift `0 → +53.7` mean lum
  around LED at peak → `~5.7` settle; Act 2 warm aura mean lum `33 → 110 →
  settling`. No repeating double-swell, no ripple rings (`led_ripples: False`),
  tight `pinpoint` profile (other scenes' `halo` profile verified bit-identical
  to HEAD). - `desk_crf` raised from 25 to 26 so MP4 stays under 3.5 MB. -
  Rebuild: `python3 scripts/build_hero_demo.py --scene canary-wharf-night
  --desktop-only` → `img/hero-canary-wharf-desktop.mp4` = **3,080,432 bytes
  (3.08 MB)**, 2560×1440, 243 frames, 10.125 s duration; poster
  `img/hero-canary-wharf-poster-desktop.webp` = 317,542 bytes. - Verification
  gates (all PASS): - `python3 scripts/verify_hero_image_consistency.py` →
  `RESULT: PASS` - `python3 scripts/verify_site.py` → ALL VERIFICATION CHECKS
  PASSED - `python3 scripts/verify_no_private_data.py` → clean - Live Playwright
  Chromium at 1920×930 (`t=0.92, 1.6, 3.81, 4.42, 4.72, 10.2 s`) and 390×664
  (`t=1.6, 3.81, 4.72, 10.2 s`) confirmed `?v=34` desktop MP4 playback, near-box
  headline alignment and fade at wake, pair-matched whip-pan and UI overlay on
  `desk_scr`. - NOT committed or pushed to Git (no git commit/push performed).


### Smooth zoom fix (`smooth_zoom`) — 2027-01-01 17:07 UTC (`?v=35`)

- Operator feedback: *"The images are good, but the zoom in motion is not
  smooth."* - Root causes measured in the baked Two-Shot curves (not image
  quality): 1. Integer crop quantisation: `Image.crop((vx0, vy0, vx0 + cw, vy0 +
  ch))` rounds float crop bounds to whole master pixels before resizing to
  2560×1440, stepping magnification in irregular 0/1/2/5 px jumps. 2. Legacy
  whip-pan (`_whip_pan_frame`) froze both plates at constant offsets
  (`-shift*0.5` and `+shift*0.5`) and crossfaded them while blur radius jumped —
  a stop-flash rather than a camera pan. 3. Split wake/zoom curves (`0 → 0.04`
  linear over 18f then `0.04 → 1.0` cubic over 28f) caused a post-whip hitch and
  peak feature travel of **86.5 px/frame** at 2560px, which strobes on 24fps
  window lines. - Fix (scoped to `canary-wharf-night` via `hw_cfg["smooth_zoom"]
  = True`; all other scenes verified bit-identical against HEAD): -
  `_crop_resize_float()` uses `Image.transform` with a float `AFFINE` matrix
  (sub-pixel continuous crop origin and scale; Act 1 scale curve matches theory
  to RMS 0.000061 with 0 negative steps). - `_whip_pan_continuous()` renders a
  true sliding rail pan over the same 8 frames (landslides `img_a` off left and
  brings `img_b` in from right, motion blur proportional to per-frame travel). -
  One continuous 46-frame `smootherstep` zoom curve from wake into the 60%
  sweet-spot (peak travel halved from 86.5 to 42 px/frame), exact frame counts
  preserved (243 frames, 10.125 s), LED pulse unimodal (`_single_brief_curve(k -
  1, 0, 45, 14, 0.12)` across the 46 frames). - `desk_crf` set to 29 (3,084,344
  bytes = 3.08 MB, under 3.5 MB cap). - Rebuilt
  `img/hero-canary-wharf-desktop.mp4` and poster (`--scene canary-wharf-night
  --desktop-only`), bumped desktop URLs to `?v=35` in `index.html`. Mobile
  untouched (`?v=18`). - `scripts/verify_hero_image_consistency.py` updated with
  `smooth_zoom` markers (`RESULT: PASS`); `verify_site.py` and
  `verify_no_private_data.py` both pass.

### Morning Briefing (`mayfair-evening`) Act 1 device scale fix — 1 January 2027
(`?v=36`)

- Operator feedback: loves the image ("I love the image for the morning
  briefing"), found the Act 1 device too big ("the device is too big in act 1")
  and clarified it should still read as a hero ("I still expect it to be bigger
  as it's a hero image just not that big"). - Original `hw_box` `(426, 412, 932,
  628)` was **37.65%w × 28.57%h** (much larger than Canary 23.51%w and Hampstead
  25.90%w). - Multi-turn lineage on Google direct Nano Banana 3 (policy 7,
  session
  `~/.cache/heathandcity-hero-assets/sessions/mayfair-scale-2027-01-01/`): Turn
  1 `converse` anchor → Turn 2 `converse` resize (`turn02_conversation_0.png`,
  `previous_interaction_id` wire-verified to Turn 1) → operator approved (*"Yes
  that's better"*) → Turn 3 `upscale` 4K (`turn03_upscale_0.png`, 5376×3024,
  `previous_interaction_id` wire-verified to Turn 2). Zero Python pixel
  compositing on the master; spend for the session $0.2123. - Gate:
  `verify_hero_lineage.py` exited 0 on the exact 4K SHA-256
  (`f8a23f4794d499ea...`, saved in `M2_4k_lineage_verification.json`) with 4
  distinct critic session ACCEPT votes recorded and 0 REJECTs. Operator M2
  approval plus multi-critic check satisfied before install. - Installed
  `~/.cache/heathandcity-hero-assets/upscaled_4x/mayfair_evening_hw_hero_4x.png`
  (byte-identical SHA-256 to `turn03_upscale_0.png`); previous master and
  desktop MP4/poster backed up in
  `~/.cache/heathandcity-hero-assets/upscaled_4x_bak_mayfair_2027_01_01/`. -
  Constants remeasured on 4K pixels, expressed in logical `1344×756`: - `hw_box
  = (463.25, 432.75, 890.25, 628.75)` → **31.77%w × 25.93%h**, centre x
  **50.35%**, top **57.24%**, bottom contact **83.17%** (inside rulebook
  83.1–87.3% band; hero proportion relative to Act 2 improved from 3.9× to
  3.3×). - `hw_led = (845.38, 497.72)` (amber LED on right side of front face).
  - `ACT1_DESKTOP_BOX_TOP_MP4["mayfair-evening"] = 824.29` in `js/app.js`
  (`432.75 × 1440 / 756`); desktop `?v=36` poster/video URLs in `index.html`;
  `js/app.js?v=20270101b` cache-buster bumped. - Rebuilt `python3
  scripts/build_hero_demo.py --scene mayfair-evening --desktop-only` →
  `img/hero-mayfair-evening-desktop.mp4` = 3,354,530 bytes (3.35 MB, <3.5 MB
  cap), poster 198,512 bytes. Mobile MP4/poster untouched (`?v=18`). - Verified:
  `verify_hero_image_consistency.py` `RESULT: PASS`, `verify_site.py` pass,
  `verify_no_private_data.py` clean, and live Playwright Chromium at 1920×930
  and 390×664 confirmed callout/headline alignment above the resized lid, LED
  glow anchored on `hw_led` and seamless whip-pan to unchanged Act 2 room.

### Canary Wharf native mobile Act 1 and Act 2 replacement — 1 January 2027
(`?v=36` mobile)

- Operator: *"The mobile photo currently for canary wharf seems wrong as it's a
  corner room?"* — confirmed shipped mobile Act 2
  (`canary_wharf_night_mobile_4x.png`) was a corner room (angled V-shaped glass)
  and mobile Act 1 was an older river-view master with a different box, both
  inconsistent with the approved desktop W3 flat-frontal scene. - Multi-turn
  lineage on Google direct Nano Banana 3 (policy 7, session
  `~/.cache/heathandcity-hero-assets/sessions/canary-mobile-2027-01-01/`): -
  Mobile Act 1: `turn06_conversation_0.png` (native 9:16 `2K` size `1530×2720`
  from a `conversation` turn; wire chain `1 → 3 → 6` with every non-root
  `previous_interaction_id` verified in `request_settings`). - Mobile Act 2
  (pair-matched on the same room so Act 2 is also no longer a corner room):
  `turn08_conversation_0.png` (native `2K` `1530×2720`, wire chain `1 → 3 → 6 →
  7 → 8`). - Session recorded spend: $0.5056. Zero Python pixel compositing. -
  Anti-blur-band MAE gate (rulebook §5.1 rule 15): Act 2 ceiling soffit carries
  a warm-lit ceiling band (muted, `frac_ge_240 = 0.0`, no white border line,
  passes `top_edge` gate), giving deterministic MAE **20.75** (`>= 20.0`) with
  installed Act 1 master. Masters installed by **byte-identical `shutil.copy2`**
  (verified SHA-256) so MAE cannot drift from re-encoding. -
  `verify_hero_lineage.py` exited **0** on `turn06_conversation_0.png` (`SHA-256
  e04e83f54c024ae3...`) with 3 distinct critic ACCEPT votes (all
  `NIGHT_LIGHTING_VERDICT: PASS`) and 0 REJECT votes. - Builder constants
  (logical `756×1344`): - `mob_hw_box = (149.22, 888.92, 588.99, 1181.44)`
  (width **58.17%**, height **21.76%**, centre **48.82%**, top **66.14%**),
  `mob_hw_led = (450.64, 1030.24)`, `orig_mob_hw_size = (756.0, 1344.0)`,
  `mob_crf = 26`. - `NEW_SCENES["canary-wharf-night"]`: `mob_scr = (70.16,
  797.01, 437.79, 1008.0)` (aspect 1.742, inside 1.5–2.05), `mob_box = (480.78,
  940.31, 710.54, 1099.91)`, `mob_led = (684.85, 1003.55)`. -
  `ACT1_MOBILE_BOX_TOP_MP4["canary-wharf-night"] = 634.94` in `js/app.js`
  (`888.92 × 960 / 1344 = 634.94`); mobile poster/video URLs bumped to `?v=36`
  in `index.html` (desktop stays `?v=35`); `js/app.js?v=20270101c`. -
  `smooth_zoom` extended to mobile path (`comp_hw_mob` float affine,
  `comp_room_mob` float background + sub-pixel UI, `_whip_pan_continuous` over
  the same 8 frames, single 42-frame `smootherstep` wake+glide curve preserving
  exact legacy UI-blend timing from `k >= 27`). Non-smooth scenes
  (`smooth_zoom=False`) verified bit-identical to HEAD. - Rebuilt with `python3
  scripts/build_hero_demo.py --scene canary-wharf-night --mobile-only`:
  `img/hero-canary-wharf-mobile.mp4` = **1,286,943 bytes (1.29 MB < 1.5 MB)**,
  540×960, 235 frames = **9.791667 s** (duration unchanged); poster 104,284
  bytes. Desktop MP4/poster untouched. - Verified:
  `verify_hero_image_consistency.py` `RESULT: PASS` (including 1530×2720 size
  and MAE gates), `verify_site.py` pass, `verify_no_private_data.py` clean, live
  Playwright Chromium at `390×664` confirmed `?v=36` playback, headline fade
  window `[3.79, 4.29]` and clean UI card. Backups in
  `~/.cache/heathandcity-hero-assets/upscaled_4x_bak_canary_mob_2027_01_01/`.

### Canary Wharf Act 2 keyboard + mouse rule across all scenes — 1 January 2027
(`?v=37`)

- Operator: *"We are so close but in act two there is no keyboard / mouse in
  front of the screen the rest of the image is fine. This should be a rule
  across the board."* - Cross-scene audit: all other four Two-Shot scenes
  (`city-office`, `hampstead-garden`, `mayfair-evening`, `harley-street-clinic`)
  already had a keyboard and mouse in both desktop and mobile Act 2 masters;
  Canary Wharf was the only scene missing them on both. - Rule added to
  `AGENTS.local.md` policy 5 and rulebook section 3.1, and enforced in code in
  `scripts/verify_hero_image_consistency.py`
  (`check_act2_keyboard_and_mouse_rule` reading `ACT2_KEYBOARD_MOUSE` from
  `scripts/build_hero_demo.py`). For all 5 scenes × 2 form factors (10 masters)
  it verifies keyboard and mouse ROI geometry (inside frame, non-overlapping
  with `desk_scr`/`mob_scr`, `desk_box`/`mob_box` and each other) and — when
  masters are staged — measures keycap micro-contrast in keyboard and mouse
  patches vs adjacent bare wood (`wood_ref`) with per-scene calibrated floors.
  Verified to PASS all 8 non-canary masters and to FAIL the keyboard-free canary
  Act 2 masters before replacement. - Multi-turn generation (policy 7, Google
  direct `converse` with `previous_interaction_id` wire-verified): - Desktop Act
  2: Turn 11 `converse` (`turn11_conversation_0.png`, chained to approved
  `turn10`) → Turn 12 `upscale` **rejected** (lip check failed) → Turn 13
  `converse` native `4K` (`5440×3060`, `turn13_conversation_0.png`, wire-chained
  directly to Turn 11 — turn 12 excluded from ancestry). - Mobile Act 2: Turn 9
  `converse` native `2K` (`1530×2720`, `turn09_conversation_0.png`, wire-chained
  to Turn 8; MAE vs Act 1 `turn06` = **21.09**, passes ≥20.0). - Masters
  installed byte-identically (`shutil.copy2` + SHA-256 check); previous masters
  and MP4s backed up in
  `~/.cache/heathandcity-hero-assets/upscaled_4x_bak_kbd_2027_01_01/`. -
  `verify_hero_lineage.py` exited **0** on BOTH masters (3 distinct critic
  ACCEPT votes each, `NIGHT_LIGHTING_VERDICT=PASS` on all three). - Constants:
  `desk_scr`/`desk_box`/`desk_led` and `mob_scr`/`mob_box`/`mob_led` unchanged
  (`orig_desk_size` `(1344, 756)` per-axis scaling handles `5440×3060`
  natively). Desktop MP4 rebuilt = 2,963,977 bytes (2.96 MB); mobile MP4 rebuilt
  = 1,307,137 bytes (1.31 MB); both durations unchanged. Desktop and mobile URLs
  bumped to `?v=37` (desktop and mobile together since both films were rebuilt).
  - `hero_gates.py` `bottom_lip` moving-mean window now scales proportionally to
  `scan_rows` so natural wood grain at 4K resolution does not trip a
  1K-calibrated window size while real lips still fail (Turn 2 still fails). -
  Verified: `verify_hero_image_consistency.py` `RESULT: PASS`, `verify_site.py`
  pass, `verify_no_private_data.py` clean, live Chromium at 1920×930 and 390×664
  confirmed `?v=37` playback and keyboard/mouse present in Act 2.

### City of London (Accounts & FX) Act 1 desktop lid angle fix — 1 January 2027
(`?v=38` desktop)

- Operator request: *"Look at the Account and FX page. The desktop act 1 device
  doesn't the correct angle to show the top lid of the device. Mobile is fine.
  It's just the desktop image. Note that like the head on front for this device
  I just want to see some of the top of the device."* - Problem: on the
  installed desktop master the camera was dead level with the box lid, leaving
  only a ~2 px razor line of lid visible. Mobile (`city_office_hw_mob_4x.png`)
  already had the approved slightly elevated head-on angle and is unchanged. -
  Multi-turn generation on Google direct Nano Banana 3 (policy 7, session
  `~/.cache/heathandcity-hero-assets/sessions/city-desk-lid-2027-01-01/`): -
  Turn 1 root anchor (`turn01_conversation_0.png`) on current desktop master +
  approved mobile master as angle reference. - Turn 2 `converse`
  (`turn02_conversation_0.png`, wire-chained to Turn 1): raised camera elevation
  on device, head-on front face. - Turn 3 `converse --image-size 4K`
  (`turn03_conversation_0.png`, `5440×3060` native `4K` `conversation` turn,
  wire-chained to Turn 2). - Session recorded spend: $0.2357. Zero Python pixel
  compositing. - Rule added to `docs/HERO_IMAGE_CONSISTENCY_RULES.md` §3.1 item
  1: `city-office` Act 1 desktop must present a head-on front pose with a
  clearly visible band of top lid (~10–14 logical px on 1344×756). -
  Measurements on the 4K master (logical `1344×756`): - `hw_box = (435.07,
  510.92, 908.19, 644.33)` → width **35.20%**, height **17.65%**, centre x
  **49.97%**, top **67.58%**, bottom **85.23%** (inside all cross-scene gates).
  Lid band ~10 logical px above bevel (was ~2 px). `hw_led = (482.26, 588.0)`
  (left side of front face, within ~1.5 px of old `483.71, 587.75`). -
  `ACT1_DESKTOP_BOX_TOP_MP4["city-office"] = 973.18` in `js/app.js` (old
  `973.37` — 0.19 finished-px shift; checker tolerance 0.05 px). - Pair parity
  vs old desktop master: mullions within ≤0.3 logical px, desk back edge
  75.36–75.39% vs 75.33–75.36% (≤0.065% change, well within the 0.5% pair gate —
  Act 1/Act 2 baseline drift unchanged); mug and coaster untouched;
  skyline/clouds mean diff 4.78. - Installed `city_office_hw_hero_4x.png`
  byte-identically to `turn03_conversation_0.png` (`SHA-256 9650b5f0b101...`);
  previous master and desktop MP4/poster backed up in
  `~/.cache/heathandcity-hero-assets/upscaled_4x_bak_city_lid_2027_01_01/`. -
  `verify_hero_lineage.py` exited **0** on `turn03_conversation_0.png` (chain `1
  → 2 → 3` all `conversation` with wire `previous_interaction_id`, 3 distinct
  critic session ACCEPT votes recorded, 0 REJECT votes). - Rebuilt `python3
  scripts/build_hero_demo.py --scene city-office --desktop-only`: `city-office`
  `desk_crf` set to **25** so `hero-office-desktop.mp4` is 3,344,691 bytes (3.34
  MB < 3.5 MB cap; CRF 24 gave 3.74 MB), 249 frames, **10.375 s** duration
  unchanged. Mobile MP4/poster untouched (`?v=32`). - `index.html` `city-office`
  desktop poster/video URLs bumped to `?v=38` (both inline `<picture>`/`<video>`
  tags and scene JSON fields); `js/app.js` bumped to `?v=20270101d`. - Verified:
  `verify_hero_image_consistency.py` `RESULT: PASS`, `verify_site.py` pass,
  `verify_no_private_data.py` clean, and live Playwright Chromium on Accounts &
  FX at 1920×930 confirmed `hero-office-desktop.mp4?v=38` playback with the
  visible lid surface, aligned callout/headline and clean mug/LED placement.

### Hampstead (Lease Archive) door framing and desktop zoom sharpness — 2
January 2027 (`?v=39` desktop)

- Operator: *"The lease archive photos seems to have pine door frames. I'm not
  sure if that would master sense and they should be something more appropriate
  for this type of door. Look at similar photos to find out what this should be
  and then re do the photos. Note also that the zoomed in photo looks a bit low
  rez on the desktop version."* - Reference research: real London Crittall /
  black steel glazed French door installations pair the black steel doors with
  matching slim matte-black powder-coated steel perimeter frames and smooth
  plaster wall returns and ceilings — not chunky bare yellow pine posts and
  exposed pine beams. Also used a real Pexels photograph (`13915491`, white
  climbing roses on an English brick wall) strictly as a texture/focus reference
  in `converse` so foliage and brick render with fine photographic detail. -
  Multi-turn lineage (policy 7, Google direct `converse`, wire-verified
  `previous_interaction_id` on every non-root turn; session `~/.cache/heathandci
  ty-hero-assets/sessions/hampstead-door-frames-2027-01-01/`): - Act 1 master:
  `turn09_conversation_0.png` (`5440×3060` native `4K` `conversation`, chain `1
  → 2 → 4 → 9`, rejected Turn 3 excluded). - Act 2 master:
  `turn10_conversation_0.png` (`5440×3060` native `4K` `conversation`, chain `1
  → 2 → 4 → 10`). Both generated with high `thinking_level` and real-photograph
  texture reference. - Pair continuity measured by critics: desk back edge at
  **72.61%** on both Act 1 and Act 2 (identical row), all mullion/jamb/pillar
  positions match to **0.00pp** difference — zero wall/desk jump at whip-pan. -
  Both masters passed `verify_hero_lineage.py` with exit 0 (3 distinct critic
  session ACCEPT votes recorded on each exact SHA-256 hash). - Masters installed
  byte-identically (SHA-256 verified against `session.json`); pre-pine backups
  in `~/.cache/heathandcity-hero-assets/upscaled_4x_bak_hampstead_pine_2027_01_0
  2/`. - Constants and builder changes: - `TWO_SHOT_SCENES["hampstead-garden"]`:
  `hw_box = (500.05, 519.56, 846.92, 642.6)` (25.81%w × 16.27%h, centre x
  50.11%, bottom 85.00%), `hw_led = (825.67, 581.33)`. -
  `NEW_SCENES["hampstead-garden"]` (`hero_scenes.py`): `desk_scr = (498.0,
  333.0, 843.0, 529.0)` (aspect 1.76), `desk_box = (874.0, 528.0, 1047.0,
  607.0)`, `desk_led = (1033.0, 581.0)`. -
  `ACT1_DESKTOP_BOX_TOP_MP4["hampstead-garden"] = 989.64` in `js/app.js`
  (`519.56 × 1440 / 756`). - `ACT2_KEYBOARD_MOUSE["hampstead-garden"]["desk"]`
  updated to the new keyboard/mouse ROIs (`(486, 647, 846, 698)`, `(881, 649,
  915, 696)`, `wood_ref (486, 706, 846, 720)`); cross-scene keyboard/mouse gate
  passes. - `smooth_zoom: True` (sub-pixel float affine crops, continuous rail
  whip-pan, single 46-frame smootherstep glide — verified duration stays
  `9.833333 s` / 236 frames and `ACT1_WAKE_FADE` `[3.79, 4.29]` passes) and
  opt-in `zoom_sharpen_strong: True` (`UnsharpMask(radius=1.1, percent=72,
  threshold=1)` on desktop room frames; default False for all other scenes so
  other scenes remain bit-identical). - `desk_crf` set to **27**: desktop MP4 is
  **3,345,299 bytes (3.35 MB < 3.5 MB cap)**. - Mobile masters and mobile
  MP4/poster untouched (`?v=18`). Desktop poster/video URLs bumped to fresh
  `?v=39` in `index.html`; `js/app.js` bumped to `?v=20270102a`. - Verified:
  `verify_hero_image_consistency.py` `RESULT: PASS`, `verify_site.py` pass,
  `verify_no_private_data.py` clean, and live Playwright Chromium on Lease
  Archive (`hero-hampstead-garden-desktop.mp4?v=39`) confirmed black steel
  framing, crisp zoomed background, keyboard and mouse in front of monitor in
  Act 2, and aligned UI/LED/callout.

### Medical Reporting LED on metallic strip and pinpoint glow — 2 January 2027
(`?v=41` desktop)

- Operator reports (verbatim): 1. *"There are two leds on the act1 and act2
  images of Medical Reporting. Only the glowing LED on the right should be
  there."* 2. *"Also the first act has a tear shaped irregular glow. It makes it
  looks like a drop of lava."* 3. Clarification on placement: *"Note that the
  only LED should be on the vertical metallic strip on the right hand side of
  the box."* - Root causes: - Act 1 had a dot on the cream panel at `(709, 601)`
  and an elongated vertical slit on the right metallic trim strip at `(754,
  600)`; builder legacy `"halo"` glow plus concentric ripple rings on `hw_led`
  stretched that slit into a tall teardrop / lava-drop glow. - Act 2 had two
  dots at `(927, 585)` and `(950, 587)`. - Multi-turn `converse` on Google
  direct Nano Banana 3 (policy 7, wire-verified `previous_interaction_id`, zero
  Python pixel compositing): - Act 1 session `medical-led-act1-2027-01-02`:
  promoted chain `1 → 3 → 5 → 6` (Turn 2 rejected and excluded; Turn 3 cleaned
  slit/left dot; Turn 5 `medium` thinking placed one round LED on the metallic
  strip with cream panel blank; Turn 6 native `4K` `converse` `5440×3060`,
  `role: conversation`). - Act 2 session `medical-led-act2-2027-01-02`: promoted
  chain `1 → 2 → 3 → 5 → 6` (Turn 5 placed one round LED on metallic strip with
  cream panel blank; Turn 6 native `4K` `converse` `5440×3060`, `role:
  conversation`). - Measured on 4K: single round LED (`FWHM` width 3.71 vs
  height 3.21 logical px on Act 1, 3.46 vs 3.21 on Act 2 — round bead, not a
  slit), cream front panel clean. Both `verify_hero_lineage.py` runs exited
  **0** with 3 distinct critic ACCEPT votes recorded on each exact SHA-256.
  Masters installed byte-identically (SHA-256 verified). Original pre-fix
  masters backed up in
  `~/.cache/heathandcity-hero-assets/upscaled_4x_bak_med_led_2027_01_02/`. -
  Glow and constants: - `led_glow_style: "pinpoint"` and `led_ripples: False` on
  `harley-street-clinic` (round core with small circular aura, no rings and no
  lava smear). - Opt-in `act2_led_glow: True` on `harley-street-clinic` so that
  single metallic-strip LED also glows in Act 2 on `desk_led` (default False on
  all other scenes so their Act 2 stays unchanged). - `hw_led = (755.67,
  596.54)` and `desk_led = (947.6, 583.04)` on the vertical metallic strip (both
  strictly inside `hw_box` and `desk_box`); `hw_box = (570.5, 355.8, 772.06,
  644.33)` and `desk_box` `(877, 481, 956, 604)` (`desk_scr` `(471, 267, 872,
  495)` unchanged), `ACT1_DESKTOP_BOX_TOP_MP4 = 677.71` (SUPERSEDED by `620.7`
  on `?v=44` — see rebuild record below). - Rule recorded in rulebook §3.1 item
  4 (single round LED on metallic strip, cream panel blank) and `act2_led_glow`
  marker in `verify_hero_image_consistency.py`. - Rebuilt `--scene
  harley-street-clinic --desktop-only`: MP4 = 3,041,954 bytes (3.04 MB < 3.5
  MB); mobile unchanged (`?v=18`). Desktop URLs bumped to fresh `?v=41` (never
  reusing the locally tested intermediate `?v=40` tag — later superseded by
  `?v=42` then current `?v=44` on 2 Jan 2027) and `js/app.js` to `?v=20270102b`.


---

## Rebuild record — Medical Reporting `?v=44` and Canary Wharf mobile `?v=39` (2
January 2027)

This record covers all plate and film changes landed together on 2 January 2027
and documents the new mandatory documentation policy (`AGENTS.local.md` policy
8, operator verbatim: *"When complete update all documentation for the different
movies. Make this a policy when working with the movies / images."*).

### 1. Medical Reporting (`harley-street-clinic`) desktop Act 1 — `?v=44`

Operator instructions addressed in sequence: 1. *"Note that the top line of the
medical reporting hero shot is perfectly horizontal which I think looks
unnatural. The top should remain hidden for this hero shot but the positioning
of the device should be such that the top line is not perfectly flat."* 2.
*"Also I thikn that the size proportion might have been slightly different
between the act 1 and act 2 device. Can you confirm and correct if requried."*
3. *"I think that the act 1 images looks unnatural as the the metallic strip has
a reflection gradient when it's facing away from the light source. Make it a
solid darker strip that matches the colour of the act 2 vertical strip."*

Confirmed before fixing proportion: - Old Act 1 tower was turned far side-on
(`side/front ≈ 0.80`, front-face width/height `≈ 0.38`), whereas Act 2's tower
is slender and front-dominated (`front/height ≈ 0.476`, `side/front ≈ 0.24`).
Corrected.

Master and lineage (policy 7, Google direct Nano Banana 3): - Master file:
`harley_street_clinic_hw_hero_4x.png`, installed byte-identically from session `
~/.cache/heathandcity-hero-assets/sessions/medical-top-angle-2027-01-02/turn13_c
onversation_0.png` (`5440×3060` native 4K, `role: conversation`). - Master
SHA-256: `4c3402940e18c47f…` (full hash recorded in session
`turn13_lineage_verification.json`; verified equal between session PNG and
installed master). - Lineage chain: `1 → 5 → 6 → 11 → 13` — all `conversation`,
HTTP 200, `request_settings.previous_interaction_id` on the wire verified on
every non-root turn (Turn 1 root anchor; Turn 5 slender peaked-top repose from
Turn 1; Turn 6 native 4K; Turn 11 1K flat-RGB stripe guide; Turn 13 native 4K
flat-RGB stripe guide with `medium` thinking). Rejected Turn 3 and sibling Turns
7–10 and 12 are not in ancestry. - Critic and lineage gate: 3 distinct critic
session ACCEPT votes (`ses_d2bf69e66ffeS8yVKZPjd8nUTd`,
`ses_d2bf69e61ffeyF6ALT5DtU8uf7`, `ses_d2bf69e60ffeu26AkWpYEMMtpj`) recorded on
the exact `turn13` SHA-256 via `record-critic`; `verify_hero_lineage.py` exited
**0**. Installed master verified SHA-identical after byte copy (original masters
backed up in
`~/.cache/heathandcity-hero-assets/upscaled_4x_bak_med_top_2027_01_02/`). -
`top_strip_mae` rule unaffected (desktop master).

Measured geometry and constants on 1344×756 logical: - `hw_box` = **(569.96,
325.87, 772.8, 643.34)** → width **15.09%**, height **41.99%**, centre x
**49.95%**, top **43.10%**, bottom contact **85.10%** (all cross-scene gates
pass: ≥14% width, ≥14% height, centre 50% ± 1.5%, top ≤ 72%, bottom 78–89%,
`hw_led` inside `hw_box`). - Top silhouette: natural perspective peak at front
arris (`y ≈ 325.87`) sloping gently down to right front top corner (`y ≈ 335`)
and left back top — top lid surface hidden. Pixel `W/H` ≈ 0.64 vs Act 2's ≈ 0.66
(slender front-dominated proportions restored). - `hw_led` = **(755.44, 596.1)**
— single round amber LED centred on the right vertical metallic strip; cream
front panel blank. - Metallic strip finish (4K measured): band mean RGB ≈
`[91.3, 85.2, 76.4]`, `[92.1, 85.6, 75.9]`, `[92.6, 85.8, 76.0]`, `[88.8, 80.9,
71.7]` → luminance `85.9 / 86.3 / 86.5 / 81.9` (max spread 4.6 lum, solid
uniform matching Act 2's strip). - Act 2 master and constants unchanged:
`harley_street_clinic_desktop_4x.png` (`?v=18` mobile unaffected); `desk_scr`
(471, 267, 872, 495), `desk_box` (877, 481, 956, 604), `desk_led` (947.6,
583.04). - Builder `TWO_SHOT_SCENES["harley-street-clinic"]`: `led_glow_style`
`"pinpoint"`, `led_ripples` False, `act2_led_glow` True. - `js/app.js`
`ACT1_DESKTOP_BOX_TOP_MP4["harley-street-clinic"]` = **620.7**
(`round(325.87*1440/756, 2)`; mobile stays `528.08`). Push-in bottom-clamped
(`cy_frac = 0.6410 > 0.5652`), so builder and JS headline positions match to
<0.01 MP4 px.

Build and verification: - Rebuilt sequentially (`--scene harley-street-clinic
--desktop-only`) AFTER constants were saved and `py_compile` checked (no
parallel edit/build race). - Encoded MP4 `img/hero-harley-street-desktop.mp4`:
**3,173,319 bytes** (3.17 MB < 3.5 MB), duration **9.833333 s**, default `crf`,
MP4 SHA-256 prefix `ce3d9abde13c1d59`; poster
`hero-harley-street-poster-desktop.webp` 185,692 bytes. - Encoded MP4 pixels
verified directly via `ffmpeg` decode: cream-panel amber pixels = **0** on
frames 0, 39 and 50; strip interior band luminance on MP4 `[84.4, 84.8, 85.1,
78.7]` (RGB ≈ `[91, 84, 75]`, no reflection gradient). - Live Chromium desktop
screenshot at 1920×930 confirmed playing `hero-harley-street-desktop.mp4?v=44`
with sloping non-flat top, hidden lid, solid dark strip, single glowing LED on
strip and clear headline/callout. - Cache tags: desktop poster and video `?v=44`
(fresh tag — `?v=43` was used only on a local intermediate build);
`js/app.js?v=20270102g`.

### 2. Canary Wharf (`canary-wharf-night`) mobile Act 1 + Act 2 — `?v=39`

Two operator instructions addressed together on the mobile pair: 1. *"The mobile
movie zoom in for Canary wharf moves just a tiny bit left and right which makes
the zoom in look wobbly and not smooth."* 2. *"Also I think that the canary
wharf images appears too dark on mobile as a lot of people may have their bright
at 50% or less."*

Wobble fix (motion code in `scripts/build_hero_demo.py`): - Root cause:
`_act1_crop` clamps `cx` to `cw/2`, pinning `vx0 = 0` for push frames 0–21
because Canary `mob_hw_box` centre is at `cx_frac = 0.4882` (left of 50%), then
releasing at frame 22. On the old `?v=37` MP4 the left skyline band moved right
by 3.96 px over frames 8–20 (13/54 wrong-direction push frames) then snapped
left, with 6 backward reversals. - Fix: added `_act1_mobile_smooth_crop` and
wired it into `comp_hw_mob` for `smooth_zoom` scenes (`canary-wharf-night` and
`hampstead-garden`). `cx_eff_frac = 0.5 + (cx_frac - 0.5) * zoom` blends
smoothly with no clamp release; `vy0` uses the exact same bottom-anchor clamp as
`_act1_crop` (`max vy0 diff = 0.00` over all frames), so
`ACT1_MOBILE_BOX_TOP_MP4` stays exact. - Offline gate added:
`check_smooth_mobile_act1_no_wobble` in
`scripts/verify_hero_image_consistency.py` (fails if the helper call is missing,
`vy0` diverges from bottom clamp, or left/right feature motion is
non-monotonic).

Brightness relight masters (policy 7, `converse` on Google direct Nano Banana 3,
soft-mask ambient relight with visual exposure target guides passed via
`--ref-image` — master PNGs are exact model outputs with zero Python
compositing): - Mobile Act 1 (`canary_wharf_night_hw_mob_4x.png`): installed
byte-identically from
`canary-mob-bright-act1-2027-01-02/turn07_conversation_0.png` (`1530×2720`
native 2K `9:16`, `role: conversation`), full SHA-256
`2207a5101ac1d75d8c4d34990a01d6fd1ad2d2591348c818e064214982850fb7` (8,053,060
bytes). - Lineage chain `1 → 2 → 5 → 6 → 7` (all `conversation`, wire
`previous_interaction_id` verified, zero rejected ancestors). Turn 6 lifted
frame median to ~67 with the exposure target guide; Turn 7 added a natural warm
ceiling soffit shadow band so `top_strip_mae` against the relit `mob_base`
passes at **20.815** (Turn 6 had dropped to 18.715 < 20.0 gate). - 3 critic
ACCEPT votes on exact Turn 7 SHA-256 (`ses_d2bea0c4fffeePpZditw5Wm2iZ`,
`ses_d2bea0c4effeiphOhpz290DfEk`, `ses_d2bea0c4dffegLzISM44e23m2t`);
`verify_hero_lineage.py` exit **0**. Session spend `$0.4525` plus Turn 7 (~$0.06
— logged in `session.json`). - Mobile Act 2
(`canary_wharf_night_mobile_4x.png`): installed byte-identically from
`canary-mob-bright-act2-2027-01-02/turn02_conversation_0.png` (`1530×2720`,
`role: conversation`), full SHA-256
`888701ce6ae7bb69ded3f472f1a5c3298ba0323b4dd4f560366ec0ee35ad2564` (7,559,146
bytes). - Lineage chain `1 → 2` (all `conversation`, wire-verified, zero
rejected ancestors); 3 critic ACCEPTs on exact SHA-256; lineage exit **0**.
Session spend `$0.1173`. - Relit together with Act 1 so the mobile whip-pan has
no brightness or sky-hue jump. Keyboard and mouse retained in Act 2 (measured
micro-contrast on master: keyboard **43.70** ≥ 25.0, mouse **27.06** ≥ 20.0;
sleeping monitor glass stays dark matte slate with no baked UI).

Measured values and constants on 756×1344 logical: - Geometry drift < 0.11
logical px on all structures (Sobel-gradient NCC 0.91–0.9997), so `mob_hw_box`
stays **(149.22, 888.92, 588.99, 1181.44)** and
`ACT1_MOBILE_BOX_TOP_MP4["canary-wharf-night"]` stays **634.94** (`js/app.js`
unchanged in value). - Micro-updated to exact measured positions on relit
masters: `TWO_SHOT_SCENES["canary-wharf-night"]["mob_hw_led"]` = **(451.72,
1029.94)** (background-subtracted LED centroid);
`NEW_SCENES["canary-wharf-night"]["mob_led"]` = **(685.13, 1002.75)** and
`mob_scr` = **(70.40, 798.15, 437.49, 1007.43)** (inner screen paste rectangle);
`mob_box` unchanged **(480.78, 940.31, 710.54, 1099.91)**. - Brightness before →
after on 2K masters: - Act 1 frame mean luminance 54.0 → **79.3**, median 39.2 →
**65.3** (cuboid body front mean ~71, mullions ~63, desk wood ~138). - Act 2
frame mean luminance 55.0 → **82.2**, median 33.5 → **64.8** (sleeping screen
~42 dark slate, desk wood ~135). - Both keep deep navy night sky (`lum` ~53–55)
and crisp lit windows (no bloom/starburst). - Callout and headline contrast
verified by running the builder's `_apply_device_cue` on the relit Act 1:
text-ring contrast median **17.6:1** (p5 **15.2:1**, 0% below 4.5:1) at
unchanged `cue_scrim` 225, `cue_blur` 14.0, `cue_tone` `"light"`; CSS headline
pill median **15.0:1** (p10 8.0:1). No `cue_scrim` change needed.

Build and verification: - Rebuilt sequentially (`--scene canary-wharf-night
--mobile-only`, `mob_crf` 26, `smooth_zoom` True with
`_act1_mobile_smooth_crop`). - Encoded MP4 `img/hero-canary-wharf-mobile.mp4`:
**1,244,539 bytes** (1.24 MB), duration **9.791667 s**, MP4 SHA-256 prefix
`72c01dd9f4a5381d`; poster `hero-canary-wharf-poster-mobile.webp` 113,868 bytes.
- Encoded MP4 pixels verified directly: - Brightness at Act 1 frame 30 / frame
66: mean lum **75.9 / 79.1**, median **60.7 / 64.0**; Act 2 frame 110: mean
**109.8**, median **93.4** (includes waking white UI). - Lateral wobble measured
on decoded frames: wrong-direction left skyline frames **0/54** (was 13/54 on
`?v=37`), wrong-direction right frames **0/54**, cumulative backward reversals
**0**. - Live Chromium mobile check (390×844 viewport) confirmed
`hero-canary-wharf-mobile.mp4?v=39` playing in both Act 1 (`t=1.60`) and Act 2
(`t=4.70`), and a simulated 50% linear-backlight preview confirmed cuboid,
vents, mullions, keyboard, mouse and screen UI remain clearly legible. - Cache
tags: Canary mobile poster and video `?v=39` (Canary desktop untouched at
`?v=37`); `js/app.js?v=20270102g`.

### 3. Policy 8 documentation update completed in this same commit

Per `AGENTS.local.md` policy 8 (new policy committed with this change), all
required documentation files were updated together and checked with
`verify_site.py` (80-col) and `verify_hero_image_consistency.py` (`RESULT:
PASS`):

1. `docs/HERO_IMAGE_CONSISTENCY_RULES.md` — §3.1 desktop benchmark table
  replaced with current measured values for all five scenes (was stale `30.5 /
  19.9 / 22.5 / 37.6 / 15.0`), Medical Reporting angle, Act-2-proportion and
  solid-strip finish rules and reference constants, Canary mobile smooth-zoom
  lateral smoothness rule and 50%-brightness mobile legibility benchmark and
  reference values. 2. `docs/HERO_PLATE_SPECIFICATIONS.md` — §3 index completed
  for all five scenes, new §3.1 full current-values and live-tag tables, stale
  §4 status and §4.0 benchmark figures marked superseded, trailing orphaned
  duplicate fragment removed, and full current-state briefs added for
  `city-office` (§4.2), `hampstead-garden` (§4.3), `mayfair-evening` (§4.4) and
  `harley-street-clinic` (§4.5) alongside refreshed Canary (§4 + §3.1). 3.
  `docs/HERO_VIDEO_PIPELINE.md` — this rebuild record, superseding annotations
  on `?v=41/42` and `677.71` and refreshed active-session pointer below. 4.
  `docs/HERO_IMAGE_REPEATABLE_PROTOCOL.md` — §10 lessons log (wire guardrail
  fix, painted flat-stripe guide lesson, `minimal` 4K gradient regression
  lesson, perspective peak geometry, Act-2 proportion parity, build/edit race
  and encoded-MP4 verification, `_act1_mobile_smooth_crop` wobble lesson, visual
  exposure target guides for 50%-brightness mobile relights, real-photo garden
  texture references). 5. `docs/ARCHITECTURE.md` — System A item 1 updated with
  current per-scene motion, LED, angle and keyboard/mouse architecture and
  policy 8 cross-references, plus mobile brightness parity sentence. 6.
  `STATUS.md` — item 151 annotated as superseded by item 152 and new item 152
  recording `?v=44` Medical Reporting and `?v=39` Canary mobile changes;
  `AGENTS.local.md` policy 8 added and committed. 7. Session `HANDOVER.md` files
  written in all three sessions (`medical-top-angle-2027-01-02`,
  `canary-mob-bright-act1-2027-01-02`, `canary-mob-bright-act2-2027-01-02`) and
  master `~/.cache/heathandcity-hero-assets/sessions/LATEST_HANDOVER.md` updated
  with full chain IDs, SHA-256 hashes, measurements and policy 8 rules.

### Active Hero Plate Session Pointer (updated 2 January 2027)

The sessions active in this commit are complete and installed:

- Medical Reporting Act 1 top angle / proportion / solid strip:
  `~/.cache/heathandcity-hero-assets/sessions/medical-top-angle-2027-01-02/` —
  final installed master `turn13_conversation_0.png` (SHA-256
  `4c3402940e18c47f…`, chain `1 → 5 → 6 → 11 → 13`), installed desktop `?v=44`.
  Master installed and approved; next edits on this plate must chain from Turn
  13 (active approved turn) or a newer approved branch, never from rejected Turn
  3. - Canary Wharf mobile brightness relight Act 1: `~/.cache/heathandcity-hero
  -assets/sessions/canary-mob-bright-act1-2027-01-02/` — final installed master
  `turn07_conversation_0.png` (SHA-256 `2207a5101ac1d75d…`, chain `1 → 5` note:
  chain `1 → 2 → 5 → 6 → 7`), installed mobile `?v=39`. - Canary Wharf mobile
  brightness relight Act 2: `~/.cache/heathandcity-hero-assets/sessions/canary-m
  ob-bright-act2-2027-01-02/` — final installed master
  `turn02_conversation_0.png` (SHA-256 `888701ce6ae7bb69…`, chain `1 → 2`),
  installed mobile `?v=39`.

Older session folders (`canary-cw-inside-2027-01-01`,
`canary-multiturn-2027-01-01`, etc.) are historical archives whose outputs are
already installed; do not branch from their superseded `interaction_id`s for
current scene changes without first verifying against the current master.
Standing resume log:
`~/.cache/heathandcity-hero-assets/sessions/LATEST_HANDOVER.md`.


---

## Rebuild record — Medical Reporting MOBILE Act 1 sunrise glow fix (`?v=45`,

Date: 2 January 2027.

Operator reports (verbatim):

- - *"On the white box for the surgery example there is a similar glow to the
  led along the top line of the box in act 1"*

- *"It's a sunrise effect at the top horizontal edge that hums in tune with the
  led. Which is obviously wrong. Remove that glow."*

- *"Note that this only appears on the mobile version. The desktop version is
  fine."*

Root cause (proven on production MP4 pixels and in `_apply_box_glow` code): 1.
All earlier Medical Reporting LED and strip fixes on 2 January 2027 were run
with `--desktop-only`, so mobile stayed on `hero-harley-street-mobile.mp4?v=18`
— encoded on **31 December 2026** before `led_glow_style: "pinpoint"` was added
to `harley-street-clinic`. On `?v=18` the mobile MP4 used legacy `"halo"` glow
in `_apply_box_glow`, which draws a wide warm amber ellipse around `box_px`
(`fill=(245, 162, 16, 165)`, radius `36 * gs`, blur `36 * gs`) with a
rounded-rectangle cutout inside the box. The cutout's border leaves a bright
amber arc hugging the outside of the box's top line (`by0`) that brightens and
dims in exact rhythm with the LED (`_opening_glow` `double_swell` curve).
Simulated `pinpoint` glow changed only 770 pixels around the strip LED at
540×960 (0 in the top band), whereas legacy `halo` changed 85,424 pixels
including **8,437** in the top band. 2. The old mobile master
(`harley_street_clinic_hw_mob_4x.png`) also still had two LEDs (a cream-panel
dot at logical (434.8, 1130.5) and an elongated vertical slit on the strip at
(507.5, 1133)), and `mob_hw_led` pointed at the **cream-panel** dot `(434.65,
1134.41)` — so the mobile glow drew a large pulsing amber blob on the cream
panel too. 3. Desktop (`?v=44`) was already fine because it was rebuilt with
`pinpoint` glow and the clean desktop master. Android Chrome cached `?v=18`
aggressively, so a phone hard refresh on the same URL would not fix the
underlying `?v=18` artefact — changing `?v=` and rebuilding mobile was required.

Mobile Act 1 master replacement (policy 7, Google direct Nano Banana 3
`converse`): - Session folder:
`~/.cache/heathandcity-hero-assets/sessions/medical-mob-top-glow-2027-01-02/` -
Promoted candidate: `turn02_conversation_0.png` (`1530×2720` native 2K `9:16`,
`role: conversation`), SHA-256
`6f490dbbdcb00c09e8d3dfde6f30a378df1c0732456210ba317718428fafa95c` (full hash
verified equal to installed master `~/.cache/heathandcity-hero-assets/upscaled_4
x/harley_street_clinic_hw_mob_4x.png`). - Lineage chain: `1 → 2` (Turn 1 root
anchor `conversation` of the mobile master via `--ref-image`; Turn 2 `converse`
chained to Turn 1 via wire-verified `previous_interaction_id` with a visual
`--ref-image` guide; later Turns 3 and 4 branch from Turn 2 and are NOT in Turn
2's ancestry). Active approved turn = Turn 2. - Critic and lineage gate: 3
critic ACCEPTs recorded via `record-critic` on exact Turn 2 SHA-256
(`ses_d2bd3416affe6iQ3t3IwswyQ4r`, `ses_d2bd34164ffeP8VsUtx3atJx58`,
`ses_d2bd34163ffe7RpkbRxYW8Icnf`); `scripts/verify_hero_lineage.py` exited
**0**. Master installed byte-identically (unlink-then-copy if symlink; SHA-256
verified). Original mobile master and `?v=18` MP4 backed up in
`~/.cache/heathandcity-hero-assets/upscaled_4x_bak_med_mob_glow_2027_01_02/`. -
Candidate measurements: cream front panel 100% blank (zero amber pixels and no
ghosting at old (434.8, 1130.5)); one round amber bead on the right metallic
strip at logical `(508.94, 1132.59)` (FWHM 4.94×4.94 logical px — round, no
slit). `top_strip_mae` against `harley_street_clinic_mobile_4x.png` = **43.176**
(≥20 gate). Geometry NCC vs old master 0.86–0.97 at <0.5 logical px.

Mobile constants synced: -
`TWO_SHOT_SCENES["harley-street-clinic"]["mob_hw_box"]` = **`(222.85, 741.18,
533.65, 1200.21)`** (was `(220.13, 739.31, 536.29, 1210.13)` which slightly
overhung into the bottom shadow) → width 41.11%, height 34.15%, centre x 50.03%,
top 55.15%, bottom 89.30% (passes native mobile gates 35–80%w, 13–36%h, 45–55%
centre, top ≤76%). - `TWO_SHOT_SCENES["harley-street-clinic"]["mob_hw_led"]` =
**`(508.94, 1132.59)`** (was `(434.65, 1134.41)` on the cream panel) — strictly
inside `mob_hw_box` on the strip LED. -
`ACT1_MOBILE_BOX_TOP_MP4["harley-street-clinic"]` in `js/app.js` = **`529.41`**
(`round(741.18*960/1344, 2)`). Push-in remains bottom-anchored (`cy_frac =
0.72224 > 0.5652`); JS minus builder top is −0.0046 MP4 px at push 0, 0.5 and
1.0. - Glow stays `led_glow_style: "pinpoint"`, `led_ripples` False (`cue_tone`
`"dark"`, `cue_scrim` 0). Desktop constants (`hw_box`, `hw_led`,
`ACT1_DESKTOP_BOX_TOP_MP4` 620.7) untouched.

Rebuild and verification: - Sequential `python3 scripts/build_hero_demo.py
--scene harley-street-clinic --mobile-only` (no parallel edits). Desktop MP4
`img/hero-harley-street-desktop.mp4` SHA-256 verified **bit-identical** before
and after (`ce3d9abde13c1d59…`, still `?v=44`). - Mobile MP4
`img/hero-harley-street-mobile.mp4`: **713,864 bytes** (0.71 MB), duration
**9.500000 s** (mobile builder's current `harley-street-clinic` mobile duration
— Act 1 push-in, whip-pan, wake, UI query and 9.5 s film runtime verified by
full decode and `verify_hero_image_consistency.py`), `mob_crf` 20, poster
`hero-harley-street-poster-mobile.webp` 26,850 bytes. - Encoded mobile MP4
pixels verified directly across all 80 Act 1 frames: mean `R-B` difference
between MP4 and the clean master in the 20-pixel band just above the box top
(excluding stem) stays in **[-0.26, +0.20]** (zero sunrise glow — legacy `halo`
had strong pulsing positive excess there); zero amber glow cluster on the cream
front panel; single amber cluster only on the metallic strip around
`mob_hw_led`. - Critic 2's builder-overlay simulation: cue text and rule sit
9.41 MP4 px above the 529.41 box top, wall-to-ink contrast 9.47:1 nominal
(8.58:1 measured dark text). - Live Chromium test on an Android Pixel 7 viewport
(412×915 CSS px, DPR 2.625, mobile UA) loaded
`hero-harley-street-mobile.mp4?v=45` at `t = 0.4, 1.2, 2.2, 3.1` s and
confirmed: no glow along the top line, no cream-panel glow, one crisp glowing
dot on the metallic strip, and legible headline/callout. - Cache tags:
`harley-street-clinic` `mobilePoster` and `mobileVideo` bumped to fresh
**`?v=45`** (was `?v=18` — guaranteed cache miss on Android phones);
`desktopPoster`/`desktopVideo` stay `?v=44`; `js/app.js` script tag bumped to
`?v=20270102h`.

---

## Rebuild record — Morning Briefing mobile Act 1 brightness (`?v=46`)

Date: 2 January 2027.

Operator instruction (verbatim): *"I think the morning briefing act 1 device
mobile image needs to be brighter too."* Desktop Morning Briefing Act 1 was not
flagged by the operator and is left completely unchanged (`?v=36`,
`led_glow_style` default `"halo"` on desktop preserved,
`ACT1_DESKTOP_BOX_TOP_MP4` `824.29` unchanged).

Measured defect on the old mobile master (`mayfair_evening_hw_mob_4x.png`):
under the bright silver lid, the dark ribbed front grille had mean luminance
**13.8** and median **15.3** (`p10` 1.0 out of 255) — effectively black on a
phone at 50% brightness.

Master regeneration on Google direct Nano Banana 3 (`scripts/nb_hero_session.py
converse`, policy 7 — master PNG is exact model output, zero Python
compositing): session `mayfair-mob-bright-act1-2027-01-02`. Turn 1 root anchor
(`1530×2720` native 2K `role: conversation` via `--ref-image`); Turn 2
`converse` relight from 1; Turn 3 relight from 2; Turn 6 `converse`
material-finish brightening (`medium` thinking) chained to approved Turn 3.
Promoted master `turn06_conversation_0.png` (`1530×2720`, `role: conversation`),
full SHA-256 `915224055e157ac4266276b806a3ebe69b758218b6cb2f850d76d702a8279cb0`.

Lineage chain: `1 → 2 → 3 → 6` — all `role: conversation`, HTTP 200,
`request_settings.previous_interaction_id` on the wire verified on every
non-root step, `rejected_interaction_ids` empty, sibling branches Turns 4 and 5
(off Turn 3) excluded from ancestry. Active approved turn = Turn 6. Method
lesson: pure lighting/relight prompts protecting black hardware albedo stalled
the front grille at mean luminance ~35.8; framing it as a material finish change
to warm graphite-pewter anodised metal with a painted material-tone
`--ref-image` guide lifted it cleanly.

Critics and lineage gate: 3 critic ACCEPT votes recorded on exact Turn 6 SHA-256
(`ses_d2bc2d8afffe12lKHfrNSdCVgb`, `ses_d2bc2d8acffeOOHxA52rZeU94A`,
`ses_d2bc2d8aeffey3oWwg2nFLCIHL`); `scripts/verify_hero_lineage.py` exited
**0**. Installed byte-identically to
`~/.cache/heathandcity-hero-assets/upscaled_4x/mayfair_evening_hw_mob_4x.png`
(SHA-256 verified equal; old master and MP4 backed up in `~/.cache/heathandcity-
hero-assets/upscaled_4x_bak_mayfair_mob_bright_2027_01_02/`).

Mobile constants and mobile-only glow: `mob_hw_box` stays `(84.74, 867.35,
671.49, 1165.56)` (pixel-aligned old → candidate; native gates width 77.61%,
height 22.19%, centre x 50.02%, top 64.53% all pass). `mob_hw_led` updated from
`(594.91, 1004.66)` to exact measured centroid **`(595.11, 1003.09)`** (inside
`mob_hw_box`). `ACT1_MOBILE_BOX_TOP_MP4["mayfair-evening"]` stays **`619.54`**
(`round(867.35*960/1344, 2)`); push-in bottom-anchored (`cy_frac` 0.7563 >
0.5652, JS minus builder top <0.005 MP4 px at push 0, 0.5 and 1.0).

To prevent the legacy `"halo"` box-backlight ellipse and ripple rings from
drawing a glowing arc along the top line of the mobile box (measured on Mayfair
mobile: `"halo"` changed 63,231 px including **16,429** in the top band, max
diff 59), added optional mobile-only keys `mob_led_glow_style` and
`mob_led_ripples` in `comp_hw_mob` of `scripts/build_hero_demo.py` (defaulting
to `led_glow_style` and `led_ripples` so other scenes and desktop are
bit-identical unless set) and set `"mob_led_glow_style": "pinpoint"` and
`"mob_led_ripples": False` on `TWO_SHOT_SCENES["mayfair-evening"]`. Verified:
mobile `pinpoint` changes only 367 px around the LED with **0** px in the top
band, and desktop `led_glow_style` on `mayfair-evening` remains unset (default
`"halo"`).

Rebuild and verification: sequential `python3 scripts/build_hero_demo.py --scene
mayfair-evening --mobile-only` (`mob_crf` 20). Both
`hero-mayfair-evening-desktop.mp4` and
`hero-mayfair-evening-poster-desktop.webp` SHA-256 verified **bit-identical**
before and after (desktop `?v=36` untouched). Encoded mobile MP4
`img/hero-mayfair-evening-mobile.mp4`: **1,092,960 bytes** (1.09 MB), duration
**9.500000 s**, MP4 SHA-256
`b89423e8115709111443e7c51026288f17ad83faa803f9bb0e958aa19f2ede05`; poster
`hero-mayfair-evening-poster-mobile.webp` 60,172 bytes. Measured on encoded MP4
pixels: Act 1 frame mean luminance **87.5–88.8** (median **80.5–86.2**) and
front grille mean luminance **51.7** / median **58.3** (up from 13.8 / 15.3).
`top_strip_mae` = 35.869 (≥20 gate).

Live mobile Chromium verification on `?v=46` at `t=1.20` and `t=2.40` (with
simulated 50% linear-backlight previews): ribbed grille and lower slot band
clearly legible at 50% brightness, one pin-point LED glowing on the front-right
of the grille with no top-line halo or ring ripple, callout and headline clear
of the lid. Mobile poster and video URLs bumped to fresh **`?v=46`** (`?v=18`
was the old tag and `?v=44/45` are used by `harley-street-clinic`); `js/app.js`
script tag bumped to `?v=20270102i`.

---

## Rebuild record — Lease Archive brushed-silver proportions (`?v=47`/`?v=48`)

Date: 2 January 2027.

Operator instructions (verbatim): (1) *"The silver device on the lease archive
mobile act 1 image has an unnatural plain white triangle along to top."* (2)
*"Also I think that all images of the devices look too featureless, and
unnaturally plain. I understand that plain brushed steel devices such as mac
studios exist but without logos they look too plain. so perhaps some features
can be added. Look at example brushed steel devices and add sensible features.
Also make sure that the device proportions are correct between act 1 and act
2."* (3) Scope clarification: *"This is specifically regarind the lease archive
devices, the other devices look fine."* (4) Double-check instruction: *"Can you
double check the proportions for the devices across all acts both mobilel and
desktop"* and *"Have an agent critique the proportions as there appears to be 2
different paid of sizes that are masked by the fact that your vision can't do
edge detection on the 2d surfaces."*

Industrial design research (real brushed-aluminium compact workstations — Mac
Studio and Mac mini M4): downloaded CC-licensed real photographs from Wikimedia
Commons as design/material `--ref-image` references only
(`Mac_Studio_(2022)_front.jpg` CC BY-SA 3.0 by Yasu, `MacMiniM4.jpg` CC BY-SA
4.0, `Mac_mini_2024_(cropped).jpg` CC BY 4.0 by Seasider53, plus rear cooling
hole detail CC BY 2.0 by Paul Hudson; provenance JSONs saved alongside
downloads). Chosen unbranded feature set: satin brushed silver lid (no logo, no
white polygon facet), precision lid parting seam, two vertical USB-C ports plus
one horizontal SD card slot on front-left (measured on final plates: USB-C
~4.7–5.2% of front width, SD ~13%), precision intake louvre base band and one
small round amber LED on front-right.

Forensic CV proportion audit findings and correction: first candidate set
(`hamp-feat-*-2027-01-02`) was audited by an independent Forensic CV agent using
native-resolution Canny/Hough line detection plus perpendicular Sobel sub-pixel
refinement (never using `box` constants in ratios). That audit PROVED **two
different chassis size pairs** — desktop pair `FbH/Fw` ~0.39–0.44 (`H/W` 3D fit
0.438) vs mobile pair `FbH/Fw` ~0.32–0.335 (`H/W` fit 0.350), a 23–25% true 3D
height split **masked by 2D bounding `W/H`** (`2.07` vs `2.27`, only ~10% apart)
because lid-view depth differed with camera elevation. Fix: generated all four
plates from **one pinhole-projected 3D cuboid model** shared across desktop and
mobile target rectangles. On the resulting `hamp-canon-*-v2` set, `deskA1`,
`mobA1` and `deskA2` matched while `mobA2` `turn02` was a +30–41% `FbH/Fw`
outlier — rejected (never in final ancestry) and regenerated from Turn 1
anchored to CV-verified `mobA1` device photo, producing `turn03` (chain `1 → 3`,
`FbH/Fw` 0.257 vs `deskA2` 0.257, outer-width body share 0.231 vs 0.236).
Forensic verdict: **PASS (one chassis)**.

Final installed masters (all `role: conversation` from Google direct Nano Banana
3 `converse` via `nb_hero_session.py`, wire-verified `previous_interaction_id`,
zero Python compositing, installed byte-identically with SHA-256 verified):
`hampstead_garden_hw_hero_4x.png` = `hamp-canon-desk-a1-v2-2027-01-02/turn02`
(`5440×3060`, chain `1 → 2`, SHA-256
`80fc86e853861d1ba068a15116c643ade396523ca3c45424cc05aa94ea31850a`);
`hampstead_garden_desktop_4x.png` = `hamp-canon-desk-a2-v2-2027-01-02/turn02`
(`5440×3060`, chain `1 → 2`, SHA-256
`0382c425fef57234700eb28948abc21bc038b4b83c96a4013192ad587ceb9255`);
`hampstead_garden_hw_mob_4x.png` = `hamp-canon-mob-a1-v2-2027-01-02/turn02`
(`1530×2720`, chain `1 → 2`, SHA-256
`7ffa6a4a3c639e94c4a1e9b5bcf3ebc997bbd1cafecc6cc7cf5a840296fbdc70`);
`hampstead_garden_mobile_4x.png` = `hamp-canon-mob-a2-v2-2027-01-02/turn03`
(`1530×2720`, chain `1 → 3` — rejected Turn 2 excluded, SHA-256
`dc46644d66f5f646ee71fe6196a1ddf9ac8060ecc6eecac99cb42159ab1fe743`). Each passed
`verify_hero_lineage.py` exit **0** with 3 distinct critic ACCEPTs recorded on
its exact SHA-256 (`ses_d2b633262ffe0dlRtcDSK47Yzj`,
`ses_d2b633261ffeCk0MZJtQqSX22X`, `ses_d2b633260ffeBnT0EJCNYJVPFI`). Backups of
pre-change masters and MP4s in
`~/.cache/heathandcity-hero-assets/upscaled_4x_bak_hamp_features_2027_01_02/`.

Constants synced: `hw_box` `(506.45, 485.95, 835.75, 644.58)` (`24.54%w ×
20.98%h`, cx `49.96%`, top `64.28%`, bottom `85.26%`), `hw_led` `(808.9,
580.6)`, `ACT1_DESKTOP_BOX_TOP_MP4` **`925.62`** (Python `round(485.95*1440/756,
2)` — initial hand-rounded `925.34` caught by 2 critics and corrected before
install); `mob_hw_box` `(138.95, 961.43, 615.71, 1210.8)` (`63.06%w × 18.55%h`,
cx `49.91%`, top `71.53%`), `mob_hw_led` `(578.0, 1100.3)`,
`ACT1_MOBILE_BOX_TOP_MP4` **`686.74`**; `desk_box` `(875.32, 528.53, 1048.43,
614.89)`, `desk_led` `(1024.4, 584.4)`; `mob_box` `(476.2, 995.2, 610.0,
1080.1)`, `mob_led` `(597.4, 1056.7)`. `desk_scr` `(498.0, 333.0, 843.0, 529.0)`
and `mob_scr` `(108, 679, 646, 982)` verified unchanged and exact for UI paste.
Recalibrated `ACT2_KEYBOARD_MOUSE["hampstead-garden"]` tight on-object ROIs so
old mobile mouse ROI no longer sits on keyboard keys (verified on pixel grids).
Push-in verified bottom-anchored throughout with JS-vs-builder divergence
`<0.005` px.

Rebuilds and budgets: sequential `build_hero_demo.py --scene hampstead-garden`
(desktop and mobile in one sequential job, plus desktop re-run after CRF fix).
Caught duplicate `desk_crf` key (`27` overriding `31` in the same dict) —
removed duplicate so `desk_crf` 31 takes effect: desktop MP4
`hero-hampstead-garden-desktop.mp4` is **2,633,537 bytes** (2.63 MB < 3.5 MB
budget; was 4.37 MB at CRF 27 with sharper garden/port detail), duration
**9.833333 s**; mobile MP4 `hero-hampstead-garden-mobile.mp4` is **2,191,486
bytes** (2.19 MB), duration **9.500000 s**, `mob_crf` 20. `zoom_sharpen_strong`
True and `smooth_zoom` True preserved.

Offline gates added in `scripts/verify_hero_image_consistency.py`:
`check_hampstead_act_pair_proportions(builder, assets_dir)` locks
`hw_box`/`desk_box`/`mob_hw_box`/`mob_box` to the Forensic-CV-audited tuples
(tolerance 0.6 logical px), checks 2D `W/H` parity (≤12% desktop, ≤25% mobile
elevation difference) and LED containment. Verified live in Chromium desktop
(1920×930) and mobile (390×844) on `?v=47` and `?v=48`. Bumped desktop
poster/video to fresh **`?v=47`** (from `?v=39`) and mobile to fresh **`?v=48`**
(from `?v=18`); `js/app.js` script tag bumped to `?v=20270102j`.

Scope discipline: the other four scenes (`city-office`, `canary-wharf-night`,
`mayfair-evening`, `harley-street-clinic`) were not touched by this commit; the
cross-scene proportion audit and fixes for them run next per operator's
follow-up instruction.

---

## Rebuild record — Cross-scene proportion fixes (`?v=50`, `?v=51`, `?v=49`)

Date: 2 January 2027.

Operator instruction (verbatim): after Lease Archive (`hampstead-garden`)
shipped on `?v=47` /`?v=48` (commit `771b055` ), *"Once finished do the same
anylsis on the other devices and fix any ratio issues."* Follow-up: *"Once
finished update the rules and documentation."* Scope: run the same native-pixel
edge-detection proportion analysis across `city-office` , `canary-wharf-night` ,
`mayfair-evening` and `harley-street-clinic` (desktop Act 1 vs Act 2, mobile Act
1 vs Act 2, and cross-form-factor check) and fix confirmed ratio/LED/geometry
defects, updating all rules and documentation in the same commit.

Method and cross-checks (avoiding false positives): native-pixel Canny/Hough +
sub-pixel Sobel line fits with sloped-seed constrained intercepts, read-verified
on 1:1 native edge overlays; interior planar-feature ratios immune to lid depth
(City vent grille black-slit envelope `H/W` , Canary louvre band `H/W` );
warm-pixel connected-component LED counting (`R−B` and `R` thresholds) for LED
count and exact centroids; full-lid homography 3D back-projection with `f`
sensitivity sweeps (`f` 800–3500 logical px, rejecting AI lids that fail
rectangle closure) and front-rectangle reprojection error ≤2 px; plus an
independent Visual Proportion Critic on equal-outer-width matched-baseline
sheets and tight on-object overlay checks of `ACT2_KEYBOARD_MOUSE` . Oblique
camera yaw compresses projected `Wf` and inflates `Hb/Wf` while `Hb/W_outer`
stays constant — this prevented false regeneration of Harley's yawed plates.

Audit findings per scene: (1) `city-office` — desktop Act 1/Act 2 and Act 1
mobile clean (`Hb_seam/Wf` D-A1 0.222–0.238, D-A2 0.238, M-A1 0.237); mobile Act
2 was a genuine outlier (`Hb_seam/Wf` 0.275 = +16%, grille black-slit `H/W`
0.534 vs 0.440–0.466). Also `MOB_LED` (565.27, 1074.21) sat above the real LED
bead and `ACT2_KEYBOARD_MOUSE` ROIs were false passes. (2) `canary-wharf-night`
— all four master PNGs match (`H_seam/W` desktop 0.472/0.468, mobile
0.514/0.504) so no Canary master was regenerated, but mobile Act 1 `mob_hw_box`
(149.22, 888.92, 588.99, 1181.44) was stale (left x=149.22 sat on window
mullions/desk 33 px left of true box x=182, top 888.92 sat 51 px above lid back
940.0), which made the baked `LOCAL AI` cue overlap the box and
`ACT1_MOBILE_BOX_TOP_MP4` `634.94` sit on the lid rather than above it; plus
`ACT2_KEYBOARD_MOUSE` mob `wood_ref` touched the monitor stand. (3)
`mayfair-evening` — proportions clean once yaw and wide-angle perspective are
accounted for (telephoto `f≥1800` lid-homography `D/W` figures fail rectangle
closure on AI lids and were discarded); masters and films untouched; only
`ACT2_KEYBOARD_MOUSE` desk/mob ROIs recalibrated. (4) `harley-street-clinic` —
chassis proportions clean once yaw is accounted for (`Hb/Wo` 1.44–1.57 across
all 4), but live mobile Act 2 master had two baked amber lights (extra dot at
logical (544.0, 1067.4) on cream panel plus groove LED at (564.6, 1068.0)) with
`mob_led` (544.0, 1064.0) pointing at the extra dot.

Master replacements installed (byte-identical `shutil.copy2` after unlinking any
symlinks and after `verify_hero_lineage.py` exit 0; SHA-256 of installed master
equals session PNG SHA-256; backups in
`~/.cache/heathandcity-hero-assets/upscaled_4x_bak_crossscene_prop_2027_01_02/`
): (a) `city_office_mobile_4x.png` =
`city-prop-mob-a2-v2-2027-01-02/turn02_conversation_0.png` (`1530×2720`, chain
`1 → 2` , `role: conversation` , SHA-256
`b373a34aa5e670af0adaa5320259a0e325b6fa1cf53e010de30a4504bd8d5105` , 3 critic
ACCEPTs from `ses_d2b13762effesx97WMGgqD1YqQ` , `ses_d2b137629ffe7JDfw2bIB8ByGJ`
, `ses_d2b137628ffe5GrP94oZvLL0hL` ; sky MAE vs live 0.66, outside-box MAE 0.96
with 0% pixels Δ>25). (b) `harley_street_clinic_mobile_4x.png` =
`harley-ledfix-mob-a2-2027-01-02/turn03_conversation_0.png` (`1530×2720`, chain
`1 → 2 → 3` , `role: conversation` , SHA-256
`4cdc11635fba30c85a5d0b1537d0fe06a53e459e09467462391c8897709362f0` , 3 critic
ACCEPTs from `ses_d2b1f5c4bffe2L7C2MYugyUoLq` , `ses_d2b1f5c4affe90gf3E2W1vzn7D`
, `ses_d2b1f5c49ffemfeln9sxASzr9f` ; single round groove LED at (564.28,
1067.93)). Superseded branches never chained into installed ancestry:
`city-prop-mob-a2-2027-01-02` Turn 2 (close-in sky drift) marked `reject` via
`nb_hero_session.py reject` (zero critic votes on it);
`harley-ledfix-mob-a2-2027-01-02` Turn 2 (elongated capsule LED, superseded by
Turn 3) not marked rejected so Turn 3's `1 → 2 → 3` chain stays clean (zero
REJECT critic votes on Turn 2).

Constants synced in `scripts/build_hero_demo.py` , `scripts/hero_scenes.py` and
`js/app.js` : City `MOB_BOX` (523.5, 1027.0, 733.5, 1097.0) and `MOB_LED`
(560.12, 1081.09) (`MOB_SCR` unchanged (217.41, 865.69, 508.45, 1013.93); City
`hw_box` /`mob_hw_box` unchanged so `ACT1_DESKTOP_BOX_TOP_MP4` `973.18` and
`ACT1_MOBILE_BOX_TOP_MP4` `680.9` unchanged). Canary `TWO_SHOT_SCENES`
`canary-wharf-night` `mob_hw_box` = (182.0, 940.0, 589.0, 1166.0) (`mob_hw_led`
(451.72, 1029.94) unchanged), `ACT1_MOBILE_BOX_TOP_MP4` = `671.43` (exact
`round(940.0*960/1344, 2)` ). Harley `NEW_SCENES` `harley-street-clinic`
`mob_led` = (564.28, 1067.93) (`mob_box` unchanged (506, 961, 571, 1080);
`ACT1_MOBILE_BOX_TOP_MP4` `529.41` unchanged).

`ACT2_KEYBOARD_MOUSE` full recalibration (checker-only — `grep` proved it is
consumed solely by `scripts/verify_hero_image_consistency.py` and never by
`build_hero_demo.py` rendering, so desktop MP4s and desktop `?v=` tags are
unchanged): City desk `keyboard` (545,646,775,692) / `mouse` (806,649,870,690) /
`wood_ref` (432,626,520,644) (floors 22.0/16.0/1.40); City mob `keyboard`
(305,1110,478,1152) / `mouse` (490,1122,533,1158) / `wood_ref`
(172,1082,268,1098) (22.0/18.0/1.40); Canary mob `keyboard` (112,1098,354,1136)
/ `mouse` (416,1108,462,1144) / `wood_ref` (140,1152,340,1168) (25.0/20.0/1.35);
Mayfair desk `keyboard` (550,583,776,599) / `mouse` (807,585,837,601) /
`wood_ref` (370,582,470,602) (20.0/16.0/1.25); Mayfair mob `keyboard`
(245,1116,488,1144) / `mouse` (497,1120,533,1144) / `wood_ref` (25,1110,95,1160)
(20.0/14.0/1.25); Harley desk `keyboard` (514,619,802,640) / `mouse`
(847,621,893,644) / `wood_ref` (540,649,800,660) (25.0/16.0/1.25); Harley mob
`keyboard` (178,1090,492,1110) / `mouse` (541,1095,593,1118) / `wood_ref`
(96,1092,158,1116) (25.0/15.0/1.25). Canary desk and Hampstead desk/mob ROIs
(already verified on-object) unchanged.

Offline checker enhancements in `scripts/verify_hero_image_consistency.py` : (1)
`check_act2_keyboard_and_mouse_rule` now requires `wood_ref` inside frame and
pairwise disjoint with `keyboard` , `mouse` , `box` and `scr` (previously
`wood_ref` had zero non-overlap checks, letting Canary's `wood_ref` touch the
monitor stand pass) and adds `min_mouse_vs_ref_ratio` (default `1.2` ) requiring
`mc >= rc * min_mouse_vs_ref_ratio` so a `mouse` ROI sitting on bare wood fails.
(2) New `check_cross_scene_mobile_geometry_locks(builder)`
(`VERIFIED_MOBILE_GEOMETRY_LOCKS` table) locks City `MOB_BOX` /`MOB_LED`, Harley
`mob_box` /`mob_led` and Canary `mob_hw_box` /`mob_hw_led` to the CV-audited
tuples within ±0.6 logical px.

Sequential rebuilds (single scene each, `--mobile-only` , never parallel with
edits): `build_hero_demo.py --scene city-office --mobile-only --jobs 1` (11.9 s)
→ `hero-office-mobile.mp4` **1,356,476 bytes** (1.356 MB), duration **10.375
s**, `mob_crf` 20, poster `hero-office-poster-mobile.webp` 79.7 KB;
`--scene canary-wharf-night --mobile-only --jobs 1` (18.7 s) →
`hero-canary-wharf-mobile.mp4` **1,234,591 bytes** (1.235 MB), duration
**9.791667 s**, `mob_crf` 26, poster 111.2 KB;
`--scene harley-street-clinic --mobile-only --jobs 1` (17.9 s) →
`hero-harley-street-mobile.mp4` **730,927 bytes** (0.731 MB), duration **9.500
s**, `mob_crf` 20, poster 26.2 KB. SHA-256 comparison of all 10 MP4s against
pre-build snapshot (`/tmp/opencode/pre_release_mp4_sha256.json`) proved ONLY the
three target mobile MP4s changed — every desktop MP4 and Mayfair/Hampstead
mobile MP4 is byte-identical.

Cache-bust tags (`index.html` and `js/app.js` ): City mobile `srcset` (line
293), `<source>` (line 316), `mobilePoster` (line 332) and `mobileVideo` (line
334) bumped from `?v=32` to fresh **`?v=50`** (City desktop stays `?v=38` );
Canary mobile `mobilePoster` /`mobileVideo` bumped from `?v=39` to fresh
**`?v=51`** (desktop stays `?v=37` ); Harley mobile `mobilePoster`
/`mobileVideo` bumped from `?v=45` to fresh **`?v=49`** (desktop stays `?v=44`
). `js/app.js` `fallbackScene` mobile poster/video bumped to `?v=50` and
fallback desktop aligned to live `?v=38` . `js/app.js` script tag bumped once to
**`?v=20270102k`** (`index.html` line 1770).

Verification evidence: (a) `verify_hero_lineage.py` exit **0** on both installed
new masters before installation (3 distinct critic ACCEPTs on exact SHA-256,
zero REJECT votes). (b) `verify_hero_image_consistency.py` **`RESULT: PASS`**
and `verify_site.py` pass, `verify_no_private_data.py` clean.
(`scripts/verify_legal_compliance.py` is an external backend script that fails
on this machine independent of this commit: it hard-codes `~/practice-vault`
which does not exist here — repository is at `~/datavault` — and when pointed at
`~/datavault` flags backend string conventions in `datavault` code untouched by
this website repo; documented in `STATUS.md` item 156.) (c) Encoded MP4 pixels
decoded directly with `ffmpeg` and inspected via `read` : City mobile Act 2 slim
box with LED glow centred on physical bead above button (no box-top arc),
skyline intact; Canary mobile Act 1 `LOCAL AI · OFFLINE` legible above lid at
push 0 and at push-in hold (`t=1.6 s`) with pinpoint glow on LED only; Harley
mobile Act 2 single groove LED glow on cream tower with blank cream front panel,
clean Act 1, UI/keyboard/mouse intact. (d) Live Chromium local HTTP Range server
checks at `1920×930` desktop (serving `?v=38` , `?v=37` , `?v=44` ) and
`390×844` mobile plus Pixel 7 `412×915` Android user-agent mobile (serving
`?v=50` , `?v=51` , `?v=49` ) — all expected `?v=` URLs loaded, zero horizontal
overflow, headline tracking cleanly above callouts.

Active session and handover pointers: installed candidates' session directories
under `~/.cache/heathandcity-hero-assets/sessions/` are
`city-prop-mob-a2-v2-2027-01-02/` (`HANDOVER.md` present, active approved = Turn
2), `harley-ledfix-mob-a2-2027-01-02/` (`HANDOVER.md` present, active approved =
Turn 3, chain `1 → 2 → 3` ), and master
`~/.cache/heathandcity-hero-assets/sessions/LATEST_HANDOVER.md` updated with
this release and full next steps.

---

## Rebuild record — Mobile `smooth_zoom` anti-aliasing fix (`?v=54` Canary,
`?v=55` Hampstead)

Date: 2 January 2027.

Operator reports (verbatim): (1) *"On some of the mobile images for the devices
I can see 'tears' or jagged edges on diagonal lines on the edges of the
devices."* (2) *"I can see this on the canary wharf device."* (3) *"And the
garden background where the door are open."*

Root cause: not the master PNGs (verified clean at native 1:1) and not ffmpeg
x264 encoding — it was `_crop_resize_float` in `scripts/build_hero_demo.py`,
which used `Image.transform(AFFINE, BICUBIC)` on `smooth_zoom` scenes
(`canary-wharf-night` and `hampstead-garden`, both of which use `smooth_zoom`
on mobile Act 1 and Act 3). Pillow's `Image.transform` point-samples at output
pixel centres without an area filter and does not support `Resampling.LANCZOS`;
minifying a `1530×2720` master to `540×960` (2.83× downscale at push start,
still ~2.47× at full push) turned smooth diagonal lid edges (Canary) and open
Crittall door diagonal mullions / garden lines (Hampstead) into blocky staircase
tears. Verified by 5× NEAREST side-by-side comparison of synthetic and real
master crops: bare `Image.transform` had staircase teeth while Lanczos
area-footprint resampling was smooth. Also ruled out
`Image.resize(..., box=(float...))` because Pillow converts float `box` bounds
to integers (verified: ten `0.1 px` box origin steps produced zero sub-pixel
motion, jumping 1 px every 10 steps — would cause lateral wobble/judder).

Fix implemented in `scripts/build_hero_demo.py` (renderer only — zero master PNG
edits): (a) new `_get_half_lanczos_master(im)` builds and thread-safely caches a
half-resolution (`width//2 × height//2`) `LANCZOS` pre-filtered plane on
`im.info` under `_CACHE_LOCK`; (b) `_crop_resize_float(..., anti_alias=False)`
gains `anti_alias=True` path that transforms from that half-size plane into a
`2×` supersampled output (`2*out_w × 2*out_h`) via
`Image.transform(AFFINE, BICUBIC)` with scale `a = (cw/2)/(2*out_w)` and exact
offset `tx = vx0/2, ty = vy0/2` — calibrated on 2-px step lines to `0.000 px`
phase error and `500.000 px` exact spacing — then downsamples 2× via
`up.resize((out_w, out_h), LANCZOS)`. From the half-size plane every frame step
is pure magnification (`>= 1.23×` across full push 0..1), so point-sampled
BICUBIC cannot alias. (c) Mobile `smooth_zoom` call sites in `comp_hw_mob`
(mobile Act 1) and `comp_room_mob` (mobile Act 2/3 glide) pass `anti_alias=True`
with per-crop cache `mob_aa_base_cache` pre-warmed in parallel via
`ThreadPoolExecutor(max_workers=4)` in the main thread before compositing,
keeping callout, glow, UI and frame blending strictly sequential and
deterministic. Desktop `smooth_zoom` calls keep `anti_alias=False` unchanged.

Scope and backups: backups of pre-fix Canary and Hampstead mobile MP4s/posters
saved to
`~/.cache/heathandcity-hero-assets/upscaled_4x_bak_mobile_aa_tears_2027_01_02/`
. Masters SHA-256 verified identical before and after rebuild (`masters changed:
[]`). Sequential rebuilds:
`build_hero_demo.py --scene canary-wharf-night --mobile-only --jobs 1` (22.4 s;
`mob_crf` 26 unchanged) and `--scene hampstead-garden --mobile-only --jobs 1`
(23.5 s; `mob_crf` 20 unchanged). Output MP4s: `hero-canary-wharf-mobile.mp4`
**715,637 bytes** (0.716 MB, was 1,234,591 bytes), duration **9.791667 s**,
poster `hero-canary-wharf-poster-mobile.webp` **90,786 bytes**;
`hero-hampstead-garden-mobile.mp4` **1,566,673 bytes** (1.567 MB, was 2,191,486
bytes), duration **9.500000 s**, poster
`hero-hampstead-garden-poster-mobile.webp` **127,796 bytes**. SHA-256 checks
against `HEAD` confirmed all other **8** MP4s (all 5 desktop MP4s and City,
Mayfair and Harley mobile MP4s) are byte-identical.

Fresh cache tags (`index.html`): Canary `mobilePoster` /`mobileVideo`
`?v=51 → ?v=54` (`SCENES` dict entries; desktop stays `?v=37`), Hampstead
`mobilePoster` /`mobileVideo` `?v=48 → ?v=55` (desktop stays `?v=47`).
`js/app.js` script tag bumped `?v=20270102k → ?v=20270102l` (script content
itself unchanged — no geometry or `ACT1_*_BOX_TOP_MP4` changes because masters
and `box` constants did not move).

Verification and offline gate: (a) Decoded encoded MP4 pixels with `ffmpeg` (`t
= 0.0, 1.2, 1.6` and `2.8`) and inspected 4×–5× NEAREST before/after crops —
staircase tears on Canary lid diagonals and Hampstead door diagonals replaced by
continuous smooth edges with crisp USB/ports/vent detail and LED sharpness
retained. (b) Independent critic subagent (`ses_d28dd8f3effeeJyb9RTVDbXX8H`)
returned **ACCEPT**: door-crop Laplacian variance ratio **0.94–0.99** vs pre-fix
(sharpness retained, no blur); `cv2.phaseCorrelate` over all frames 0–68 found
**max horizontal reversal 0.0005 px (Canary) and 0.0054 px (Hampstead)** — equal
or better than pre-fix (0.0006 / 0.0232 px) — with comparable motion judder RMS;
callout legible with leader dot on lid at `t=2.8`, Canary pinpoint LED with no
rings, clean `t=3.6` whip-pan and intact Act 2 UI/keyboard/mouse; durations
exact. (c) Added offline gate `check_mobile_smooth_zoom_anti_alias` to
`scripts/verify_hero_image_consistency.py` (requires `anti_alias=True` call
sites on mobile `smooth_zoom` and runs a synthetic 24° diagonal test requiring
AA line-centre RMS `< 65%` of non-AA — measured **0.0431 px vs 0.1231 px**).
`verify_hero_image_consistency.py` `RESULT: PASS` (including headline map sync
diff 0.00 and wobble check) and `verify_site.py` pass. (d) Live Chromium on
Pixel 7 `412×915` mobile viewport confirmed both films serve `?v=54` and `?v=55`
across Act 1 (`t=0.2`, `1.6`) and Act 2 (`t=4.2`) with callout/headline
placement clean and no horizontal overflow.

Session handover record for this renderer-only fix:
`~/.cache/heathandcity-hero-assets/session folder ` HANDOVER.md`
(`mobile-aa-antialiasing-2027-01-02`) plus master `LATEST_HANDOVER.md`.
