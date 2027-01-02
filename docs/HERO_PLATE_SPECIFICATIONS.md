# Hero Plate Specifications

> Purpose: one prompt-ready specification per hero film plate, so any
> future generation starts from a frozen, measurable brief instead of
> a fresh guess. There are 20 plates: five scenes
> (`city-office`, `canary-wharf-night`, `hampstead-garden`,
> `mayfair-evening`, `harley-street-clinic`) × four plate roles
> (Act 1 desktop hero, Act 1 mobile hero, Act 2 desktop room,
> Act 2 mobile room).
> Language: British Professional English throughout.
> Status: template fixed 31 December 2026; first entry completed
> (`canary-wharf-night` Act 1 desktop); remaining entries to be
> completed one at a time, on operator review.

---

## 1. How this document relates to the rulebook

1. The binding numeric gates live in
   `docs/HERO_IMAGE_CONSISTENCY_RULES.md` (centring, box shares,
   horizon, plumb verticals, LED containment, grading limits,
   verification procedure). This document does not restate or
   override them; it records, per plate, the scene-specific brief
   that a generation must satisfy *in addition*.
2. If this document and the rulebook disagree, the rulebook
   prevails and this document must be corrected in the same change.
3. No generation prompt may be written for a plate whose entry
   here is incomplete. A specification is completed only when
   every field in section 2 is filled or explicitly marked
   "as current plate".
4. Work proceeds one plate at a time. Replacing a plate follows
   rulebook section 11 in full (plus rulebook §13.8 for Nano
   Banana 3 multi-turn, hard-mask and direct-upsample mechanics
   and `docs/HERO_IMAGE_REPEATABLE_PROTOCOL.md` for checkpoint
   promotion); this document is step zero of that procedure.

## 2. Specification template (every plate)

Each entry must record, in this order:

1. **Film moment** — act, form factor, frames or seconds at which
   the plate is on screen, and what the camera does on it.
2. **Master file and size** — exact PNG file name, master pixel
   size, logical size, and the builder or scene-config file that
   holds its constants.
3. **Subject** — the hero object(s): physical description,
   finish, branding (always unbranded), and the LED. One hero
   object in Act 1; monitor, keyboard, mouse and appliance in
   Act 2.
4. **Camera and composition** — viewpoint, perspective, horizon
   row, and the box (and screen, in Act 2) shares of frame, with
   current measured values and the target values where a change
   is intended.
5. **Background** — the room and view beyond it, and the pair
   plate it must match so the whip-pan shows no jump.
6. **Light and grade** — direction and colour temperature,
   time of day, highlight behaviour, sharpness balance between
   foreground and background, and the intended texture (for
   example clean and crisp, without grit or heavy grain).
7. **Defects to correct** — operator-observed defects in the
   current plate, each translated into a measurable target or a
   named rulebook gate. "As current plate" where none.
8. **Forbidden** — people, logos, readable text, second
   appliances or monitors (Act 1), half-sliced edge objects,
   patch artefacts, letterbox or blurred bands, and any other
   plate-specific exclusions.
9. **Acceptance** — remeasured constants, 100% magnification
   edge and appliance-zone inspection, before-and-after sheets
   (full frame and 100% crop), and the rulebook section 11
   evidence (checker, `ffprobe`, browser frames at the Act 1
   cue, whip-pan, wake and final zoom).
10. **Generation notes** — draft-and-finish model route, reference
    resizing, native resolution, credit-floor check and cost
    logging, by cross-reference to rulebook section 13.2 rather
    than repetition.

## 3. Plate index

| Scene | Act 1 desktop hero | Act 1 mobile hero | Act 2 desktop room | Act 2 mobile room | Specification status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `city-office` | `city_office_hw_hero_4x.png` | `city_office_hw_mob_4x.png` | `city_office_desktop_4x.png` | `city_office_mobile_4x.png` | Act 1 and mobile Act 2 proportion brief §4.2; current values for all plates in §3.1 |
| `canary-wharf-night` | `canary_wharf_night_hw_hero_4x.png` | `canary_wharf_night_hw_mob_4x.png` | `canary_wharf_night_desktop_4x.png` | `canary_wharf_night_mobile_4x.png` | Desktop history in §4/§4.0 (current state note at top of §4 governs); mobile Act 1 & Act 2 brightness/motion state and all live values in §3.1 |
| `hampstead-garden` | `hampstead_garden_hw_hero_4x.png` | `hampstead_garden_hw_mob_4x.png` | `hampstead_garden_desktop_4x.png` | `hampstead_garden_mobile_4x.png` | Act 1 and Act 2 brushed-silver and CV proportion brief §4.3; current values in §3.1 |
| `mayfair-evening` | `mayfair_evening_hw_hero_4x.png` | `mayfair_evening_hw_mob_4x.png` | `mayfair_evening_desktop_4x.png` | `mayfair_evening_mobile_4x.png` | Proportion-verified brief §4.4 (live `?v=36`/`?v=46` unchanged); current values in §3.1 |
| `harley-street-clinic` | `harley_street_clinic_hw_hero_4x.png` | `harley_street_clinic_hw_mob_4x.png` | `harley_street_clinic_desktop_4x.png` | `harley_street_clinic_mobile_4x.png` | Single groove-LED and CV proportion brief §4.5; current values in §3.1 |

Current builder constants for every plate live in `scripts/build_hero_demo.py`
(`TWO_SHOT_SCENES`, Act 1, and `DESK_*` / `MOB_*` for `city-office`) and
`scripts/hero_scenes.py` (`NEW_SCENES`, Act 2 for the other four scenes). Under
`AGENTS.local.md` policy 8 (2 January 2027), this file, the rulebook §3.1
benchmark table, `HERO_VIDEO_PIPELINE.md`, `HERO_IMAGE_REPEATABLE_PROTOCOL.md`,
`ARCHITECTURE.md`, `STATUS.md` and the handover files are updated together in
the same commit as every hero plate or film change.

### 3.1 Current installed values for every scene (2 January 2027)

All `hw_box` and `hw_led` values below are in 1344×756 logical coordinates.
`DESK` values for `city-office` use the same 1344×756 logical basis; mobile
coordinates use 756×1344. `city-office` mobile Act 2 uses module constants
`MOB_SCR` (217.41, 865.69, 508.45, 1013.93), `MOB_BOX` (523.5, 1027.0, 733.5,
1097.0) and `MOB_LED` (560.12, 1081.09) in `scripts/build_hero_demo.py` .

