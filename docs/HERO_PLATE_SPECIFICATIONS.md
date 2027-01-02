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
| `city-office` | `city_office_hw_hero_4x.png` | `city_office_hw_mob_4x.png` | `city_office_desktop_4x.png` | `city_office_mobile_4x.png` | Act 1 desktop brief §4.2; current values for all plates in §3.1 |
| `canary-wharf-night` | `canary_wharf_night_hw_hero_4x.png` | `canary_wharf_night_hw_mob_4x.png` | `canary_wharf_night_desktop_4x.png` | `canary_wharf_night_mobile_4x.png` | Desktop history in §4/§4.0 (current state note at top of §4 governs); mobile Act 1 & Act 2 brightness/motion state and all live values in §3.1 |
| `hampstead-garden` | `hampstead_garden_hw_hero_4x.png` | `hampstead_garden_hw_mob_4x.png` | `hampstead_garden_desktop_4x.png` | `hampstead_garden_mobile_4x.png` | Act 1 desktop and Act 2 framing brief §4.3; current values in §3.1 |
| `mayfair-evening` | `mayfair_evening_hw_hero_4x.png` | `mayfair_evening_hw_mob_4x.png` | `mayfair_evening_desktop_4x.png` | `mayfair_evening_mobile_4x.png` | Act 1 desktop scale brief §4.4; current values in §3.1 |
| `harley-street-clinic` | `harley_street_clinic_hw_hero_4x.png` | `harley_street_clinic_hw_mob_4x.png` | `harley_street_clinic_desktop_4x.png` | `harley_street_clinic_mobile_4x.png` | Act 1 angle/proportion/strip and Act 2 LED brief §4.5; current values in §3.1 |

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
coordinates use 756×1344.

