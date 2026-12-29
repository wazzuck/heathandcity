# Hero Video Pipeline & Website Update Guide

> Canonical engineering guide for generating, upscaling, encoding, and
> integrating the full-screen London Cinema Opener videos on
> `heathandcity.com`, plus handover notes for the next iteration.
> Language: British Professional English (`AGENTS.local.md` policy 1).

---

## 1. Overview of the Five London Scenarios

Each scenario pairs a `16:9` desktop MP4 (`1440x810`) and a `9:16` portrait
mobile MP4 (`540x960`) with matching Frame-0 WebP posters:

1. **`city-office`** — Sunlit City executive office (Day)
   - Assets: `img/hero-office-{desktop,mobile}.mp4` and matching posters
   - On-screen workflow: FX Revenue Ledger (`GBP 2,478,660`)
   - Follow-Up Bridge link: `demo/#accounts`
2. **`canary-wharf-night`** — Canary Wharf glass corner office (Night)
   - Assets: `img/hero-canary-wharf-{desktop,mobile}.mp4` and posters
   - On-screen workflow: Fraud Guardrails (`94/100` hold)
   - Follow-Up Bridge link: `demo/#guardrails`
3. **`hampstead-garden`** — Hampstead garden studio home office (Day)
   - Assets: `img/hero-hampstead-garden-{desktop,mobile}.mp4` and posters
   - On-screen workflow: Cited Lease Archive (3 PDFs)
   - Follow-Up Bridge link: `demo/#archive`
4. **`mayfair-evening`** — Georgian drawing-room study (Twilight)
   - Assets: `img/hero-mayfair-evening-{desktop,mobile}.mp4` and posters
   - On-screen workflow: 08:00 Morning Briefing (`P0`/`P1`)
   - Follow-Up Bridge link: `demo/#threads`
5. **`harley-street-clinic`** — Harley Street doctor's lounge (Day)
   - Assets: `img/hero-harley-street-{desktop,mobile}.mp4` and posters
   - On-screen workflow: Part 35 & Fee Check
   - Follow-Up Bridge link: `demo/#voice`

Preview any scene directly via `?scene=<scene-id>`. On normal visits, an
inline pre-paint script selects randomly while excluding
`sessionStorage.hc_last_hero_scene` so refreshes avoid back-to-back repeats.

---

## 2. Stage 1: Base Scene Image Generation & Framing Rules

Every base image (`1344x756` desktop, `756x1344` mobile) must satisfy strict
geometry so the animated UI sits flat inside the monitor bezel:

1. **Camera angle:** Perfectly straight-on eye level, symmetrical 1-point
   perspective, zero horizontal/vertical tilt or rotation.
2. **Monitor surface:** Slim matte-black bezel, strictly rectangular,
   parallel to the image borders, displaying a uniform solid dark-charcoal
   blank screen (`#1a1d22`) with zero text, icons, wallpaper, or reflections.
3. **Hardware placement:** Unbranded local AI mini workstation beside the
   monitor on the desk with one tiny amber front LED pin-light.
4. **Safe framing ratios:**
   - Desktop `16:9`: monitor spans roughly `26%–36%` of frame width so
     architectural/garden backgrounds frame all four sides cleanly.
   - Mobile `9:16`: monitor spans roughly `50%–75%` of frame width in the
     middle/lower-middle third, leaving tall background vista above.
5. **Privacy & tone:** Zero people, zero clutter, zero real client logos or
   readable personal information.

---

## 3. Stage 2: Exact Pixel Bezel & LED Measurement

Before encoding any scene, measure two pixel coordinates on the base image:

- `SCR = (x0, y0, x1, y1)`: inner blank screen rectangle (strictly inside
  the bezel frame). Verify aspect ratio is close to `16:9` on desktop.
- `LED = (lx, ly)`: centre pixel of the amber power pin-light on the front
  face of the AI hardware box (restrict search strictly inside the box face
  so desk reflections are not misdetected).

Draw a bright magenta rectangle over `SCR` and a cyan circle over `LED` onto
a scratch preview PNG and inspect visually before committing to upscaling
or video encoding.

---

## 4. Stage 3: 5K Neural Super-Resolution (Eliminating Zoom Grain)

Cropping a `~530x300` px region from a `1344x756` JPEG and upscaling
`2.6x–2.7x` during zoom produces visible JPEG blocks and coarse grain. To
keep zoomed backgrounds razor-sharp:

1. Store model weights and upscaled masters **outside** the Git repository
   (under `~/.cache/huggingface` and the conversation artifact directory).
2. Run tiled 4x neural super-resolution using `onnxruntime` CPU inference
   with `JoPmt/Real_Esrgan_x2_Onnx_Tflite_Tfjs`
   (`ano_test/realesr-general-x4v3.onnx`, `4.87 MB`, dynamic NCHW float32):
   - `tile = 256`, `overlap = 24`, linear ramp feathering on inner tile
     edges so zero tile seams appear.
   - Output lossless PNG masters: `5376x3024` desktop, `3024x5376` mobile.
3. Run at most 1 sequential process on ARM64 CPU (~3.5 minutes per image) to
   avoid `onnxruntime` thread contention.
4. During `zoom = 1.0`, the compositor now **downscales** (`~0.68x`) from
   `~2116x1190` px to `1440x810` instead of upscaling from JPEG.

---

## 5. Stage 4: UI Compositing & MP4 / WebP Encoding

Primary scripts in the repository:

- `scripts/build_hero_demo.py`: CLI encoder (`--scene all|new|<scene-id>`),
  Pillow vector UI engine (`Roboto` + `DejaVuSansMono`), 5K coordinate
  scaling, and bundled `imageio-ffmpeg` pipe.
