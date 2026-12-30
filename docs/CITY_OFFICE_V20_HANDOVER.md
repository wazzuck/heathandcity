# Handover: `city-office` Hero Video `?v=20` Regeneration

> Written on 30 December 2026 at end of token window so the next
> Artificial Intelligence (AI) session can resume immediately without
> re-deriving context. Read `../vunderland/settings/AGENTS.md` and
> `AGENTS.local.md` first. Strict British Professional English,
> `<= 80` columns, and expanded acronyms apply throughout.

---

## 1. Completed in This Session

1. **Hero builder optimisation (`scripts/build_hero_demo.py`):**
   - Added thread-safe Region of Interest (ROI) Least Recently Used
     (LRU) caches in `_apply_box_glow()` and `_apply_device_cue()`,
     eliminating full-frame `2560x1440` `RGBA` allocations and repeated
     `GaussianBlur` passes on locked-off Act-1 plates.
   - Added `_AsyncFrameWriter` (bounded background queue) to overlap
     Pillow rendering with `ffmpeg` encoding.
   - Extended `4`-core `ThreadPoolExecutor` rendering across Act 1
     (`84` frames), Act 2 wake (`18` frames), Act 3 zoom (`36` frames),
     and Act 4 User Interface (UI) frames with thread-local fonts.
   - Verified `city_ts_desk_cue.png` and `city_ts_mob_cue.png` show
     zero visual regression.
   - Measured single-scene `city-office` times on the Intel `i3-9100T`:
     - Baseline: `3m39s` (`219 s`).
     - Pass 1 (basic caching + zoom pool): `2m42s` (`162 s`).
     - Final `--fast` (Intel Video Acceleration Application
       Programming Interface (VA-API)): **`32.9 s`** (`6.6x` faster).
     - Final production (`libx264 -preset slow`): **`38.4 s`** (`5.7x`
       faster).
2. **`city-office` `?v=19` shipped (`b5e4ef5` on `origin/main`):**
   - Real `4K` City of London photograph (`cand4_2024_no_cranes.jpg`,
     `4032x3024`, Matt Brown, 5 October 2024, Creative Commons
     Attribution 2.0 (`CC BY 2.0`)) composited behind `?v=19` windows.
   - Discreet `CC BY 2.0` footer credit added in `index.html`.
   - Other four scenes (`canary-wharf-night`, `hampstead-garden`,
     `mayfair-evening`, `harley-street-clinic`) remain untouched.
3. **Host cleanup completed (unrelated to `heathandcity`):**
   - `kay-mail.service` stopped, disabled, moved to `.disabled`, and
     masked; `wazzuck/kay` commit `9f9a8f9` guarded
     `offline_classifier/start_kay_demo.sh` so `kayharness` is skipped
     across reboots while the rest of the Kay demo runs normally.
   - `kay-fara.service` stopped, disabled, moved to `.disabled`, and
     masked; `Fara1.5-4B-Q4_K_M.gguf` and `mmproj-Fara1.5-4B-f16.gguf`
     deleted, freeing `3,557,274,368` bytes (`3.31 GiB` / `3.56 GB`)
     and `~2.44 GiB` RAM.

---

## 2. Live Environment & Budgets

- **Repository:** `/home/neville/heathandcity` (`origin/main`,
  clean after this commit).
- **Local Area Network (LAN) preview server (daemon):**
  `http://192.168.0.13:9098/?scene=city-office` (local
  `http://127.0.0.1:9098/?scene=city-office`). Restart only if down.
- **OpenRouter balance:** **`$1.9992` USD** remaining (key in
  `OPENROUTER_API_KEY` or `~/vunderland/keys/openrouter.txt`; **never**
  print or commit keys).
- **Key scratch paths (outside Git):**
  - Bespoke hardware design ref:
    `~/.gemini/antigravity-cli/brain/efb84266-ca38-4420-98dc-6a190acb84c6/`
    `city_bespoke_hero_refined_v3_1798654315164.jpg`
  - Real `4K` City photo (`CC BY 2.0`):
    `~/.cache/heathandcity-hero-assets/scratch/city_stock/candidates/`
    `cand4_2024_no_cranes.jpg` (`4032x3024`)
  - Previous compositor reference:
    `~/.cache/heathandcity-hero-assets/scratch/city_stock/`
    `composite_city_real.py`
  - Previous OpenRouter script reference:
    `~/.cache/heathandcity-hero-assets/scratch/city_bespoke/`
    `gen_bespoke.py`
  - Active 4x master plates:
    `~/.cache/heathandcity-hero-assets/upscaled_4x/`
    `city_office_{hw_hero,desktop,mobile,hw_mob}_4x.png`
  - Backups:
    `~/.cache/heathandcity-hero-assets/upscaled_4x_bak_bespoke_aisky/`
- **Note on `verify_legal_compliance.py`:** Gates 1 and 4 pass; Gates
  2 and 3 fail here because they expect `~/practice-vault` (separate
  repo not checked out in this tree).

---

## 3. Why `?v=20` Is Needed (Exact User Feedback on `?v=19`)

The user rejected the `?v=19` `city-office` visuals for four specific
reasons:

1. **Skyline blanked out in the intro (Act 1):** `f/1.8` disc bokeh
   (`radius=7.5`) plus `cue_blur=12.0` / `cue_scrim=185` on
   `LOCAL AI · OFFLINE` smudged and obscured the London skyline behind
   the appliance.
2. **Desk blocks the base of the image:** The walnut desk occupied the
   bottom `~42%` of Act 1 (`desk_y≈1762/3060`), cutting off the lower
   City architecture.
