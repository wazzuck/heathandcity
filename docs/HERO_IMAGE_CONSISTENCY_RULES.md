# Hero Image Consistency Rules (Binding)

> Purpose: to stop hero film images regressing in framing,
> perspective, box prominence or overlay alignment between
> revisions. Every hero plate must match its builder constants,
> and every overlay must land on the physical object it names.
> Scope: all five Two-Shot scenes and each of the four plate
> roles in section 2. The five scene identifiers are
> `city-office`, `canary-wharf-night`, `hampstead-garden`,
> `mayfair-evening` and `harley-street-clinic`.
> Binding status: enforced by `AGENTS.local.md` policy 5 and by
> `scripts/verify_hero_image_consistency.py`. A change that
> breaks a MUST rule here must not be committed.
> Language: British Professional English throughout.
> Invariants: the Light-Emitting Diode (LED) point lies inside
> its box for every plate pair; constants are remeasured in
> the same commit as any master change; checks run offline.

---

## 1. How the hero film is assembled

1. Each scene follows Two-Shot Architectural Cinema at 24 frames per
second (fps). 2. Act 1 is a hardware hero plate with a boxless callout
reading `LOCAL AI · OFFLINE`, the Artificial Intelligence (AI) offline
label, anchored to the hardware box and LED constants for that plate. The
camera pushes in slowly, box-centred, from per-scene push magnification
(see builder breath constants) over frames 10 to 68 (section 5.3, rule
14), then holds through the baked callout fade and the whip-pan. 3. An
eight-frame whip-pan at frames 88 to 95 moves to the workstation room. 4.
Act 2 wakes the monitor at frames 96 to 113, then zooms to the 60% sweet
spot at frames 114 to 149. 5. The User Interface (UI) sequence runs to
10.375 seconds. 6. Final outputs are desktop MPEG-4 Part 14 (MP4) at
2560x1440, limited to 3.5 megabytes (MB), and mobile MP4 at 540x960,
limited to 1.5 MB.

   Per-scene breaths: desktop `act1_breath` city 0.1304, canary 0.54,
   hampstead 0.56, mayfair 0.50, harley 0.50; mobile `mob_act1_breath`
   city 0.1304, canary 0.65, hampstead 0.65, mayfair 0.68, harley 0.75.
   Push runs over frames 10 to 68 after a 0.42 s
   establishing hold. Height ratios allow front-on
   perspective down to 0.55: on the locked desk camera a
   front-on box hides its lid depth, so silhouette height
   reads lower at matched physical width. The width ratio
   and the ground-contact row are the primary physical
   scale anchors; height is the secondary check.

Normative words: MUST and MUST NOT are hard gates. SHOULD
is a strong default; departures need a recorded reason.

---

## 2. Plate roles, masters and builder constants

There are four plate roles. Each role maps one master file
to named builder constants in one logical space.

| Master file | Constants | Logical size |
| :--- | :--- | :--- |
| `city_office_hw_hero_4x.png` | `hw_box`, `hw_led` | 1344x756 |
| `city_office_desktop_4x.png` | `DESK_SCR`, `DESK_BOX` | 1344x756 |
| `city_office_desktop_4x.png` | `DESK_LED` | 1344x756 |
| `city_office_mobile_4x.png` | `MOB_SCR`, `MOB_BOX` | 756x1344 |
| `city_office_mobile_4x.png` | `MOB_LED` | 756x1344 |
| `city_office_hw_mob_4x.png` | `mob_hw_box`, `mob_hw_led` | 756x1344 |
| `*_hw_hero_4x.png` (other scenes) | `hw_box`, `hw_led` | 1344x756 |
| `*_desktop_4x.png` (other scenes) | `desk_scr/box/led` | 1344x756 |
| `*_mobile_4x.png` (other scenes) | `mob_scr/box/led` | 756x1344 |
| `*_hw_mob_4x.png` (other scenes) | `mob_hw_box`, `mob_hw_led` | 756x1344 |

1. Desktop Act 1 hardware hero: `hw_base` per scene, with
   `hw_box`, `hw_led` and `orig_hw_size` (1344.0, 756.0).
2. Desktop Act 2 workstation room: for `city-office`,
   `DESK_BASE_NAME` is `city_office_desktop_4x.png`, with
   `DESK_SCR`, `DESK_BOX`, `DESK_LED`, `ORIG_DESK_W` and
   `ORIG_DESK_H`. Other scenes use the `desk_*` constants
   in their scene configuration in `scripts/hero_scenes.py`.
3. Mobile Act 1 hardware hero: the standard is a native
   full-bleed 9:16 portrait plate (`mob_hw_base`) for
   all five scenes. The band-derived form (`mob_hw_x`)
   is only a code fallback if a native master file is
   absent; it is not a shipped standard (section 5).
4. Mobile Act 2 workstation room: for `city-office`,
   `MOB_BASE_NAME` is `city_office_mobile_4x.png`, with
   `MOB_SCR`, `MOB_BOX`, `MOB_LED`, `ORIG_MOB_W` and
   `ORIG_MOB_H`. Other scenes use `mob_*` scene constants.
 5. Master pixel sizes are exact. City-office masters
    are `5440x3060` desktop and `1530x2720` mobile
    Portable Network Graphics (PNG) files; the four
    scale-matched scenes use `5376x3024` desktop and
    `3024x5376` mobile matching their Act 2 masters.
    The checker verifies the four `city-office`
    masters and each other native mobile Act 1 master
    against its expected size (equal to its Act 2 room
    master size) whenever present; absent staging files
    print `[INFO]` skips (section 11).
6. Logical coordinates are builder units, not master
   pixels. Desktop logical space is 1344x756; mobile
   logical space is 756x1344. Never mix the two spaces.

---

## 3. Desktop Act 1 hardware hero plate

Applies to every scene `hw_base` master.

1. `city-office` (retained): MUST centre `hw_box` horizontally at 50% plus
or minus 1.5% of `orig_hw_size` width. The four rescaled scenes are
exempt: rule 11 governs them instead, and no centre-near-50% gate may
apply to a scale-matched box, which sits on the right of the desk. 2.
`city-office` (retained): MUST keep box width at least 14% of frame width
and box height at least 14% of frame height. The four rescaled scenes are
exempt: rule 11 governs them instead. 3. SHOULD keep the box bottom in the
measured band of 83.1% to 87.3% of frame height unless the scene design
records a reason in the pipeline document. 4. MUST keep `hw_led` strictly
inside `hw_box`, and both inside the logical bounds 0 to 1344 by 0 to 756
(or the scene `orig_hw_size` where a scene ever differs). 5. MUST anchor
the boxless `LOCAL AI · OFFLINE` callout to `hw_box` and `hw_led`, so the
callout sits above the lid of the physical box it names. 6. MUST present
one sculptural hero object: the box is the subject, near centre frame,
with no competing workstation, monitor or second appliance in frame. 7.
MUST render the LED glow on the physical LED point at build time. If the
glow misses the box, the plate or the constants are wrong; fix the cause,
not the glow. 8. MUST NOT letterbox, pillarbox or blur-band this plate.
The desktop hero fills a 1344x756 logical frame. 9. MUST bring the Act 1
overlay headline into the centre view grouped just above the baked-in
callout of this plate (section 5.3), rather than pinning it at the top of
the frame far above the box at the bottom. 10. MUST push in on this plate
during Act 1 exactly as section 5.3, rule 14 defines: box-centred crop,
per-scene push magnification (see builder breath constants) over frames 10
to 68, holding at full magnification before the whip-pan. Hero gates in
this section are measured at frame 0, where the scale factor is 1.0, so
they are unchanged by the push-in. 11. The four rescaled scenes (`canary-
wharf-night`, `hampstead-garden`, `mayfair-evening` and `harley-street-
clinic`): MUST match Act 2 scale. At frame 0, the `hw_box` height share
divided by the Act 2 `desk_box` height share (`desk_box` over
`orig_desk_size` in `NEW_SCENES`) MUST lie between 0.55 and 1.40, and the
width-share ratio MUST lie between 0.65 and 1.50. A ratio of 1.0 keeps
exactly the Act 2 apparent size. These ratios replace the absolute centre,
minimum-size and top gates of rules 1 to 3 for these four scenes; `hw_led`
inside `hw_box` and `hw_box` inside the frame still MUST hold. `city-
office` retains rules 1 to 3 unchanged.

City-office reference values (logical units):

- `hw_box` (466.45, 543.04, 876.81, 658.66).
- `hw_led` (507.95, 609.74), inside `hw_box`.