| Scene | Master size (Act 1 desk / Act 2 desk) | `hw_box` | `hw_led` | Box share W × H | Centre x / bottom | `desk_scr` / `desk_box` (`city-office` uses `DESK_*`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `city-office` | 5440×3060 / 5440×3060 | (435.07, 510.92, 908.19, 644.33) | (482.26, 588.0) | 35.20% × 17.65% | 49.97% / 85.23% | `DESK_SCR` (519.56, 402.21, 825.42, 570.95); `DESK_BOX` (899.54, 544.02, 1173.04, 640.87) |
| `canary-wharf-night` | 5376×3024 / 5440×3060 | (512.5, 513.5, 828.5, 664.25) | (710.97, 561.4) | 23.51% × 19.94% | 49.89% / 87.86% | `desk_scr` (492.0, 329.0, 852.0, 553.5); `desk_box` (888.0, 511.5, 1149.25, 652.5); `desk_led` (1123.25, 554.34) |
| `hampstead-garden` | 5440×3060 / 5440×3060 | (500.05, 519.56, 846.92, 642.6) | (825.67, 581.33) | 25.81% × 16.28% | 50.11% / 85.00% | `desk_scr` (498.0, 333.0, 843.0, 529.0); `desk_box` (874.0, 528.0, 1047.0, 607.0); `desk_led` (1033.0, 581.0) |
| `mayfair-evening` | 5376×3024 / 5376×3024 | (463.25, 432.75, 890.25, 628.75) | (845.38, 497.72) | 31.77% × 25.93% | 50.35% / 83.17% | `desk_scr` (493, 288, 849, 490); `desk_box` (848, 514, 978, 577); `desk_led` (960.0, 544.0) |
| `harley-street-clinic` | 5440×3060 / 5440×3060 | (569.96, 325.87, 772.8, 643.34) | (755.44, 596.1) | 15.09% × 41.99% | 49.95% / 85.10% | `desk_scr` (471, 267, 872, 495); `desk_box` (877, 481, 956, 604); `desk_led` (947.6, 583.04) |

Live URL cache tags and motion/glow settings:

| Scene | Desktop `?v=` | Mobile `?v=` | `ACT1_DESKTOP_BOX_TOP_MP4` | `ACT1_MOBILE_BOX_TOP_MP4` | Act 1 glow / pulse | Motion options |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `city-office` | 38 | 32 | 973.18 | 680.9 | `halo` / default pulse | `smooth_zoom` False, `act1_breath` 0.1304 |
| `canary-wharf-night` | 37 | 39 | 978.1 | 634.94 | `pinpoint` / `single_brief`, `led_ripples` False | `smooth_zoom` True (mobile Act 1 uses `_act1_mobile_smooth_crop`) |
| `hampstead-garden` | 39 | 18 | 989.64 | 714.93 | `halo` / default | `smooth_zoom` True, `zoom_sharpen_strong` True |
| `mayfair-evening` | 36 | 18 | 824.29 | 619.54 | `halo` / default | `smooth_zoom` False |
| `harley-street-clinic` | 44 | 45 | 620.7 | 529.41 | `pinpoint`, `led_ripples` False, `act2_led_glow` True | `smooth_zoom` False |

`js/app.js` script tag: `js/app.js?v=20270102h`. Encoding CRF:
`canary-wharf-night` `desk_crf` 29 and `mob_crf` 26; `hampstead-garden`
`desk_crf` 27; `city-office` `desk_crf` 25; default CRF elsewhere. All desktop
MP4s are below 3.5 MB.

Native mobile masters (`mob_hw_base` and `mob_base`):

- `city-office`: `city_office_hw_mob_4x.png` (1530×2720), `mob_hw_box` (140.77,
  953.26, 616.09, 1143.56) — approved as the reference head-on elevated lid
  angle. Mobile `?v=32`.

- `canary-wharf-night` (mobile `?v=39`, `mob_crf` 26): mobile Act 1 master is
  relit `turn07_conversation_0.png` (1530×2720) from
  `canary-mob-bright-act1-2027-01-02` (chain `1 → 2 → 5 → 6 → 7`, Turn 6 relit
  for 50% brightness and Turn 7 added the warm ceiling soffit shadow balance so
  `top_strip_mae` = 20.815 ≥ 20.0) and mobile Act 2 master is relit
  `turn02_conversation_0.png` (1530×2720) from
  `canary-mob-bright-act2-2027-01-02` (chain `1 → 2`), both relit on 2 January
  2027 for 50% phone-brightness legibility (frame mean luminance ~79–82, median
  ~65 on both, deep navy night sky `lum` ~53–55, warm desk wood ~137 — up from
  mean 55, median 34). Flat frontal glass wall on both mobile acts (no corner
  room). `mob_hw_box` (149.22, 888.92, 588.99, 1181.44), `mob_hw_led` (451.72,
  1029.94); `mob_scr` (70.40, 798.15, 437.49, 1007.43), `mob_box` (480.78,
  940.31, 710.54, 1099.91), `mob_led` (685.13, 1002.75) — LED coords and inner
  screen rect micro-updated to exact measured centroids/edges on the relit
  masters (overall geometry drift <0.11 logical px, NCC 0.91–0.9997). Act 2
  keyboard/mouse micro-contrast on relit `mob_base`: keyboard 43.7 (≥25), mouse
  27.1 (≥20). Mobile Act 1 push-in uses `_act1_mobile_smooth_crop` so the zoom
  has zero left-right wobble.

- `hampstead-garden`: `hampstead_garden_hw_mob_4x.png` (1530×2720), `mob_hw_box`
  (83.65, 1000.9, 672.53, 1265.67), mobile `?v=18`.

- `mayfair-evening`: `mayfair_evening_hw_mob_4x.png` (1530×2720), `mob_hw_box`
  (84.74, 867.35, 671.49, 1165.56), mobile `?v=18`.

- - `harley-street-clinic`: `harley_street_clinic_hw_mob_4x.png` (1530×2720 native
2K `role: conversation`), master `turn02_conversation_0.png` from session
`medical-mob-top-glow-2027-01-02` (chain `1 → 2`, `verify_hero_lineage.py` exit
0 with 3 critic ACCEPTs), mobile `?v=45` (rebuilt `--mobile-only`; desktop stays
`?v=44`). Cream front panel 100% blank; ONE round amber LED on the right
metallic strip at `mob_hw_led` (508.94, 1132.59). `mob_hw_box` `(222.85, 741.18,
533.65, 1200.21)`, `ACT1_MOBILE_BOX_TOP_MP4` `529.41`, `top_strip_mae` 43.176,
`pinpoint` glow and `led_ripples` False.

Cross-scene Act 2 keyboard and mouse rule (rulebook §3.1): every `desk_base` and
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
brightness plus soffit shadow balance, live mobile `?v=39`).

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
## 4.2 `city-office` — Accounts & FX — Act 1 desktop hero (and mobile reference)