| Scene | Master size (Act 1 desk / Act 2 desk) | `hw_box` | `hw_led` | Box share W × H | Centre x / bottom | `desk_scr` / `desk_box` (`city-office` uses `DESK_*`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `city-office` | 5440×3060 / 5440×3060 | (435.07, 510.92, 908.19, 644.33) | (482.26, 588.0) | 35.20% × 17.65% | 49.97% / 85.23% | `DESK_SCR` (519.56, 402.21, 825.42, 570.95); `DESK_BOX` (899.54, 544.02, 1173.04, 640.87) |
| `canary-wharf-night` | 5376×3024 / 5440×3060 | (512.5, 513.5, 828.5, 664.25) | (710.97, 561.4) | 23.51% × 19.94% | 49.89% / 87.86% | `desk_scr` (492.0, 329.0, 852.0, 553.5); `desk_box` (888.0, 511.5, 1149.25, 652.5); `desk_led` (1123.25, 554.34) |
| `hampstead-garden` | 5440×3060 / 5440×3060 | (506.45, 485.95, 835.75, 644.58) | (808.9, 580.6) | 24.54% × 20.98% | 49.96% / 85.26% | `desk_scr` (498.0, 333.0, 843.0, 529.0); `desk_box` (875.32, 528.53, 1048.43, 614.89); `desk_led` (1024.4, 584.4) |
| `mayfair-evening` | 5376×3024 / 5376×3024 | (463.25, 432.75, 890.25, 628.75) | (845.38, 497.72) | 31.77% × 25.93% | 50.35% / 83.17% | `desk_scr` (493, 288, 849, 490); `desk_box` (848, 514, 978, 577); `desk_led` (960.0, 544.0) |
| `harley-street-clinic` | 5440×3060 / 5440×3060 | (569.96, 325.87, 772.8, 643.34) | (755.44, 596.1) | 15.09% × 41.99% | 49.95% / 85.10% | `desk_scr` (471, 267, 872, 495); `desk_box` (877, 481, 956, 604); `desk_led` (947.6, 583.04) |

Live URL cache tags and motion/glow settings:

| Scene | Desktop `?v=` | Mobile `?v=` | `ACT1_DESKTOP_BOX_TOP_MP4` | `ACT1_MOBILE_BOX_TOP_MP4` | Act 1 glow / pulse | Motion options |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `city-office` | 38 | 50 | 973.18 | 680.9 | `halo` / default pulse | `smooth_zoom` False, `act1_breath` 0.1304 |
| `canary-wharf-night` | 37 | 54 | 978.1 | 671.43 | `pinpoint` / `single_brief`, `led_ripples` False | `smooth_zoom` True (mobile Act 1 uses `_act1_mobile_smooth_crop`) |
| `hampstead-garden` | 47 | 55 | 925.62 | 686.74 | `halo` (all scenes unchanged glow) | `smooth_zoom` True, `zoom_sharpen_strong` True, `desk_crf` 31 |
| `mayfair-evening` | 36 | 46 | 824.29 | 619.54 | `pinpoint` mobile / `halo` desktop | `smooth_zoom` False |
| `harley-street-clinic` | 44 | 49 | 620.7 | 529.41 | `pinpoint`, `led_ripples` False, `act2_led_glow` True | `smooth_zoom` False |

`js/app.js` script tag: `js/app.js?v=20270102l`. Encoding CRF:
`canary-wharf-night` `desk_crf` 29 and `mob_crf` 26; `hampstead-garden`
`desk_crf` 31; `city-office` `desk_crf` 25; default CRF elsewhere. All desktop
MP4s are below 3.5 MB.

Native mobile masters (`mob_hw_base` and `mob_base`):

- `city-office` (mobile `?v=50` ): Act 1 `city_office_hw_mob_4x.png`
  (1530×2720), `mob_hw_box` (140.77, 953.26, 616.09, 1143.56), `mob_hw_led`
  (188.57, 1085.35), `ACT1_MOBILE_BOX_TOP_MP4` 680.9 — unchanged head-on
  elevated reference angle. Act 2 `city_office_mobile_4x.png` replaced on 2
  January 2027 by `turn02_conversation_0.png` of
  `city-prop-mob-a2-v2-2027-01-02` (1530×2720, chain `1 → 2` , SHA-256
  `b373a34aa5e670af0adaa5320259a0e325b6fa1cf53e010de30a4504bd8d5105` ,
  `verify_hero_lineage.py` exit 0 with 3 critic ACCEPTs), fixing the old Act 2
  chassis that was ~16% too tall (`Hb_seam/Wf` 0.275 vs 0.237 on Act 1, grille
  black-slit `H/W` 0.534 vs 0.446). New Act 2 body ratio matches Act 1 within
  pose tolerance and the live wide-angle cloudy skyline is preserved to MAE
  0.66. `MOB_BOX` (523.5, 1027.0, 733.5, 1097.0), `MOB_LED` (560.12, 1081.09)
  (bright bead above power button), `MOB_SCR` (217.41, 865.69, 508.45, 1013.93).
  Rebuilt `--mobile-only` (`mob_crf` 20, MP4 1,356,476 bytes, 10.375 s); desktop
  `?v=38` untouched.

- `canary-wharf-night` (mobile `?v=54`, `mob_crf` 26 — master PNGs unchanged
  from the `?v=39` relit pair): mobile Act 1 `turn07_conversation_0.png`
  (1530×2720, `canary-mob-bright-act1-2027-01-02` , chain `1 → 2 → 5 → 6 → 7` )
  and mobile Act 2 `turn02_conversation_0.png` (1530×2720,
  `canary-mob-bright-act2-2027-01-02` , chain `1 → 2` ) — verified by the
  cross-scene proportion audit as matching one chassis (`H_seam/W` 0.514 and
  0.504 vs desktop 0.472 and 0.468; no Canary master regenerated). `mob_hw_box`
  remeasured on true outer chassis bounds to **(182.0, 940.0, 589.0, 1166.0)**
  (replacing stale (149.22, 888.92, 588.99, 1181.44) which sat on window
  mullions 33 px left of and 51 px above the device — shares now 53.84%w ×
  16.82%h, centre x 50.99%, top 69.94%, bottom 86.76%); `mob_hw_led` (451.72,
  1029.94) (measured bead (451.74, 1029.87)). `ACT1_MOBILE_BOX_TOP_MP4` =
  **671.43** (exact `round(940.0*960/1344, 2)` ; wobble gate and
  `check_headline_map_sync` pass and `LOCAL AI` clears the lid). `mob_scr`
  (70.40, 798.15, 437.49, 1007.43), `mob_box` (480.78, 940.31, 710.54, 1099.91),
  `mob_led` (685.13, 1002.75). Recalibrated `ACT2_KEYBOARD_MOUSE` mob ROIs
  (`keyboard` (112, 1098, 354, 1136), `mouse` (416, 1108, 462, 1144), `wood_ref`
  (140, 1152, 340, 1168)). Rebuilt `--mobile-only` (MP4 1,234,591 bytes, 9.7917
  s); desktop `?v=37` untouched.

Mobile anti-aliasing fix (`?v=51` → `?v=54`, 2 January 2027): rebuilt
`--mobile-only` with `_crop_resize_float(..., anti_alias=True)` (half-size
Lanczos pre-filter + 2× supersampled float affine + Lanczos downsample) on
`smooth_zoom` Act 1 and Act 3 to eliminate staircase tears on device lid
diagonals reported by the operator. Master PNGs, `box` constants and `mob_crf`
26 unchanged; MP4 715,637 bytes, duration 9.791667 s, poster 90,786 bytes;
desktop `?v=37` byte-identical.

- `hampstead-garden` (mobile `?v=55`): `hampstead_garden_hw_mob_4x.png`
  (1530×2720 `turn02` of `hamp-canon-mob-a1-v2-2027-01-02`, chain `1 → 2`) and
  Act 2 `hampstead_garden_mobile_4x.png` (1530×2720 `turn03` of
  `hamp-canon-mob-a2-v2-2027-01-02`, chain `1 → 3` — Turn 2 rejected outlier
  excluded). `mob_hw_box` `(138.95, 961.43, 615.71, 1210.8)`, `mob_hw_led`
  `(578.0, 1100.3)`, `ACT1_MOBILE_BOX_TOP_MP4` `686.74`; Act 2 `mob_box`
  `(476.2, 995.2, 610.0, 1080.1)`, `mob_led` `(597.4, 1056.7)`, `mob_scr` `(108,
  679, 646, 982)`; recalibrated `ACT2_KEYBOARD_MOUSE` mob ROIs per §4.3. Both
  pass forensic CV single-chassis measurement.

Mobile anti-aliasing fix (`?v=48` → `?v=55`, 2 January 2027): rebuilt
`--mobile-only` with `_crop_resize_float(..., anti_alias=True)` on `smooth_zoom`
Act 1 and Act 3 to eliminate staircase jaggies on the open Crittall door
diagonal frames and garden diagonals (and device lid corners) reported by the
operator. Master PNGs (hashes above unchanged), `hw_box` /`mob_hw_box`/`mob_box`
and `mob_crf` 20 unchanged; MP4 1,566,673 bytes, duration 9.500000 s, poster
127,796 bytes; desktop `?v=47` byte-identical.

- `mayfair-evening`: `mayfair_evening_hw_mob_4x.png` (1530×2720 native 2K
  `conversation` `turn06_conversation_0.png` from session
  `mayfair-mob-bright-act1-2027-01-02`, chain `1 → 2 → 3 → 6`, SHA-256
  `915224055e157ac4266276b806a3ebe69b758218b6cb2f850d76d702a8279cb0`), mobile
  `?v=46` (`--mobile-only`; desktop stays `?v=36`). Brighter ribbed front grille
  (`mob_hw_box` `(84.74, 867.35, 671.49, 1165.56)` unchanged, `mob_hw_led`
  `(595.11, 1003.09)`, `ACT1_MOBILE_BOX_TOP_MP4` `619.54` unchanged) with
  mobile-only `mob_led_glow_style` `"pinpoint"` and `mob_led_ripples` False.

- `harley-street-clinic`: `harley_street_clinic_hw_mob_4x.png` (1530×2720 native
  2K `role: conversation`), master `turn02_conversation_0.png` from session
  `medical-mob-top-glow-2027-01-02` (chain `1 → 2`, SHA-256
  `6f490dbbdcb00c09e8d3dfde6f30a378df1c0732456210ba317718428fafa95c`,
  `verify_hero_lineage.py` exit 0 with 3 critic ACCEPTs), mobile `?v=45`
  (rebuilt `--mobile-only`; desktop stays `?v=44`). Cream front panel 100%
  blank; ONE round amber LED on the right metallic strip at `mob_hw_led`
  (508.94, 1132.59) (FWHM 4.94×4.94 logical px). `mob_hw_box` `(222.85, 741.18,
  533.65, 1200.21)` (41.11%w × 34.15%h, centre x 50.03%, top 55.15%, bottom
  89.30%), `ACT1_MOBILE_BOX_TOP_MP4` `529.41`, `top_strip_mae` 43.176 (≥20
  gate), `pinpoint` glow and `led_ripples` False — eliminates both the legacy
  `halo` box-ring glow along the top line and the old cream-panel LED glow.

- Mobile Act 2 update (2 January 2027, mobile `?v=49` ):
  `harley_street_clinic_mobile_4x.png` replaced by `turn03_conversation_0.png`
  (1530×2720, chain `1 → 2 → 3` ) from `harley-ledfix-mob-a2-2027-01-02`
  (SHA-256 `4cdc11635fba30c85a5d0b1537d0fe06a53e459e09467462391c8897709362f0` ,
  `verify_hero_lineage.py` exit 0 with 3 critic ACCEPTs) to remove a second
  baked amber dot at logical `(544.0, 1067.4)` on the cream front panel (old
  `mob_led` `(544.0, 1064.0)` pointed at that extra dot). Now ONE round
  warm-amber bead in the right groove at `mob_led` **(564.28, 1067.93)**;
  `mob_box` unchanged `(506, 961, 571, 1080)` , `mob_scr` `(188, 724, 567, 942)`
  , `mob_crf` 20 (MP4 730,927 bytes, 9.500 s). Desktop `?v=44` untouched.
  Recalibrated `ACT2_KEYBOARD_MOUSE` Harley ROIs per §4.5.

Cross-scene Act 2 keyboard and mouse rule (rulebook §3.1 and §12): every `desk_base` and
`mob_base` (all five desktop and all five mobile Act 2 masters) has a wireless
keyboard and mouse on the desk in front of the monitor stand base, verified by
`ACT2_KEYBOARD_MOUSE` in `scripts/build_hero_demo.py` and
`check_act2_keyboard_and_mouse_rule` in
`scripts/verify_hero_image_consistency.py`.


---

## 4. `canary-wharf-night` — Act 1 desktop hero

Status (current 2 January 2027): the live installed Canary Wharf
desktop Act 1 master is the native 4K `W3` flat-frontal glass-wall
hero (`hw_box` (512.5, 513.5, 828.5, 664.25) = **23.51%w ×
19.94%h**, centre 49.89%, bottom 87.86%, `hw_led` (710.97, 561.4),
`pinpoint` glow, `led_ripples` False, `single_brief` pulse,
`smooth_zoom` True, `desk_crf` 29, `ACT1_DESKTOP_BOX_TOP_MP4`
978.1, live desktop `?v=37`). Mobile Act 1 uses
`canary-mob-bright-act1-2027-01-02` Turn 7 (relit for 50% phone
brightness plus soffit shadow balance; live mobile `?v=54` after the
`mob_hw_box` correction and Lanczos anti-aliasing rebuild, master PNGs unchanged).

Historical status below preserved for audit trail — the field 7b
15% width target, the §4.1 Stage B 15% prompt, and §4.0 items 12–13's
25.3% / 25.9% / 37.65% snapshot are SUPERSEDED by the live values
above and in §3.1. The earlier statement that the shipped master was
still the pre-replacement view is likewise superseded (the `W3`
native 4K pair was installed 1 January 2027).

1. **Film moment.** Act 1 opening hero on desktop. The lone
   appliance fills the first shot with the baked-in
   `LOCAL AI · OFFLINE` callout above its lid; the camera pushes
   in box-centred from magnification 1.00 to 1.15 over frames
   0–68, then the whip-pan moves to Act 2. All Act 1 gates are
   measured at frame 0 (scale 1.0).
2. **Master file and size.** `canary_wharf_night_hw_hero_4x.png`,
   5376×3024 px (stored outside the repository in the master
   assets directory); logical size 1344×756. Constants:
   `hw_box`, `hw_led`, `orig_hw_size` in
   `TWO_SHOT_SCENES["canary-wharf-night"]`,
   `scripts/build_hero_demo.py`.
3. **Subject.** One sculptural hero object only: the larger
   angular matte-black unbranded workstation cuboid for this
   scene, with one tiny amber front LED pin-light. The LED is
   an unlit pin-light surface in the plate, with no baked-in
   halo or flare; the builder renders the glow at the measured
   LED point. Orientation (operator, 31 December 2026,
   corrected same day): mainly front-facing with a slight
   three-quarter turn — the front face dominates (about
   60% to 70% of the visible width), the flat top face is
   fully visible including its back corner, and one narrow
   side face (about 30% to 40%) is clearly readable. The
   corner must NOT point directly at the camera, and a
   dead front-on pose with no readable side face is
   equally a defect (rulebook §3, rules 11 and 13). The
   LED sits on the front face. No
   competing workstation,
   monitor or second appliance in frame (rulebook §3, rule 6).
4. **Camera and composition.** Exact same composition as the
   installed plates (operator, 31 December 2026): same office
   viewpoint, mullion positions and desk horizon as the
   Act 2 desktop plate, and the cityscape at roughly the
   same close distance and scale as the installed masters —
   never zoomed out to a distant skyline. Current measured
   values of the shipped master (logical units):
   `hw_box` (502, 460, 842, 660) — width 25.3% of frame,
   height 26.5%, centre 50.0%, bottom 87.3%;
   `hw_led` (695, 589), inside the box. Gates:
   centre 50% ±1.5%, width and height at least 14% each, LED
   strictly inside the box (rulebook §3).
   Target box size: see field 7b.
5. **Background.** (Superseded in part by section 4.0 below and
   rulebook §3 rule 14 from 1 January 2027: night-time image,
   minimal water, office INSIDE Canary Wharf viewpoint, real
   night photographs used as inspiration inputs to Nano Banana
   3 generation — see §4.0 and rulebook §13.7 rule 3(c) which
   govern wherever this field's older real-photograph-only or
   close-across-wide-water wording differs.) Night glass
   office as in the installed
   older plates (operator, 31 December 2026): a totally
   glazed wall of floor-to-ceiling **reflective** glass
   across the full frame width, the upper panes carrying
   subdued reflections of the interior ceiling, coffers
   and cove lighting; dark slim mullions falling in the
   gaps between towers (no tower split down its centre,
   rulebook §7, rule 11); not a corner window — the glass
   is one flat frontal plane parallel to the camera.
   Canary Wharf towers close across the water, filling
   the panes (never a distant miniature skyline), warm
   interior cove lighting against a cool blue night. The
   view itself MUST be a real photograph, not an
   AI-generated or re-rendered skyline (operator, 31
   December 2026; rulebook §13.7, rule 3). Photograph
   brief (operator, 31 December 2026, after rejecting
   a murky Greenwich-bank night view): towers CLOSE and
   dramatic, filling the panes; sky BRIGHT and CLEAN
   (vivid blue hour, deep blue night, or crisp daylight)
   — no murky grey cloud, fog or muddy night sky; towers
   well lit and crisp against the sky; licence CC BY
   2.0 or 4.0 only; at least 4000 px on the long edge.
   The
   background must remain identical or pair-matched to the
   Act 2 desktop plate outside the foreground mask, with no
   visible jump at the whip-pan (rulebook §7, rules 1–3:
   horizon 48–52%, plumb verticals within 1°).
6. **Light and grade.** Cinematic realism: crisp and clean, but
   not gritty — low-noise surfaces, no heavy grain, no gritty
   texture, and no flat computer-graphics panes (the glass
   reflections of field 5 are part of the grade). The
   ceiling soffit stays dark: **no white or cream border
   or band along the top edge** (operator, 31 December
   2026), only thin warm cove lines at the ceiling edges
   beside the glass (rulebook §3, rule 12). The foreground
   cuboid is the sharpest element;
   distant towers sit slightly softer without exceeding the
   gentle-blur limit (rulebook §7, rule 5). Interior warmth and
   exterior coolness must read as one photograph (§7, rule 9).
7. **Defects to correct** (operator, 31 December 2026; field 7b's
   14.5–15.3% size target is SUPERSEDED by §4.0 hero-scale rule and
   the 1 January 2027 operator-approved W3 4K installation at
   23.51%w — see `docs/HERO_VIDEO_PIPELINE.md` rebuild record):
   - **7a. Cityscape glow.** The lit towers glow too strongly.
     Target: window lights rolled off below blown-out white,
     no sparkle, bloom or starburst flare; tower silhouettes
     and edges remain crisp; muted luminance overall, with the
     warm interior practicals subordinate. Because this plate
     shares its background with Act 2, the grade must be
     applied pair-coherently (rulebook §7, rule 2 and §13.4):
     either one graded background used by both plates, or a
     regenerated pair — never a dimmer Act 1 alone.
    - **7b. Box scale across the cut — CONFIRMED TARGET.** The
      Act 1 box (340×200) is far larger than the same
      appliance beside the monitor in Act 2 (`desk_box`
      126×80 in `scripts/hero_scenes.py`): a 2.7× linear
      shrink across the whip-pan (rulebook §13.5). Confirmed
      target (operator, 31 December 2026): about
      195–205×125–135 logical px (14.5–15.3% wide,
      16.5–17.9% high), roughly 1.5–1.6× the Act 2 linear
      size, measured as the angled bounding box (field 3).
      Rationale recorded: Act 1 is a deliberate hero
      close-up — the appliance is shown off at closer
      camera distance, then revealed beside the monitor
      in Act 2 — so a modest enlargement is intentional
      film grammar, provided the object, desk contact,
      background and light remain identical. The 1.15× Act 1
      push-in supplies further emphasis on screen while
      frame 0 stays at the confirmed size. The range keeps
      a safety margin above the 14% minimum gates (§3,
      rule 2). A measured FLUX box (267×176) was accepted
      only with a since-reverted plate and is NOT a target;
      the size is set deterministically when the cuboid is
      composited. Rejected alternatives, recorded so they
      are not revisited without new evidence: exact Act 2
      match (about 126×80 px) — most coherent across the
      cut, but fails the minimum-prominence gates and loses
      the hero reading; modest reduction (about 240×160 px)
      — still a hero shot, but the 1.9× shrink across the
      cut remains noticeable.
     Any rescale must anchor at the box centre-x and bottom
     contact point, rebuild the contact shadow, and remap the
     box and LED constants in the same commit (§13.5, rule 3).
8. **Forbidden.** People; branding or logos; readable text
   (the callout is composited by the builder, never generated);
   a second appliance or monitor; half-sliced objects at any
   frame edge; mirror-fill or pasted-rectangle object removal;
   letterbox, pillarbox or blurred bands on this plate; a
   corner window or angled side walls; a tower split down
   its centre by a mullion; a dead front-on or corner-on
   hero pose; a bright white border along the top edge;
   matte computer-graphics glass without interior
   reflections; a distant miniature skyline.
9. **Acceptance.** Remeasured `hw_box`/`hw_led` committed with
   the master; LED glow verified on the physical LED point and
   the callout above the lid in rendered frames;
   `python3 scripts/verify_hero_image_consistency.py` passing;
   100% edge and appliance-zone inspection; before-and-after
   sheets (full frame and 100% crop of the box zone); evidence
   recorded in `docs/HERO_VIDEO_PIPELINE.md` and `STATUS.md`
   (rulebook §11 and §13.6).
10. **Generation notes — staged route (operator-confirmed
    31 December 2026).**
    - **Stage A, deterministic first (zero AI spend).** Regrade
      the shared background pair-coherently from the native
      masters (field 7a targets) and matte-rescale the existing
      cuboid foreground to the field 7b target, anchored at the
      box centre-x and bottom contact point, with the contact
      shadow rebuilt and the box and LED constants remapped by
      the exact affine transform (rulebook §8 and §13.5). This
      mirrors the method behind the accepted city-office /
      St Paul's plate: photographic background, clean matted
      foreground, deterministic zoned grade, no regeneration
      (pipeline items 42 and 52). Stage A is inspected against
      the city-office plate as the acceptance comparator at
      100% crops (verticals, highlight roll-off, noise,
      skyline separation) — as a comparator, not a generation
      reference. If Stage A passes operator review and the
      field 9 gates, no AI generation follows. Trial outcome
      (31 December 2026, scratch candidates in
      `candidates_canary_stageA/`): Stage A failed the field 9
      inspection — no pure background plate exists for this
      scene, and every deterministic fill seams or leaks at
      100% magnification: Act 2 pixels leaked its
      keyboard/mouse and smeared the skyline (A2); the best
      trial (A4, aligned `?v=33` background) still showed
      faint ghost bands on the desk; row-wise desk extension
      read as a pale rectangle because the covered desk sat
      in the old box's shadow (A5); the whole-candidate
      background showed that candidate's own off-centre box
      (A6). A deterministic matte also cannot re-pose the
      cuboid to the field 3 hero angle. Stage B is therefore
      the active route. The current master was backed up to
      `upscaled_4x_bak_stageA_pre_angle/` before generation,
      and the OpenRouter balance was checked above the $1.50
      floor before the first paid call.
    - **Stage B (active).** Two-reference
      AI edit (§4.1): reference 1 is the Act 2 desktop room
      master (locked camera, desk, mullions, lighting and true
      appliance scale); reference 2 is the current Act 1 hero
      plate (exact appliance design), following pipeline
      item 56. One scene only — no batching (§13.6, rule 14).
      Draft at low resolution, select one keeper from several
      candidates, finish at native resolution (§13.2–13.3);
      references resized before upload (desktop at most
      1536 px wide); credit balance at least $1.50 checked
      before any paid call, with per-call cost logged; master
      backed up before replacement (§13.2, rule 5). The field
      7b target is stated in the prompt as a measured size,
      not a hope. Stage B outcome (31 December 2026): three
      2K drafts ($0.2055 total). Draft 1 kept the room but
      copied the old box size and pose; draft 2 produced a
      corner-on diamond angle (rejected by the operator:
      the front face must dominate, field 3) still at the old
      size; draft 3 is the empty-room background with the
      appliance removed. The accepted route is therefore:
      matte the front-mainly cuboid from a draft-1-style
      generation, rescale it deterministically to the field
      7b target, and composite it onto the generated empty
      background — the model is not relied on for the final
      size. Angle approved by the operator on
      31 December 2026 (composite 2). Next: repeat at native
      5376×3024 (rulebook §13.3 forbids upscaling the 2K
      draft and calling it native), apply the same grade
      pair-coherently to the Act 2 desktop master, measure
      the new constants, and follow §11. Further trials
      (31 December 2026, all rejected or superseded): the
      4K composite candidate was rejected by the operator —
      matte polygon chopped the lid's back corner (now
      rulebook §13.7, rule 4) and five chained generations
      made the background painterly (§13.7, rules 1–2). A
      single FLUX 3.1 Quality generation from the installed
      masters (5333×3000, $0.28) gave a photographic
      skyline and the correct front-mainly pose at a
      measured 267×176 logical px (centred 50.0%, LED
      about (736,605)), but carried a bright white border
      along the top edge (now §3, rule 12) and remains a
      candidate only with that border removed. Nano Banana
      scratch trials (1K, $0.05–$0.07 each) repeatedly lost
      the angled hero pose, placed the box off-centre or
      oversized, introduced a corner window, and rendered
      flat computer-graphics glass (now §3, rules 12–13
      and §7, rule 11); the FLUX scratch trial was
      architecturally correct but zoomed out with a distant
      generic skyline. At that point no candidate from
      these trials was installed.
     - **Outcome (31 December 2026).** The Nano Banana
       single-4K generation ($0.1263) and the Nano Banana
       empty-background generation ($0.1205) were rejected:
       the background still read as Artificial
       Intelligence-looking (rulebook §13.7, rule 2). The
       single FLUX 3.1 Quality generation from the installed
       masters ($0.28) was installed briefly, then REVERTED
       on operator review: because it preserved the
       installed composition, it inherited the same
       AI-painted skyline, which the operator ruled MUST
       NOT be used (rulebook §13.7, rule 3). All
       masters, films, URLs and constants were restored
       from git and `upscaled_4x_bak_flux_pre_grade/`;
       the shipped canary-wharf-night plates are
       unchanged from `?v=18`. Model choice for all
       further generation is Nano Banana
       (`google/gemini-nano-banana-3`), per rulebook
       §13.2 rule 0. Real-photograph composite trials
       (CC BY photographs composited behind the
       installed room foreground and matted cuboid)
       were then built and judged by critic subagents:
       all were rejected by at least two critics —
       pasted cuboids read as cut-outs, composited
       skyline rectangles left visible seams, bank
       signage (Citi, HSBC) was legible, and
       real-photograph skylines that were AI-painting
       free still looked pasted behind glass. Route
       forward: from-scratch Nano Banana 1K drafts
       under a critic loop (rulebook §13.7 rule 1),
       with surgical edits for named failures and one
       4K finish only after two independent critics
       accept. Critic-loop progress (31 December 2026,
       Nano Banana 1K at $0.044–$0.080 per call): S1
       (`canary_S1_boxlead.jpg`) first passed photorealism
       (7.5) and glass (8.0) and the pose gate, failing
       only box size (26%), bottom placement (91%), desk
       lip, mullion grazing a tower and skyline glow. A
       surgical edit (`canary_S1_fix.jpg`) fixed the lip
       but was rejected by both critics (box 20%, bright
       text zone above lid, mullions cutting towers).
       Synthesis: generate the pure EMPTY ROOM only
       (no appliance) and composite the cuboid from S1
       at an exact size — box width target widened for
       this loop to 14.5%–18.5% of frame (brand critic
       found 15% insufficient as a hero presence) while
       the documented 195–205 px target remains the
       confirmation reference.
    Candidate `canary_D1_lipfix.png` passed two critics
    (brand 8/10 ACCEPT; numeric all gates ACCEPT) and was
    PRESENTED to the operator, who declined to approve it
    (31 December 2026): rather than another single-plate
    choice, the operator wants a repeatable, non-regressive
    generation method. Standing lesson: edits that
    re-render the whole frame regress passing rules (S1 to
    S1-fix lost glass reflections; W3 to W3-fix lost the
    text zone), and free-form critic gates drift between
    rounds. No further generation until a repeatable method
    is agreed with the operator.