### 3.1 Cross-scene desktop benchmark and allowed signatures

Measured 31 December 2026 from `t=1.5 s` Act 1 and
`t=4.72 s` Act 2 frames of all five installed desktop
MP4s, compared side by side. Desktop Act 1 box shares:

| Scene | Box width | Box height |
| :--- | :--- | :--- |
| `city-office` | 30.5% | 15.3% |
| `canary-wharf-night` | 25.3% | 26.5% |
| `hampstead-garden` | 22.5% | 15.3% |
| `mayfair-evening` | 37.6% | 28.6% |
| `harley-street-clinic` | 15.0% | 38.5% |

1. `city-office` detail: bottom 87.1%, centre 50.0%.
   Its prominence is already consistent with the other
   low-profile hardware scenes: `hampstead-garden` has
   the same 15.3% height at a narrower width.
2. MUST NOT enlarge or re-crop a desktop Act 1 plate
   merely to chase cube-shaped box areas. MUST preserve
   each appliance's true chassis proportions (the tall
   `harley-street-clinic` tower appliance is a scene
   signature) while meeting the governing gates:
   `city-office` keeps centre 50% plus or minus 1.5%,
   bottom 78% to 89%, height at least 14% and width at
   least 14%; the four rescaled scenes meet the
   Act 1-to-Act 2 scale-ratio gates in section 3,
   rule 11 instead (the pre-rescale benchmark table
   above is retained as measured history).
3. Allowed scene signatures, explicitly NOT defects:
   `city-office` is a full-height glazed City suite,
   glass to the top of frame with Portland stone piers
   and mullions and a bookcase sliver at the left,
   whereas the other four scenes show ceiling cornice,
   beams or coving and more interior wall. Interior
   ceiling and wall framing may differ between scenes.
4. Mandatory across all scenes, signatures aside: box
   presence, centred hero placement, the callout above
   the lid without covering the box, LED glow on the
   physical LED, plumb mullions, and within-pair
   lighting and horizon continuity.
5. Desktop Act 2 benchmark at `t=4.72 s`: the
   `city-office` monitor sits centred, waking with a
   white UI; `DESK_SCR` takes 22.8% of master width by
   22.3% of height at `zoom=0`; keyboard and mouse are
   present in all five scenes; appliance right and mug
   left on `city-office`; horizon near 49%. This
   matches the other scenes' composition grammar.
6. Watch item: `city-office` Act 1 and Act 2 props
   inherit the `?v=25` foreground pair, so mug and
   appliance positions differ between the hero plate
   and the workstation plate by existing design. For
   future replacements, MUST NOT increase inter-act
   mug, desk or back-edge drift beyond the `?v=25`
   baseline. MUST remeasure desk horizon parity and
   keep Act 1 and Act 2 mullions and desk horizon
   aligned within 0.5% of frame height where the same
   room is used. Verified parity: mullion x centres
   already match to about 1 pixel at 5440 width, and
   desk back edge rows sit at about 2370 to 2410 in
   both plates.

---

## 4. Desktop Act 2 workstation room plate

Applies to `city_office_desktop_4x.png` for `city-office`
and to each other scene desktop room master, whose
constants live in that scene configuration.

1. MUST keep the LED inside its box: `DESK_LED` inside
   `DESK_BOX` for `city-office`; the equivalent `desk_led`
   inside `desk_box` for every other scene.
2. MUST keep the screen rectangle inside the logical
   frame (0, 0, 1344, 756), with aspect ratio (width
   divided by height) between 1.5 and 2.05. The target is
   a 16:9 inner fit inside the bezel groove.
3. MUST place the UI inside the rounded bezel groove.
   `DESK_SCR` is the inner bezel groove screen rectangle,
   not the outer monitor body. The UI must never cover
   the bezel or spill onto the monitor frame.
4. MUST show a matching keyboard and mouse in every desk
   shot, aligned with the monitor and the appliance box.
5. MUST keep desk geometry coherent: for `city-office`
   the walnut desk back edge sits at about 77.5% of
   height, the desk occupies roughly the bottom 22% to
   25%, and the desk vanishing point (VP) row is at
   about 49.1% of master height.
6. MUST NOT introduce a second monitor, a floating
   screen, or furniture cropped by the frame edge in a
   way that reads as unfinished at 100% magnification.
   Edge inspection is defined in section 7.

City-office reference values (logical units):

- `DESK_SCR` (519.56, 402.21, 825.42, 570.95).
- `DESK_BOX` (899.54, 544.02, 1173.04, 640.87).
- `DESK_LED` (954.64, 609.0), inside `DESK_BOX`.

---

## 5. Mobile Act 1 hardware hero plate

Mobile Act 1 has one shipped standard: a native
full-bleed 9:16 portrait plate (`mob_hw_base`), now used
by all five scenes (`city-office`, `canary-wharf-night`,
`hampstead-garden`, `mayfair-evening` and
`harley-street-clinic`). The band-derived form
(`mob_hw_x`, section 5.2) is retained only as a code
fallback if a native master file is absent. Blurred or
scrim-dimmed bands at the top or bottom of a shipped
mobile Act 1 frame are prohibited (section 5.1, rules
13 to 15).

### 5.1 Native portrait plate (`mob_hw_base`)

Applies to every scene that sets `mob_hw_base`. At the
time of writing all five scenes set it: `city-office`
with `city_office_hw_mob_4x.png`, plus
`canary-wharf-night`, `hampstead-garden`,
`mayfair-evening` and `harley-street-clinic` with their
`*_hw_mob_4x.png` masters. Every such master is
1530x2720, with constants `mob_hw_box` and
`mob_hw_led`, and `orig_mob_hw_size` (756.0, 1344.0).
When `mob_hw_base` is present and its file is installed,
the builder must not use `mob_hw_x` for that scene.
`mob_hw_x` remains only a code fallback path for a
missing native master file (section 5.2).

All shares below are fractions of the logical frame
(756 wide by 1344 high), expressed as percentages.

1. `city-office` (retained): MUST keep the box width
   between 35% and 80% of frame width. The four
   rescaled scenes are exempt; rule 16 governs them.
2. `city-office` (retained): MUST keep the box height
   between 13% and 36% of frame height. The four
   rescaled scenes are exempt; rule 16 governs them.
3. `city-office` (retained): MUST centre the box
   horizontally at 50% plus or minus 5% of frame width
   (45% to 55%). The four rescaled scenes are exempt:
   a scale-matched box sits on the right of the desk,
   and no centre gate may apply to it (rule 16).
4. MUST keep `mob_hw_led` strictly inside `mob_hw_box`.
5. `city-office` MUST also pass its tighter retained
   gates, which are a subset of rules 1 to 3: width
   55% to 80%, height 13% to 24%, centre 50% plus or
   minus 1%, box top 60% to 74% of height, and box
   bottom 78% to 88% of height. The checker enforces
   the tighter city ranges directly. The four other
   scenes are gated by rule 16 (scale ratio), rule 4
   (LED inside box) and rule 15 (no-blur MAE) only,
   because their true chassis proportions (for
   example the tall `harley-street-clinic` tower and
   the low `hampstead-garden` appliance) sit outside
   the city top and bottom bands by design.
6. `city-office` MUST trim excess sky. The tallest
   tower top inside the centre glass pane must sit
   within the top 12% strip of frame height measured
   from the top. Blank sky above the skyline is a
   defect because it shrinks the box into
   insignificance. The checker enforces this onset
   limit on the city master (section 11).
7. `city-office` MUST keep the bottom desk share
   between 20% and 32% of height, so the desk anchors
   the portrait frame. For the four other scenes,
   rule 14 governs the bottom edge instead.
8. MUST crop on clean glass edges. No half-sliced
   mullion may touch either side edge of the frame.
9. MUST exclude peripheral props from the crop. A mug
   or other side prop outside the centre pane must not
   appear, sliced or whole, in the trimmed master.
10. MUST remap constants by the exact affine transform
    in section 8 when cropping. Estimated or eyeballed
    constants are a defect.
11. MUST verify the rendered result: LED glow on the
    physical LED and callout above the lid, checked in
    a live screenshot under section 11.
12. MUST NOT use mirror-fill, cross-plate patching or a
    rectangle pasted from another plate to remove any
    object from the master. See section 7, rule 6.