1. **Film moment.** Act 1 opening hero on desktop: lone compact low-profile
   workstation cuboid on the desk with the baked-in `LOCAL AI · OFFLINE`
   hairline callout above its lid; camera pushes in box-centred from 1.00× to
   1.15× over frames 0–68, then whip-pans to the Act 2 City suite. All Act 1
   gates are measured at frame 0 (`zoom = 0`).

2. **Master file and size.** `city_office_hw_hero_4x.png`, 5440×3060 px native
   4K (`conversation` output from multi-turn session
   `city-desk-lid-2027-01-01`); stored in the external assets directory
   `~/.cache/heathandcity-hero-assets/upscaled_4x/`. Logical coordinate basis
   1344×756. Constants in `TWO_SHOT_SCENES["city-office"]`
   (`scripts/build_hero_demo.py`) and `ACT1_DESKTOP_BOX_TOP_MP4` in `js/app.js`.

3. **Subject.** One matte dark unbranded low-profile workstation cuboid on a
   walnut desk, single amber LED (`hw_led` (482.26, 588.0) inside `hw_box`,
   default `halo` glow and `led_ripples` True). Mobile `mob_hw_base` has the
   same cuboid.

4. **Camera and composition.** Head-on front pose with camera slightly elevated
   so a clearly visible band (~10–14 logical px) of the top lid surface shows
   above the front bevel. Measured `hw_box` = **(435.07, 510.92, 908.19,
   644.33)**: width **35.20%**, height **17.65%**, centre x **49.97%**, top
   **67.58%**, bottom contact **85.23%**. `ACT1_DESKTOP_BOX_TOP_MP4` =
   **973.18** (`round(510.92*1440/756, 2)`).

5. **Background.** Full-height glazed City of London suite with glass to the top
   of frame (allowed scene signature, rulebook §3.1 item 3), Portland stone
   piers and mullions, bookcase sliver at left, City skyline beyond and desk
   horizon near 49%. Act 2 (`city_office_desktop_4x.png`, 5440×3060) shares the
   room; `DESK_SCR` (519.56, 402.21, 825.42, 570.95), `DESK_BOX` (899.54,
   544.02, 1173.04, 640.87), and keyboard and mouse on desk per
   `ACT2_KEYBOARD_MOUSE["city-office"]`.

6. **Light and grade.** Crisp daylight City office light, clean highlights on
   the lid band, sharp cuboid edges, clean desk grain to bottom border, natural
   soft contact shadow.

7. **Defects resolved.** Previously the desktop Act 1 plate lacked a visible top
   lid. Operator 1 January 2027 (*"The desktop act 1 device doesn't the correct
   angle to show the top lid of the device. Mobile is fine... like the head on
   front for this device I just want to see some of the top of the device"*):
   corrected to head-on front with visible lid band. Mobile `mob_hw_base`
   (`city_office_hw_mob_4x.png`, 1530×2720, `mob_hw_box` (140.77, 953.26,
   616.09, 1143.56)) was approved as-is and left unchanged.

8. **Forbidden.** Turning the desktop pose three-quarter side-on without the lid
   band; enlarging box area to chase cube shares; second LEDs; people, logos or
   readable text baked into the room (UI on Act 2 screen only).

9. **Acceptance.** Passed `verify_hero_lineage.py` (exit 0, 3 critic ACCEPTs on
   exact 4K SHA-256, clean `conversation` ancestry),
   `verify_hero_image_consistency.py` (`RESULT: PASS`) and `verify_site.py`.
   Installed desktop `?v=38` (`desk_crf` 25); mobile unchanged at `?v=32`.

10. **Generation notes.** Stateful multi-turn `converse` on Google direct Nano
    Banana 3 (`gemini-nano-banana-3`, `store: true`, PNG) via
    `scripts/nb_hero_session.py` with wire-verified `previous_interaction_id`
    (policy 7); zero Python compositing on master PNGs.

---

## 4.3 `hampstead-garden` — Lease Archive — Act 1 desktop hero (and Act 2
framing)

