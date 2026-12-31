# Plan: Fix `city-office` Foreground/Background Perspective (`?v=27`)

> Self-contained handover plan created on 31 December 2026 for another
> Artificial Intelligence (AI) model or session to fix the perspective
> mismatch in the `city-office` hero video (`?v=26`, commit `83299a3`)
> while preserving the exact aesthetic shared with the other four scenes.
>
> Before starting: read `../vunderland/settings/AGENTS.md` and
> `AGENTS.local.md` in full. Strict British Professional English, `<= 80`
> columns, and expanded acronyms on first use apply throughout.

---

## 1. Confirmed Diagnosis (Exact Measurements)

The operator noticed that the `city-office` background looks like it was
photographed from relatively low down, while the foreground desk looks
like an office high up. **Measured geometry confirms this completely.**

### 1.1. Horizon and Elevation Mismatch (Desktop `5440x3060`)

| Layer | Source | Horizon / VP | Height |
| :--- | :--- | :--- | :--- |
| Act 2 desk | `city_office_desktop_4x.png` | `2717, 1497` | `48.9%` |
| Act 2 mat | `city_office_desktop_4x.png` | `2727, 1474` | `48.2%` |
| Act 1 desk | `city_office_hw_hero_4x.png` | `2855, 1842` | `60.2%` |
| Background | `stpauls_skyline_full.jpg` | `y=3015->2370` | `77.5%` |
| Desk edge | `B_v25_desk_4k.jpg` | `y=2352..2410` | `77.8%` |
| Canary Wharf | `canary_wharf_night_desktop_4x.png` | `2688, 1478` | `48.9%` |

1. **Two horizons ~`29%` of frame height apart:** In Act 2, the office
   eye-level horizon sits at `y ≈ 1485` (`48.5%`), while the background
   photograph's true distant horizon lands at `y ≈ 2370` (`77.5%`) —
   an `885 px` vertical conflict.
