# Repeatable, Non-Regressive Hero Plate Protocol

> Purpose: replace prompt-and-pray iteration with a method in
> which an approved image can only move forwards. Derived from
> three research studies (31 December 2026) into pixel-locked
> model APIs, non-regressive image-editing workflows and
> consistent evaluation, after canary-wharf-night iteration
> repeatedly regressed passing rules.
> Language: British Professional English throughout.
> Binding status: governs the `hero-plate` OpenCode agent and
> any session producing or iterating hero plates; subordinate
> to `docs/HERO_IMAGE_CONSISTENCY_RULES.md` for numeric gates.

---

## 1. Why whole-frame generation regressed (findings)

1. Nano Banana 3 redraws every pixel on every unmasked edit.
   Without a mask, even a multi-turn conversational edit
   (`previous_interaction_id`) is a full re-render of the
   canvas: anything the prompt does not pin down is free to
   drift (glass reflections, box pose, text zone). Stateful
   chaining preserves prompt and reasoning history, which
   greatly reduces instruction forgetting, but it is NOT a
   pixel lock. On OpenRouter, `gemini-nano-banana-3` also has
   neither `seed` nor `mask` in its `/images` schema, and
   `temperature` does not lock image sampling (and returns
   HTTP 400 on Google direct).
2. A seed reproduces a stochastic draw for an identical
   request; it does not lock pixels or enforce edit adherence
   (and `seed` is rejected with HTTP 400 by Nano Banana 3).
3. On Google's direct Gemini API (`v1beta` Interactions API),
   Nano Banana 3 HAS native binary hard-mask editing:
   `BASE_IMAGE` and `MASK` tagged with `annotations` of type
   `image_metadata` (`reference_type` `"base_image"` and
   `"mask"`; white >127 = edit, black <=127 = keep, exact same
   dimensions, lossless opaque PNG, base <=2K patch budget).
   Even native binary masks blend softly at boundary pixels
   and do not update shadows outside the mask, so local
   paste-back through a separate feathered paste-back mask is
   still mandatory for bit-identical protected pixels.
   On OpenRouter, only FLUX 3.1 exposes a binary mask in its
   `/images` schema — and FLUX MUST NOT be used without an
   explicit operator instruction for that turn. OpenAI masks
   and soft markup are guidance, not locks.
4. Models are not layout engines: numeric percentages are
   weak hints against centre-biased priors. Scene-relative
   anchors ("half the window height"), annotated layout
   sketches and target rectangles guide far better; for
   exact sizes, deterministic placement or masked iteration
   against code-measured gates is required.
5. Mask discipline: grow the mask past cast shadows,
   reflections and spill BEFORE feathering. A tight
   silhouette mask leaves the old shadow behind (the cause of
   every "ghost box" on the desk).
6. VLM judges drift on absolute scores and editing tasks
   (correlation about 0.40 with humans). Hard gates must be
   code-measured; subjective promotion must be pairwise
   against the incumbent, with ties retaining the incumbent.

## 2. Core principle: lock the approved, edit only the local

An approved plate is an immutable checkpoint M_k. A new
candidate M_(k+1) may differ from M_k ONLY inside a declared
edit region (mask) plus its narrow feather band. Outside
that band, pixels are guaranteed identical because the
edited patch is pasted back locally, not accepted whole.

Every generation is therefore one of three kinds:
- Fresh master or conversational composition pass (stateful
  `previous_interaction_id` multi-turn turn on Google direct,
  or fresh `M0` draft), which is never installed without full
  acceptance, code gates and critic promotion. If only part
  of the result is wanted, it is still pasted into `M_k`
  through a feathered mask before promotion so unchanged
  regions of `M_k` cannot drift.
- Local hard-mask patch edit, applied by native `BASE_IMAGE` +
  `MASK` edit (on a <=2K base or crop) → feathered paste back
  into `M_k` → code gates → pairwise promotion.
- Deterministic local transform of an approved element (RGBA
  cutout placement or deterministic grade/lip trim) followed
  by a masked Nano Banana harmonisation pass and local paste
  back.

## 3. Model routes (decision table — updated 1 January 2027)

Model rule: `gemini-nano-banana-3` ("Nano Banana 3") ONLY,
unless the operator names another model for a specific turn.
Iterative sessions call **Google's direct Gemini API**
(`POST https://generativelanguage.googleapis.com/v1beta/interactions`,
`v1beta`, key read by path from `~/vunderland/keys/google.txt`)
so that server-side multi-turn history, thought signatures,
native binary masks, alpha cutouts, layer decomposition and
direct upsampling are all available. OpenRouter's
`google/gemini-nano-banana-3` `/images` route strips all of
those and is only a legacy fallback. Full API rules live in
`docs/HERO_IMAGE_CONSISTENCY_RULES.md` section 13.8.

1. Local patch edit <=2K (default) — native binary hard mask.
   - Route: Google direct `BASE_IMAGE` + binary PNG `MASK`
     (white >127 = edit, black <=127 = keep) + single-change
     prompt, `thinking_level: "minimal"` (step to `"medium"`
     if shadows do not blend). Omit `image_size` and
     `aspect_ratio` (output is pinned to exact `BASE_IMAGE`
     pixels). Then paste back locally into `M_k` through a
     separate feathered paste-back mask.
   - Pixel guarantee: outside paste-back feather, pixels are
     bit-identical by construction (the model's own boundary
     blend happens only inside our paste region).
   - Rules: dilate mask past cast shadows, contact reflections
     and spill BEFORE binarising; tag both images via
     `annotations` `reference_type` (`base_image`, `mask`);
     opaque base <=2K (e.g. `2720x1530`); never send
     `BASE_IMAGE` without `MASK`.
2. Conversational refinement (pose, framing, lighting) —
   stateful `previous_interaction_id`.
   - Route: Google direct `store: true`,
     `model: "gemini-nano-banana-3"`, `previous_interaction_id`
     set to the approved checkpoint turn's ID; ONE change per
     turn. Resend `response_format` (`type: "image"`,
     `mime_type: "image/png"`, `aspect_ratio`, `image_size`)
     and `generation_config.thinking_level` EVERY turn.
   - Pixel guarantee: whole frame re-renders; protected by
     frozen code gates, pairwise promotion and the
     branch-from-`M_k` rule (or paste only the wanted region
     back into `M_k` when the rest must not move).
   - Rules: never branch from a rejected turn's ID — always
     point `previous_interaction_id` at the last APPROVED
     checkpoint's `interaction_id`. Keep one model per chain.
     `store: false` disables `previous_interaction_id`.