1. **Film moment.** Act 1 opening hero on desktop for Lease Archive
   (`?scene=hampstead-garden`): hardware cuboid centred against the garden
   Crittall window with `LOCAL AI · OFFLINE` callout above lid, push-in 1.00× →
   1.15× over frames 0–68, continuous smooth whip-pan and glide (`smooth_zoom`
   True) to the Act 2 room and screen wake.

2. **Master file and size.** `hampstead_garden_hw_hero_4x.png`, 5440×3060 px
   native 4K (`turn09_conversation_0.png` of
   `hampstead-door-frames-2027-01-01`), `role: conversation`. Logical basis
   1344×756. Constants in `TWO_SHOT_SCENES["hampstead-garden"]` (`smooth_zoom`
   True, `zoom_sharpen_strong` True, `desk_crf` 27) and Act 2 constants in
   `hero_scenes.py` `NEW_SCENES["hampstead-garden"]`.

3. **Subject.** Compact unbranded dark workstation cuboid with amber LED on
   front right (`hw_led` (825.67, 581.33) inside `hw_box`, default `halo` glow),
   sitting cleanly on a wooden desk with smooth natural contact shadow.

4. **Camera and composition.** Front-mainly pose on the hero close-up: `hw_box`
   = **(500.05, 519.56, 846.92, 642.6)** → width **25.81%**, height **16.28%**,
   centre x **50.11%**, top **68.72%**, bottom **85.00%**.
   `ACT1_DESKTOP_BOX_TOP_MP4` = **989.64**. Smooth zoom enabled via
   `smooth_zoom` True (`_crop_resize_float`).

5. **Background.** Garden room with **black Crittall steel door and window
   frames** and **off-white lime/plaster walls** (operator 2 January 2027:
   replace the earlier yellow-pine door frames — pine framing is forbidden on
   this scene). Garden greenery beyond glass uses real-photograph texture
   reference so the push-in zoom (`zoom_sharpen_strong` True) resolves crisp
   foliage detail instead of painterly smear. Act 2 master
   `hampstead_garden_desktop_4x.png` (5440×3060) replaced in the same pair
   (`turn10_conversation_0.png`, black Crittall frames + keyboard/mouse in Act
   2, `desk_scr` (498.0, 333.0, 843.0, 529.0), `desk_box` (874.0, 528.0, 1047.0,
   607.0), `desk_led` (1033.0, 581.0)).

6. **Light and grade.** Soft natural British daylight from the garden windows,
   off-white warm-neutral plaster (not yellow cast), clean dark steel lines,
   sharp foreground cuboid and crisp garden texture in zoomed frames.

7. **Defects resolved.** (a) Yellow-pine door/window framing replaced by black
   Crittall steel frames with off-white plaster on both Act 1 and Act 2. (b)
   Soft painterly garden detail on zoom replaced with sharper real-photo foliage
   texture and `zoom_sharpen_strong` True. (c) Act 2 keyboard and mouse verified
   on `desk_base` and `mob_base` per cross-scene rule.

8. **Forbidden.** Yellow pine framing; painterly smeared garden foliage; hard
   integer-pixel zoom steps (`smooth_zoom` True); missing keyboard/mouse on Act
   2.