13. MUST NOT ship blurred or scrim-dimmed letterbox
    bands at the top or bottom of mobile Act 1. In
    particular, MUST NOT paste a narrow desktop band
    over a blurred room backdrop (the builder helper
    `_make_blurred_room_backdrop`: Gaussian blur radius
    4.5 pixels plus a dark scrim at alpha 84, with a
    68-pixel alpha feather at the join) and release
    the result as a shipped frame. `mob_hw_x` remains
    only a code fallback if a native master file is
    absent; a build that exercises that fallback does
    not meet this standard and must not be released
    as mobile Act 1.
14. MUST NOT present a dark desk-front lip, apron or
    floor band at the bottom border. The desk surface
    MUST run cleanly to the bottom border of the
    frame, with no dark horizontal lip strip.
15. MUST pass the no-blur mean absolute error (MAE)
    gate on the top strip, at or above 20.0. The
    checker builds the reference backdrop by resizing
    the scene mobile Act 2 room master to 540x960 with
    Lanczos resampling, applying a Gaussian blur of
    radius 4.5 pixels, compositing a (14, 15, 18, 84)
    scrim over it with alpha compositing, and converting
    to Red-Green-Blue (RGB). For `city-office` the room
    master is `MOB_BASE_NAME`; for each other scene it
    is `NEW_SCENES[scene]["mob_base"]`. The checker
    resizes the Act 1 master to 540x960 the same way,
    computes the mean absolute RGB difference over
    rows 10 to 119 (the slice [10:120]), and requires
    MAE at or above 20.0. It also requires the exact
    1530x2720 master size whenever the master file is
    present. Calibration, 31 December 2026: legacy
    blurred-band frames measured MAE 1.3 to 8.7, while
    the five native masters measure 35.1 to 77.0, so
    the threshold sits between the two populations.
    When either file is absent from a custom staging
    directory, the checker prints an `[INFO]` skip for
    that file-based check; the default assets directory
    holds every file, so every gate runs there.
16. The four rescaled scenes (`canary-wharf-night`,
    `hampstead-garden`, `mayfair-evening` and
    `harley-street-clinic`): MUST match Act 2 scale.
    At frame 0, the `mob_hw_box` height share divided
    by the Act 2 `mob_box` height share (`mob_box` over
    `orig_mob_size` in `NEW_SCENES`) MUST lie between
    0.55 and 1.40, and the width-share ratio MUST lie
    between 0.65 and 1.50. These ratios replace rules
    1 to 3 for these four scenes (operator instruction:
    Act 1 apparent size must match Act 2 across the
    whip-pan). In place of any centre gate, `mob_hw_box`
    MUST lie inside the logical frame
    (`0 <= x0 < x1 <= width`, likewise for height), and
    rule 4 (`mob_hw_led` inside `mob_hw_box`) and rule
    15 (no-blur MAE at or above 20.0) still MUST hold.
    `city-office` retains rules 1 to 8 unchanged.

City-office measured values after the `?v=29` trim,
taken directly from the current constants:

- `mob_hw_box` (140.77, 953.26, 616.09, 1143.56).
- `mob_hw_led` (188.57, 1085.35), inside `mob_hw_box`.
- Box width 62.87%, height 14.16%, centre 50.06%.
- Box top 70.93%, bottom 85.09% of height.
- Tallest tower top at about 4.2% of height.
- Desk back edge at about 76.9%; desk share 23.1%.

The four converted scenes (mobile `?v=15`, 31 December
2026), measured from the installed constants. These
pre-rescale values are retained as history: after the
scale rescale, the four scenes are governed by rule 16
instead of rules 1 to 3, while `city-office` passes
both its retained gates and the tighter city gates in
rules 5 to 7:

- `canary-wharf-night`: `mob_hw_box` (167.12, 1045.96,
  588.88, 1304.64); `mob_hw_led` (409.13, 1212.56);
  width 55.79%, height 19.25%, centre 50.00%.
- `hampstead-garden`: `mob_hw_box` (169.56, 1100.55,
  587.55, 1288.42); `mob_hw_led` (559.84, 1201.69);
  width 55.29%, height 13.98%, centre 50.07%.
- `mayfair-evening`: `mob_hw_box` (115.4, 919.92,
  637.34, 1185.24); `mob_hw_led` (569.22, 1042.09);
  width 69.04%, height 19.74%, centre 49.78%.
- `harley-street-clinic`: `mob_hw_box` (240.36,
  763.76, 543.71, 1215.54); `mob_hw_led` (446.19,
  1142.89); width 40.13%, height 33.61%, centre 51.86%.

No-blur MAE measured values (rule 15, top strip rows
10 to 119, threshold 20.0): `city-office` 71.49,
`canary-wharf-night` 36.95, `hampstead-garden` 76.99,
`mayfair-evening` 35.11, `harley-street-clinic` 52.91.
The four converted scenes therefore span 35.11 to
76.99, inside the calibration range in rule 15.

Generation and lip-trim record: the four portrait
plates were generated via OpenRouter with the model
`google/gemini-nano-banana-3`, at a total cost of
$0.2568 for the four plates, leaving a verified
balance of $9.7713 after the calls. The first-pass
Nano Banana plates still carried dark desk-lip and
bottom bands. Those bands were removed
deterministically, at zero extra AI cost, with exact
9:16 crops from
`y=0` to bottom rows `vy1=2390` (canary-wharf-night),
`2418` (hampstead-garden), `2472` (mayfair-evening)
and `2490` (harley-street-clinic) of each generated
plate, where `cw = vy1 * 1530/2720`, horizontally
centred and resized to 1530x2720 with Lanczos
resampling (zero stretch). The cropped plates were
installed as new master files; no existing master
was overwritten.

### 5.2 Band-derived mobile Act 1 (`mob_hw_x`): fallback only

This form is NOT a shipped standard for any scene. It
is retained only as a code fallback for the case where
a native `mob_hw_base` master file is absent when the
builder runs. Historically, the builder cropped a
vertical slice `mob_hw_x` from the desktop hero image,
scaled it to the mobile width, and feathered it over
`_make_blurred_room_backdrop` (Gaussian blur radius
4.5 plus a scrim at alpha 84, feathered over 68 pixels
at each join), leaving blurred dark bands at the top
and bottom of the frame. Legacy frames built that way
measured MAE 1.3 to 8.7 under rule 15 and fail the
no-blur gate.

1. MUST NOT release a shipped mobile Act 1 frame made
   by pasting a desktop slice over the blurred room
   backdrop, however cleanly feathered (rule 13).
2. Historical slice values, retained for the fallback
   mapping only: canary-wharf (392, 952); hampstead
   (412, 934); mayfair (300, 1058); harley-street
   (431, 911), in desktop logical units.
3. In the fallback path only, the callout MUST remain
   anchored to the mapped LED position of the cropped
   box, not to the desktop position. A callout
   floating off the lid is a fail in any path.
4. In the fallback path only, MUST NOT widen the slice
   to include side props that the desktop hero shows
   at its edges.

### 5.3 Act 1 overlay headline: one focal point (mobile
### throughout, desktop Act 1)

This subsection governs the grouped film overlay
headline: on mobile for the whole film under the
media query `(max-width: 720px), (max-aspect-ratio:
3/4)`, and on wider viewports from the film start
until the wake fade ends (the poster fallback
grouped window included). Outside those windows the
desktop timed top-beat cadence applies unchanged
(rule 4). The grouped overlay is the single beat-0
line, `"Local private AI on your desk."`, set by
`syncHeadline` in `js/app.js`. It is not the
`LOCAL AI · OFFLINE` callout baked into the film by
`_apply_device_cue`.

1. Single focal point. On mobile, MUST NOT pin the
   headline at the top of the viewport while the
   appliance box sits at the bottom: two separated
   focal points compete and the eye must shuttle
   between them. During the Act 1 push-in (rule 14) the
   grouped place tracks the rising box top, so the foot
   stays the same distance above the moving callout
   throughout. MUST place the headline foot
   `HEADLINE_CALLOUT_GAP_PX = 10` Cascading Style
   Sheets (CSS) pixels above the capital top of the
   baked-in `LOCAL AI · OFFLINE` callout. The callout
   capital top is `CALLOUT_CAP_OFFSET_MP4 = 75` MP4
   pixels above the box top in 540x960 MP4 space
   (12 stem anchor + 36 stem + 11 gap + 16 capital
   height, as drawn by `_apply_device_cue`). On
   desktop the same 10 CSS pixel gap applies above a
   capital top that is
   `DESKTOP_CALLOUT_CAP_OFFSET_MP4 = 124.11` MP4
   pixels above the box top in 2560x1440 MP4 space
   (58 scaled units at 2560/1440 plus a measured
   21-pixel capital height). The
   grouped place is applied by the
   `.page-home .cinema-headline.act1-near-box` rule,
   which translates by `var(--act1-headline-dy, 0px)`
   over a 0.45-second transform transition, dropped
   while the push-in runs (rule 14).
   Legibility MUST come from a localized pill on the
   text itself (a translucent dark background,
   fully-rounded corners and `0.14em 0.5em` padding on
   `.cinema-headline__text`), and the grouped container
   MUST switch the travelling radial-gradient scrim off
   (`background: none`): a scrim that travels with the
   headline reads as a grey smudge band across the
   scene behind it. The grouped rule MUST NOT carry an
   opacity transition; the script smoothstep alone
   drives opacity (rule 3).