3. Exact box size and placement — transparent cutout placed
   in code plus masked harmonisation.
   - Route: Nano Banana 3 transparent cutout
     (`response_format` with `background: "transparent"` and
     `mime_type: "image/png"`, canvas-aligned prompt) → place
     RGBA at the exact target rectangle in code → run a
     masked harmonisation pass over cuboid and contact shadow
     only → local paste back.
   - Pixel guarantee: size and position exact by code;
     harmonisation confined to the mask.
   - Rules: compute tight boxes with `alpha < 16`; this avoids
     hand-matted polygons chopping the lid's back corner.
4. Clean background `M0` from a scene — layer decomposition
   or object-removal mask.
   - Route: layer decomposition (`thinking_level: "high"`,
     `mime_type: "image/png"`, omit `background` or set
     `"auto"`) or targeted binary-mask object removal.
   - Pixel guarantee: Layer 0 is regenerated across the
     whole frame — blend Layer 0 into the original ONLY
     inside a dilated mask of removed objects.
   - Rules: never set `background: "transparent"` for layer
     decomposition (it makes Layer 0 transparent); read all
     `image` blocks from `steps`, not only `output_image`.
5. Disambiguation or global lighting harmony — soft mask.
   - Route: drawn circle/box/arrow on a copy (or clean Image 1
     plus marked Image 2 with explicit roles) and
     `thinking_level: "medium"`.
   - Pixel guarantee: guidance only — verify with gates and
     paste locally if surrounding pixels must stay fixed.
   - Notes: Google's recommended default when natural cast-
     shadow updates are needed or region is above 2K.
6. Legacy crop-patch fallback (OpenRouter `/images` only).
   - Route: crop `M_k` with 25–50% margin → NB3 edit on
     OpenRouter `/images` → downscale Lanczos to exact crop
     pixels → paste into `M_k` through feathered mask.
   - Pixel guarantee: outside feather, bit-identical.
   - Rules: only when Google direct Paid Tier is unavailable
     and the operator agrees; OpenRouter $1.50 credit floor
     applies.
7. Draft-then-finish economy (mandatory, 1 January 2027).
   Explore composition cheaply at `"image_size": "1K"` (with
   `thinking_level: "minimal"` for follow-ups) and run local
   fixes as 1K or small-crop hard masks (`BASE_IMAGE` >=512 px
   on both sides). Move to a single 2K refinement pass only
   when 2K detail is genuinely needed — and treat a 1K->2K
   size change as a new render that must re-pass gates and
   pairwise critic promotion, because changing `image_size`
   re-renders rather than enlarges. Only after the final
   composition checkpoint is approved by the operator run
   the ONE expensive finish: `task: "upscale"` to `"4K"`
   (`$0.1134`) chained via `previous_interaction_id` with
   NO text prompt. Ten 1K drafts (~$0.034 each) cost about
   what two or three 4K renders would. Never use a 4K prompt
   edit to finish a 1K draft.
8. Native 4K finish — direct upsampling (`task: "upscale"`).
   - Route: Google direct `generation_config.image_config.task`
     `"upscale"`, `response_format` with `type` `"image"`, `image_size`
     `"4K"` and `mime_type` `"image/png"`,
     `previous_interaction_id` of approved checkpoint (or
     image-only `input`), with NO text and NO `aspect_ratio`.
   - Pixel guarantee: composition-preserving upsample (still
     re-measure and re-run gates on the 4K result).
   - Rules: `2720x1530` → `5440x3060`; `1344x756` →
     `5376x3024`. Sending text or `aspect_ratio` returns
     HTTP 400. Re-measure `hw_box`/`hw_led` on 4K and re-run
     all gates before install.

Never send `seed`, `temperature`, `top_p`, `top_k` or
`max_output_tokens` to `gemini-nano-banana-3` (HTTP 400 or
ignored/deprecated; `temperature` never locks diffusion
sampling). Always set `mime_type: "image/png"` on
`response_format` (omitting it defaults to JPEG on opaque
Nano Banana 3 outputs and degrades protected pixels).

## 3.1 Multi-turn session, branching and state persistence

1. Two kinds of turn — keep them separate in `session.json`:
   - Conversational follow-ups use `previous_interaction_id`
     to carry prompts, rules and encrypted thought
     signatures automatically on Google servers. Parameters
     `response_format`, `generation_config`, `tools` and
     `system_instruction` are NOT inherited — resend them
     every turn. On server storage, Paid Tier keeps
     interactions 55 days (`store: true`).
   - Hard-mask and standalone reference turns pass `input`
     parts explicitly. Do NOT assume a prior `MASK` or
     `BASE_IMAGE` persists on a later
     `previous_interaction_id` turn; re-attach `BASE_IMAGE`
     and `MASK` (with their `annotations` tags) on every
     masked edit.
2. Branching without regression: because `previous_interaction_id`
   lets any turn point at ANY earlier stored `interaction.id`,
   a rejected candidate at turn `t` is never chained into.
   For the next attempt at the same change, set
   `previous_interaction_id` to the `interaction_id` of the
   last APPROVED checkpoint `M_k` (or pass `M_k` itself as
   `BASE_IMAGE` with a fresh mask), and state the single
   measured failure numbers in the new prompt. This replaces
   the old "never feed rejected images back" rule with a
   stronger guarantee: the model never even sees rejected
   branches in the active context chain.
3. Stateless fallback (only if server storage must be off):
   with `store: false` and Interactions API, pass `input` as
   the ordered list of `Step` objects (`user_input`, then
   prior `thought` steps with `signature` and `model_output`
   steps verbatim, then the new `user_input`). Never send a
   top-level `steps` field (HTTP 400). On `generateContent`
   REST, append the entire prior model `Content` with every
   `thoughtSignature` intact — Nano Banana 3 enforces thought
   signatures with HTTP 400 even at `thinking_level` set to
   `"minimal"`.
4. Local `session.json` (outside Git) is written atomically
   after every API response before running gates or critics,
   storing `interaction_id`, parent IDs, checkpoint ID,
   verbatim prompt, exact `response_format` and
   `generation_config`, input/mask paths and hashes,
   measured box/LED coordinates, frozen gate-config hash,
   token usage and USD cost, and pairwise critic votes.
   This guarantees that both the model's conversation
   history and our rule/gate history survive context
   compaction and session restarts.