9. **Acceptance.** Both Act 1 and Act 2 passed `verify_hero_lineage.py` exit 0
   with 3 critic ACCEPTs and clean wire-verified `conversation` ancestry;
   `ACT2_KEYBOARD_MOUSE` gates pass; `verify_hero_image_consistency.py` `RESULT:
   PASS`. Installed desktop `?v=39` (`desk_crf` 27, MP4 ~3.35 MB < 3.5 MB);
   mobile unchanged at `?v=18`.

10. **Generation notes.** Multi-turn `converse` on Google direct Nano Banana 3
    via `nb_hero_session.py` (policy 7, wire-verified
    `previous_interaction_id`); real-photograph texture references used only as
    `--ref-image` guidance on `converse` turns (never pasted or composited in
    Python). Mobile master `hampstead_garden_hw_mob_4x.png` (1530×2720,
    `mob_hw_box` (83.65, 1000.9, 672.53, 1265.67)) unchanged.

---

## 4.4 `mayfair-evening` — Morning Briefing — Act 1 desktop hero

1. **Film moment.** Act 1 opening hero on desktop for Morning Briefing
   (`?scene=mayfair-evening`): hero cuboid on desk with `LOCAL AI · OFFLINE`
   callout above lid, push-in 1.00× → 1.15× over frames 0–68 (`act1_breath`
   0.1304), standard 9-frame whip pan (`smooth_zoom` False) to Act 2
   workstation.

2. **Master file and size.** `mayfair_evening_hw_hero_4x.png`, 5376×3024 px
   (from multi-turn `converse` session `mayfair-scale-2027-01-01` on Google
   direct Nano Banana 3; `verify_hero_lineage.py` verified before install).
   Logical basis 1344×756. Constants in `TWO_SHOT_SCENES["mayfair-evening"]` and
   `NEW_SCENES["mayfair-evening"]`.

3. **Subject.** Hero workstation cuboid (still hero-sized after scale reduction)
   with amber LED at `hw_led` = **(845.38, 497.72)** inside `hw_box`, default
   `halo` glow, `led_ripples` True.

4. **Camera and composition.** `hw_box` = **(463.25, 432.75, 890.25, 628.75)** →
   width **31.77%**, height **25.93%**, centre x **50.35%**, top **57.24%**,
   bottom contact **83.17%**. `ACT1_DESKTOP_BOX_TOP_MP4` = **824.29**.

5. **Background.** Warm Mayfair evening room (period cornice, warm interior
   light, walnut desk) matching Act 2 `mayfair_evening_desktop_4x.png`
   (5376×3024): `desk_scr` (493, 288, 849, 490), `desk_box` (848, 514, 978,
   577), `desk_led` (960.0, 544.0), keyboard and mouse present in Act 2
   (`ACT2_KEYBOARD_MOUSE["mayfair-evening"]`).

6. **Light and grade.** Warm evening interior tone, clean highlights on lid,
   crisp cuboid body edges and natural shadow on desk, light `LOCAL AI ·
   OFFLINE` callout with pill scrim.

7. **Defects resolved.** Operator 1 January 2027 asked to reduce an oversized
   Morning Briefing Act 1 box from **37.65%w** to a smaller still-hero scale:
   reduced to **31.77%w × 25.93%h** (live desktop `?v=36`), centre x 50.35% and
   bottom 83.17% preserved. Earlier 37.65% references in rulebook §3.1 and §4.0
   are marked superseded (policy 8 cleanup).

8. **Forbidden.** Shrinking below hero presence; off-centre box (>50% ± 1.5%);
   installing unverified master files.

9. **Acceptance.** `verify_hero_image_consistency.py` `RESULT: PASS` (geometry,
   `ACT1_DESKTOP_BOX_TOP_MP4` 824.29 exact, `ACT2_KEYBOARD_MOUSE`); desktop live
   at `?v=36`; mobile unchanged at `?v=18` (`mob_hw_box` (84.74, 867.35, 671.49,
   1165.56) on `mayfair_evening_hw_mob_4x.png` 1530×2720).