2. Position lock while grouped. MUST keep the same
   headline text while grouped, and the same pixel
   position from the push-in completion (rule 14,
   `t=2.833 s`) into Act 2: on mobile through the wake
   until the fade, and on desktop from the film start
   through the wake until the fade ends. During the
   push-in itself the position tracks the box (rule 14)
   and MUST rise monotonically with it. MUST NOT slide
   the headline back to the top while grouped, and MUST
   NOT swap to beat 1 or beat 2 inside a grouped window.
   Measured gate (mobile): the text top difference
   between `t=3.1 s` (push complete, held) and the last
   full-opacity wake moment before the fade (`t=4.1 s`
   for `city-office`; `t=3.7 s` for the other four scenes)
   MUST be at most 1 CSS pixel, and the foot-to-callout
   gap at `t=1.5 s` (mid-push) MUST be 10 CSS pixels
   within 1 CSS pixel (the 0.5-pixel write tolerance
   plus one frame of travel; rule 14). The
   position was still unchanged at `t=4.5 s` / `t=4.3 s`
   even while opacity faded (rule 3). The helper
   `syncAct1HeadlinePosition` subtracts the actually
   rendered `translateY` values from the computed
   transform matrices, so a transition in flight
   cannot feed back and oscillate; it writes only on
   a move greater than 0.5 CSS pixels and clamps the
   text top at least 40 CSS pixels below the viewport
   top.
3. Disappearance during the wake. The overlay MUST
   fade over 0.5 seconds DURING the Act 2 wake, from
   the windows tabulated in `ACT1_WAKE_FADE` in
   `js/app.js`: [4.21, 4.71] seconds for
   `city-office` (wake frames 96 to 113, 4.00 to 4.75
   seconds at 24 frames per second; the zoom starts at
   frame 114, 4.75 seconds) and [3.79, 4.29] seconds
   for the other four scenes (wake frames 88 to 103,
   3.67 to 4.33 seconds; the zoom starts at frame 104,
   4.33 seconds). Each fade therefore completes
   strictly before the zoom, and long before the user
   interface cursor and query typing (6.5 seconds for
   `city-office`; 5.417 and 5.667 seconds for the
   other four). Fading during the wake, rather than
   during the zoom, keeps the held headline from
   sitting white on white over the waking monitor in
   the scenes where it overlapped the lit screen.
   Opacity MUST be a pure deterministic function of
   `currentTime` (1 before the fade, a smoothstep fade
   inside it, 0 at and after the fade end, and 1 while
   the poster fallback is active), set through
   `headlineEl.style.opacity` with no stylesheet
   opacity transition on the grouped rule and no
   state-machine class latching, so seeking and replay
   restore cleanly and nothing trails past the fade
   end. On desktop the fade end hands over to the
   timed top beats (rule 4) at the same windows. The
   checker asserts the exact windows.
4. Desktop Act 1 grouping, then top beats. On desktop
   the operator has now reviewed the frame and asked
   for the text to be brought into the centre view:
   desktop was previously left at the top pending that
   review, with the same split-focal-point defect
   mobile had. Beat 0 MUST therefore sit grouped just
   above the callout through Act 1 (rule 1, desktop
   offset), fading during the wake at the same windows
   as mobile (rule 3), under the same pill and
   one-colour rule (rule 6). At the fade end the
   desktop branch MUST clear the grouped inline styles
   exactly once (inline `style.opacity`, the
   `--act1-headline-dy` custom property and the
   `act1-near-box` class) and run the timed top-beat
   cadence: beat 1 from the fade end until `b2`, beat 2
   after `b2`. That handover is a deliberate timing
   shift — beat 1 previously appeared at `b1` during
   the wake; now beat 0 holds and fades through the
   wake and beat 1 takes over at the top for the zoom.
   In the poster fallback desktop MUST likewise keep
   beat 0 static grouped over the still plate at full
   opacity, with no beat cycling (rule 8). Switching
   media queries MUST clear and re-apply cleanly with
   no stale grouped class or shift surviving a
   breakpoint crossing.
5. Constant sync and cache versions.
   `ACT1_MOBILE_BOX_TOP_MP4` in `js/app.js` mirrors
   `TWO_SHOT_SCENES[sid]["mob_hw_box"][1] * (960 / 1344)`
   for every scene, within 0.05 MP4 pixels.
   `ACT1_DESKTOP_BOX_TOP_MP4` likewise mirrors
   `TWO_SHOT_SCENES[sid]["hw_box"][1] * (1440 / 756)`
   within 0.05 MP4 pixels, and
   `DESKTOP_CALLOUT_CAP_OFFSET_MP4` MUST equal 124.11
   within 0.01. The push-in constants MUST likewise agree
   in both files: builder `ACT1_PUSH_START_FRAME` and
   `ACT1_PUSH_END_FRAME`, and the per-scene breath maps.
   The script MUST hold `ACT1_PUSH_BREATH_DESKTOP`
   (mirroring each builder `act1_breath`) and
   `ACT1_PUSH_BREATH_MOBILE` (mirroring each builder
   `mob_act1_breath`), every entry equal to its builder
   constant within 0.001 for all five scenes, alongside
   script `ACT1_PUSH_START_FRAME`, `ACT1_PUSH_END_FRAME`
   and `ACT1_PUSH_FPS` (rule 14). The former scalar
   `ACT1_PUSH_BREATH` is retired.
   MUST update those maps in the same
   commit as any `mob_hw_box` or `hw_box` change; the
   checker in section 11 enforces the matches and MUST
   pass before committing. MUST bump the `?v=` query of
   `css/styles.css` or `js/app.js` in `index.html` for
   any change to either file, even when every video
   and poster binary is unchanged (in the critique-fix
   change `css/styles.css?v=50` and
   `js/app.js?v=20261231e` moved while media stayed at
   `?v=29`, `?v=15` and `?v=14`).
6. One headline colour. Headline text colour is ONE
   colour in every scene and viewport: the stylesheet
   base colour (`#f8f7f3`, near-white). No per-scene
   colour inversion is permitted for
   `.cinema-headline__text`. Distinguish carefully:
   this rule governs the HTML overlay headline only;
   the baked-in `LOCAL AI · OFFLINE` caption ink may
   still adapt per scene (`cue_tone`) for legibility
   on its background. Legibility on bright scenes
   (`harley-street-clinic` cream wall) is provided by
   the shared dark translucent pill behind the grouped
   text (`rgba(11, 17, 29, 0.42)`), never by darkening
   the text and never by a pale fill (which read as a
   stray white box — operator-flagged and removed
   31 December 2026). History: a per-scene dark
   variant for Harley Street was introduced in the
   critique fixes earlier on 31 December 2026 and
   retired the same day on operator instruction for
   consistency, after being observed rendering black
   text while every other scene rendered white. The
   checker asserts that no dark-variant class remains
   in the script or stylesheet, that the shared pill
   background is intact, and that the base near-white
   colour is intact.
7. Reduced motion. Under
   `(prefers-reduced-motion: reduce)` the opener MUST
   remain displayed as a static hero: the poster plate
   shown, the video hidden, the headline shown with
   beat zero active and the explore cue reachable.
   MUST NOT hide the opener wholesale, and MUST NOT
   cycle headline beats. The script already stops at
   setup under reduced motion, and the poster-cycle
   starter MUST additionally decline to start its
   interval when reduced motion is requested.
8. Poster fallback grouping. When the video cannot
   play and the poster fallback takes over, grouping
   MUST NOT simply lapse to the top of the screen.
   The helper MUST measure the poster plate geometry
   instead (the poster `img` shares the video box and
   fitting rules, and the mobile poster shares the
   finished-video coordinate space), applying the same
   near-box place over the still plate. Only when no
   usable poster geometry exists MAY it keep the
   already-applied shift. The pause button MUST stay
   visible in this state as the retry control, with
   its label and icon synchronised to the paused video.