5. Cost hygiene on Google direct: Paid Tier only (Free Tier
   has 0 requests/day quota for `gemini-nano-banana-3` — it
   returns HTTP 429). Before a new session, confirm Paid Tier
   with at most one $0.0336 1K smoke test or an active Paid
   Tier confirmation in this session. Standard unit costs:
   1K $0.0336, 2K $0.0504, 4K $0.1134, 8K $0.3402 per image
   output, plus $0.00168 per 1,120-token reference image
   input and $7.50 per 1M text/thinking tokens (`minimal`
   thinking keeps thinking cost tiny). On HTTP 402 or 429,
   stop immediately and ask the operator — never retry in a
   loop. Read the key from `~/vunderland/keys/google.txt` by
   path; never print it or assume `GEMINI_API_KEY` matches it.

## 4. Step-by-step procedure

### Phase A — Master room M0 (once per scene pair)

1. Generate (or choose from an already-approved draft) an
   EMPTY ROOM: no cuboid, no monitor, no props (or with props
   only where Act 2 already defines them). Specify the
   composition in scene-relative terms and include:
   - flat frontal glass wall, no corner; reflective glass
     with interior reflections;
   - mullions plumb and placed in tower gaps, leaving the
     central pane free of any mullion behind the future box;
   - dark soffit, no white/cream border at the top edge;
   - a calm dark zone directly above the planned lid position
     for the headline (dark water or dark sky);
   - desk wood running cleanly to the bottom border.
2. Freeze a versioned gate config (`scripts/hero_gates.py` or
   a JSON config referenced by it) with exact ROIs and
   thresholds. Measure M0 with code.
3. Two independent critics plus brand review (per the
   rulebook critic rule) judge M0. Only after two accept does
   it become checkpoint M0, saved outside the repository with
   its prompt, settings, measurements and gate-config hash.

### Phase B — Insert or adjust the cuboid locally (repeat until accepted)

For each iteration, change ONE thing only.