2. **Impossible height cue:** Because the peak of `22 Bishopsgate`
   (`278 m`) sits *below* the desk's `48.5%` eye-level horizon, the
   composite implies the desk floats above `300 m` while simultaneously
   showing the skyscrapers from `~60 m` up (St Paul's gallery) looking
   upwards at their lower thirds.
3. **Tilt conflict (`0°` vs `+9.9°`):** Foreground window mullions are
   dead plumb (`1358 -> 1357` and `4171 -> 4170` over `2000 px`). From
   EXIF metadata (`Panasonic DMC-ZS100`, `45 mm` 35mm-equivalent,
   `f_px ≈ 6840`, optical centre `y = 1824`), the St Paul's photo was
   tilted **`+9.88°` upwards**, making `22 Bishopsgate`'s left shaft
   lean inward by `~13 px` over `550 px` vertical directly beside plumb
   mullions.
4. **Secondary Act 1 vs Act 2 drift:** Plate A's desk vanishing point
   (`60.2%`) sits `11.3%` lower than Plate B's (`48.9%`), causing a
   subtle perspective jump across the whip-pan.

### 1.2. Why the Other Four Scenes Look Right

In `canary-wharf-night`, the desk vanishing point sits at the exact same
`48.9%` (`vy = 1478 / 3024`), **and** the exterior skyline matches it:
the distant horizon sits near eye level and the viewer looks slightly
down onto the River Thames surface at the foot of the glass. Mayfair,
Hampstead, and Harley Street were each rendered from a single unified
camera with one shared horizon.

---

## 2. Non-Negotiable Aesthetic Constraints

Preserve the exact visual identity of the other four scenes and `?v=26`:

1. **Same office architecture and materials:** Pale Portland stone side
   piers, slim dark-bronze mullions, floor-to-ceiling glazing, warm
   `10:30 AM` clear-sky daylight, low walnut desk (bottom `~22–25%` of
   frame), speckled stoneware mug on the far left.
2. **Same bespoke hardware:** Satin dark-bronze and fluted smoked-walnut
   AI appliance with brushed-brass upper bevel, knurled power button,
   and amber Light-Emitting Diode (LED) on the left front.
3. **Same Act 2 workstation:** Dark-bronze `27"` `16:9` matte-charcoal
   monitor centred on a slim tapered stand, stitched dark-espresso
   leather mat, dark-bronze mechanical keyboard with brass dial, and
   sculpted mouse.
4. **Same film choreography:** Two-Shot Architectural Cinema, locked
   camera between Act 1 and Act 2, 8-frame directional whip-pan,
   `LOCAL AI · OFFLINE` boxless callout, bezel-fitted User Interface
   (UI) with rounded corners, `2560x1440` Quad High Definition (QHD)
   desktop and `540x960` mobile outputs at `24` frames per second (fps).
5. **Do not touch the other four scenes** (`canary-wharf-night`,
   `hampstead-garden`, `mayfair-evening`, `harley-street-clinic`).

---

## 3. Recommended Strategy (Two Options, Option A Preferred)

Both options lock the **background true horizon to the foreground
office's eye-level horizon (`~48–50%` from the top in Act 1 AND Act 2)**
and eliminate all upward camera tilt.

### Option A — Real-Photo High-Altitude View (Preferred)

Matches `canary-wharf-night`'s exact visual grammar: high-floor City
suite looking **level across mid-skyscrapers and slightly down onto
rooftops and the Thames**.

- **Why it works:** Zero AI over the photograph, razor-sharp straight
  verticals, genuine London geography, and `$0` OpenRouter spend if we
  keep the existing `?v=25` / `?v=26` foreground office plates!
- **Candidate photos already on disk** under
  `~/.cache/heathandcity-hero-assets/scratch/`:
  1. `city_stock/candidates/cand6_h22_towerbridge.jpg` (`4909x3273`,
     Creative Commons Attribution 2.0 (`CC BY 2.0`), Bex Walton —
     Horizon 22 view showing Tower Bridge, Thames, 20 Fenchurch Street,
     and The Shard; note cranes near Walkie Talkie).
  2. `city_stock/candidates/cand5_h22_stpauls.jpg` (`5184x3455`,
     `CC BY 2.0`, Bex Walton — The Shard and South London from
     Horizon 22).
  3. `city_v20/h22_4.jpg` (Horizon 22 view of St Paul's, Thames, and
     distant London horizon — strong composition, check native
     resolution and licence before use).
  4. `city_v20/sp_2.jpg` (The Shard and Thames from St Paul's, bright
     clouds — check horizon height).
- **Mandatory check:** Before choosing any photo (or downloading a
  crane-free Horizon 22 / Sky Garden replacement from Wikimedia Commons
  under `CC BY 2.0` / `CC BY 4.0`), measure its true distant horizon
  `y_horizon` and verify camera tilt is near `0°` (`<= 2°`).

### Option B — Unified Single-Camera Baseline / Hybrid Re-Match

Use the earlier single-camera AI plate in
`~/.cache/heathandcity-hero-assets/upscaled_4x_bak_bespoke_aisky/`
as the **exact visual reference** for what the matched elevation looks
like, then optionally regenerate/refine with OpenRouter (balance at
handover: **`$0.6812` USD** remaining — verify before calling, and note
that four native `4K`/`2K` plates cost `~$0.40–$0.85`). Only choose
Option B if no elevated real photograph passes the crane/clarity/sky
critique.

---

## 4. Step-by-Step Execution Plan (`?v=27`)

### Step 1: Lock the Exact Foreground Masks and Horizon Target

1. Back up current active masters:
   `~/.cache/heathandcity-hero-assets/upscaled_4x/` ->
   `upscaled_4x_bak_v26/`.
2. Reuse the existing matting scripts as the starting point:
   - `~/.cache/heathandcity-hero-assets/scratch/city_v20/`
     `overlay_v26_preview.py` (desktop)
   - `~/.cache/heathandcity-hero-assets/scratch/city_v20/`
     `overlay_v26_mobile.py` (mobile)
3. **Fix the Act 1 vs Act 2 desk-perspective drift first:**
   - Measure `vy_desk` for both `A_v25_hw_4k.jpg` (`60.2%`) and
     `B_v25_desk_4k.jpg` (`48.9%`), plus mobile `C` and `D`.
   - Target a single shared eye-level horizon **`y_H = 49%`** of frame
     height (`y ≈ 1500` on `5440x3060` desktop; `y ≈ 1333` on
     `1530x2720` mobile).
   - If Plate A's desk angle still feels visibly different across the
     whip-pan, gently apply a vertical perspective warp to Plate A's
     lower desk strip only, OR derive a locked-camera Act 1 from
     Plate B (only if OpenRouter budget allows).

### Step 2: Select & Calibrate the Elevated Skyline Photograph

1. Inspect `cand6_h22_towerbridge.jpg`, `cand5_h22_stpauls.jpg`,
   `h22_4.jpg`, and `sp_2.jpg` at full resolution.
2. Check **five quantitative gates** on the chosen photograph:
   - **True horizon placement:** Position the background photo so its
     distant horizon line lands at **`y_H = 48%–52%`** of the composite
     (within `±3%` of Plate B's `48.9%` desk vanishing point — **NOT**
     `77.5%`!).
   - **Zero upward tilt:** Verify plumb verticals on major landmarks
     (e.g. The Shard / towers / vertical corners). Apply gentle
     keystone correction (`PIL.Image.Transform.PERSPECTIVE`) if needed
     so tower verticals are parallel to the office window mullions
     (`<= 1°` lean).
   - **Height realism:** Verify the viewer is looking slightly *down*
     onto rooftops and/or the River Thames immediately above the desk
     back edge (`y ≈ 2352..2410`), matching `canary-wharf-night`.
   - **Resolution & cleanliness:** Minimum `>= 4000 px` wide for
     desktop `5440x3060` (minimal upscale), crisp natural `10:30 AM`
     daylight sky, no distracting foreground cranes cutting through the
     window centre, zero AI regeneration over the photograph.
   - **Licence:** Confirm Creative Commons (`CC BY 2.0` / `CC BY 4.0`)
     with no ShareAlike or non-commercial clause, and record exact
     author, title, and source URL for the footer credit in
     `index.html`.
3. Note: with `y_H ≈ 50%`, the top `~50%` of the glass is bright blue
   sky and soft clouds (ideal clean headroom for the hero headline and
   `LOCAL AI · OFFLINE` callout!), and the bottom `~28%` above the desk
   is the dense London cityscape sloping naturally away below eye level.

### Step 3: Grade & Composite Deterministically (`composite_v27.py`)

1. Write `~/.cache/heathandcity-hero-assets/scratch/city_v20/`
   `composite_v27.py` (do not overwrite `overlay_v26_*.py`).
2. Match light direction and atmospheric haze to the office interior:
   - Pull harsh cloud highlights down gently (`p98 <= 210/255`) so
     windows do not blow out against the walnut desk and stone piers.
   - Preserve natural crisp blue sky (avoid orange sunset glare).
   - Apply subtle optical depth of field so the exterior sits naturally
     behind the glass (gentle blur only — keep landmarks readable, do
     not smudge into mush).
   - Match Act 1 and Act 2 with **identical source crop and
     destination rectangle** so the skyline never jumps on the whip-pan.
3. Composite the matted foreground office (piers, mullions, desk, mug,
   monitor, stand, leather mat, keyboard, mouse, appliance) in front of
   the background photo with tight `0.8–1.2 px` feathered edges.
4. Check `100%` zoom edge crops along the monitor bezel, mug rim,
   appliance lid, and mullion borders for halos or bleed.

### Step 4: Quantitative Verification Before Encoding

Run a Python check script on all four composited masters and print:

1. `vy_desk` for Act 1 (`A`) and Act 2 (`B`) on desktop (and `C`/`D`
   mobile).
2. `y_horizon_bg` in the composite.
3. **Pass criterion:** `|vy_desk_act2 - y_horizon_bg| <= 4%` of frame
   height (down from `29%` in `?v=26`!), and exterior tower verticals
   within `1°` of window mullions.
4. Visual side-by-side comparison against
   `canary_wharf_night_desktop_4x.png` to confirm identical elevation
   feel and aesthetic consistency.

### Step 5: Rebuild Video Assets & Wire `?v=27`

1. Install the four approved plates into
   `~/.cache/heathandcity-hero-assets/upscaled_4x/`:
   - `city_office_desktop_4x.png` (`5440x3060`)
   - `city_office_hw_hero_4x.png` (`5440x3060`)
   - `city_office_mobile_4x.png` (`1530x2720`)
   - `city_office_hw_mob_4x.png` (`1530x2720`)
2. Verify `DESK_SCR`, `DESK_BOX`, `DESK_LED`, `MOB_SCR`, `MOB_BOX`,
   `MOB_LED`, and `TWO_SHOT_SCENES["city-office"]` in
   `scripts/build_hero_demo.py` (unchanged if reusing `?v=25`/`?v=26`
   foreground geometry; re-measure if Act 1 is warped or replaced).
3. Rebuild only `city-office` (`~40 s` on Intel `i3-9100T`):
   ```bash
   python3 scripts/build_hero_demo.py --scene city-office
   ```
4. Verify outputs via `ffprobe`:
   - `img/hero-office-desktop.mp4`: `2560x1440`, `24 fps`, `10.375 s`,
     `<= 3.5 MB`.
   - `img/hero-office-mobile.mp4`: `540x960`, `24 fps`, `10.375 s`,
     `<= 1.5 MB`.
5. Bump `city-office` asset URLs from `?v=26` to `?v=27` in `index.html`
   and `js/app.js` (e.g. `js/app.js?v=20261231a`).
6. Update the skyline photo attribution in `index.html`'s footer if the
   source photograph changed.
7. Inspect live rendered screenshots (Act 1 with `LOCAL AI · OFFLINE`
   callout, whip-pan midpoint, Act 2, and zoomed-in final frame) on both
   desktop (`1920x930`) and mobile (`390x664`).

### Step 6: Documentation, Checks, Commit & Push

1. Update `docs/HERO_VIDEO_PIPELINE.md` (Section 7 item 43) and
   `STATUS.md` (Done item 130).
2. Run verification checks:
   ```bash
   python3 -m py_compile scripts/build_hero_demo.py
   node --check js/app.js
   python3 scripts/verify_site.py
   python3 scripts/verify_no_private_data.py
   ```
3. Stage only intended files, inspect `git diff --cached`, commit with a
   clear explanation of why, and `git push origin main`.

---

## 5. Key File & Path Reference

- Active repo: `/home/neville/heathandcity` (`main` at `83299a3`).
- Builder: `scripts/build_hero_demo.py`.
- Public site files: `index.html`, `js/app.js`.
- Pipeline log: `docs/HERO_VIDEO_PIPELINE.md`.
- Current OpenRouter balance at handover: **`$0.6812` USD** remaining
  (key lives in `~/vunderland/keys/openrouter.txt`; **never** print or
  commit it).
- Existing `?v=26` foreground/background scratch dir:
  `~/.cache/heathandcity-hero-assets/scratch/city_v20/`.
- Stock photo candidates dir:
  `~/.cache/heathandcity-hero-assets/scratch/city_stock/candidates/`.
- Earlier single-camera aesthetic reference:
  `~/.cache/heathandcity-hero-assets/upscaled_4x_bak_bespoke_aisky/`.

---

## 6. Execution Outcome (31 December 2026)

Option A was completed as `?v=27` with Martin Pettitt's
`The Shard, The View From The Viewing Platform` photograph
(Creative Commons Attribution 2.0 (`CC BY 2.0`)). The final
horizon gap is `0.47%` and the rectangular white-tower
vertical median lean is `0.584°`; the glass 98th-percentile
(`p98`) is `[162, 164, 190]` desktop and `[157, 162, 179]`
mobile. Rebuilt assets are `2333.4 KB` desktop and
`725.2 KB` mobile, at `24` frames per second (fps) for
`10.375 s`. `STATUS.md` Done item 130 is recorded on
`main` at close-out. This record prevents a future session
from re-running this completed handover plan.

Subsequent supersession (31 December 2026): `?v=27` was
subsequently superseded on operator direction by the Nano
Banana close-skyline `?v=28`; see `docs/HERO_VIDEO_PIPELINE.md`
item 44 and `STATUS.md` item 132 on `main`.
