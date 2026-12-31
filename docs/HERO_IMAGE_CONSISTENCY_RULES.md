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

1. Each scene follows Two-Shot Architectural Cinema at 24
   frames per second (fps).
2. Act 1 is a hardware hero plate with a boxless callout
   reading `LOCAL AI · OFFLINE`, the Artificial
   Intelligence (AI) offline label, anchored to the
   hardware box and LED constants for that plate.
3. An eight-frame whip-pan at frames 88 to 95 moves to the
   workstation room.
4. Act 2 wakes the monitor at frames 96 to 113, then zooms
   to the 60% sweet spot at frames 114 to 149.
5. The User Interface (UI) sequence runs to 10.375 seconds.
6. Final outputs are desktop MPEG-4 Part 14 (MP4) at
   2560x1440, limited to 3.5 megabytes (MB), and mobile MP4
   at 540x960, limited to 1.5 MB.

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

1. Desktop Act 1 hardware hero: `hw_base` per scene, with
   `hw_box`, `hw_led` and `orig_hw_size` (1344.0, 756.0).
2. Desktop Act 2 workstation room: for `city-office`,
   `DESK_BASE_NAME` is `city_office_desktop_4x.png`, with
   `DESK_SCR`, `DESK_BOX`, `DESK_LED`, `ORIG_DESK_W` and
   `ORIG_DESK_H`. Other scenes use the `desk_*` constants
   in their scene configuration in `scripts/hero_scenes.py`.
3. Mobile Act 1 hardware hero: section 5 splits this role
   into a native portrait plate and a band-derived crop.
4. Mobile Act 2 workstation room: for `city-office`,
   `MOB_BASE_NAME` is `city_office_mobile_4x.png`, with
   `MOB_SCR`, `MOB_BOX`, `MOB_LED`, `ORIG_MOB_W` and
   `ORIG_MOB_H`. Other scenes use `mob_*` scene constants.
5. Master pixel sizes are exact. Desktop masters are
   5440x3060 Portable Network Graphics (PNG) files. Mobile
   masters are 1530x2720 PNG files. The checker verifies
   the four `city-office` masters by name and pixel size.
6. Logical coordinates are builder units, not master
   pixels. Desktop logical space is 1344x756; mobile
   logical space is 756x1344. Never mix the two spaces.

---

## 3. Desktop Act 1 hardware hero plate

Applies to every scene `hw_base` master.

1. MUST centre `hw_box` horizontally at 50% plus or minus
   1.5% of `orig_hw_size` width. Measured reference across
   the five installed scenes: centre 49.9% to 50.5%.
2. MUST keep box width at least 14% of frame width and box
   height at least 14% of frame height. Measured
   reference: width 15.0% to 37.6%, height 15.3% to 38.5%.
3. SHOULD keep the box bottom in the measured band of
   83.1% to 87.3% of frame height unless the scene design
   records a reason in the pipeline document.
4. MUST keep `hw_led` strictly inside `hw_box`, and both
   inside the logical bounds 0 to 1344 by 0 to 756 (or the
   scene `orig_hw_size` where a scene ever differs).
5. MUST anchor the boxless `LOCAL AI · OFFLINE` callout to
   `hw_box` and `hw_led`, so the callout sits above the
   lid of the physical box it names.
6. MUST present one sculptural hero object: the box is
   the subject, near centre frame, with no competing
   workstation, monitor or second appliance in frame.
7. MUST render the LED glow on the physical LED point at
   build time. If the glow misses the box, the plate or
   the constants are wrong; fix the cause, not the glow.
8. MUST NOT letterbox, pillarbox or blur-band this plate.
   The desktop hero fills a 1344x756 logical frame.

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
   signature) while meeting the cross-scene gates:
   centre 50% plus or minus 1.5%, bottom 78% to 89%,
   height at least 14%, width at least 14%.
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

Mobile Act 1 has two forms. Only `city-office` uses the
native portrait form. The other four scenes use the
band-derived form cropped from the desktop hero plate.

### 5.1 Native portrait plate (`mob_hw_base`)

Applies only where a scene sets `mob_hw_base`. At the
time of writing that is `city-office` alone, with master
`city_office_hw_mob_4x.png` (1530x2720), constants
`mob_hw_box` and `mob_hw_led`, and `orig_mob_hw_size`
(756.0, 1344.0). When `mob_hw_base` is present, the
builder must not use `mob_hw_x` for that scene.

All shares below are fractions of the logical frame
(756 wide by 1344 high), expressed as percentages.

1. MUST keep box width between 55% and 80% of width.
2. MUST keep box height between 13% and 24% of height.
3. MUST centre the box horizontally at 50% plus or minus
   1% of width.
4. MUST keep the box top between 60% and 74% of height.
5. MUST keep the box bottom between 78% and 88% of
   height.
6. MUST keep `mob_hw_led` strictly inside `mob_hw_box`.
7. MUST trim excess sky. The tallest tower top inside
   the centre glass pane must sit at or above 12% of
   frame height measured from the top; that is, within
   the top 12% strip. Blank sky above the skyline is a
   defect because it shrinks the box into insignificance.
8. MUST keep the bottom desk share between 20% and 32%
   of height, so the desk anchors the portrait frame.