- `scripts/hero_scenes.py`: structured configs and UI renderers for the four
  additional scenarios (`canary-wharf-night`, `hampstead-garden`,
  `mayfair-evening`, `harley-street-clinic`) with dynamic badge pill widths.

Key invariants:

1. **Coordinate scaling:** Store original `1344x756` / `756x1344` coordinates
   and scale automatically by `bw / orig_w` and `bh / orig_h`.
2. **Zoom safe margins:** Desktop uses generous `pad_x` (`96–130 px` at base
   scale, ~17% top/bottom headroom) so non-fullscreen browser windows never
   crop the UI top bar or composer. Mobile uses `pad_top=82, pad_bot=92`.
3. **Encoding flags (`24 fps`, audio stripped, fast start):**
   - `libx264 -profile:v high -pix_fmt yuv420p -crf 20 -preset medium`
   - `-movflags +faststart -an`
   - Use `-crf 21` or `22` with `-preset slow` if dense foliage/architecture
     pushes desktop MP4 size over `2.5 MB` or mobile over `1.3 MB`.
4. **Frame-0 WebP posters:** Exported from the wide establishing shot at
   `quality=84..86, method=6` for instant paint before video buffering.
5. **Synthetic data only:** `.example` domains, Ofcom drama phone numbers
   (`020 7946 0xxx` / `07700 900xxx`), fictional names, zero GMC/NHS numbers.

Example command:

```bash
python3 scripts/build_hero_demo.py --scene all
```

---

## 6. Stage 5: Website Integration & Updating Pages

Files wired for the hero opener and companion demo suite:

1. **`index.html`:**
   - Pre-paint inline `<script>` inside `#cinema-top` defines `SCENES`,
     honours `?scene=<id|index>`, avoids consecutive repeats via
     `sessionStorage.hc_last_hero_scene`, updates `<picture>` and `<video>`
     sources (preserving `prefers-reduced-motion` media guards), calls
     `vid.load()`, and exposes `window.__HC_HERO_SCENE`.
   - `#cinema-pause-btn` holds both pause bars (`.cinema-icon-pause`) and a
     right-pointing play arrow (`.cinema-icon-play`).
   - Bump `?v=` query strings on updated MP4/WebP, CSS, and JS URLs.
2. **`css/styles.css`:**
   - `.page-home` and `.page-demo` share the compact 2-row mobile header.
   - Explicit `.cinema-pause-btn.is-paused` / `:not(.is-paused)` SVG rules
     guarantee clean pause-bar vs. right-arrow toggling.
   - `@media (min-aspect-ratio: 12/5)` switches video/poster to
     `object-fit: contain` on ultrawide displays.
   - `@media (prefers-reduced-motion: reduce)` hides the opener and replay
     link so static Warm Paper copy renders immediately.
3. **`js/app.js`:**
   - `initCinemaOpener()`: syncs `#cinema-pause-btn` on `play`, `playing`,
     `pause`, and click; guards initial `video.play()` promise with
     `if (userPaused) video.pause()`; pauses decoding via passive scroll
     check when `.warm-paper-sheet` covers the docked header (never rely on
     `IntersectionObserver` on `position: sticky`).
   - `BRIDGE_SCENES`: synchronises the Follow-Up Bridge heading, 3 prompts,
     and `/demo/#<workflow>` deep-link with the active hero scene.
4. **Companion pages:**
   - `/demo/` 8-workflow suite (`demo/demos-data.js`, `demo/demos-suite.css`,
     `demo/demos-suite.js`; leave `demo/data.js` and `demo/app.js` intact).
   - `/tools/hardware-matcher/` static Office Hardware Matcher tool.
5. **Mandatory checks after every update:**
   ```bash
   python3 scripts/verify_site.py
   python3 scripts/verify_no_private_data.py
   python3 scripts/serve_local.py
   ```
   Verify all changed routes at `1280x800` and `360x800` in headless Chrome
   for `0` console errors, `0` horizontal overflow, `readyState >= 3`, and
   clean visual rendering before committing.

---

## 7. Planned Next Video Iteration (Handover Spec)

The next pass requested by the operator applies to **all 5 hero scenarios**:

1. **Prominent opening AI-box glow:** During the initial wide establishing
   shot (before zooming into the monitor), illuminate the AI hardware box
   with a clear, tasteful warm amber/gold glow pulse (halo + subtle rim or
   soft breathing aura around the box silhouette, not only a tiny dot) to
   draw the viewer's eye immediately to the on-site device.
2. **Remain zoomed in at the end:** Remove the final pull-back-out zoom
   segment in both `build_desktop_video()`, `build_mobile_video()`, and
   `build_new_scene_videos()` so once the screen zooms in and the workflow
   interaction completes, the video holds cleanly on the sharp completed
   screen (or fades smoothly / loops cleanly as decided).
3. **Distinct, unbranded generic hardware boxes:** Replace any Mac Studio
   or Apple-silhouette boxes across all 5 base scenes with **5 different,
   100% unbranded generic housings** — a deliberate mixture of compact
   mini-PCs and larger studio-sized desktop boxes, with zero logos, zero
   emblems, and zero recognisable vendor branding.
4. Re-measure `SCR` and `LED`/box coordinates for any regenerated scenes,
   upscale modified bases to 5K lossless PNGs, re-encode with
   `build_hero_demo.py --scene all`, bump `?v=` cache-busters in
   `index.html` and `js/app.js`, and re-run all verification gates.