9. Screen-reader film summary. Because the visible
   headline and the video are both hidden from
   assistive technology, the page MUST carry a
   visually hidden summary (`#cinema-headline-sr`,
   class `sr-only`) stating the three beat lines for
   the selected scene followed by the offline claim.
   The script MUST refresh it in
   `applySceneHeadlines` whenever the scene headlines
   are applied; the markup default is the
   `city-office` lines.
10. Short viewports. At a viewport height of at most
    540 CSS pixels the opener MUST drop its minimum
    height and use the full small-viewport height, at
    any width, so the explore cue and pause controls
    stay above the fold on short landscape phones
    instead of being pushed below it.
11. Wrap, never clip. Headline text MUST wrap rather
    than clip (`white-space: normal`): at design
    widths the line still fits on one line, but under
    text-only zoom the reader MUST receive a wrapped
    line, never silently clipped words.
12. Honest disclosure. The footer MUST state that
    the office scenes in the film are generated
    architectural visualisations composited with the
    office foregrounds, covering every scene. This
    supersedes the earlier city-skyline-only note.
    The `city-office` alternative text MUST likewise
    describe a generated skyline visualisation.
13. Dead-space framing. Act 1 masters MUST NOT leave
    a large low-detail expanse (blank wall, dark
    ceiling, empty sky or patio) above the focal group
    where a crop can remove it without decapitating
    landmarks or breaching the box gates. Preferred
    after trimming: mobile box top at 55% to 70% of
    frame height; desktop `hw_box` top at 58% to 68%
    where the scenery allows. Hard checker gates
    (`city-office` only; the four rescaled scenes are
    governed by their scale ratios instead): the
    native mobile box top MUST be at most 76% (the
    80% width gate binds first on wide low boxes, so
    a tighter top bound is infeasible there) and the
    desktop `hw_box` top MUST be at most 72%. A scene
    MAY be left untrimmed only with measured evidence
    recorded in the pipeline item (for example a tower
    peak too near the top to crop past, or a box that
    already fills the frame). Trim procedure MUST:
    back up every affected master into a named backup
    directory first; crop an exact-aspect window
    keeping the bottom edge, centred on the box centre
    and clamped inside the master; resize back to the
    native pixel size; remap box and Light-Emitting
    Diode (LED) constants by the exact integer crop
    rectangle used, recorded in the builder comment;
    rebuild only the affected form factor and bump
    only its URLs.
14. Act 1 push-in and headline tracking (31 December
    2026). Every scene MUST push in during Act 1 in both
    form factors: a box-centred clamped crop
    (`_act1_crop` in the builder) from magnification 1.00
    to a per-scene magnification of `1 / (1 - breath)`
    (1.15 at the initial breath of 0.1304, larger for the
    rescaled scenes at their final breaths in section 1),
    driven by the per-scene breath (`act1_breath`
    desktop, `mob_act1_breath` mobile; both maps started
    at 0.1304 for every scene and now differ per scene,
    with builder and script maps moving together, rule
    5) and eased by `_act1_push_zoom` over frames 10 to
    68 at 24 frames per second (a 0.42 s establishing
    hold, then 0.417 to 2.833 seconds). The push MUST
    complete before the baked callout fade begins (frame
    72 on desktop and city mobile; frame 68 on generic
    mobile, where completion coincides with the fade
    start) and MUST hold at full magnification through
    that fade and the whip-pan. Frame 0 is the unpushed
    plate (scale 1.0), so every static gate in sections
    3 and 5.1 is measured there and is unchanged. The
    crop is clamped inside the master; the script
    tracking below assumes the bottom-anchored case,
    which MUST hold for every scene and form factor:
    box centre fraction at least
    `1 - (1 - breath) / 2`, computed per scene and form
    factor from that scene breath (56.52% at the initial
    breath of 0.1304; measured centres span 66.20% to
    84.32%). At push end the box height share MUST lie
    between 8% and 75% of frame height and the pushed
    box MUST stay inside the frame. The grouped
    headline MUST track the moving callout with the same
    easing: at film time `t` the progress is the builder
    smootherstep of `t * 24` over frames 10 to 68 (0 in
    the poster fallback, whose plate is frame 0), the
    pushed box top fraction is the frame 0 top fraction
    minus `(1 - scale)` divided by `scale`, with
    `scale = 1 - breath * progress` for the active scene
    and form factor (mobile map on phones, desktop map
    elsewhere, falling back to 0 if undefined), and the
    foot then
    rests `HEADLINE_CALLOUT_GAP_PX` above the capital top
    at the unscaled callout offset (the callout is drawn
    in finished-video pixels after the crop resize). The
    tracking MUST be driven once per animation frame while
    the film is playing and the push is moving (the
    `timeupdate` event alone fires only a few times per
    second and trails the box by several pixels at peak
    velocity); the loop MUST stop at the hold and MUST NOT
    run while paused.
    While `0 < progress < 1` the headline MUST carry the
    `act1-pushing` class and the stylesheet rule
    `.cinema-headline.act1-near-box.act1-pushing` MUST
    drop the transform transition (`transition: none`,
    and still no opacity transition) so tracking writes
    land without lag; at the hold the class MUST be
    removed, restoring the transition for resizes. The
    class MUST be cleared wherever the grouped place is
    cleared (grouping window exit, media-query change,
    desktop handover to the timed top beats). The
    checker asserts both breath maps against the builder
    within 0.001, the window and frame-rate constants in
    both files, the helper and class toggle in the
    script, the pushing stylesheet rule, the
    bottom-anchor precondition per scene (from its own
    breath), and the push-end height and inside-frame
    gates (section 11).
15. Canary-wharf focus-pull background bokeh. Only
    `canary-wharf-night` MUST set `act3_bokeh` to true;
    every other scene MUST leave it absent or false.
    The builder helper `_apply_focus_bokeh` MUST return
    its input unchanged when the radius is at or below
    0.05 pixels, so the zoomed-out frame and the Act 1
    poster stay pixel-identical to the unblurred plate.
    Outside a sharp rectangle it MUST composite a
    Gaussian blur, feathered over 2 pixels outside a
    pad of 0.2% of frame width (at least 2 pixels)
    beyond the rectangle. In Act 2 and Act 3
    the sharp rectangle MUST be the monitor screen box
    (`dx0, dy0, dx1, dy1`), keeping screen and inner
    bezel razor sharp, with maximum radius 5.5 pixels
    at 2560x1440 desktop output and 3.2 pixels at
    540x960 mobile output, ramped by smootherstep zoom.
    In Act 1 the sharp rectangle MUST be the appliance
    box expanded by 4 pixels, with maximum radius 2.0
    desktop and 1.2 mobile, ramped by push progress.
    This is a compositor focus effect on the finished
    frame, not a blur applied to any master plate
    (section 7, rule 5). Finding: AI-upscaled night
    skylines contain lumpy window blobs that are
    invisible at the wide view but glaring at the 60%
    zoom, so this exterior bokeh outside the monitor
    bezel exists to fix zoom artefacts without altering
    the liked zoomed-out image. A higher Constant Rate
    Factor (CRF) value (25 on canary desktop) worsened
    blob and block visibility, so the canary `desk_crf`
    is tuned back down to 24 within the size caps; the
    rebuild MUST verify the 3.5 MB cap holds.

---

## 6. Mobile Act 2 workstation room plate

Applies to `city_office_mobile_4x.png` for `city-office`
and to each other scene mobile room master.

1. MUST keep the LED inside its box: `MOB_LED` inside
   `MOB_BOX` for `city-office`; the equivalent mobile
   constants inside their boxes for every other scene.
2. MUST keep the screen rectangle inside the logical
   frame (0, 0, 756, 1344), with aspect ratio between
   1.5 and 2.05 (the 16:9 inner fit tolerance again).
3. MUST be native 9:16 portrait with zero letterbox
   bands and zero blurred filler bands. The portrait
   master fills the whole mobile frame.
4. MUST centre the monitor on the portrait axis, show
   a matching keyboard and mouse, and keep the mug on
   the left with the appliance box on the right.
5. MUST place the mobile UI inside the bezel groove
   screen rectangle (`MOB_SCR` for `city-office`), with
   the same no-bezel-cover rule as desktop Act 2.
6. MUST NOT reuse a cropped desktop plate as a
   substitute for a native portrait room master. The
   mobile room is composed for portrait from the start.

City-office reference values (logical units):