3. **Inconsistent office and backdrop between Act 1 and Act 2:** Act 1
   and Act 2 had different desk heights (`y=1762` vs. `y=2113`) and
   camera distances, making the skyline shift awkwardly at the cut.
4. **Window backdrop too bright / contrast too wide:** The `+0.42 stop`
   exposure lift and `dark_cloud` brightening blew out clouds to near
   white against the darker walnut/stone office interior.

The user also explicitly asked for **a critique of the image as you
go** (critique raw office plates before compositing, and critique the
composited plates before encoding).

---

## 4. Recommended Next Steps (`city-office` `?v=20` ONLY)

Keep the other four scenes untouched. Store scratch work under
`~/.cache/heathandcity-hero-assets/scratch/city_v20/`.

1. **Generate a locked-camera, low-desk office set via OpenRouter
   (`google/gemini-nano-banana-3`, native `4K`/`2K`):**
   - Generate **`B_v20_desk_4k.jpg`** (`16:9`, `4K`) FIRST as the
     anchor room: warm, well-lit interior (no silhouetted stone);
     **low walnut desk occupying only bottom `24%-26%` of the frame**
     so `~74%` is soaring glass; ceramic mug strictly left of the
     glass; lower-mounted dark-bronze `27"` matte-charcoal `16:9`
     monitor centred; matching keyboard/mouse on espresso leather mat;
     exact bespoke dark-bronze & fluted smoked-walnut AI appliance on
     the right.
   - Derive **`A_v20_hw_4k.jpg`** (`16:9`, `4K`) **directly from
     `B_v20_desk_4k.jpg` with locked camera** — same piers, mullions,
     lighting, mug, and **same low desk horizon (`~74%-76%`)**; remove
     only monitor, stand, mat, keyboard, and mouse; place only the
     bespoke AI appliance centred on the low desk.
   - Repeat for mobile (`9:16`, `2K`): **`C_v20_mob_desk_2k.jpg`**
     (anchor, desk `~72%` down) -> **`D_v20_mob_hw_2k.jpg`** (locked
     camera).
2. **Critique Gate A (before compositing):** Visually inspect all four
   raw plates at high resolution and verify desk horizon `y%` and
   mullion `x` positions match within `<= 2%` between Act 1 and Act 2
   on both desktop and mobile. Report the critique honestly to the
   user; regenerate any drifting plate before compositing.
3. **Composite real `4K` City backdrop (`cand4_2024_no_cranes.jpg`,
   zero AI over the photo):**
   - **Fix brightness/contrast:** Remove the `+0.42 stop` lift and
     milky cloud lift. Gently pull highlights down (`-0.28 stop`
     shoulder so peak clouds sit around `185-208/255`), lift lower
     building midtones slightly (`+0.12`), preserve natural crisp blue
     sky (`sat 0.98`), use mild top-16% sky darkening (`0.14`) for the
     headline, and apply a slight interior lift (`+0.10 stop`) if
     needed. Print `mean_window_luma`, `p98_window_luma`, and
     `mean_interior_luma` to confirm balanced dynamic range.
   - **Fix skyline presence:** Crop `cand4` tightly vertically
     (`y≈180..1864`, above the Millennium Bridge/barge) with **identical
     world placement** in Act 1 and Act 2, and subtle crisp depth of
     field: `radius=2.0` (Act 1) / `1.0` (Act 2) desktop; `radius=1.2`
     / `0.6` mobile.
   - Use pixel-grid overlays to measure exact outer masks (panes, desk
     horizon, appliance lid, monitor rounded rect, tapered stand, mug)
     and inspect 100% zoom edge crops.
4. **Critique Gate B (before encoding):** Inspect all four composited
   plates + zoom strip at high resolution and run 3 parallel multimodal
   critique agents (OpenCode) scoring skyline clarity, low desk height,
   Act-1/Act-2 consistency, and window-to-interior contrast balance.
   Report findings and refine deterministically if needed.
5. **Update coordinates, encode (`~38 s`!), verify live & ship `?v=20`:**
   - Back up `upscaled_4x/` to `upscaled_4x_bak_v19/`, install new
     plates, update `DESK_SCR/BOX/LED`, `MOB_SCR/BOX/LED`, and
     `TWO_SHOT_SCENES["city-office"]` in `scripts/build_hero_demo.py`.
   - Reduce `cue_blur` (`12.0` -> `3.0`) and `cue_scrim` (`185` ->
     `115`) so `LOCAL AI · OFFLINE` never blanks out the skyline.
   - Run `time python3 scripts/build_hero_demo.py --scene city-office`
     (only `~38 s` now!), verify `ffprobe` (`2560x1440` <= `3.5 MB`,
     `540x960` <= `1.5 MB`, `24 fps`, `10.375 s`), inspect rendered
     frames at high resolution.
   - Bump `city-office` `?v=19` -> `?v=20` in `index.html` and
     `js/app.js` (`js/app.js?v=20261230h`), keep the `CC BY 2.0` footer
     credit, update `docs/HERO_VIDEO_PIPELINE.md` (Section 7 item 36)
     and `STATUS.md` (Done item 123).
   - Run `py_compile`, `node --check`, `scripts/verify_site.py`,
     `scripts/verify_no_private_data.py`, and headless Playwright
     Chromium on `http://127.0.0.1:9098/?scene=city-office` (desktop
     `1920x930` + mobile `390x664`). Inspect live screenshots, stage
     only intended files, commit, and `git push origin main`.