1. Declare the target rectangle in logical units (centre-x,
   width, height, bottom contact y) from the specification.
   Draw a simple layout-sketch reference showing the exact
   target rectangle (labelled, on a plain background) to act
   as a visual size cue in addition to scene-relative prose
   ("its height is about half the visible height of the left
   window pane").
2. Build the edit mask over the EXISTING object if one is
   present: silhouette DILATED past its cast shadow,
   reflection and spill (typically 25–50% margin for a move
   or size change; more where a large shadow must be
   removed), then feathered. Two separate masks: hard edit
   region for the model, feathered paste-back mask for local
   compositing.
3. Build the `BASE_IMAGE` and binary `MASK` at the SAME exact
   pixel size:
   - Preferred (native hard mask on Google direct): scale or
     crop `M_k` to a fully opaque PNG `BASE_IMAGE` between
     512x512 and the 2K budget (~4.2 MP, up to `2720x1530` at
     16:9 — never above 2K, never `"4K"`/`"8K"` image_size).
     Binary `MASK` is an opaque RGB `image/png` with pure
     white (255) inside the dilated edit region and pure
     black (0) outside, exact matching `WxH`, EXIF-transposed
     beforehand. Call `/v1beta/interactions` with both tagged
     under `annotations` (`reference_type` `base_image` and
     `mask`), `response_modalities: ["text", "image"]`,
     `response_format` `{type: "image", mime_type: "image/png"}`
     (OMIT `image_size` and `aspect_ratio` — output is pinned
     to `BASE_IMAGE` dimensions) and `generation_config`
     `{thinking_level: "minimal"}` (or `"medium"` when shadow
     blending needs more planning).
   - Fallback crop route (if working on a tiny region without
     masks or on OpenRouter): crop `M_k` with 25–50% margin,
     resize Lanczos to about 1024–1536 px wide, pass the
     layout sketch as a second reference with explicit role
     labels, set `aspect_ratio` to the crop ratio and
     `image_size: "1K"` (or `"2K"`), `mime_type: "image/png"`.
4. Verify returned PNG dimensions equal `BASE_IMAGE` pixels
   exactly for native hard-mask edits (they are pinned;
   mismatch means the API error or task mode was wrong — do
   NOT blind-resize an unexpected shape). For the legacy crop
   route, downscale the model output with Lanczos to the exact
   crop pixel size. Colour- and grain-match in the overlap
   ring before compositing.
5. Paste back into `M_k` with the separate feathered
   paste-back alpha mask (not the model's binary mask):
   `out = patch * M_paste + M_k * (1 - M_paste)`. Save as
   lossless PNG. Keep the un-edited background bytes intact.
6. Run code gates (section 6). Any hard gate fail → reject;
   the next attempt branches again from `M_k` (never from
   the failed candidate and never with
   `previous_interaction_id` pointing to the failed turn's
   ID — use `M_k`'s recorded approved `interaction_id`, or
   pass `M_k` fresh as `BASE_IMAGE`) with the measured
   failure numbers in the prompt.
7. If code gates pass, run subjective pairwise promotion
   (section 7). Promotion makes this candidate the new
   checkpoint M_(k+1). On any tie, position flip or
   ambiguity, M_k remains incumbent — nothing regresses.

### Phase C — Micro-fixes (lip, small artefacts)

Each micro-fix is its own crop → edit → paste-back (or a
deterministic local operation applied ONLY to a region where
the model output is simple and verified by crop inspection).
Never run a full-frame edit to fix a local blemish.

### Phase D — Native 4K finish and non-regression check

1. Finish the final approved plate at native resolution with
   one same-plate Nano Banana 4K generation using the plate
   itself as reference, `output_format: "png"`.
2. Re-measure box, LED (and screen) coordinates on the 4K
   master; re-run all numeric gates and non-regression checks
   (mullion positions, skyline geometry) against the approved
   1K/2K checkpoint.
3. If the 4K finish drifts on a local element (e.g. box
   position), correct it locally or repeat the finish once.
   Never accept drift by loosening the frozen gates.

## 5. Prompt templates (verbatim)

1. Native binary hard-mask edit (Google direct `BASE_IMAGE` +
   `MASK`; mask pixels are never drawn over `BASE_IMAGE`):

```
Edit ONLY the white-masked region of the base photograph; black-masked pixels are locked. Change ONLY: <single named change, stated relative to scene features — e.g. "remove the dark horizontal desk lip at the very bottom and continue the walnut desk surface and its natural wood grain seamlessly to the bottom edge of the frame">.

Blend the edit naturally across the boundary into the surrounding scene: match the photograph's existing lighting direction, warm interior colour temperature, noise/grain level, sharpness and perspective. Include natural contact shadows and soft desk reflections inside the masked area only.

Everything outside the masked edit area — camera, framing, window mullions, glass reflections, sky, towers, water, cuboid pose and LED — must stay identical. Do not add text, logos, people, monitors or extra objects.
```

Note: binary masks are hard spatial constraints; when you
also need explicit layout dimensions, draw those on a separate
labelled layout-sketch reference image (tagged as an untagged
third reference image with `base_image` still explicitly
tagged on the base image — untagged extra images are allowed,
only untagged MULTIPLE non-mask images with a mask fail HTTP
400). Describe the sketch's role in text.

2. Stateful conversational follow-up on Google direct
   (`previous_interaction_id` = approved checkpoint's
   `interaction_id`; text-only `input`, full `response_format`
   and `generation_config` resent):

```
Previous turn's result was reviewed against our fixed rules. Make ONE change only, to <named feature>: <specific measured correction relative to scene anchors — e.g. "rotate the cuboid slightly so the front face covers about two-thirds of its visible width and one narrow side face about one-third, keeping its full flat top including its back corner visible">.

Do NOT re-interpret or move anything that already passed:
- keep the exact same camera position, focal length, horizon line and perspective as the previous image;
- keep the window wall one flat frontal plane with the same mullion positions, plumb verticals and interior ceiling/cove reflections in the glass; no mullion splitting a tower or behind the cuboid;
- keep the ceiling soffit dark with NO white or cream border along the top edge;
- keep the cityscape close, photographic, crisp and muted (no bloom, sparkle or painterly strokes, no bank signage);
- keep the calm dark water band directly above the lid clean and dark for the headline;
- keep the cuboid unbranded matte-black with its tiny unlit amber LED pin-light on the front face (no glow or halo), centred horizontally and its base on the desk with a natural contact shadow;
- keep the walnut desk wood running cleanly to the bottom border with NO dark lip or apron band.

Do not render any text, callouts or logos in the image.
```

3. Legacy crop route (OpenRouter or unmasked crop edit —
   fallback only):

```
You are editing a cropped region of an approved architectural night photograph. The first reference image is the crop to edit. [If a layout sketch is attached:] The second reference image is a LAYOUT SKETCH ONLY — use the labelled rectangle's position and size as the target for the object, and do not reproduce its lines or labels in the image.

Change ONLY: <single named change, stated relative to scene features — e.g. "make the appliance slightly smaller so its height is about half the visible window height above it, and rest its base at the same desk line">.

The result of this change must: <restate target facts — position relative to desk, window, mullions; the surrounding desk wood and dark water must be rebuilt seamlessly with natural grain and lighting, including around the contact shadow and its soft reflection>.

Preserve EXACTLY: the camera, perspective, window mullions, glass reflections, sky, towers, water, lighting direction and colour, desk material and grain, and everything outside the area you must change. Match the photograph's existing noise/grain and sharpness.

Do not add, move, resize or restyle anything else. No text, no logos, no people, no monitor or extra objects.
```

4. Direct upsampling to 4K (`task: "upscale"`): **NO PROMPT
   TEXT AT ALL** (sending any text with `task: "upscale"`
   returns HTTP 400). Pass `previous_interaction_id` of the
   approved checkpoint turn (omit `input`, or pass image-only
   `input` with 1 to 14 images) plus only the
   `generation_config` and `response_format` JSON specified
   in section 3.

## 6. Code gates (frozen once calibrated)

Gate config lives in a versioned file; its hash is logged
with every candidate. Never adjust a threshold to make a
candidate pass — fix the image or change method.

1. Top edge: fixed ROI y∈[0, 0.04] — fraction of pixels with
   Rec.709 luminance ≥ 240 (and mean luminance ceiling).
2. Bottom lip: bottom 20 rows mean luminance vs rows just
   above — must be within 15% of the wood reference (and not
   a uniform dark band).
3. Box geometry (measured by code on a declared ROI or
   verified segmentation): width %, height %, centre-x %,
   bottom contact % against the target tolerances.
4. Pose (measured on the front-corner arris): front % and
   side % bands, lid present (never left to VLM estimation).
5. Text zone: fixed ROI above the planned lid — luminance
   p50 and p95 and Canny edge density against fixed ceilings
   (percentiles, not means, so stray pixels cannot skew it).
6. Non-regression (local patch edits):
   - pixels outside the dilated edit mask + feather: L1 < 20
     on at least 99% (by construction must be 100%);
   - mullion vertical-line x positions (Hough) matching the
     master M0 within 5 px, ≥90% agreement both ways;
   - ORB feature displacement inside protected zones
     median ≤ 2 px (catches model-induced reframing inside
     the crop boundary);
   - seam check: gradient energy along the mask boundary not
     exceeding surrounding background levels materially.

## 6.1 Mandatory multi-critic iteration loop before operator sight (1 Jan 2027)

Operator standing rule (1 January 2027): "Have multiple subagents
critique each iteration and improve it before passing to the user
for final approval."

1. EVERY iteration — every fresh draft, multi-turn edit, hard-mask
   patch, cutout placement or 4K finish — MUST be reviewed by at
   least TWO independent critic subagents before it is passed to
   the operator. Showing unreviewed or singly-reviewed work is
   prohibited.
2. Each critic subagent receives the image files, a measured gate
   summary and the current operator brief, with NO knowledge of
   prior critic verdicts or round scores (so it judges fresh and
   never rubber-stamps). At least one critic judges photographic
   realism / architecture and at least one judges brand fit,
   cuboid presence, desk grounding and overlay composition.
3. On any REJECT from a critic (or on a code hard-gate failure):
   NEVER show that candidate to the operator. Instead record the
   named blockers verbatim, change ONE targeted thing at a time
   (respecting section 9's two-fail method-change rule), re-run
   code gates and send the improved candidate to a fresh set of
   (or the resumed) multiple critic subagents.
4. Repeat this critique → improve → re-critique loop until:
   - code gates pass (or every remaining non-pass metric is
     explicitly documented with a rulebook-sanctioned reason —
     never hidden and never threshold-loosened), AND
   - ALL reviewing critic subagents (minimum two independent
     critics, with brand critic included) return `ACCEPT`, with
     pairwise champion–challenger preference over the incumbent
     `M_k` where an incumbent exists (ties keep `M_k`).
5. ONLY then is the candidate passed to the operator for FINAL
   APPROVAL, presented with its measured numbers, verbatim critic
   caveats and costs. Operator final approval is still required
   before any master installation, upscaling finish over an
   unapproved draft, scene rebuild, commit or push (commit/push
   additionally require explicit instruction in that turn).

## 7. Subjective promotion — pairwise, never absolute scores

1. Only subjective constructs (photographic realism, brand
   fit, overall composition) are judged by VLM critics; hard
   gates are already decided by code.
2. Champion–challenger format: Candidate X and Candidate Y
   are the INCUMBENT (last approved) and the CHALLENGER in
   randomly assigned, neutral order. No filenames, no round
   numbers, no previous scores or prose critiques in the
   prompt.
3. Each judge is asked twice with the order reversed. A
   judge's vote counts only if consistent in both orders; a
   flip counts as abstention and increments the position-flip
   rate (if above ~15% on close pairs, escalate to the
   operator).
4. Promotion rule: all code gates pass, and two independent
   critics (or a panel majority of consistent votes)
   prefer the challenger with none consistently preferring
   the incumbent. Default on any tie or uncertainty: KEEP
   THE INCUMBENT. Nothing is shown to the operator as a
   "winner" unless it has been promoted or is a brand-new
   master M0 under presentation with its measured numbers.

## 8. Iteration log and session handover (every candidate, no exceptions)

Binding session-detail rule (`AGENTS.local.md` policy 6,
operator instruction 1 January 2027): every image session
keeps BOTH `session.json` (machine-readable per-call log) and
`HANDOVER.md` (plain-language state summary plus "NEXT STEPS
TO RESUME") updated continuously after every call, composite,
gate run and critic round — so work can pause and resume days
later at a different time with no loss of context. Include
running spend in USD, all `interaction_id` links and branch
parents, verbatim prompts/settings, mask and transform
parameters, checkpoint SHA-256 hashes, critic scores/verdicts
and operator feedback verbatim, code changes and uncommitted
state, and what must NOT be repeated. On pause or task end,
also write the `HANDOVER.md` path and short state summary
into `docs/HERO_VIDEO_PIPELINE.md` so the repository itself
points any fresh session to the exact resume point.

Record each candidate in `session.json` / `HANDOVER.md` and
in `docs/HERO_VIDEO_PIPELINE.md` (prompt verbatim, cost,
balances, and parent paths always logged locally):

```
Candidate id / timestamp:
Parent checkpoint (M_k path and approved interaction_id):
Parent_interaction_id actually passed on this turn (MUST be
  the approved M_k ID, never a rejected candidate's ID):
Interaction ID returned by Google (or OpenRouter request ID):
Model / endpoint (`gemini-nano-banana-3` on Google direct
  `/v1beta/interactions`, or OpenRouter fallback) /
  store flag / thinking_level / response_format JSON:
Input images and their labelled roles (base_image vs mask vs
  layout sketch vs clean original vs marked copy):
Mask path, binary dilation and feather values (separate
  model binary mask vs paste-back feathered mask):
Pixel sizes: BASE_IMAGE, MASK, returned PNG (verify
  BASE_IMAGE == returned PNG size on hard-mask turns):
Single variable changed:
Verbatim prompt:
Code gate results (numbers, gate_config_hash) AND explicit
  box/LED measurement output (see rulebook section 13.8.8):
Pairwise votes (both orders, position-flip flag) and two
  independent critic ACCEPT/REJECT verdicts:
Outcome: rejected (kept incumbent M_k) / promoted M_(k+1) /
  operator decision:
Token usage (input, cached, thought, image output) and
  computed USD cost (Google direct) or OpenRouter balance
  before and after:
```

## 9. Stopping rules (prevents endless loops)

- Same gate failing twice in a row from different prompts →
  change method (binary hard mask → visual-markup soft mask →
  RGBA cutout placed in code + masked harmonisation → layer
  decomposition for clean background → re-render room with
  geometry redesigned), never repeat the same prompt style a
  third time. Remember: a different `interaction_id` branch
  from `M_k` with the same wording is still the same method.
- Budget and billing floors:
  - On Google direct: Nano Banana 3 requires Paid Tier. Stop
    immediately on HTTP 402 or HTTP 429 (quota/billing) and
    report to the operator — never retry loops on 402/429.
  - On OpenRouter fallback: stop paid calls below $1.50
    balance; report the balance and stop. Do not spend the
    last of the balance on speculative full-frame drafts.
- Operator approval is always required before any master is
  installed or rebuilt, and no commit or push happens without
  explicit operator instruction in the current turn.
---

## 10. Lessons log — 1–2 January 2027 film-plate and motion batch

Added under `AGENTS.local.md` policy 8 (mandatory full movie and image
documentation update on completion). These lessons apply to every future hero
plate or film iteration.

### 10.1 Wire-level `previous_interaction_id` verification (runner bug fixed)

`nb_hero_session.py` previously built the JSON request body before running
multi-turn guardrails, so auto-chaining mutated `args.previous_interaction_id`
after `build_request` had already serialised the body — early Canary multi-turn
sessions (turns 1–7 of `canary-multiturn-2027-01-01`) were stateless on the wire
despite session logs showing a parent ID. Fixed in `_run_locked`: guardrails run
before `build_request`, and a fail-closed wire assertion checks outgoing
`body["previous_interaction_id"]`. Always cross-check
`turn["request_settings"]["previous_interaction_id"]` (which records the wire
value) on disk, and keep `scripts/verify_hero_lineage.py` `trace_ancestry`
cross-checking it on every non-root chain step. `upscale` (`task: "upscale"`) is
permitted by the lineage gate but requires `previous_interaction_id` (or
auto-chain to active approved) and 3 critic ACCEPTs on its exact SHA-256; prefer
native `converse` at target `--image-size` so producing turns are `conversation`
and `1530×2720` (2K `9:16` `upscale` returns 1512×2688 instead of native
1530×2720).

### 10.2 Painted visual target guides beat adjectives on `converse`

Two stubborn edits only converged once a visual target was painted onto a
separate reference copy of the image and passed via `--ref-image` to `converse`
(never composited into the candidate — the master PNG stays an exact unmodified
model output):

- Solid dark trim strip without reflection gradient (Medical Reporting
  `harley-street-clinic` Act 1, session `medical-top-angle-2027-01-02`): the
  narrow vertical metallic trim strip faces away from the left window, so four
  prompt-only turns describing "matte / no gradient / solid dark RGB [92,85,77]"
  (including matte-black anodised wording, `minimal` and `medium` thinking and
  an Act 2 swatch photo) still produced 20–33 luminance vertical gradients.
  Drawing a flat RGB `(92, 85, 77)` stripe on the strip interior on a separate
  `--ref-image` guide got 1K bands `[80.2, 79.5, 78.3, 78.3]` (max spread 1.9
  lum) in one turn. Caution: a subsequent native 4K turn at `minimal` thinking
  reintroduced a 15-lum gradient; repeating the flat-stripe guide at 4K with
  `medium` thinking (Turn 13) delivered 4K band luminance `85.9 / 86.3 / 86.5 /
  81.9` (max spread 4.6 lum) — verified on the encoded MP4 as `[84.4, 84.8,
  85.1, 78.7]`. - Low-brightness mobile night plates (Canary Wharf mobile
  brightness relight, 2 January 2027 — operator: *"too dark on mobile as a lot
  of people may have their bright at 50% or less"*): prompt-only exposure lifts
  (even `high` thinking with target EV stops, sRGB swatch charts and numeric
  band targets) stalled at frame median luminance ~39–43 out of 255. Generating
  a target exposure curve guide (`--ref-image` with a smooth monotone
  shadow-lift curve raising median to ~80–90) and asking `converse` (`medium`
  thinking, native `2K` `9:16`) to match that reference exposure jumped frame
  median to ~65 and mean to ~82 on both Act 1 and Act 2 on the first attempt,
  with <0.11 logical px geometry drift (verified by Sobel-gradient NCC template
  matching on subregions, not whole-patch pixel L1).

### 10.3 Non-flat top line with hidden lid and chassis proportion parity

- From a camera just below the lid rim, a natural non-horizontal top silhouette
  forms a shallow peak at the nearest front vertical arris and slopes away on
  both sides (arris peak ~y = 326 logical, right corner ~y = 335, far-left back
  corner lower) — asking for a single left-higher-than-right edge while the side
  face stays narrow fights perspective geometry. A cyan wireframe overlay plus a
  clean 3D silhouette schematic passed as two `--ref-image` guides produced this
  exact peaked perspective on Turn 5 with lid surface hidden. - Check chassis
  proportions (`side/front` width ratio and front-face width/height ratio)
  against Act 2's tower when re-angling Act 1: Medical Act 1 had drifted to
  `side/front ≈ 0.80` (boxy side-on) vs Act 2's `~0.24–0.26` (`front/height ≈
  0.48`). Re-posing to Act 2's slender proportions fixed the cross-act size
  mismatch.

### 10.4 Build-race and encoded-MP4 verification rules

- Never run `python3 scripts/build_hero_demo.py` rebuilds in parallel with
  `edit` calls to `scripts/build_hero_demo.py`. A concurrent edit caused Medical
  Reporting `?v=41` to encode an MP4 with a stale `hw_led` (drawing a second
  glowing LED on the cream panel from the old position while the master already
  had one LED on the metallic strip). Always: edit constants → `py_compile` →
  rebuild sequentially → verify encoded MP4 pixels directly (`ffmpeg` decode
  frames to raw RGB and measure amber clusters inside cream panel ROI = 0, strip
  LED glow cluster > 0, strip band luminance uniformity on the MP4 itself using
  `_act1_crop` projection so you do not sample contact shadow below the
  pushed-in box) → bump a fresh `?v=` tag never previously used for a different
  build (never reuse locally tested intermediate tags like `?v=43`). - Never
  `shutil.copy2` onto symlinked master paths without unlinking the symlink
  first; verify SHA-256 equality of installed master and session PNG.

### 10.5 Mobile push-in lateral wobble from crop edge clamping

Operator report on Canary mobile: *"The mobile movie zoom in for Canary wharf
moves just a tiny bit left and right which makes the zoom in look wobbly and not
smooth."* Root cause: `_act1_crop` clamps the crop centre `cx` to `cw / 2`,
pinning `vx0 = 0` while `box_cx_frac < 0.5` and the window is wide (Canary
`box_cx_frac = 0.4882` pinned `vx0 = 0` for push frames 0–21 and released at
frame 22). On the encoded `?v=37` MP4 the left skyline band moved right by +3.96
px in frames 8–20 (13 wrong-direction frames) and then snapped left by 12.75 px.
Fix: `_act1_mobile_smooth_crop` for `smooth_zoom` scenes blends `cx_eff_frac =
0.5 + (cx_frac - 0.5) * zoom` smoothly with no clamp release and keeps `vy0`
bottom-anchored identically to `_act1_crop` (so `ACT1_MOBILE_BOX_TOP_MP4` and
`js/app.js` headline tracking do not change). Verified on encoded `?v=38` MP4: 0
wrong-direction frames, 0 backward reversals. Enforced by
`check_smooth_mobile_act1_no_wobble` in `verify_hero_image_consistency.py`.

### 10.6 Real-photograph texture references for shallow-depth-of-field gardens

When a background needs photographic micro-texture at zoom (Hampstead garden
foliage behind glass), generate the plate on `converse` with a genuine
real-photograph texture reference (`--ref-image`) rather than trying to sharpen
a painted/AI-smoothed background in code; pair with `zoom_sharpen_strong` and
`smooth_zoom` (`_crop_resize_float`) and remove yellow-pine framing by explicit
replacement to black Crittall steel and off-white plaster across BOTH `hw_base`
and `desk_base` so pair continuity holds.

### 10.7 Paired low-brightness mobile relights and the blurred-band MAE gate

Operator report (Canary Wharf mobile, 2 January 2027): *"Also I think that the
canary wharf images appears too dark on mobile as a lot of people may have their
bright at 50% or less."*

- Always relight mobile Act 1 (`mob_hw_base`) and mobile Act 2 (`mob_base`)
together to matching frame mean and median luminance targets so the mobile
whip-pan does not jump in exposure between acts. Keep night coherence: deep navy
night sky (`lum` ~53–55), warm interior bounce light on the matte dark cuboid
(not pale daylight), crisp unblown tower windows (no bloom or starburst) and
dark matte sleeping monitor screen in Act 2 (UI is composited by the builder). -
A single smooth monotone sRGB shadow-lift LUT painted on a copy of the master
passed via `--ref-image` to `converse` (`medium` thinking, native `2K` `9:16`)
raised frame mean/median luminance from ~55 / 34 to ~82 / 65 on both masters on
the first attempt, after five prompt-only black-point and exposure adjective
attempts had stalled below median 43. - Watch `top_strip_mae` (rulebook §5.1
rule 15, ≥ 20.0 gate against `make_blurred_room_backdrop(mob_base)`): lifting
the top ceiling soffit of mobile Act 1 (`y` ~14–55 logical) raised its top-strip
mean brightness toward the scrim-dimmed blurred room reference and dropped
`top_strip_mae` to 18.715 even though the master was sharp and native. Fixed
model-side on Turn 7 of `canary-mob-bright-act1-2027-01-02` with a `converse`
turn giving the ceiling soffit above the window head a natural warm shadow tone
— restored `top_strip_mae` to **20.815** with zero geometry shift (NCC 0.9997)
and no change to `mob_hw_box` or `ACT1_MOBILE_BOX_TOP_MP4`. Never lower the MAE
gate threshold to accommodate an exposure change. - Re-measure LED centroids on
relit masters and sync `mob_hw_led` and `mob_led` to the background-subtracted
centroid (not single-pixel peak), and micro-check `mob_scr` inner screen
rectangle (on the relit pair: `mob_hw_led` (451.72, 1029.94), `mob_led` (685.13,
1002.75), `mob_scr` (70.40, 798.15, 437.49, 1007.43)).


### 10.8 Desktop-only rebuilds leave mobile glow/plate bugs live on Android

When a fix targets only one form factor (`build_hero_demo.py --scene <id>
--desktop-only`), the mobile MP4 keeps its previous master and glow profile and
its unchanged `?v=` cache tag. On 2 January 2027, Medical Reporting's desktop
metallic-strip LED and `pinpoint` glow fixes were all run with `--desktop-only`,
leaving `hero-harley-street-mobile.mp4?v=18` encoded from 31 December. That
mobile MP4 still had (a) the legacy `"halo"` glow in `_apply_box_glow`, which
draws a large amber ellipse around `box_px` with a cutout inside the box —
leaving a bright warm arc hugging the box's top edge that pulses in exact rhythm
with the LED (the operator's "sunrise effect ... that hums in tune with the led"
on mobile only, while desktop was fine) — and (b) an old mobile master with two
LEDs and `mob_hw_led` on the cream panel.

Diagnosis method that proved it conclusively on pixels: render `_apply_box_glow`
with `glow_style="halo"` versus `"pinpoint"` at an exact decoded frame's
`_act1_crop` window and compare mean RGB in the strip just above `box_px` top
(where only the `halo` backlight ellipse reaches). Here the MP4 top-halo zone
matched `halo` at mean abs error 1.58 vs 3.71 for clean `pinpoint`, confirming
the sunrise arc came from the stale MP4's glow profile rather than from the
master PNG. Never spend model turns editing a master for a pulsing overlay
artefact before proving whether the artefact is drawn by builder code at build
time.

Fix workflow for mobile-only glow/plate defects: regenerate only the affected
mobile master via `converse` (blank cream panel, one round strip LED on mobile
too), set `mob_hw_led` to the round strip LED centroid and remeasure
`mob_hw_box` plus `ACT1_MOBILE_BOX_TOP_MP4` (`mob_hw_box[1] * 960 / 1344`),
rebuild with `--mobile-only` (leaving approved desktop MP4 bytes untouched),
verify encoded mobile MP4 pixels directly (no warm band above `box_px` top
beyond callout stem, zero amber on cream panel, single amber cluster on metallic
strip), bump mobile to a fresh never-used `?v=` tag (e.g. `?v=45` replacing
`?v=18`) so Android Chrome's cached range requests cannot serve the old MP4, and
complete the policy 8 doc update in the same commit.


### 10.9 Brightening a near-black hardware grille and mobile-only glow profiles

When `converse` is asked to relight or lift exposure on a near-black anodised
front grille (sRGB median ~15), the model's material prior protects black metal
albedo and lifts only surrounding room light — across successive
visual-exposure-guide turns (`mayfair-mob-bright-act1-2027-01-02` Turns 2, 3, 4
and sibling 5) the grille mean stayed in the 23–39 range while the room
brightened. Framing the exact same edit as a **material finish change** ("change
the front grille finish from near-black to a lighter warm graphite-pewter
anodised finish") with a painted material-tone `--ref-image` guide broke through
on the next turn (`turn06`, chain `1 → 2 → 3 → 6`): grille mean rose to 52.8,
median 60.6, with crisp groove/ridge contrast and zero geometry shift.

Changing `led_glow_style` on `TWO_SHOT_SCENES[scene]` changes BOTH desktop Act 1
and mobile Act 1 (`comp_hw_desk` and `comp_hw_mob` both read `led_glow_style`).
When an operator asks for a mobile-only brightness or glow change and says
desktop is fine, never flip `led_glow_style` globally — use the mobile-only
override keys `mob_led_glow_style` and `mob_led_ripples` added to `comp_hw_mob`
(they default to `led_glow_style` and `led_ripples` when absent, so existing
scenes and desktop renders are bit-identical unless explicitly set). Verify
desktop MP4 SHA-256 before and after the `--mobile-only` rebuild and bump mobile
to a fresh unused `?v=` tag.


### 10.10 Anti-bbox-masking proportion verification and CV-driven generation loop

Never judge cross-act chassis proportions by 2D bounding-box `W/H` alone. On 2D
surfaces bounding height equals projected front body height plus projected
lid-surface depth (`(y_body_bottom - y_seam) + (y_lid_front - y_lid_back)`), so
two boxes with 25% different true body-height-to-width ratios can show similar
bounding `W/H` (2.07 vs 2.27) while two boxes with identical body ratios show
very different `W/H` (2.56 vs 1.85). Always verify with native-pixel Canny/Hough
+ perpendicular sub-pixel Sobel line fits measuring parting-seam to body-bottom
height vs front width.

Wireframe overlays alone are often too weak against a strong existing `box`
silhouette in an image-to-image edit — the model keeps the reference pose and
hangs new ports onto it (producing a corner-on wedge with ports on the side, or
an over-wide slab). What fixed chassis pose reliably was a **single
pinhole-projected 3D cuboid card** rendered once and uniformly scaled/translated
into each target rectangle (`converse --ref-image` alongside the real room and
real brushed-metal references), plus an iterative CV-measure → reject outlier
turn → regenerate loop with the same CV measurer until all four plates return
PASS on one chassis.

When moving an appliance in an Act 2 room shot, always recalibrate
`ACT2_KEYBOARD_MOUSE` ROIs on pixel-grid overlays — a spurious `mouse`
micro-contrast score (63.1 vs floor 35) came from a stale ROI sitting on
keyboard keys while the real mouse moved +119 logical px right. Tight on-object
ROIs verified by contrast and by `read` on annotated crops are mandatory.

Two small code traps caught and fixed in this batch: (a) `round()`
hand-arithmetic on `ACT1_DESKTOP_BOX_TOP_MP4` (typed 925.34 instead of exact
Python `round(485.95*1440/756, 2)` = 925.62 — caught by both layout critics and
fixed before `record-critic` so zero REJECT votes landed on the hash); (b)
duplicate `desk_crf` dict keys in `TWO_SHOT_SCENES` (`31` followed by `27` meant
Python silently kept `27` and the MP4 byte size did not change) — check
effective `TWO_SHOT_SCENES[sid]["desk_crf"]` value after editing.

### 10.11 Cross-scene proportion audits, LED bead checks and background pull

Avoid three 2D measurement traps that produced false ratio-mismatch signals
until cross-checked (2 January 2027): (1) fitting sloped lines (Canary and
Harley edges slope 2.5°–5.2°) in windows too narrow horizontally for the line to
pass through both ends; (2) unconstrained vertical `argmax` searches latching
onto internal LED grooves or grille ribs instead of outer body corners (use
non-parallel edge intersections such as front seam line ∩ side seam line, since
the parting seam wraps continuously around the corner); and (3) intersecting two
short nearly parallel lines 100 px long to find a vanishing point (lands 100,000
px away and turns 0.1° slope noise into 40% ratio swings). Use interior planar
feature ratios (`Hb/W_outer`, grille black-slit `H/W` ) and multi-`f`
front-plane homographies instead.

Correct for camera yaw before declaring a height mismatch: rotating a box more
obliquely compresses projected front width `Wf` (`cos yaw`) and inflates `Hb/Wf`
by 20–35% while `Hb/W_outer` stays constant (on Harley `Hb/W_outer` was
1.44–1.57 across all four poses while raw `Hb/Wf` ranged 1.85–2.60). Only
regenerate masters when `Hb/W_outer` or `f` -invariant front-plane rectified
`H/W` also disagrees beyond pose tolerance.

Prevent `--ref-image` background pull on `converse` room edits:
`thinking: minimal` on Turn 1 root anchoring altered clouds (sky MAE 24–27 vs
live), and passing a full-frame Act 1 hero photo as a second `--ref-image` to
Turn 2 pulled Act 1's close-in skyline into Act 2's window (sky MAE 42.9, Critic
2 REJECT, turn `reject` ed). Reliable recipe: Turn 1 at `thinking: high` on the
exact live master; Turn 2 `--ref-image` carrying only the isolated object on a
neutral grey matte card; explicit prompt list of scene elements that must remain
identical to Turn 1; and native MAE gates on sky (<2) and outside-target pixels
(<1.5, 0% Δ>25) before critic review.

Count LEDs and separate LED bead from button rim: a tower had a second baked
amber dot that `mob_led` pointed at, glowing on the wrong spot. On a
power-button-plus-LED assembly, averaging warm pixels over a 20×20 px window
mixes the round power button's rim glint with the tiny LED above it — locate the
bright bead peak locally and verify `mob_led` with a crosshair `read` overlay.

Audit `ACT2_KEYBOARD_MOUSE` with `read` overlays, never micro-contrast alone:
high mouse micro-contrast usually meant the ROI sat on keyboard numpad keys.
Smooth mouse bodies measure ~17–31 Laplacian micro-contrast, keys 40–80, bare
wood 8–17 — use honest `min_mouse_contrast` floors plus `min_mouse_vs_ref_ratio`
(≥1.2) and pairwise `wood_ref` non-overlap.

### 10.12 Pillow `transform` aliasing tears and how to get Lanczos anti-aliasing with exact float motion

Symptom (2 January 2027, operator on Canary Wharf mobile and Hampstead open-door
garden mobile): blocky 'tears' or staircase jaggies on diagonal device edges and
angled door mullions during mobile push-in. Native master PNGs were clean — the
defect came from Pillow `Image.transform` (`AFFINE`, `BICUBIC`) used to do
sub-pixel float zooming. Pillow's C `transform` samples a fixed kernel around
each output pixel centre without widening kernel support for minification, and
never supports `LANCZOS` (passing `Resampling.LANCZOS` to `transform` raises
`ValueError: Unsupported resampling filter`). At `1530 → 540` (2.83×
minification) it undersamples diagonal lines into staircase blocks. The same
applies to `cv2.warpAffine` with `INTER_LANCZOS4` unless source coordinates are
pre-filtered (OpenCV's Lanczos-4 radius is fixed at 4 source px regardless of
scale — measured zero edge-smoothing benefit on 2.8× downscale).

Trap to avoid: `Image.resize((w, h), LANCZOS, box=(vx0, vy0, vx0+cw, vy0+ch))`
looks tempting because it uses Lanczos, **but Pillow's C `resize` truncates
`box` bounds to integer pixels** (proved by stepping `box` x0 by 0.1 px ten
times with constant width — output stayed bit-identical for 10 steps, then
jumped 1 integer pixel). So `resize(box=...)` re-introduces whole-pixel motion
steps on push-in.

Exact float + true anti-aliasing pattern (pure Pillow, zero new dependencies):
pre-filter the source master ONCE to exact integer half size `(W//2, H//2)` with
`LANCZOS` (Pillow's resize *does* stretch Lanczos kernel footprint by the
integer half scale). Then call `Image.transform` BICUBIC on that half-size image
into a `2×` supersampled target `(2*out_w, 2*out_h)` with matrix
`a = (cw/2)/(2*out_w)` and translation `tx = vx0/2` (no `-0.5` offset needed —
`b_off = vx0/2` measured `0.000 px` phase error and exact `500.000 px` line
spacing!), then `up.resize((out_w, out_h), LANCZOS)`. Because `out_w*2` is
larger than `W/2` throughout push-in, the affine transform only ever upscales —
aliasing is impossible. Cache base crops by rounded window `(vx0, vy0, cw, ch)`
and pre-warm via `ThreadPoolExecutor(max_workers=4)` in the main thread before
sequential compositing (~22 s per mobile film rebuild).