- `MOB_SCR` (217.41, 865.69, 508.45, 1013.93).
- `MOB_BOX` (522.78, 1009.48, 735.25, 1101.39).
- `MOB_LED` (565.27, 1074.21), inside `MOB_BOX`.

---

## 7. Cross-cutting pair and scene rules

These rules bind every Act 1 and Act 2 pair in all five
scenes. Each pair must read as one continuous space.

1. Horizon lock. MUST place the background true horizon
   between 48% and 52% of master height. MUST keep the
   gap between that horizon and the Act 2 desk VP row
   at or below 4% of height. MUST NOT tilt the plate:
   tower vertical lean at or below 1 degree absolute,
   and within 1 degree of the window mullions, against
   a mullion lean target of at or below 0.3 degrees.
   Lesson `?v=26`: horizon at 77.5% against a desk VP
   at 48.9% (a 29% gap) with a 9.88 degree upward tilt
   bent the whole room. Such a plate is rejected.
2. Pair background continuity. MUST pair Act 1 and Act
   2 plates on an identical or pair-matched background.
   Outside moving-object masks, the maximum per-pixel
   difference between paired backgrounds must be small;
   a shared deterministic background gives a maximum
   difference of 0 outside the masks. Any visible jump
   in skyline, mullions or horizon at the whip-pan is
   a defect.
3. Plumb verticals. Tower edges, mullions and door
   frames must stand plumb to the rules in rule 1. A
   lean that the eye can catch against the glass is a
   fail even if the numeric gate barely passes.
4. Grade. On daylight glass plates, the 98th percentile
   (p98) luminance MUST NOT exceed 210. For blue-sky
   scenes, the upper-sky colour MUST satisfy blue
   channel greater than green greater than red (B > G > R
   in Red-Green-Blue (RGB) order), so the sky reads
   blue and not grey or green.
   City-office background grade (`?v=31`, 31 December
   2026): a deterministic regrade from the native pure
   skyline plates (`S_v28_sky_desk_4k.jpg`,
   `S_v28_sky_mob_2k.jpg`) applies two full-frame
   grades blended by smoothstep over `y` in
   [0.42H, 0.52H] (where `H` is the master height):
   a sky grade (saturation x1.00, warm balance at
   half strength R x1.03, G x1.008, B x0.965, no
   contrast, the `?v=28` shoulder knee 0.60 slope
   0.48 at exposure x0.96) and a rooftop grade
   (saturation x1.30, warm balance R x1.06,
   G x1.015, B x0.93, linear contrast x1.10 about
   0.5, hue-preserving shoulder knee 0.72 slope
   0.55, ladder exposure desktop x0.81 / mobile
   x0.84); then one shared warm-neutral veil of
   1.0% [0.97, 0.94, 0.89], replacing the previous
   2.5% cool veil; and
   `UnsharpMask(radius=2, percent=35, threshold=3)`
   before the standard Gaussian blur (1.0 desktop,
   0.8 mobile). The rooftop exposure ladder MAY
   deepen below its starting point to meet the p98
   gate for this grade, at p98 <= 205 per RGB
   channel for this grade (the rulebook gate above
   remains <= 210). Rooftop saturation target,
   measured as Hue-Saturation-Value (HSV)
   saturation on mask-0 glass pixels, is >= 0.22
   on both form factors; measured zoned `?v=31`
   values are desktop rooftops 0.281 (mean
   R > G > B) and mobile rooftops 0.249 (mean R
   and G within 0.003, both above B), with desktop
   sky 0.328 and mobile sky 0.279 reported
   factually. Sky saturation is subordinate to
   separation and onset: the sky MUST NOT be
   saturated toward tower-glass colour, and the
   checker skyline onset on the mobile Act 1
   plate MUST be at most 12%. The first `?v=31`
   grade at sky x1.45 blended towers into sky
   (onset 23.48% fail) and x1.18 still read
   23.48%; the zoned grade restores tower/sky
   separation (49.3 by tip-versus-adjacent-sky
   sampling), and applying the historical `?v=29`
   mobile sky-trim crop and `?v=30` desktop
   dead-space crop to the Act 1 masters restores
   the checker onset to 4.30% (pass). Regrades
   MUST preserve those Act 1 crops.
   background glass p98 is desktop RGB
   [190, 185, 199] and mobile [193, 184, 191].
5. Gentle blur only. Any depth blur applied to a hero
   plate MUST NOT exceed 1.2 pixels at logical scale.
   Heavy blur hides geometry errors and is a defect.
   Narrow exception: the canary-wharf focus-pull bokeh
   in section 5.3, rule 15 is a compositor effect on
   finished frames outside a sharp rectangle, applied
   only as the camera moves, never to a master plate
   and never at zoom 0.
6. No patch artefacts. MUST NOT remove object
   silhouettes by mirror-fill or by pasting a rectangle
   from another plate. Lesson `?v=28`: patching the
   monitor, workstation and appliance out of an anchor
   plate left vertical pole seams above the Act 1
   appliance and duplicated miniature roof shapes and
   dark posts behind the mobile appliance. Use a pure
   unobstructed background plate with zero interior
   objects, composited with clean matted foregrounds,
   or a single generated plate whose foreground
   geometry is kept clean from the start.
7. Edge and appliance-zone inspection. MUST inspect
   every plate at 100% magnification along all frame
   edges and in the Act 1 appliance zone before
   accepting it. Half-sliced objects at an edge, seam
   lines, duplicated shapes and stray posts fail here.
8. Landmark scale and prominence. The skyline must be
   close and recognisable, with the iconic cluster
   filling the glass. Lesson `?v=27`: a distant suburb
   sprawl under tiny towers lost the close City cluster
   feel of earlier scenes. Tiny distant landmarks are
   a defect.
9. One-photograph coherence. Lighting direction and
   colour temperature MUST match between the exterior
   view and the interior, and within each composite,
   so the plate reads as one photograph. A skyline
   graded warmer or cooler than the room fails.
10. Desk-shot furniture. Every desk shot in every scene
    MUST include a matching keyboard and mouse. Their
    absence is a defect, not a styling choice.

---

## 8. Coordinates, builder sync and geometry invariants

1. LED inside BOX. MUST hold for every pair: `hw_led`
   in `hw_box`, `DESK_LED` in `DESK_BOX`, `MOB_LED` in
   `MOB_BOX`, and `mob_hw_led` in `mob_hw_box`, plus the
   equivalent scene constants for the other four scenes.
2. Bounds. Every box and screen rectangle MUST lie
   inside its logical frame. Every LED MUST lie inside
   its logical frame and inside its box.
3. Same-commit remeasurement. MUST remeasure builder
   constants in the same commit as any master crop,
   move, resize or replacement. Stale constants that no
   longer match the pixels are a defect even if the
   film still renders.
4. Exact affine remap. When a master is cropped and
   resized back to its canonical pixel size, MUST map
   each logical coordinate `x` by the exact transform
   below, then round only the final constant. Here
   `MW` and `MH` are the source master pixel width and
   height, `OW` and `OH` are the logical origin size,
   `(vx0, vy0)` is the crop origin in master pixels,
   and `(cw, ch)` is the crop size in master pixels:

   ```
   x_new = (x_old * (MW / OW) - vx0) * (OW / cw)
   y_new = (y_old * (MH / OH) - vy0) * (OH / ch)
   ```

   The master-pixel form is equivalent: map a master
   pixel `x` by `(x - vx0) * (MW_new / cw)`, then
   divide by `(MW_new / OW)` to return to logical units.
5. MUST re-verify the rendered LED glow and callout
   position after any remap, because a correct constant
   applied to the wrong master still misplaces both.
6. MUST NOT hand-tune a constant to make a screenshot
   look right while the master is wrong. Fix the master
   or the transform, then remeasure.
7. Screen rectangles MUST also be remapped by the same
   transform when their master is cropped. `DESK_SCR`
   and `MOB_SCR` are measured inside the bezel groove;
   a remap that preserves the box but moves the groove
   breaks the UI fit silently. Remeasure both.

---

## 9. Worked example: the `?v=29` mobile sky trim

This is the reference case for sections 5.1 and 8.
Operator instruction: "Trim out the sky" — too much sky
had made the mobile Act 1 box too small and insignificant,
against reference scenes where the box dominates.

Before the trim (pre-trim master, logical units):

- `mob_hw_box` (241.13, 1016.4, 511.41, 1124.61).
- Width 35.7%, height 8.0%, top 75.6%, bottom 83.6%.
- Clear sky above the towers down to about 37.7% of
  height. Box height 8.0% fails rule 5.1.2 outright.