### 4.0 Operator brief updates for `canary-wharf-night` (1 January 2027)

Binding operator instructions given on 1 January 2027 for this plate.
These supersede older backdrop/size/lighting notes in field 5, field 7b
and field 10 wherever they differ; numeric cross-scene rulebook gates
still apply unless updated in the same change.

1. Less water in the Canary Wharf backdrop; wide river expanses
   occupying a large lower band are not wanted. Only a narrow dock
   gap or minimal water strip, if any.

2. Viewpoint: as if standing inside an office within Canary Wharf
   itself, with a close, panoramic, perfect view of the Canary Wharf
   skyline (iconic cluster led by One Canada Square's pyramid and
   neighbouring towers close and recognisable in the glass panes,
   never tiny distant specks across a river).

3. Time of day (operator, 1 January 2027): NIGHT-TIME image.
   Deep night sky (clean dark navy/black-blue, not murky grey and
   not daylight or sunset), tower windows lit as discrete crisp
   points/rows rolled off below blown-out white, One Canada Square's
   pyramid clearly lit at night, restrained glow with no starburst
   bloom, and One Canada Square never bisected by a mullion.

4. Photorealism: much more photorealistic than earlier painted or
   re-rendered skylines. Use real internet night-time photographs
   of the Canary Wharf skyline viewed from within Canary Wharf as
   visual inspiration and viewpoint reference for Nano Banana 3
   generation (model `gemini-nano-banana-3` on Google direct per
   rulebook section 13.8, 1K draft iteration then one
   direct-upsample 4K finish once operator approves composition).