10. **Generation notes.** Multi-turn `converse` session
    `mayfair-scale-2027-01-01` on Google direct Nano Banana 3 (policy 7). Mobile
    `mob_hw_base` untouched.

---

## 4.5 `harley-street-clinic` — Medical Reporting — Act 1 and Act 2

1. **Film moment.** Act 1 opening hero on desktop for Medical Reporting
   (`?scene=harley-street-clinic`): tall slender tower workstation centred on
   walnut desk with dark-slate `LOCAL AI · OFFLINE` callout (`cue_tone`
   `"dark"`, `cue_scrim` 0 on light panelling — contrast >8.5:1) above its lid,
   push-in 1.00× → 1.15× over frames 0–68 (`act1_breath` 0.1304, crop
   bottom-anchored because `cy_frac = 0.6410 > 0.5652` — JS
   `syncAct1HeadlinePosition` matches builder `_act1_crop` to <0.01 MP4 px at
   push 0, 0.5 and 1.0), whip-pan to Act 2 room with `act2_led_glow` True
   metallic-strip LED glow.

2. **Master file and size.** Act 1: `harley_street_clinic_hw_hero_4x.png`,
   **5440×3060** native 4K `turn13_conversation_0.png` from session
   `medical-top-angle-2027-01-02`, `role: conversation`, wire chain `1 → 5 → 6 →
   11 → 13` (Turn 1 root; Turn 5 slender peaked-top repose from 1; Turn 6 native
   4K; Turn 11 flat-strip guide pass; Turn 13 native 4K solid-strip pass
   `medium` thinking; rejected Turn 3 and sibling Turns 7–10 and 12 not in
   ancestry). Installed byte-identically (SHA-256 `4c3402940e18c47f…`, verified
   by `verify_hero_lineage.py` exit 0 with 3 fresh critic ACCEPTs on exact
   hash). Act 2: `harley_street_clinic_desktop_4x.png` (5440×3060) from
   `medical-led-act2-2027-01-02` Turn 6 (unchanged in the top-line/strip
   revision).

3. **Subject.** Tall white/cream tower workstation with narrow vented left side
   face, **completely blank cream front panel** (zero dots or LEDs on cream),
   **solid uniform matte dark charcoal-bronze vertical metallic trim strip** on
   the right (x ≈ 750–760 logical, mean RGB around `[91, 85, 76]`, band
   luminance ~85 top to bottom, max band spread ≤ 6 lum on 4K — no reflection
   gradient facing away from the window), and **ONE single small round amber LED
   bead** centred on that strip: `hw_led` = **(755.44, 596.1)** (round, no
   vertical slit). Glow profile: `led_glow_style` `"pinpoint"`, `led_ripples`
   False (no rings, no teardrop/lava smear) and `act2_led_glow` True so the
   single strip LED also glows in Act 2 on `desk_led` (947.6, 583.04).

4. **Camera and composition.** Camera eye-level **just below the front lid rim**
   so the **top lid surface stays hidden**, with the top silhouette forming a
   natural perspective peak at the front arris (~y = 325.87 logical) sloping
   gently down to the right front top corner (~y = 335 logical) and receding
   down to the left back corner — never ruler-flat horizontal. Chassis
   proportions matched to Act 2's slender front-dominated tower: pixel `W/H` ≈
   0.64 (Act 2 ≈ 0.66), front-face width/height ≈ 0.48 (Act 2 ≈ 0.476),
   `side/front` ≈ 0.34 (old side-on master had 0.80). `hw_box` = **(569.96,
   325.87, 772.8, 643.34)** → width **15.09%**, height **41.99%**, centre x
   **49.95%**, top **43.10%**, bottom contact **85.10%**.
   `ACT1_DESKTOP_BOX_TOP_MP4` = **620.7**. `hw_led` (755.44, 596.1) lies
   strictly inside `hw_box` on the strip.