The trim (master pixels, source master 1530x2720):

1. Crop origin `(vx0, vy0)` = (326.0, 960.0).
2. Crop width `cw` = 870.0, the exact centre glass pane
   spanning master x 326 to 1196, with clean glass
   edges and no half-sliced mullions.
3. Crop height `ch` = 870.0 * (2720 / 1530) = 1546.67.
4. The mug sits outside the crop and is excluded.
5. Resize the crop back to 1530x2720 with Lanczos
   resampling, restoring the canonical master size.

After the trim (remapped by the section 8 transform):

- `mob_hw_box` (140.77, 953.26, 616.09, 1143.56).
- `mob_hw_led` (188.57, 1085.35), inside the box.
- Width 62.87%, height 14.16%, centre 50.06%.
- Top 70.9%, bottom 85.1% of height.
- Desk back edge at about 76.9%; desk share 23.1%.
- Tallest tower: peak at master y about 1025 before
  the trim now sits at (1025 - 960) / 1546.67 * 2720,
  about 114 pixels, about 4.2% of frame height. Only
  a 4% sky strip remains above the tower peaks,
  against about 38% before.

Check against section 5.1: width 62.87% is inside 55%
to 80%; height 14.16% is inside 13% to 24%; centre
50.06% is inside 50% plus or minus 1%; top and bottom
are inside their bands; the skyline onset detected by
the checker is about 4.3% of height, inside the top
12% limit. The pre-trim master detects at about 25%,
and fails. Both values were measured, not estimated.

---

## 10. Provenance, labelling, offline and cost rules

1. Real photographs. MUST use only Creative Commons
   Attribution (CC BY) 2.0 or 4.0 material, with no
   ShareAlike (SA) and no NonCommercial (NC) condition,
   when a real photograph forms any part of a master.
   MUST carry full footer attribution and, where the
   compositor altered the photograph, a modification
   note. Lesson `?v=27`: the rejected plate was a real
   CC BY 2.0 photograph. Licence hygiene is a gate.
2. Artificial Intelligence (AI) generation. MUST label
   AI-generated plates honestly as visualisation in the
   pipeline record. MUST NOT describe an AI-generated
   skyline as a "real skyline" in image alternative
   text (`alt`), captions or structured data.
3. Offline counterpart. Every online generation step
   MUST be paired with a deterministic offline
   compositing and verification path: local masters,
   local builder constants, and the offline checker in
   section 11. The film must rebuild with no network.
4. Paid generation credit floor. Before any paid call,
   check the balance at `GET /api/v1/credits` on the
   Application Programming Interface (API). The
   provider pre-authorises about $0.98 or more per call
   on the current image model regardless of tier, so
   the balance MUST be at least $1.50 before calling.
   Lesson: a $0.6812 balance caused seven Hypertext
   Transfer Protocol (HTTP) 402 failures at $0 charge;
   a top-up to $10.6812 cleared the pre-authorisation.
5. Key hygiene. The API key MUST live outside the
   repository at `~/vunderland/keys/openrouter.txt`.
   MUST NOT print it, log it, commit it or paste it
   into any repository file. Refer to it by path only.
6. Cost logging. MUST log the per-call cost and the
   balance after each paid call in the pipeline record,
   so a failed pre-authorisation is diagnosable from
   the repository alone, without re-running paid calls.

---

## 11. Release and verification procedure

Follow these steps in order for any hero plate change.
Record the evidence in `docs/HERO_VIDEO_PIPELINE.md`
and `STATUS.md` in the same change. For a generation,
grading or scale change, also follow section 13 before
step 1.

1. Rebuild only the affected scene. Use the builder
   `--scene` option for that scene identifier, with
   `--mobile-only` or `--desktop-only` where only one
   form factor changed. MUST NOT regenerate every
   scene for a one-scene plate change.
   Full-rebuild parallelism. Before a full rebuild
   (`--scene all` or `--scene new`), check host
   resources (`nproc`, `free -h`, load average). The
   builder `--jobs` option defaults to 0 (auto): scene
   encodes then run concurrently (at most 2 workers)
   only when the host has at least 4 cores, load below
   75% of cores, and at least 6 GiB of RAM available;
   otherwise they run sequentially, and the decision
   is printed. `--jobs 1` forces sequential execution
   for debugging or bit-identical reruns.
   Single-scene builds are unaffected.
2. Sync constants. Remeasure and commit any constant
   change with the master change (section 8).
3. Bump cache versions. MUST increment the `?v=` query
   value on every `hero-office` Uniform Resource
   Locator (URL) in `index.html` and `js/app.js`, and
   MUST increment the `js/app.js?v=` script tag value
   in `index.html`, so no visitor or proxy serves the
   previous film. MUST likewise bump the
   `css/styles.css?v=` stylesheet value and the
   `js/app.js?v=` script value for any change to either
   file, even when no video or poster binary changed
   (section 5.3, rule 5).
4. Run the consistency checker:
   `python3 scripts/verify_hero_image_consistency.py`.
   It MUST pass before committing. It checks LED
   containment, box shares, screen aspect, exact master
   pixel sizes, the mobile Act 1 skyline onset, the
   Act 1-to-Act 2 scale-ratio gates (height 0.55 to
   1.40, width 0.65 to 1.50, LED inside, inside-frame
   bounds) for the four rescaled scenes in both form
   factors with `city-office` retaining its absolute
   hero gates, the mobile headline map sync in
   section 5.3, rule 5 with its wake-fade windows and
   critique presence markers, the Act 1 push-in sync in
   section 5.3, rule 14 (both breath maps, window,
   helper, pushing rule, per-scene bottom-anchor
   precondition and push-end gates), the canary bokeh
   configuration in section 5.3, rule 15, and the
   no-blur MAE gate in section 5.1, rule 15. Geometry
   gates read the builder
   constants on every run; file-based pixel gates run
   whenever the master is staged and print an `[INFO]`
   skip when it is not.
5. Run the site guards:
   `python3 scripts/verify_site.py` and
   `python3 scripts/verify_no_private_data.py`.
6. Probe the outputs with `ffprobe`: desktop MP4 MUST
   be 2560x1440 at or under 3.5 MB; mobile MP4 MUST be
   540x960 at or under 1.5 MB; duration 10.375 seconds
   for `city-office`, with the other scenes retaining
   their existing durations (desktop 9.833 seconds,
   `canary-wharf-night` desktop 10.125 seconds, mobile
   9.5 to 9.792 seconds), unchanged by any Act 1-only
   change.
7. Take live Chromium screenshots at 1920x930 and at
   390x664, capturing four moments in each form factor:
   `t=1.6 s` Act 1 callout cue; `t=3.81 s` whip-pan
   midpoint; `t=4.72 s` Act 2 monitor wake; and
   `t=10.2 s` final zoom. At every moment check:
   LED glow sits on the physical LED point; the
   callout sits above the lid of its box; the UI sits
   inside the rounded bezel groove; and horizontal
   overflow is 0 pixels. On mobile, also measure the
   section 5.3 gates: headline foot above the callout
   capital top at the push-in midpoint (`t=1.6 s`, with
   the `act1-pushing` class present and no transform
   transition), the headline rising monotonically with
   the box through the push, unchanged text top from
   the push hold into the Act 2 wake, and opacity 0 by
   the wake-fade end. On desktop, measure the same
   tracking and hold gates through Act 1 (rule 14).
8. Inspect the plates at 100% magnification along all
   edges and in the Act 1 appliance zone (section 7,
   rule 7). Record the inspection outcome.
9. Commit the master, constants, rulebook updates and
   evidence together. A helper that passes locally but
   was never recorded does not count as verification.

---

## 12. Failure register (summary)

1. `?v=26` — horizon and desk VP divorced, plate tilted
   9.88 degrees. Gate: section 7, rule 1.
2. `?v=27` — real photograph, towers tiny over distant
   sprawl, licence and coherence defects. Gates:
   section 7, rules 8 and 9; section 10, rule 1.
3. `?v=28` draft — mirror-fill and cross-plate patches
   left seams and duplicated shapes. Gate: section 7,
   rules 6 and 7.
4. `?v=28` mobile Act 1 — excess sky shrank the box to
   8.0% of height. Gate: section 5.1, rules 2, 5 and 6;
   fixed by the section 9 trim in `?v=29`.
5. Paid generation — $0.6812 balance blocked every
   call at HTTP 402. Gate: section 10, rules 4 to 6.

---

## 13. Image generation, grading and scale rules