5. Method still binding: 1K drafts, hard-mask or cutout local
   non-regression, frozen code gates, two independent critic ACCEPTs
   plus pairwise promotion before presenting; disclose as an
   AI-generated architectural visualisation in footer and alt text
   (rulebook sections 5.3.12 and 10.2), never as a real photograph.

6. Natural window occupancy — NO blacked-out foreground building
   (operator, 1 January 2027: "The building at the front has all of
   its lights turned off"). Every visible building in the night
   backdrop — including the nearest midground/podium building
   directly behind or above the cuboid — MUST have realistic,
   naturally varied night occupancy (a believable share of softly
   lit office windows alongside unlit ones, varied warm/neutral
   tones, no blown-out clusters and no flat black block). Blacking
   out a foreground building to satisfy raw `text_zone` luminance
   or edge-density limits is PROHIBITED. Text legibility comes
   from the builder's existing local bokeh and scrim in
   `_apply_device_cue` (`cue_blur` 14.0, `cue_scrim` 225) and the
   CSS headline pill — verified on rendered frames at `t=1.5 s`
   (and on live Chrome screenshots at 1920x930 and 390x664), NOT
   by darkening background architecture. Raw `text_zone` edge
   density is recorded honestly as informational when `p95`
   luminance passes and rendered-legibility checks pass, never
   used to justify blacking out a building.

7. Desk depth (operator, 1 January 2027): the cuboid must sit
   well forward ON the desk, never perched on the window sill.
   Raise the walnut desk back edge to 70–76% of frame height
   (matching shipped Act 1 at about 73%) so at least 10
   percentage points of desk surface lie behind and beneath
   `hw_box` bottom contact. Also fix builder LED glow to a

---

---

## 4.2 `city-office` — Accounts & FX — Proportion-verified brief

Current-state brief rewritten 2 January 2027 under policy 8 (cross-scene
proportion audit release).

1. Film moment. Two-Shot Cinema (`city-office`) on desktop and mobile: Act 1
   dedicated sculptural mini-PC hero with boxless `LOCAL AI · OFFLINE` hairline
   callout (`smooth_zoom` False, `act1_breath` and `mob_act1_breath` 0.1304 via
   `_act1_crop` ), whip-pan to Act 2 room with monitor wake, LED handoff
   (`box_glow` peak 0.656 at frames 96..113) and 60% zoom to idle UI.

2. Master files and lineage. Desktop Act 1 `city_office_hw_hero_4x.png`
   (5440×3060, `hw_box` (435.07, 510.92, 908.19, 644.33), `hw_led` (482.26,
   588.0) — unchanged, proportion-clean). Mobile Act 1
   `city_office_hw_mob_4x.png` (1530×2720, `mob_hw_box` (140.77, 953.26, 616.09,
   1143.56), `mob_hw_led` (188.57, 1085.35), `ACT1_MOBILE_BOX_TOP_MP4` 680.9 —
   unchanged, canonical `Hb_seam/Wf` 0.237). Desktop Act 2
   `city_office_desktop_4x.png` (5440×3060, `DESK_SCR` (519.56, 402.21, 825.42,
   570.95), `DESK_BOX` (899.54, 544.02, 1173.04, 640.87), `DESK_LED` (954.64,
   609.0) — unchanged). Mobile Act 2 `city_office_mobile_4x.png` replaced by
   **`turn02_conversation_0.png` of `city-prop-mob-a2-v2-2027-01-02` **
   (`1530×2720`, native 2K `role: conversation` on Google direct Nano Banana 3,
   chain `1 → 2` , SHA-256
   `b373a34aa5e670af0adaa5320259a0e325b6fa1cf53e010de30a4504bd8d5105` ).

3. Subject and canonical proportions. Dark bronze-graphite compact mini-PC with
   satin silver-grey lid, champagne lid trim hairline, lower-left power button
   with one small warm-amber LED bead directly above it, three slim horizontal
   USB ports in a middle-left bay and a right-half vertical-fin vent grille
   (~45% of front width). Canonical chassis `Hb_seam/Wf` (body height below
   parting seam ÷ front-face width): `D-A1` 0.222–0.238, `D-A2` 0.238, `M-A1`
   0.237. Old live mobile Act 2 had `Hb_seam/Wf` 0.275 (`+16%`) and grille
   black-slit `H/W` 0.534 (vs 0.440–0.466), proven by Canny/Sobel CV,
   lid-homography front-rectangle back-projection and interior grille envelope
   measurements.

4. Camera, composition and room continuity. New mobile Act 2 `MOB_BOX` =
   **(523.5, 1027.0, 733.5, 1097.0)** (width 27.78%, height 5.21% of logical
   756×1344 frame, top 76.41%, bottom 81.62%), `MOB_LED` = **(560.12, 1081.09)**
   (bright LED bead above power button — power-button rim sits near y≈1091,
   distinct — strictly inside `MOB_BOX` ), `MOB_SCR` unchanged (217.41, 865.69,
   508.45, 1013.93). `ACT1_MOBILE_BOX_TOP_MP4` (680.9) and
   `ACT1_DESKTOP_BOX_TOP_MP4` (973.18) unchanged. Outside a padded box region,
   candidate matches live Act 2 room to MAE 0.96 with 0.0% of pixels Δ>25 (upper
   sky MAE **0.66** — live wide-angle cloudy skyline preserved).

5. Keyboard, mouse and screen fit. Wireless keyboard and mouse on desk mat in
   front of monitor stand base, clear of `MOB_BOX` (`MOB_SCR` bottom 1013.93 vs
   `MOB_BOX` top 1027.0 → 13.1 logical px gap). Recalibrated
   `ACT2_KEYBOARD_MOUSE` `city-office` ROIs (checker-only — desktop film
   untouched): desk `keyboard` (545, 646, 775, 692) (mc 48.9), `mouse` (806,
   649, 870, 690) (28.7), `wood_ref` (432, 626, 520, 644) (10.8 bare wood
   between coaster and mat), floors 22.0 / 16.0 / 1.40; mob `keyboard` (305,
   1110, 478, 1152) (42.0), `mouse` (490, 1122, 533, 1158) (21.2 wholly on mouse
   body), `wood_ref` (172, 1082, 268, 1098) (10.0 bare wood left of stand),
   floors 22.0 / 18.0 / 1.40.

6. Light, grade, glow and encoding. Soft natural window daylight, unclipped
   satin lid, `halo` glow default on Act 1 and Act 2 handoff (`_apply_box_glow`
   replicated at 0.656 peaks on the LED bead with top-line max Δluminance 16 —
   no ring on box top or monitor bezel). `mob_crf` 20 (mobile), `desk_crf` 25
   (desktop unchanged).

7. Defects resolved and rejected attempts. (a) Mobile Act 2 +16% body-height
   ratio and tall grille — fixed. (b) Old `MOB_LED` (565.27, 1074.21) sat above
   the real bead and `MOB_BOX` had excess headroom — fixed. (c) Earlier v1
   candidate `city-prop-mob-a2-2027-01-02` `turn02` replaced the live wide-angle
   cloudy sky with close-in skyline (sky MAE 42.9 — Critic 2 REJECT, turn marked
   `rejected` via `nb_hero_session.py reject` ); superseded by v2 using only an
   isolated device-on-grey reference card. (d) Live `ACT2_KEYBOARD_MOUSE`
   false-pass ROIs — fixed.

8. Forbidden. Changing desktop Act 2 or Act 1 masters when fixing mobile Act 2;
   passing a full-frame Act 1 photo with a different skyline as `--ref-image` on
   an Act 2 room edit; pointing `MOB_LED` at the power-button rim glint; `mouse`
   ROI on keys or `wood_ref` on mouse-mat or stand base.

9. Acceptance. Passed `verify_hero_lineage.py` exit **0** with 3 distinct critic
   ACCEPTs on SHA-256
   `b373a34aa5e670af0adaa5320259a0e325b6fa1cf53e010de30a4504bd8d5105`
   (`ses_d2b13762effesx97WMGgqD1YqQ`, `ses_d2b137629ffe7JDfw2bIB8ByGJ` ,
   `ses_d2b137628ffe5GrP94oZvLL0hL` ), clean `1 → 2` lineage. Rebuilt
   `--mobile-only` sequentially: `hero-office-mobile.mp4` **1,356,476 bytes**
   (1.356 MB), **10.375 s**; desktop MP4 byte-identical unchanged (`?v=38`).
   Verified encoded MP4 pixels via `ffmpeg` decode, live Chromium mobile
   (`390×844`, Pixel 7 `412×915` ) on `?v=50` and desktop on `?v=38` ,
   `verify_hero_image_consistency.py` `RESULT: PASS` and `verify_site.py` pass.

10. Generation notes. Google direct Nano Banana 3 `converse` via
    `scripts/nb_hero_session.py` (`store: True`, `response_format` and
    `generation_config` resent on every turn, wire `previous_interaction_id`
    verified). Turn 1 root anchored on live Act 2 master at `thinking: high` ;
    Turn 2 received only an isolated grey-card device reference
    (`isolated_ma1_device_ref.png`) via `--ref-image` — zero Python compositing
    on master PNGs, installed byte-identically from `turn02_conversation_0.png`
    after lineage exit 0. Backups of prior masters/MP4s in
 `~/.cache/heathandcity-hero-assets/upscaled_4x_bak_crossscene_prop_2027_01_02/`
    .

---

## 4.3 `hampstead-garden` — Lease Archive — Brushed-silver Act 1 & Act 2

Current-state brief rewritten 2 January 2027 under policy 8.

1. **Film moment.** Act 1 opening hero on desktop and mobile for Lease Archive
   (`?scene=hampstead-garden`) with `smooth_zoom` True (sub-pixel float affine
   `_crop_resize_float` on desktop; `_act1_mobile_smooth_crop` on mobile Act 1
   so lateral push-in has zero wobble), then continuous smooth whip-pan to Act 2
   monitor wake and 60% zoom.

2. **Master file and size.** Desktop Act 1: `hampstead_garden_hw_hero_4x.png`
   (**5440×3060** native 4K `turn02_conversation_0.png` from session
   `hamp-canon-desk-a1-v2-2027-01-02`, chain `1 → 2`, SHA-256
   `80fc86e853861d1ba068a15116c643ade396523ca3c45424cc05aa94ea31850a`). Desktop
   Act 2: `hampstead_garden_desktop_4x.png` (**5440×3060**
   `turn02_conversation_0.png` from `hamp-canon-desk-a2-v2-2027-01-02`, chain `1
   → 2`, SHA-256
   `0382c425fef57234700eb28948abc21bc038b4b83c96a4013192ad587ceb9255`). Mobile
   Act 1: `hampstead_garden_hw_mob_4x.png` (**1530×2720**
   `turn02_conversation_0.png` from `hamp-canon-mob-a1-v2-2027-01-02`, chain `1
   → 2`, SHA-256
   `7ffa6a4a3c639e94c4a1e9b5bcf3ebc997bbd1cafecc6cc7cf5a840296fbdc70`). Mobile
   Act 2: `hampstead_garden_mobile_4x.png` (**1530×2720**
   `turn03_conversation_0.png` from `hamp-canon-mob-a2-v2-2027-01-02`, chain `1
   → 3`, SHA-256
   `dc46644d66f5f646ee71fe6196a1ddf9ac8060ecc6eecac99cb42159ab1fe743`). All
   `role: conversation` with wire-verified `previous_interaction_id`, installed
   byte-identically.

3. **Subject.** One canonical brushed-silver aluminium compact workstation
   across all four plates: satin brushed silver lid (unclipped RGB ~200–232,
   smooth quadrilateral plane with gentle sheen), precision lid parting seam,
   **two vertical oval USB-C ports plus one horizontal SD card slot** on the
   front-left of the front face (realistic scale: USB-C long side ~4.7–5.2% of
   front width, SD ~13%), precision intake louvre band along base, and **one
   small round amber LED** on front-right: `hw_led` `(808.9, 580.6)`, `desk_led`
   `(1024.4, 584.4)`, `mob_hw_led` `(578.0, 1100.3)`, `mob_led` `(597.4,
   1056.7)` — all strictly inside their boxes. Glow settings unchanged (`halo`
   default with `led_ripples` True — operator only asked for physical features
   and proportions). Zero logos or text.

4. **Camera and composition.** Front-dominant compact workstation pose with
   narrow rounded left side and shallow level lid band. Verified boxes: `hw_box`
   = **`(506.45, 485.95, 835.75, 644.58)`** (width **24.54%**, height
   **20.98%**, centre x **49.96%**, top **64.28%**, bottom **85.26%**),
   `ACT1_DESKTOP_BOX_TOP_MP4` = **`925.62`**; `mob_hw_box` = **`(138.95, 961.43,
   615.71, 1210.8)`** (width **63.06%**, height **18.55%**, centre **49.91%**,
   top **71.53%**), `ACT1_MOBILE_BOX_TOP_MP4` = **`686.74`**; `desk_box` =
   **`(875.32, 528.53, 1048.43, 614.89)`**, `desk_scr` `(498.0, 333.0, 843.0,
   529.0)`; `mob_box` = **`(476.2, 995.2, 610.0, 1080.1)`**, `mob_scr` `(108,
   679, 646, 982)`. Chassis proportion audit (native Canny/Hough + sub-pixel
   Sobel, independent of lid depth): `desk_a1` `FbH/Fw = 0.289`, `mob_a1`
   `0.289`, `desk_a2` `0.257`, `mob_a2` `0.257` — one single chassis family.

5. **Background and Act 2 keyboard/mouse.** Desktop pair locked-off: black
   Crittall steel door/window frames, off-white plaster, brick wall, white
   roses, birch tree, stone steps, potted eucalyptus and wood desk grain to
   bottom border (garden kept crisp via `zoom_sharpen_strong` True). Mobile Act
   1 open-garden hero vs Mobile Act 2 conservatory room (established mobile
   grammar preserved). Recalibrated tight on-object
   `ACT2_KEYBOARD_MOUSE["hampstead-garden"]` ROIs so neither ROI straddles
   keyboard keys: desk `keyboard` `(490, 647, 848, 698)` (contrast 59.55),
   `mouse` `(882, 649, 948, 702)` (40.88), `wood_ref` `(490, 708, 848, 722)`;
   mob `keyboard` `(205, 1104, 505, 1158)` (80.13), `mouse` `(540, 1110, 608,
   1156)` (47.09), `wood_ref` `(200, 1085, 470, 1099)` — all floors pass and
   zero overlap with boxes or screens.

6. **Light and grade.** Crisp British garden daylight on brushed silver body,
   soft satin highlight on lid (unclipped, 0% pixels ≥250 on lid), attached
   natural contact shadow on desk, warm `halo` LED glow on single amber dot.
   `smooth_zoom` True, `zoom_sharpen_strong` True, `desk_crf` **31** (keeps
   brushed port/seam detail and sharp garden under 3.5 MB budget: desktop MP4
   2,633,537 bytes), `mob_crf` **20** (mobile MP4 1,566,673 bytes (Lanczos anti-aliased)).

7. **Defects resolved (2 January 2027, Lease Archive only).** (a) *"Unnatural
   plain white triangle along to top"* on mobile Act 1 — eliminated by smooth
   quadrilateral satin lid. (b) *"Too featureless, and unnaturally plain"* —
   added real Mac Studio / Mac mini brushed-metal features (ports, seam, intake
   louvre) with no logos. (c) *"2 different pairs of sizes masked by 2D edge
   detection"* — an independent CV audit proved our first draft set had desktop
   front-body H/W ~0.44 vs mobile ~0.34 (25% 3D chassis split) hidden by
   bounding `W/H` (2.07 vs 2.27) because lid depth differed; fixed by generating
   from **one pinhole-projected 3D cuboid** across all four plates and rejecting
   `mob_a2` `turn02` outlier (`turn03` passed CV). (d) Recalibrated stale
   keyboard/mouse ROIs after Act 2 layout shift (old mob mouse ROI had sat on
   keyboard keys).

8. **Forbidden.** White polygon triangle or facet on lid; logos or text; plain
   featureless slab without port bay/seam/louvre; judging chassis parity by 2D
   bounding `W/H` alone; running desktop rebuild without removing duplicate
   `desk_crf` dict keys (`27` silently overrode `31` until removed);
   desktop-only rebuild when mobile changes or vice versa on a paired chassis
   update.

9. **Acceptance.** All four masters passed `verify_hero_lineage.py` exit **0**
   with 3 critic ACCEPTs on each exact SHA-256 and clean `conversation`
   wire-chained ancestry (rejected turns excluded). Independent Forensic CV
   agent returned **PASS (one chassis)** on the final four.
   `verify_hero_image_consistency.py` `RESULT: PASS` (including new
   `check_hampstead_act_pair_proportions` audit lock and
   `ACT1_DESKTOP_BOX_TOP_MP4` 925.62 within <0.01 px of JS formula),
   `verify_site.py` pass. Verified live in Chromium desktop (1920×930) and
   mobile (390×844) playing `?v=47` and `?v=55`.

10. **Generation notes.** Multi-turn `converse` on Google direct Nano Banana 3
    via `scripts/nb_hero_session.py` (policy 7, wire `previous_interaction_id`
    verified on wire on every turn, rejected branches never chained). Painted 3D
    pinhole cuboid cards and CC-licensed real Mac Studio/Mac mini photographs
    (Wikimedia Commons: `File:Mac_Studio_(2022)_front.jpg` CC BY-SA 3.0 by Yasu;
    `File:MacMiniM4.jpg` CC BY-SA 4.0; `File:Mac_mini_2024_(cropped).jpg` CC BY
    4.0 by Seasider53 — provenance JSONs stored in
    `/tmp/opencode/real_device_refs/`) were passed ONLY as `--ref-image` prompts
    on `converse`; master PNGs are exact unmodified model outputs (zero Python
    compositing).

Mobile smooth-zoom anti-aliasing update (2 January 2027, `?v=48` → `?v=55`):
operator reported jagged 'tears' on diagonal edges on Canary Wharf and on the
Lease Archive open-door garden background. Root cause was `_crop_resize_float`
using `Image.transform(AFFINE, BICUBIC)` point-sampling (no area anti-aliasing).
Fixed purely in the renderer via `anti_alias=True` on mobile `smooth_zoom`
(half-size Lanczos pre-filter → 2× supersampled float affine BICUBIC → Lanczos
downsample, exact float offset `vx0/2` with zero phase shift). Masters
(`80fc86e8…`, `0382c425…`, `7ffa6a4a…`, `dc46644d…`), boxes, glow, callout
and motion window math unchanged; verified on decoded MP4 frames and by
independent critic (`ses_d28dd8f3effeeJyb9RTVDbXX8H` ACCEPT: door-frame
Laplacian sharpness ratio 0.94–0.99 vs pre-fix, max horizontal reversal 0.0054
px). Mobile rebuilt `--mobile-only` (`mob_crf` 20): MP4 1,566,673 bytes (1.57
MB), duration 9.500 s, poster 127,796 bytes, URL `?v=55`; desktop stays `?v=47`
.

---

## 4.4 `mayfair-evening` — Morning Briefing — Verified brief

Current-state brief updated 2 January 2027 under policy 8 after the cross-scene
proportion audit. No Mayfair master or film changed in the cross-scene release —
live URLs remain desktop `?v=36` and mobile `?v=46` — while proportion parity
and keyboard/mouse ROI records are updated below.

1. Film moment. Two-Shot Cinema for Morning Briefing (`mayfair-evening`): Act 1
   hero (`smooth_zoom` False, `act1_breath` and `mob_act1_breath` 0.1304) with
   `LOCAL AI · OFFLINE` callout, whip-pan to Act 2 room with monitor wake, LED
   handoff and 60% zoom to family-office briefing UI.

2. Master files and constants (unchanged). Desktop Act 1
   `mayfair_evening_hw_hero_4x.png` (5376×3024, `hw_box` (463.25, 432.75,
   890.25, 628.75), `hw_led` (845.38, 497.72)), desktop Act 2
   `mayfair_evening_desktop_4x.png` (`desk_scr` (493, 288, 849, 490), `desk_box`
   (848, 514, 978, 577), `desk_led` (960.0, 544.0)), mobile Act 1
   `mayfair_evening_hw_mob_4x.png` (1530×2720 `turn06` of
   `mayfair-mob-bright-act1-2027-01-02` , chain `1 → 2 → 3 → 6` , `mob_hw_box`
   (84.74, 867.35, 671.49, 1165.56), `mob_hw_led` (595.11, 1003.09),
   `ACT1_MOBILE_BOX_TOP_MP4` 619.54, mobile-only `mob_led_glow_style` "pinpoint"
   and `mob_led_ripples` False), mobile Act 2 `mayfair_evening_mobile_4x.png`
   (`mob_scr` (192, 795, 563, 1004), `mob_box` (517, 1025, 631, 1089), `mob_led`
   (616.0, 1064.0)).

3. Cross-scene proportion audit finding (2 January 2027) — CLEAN, do not
   regenerate. Native front-plane rectangle checks (lid-homography verification
   ≤2 px) give front-panel `H/W` ≈ 0.423–0.434 on mobile (`M-A1` 0.423, `M-A2`
   0.434, +2.6%) and desktop `D-A2` 0.439–0.458 vs `D-A1` apparent 0.498
   explained by strong yaw/left-right trapezoid (left/right front heights 170 vs
   149 px; at consistent low focal ~1200 `f` D-A1 is 0.43–0.46). Telephoto
   `f ≥ 1800` vanishing-point estimates produce false D-A1 outliers because AI
   lid planes fail rectangle closure by >700 px — lesson recorded in Rulebook
   §12 Rule 1. The brighter tan-silver appearance of `M-A1` ribs versus Act 2 is
   frontal lamp wash on the same full-height ribbed grille, not a different
   product.

4. Keyboard and mouse (`ACT2_KEYBOARD_MOUSE` recalibrated — checker-only change,
   no film rebuild). Prior ROIs had `mouse` overlapping wood/numpad and
   `wood_ref` touching keyboard/mouse edges. New tight on-object ROIs verified
   on native-pixel overlays: `desk` `keyboard` (550, 583, 776, 599) (mc 46.2),
   `mouse` (807, 585, 837, 601) (27.5 — wholly inside mouse body x 805..838, y
   584..602), `wood_ref` (370, 582, 470, 602) (9.3 bare wood left of keyboard
   clear of lamp stand), floors `min_kbd_contrast` 20.0, `min_mouse_contrast`
   16.0, `min_kbd_vs_ref_ratio` 1.25. `mob` `keyboard` (245, 1116, 488, 1144)
   (42.9), `mouse` (497, 1120, 533, 1144) (27.9 wholly on mouse body),
   `wood_ref` (25, 1110, 95, 1160) (7.8 bare wood left of desk mat), floors 20.0
   / 14.0 / 1.25. All pass `check_act2_keyboard_and_mouse_rule` including new
   `wood_ref` non-overlap and `min_mouse_vs_ref_ratio` 1.2 gates.

5. Glow, encoding and cache tags. `desk_crf` 22 (desktop MP4 `?v=36` , unchanged
   bytes, 3.355 MB, 9.833 s), `mob_crf` 20 (mobile MP4 `?v=46` , unchanged
   bytes, 1.093 MB, 9.500 s). `pinpoint` mobile Act 1 LED glow with
   `led_ripples` False prevents any legacy `halo` arc along the box top line on
   mobile; desktop `halo` unchanged.

6. Acceptance. Live desktop `?v=36` and mobile `?v=46` films and masters
   unchanged (verified byte-identical via SHA-256 pre/post build audit);
   `verify_hero_image_consistency.py` `RESULT: PASS` and `verify_site.py` pass
   with recalibrated ROIs.

7. Generation notes. Existing live masters remain exact `conversation` / chained
   `upscale` model outputs; zero Python compositing or edits applied to Mayfair
   masters.

---

## 4.5 `harley-street-clinic` — Medical Reporting — Single-LED brief

Current-state brief rewritten 2 January 2027 under policy 8 (cross-scene
proportion and single-LED audit).

1. Film moment. Two-Shot Cinema for Medical Reporting (`harley-street-clinic`):
   Act 1 hero on a cream tower plate, whip-pan to Act 2 room with monitor wake,
   `pinpoint` LED handoff (`act2_led_glow` True) and 60% zoom to clinical
   fee-summary UI.

2. Master files and sizes. Desktop Act 1 `harley_street_clinic_hw_hero_4x.png`
   (5440×3060 — unchanged, `hw_box` (569.96, 325.87, 772.8, 643.34), `hw_led`
   (755.44, 596.1), `ACT1_DESKTOP_BOX_TOP_MP4` 620.7). Desktop Act 2
   `harley_street_clinic_desktop_4x.png` (5440×3060 — unchanged, `desk_scr`
   (471, 267, 872, 495), `desk_box` (877, 481, 956, 604), `desk_led` (947.6,
   583.04) verified exact on native groove LED). Mobile Act 1
   `harley_street_clinic_hw_mob_4x.png` (1530×2720 `turn02` of
   `medical-mob-top-glow-2027-01-02` , chain `1 → 2` — unchanged, `mob_hw_box`
   (222.85, 741.18, 533.65, 1200.21), `mob_hw_led` (508.94, 1132.59),
   `ACT1_MOBILE_BOX_TOP_MP4` 529.41). Mobile Act 2
   `harley_street_clinic_mobile_4x.png` replaced on 2 January 2027 by
   **`turn03_conversation_0.png` of `harley-ledfix-mob-a2-2027-01-02` **
   (`1530×2720` native 2K `role: conversation` on Google direct Nano Banana 3,
   chain `1 → 2 → 3` , SHA-256
   `4cdc11635fba30c85a5d0b1537d0fe06a53e459e09467462391c8897709362f0` ,
   installed byte-identically after `verify_hero_lineage.py` exit 0).

3. Subject and single round groove LED. Cream matte desktop tower with
   horizontal side vents and right dark vertical trim groove carrying ONE small
   round warm-amber LED (`pinpoint` glow, `led_ripples` False on Act 1;
   `act2_led_glow` True). On mobile Act 2 `turn03` there is exactly ONE LED: a
   round saturated amber bead (core RGB ~(253, 176, 36), core `H/W` ≈ 1.14, ~7×8
   native px) in the right groove at `mob_led` = **(564.28, 1067.93)** (strictly
   inside unchanged `mob_box` (506, 961, 571, 1080)). The cream front panel at
   (544, 1067) is 100% smooth matte cream (luminance std ~1.0, zero R−B excess
   over surrounding panel).

4. Cross-scene proportion finding and defect history. Proportion audit confirmed
   Harley towers share one slender 3D chassis (`Hb/Wo` outer-height ÷
   outer-width 1.51, 1.50, 1.44, 1.57 across D-A1, D-A2, M-A1, M-A2; raw `Hb/Wf`
   swings are pure yaw with `Sw/Wf` 0.20–0.80). The genuine defect was the old
   live mobile Act 2 master (`?v=45`) having **two** baked amber lights — an
   extra dot on the cream front panel at logical `(544.0, 1067.4)` and the
   groove LED at (564.6, 1068.0) — with `mob_led` (544.0, 1064.0) firing glow on
   the extra dot (a constants-only fix could not cure a baked pixel). Iteration:
   Turn 2 removed the extra dot but left an elongated vertical capsule LED —
   rejected by Critic 2 visually (zero votes recorded on Turn 2 hash); Turn 3
   chained `converse` from approved Turn 2 (`1 → 2 → 3`) reshaped it to a crisp
   round amber bead while keeping room non-regression (`mob_box` MAE vs live
   1.39).

5. Keyboard, mouse and `ACT2_KEYBOARD_MOUSE` recalibration (checker-only on
   desktop). Old live `desk` `mouse` (744, 616, 768, 652) and `mob` `mouse`
   (460, 1096, 484, 1140) both sat on keyboard numpad keys. New tight on-object
   ROIs measured on installed masters with gridded overlays: `desk` `keyboard`
   (514, 619, 802, 640) (mc 42.1), `mouse` (847, 621, 893, 644) (20.4 on real
   mouse), `wood_ref` (540, 649, 800, 660) (8.8 bare wood below keyboard clear
   of stand base), floors `min_kbd_contrast` 25.0, `min_mouse_contrast` 16.0,
   `min_kbd_vs_ref_ratio` 1.25; `mob` `keyboard` (178, 1090, 492, 1110) (53.2),
   `mouse` (541, 1095, 593, 1118) (17.0 wholly inside mouse body x 538..597, y
   1091..1122), `wood_ref` (96, 1092, 158, 1116) (8.8 bare wood left of
   keyboard), floors 25.0, 15.0 (honest floor for smooth mouse — 1.7× above wood
   8.84, plus `min_mouse_vs_ref_ratio` 1.2) and 1.25.

6. Glow, encoding and cache tags. `pinpoint` LED glow (`led_ripples` False,
   `act2_led_glow` True). Harley mobile rebuilt `--mobile-only` (`mob_crf` 20):
   `hero-harley-street-mobile.mp4` is **730,927 bytes** (0.731 MB), duration
   **9.500 s**; bumped to fresh **`?v=49`** (`mobilePoster` and `mobileVideo` in
   `index.html` `SCENES` ). Harley desktop **not rebuilt** and stays
   byte-identical on **`?v=44`** (3.173 MB, 9.833 s).

7. Forbidden. A second LED on the cream front panel; an elongated vertical
   capsule/slit LED instead of a round bead; `mob_led` pointing at the extra
   cream-panel dot; `mouse` ROI on keyboard numpad keys.

8. Acceptance. `turn03` passed `verify_hero_lineage.py` exit **0** with 3
   distinct critic ACCEPTs on SHA-256
   `4cdc11635fba30c85a5d0b1537d0fe06a53e459e09467462391c8897709362f0`
   (`ses_d2b1f5c4bffe2L7C2MYugyUoLq`, `ses_d2b1f5c4affe90gf3E2W1vzn7D` ,
   `ses_d2b1f5c49ffemfeln9sxASzr9f` ). `verify_hero_image_consistency.py`
   (`RESULT: PASS` — all ROIs pass pixels, non-overlap and ratios, and
   `check_cross_scene_mobile_geometry_locks` passes) and `verify_site.py` pass.
   Verified encoded MP4 pixels via `ffmpeg` decode (single pinpoint glow in
   groove on Act 2, blank cream panel, clean Act 1, UI/keyboard/mouse intact)
   and live Chromium mobile (`?v=49`) and desktop (`?v=44`).

9. Generation notes. All iterations via `scripts/nb_hero_session.py converse` on
   Google direct Nano Banana 3 (`gemini-nano-banana-3`, `store: True` ,
   `response_format` and `generation_config` resent each turn, wire
   `previous_interaction_id` verified). Markup ring images passed only via
   `--ref-image` ; master PNGs are exact unmodified model outputs (`turn03`
   chains `1 → 2 → 3` from approved Turns 1 and 2, no rejected ancestors). Prior
   live master backed up in
 `~/.cache/heathandcity-hero-assets/upscaled_4x_bak_crossscene_prop_2027_01_02/`
   .

---