9. MUST crop on clean glass edges. No half-sliced
   mullion may touch either side edge of the frame.
10. MUST exclude peripheral props from the crop. A mug
    or other side prop outside the centre pane must not
    appear, sliced or whole, in the trimmed master.
11. MUST remap constants by the exact affine transform
    in section 8 when cropping. Estimated or eyeballed
    constants are a defect.
12. MUST verify the rendered result: LED glow on the
    physical LED and callout above the lid, checked in
    a live screenshot under section 10.
13. MUST NOT use mirror-fill, cross-plate patching or a
    rectangle pasted from another plate to remove any
    object from the master. See section 7, rule 6.

City-office measured values after the `?v=29` trim:

- `mob_hw_box` (140.77, 953.26, 616.09, 1143.56).
- `mob_hw_led` (188.57, 1085.35), inside `mob_hw_box`.
- Box width 62.83%, height 14.15%, centre 50.04%.
- Box top 70.9%, bottom 85.1% of height.
- Tallest tower top at about 4.2% of height.
- Desk back edge at about 76.9%; desk share 23.1%.

### 5.2 Band-derived mobile Act 1 (`mob_hw_x`)

Applies to `canary-wharf-night`, `hampstead-garden`,
`mayfair-evening` and `harley-street-clinic`, which set
no `mob_hw_base`. The builder crops a vertical slice
`mob_hw_x` from the desktop hero image, scales it to
the mobile width, and feathers the top and bottom over
a blurred room backdrop.

1. MUST deliver a rendered box height of at least 14%
   of mobile frame height. The band height is chosen
   to make the cropped box dominate the portrait, as
   in the installed reference scenes (about 15% to 22%).
2. MUST keep the slice centred on the box. The slice
   edges must fall in clean scenery, never through the
   box, the LED, or a mullion that will show a seam.
3. MUST feather the blend. No hard horizontal band seam,
   step in brightness, or doubled edge may be visible
   where the slice meets the blurred backdrop.
4. MUST keep the callout anchored to the mapped LED
   position of the cropped box, not to the desktop
   position. A callout floating off the lid is a fail.
5. Installed slice values for reference: canary-wharf
   (392, 952); hampstead (412, 934); mayfair (300, 1058);
   harley-street (431, 911), in desktop logical units.
6. MUST NOT widen the slice to include side props that
   the desktop hero shows at its edges. Scenery filling
   the glass, with little blank sky, is the target feel.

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
5. Gentle blur only. Any depth blur applied to a hero
   plate MUST NOT exceed 1.2 pixels at logical scale.
   Heavy blur hides geometry errors and is a defect.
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
- Width 62.83%, height 14.15%, centre 50.04%.
- Top 70.9%, bottom 85.1% of height.
- Desk back edge at about 76.9%; desk share 23.1%.
- Tallest tower: peak at master y about 1025 before
  the trim now sits at (1025 - 960) / 1546.67 * 2720,
  about 114 pixels, about 4.2% of frame height. Only
  a 4% sky strip remains above the tower peaks,
  against about 38% before.

Check against section 5.1: width 62.83% is inside 55%
to 80%; height 14.15% is inside 13% to 24%; centre
50.04% is inside 50% plus or minus 1%; top and bottom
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
and `STATUS.md` in the same change.

1. Rebuild only the affected scene. Use the builder
   `--scene` option for that scene identifier, with
   `--mobile-only` or `--desktop-only` where only one
   form factor changed. MUST NOT regenerate every
   scene for a one-scene plate change.
2. Sync constants. Remeasure and commit any constant
   change with the master change (section 8).
3. Bump cache versions. MUST increment the `?v=` query
   value on every `hero-office` Uniform Resource
   Locator (URL) in `index.html` and `js/app.js`, and
   MUST increment the `js/app.js?v=` script tag value
   in `index.html`, so no visitor or proxy serves the
   previous film.
4. Run the consistency checker:
   `python3 scripts/verify_hero_image_consistency.py`.
   It MUST pass before committing. It checks LED
   containment, box shares, screen aspect, exact master
   pixel sizes and the mobile Act 1 skyline onset.
5. Run the site guards:
   `python3 scripts/verify_site.py` and
   `python3 scripts/verify_no_private_data.py`.
6. Probe the outputs with `ffprobe`: desktop MP4 MUST
   be 2560x1440 at or under 3.5 MB; mobile MP4 MUST be
   540x960 at or under 1.5 MB; duration 10.375 seconds.
7. Take live Chromium screenshots at 1920x930 and at
   390x664, capturing four moments in each form factor:
   `t=1.6 s` Act 1 callout cue; `t=3.81 s` whip-pan
   midpoint; `t=4.72 s` Act 2 monitor wake; and
   `t=10.2 s` final zoom. At every moment check:
   LED glow sits on the physical LED point; the
   callout sits above the lid of its box; the UI sits
   inside the rounded bezel groove; and horizontal
   overflow is 0 pixels.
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
   8.0% of height. Gate: section 5.1, rules 2 and 7;
   fixed by the section 9 trim in `?v=29`.
5. Paid generation — $0.6812 balance blocked every
   call at HTTP 402. Gate: section 10, rules 4 to 6.