This section governs how hero imagery is sourced, generated,
graded and scaled. It supplements sections 3 to 12 and does not
replace their numeric gates: where a number lives in an owning
section, this section cross-refers to that section instead of
repeating the number.

### 13.1 Source, licence and honesty

1. Real photographs MUST be used only under Creative Commons
   Attribution (CC BY) 2.0 or 4.0 (section 10, rule 1), and
   MUST NOT carry a ShareAlike (SA), NonCommercial (NC) or
   NoDerivatives (ND) condition. Before any real photograph
   is used, the exact licence fields MUST be recorded from the
   source metadata: author, title, licence version and variant,
   and source Uniform Resource Locator (URL). The footer MUST
   carry author, title and source URL attribution, plus a
   modification note stating what was changed, because Creative
   Commons Attribution requires indicating changes.
2. Artificial Intelligence (AI)-generated scenes MUST be
   disclosed in the footer as visualisations, covering every
   generated scene and not only the city skyline (section 5.3,
   rule 12). A generated scene MUST NOT be described as real,
   or as a real skyline, view or place, in alternative text,
   captions, headlines or structured data (section 10, rule 2).
3. Identifiable landmarks in generated imagery MUST be
   geographically plausible from one viewpoint, or MUST be
   deliberately abstract or defocused. A compressed, impossible
   panorama MUST NOT be presented as a real office view: lesson
   `?v=28`, where that presentation failed the brand-trust rule.
4. AI generation MUST NOT be applied over a real photograph
   while the result is claimed to be untouched, unaltered or
   not regenerated. Any such regeneration or compositing MUST
   be recorded honestly in the pipeline item, with the footer
   modification note updated where section 10, rule 1 applies.

### 13.2 Generation workflow and cost hygiene

1. Online generation, for example Nano Banana via OpenRouter,
   MUST always be paired in the same change with a deterministic
   offline compositing and grading counterpart, so the film can
   rebuild with no network (section 10, rule 3). An online-only
   master with no offline path MUST NOT be shipped.
2. The credit balance MUST be checked before every paid call,
   and MUST be at least $1.50 before an image call, because the
   provider pre-authorises about $0.98 or more regardless of
   tier or reference size (section 10, rule 4). Lesson: a
   $0.6812 balance produced seven $0 Hypertext Transfer Protocol
   (HTTP) 402 attempts. On any HTTP 402 or balance error, work
   MUST stop and MUST NOT resume paid calls until the floor is
   met again. The per-call cost and the balance after each call
   MUST be logged in the pipeline item (section 10, rule 6).
   The key MUST live outside the repository and MUST NOT be
   printed, logged, committed or pasted into any repository
   file; refer to it by path only (section 10, rule 5).
3. Reference images MUST be resized before upload: desktop
   references to at most 1536 pixels wide, and portrait
   references to at most 864 pixels wide. Prompts MUST state
   the native resolution and aspect ratio explicitly.
4. Compositing MUST prefer pure, unobstructed background
   plates over patching object boxes out of finished plates.
   Mirror-fill and clone-stamp object removal are prohibited
   (section 7, rule 6; section 5.1, rule 12):
   lesson `?v=28`, where patching left seams and duplicated
   shapes behind the Act 1 appliance.
5. Every new or replaced master MUST be backed up before the
   change, into a directory named
   `upscaled_4x_bak_<version>_pre_<change>/` in the master
   assets location. A master MUST NOT be overwritten with no
   backup of the prior version.

### 13.3 Native resolution preservation

1. Grading and compositing MUST start from the highest
   resolution source plate available, for example a 5440x3060
   pure skyline plate. Any resize MUST use Lanczos resampling.
   A low-resolution generation MUST NOT be upscaled and then
   claimed to carry native detail. Masters MUST be kept at
   their established sizes: desktop 5440x3060, or 5376x3024
   where a scene master was established at that size, and
   mobile 1530x2720 (section 2, rule 5, for the exact gates).
2. The gentle-blur limit in section 7, rule 5 MUST still be
   respected after any grade, and the highlight gate in
   section 7, rule 4 MUST still pass after grading: the
   98th-percentile (p98) luminance gate remains binding, and a
   grade MUST NOT be accepted by waiving it.

### 13.4 Colour and light coherence

1. The background MUST be graded to the foreground warmth and
   saturation, measured on mask-0 glass pixels by
   Hue-Saturation-Value (HSV) saturation and mean
   Red-Green-Blue (RGB) channel ordering. A bleached or
   colourless background fails this section even if its
   geometry passes: lesson `?v=31`, where the skyline read as
   bleached against a warm, vibrant foreground.
2. Zoned treatment is allowed and expected: the sky zone and
   the rooftops zone MAY take different saturation and
   exposure, provided the join blends smoothly across the
   horizon with no visible band or step.
3. Tower and sky separation is binding. A saturated sky MUST
   NOT converge to the tower-glass colour: lesson `?v=31`,
   where the first grade failed the skyline-onset gate at
   23.48% for exactly this reason and was corrected zonally.
   Measured separation and the checker skyline-onset gate in
   section 7, rule 4 and section 5.1, rule 6 govern, and MUST
   be remeasured after any saturation increase.
4. Every grade MUST be documented in the pipeline item for the
   change and in the rulebook section that owns the scene,
   with every constant recorded: saturation factors, warm
   balance, contrast, highlight-shoulder knee and slope,
   exposure-ladder outcome, veil, and unsharp-mask and blur
   settings. An exposure ladder MAY deepen below its planned
   floor to meet the p98 gate, but the deviation MUST be
   recorded, with the planned and final values stated.
5. Before-and-after sheets are mandatory evidence for any
   grade change: the full frame and a 100% crop MUST both be
   produced, and their location MUST be recorded in the
   pipeline item.

### 13.5 Scale coherence between Act 1 and Act 2

1. Appliance apparent size MUST be measured against its scale
   anchors in both acts, and the measurements MUST be recorded
   in the pipeline item. The anchor set is the mug where a mug
   is present (the city-office scenes), and lamp, chair, vase,
   notebook and window mullions elsewhere. An unexplained 2x
   to 5x device shrink across the whip-pan is a defect to fix,
   not a styling choice: the relative scale MUST NOT change
   between acts without a recorded reason.
2. The establishing framing, at frame 0 and in the poster,
   MUST carry the correct relative scale. Emphasis MUST come
   from the slow, box-centred per-scene push-in of rule
   14 (1.15x only at the initial breath of 0.1304),
   rather than from
   an overscaled static hero. All scale gates are measured at
   scale 1.0, at frame 0. Edge scale cues, such as the mug or
   lamp, MUST NOT be sliced by a crop or by the push-in.
3. Any master rescale MUST anchor at the box centre-x and the
   bottom contact point, MUST rebuild the contact shadow and
   reflection for that scene light, and MUST remap the box and
   Light-Emitting Diode (LED) constants (`hw_box`, `hw_led`,
   `mob_hw_box` and `mob_hw_led`), together with the JavaScript
   headline maps, in the same commit (section 8). The rescaled
   plate MUST then pass 100% inspection of the appliance zone,
   with no seams, ghosts or duplicated shapes (section 7,
   rules 6 and 7).
4. For the four rescaled scenes, the governing scale
   measurement is the Act 1-to-Act 2 share ratio in
   section 3, rule 11 (desktop) and section 5.1, rule 16
   (mobile). A rescaled Act 1 box MUST sit where its
   Act 2 counterpart sits, on the right of the desk;
   no centre-near-50% expectation applies. `city-office`
   is exempt and keeps its absolute hero gates.

### 13.6 Constant sync and verification

1. Builder constants, JavaScript maps
   (`ACT1_MOBILE_BOX_TOP_MP4`, `ACT1_DESKTOP_BOX_TOP_MP4`, the
   callout offsets, and the wake and push-in timings) and
   checker expectations are one system. A change to any one of
   them without the others is incomplete work: all affected
   constants, maps and checker expectations MUST be updated
   together in the same change (section 8; section 5.3,
   rule 5; section 11, rule 4).
2. Release evidence MUST follow section 11 and, for any
   generation or grading change, MUST also include: the
   before-and-after sheets from section 13.4, rule 5;
   saturation, p98 and tower-sky separation measurements on
   mask-0 glass pixels; the `ffprobe` size and duration gates
   for the finished MPEG-4 Part 14 (MP4) files (section 11,
   rule 6); and browser frames at the Act 1 start, at the
   push-in end where a push-in applies, at the wake, and at
   the final zoom.