5. **Background.** Sunlit Harley Street consulting room with sash window and
   curtains left, botanical framed print on the panelling left of the tower
   (unoccluded), warm table lamp and white armchair, clean wall mouldings behind
   the box (zero ghost lines), bookshelves right and brown notebook on the
   walnut desk. Matches Act 2 (`desk_scr` (471, 267, 872, 495), `desk_box` (877,
   481, 956, 604), `desk_led` (947.6, 583.04); room landmarks register with Act
   2 at (0, 0) shift, NCC 0.95–0.99). Keyboard and mouse verified in Act 2.

6. **Light and grade.** Soft natural daylight from the left window on satin
   cream and vented side face; matte dark strip on the shaded right side kept
   **solid and non-reflective**; warm amber pinpoint LED glow; smooth natural
   contact shadow under the feet on the walnut desk.

7. **Defects resolved (operator reports on 2 January 2027).** (a) Two LEDs /
   teardrop "drop of lava" glow — fixed by putting one round LED only on the
   vertical metallic strip and blanking the cream panel on both Act 1 and Act 2,
   plus `pinpoint` and `led_ripples` False. (b) Ruler-flat horizontal top line
   and mismatched Act 1/Act 2 size proportions — fixed by the Turn 5 repose with
   hidden lid, sloping peaked top silhouette and Act-2-matched slender
   proportions. (c) Metallic strip reflection gradient facing away from the
   window — fixed by Turns 11 and 13 using a painted flat-RGB `[92, 85, 77]`
   stripe reference guide on `converse --ref-image` with `medium` thinking (four
   prompt-only attempts left 20–33 lum gradients; `minimal` thinking on the 4K
   pass also reintroduced a 15-lum gradient — lesson in
   `HERO_IMAGE_REPEATABLE_PROTOCOL.md`).

8. **Forbidden.** Any LED on the cream front panel; a second LED; vertical-slit
   LEDs; ring halo or ripple glow (`led_ripples` False); ruler-flat horizontal
   top line; visible top lid surface on this hero shot; side-on boxy chassis
   proportions (`side/front` ~0.8); reflection gradient on the metallic strip.
   Never run `build_hero_demo.py` rebuilds in parallel with `edit` calls to
   `build_hero_demo.py` (that race caused the stale-`hw_led` `?v=41` MP4
   defect).

9. **Acceptance.** `verify_hero_lineage.py` exit 0 on exact `turn13` SHA-256
   with 3 distinct critic ACCEPT votes and clean `1 → 5 → 6 → 11 → 13`
   `conversation` ancestry. Encoded MP4 pixels verified directly (cream panel
   amber pixels = 0; strip interior band luminance `[84.4, 84.8, 85.1, 78.7]`,
   RGB ~ `[91, 84, 75]`). Live Chromium desktop check at 1920×930 on `?v=44`
   confirmed solid dark strip, sloping top with hidden lid, one glowing strip
   LED and callout/headline clear of lid. Desktop MP4 3,173,319 bytes (3.17 MB <
   3.5 MB); live desktop `?v=44` (untouched by the mobile-only rebuild — desktop MP4 SHA-256
verified unchanged) and mobile `?v=45` with `mob_hw_box` `(222.85, 741.18,
533.65, 1200.21)` on `harley_street_clinic_hw_mob_4x.png` 1530×2720 (`turn02` of
`medical-mob-top-glow-2027-01-02`, cream panel blank, one round strip LED at
`mob_hw_led` `(508.94, 1132.59)`), `ACT1_MOBILE_BOX_TOP_MP4` `529.41`, mobile
MP4 713,864 bytes, duration 9.500 s — see the mobile rebuild record in
`HERO_VIDEO_PIPELINE.md`.

10. **Generation notes.** All turns via `scripts/nb_hero_session.py` `converse`
    on Google direct Nano Banana 3 (policy 7, wire `previous_interaction_id`
    verified on every turn). Painted guides used ONLY as `--ref-image` visual
    prompts on `converse` — candidate and master PNGs are exact unmodified model
    outputs (zero Python compositing).

