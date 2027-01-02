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
   hardware box and LED constants for that plate. The
   camera pushes in slowly, box-centred, from
   magnification 1.00 to 1.15 over frames 0 to 68
   (section 5.3, rule 14), then holds through the
   baked callout fade and the whip-pan.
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
5. Master pixel sizes are exact. Desktop masters are
   5440x3060 Portable Network Graphics (PNG) files. Mobile
   masters are 1530x2720 PNG files. The checker verifies
   the four `city-office` masters by name and pixel size,
   and verifies each other scene native mobile Act 1
   master at 1530x2720 whenever that file is present; in
   a custom staging directory where it is absent, the
   checker prints an `[INFO]` skip instead (section 11).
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

### 3.1 Act 2 workstation desk keyboard and mouse rule (all scenes)

Operator rule (1 January 2027, verbatim: *"in act two there is no
keyboard / mouse in front of the screen... This should be a rule
across the board"*):

1. Every Two-Shot Act 2 room master — desktop `desk_base` and
   mobile `mob_base` — MUST contain a compact keyboard and a mouse
   resting on the desk directly IN FRONT of the monitor (in front
   of its stand base, between the monitor and the viewer).
2. The keyboard and mouse MUST sit cleanly on the desk surface
   (never floating, never overlapping the monitor stand base or
   covering the screen rectangle `desk_scr` / `mob_scr`) and MUST
   NOT overlap or collide with the workstation appliance
   (`desk_box` / `mob_box`).
3. Keyboard key detail must read as a real low-profile keyboard
   (dark matte keys on the warm desk, subtle key rows at normal
   viewing size — not a blank rectangle), and the mouse must read
   as a small contoured wireless mouse beside the keyboard
   (typically to its right for a right-handed setup), with a
   natural small contact shadow on the desk.
4. Enforced in `scripts/verify_hero_image_consistency.py`
   (`check_act2_keyboard_and_mouse_rule`): checks the cross-scene
   config declarations and (on installed masters when staged)
   verifies that declared keyboard ROI regions are measurably
   darker / higher local-contrast than pure walnut wood reference
   ROIs, so a keyboard-free desk cannot be installed silently.
6. MUST present one sculptural hero object: the box is
   the subject, near centre frame, with no competing
   workstation, monitor or second appliance in frame.
7. MUST render the LED glow on the physical LED point at
   build time. If the glow misses the box, the plate or
   the constants are wrong; fix the cause, not the glow.
8. MUST NOT letterbox, pillarbox or blur-band this plate.
   The desktop hero fills a 1344x756 logical frame.
9. MUST bring the Act 1 overlay headline into the
   centre view grouped just above the baked-in
   callout of this plate (section 5.3), rather than
   pinning it at the top of the frame far above the
   box at the bottom.
10. MUST push in on this plate during Act 1 exactly as
    section 5.3, rule 14 defines: box-centred crop,
    magnification 1.00 to 1.15 over frames 0 to 68,
    holding at full magnification before the whip-pan.
    Hero gates in this section are measured at frame 0,
    where the scale factor is 1.0, so they are unchanged
    by the push-in.
11. MUST match the appliance orientation recorded for the
    plate in `docs/HERO_PLATE_SPECIFICATIONS.md`. For
    `canary-wharf-night` Act 1 desktop (31 December 2026)
    the presentation is mainly front-facing with a slight
    three-quarter turn (front face about two-thirds of the
    visible width, top face and one side face visible);
    a corner-on diamond presentation, with a vertical
    corner edge pointing directly at the camera, is a
    defect for that plate. Orientation has no numeric
    checker gate; it is inspected at 100% magnification
    under section 7, rule 7, against the specification
    comparator for the scene.
12. MUST present the glazing as reflective glass, as in
    the installed plates: floor-to-ceiling glass carrying
    subdued reflections of the interior ceiling, coffers
    and cove lighting in the upper panes. Matte, flat,
    uniformly tinted panes with no reflection read as
    computer-graphics and FAIL section 13.7, rule 2. The
    ceiling soffit, where visible, MUST stay dark; a
    bright white or cream border or band along the top
    edge of the frame is a defect (operator, 31 December
    2026: "there should not be a white border along the
    top"). Only thin, localised cove light lines at the
    ceiling edges beside the glass are permitted.
13. MUST preserve the hero pose quantified in the plate
    specification. Where a slight three-quarter turn is
    specified, the front face MUST dominate (about
    60% to 70% of the visible width) with the top face
    and one side face (about 30% to 40%) clearly visible.
    A dead front-on presentation with no readable side
    face is a defect, as is the corner-on presentation
    in rule 11. Lesson (31 December 2026): from-scratch
    trials repeatedly lost the angled hero pose while
    obeying the remaining rules; pose MUST be verified
    on the 100% appliance-zone crop, not asserted from
    the prompt.
14. Canary Wharf backdrop viewpoint, water and night rules
    (`canary-wharf-night` desktop Act 1, operator
    instructions 1 January 2027 — binding over older
    wide-water or river-view descriptions in §13.7 rule 3):
    - Night-time image MUST show a deep night scene: clean
      dark navy to black-blue night sky (never daylight,
      sunset, grey murk or heavy fog), tower windows lit as
      discrete crisp points and rows rolled off below
      blown-out white with no starburst, sparkle or bloom.
    - Viewpoint MUST read as standing INSIDE an office within
      Canary Wharf itself, with a close, panoramic view of
      the Canary Wharf skyline (led by One Canada Square's
      lit pyramidal crown and its neighbouring estate towers
      close and large in the panes — never tiny distant
      specks across the Thames).
    - Water in the view MUST be minimal: a narrow dock gap
      or thin dark water strip at most, occupying a small
      share near the desk line. A wide river expanse filling
      the lower third or half of the backdrop is a defect.
    - One Canada Square's pyramid MUST stand whole inside a
      glass pane (never bisected down its middle by a
      mullion, §7 rule 11) and identifiable towers must be
      geographically plausible from one real Canary Wharf
      viewpoint (§13.1 rule 3).
    - Natural window occupancy (operator, 1 January 2027):
      NO foreground or midground building in view may have all
      (or nearly all) of its lights turned off or read as a
      flat black block. Buildings directly behind and above
      the cuboid MUST show realistic night office occupancy
      (a believable mix of softly lit windows — varied warm
      and neutral office tones, discrete points rolled off
      below blown-out white — and unlit windows, with
      architectural bay depth and a non-uniform roofline).
      Deliberately blacking out a foreground building to pass
      raw `text_zone` gates is a defect. Overlay legibility is
      verified on RENDERED Act 1 frames using the builder's
      own local bokeh and scrim (`cue_blur`, `cue_scrim`) and
      the CSS headline pill at `t=1.5 s` (and on live desktop
      1920x930 / mobile 390x664 screenshots per section 11),
      never by forcing a black text band in the architecture.
      Where rendered legibility passes, raw `text_zone`
      edge-density from `hero_gates.py` is reported
      informationally alongside the measured luminance p95,
      never hidden.
    - Desk depth — box must sit ON the desk, never on the
      window sill (operator, 1 January 2027: the cuboid
      looked "too far back at the edge of the desk").
      Shipped Act 1 (`?v=18`) places the walnut desk back
      edge at about 73% of frame height with `hw_box` bottom
      contact near 86–87%, giving roughly 13–14 percentage
      points of visible walnut desk behind and beneath the
      box. Replacement plates MUST place the desk back edge
      between 70% and 76% of frame height so the cuboid has
      at least 10 percentage points of desk surface behind
      its base contact (bottom contact minus desk back edge
      >= 10% of frame height). A desk back edge at or below
      79% that squeezes the box onto the window sill line is
      a defect. Desk back edge and box contact must also
      align coherently with Act 2's desk VP within section
      7 rule 1 once the paired Act 2 room is built.
    - Foreground building brightness parity (operator,
      1 January 2027: "the building at the front is still
      much darker than the other buildings which is
      distracting"): the midground building directly behind
      the cuboid MUST match the surrounding office buildings
      in overall brightness and window-lit character. Code
      gate (`hero_gates.py` `facade_parity`): its declared
      facade ROI mean luminance MUST fall within 0.70 to
      1.35 times the mean luminance of flanking facade ROIs
      at comparable height, and its fraction of lit window
      pixels (luminance >= 80) MUST be at least half and at
      most 1.6 times the flanking lit-pixel fraction. Never
      darken this building for overlay legibility — use
      builder `cue_blur`/`cue_scrim` and the CSS pill, verified
      on rendered frames.
    - Shadow integrity — no spliced or torn shadows (operator,
      1 January 2027: "the shadowing underneath the box shows
      tears and it doesn't look like it's actually on the
      desk"): the cuboid's contact shadow, ambient occlusion
      and wood reflection MUST be rendered together with the
      cuboid by the model in one coherent mask pass on a
      clean background (never borrowed from a different
      render or spliced into a separate shadow band), with a
      wide smooth feather on clean surrounding wood well
      outside the penumbra. Torn, stepped, ragged or banded
      shadow artefacts under the base are a hard rejection,
      verified at 100% and 2x magnification on the appliance
      crop and by all critic subagents.
    - Night artificial lighting on the cuboid — NO studio daylight
      look (operator, 1 January 2027, rejecting V8: "the lighting
      is totally wrong as it appears to be daylight lighting in
      the box when in fact it's artificiaal light with a nighttime
      backdrop"): the cuboid MUST be lit by the room's artificial
      interior light and night window light, never bright neutral
      studio daylight. The front face sits in warm low-key shadow
      (no pale evenly-lit front panel), the lid top shows only
      subdued warm interior sheen (not a bright neutral-grey
      daylight slab), and warm directional light pools and faint
      cool night-window rim light tie the object into the same
      exposure as the room (section 7, rule 9). Operator
      rejection overrides critic ACCEPTs: critic briefs MUST
      include lighting temperature and night-scene coherence as
      an explicit pass/fail criterion.
    - Correct Google multi-turn method for relighting and iteration
      (operator prompt "Note are we using the google api features
      to iterate correctly?", 1 January 2027): iterative hero
      work MUST use stateful `converse` turns chained by
      `previous_interaction_id` on Google direct (`store: true`,
      resending `response_format` and `generation_config` every
      turn, branching only from APPROVED checkpoint
      `interaction_id`s). For lighting, shadow and integration
      problems use SOFT-MASK semantic relighting (`thinking_level:
      "medium"`, explicit lighting instructions or visual markup)
      per Google's editing guide — never paste studio-lit RGBA
      cutouts with synthetic Python shadows as a substitute for
      the model lighting the object in the scene. Hard binary
      masks are for tight local object changes where surrounding
      lighting is meant to stay fixed. Any deterministic local
      Python transform must be followed by full-scene relighting
      or mask-locked harmonisation with verified non-regression.
    - Act 1 hero box scale benchmark (operator, 1 January 2027:
      "The box is too small on the desk in the wide shot... look
      at the other boxes (not the st pauls one) as I find that
      they have good sizes / consistency already"): benchmark
      against the non-St Paul's scenes' installed frame-0 boxes
      (`canary-wharf-night` current shipped 25.3% width x 26.5%
      height, `hampstead-garden` 25.9% x 17.7%, `mayfair-evening`
      37.7% x 28.6%; `harley-street-clinic` is a tall tower at
      15.0% x 38.5%). Act 1 is a hero close-up: Canary Wharf's
      replacement hero box at frame 0 MUST carry comparable
      presence (target ~23–26% width with true uniform aspect
      and height >=14–18% — never the small 14–15% width scale).
      All gates measured at frame 0 (scale 1.0); emphasis from
      the 1.15x push-in, not by shrinking the hero appliance.
    - LED position off to one side (operator, 1 January 2027:
      "Also the led should be off to the side like a real
      computer make this a rule"): the tiny amber LED pin-light
      MUST sit off to one side on the cuboid's front face
      (like a real computer's power LED near a corner, never
      centred horizontally on the front face). On Canary Wharf
      Act 1 desktop the target is on the right side of the
      front face (between 70% and 97% of the distance from
      front-face left edge to the front-side arris — corner
      status LEDs like Apple Mac Studio's sit right near the
      edge, while never spilling onto the side face). Code
      gate `led_front_offset` in `hero_gates.py` measures
      LED x relative to the FRONT FACE span (left outer edge
      to front-side arris — not the full bounding box that
      includes the side face) and rejects centre-band LED
      placements (0.32 to 0.68 of front-face width). `hw_led`
      MUST be remeasured to the actual physical LED pixel on
      the master so the builder's pinpoint glow lands on it.
    - Single brief LED pulse in Act 1 AND Act 2 (operator,
      1 January 2027: "Also for the led glow. Have a single
      brief led pulse on both the act 1 and act 2 images to
      draw the users eye"):
      - In `canary-wharf-night` (desktop and mobile Two-Shot
        scenes), the LED glow in Act 1 MUST make exactly ONE
        brief pulse — a single smooth rise and settle curve
        (no repeating sine waves, no double-swell, no pulsing
        loop) using the `pinpoint` profile, then settle to a
        calm steady dim glow. Use `_opening_glow` with
        `style="single_brief"` on Act 1 frames 0..83: peak
        once around frames 14–30 (0.6–1.25 s; frame 22) and
        settle to a steady low baseline (0.12) by frame 58
        so the pulse visibly draws the eye once and the
        callout and push-in remain calm.
      - Act 2 MUST ALSO render a single brief LED pulse on the
        workstation appliance's physical LED (`desk_led` inside
        `desk_box` on desktop, `mob_led` inside `mob_box` on
        mobile) during the Act 2 wake (once screen wake begins
        and runs across the wake/zoom window — one smooth
        pulse peak, settling to a low steady glow, never
        repeating, and never drawn via `_apply_device_cue` or
        `zoom < 0.45` cutoff that suppresses Act 2 glow).
      - Scope: applied to `canary-wharf-night` via `hw_cfg`
        flags (`led_pulse_style: "single_brief"`); other scenes
        retain their existing curves unchanged until the
        operator asks for cross-scene rollout. Verified by
        `scripts/verify_hero_image_consistency.py` presence
        and curve checks plus live rendered browser frames.
    - Glass reflections restrained (operator, 1 January 2027):
      ceiling and coffer reflections in the upper glass panes
      must be faint and subtle ("the reflections of the ceiling
      ... are a bit too heavy handed... making the reflection
      fainter would be less distracting") — soft low-contrast
      ghosts rather than bold bright diagonal beams or
      stencil-like bars. Glass must still read as reflective
      glass (section 3 rule 12, never flat matte computer-
      graphics panes). Inspect upper glass band (top 30% of
      frame) before/after and at 100%.
    - LED glow subtlety (operator, 1 January 2027: "the glow
      on the device is far too bright"). LED glow MUST be
      rendered on the physical LED point (section 3 rule 7)
      as a small, understated pinpoint indicator: tight
      amber core with a faint short-range local aura and no
      large whole-box orange backlight halo, no bright
      orange flood pool on the desk beneath the box, and no
      large overlapping bloom orb (which made the tiny
      pin-light look like a headlamp). Enforced in the
      builder via per-scene `led_glow_style` (`"pinpoint"`
      for `canary-wharf-night` desktop Act 1). Verified on
      rendered `t=1.5 s` frames.
    - Photorealism route: real night-time photographs of the
      Canary Wharf skyline taken from within Canary Wharf
      MUST be consulted and supplied as visual inspiration /
      viewpoint reference inputs to Nano Banana 3 generation
      (never used as a composite photograph, and recorded as
      inspiration sources in `session.json` and pipeline
      item). Result MUST read at 100% as a real photograph
      (§13.7 rule 2), labelled as an AI visualisation in
      footer and alternative text (§10.2, §5.3 rule 12).

City-office reference values (logical units, updated 1 January 2027
for head-on elevated lid view; mobile `mob_hw_box` unchanged):

- `hw_box` (435.07, 510.92, 908.19, 644.33).
- `hw_led` (482.26, 588.0), inside `hw_box`.

### 3.1 Cross-scene desktop benchmark and allowed signatures

Re-measured 2 January 2027 directly from the live builder
`TWO_SHOT_SCENES` `hw_box` / `orig_hw_size` values of the
installed Act 1 desktop masters (all five `hw_box` sets are
in 1344×756 logical coordinates, which matches the frame-0
box extents on the encoded MP4s):

| Scene | Box width | Box height | Centre x | Top | Bottom | Live desktop / mobile `?v=` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `city-office` | 35.20% | 17.65% | 49.97% | 67.58% | 85.23% | `?v=38` / `?v=50` |
| `canary-wharf-night` | 23.51% | 19.94% | 49.89% | 67.92% | 87.86% | `?v=37` / `?v=54` |
| `hampstead-garden` | 24.54% | 20.98% | 49.96% | 64.28% | 85.26% | `?v=47` / `?v=55` |
| `mayfair-evening` | 31.77% | 25.93% | 50.35% | 57.24% | 83.17% | `?v=36` / `?v=46` |
| `harley-street-clinic` | 15.09% | 41.99% | 49.95% | 43.10% | 85.10% | `?v=44` / `?v=49` |

Earlier 31 December 2026 measurements (`30.5%`, `19.9%`,
`22.5%`, `37.6%`, `15.0%` widths) were superseded by the
per-scene hero-plate revisions of 1–2 January 2027 and must
never be quoted as current values (AGENTS.local.md policy 8).
Per-scene full briefs live in `docs/HERO_PLATE_SPECIFICATIONS.md`.

1. `city-office` detail: bottom 85.23%, centre 49.97%.
   Its prominence is already consistent with the other
   low-profile hardware scenes: `hampstead-garden` has
   the same 15.3% height at a narrower width.
   - `city-office` Act 1 DESKTOP angle rule (operator,
     1 January 2027: *"The desktop act 1 device doesn't
     the correct angle to show the top lid of the device.
     Mobile is fine. It's just the desktop image. Note
     that like the head on front for this device I just
     want to see some of the top of the device"*):
     the desktop Act 1 master MUST present a **head-on
     front** pose (front face square to the camera — do
     NOT rotate into a three-quarter side view) with the
     camera slightly elevated so **a clearly visible
     band of the top lid surface** shows above the front
     bevel (target ~10–14 logical pixels of lid band on
     1344×756, similar to the mobile Act 1 angle, not a
     2-pixel razor line and never a steep top-down view).
     `city-office` mobile `mob_hw_base` is approved by
     the operator as the reference angle and must not
     be changed for this rule.
2. MUST NOT enlarge or re-crop a desktop Act 1 plate
   merely to chase cube-shaped box areas. MUST preserve
   each appliance's true chassis proportions and keep
   them consistent between that scene's Act 1 and Act 2
   plates (`harley-street-clinic` Act 1 tower uses the
   slender front-dominated proportions of its Act 2 tower,
   front width / front height ≈ 0.48 — never the old
   side-on 0.38 ratio) while meeting the cross-scene gates:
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
   - Single clean round LED rule (operator, 2 January 2027,
     `Medical Reporting` / `harley-street-clinic` — *"There
     are two leds on the act1 and act2 images of Medical
     Reporting. Only the glowing LED on the right should be
     there"* and *"Also the first act has a tear shaped
     irregular glow. It makes it looks like a drop of
     lava"*, followed by clarification *"Note that the only
     LED should be on the vertical metallic strip on the
     right hand side of the box"*): on `harley-street-clinic`
     BOTH desktop Act 1 and desktop Act 2 masters MUST have
     a **completely clean, blank cream front panel** (zero
     LEDs on the cream panel) and **only ONE round amber
     status LED ON the vertical metallic trim strip** on
     the right-hand side of the box (round bead — never an
     elongated vertical slit). Glow MUST use
     `led_glow_style: "pinpoint"` and `led_ripples: False`
     with `hw_led` / `desk_led` on the exact centre of that
     round metallic-strip LED so no ring halo or lava-drop
     smear appears.
   - `harley-street-clinic` Act 1 angle, proportion and strip
     finish rules (operator, 2 January 2027):
     - Top line: *"the top line of the medical reporting hero
       shot is perfectly horizontal which I think looks
       unnatural. The top should remain hidden for this hero
       shot but the positioning of the device should be such
       that the top line is not perfectly flat."* Camera sits
       just below the lid rim so **the top lid surface stays
       hidden** while the top silhouette slopes naturally in
       perspective around a gentle front-arrises peak (y≈326
       logical) to right corner (y≈335) — never a ruler-flat
       horizontal line and never a visible top slab.
     - Size proportion: *"the size proportion might have been
       slightly different between the act 1 and act 2 device."*
       Confirmed and corrected — Act 1 must show the same
       slender front-dominated tower proportions as Act 2
       (`side/front` ≈ 0.30–0.34, pixel `W/H` ≈ 0.64 vs Act 2's
       ≈ 0.66), not the older 0.80 `side/front` side-on pose.
     - Solid dark strip finish: *"the metallic strip has a
       reflection gradient when it's facing away from the light
       source. Make it a solid darker strip that matches the
       colour of the act 2 vertical strip."* The vertical trim
       strip MUST be a uniform matte dark charcoal-bronze band
       matching Act 2's strip (measured on 4K: mean RGB around
       `[92, 85, 76]`, band luminance ≈ 86 top-to-bottom, max
       band-to-band luminance spread ≤ 6 units — zero specular
       gradient). Prompt adjectives alone failed four times;
       painted flat-RGB stripe reference guides on `converse`
       `--ref-image` with `medium` thinking achieved it.
     - Current reference values (2 January 2027, master
       `turn13_conversation_0.png` of session
       `medical-top-angle-2027-01-02`, 5440×3060 native 4K):
       `hw_box` = `(569.96, 325.87, 772.8, 643.34)`,
       `hw_led` = `(755.44, 596.1)` (inside `hw_box` on strip),
       `desk_box` = `(877, 481, 956, 604)`,
       `desk_led` = `(947.6, 583.04)` (Act 2 unchanged),
       `ACT1_DESKTOP_BOX_TOP_MP4["harley-street-clinic"]` =
       `620.7`, `led_glow_style` `"pinpoint"`, `led_ripples`
       `False`, `act2_led_glow` `True`.
- `harley-street-clinic` MOBILE Act 1 rule (operator, 2 January 2027: *"On the
white box for the surgery example there is a similar glow to the led along the
top line of the box in act 1"*, *"It's a sunrise effect at the top horizontal
edge that hums in tune with the led. Which is obviously wrong. Remove that
glow"*, *"Note that this only appears on the mobile version. The desktop version
is fine"*): on mobile Act 1 (`mob_hw_base`) the single round LED on the metallic
strip and blank cream panel rule applies identically to desktop — `mob_hw_led`
MUST sit on the metallic-strip LED (never on the cream panel) and `mob_hw_box`
MUST be measured on that mobile master. `harley-street-clinic` mobile Act 1 MUST
render with `led_glow_style: "pinpoint"` and `led_ripples: False` (never the
legacy `"halo"` profile, which draws a large amber ellipse around `box_px`
leaving a bright warm arc hugging the top line of the box that pulses in sync
with the LED — the exact "sunrise effect" reported on Android). Never run a
desktop-only rebuild of a plate or LED fix and leave mobile on its stale `?v=`
tag without checking mobile pixels; Android Chrome serves cached `<video>` range
requests aggressively for unchanged `?v=` URLs. Reference values on mobile
`?v=45` (master `turn02_conversation_0.png` of
`medical-mob-top-glow-2027-01-02`, 1530×2720 native 2K): `mob_hw_box` =
`(222.85, 741.18, 533.65, 1200.21)` (41.11%w × 34.15%h, centre x 50.03%, top
55.15%, bottom 89.30%), `mob_hw_led` = `(508.94, 1132.59)` (round bead FWHM
4.94×4.94 logical px, inside `mob_hw_box`),
`ACT1_MOBILE_BOX_TOP_MP4["harley-street-clinic"]` = `529.41`
(`round(741.18*960/1344, 2)`), `led_glow_style` `"pinpoint"`, `led_ripples`
`False`.
   - Lease Archive (`hampstead-garden`) brushed-metal feature and
     anti-bbox-masking proportion rule (operator, 2 January 2027):
     (a) White triangle forbidden — *"The silver device on the lease
     archive mobile act 1 image has an unnatural plain white
     triangle along to top."* Lid must be a smooth satin brushed
     silver quadrilateral surface (RGB ~205–232, unclipped, zero
     polygon facet peak or white wedge), never pure flat white.
     (b) Brushed-aluminium feature set — *"plain brushed steel
     devices such as mac studios exist but without logos they look
     too plain. so perhaps some features can be added... Also
     make sure that the device proportions are correct between
     act 1 and act 2."* (Clarified scope: Lease Archive only.)
     All four Lease plates (`hw_base`, `desk_base`, `mob_hw_base`,
     `mob_base`) must depict the same satin brushed-silver compact
     workstation with: fine lid parting seam, two vertical oval
     USB-C ports plus one horizontal SD card slot on front-left
     (USB-C long side ~4.7–5.2% of front width, SD slot ~13% —
     realistic real-world port scale), precision intake louvre
     band along the base, one tiny round amber LED on front-right
     and no logos or text.
     (c) Anti-bbox-masking rule: *"there appears to be 2 different
     paid of sizes that are masked by the fact that your vision
     can't do edge detection on the 2d surfaces."* Bounding-box
     `W/H` MUST NOT be used alone to judge chassis match because
     lid-surface depth (camera elevation) inflates bounding height
     (a 25% front-body height-to-width difference once hid behind
     `W/H` values 2.07 and 2.27). Chassis proportions must be
     verified by native-pixel edge detection on `(body_bottom -
     seam) / front_width` (measured via Canny/Hough + sub-pixel
     Sobel line fitting on full-resolution masters) and locked to
     the forensic-CV-verified values enforced by
     `check_hampstead_act_pair_proportions` in
     `scripts/verify_hero_image_consistency.py`. Current
     `box` / `led` reference values:
     - `hw_box` = `(506.45, 485.95, 835.75, 644.58)` (24.54%w ×
       20.98%h, cx 49.96%, top 64.28%, bottom 85.26%),
       `hw_led` = `(808.9, 580.6)`,
       `ACT1_DESKTOP_BOX_TOP_MP4` = `925.62` (exact `round(485.95*
       1440/756, 2)` — never round by hand), `desk_crf` = `31`.
     - `desk_box` = `(875.32, 528.53, 1048.43, 614.89)`,
       `desk_led` = `(1024.4, 584.4)`, `desk_scr` `(498, 333, 843, 529)`.
     - `mob_hw_box` = `(138.95, 961.43, 615.71, 1210.8)` (63.06%w ×
       18.55%h, cx 49.91%, top 71.53%), `mob_hw_led` =
       `(578.0, 1100.3)`, `ACT1_MOBILE_BOX_TOP_MP4` = `686.74`.
     - `mob_box` = `(476.2, 995.2, 610.0, 1080.1)`, `mob_led` =
       `(597.4, 1056.7)`, `mob_scr` `(108, 679, 646, 982)`.
     - Recalibrated `ACT2_KEYBOARD_MOUSE` ROIs (tight on-object,
       never straddling keys): desk keyboard `(490, 647, 848, 698)`,
       mouse `(882, 649, 948, 702)`, wood_ref `(490, 708, 848, 722)`;
       mob keyboard `(205, 1104, 505, 1158)`, mouse
       `(540, 1110, 608, 1156)`, wood_ref `(200, 1085, 470, 1099)`.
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

1. MUST keep the box width between 35% and 80% of
   frame width. This cross-scene gate applies to every
   scene with `mob_hw_base`.
2. MUST keep the box height between 13% and 36% of
   frame height, on the same cross-scene basis.
3. MUST centre the box horizontally at 50% plus or
   minus 5% of frame width (45% to 55%).
4. MUST keep `mob_hw_led` strictly inside `mob_hw_box`.
5. `city-office` MUST also pass its tighter retained
   gates, which are a subset of rules 1 to 3: width
   55% to 80%, height 13% to 24%, centre 50% plus or
   minus 1%, box top 60% to 74% of height, and box
   bottom 78% to 88% of height. The checker enforces
   the tighter city ranges directly. The four other
   scenes are gated by rules 1 to 4 only, because
   their true chassis proportions (for example the
   tall `harley-street-clinic` tower and the low
   `hampstead-garden` appliance) sit outside the city
   top and bottom bands by design.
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

City-office measured values after the `?v=29` trim,
taken directly from the current constants:

- `mob_hw_box` (140.77, 953.26, 616.09, 1143.56).
- `mob_hw_led` (188.57, 1085.35), inside `mob_hw_box`.
- Box width 62.87%, height 14.16%, centre 50.06%.
- Box top 70.93%, bottom 85.09% of height.
- Tallest tower top at about 4.2% of height.
- Desk back edge at about 76.9%; desk share 23.1%.

The four converted scenes' current native mobile reference values below
(re-measured 2 January 2027 directly from `TWO_SHOT_SCENES` `mob_hw_box` and
`mob_hw_led` — superseding the 31 December `?v=15` snapshot figures which were
stale after the 1–2 January mobile plate revisions). All five scenes pass the
native mobile gates (rules 1 to 4 and the native share ranges in
`scripts/verify_hero_image_consistency.py`):

- `canary-wharf-night` : `mob_hw_box` (182.0, 940.0, 589.0, 1166.0);
  `mob_hw_led` (451.72, 1029.94); width 53.84%, height 16.82%, centre 50.99%.

- `hampstead-garden`: `mob_hw_box` (83.65, 1000.9, 672.53, 1265.67);
`mob_hw_led` (633.49, 1143.44); width 77.89%, height 19.70%, centre 50.01%.

- `mayfair-evening`: `mob_hw_box` (84.74, 867.35, 671.49, 1165.56); `mob_hw_led`
(595.11, 1003.09); width 77.61%, height 22.19%, centre 50.02%.

- `harley-street-clinic`: `mob_hw_box` (222.85, 741.18, 533.65, 1200.21);
`mob_hw_led` (508.94, 1132.59); width 41.11%, height 34.15%, centre 50.03%.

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

**Mobile Act 1 push-in lateral smoothness rule (operator, 2 January 2027, Canary
Wharf — "The mobile movie zoom in for Canary wharf moves just a tiny bit left
and right which makes the zoom in look wobbly and not smooth"):** on every
`smooth_zoom: True` mobile Act 1 push-in, horizontal centring MUST use
`_act1_mobile_smooth_crop` in `scripts/build_hero_demo.py`, never raw
`_act1_crop` clamping. Reason: when `mob_hw_box` centre is slightly left of
frame centre (Canary `cx_frac = 0.4882`), `_act1_crop` pins `vx0 = 0` for frames
0–21 and releases at frame 22, making left skyline features drift right by 3.96
px and then snap left (`-12.75 px`) — measured on the old `?v=37` MP4 as 13/54
wrong-direction push frames. `_act1_mobile_smooth_crop` blends `cx_eff_frac =
0.5 + (cx_frac - 0.5) * zoom` and keeps `vy0` bottom-anchored identically to
`_act1_crop` (so `ACT1_MOBILE_BOX_TOP_MP4` and `js/app.js` headline tracking are
unchanged). Verified on the rebuilt smooth-zoom MP4 (`?v=38`, carried forward
unchanged in motion into `?v=39`): 0/54 wrong-direction frames, 0 backward
reversals, monotonic outward drift. Enforced offline by
`check_smooth_mobile_act1_no_wobble` in
`scripts/verify_hero_image_consistency.py`.

**Mobile night-scene legibility at 50% screen brightness (`canary-wharf-night` —
operator, 2 January 2027: "Also I think that the canary wharf images appears too
dark on mobile as a lot of people may have their bright at 50% or less."):**
mobile Act 1 (`mob_hw_base`) and mobile Act 2 (`mob_base`) night plates MUST
have lifted warm interior ambient exposure so the dark cuboid body, vent slots,
window mullions, sleeping monitor bezel, keyboard keycaps and mouse read clearly
on a phone at 50% brightness, while remaining an unmistakable night scene (warm
artificial interior light on dark hardware — never a pale daylight-lit cuboid;
deep navy night sky with mean luminance ~50–60, never grey or daylight; crisp
lit tower windows without bloom or starburst). Benchmark on the installed 2K
mobile masters (`canary-mob-bright-act1-2027-01-02` Turn 7 and
`canary-mob-bright-act2-2027-01-02` Turn 2): frame mean luminance ≈ **79–82**
and median ≈ **65** (up from mean 55 and median 34 before relight), mullion
luminance ~63, desk wood ~135–138. Both mobile acts MUST be lifted together so
the mobile whip-pan shows no brightness jump, and the no-blurred-band
`top_strip_mae` gate (≥20.0 against `make_blurred_room_backdrop(mob_base)`) must
still pass (20.815 measured after the Turn 7 ceiling soffit shadow refinement).

Current Canary mobile reference values on `?v=54` (master PNGs unchanged from
the `?v=39` relit pair; `mob_hw_box` remeasured on true outer chassis bounds):
`mob_hw_box` = (182.0, 940.0, 589.0, 1166.0), `mob_hw_led` = (451.72, 1029.94),
`mob_scr` = (70.40, 798.15, 437.49, 1007.43), `mob_box` = (480.78, 940.31,
710.54, 1099.91), `mob_led` = (685.13, 1002.75), `ACT1_MOBILE_BOX_TOP_MP4` =
671.43.


**Mayfair (`mayfair-evening`) mobile Act 1 brightness and pinpoint glow rule
(operator, 2 January 2027: *"I think the morning briefing act 1 device mobile
image needs to be brighter too"*):** on the mobile Act 1 master
(`mayfair_evening_hw_mob_4x.png`), the dark ribbed front grille must be bright
enough to read clearly on a phone at 50% brightness (front grille mean luminance
around 50–65 and median ~55–62, with crisp vertical rib grooves and warm-lit rib
faces in warm graphite-bronze finish — never a near-black `lum ~15` front panel
under a bright silver lid). Mobile Act 1 must use `pinpoint` LED glow without
ripple rings on mobile only (`mob_led_glow_style: "pinpoint"` and
`mob_led_ripples: False` in `TWO_SHOT_SCENES["mayfair-evening"]`, read by
`comp_hw_mob` via `hw_cfg.get("mob_led_glow_style", ...)` and
`hw_cfg.get("mob_led_ripples", ...)`): legacy `"halo"` glow drew a warm amber
backlight arc along the top line of the box on mobile (16,429 changed pixels in
the top band and max diff 59 on 540×960 vs **0** for `mob_led_glow_style:
"pinpoint"`), and desktop `mayfair-evening` desktop Act 1 (`?v=36`, desktop
`led_glow_style` left unset so default `"halo"` stays active on desktop) is
intentionally unchanged. Current reference values on mobile `?v=46` (master
`turn06_conversation_0.png` of `mayfair-mob-bright-act1-2027-01-02`, 1530×2720
native 2K, chain `1 → 2 → 3 → 6`): `mob_hw_box` = `(84.74, 867.35, 671.49,
1165.56)` (77.61%w × 22.19%h — native share calc `(671.49-84.74)/756 = 77.61%`,
centre 50.02%, top 64.53%, bottom 86.69%), `mob_hw_led` = `(595.11, 1003.09)`
(inside `mob_hw_box` on front-right of grille),
`ACT1_MOBILE_BOX_TOP_MP4["mayfair-evening"]` = `619.54`.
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
   `ACT1_PUSH_END_FRAME`, every per-scene `act1_breath`
   and `mob_act1_breath` (0.1304), and script
   `ACT1_PUSH_BREATH`, `ACT1_PUSH_START_FRAME`,
   `ACT1_PUSH_END_FRAME` and `ACT1_PUSH_FPS` (rule 14).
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
    where the scenery allows. Hard checker gates: the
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
    to 1.15, driven by per-scene breath 0.1304
    (`act1_breath` desktop, `mob_act1_breath` mobile) and
    eased by `_act1_push_zoom` over frames 0 to 68 at 24
    frames per second (0 to 2.833 seconds). The push MUST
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
    `1 - (1 - 0.1304) / 2` = 56.52% of frame height
    (measured centres span 66.20% to 84.32%). The grouped
    headline MUST track the moving callout with the same
    easing: at film time `t` the progress is the builder
    smootherstep of `t * 24` over frames 0 to 68 (0 in
    the poster fallback, whose plate is frame 0), the
    pushed box top fraction is the frame 0 top fraction
    minus `(1 - scale)` divided by `scale`, with
    `scale = 1 - 0.1304 * progress`, and the foot then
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
    checker asserts the breath, window and frame-rate
    constants in both files, the helper and class toggle
    in the script, the pushing stylesheet rule, and the
    bottom-anchor precondition per scene (section 11).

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
- `MOB_BOX` (523.5, 1027.0, 733.5, 1097.0).
- `MOB_LED` (560.12, 1081.09), inside `MOB_BOX` (LED bead above power button).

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
11. No tower split by a mullion. In any replacement
    generation or composite, window mullions and piers
    MUST fall in the gaps between towers: no principal
    tower may be bisected exactly down its centre by a
    vertical frame member, and the central pane SHOULD
    show the main cluster unobstructed. Operator lesson
    (31 December 2026), from-scratch trials: "a tower
    split exactly down a pillar on the window frame".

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
   cross-scene native portrait box gates (width, height,
   centre, LED inside) for every scene with
   `mob_hw_base`, the mobile headline map sync in
   section 5.3, rule 5 with its wake-fade windows and
   critique presence markers, the Act 1 push-in sync in
   section 5.3, rule 14 (breath, window, helper, pushing
   rule and bottom-anchor precondition), and the no-blur MAE gate in
   section 5.1, rule 15. Geometry gates read the builder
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

0. Model choice (operator decision, 31 December 2026). The
   generation model for hero plates is Nano Banana 3, model
   identifier `gemini-nano-banana-3` on Google's direct Gemini
   API (`google/gemini-nano-banana-3` on OpenRouter). A
   different model MUST NOT be adopted on an agent's research
   or recommendation alone: lesson, 31 December 2026, when a
   FLUX 3.1 trial, run on a research ranking, was carried
   forward as the candidate against the operator's stated
   preference and had to be reverted. Changing model requires
   an explicit operator instruction, recorded here and in the
   pipeline item.
   Endpoint rule (1 January 2027): for iterative multi-turn
   work, binary hard-mask editing, layer decomposition,
   transparent cutouts or direct upsampling, sessions MUST
   call Google's direct Gemini API (`gemini-nano-banana-3`,
   `v1beta` Interactions API). OpenRouter's `/images` route
   strips `previous_interaction_id`, native masks, thought
   signatures, layer decomposition and `task: "upscale"`, and
   is therefore retained only for legacy fallback or a route
   the operator explicitly names for that call. Because the
   model identifier is still Nano Banana 3, using Google's
   direct API for these features does not change model; the
   operator authorises the Google direct endpoint for hero
   plate iteration (operator instruction, 1 January 2027).
   `gemini-nano-banana-3` has zero Free Tier quota (Free Tier
   calls fail with HTTP 429): calls MUST run on a Paid Tier
   Gemini API key read by path from `~/vunderland/keys/google.txt`
   (never assume the ambient `GEMINI_API_KEY` environment
   variable holds the same key — on 1 January 2027
   `~/vunderland/keys/google.txt` differed from `GEMINI_API_KEY`).
1. Online generation, by Google direct or OpenRouter, MUST
   always be paired in the same change with a deterministic
   offline compositing and grading counterpart, so the film
   can rebuild with no network (section 10, rule 3). An
   online-only master with no offline path MUST NOT be shipped.
2. Credit and billing floor before paid calls:
   (a) On OpenRouter: check `GET /api/v1/credits` before every
   paid call and require balance at least $1.50, because the
   provider pre-authorises about $0.98 or more regardless of
   tier or reference size (section 10, rule 4). Lesson: a
   $0.6812 balance produced seven $0 HTTP 402 attempts.
   (b) On Google direct: there is no $1.50 OpenRouter pre-auth,
   but Nano Banana 3 requires Paid Tier billing with Prepay
   balance above $0 (and any linked eligible Google Developer
   Program credit). Before starting a generation session,
   verify Paid Tier with at most ONE cheap 1K smoke test
   (~$0.034) or confirm Paid Tier in the current session; if a
   call returns HTTP 429 (quota/billing) or HTTP 402, STOP paid
   calls immediately and ask the operator to resolve billing —
   never loop retries on 402/429. Log per-call token usage,
   estimated USD cost and HTTP errors for every paid call in
   the session log outside the repository and in the pipeline
   item (section 10, rule 6).
   Key hygiene on both routes: the API key MUST live outside
   the repository and MUST NOT be printed, logged, committed
   or pasted into any repository file; refer to it by path only
   (`~/vunderland/keys/google.txt` or
   `~/vunderland/keys/openrouter.txt`, section 10, rule 5).
3. Reference image sizing by endpoint:
   - OpenRouter `/images` (legacy/fallback only): resize before
     upload to at most 1536 pixels wide on desktop and at most
     864 pixels wide on portrait.
   - Google direct multi-turn: Nano Banana 3 accepts up to 14
     reference images per turn (up to 10 object references at
     high fidelity) and defaults input `mediaResolution` to
     `high` (1,120 tokens per image). Because server-side
     `previous_interaction_id` carries prior images and thought
     steps forward, do NOT re-upload reference images on every
     follow-up turn — send the text instruction only (plus a
     new layout sketch, visual-markup image or mask reference
     only when that turn needs one). For standalone
     (non-chained) references, desktop references up to 2K
     (`2720x1530`) PNG are acceptable; avoid uploading 4K PNG
     references repeatedly. Prompts MUST state native
     resolution and aspect ratio explicitly.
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
   from the slow, box-centred push-in at 1.15x (sections 3
   and 5, as updated by the push-in change), rather than from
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

14. One-scene-at-a-time scale trialling. Scale or push-in
    experiments on hardware plates MUST be trialled on one
    scene at a time behind a preview server with cache-busted
    URLs, and MUST NOT replace several scenes in one batch.
    `Accounts & FX` (`city-office`) is the reference baseline
    chosen by the operator on 31 December 2026. The uniform
    batch scale-match attempt (`?v=33` small establishing
    frame plus strong push-in) was reverted for all four
    other scenes on operator review ("the new versions for
    the other examples are worse"), restoring their exact
    `77652fe` masters, MP4s, posters, builder constants and
    script maps.

## 13.7 Generation chain, photographic realism and matte integrity

0. Non-regressive iteration protocol. Any incremental
   iteration on a candidate or approved plate MUST follow
   `docs/HERO_IMAGE_REPEATABLE_PROTOCOL.md` (2026) together
   with section 13.8 below (Nano Banana 3 multi-turn and
   native API rules): locked master checkpoints, local
   hard-masked or crop-edit-paste-back patches (never
   whole-frame prompt edits to fix a local defect),
   code-measured frozen gates (`scripts/hero_gates.py`),
   and pairwise challenger-vs-incumbent critic promotion
   where ties keep the incumbent. The `hero-plate` agent
   implements this protocol.

1. Generation budget and critic loop. A shipping plate
   comes either from (a) at most one scene generation from
   the installed masters plus at most one composition-
   preserving native-resolution finish (`task: "upscale"`
   on Google direct per section 13.8.5, or the legacy
   same-plate `?v=21` to `?v=25` finish route), or (b) a
   critic loop on from-scratch drafts: low-resolution (1K)
   or 2K trials scored by independent critic subagents
   against this rulebook and the plate specification,
   with surgical edits fixing only the critic-named
   failures (via native hard masks or crop-edit-paste-back
   under section 13.8.3, or explicit stateful follow-ups
   under section 13.8.2), each parent checkpoint and
   parent `interaction_id` recorded (operator instruction,
   31 December 2026: critic the generated images until
   something worth showing). Only after a draft passes at
   least two independent critics MAY it receive one
   native-resolution finish. Blind chaining — feeding a
   generation back into a further scene edit without an
   explicit measured fix list and code-gate verification
   of the parent — MUST NOT be done: lesson,
   `canary-wharf-night` Act 1 desktop (31 December 2026),
   where five chained generations (angle draft,
   empty-background draft, two 4K recreations) compounded
   into a painterly skyline and a chopped lid, and the
   candidate was rejected. Stateful `previous_interaction_id`
   chaining on Google direct (section 13.8.2) is allowed
   and encouraged for measured single-change turns because
   it preserves prompt history and thought signatures;
   chaining from a rejected candidate instead of branching
   again from the approved checkpoint's `interaction_id` is
   prohibited. Every paid call's parent checkpoint,
   parent `interaction_id`, prompt, settings and cost MUST
   be recorded in the local session log (`session.json`,
   section 13.8.7) and in the pipeline item, so the chain
   and every branch remain auditable.
2. Photographic realism gate. EVERY generated candidate
   plate — including from-scratch drafts, edits and
   composites — MUST be critiqued by critic subagents
   before it is shown to the operator; none is presented
   unreviewed (standing operator instruction, 31 December
   2026: "I want you to always critique the photos").
   Operator standing refinement (1 January 2027): "Have
   multiple subagents critique each iteration and improve
   it before passing to the user for final approval." Every
   iteration is reviewed by at least TWO independent critic
   subagents (photographic realism + brand/composition),
   improved and re-critiqued in a loop until ALL reviewing
   critics ACCEPT, and ONLY THEN presented to the operator
   for final approval with all caveats stated (see
   `docs/HERO_IMAGE_REPEATABLE_PROTOCOL.md` section 6.1).
   Acceptance to show the operator requires at least two
   independent critics to return ACCEPT. At 100% magnification the
   background MUST read as a photograph: window lights as
   discrete points or lines, tower edges straight and
   crisp, no smeared blobs, no painterly strokes, no
   repeated window textures, no flat computer-graphics
   panes (glazing MUST carry the interior reflections of
   section 3, rule 12, and the sky MUST vary naturally
   rather than forming a uniform gradient). Inspect before-and-after 100%
   crops against the accepted comparator plate
   (`city-office`, the St Paul's skyline) under section 13.4,
   rule 5. A candidate that fails this gate MUST be rejected
   however well it passes the numeric gates. Output
   resolution alone does not satisfy this gate: a 4K tier
   fed by a low-resolution or repeatedly re-rendered source
   still fails.
3. Real backgrounds and real-photo inspiration:
   (a) General default: where a skyline or view is prominent,
   a licence-clean real photograph under section 13.1 SHOULD
   be the background with generated foregrounds matted over
   it (the St Paul's method), or an AI-generated view may be
   used when it passes rule 2.
   (b) Installed-plate skyline ban (31 December 2026): the
   `canary-wharf-night` skyline in every generation
   re-rendered from the installed `?v=18` plates "is like an
   AI painting" and MUST NOT be reused or re-rendered from
   those installed plates.
   (c) Canary Wharf night backdrop route (operator ruling,
   1 January 2027, governing rule 3.14 for
   `canary-wharf-night`): composite pasted-photograph
   backgrounds previously failed critic review (visible
   seams, cut-out boxes, legible bank logos). The approved
   backdrop route for `canary-wharf-night` is therefore
   Nano Banana 3 generation **inspired by real night-time
   photographs** of the Canary Wharf skyline taken from
   within Canary Wharf: supply real night reference
   photographs as visual reference inputs, instruct the
   model to generate a photorealistic night view from an
   office inside Canary Wharf with minimal water (narrow
   dock gap only), One Canada Square's lit pyramid crown
   whole inside a pane, reflective glazing and dark soffit
   per §3 rules 12–14, and disclose the result as an
   AI-generated visualisation. Real photographs used only
   as inspiration references are recorded by source URL and
   licence where known in `session.json` and never pasted
   into the master pixels.
4. Matte integrity. A matted foreground polygon MUST trace
   the object's true silhouette, including the full top
   face and its back corner. A straight chord that cuts
   across a face, or removes a corner, is a defect even if
   the bounding box, LED containment and numeric gates all
   pass. Verify with the magenta-box / cyan-LED overlay at
   100% (section 11) before installation. Prefer a Nano
   Banana 3 transparent-background cutout or layer
   decomposition over hand-traced straight-chord polygons
   where an object matte is required (section 13.8, rule 7).

### 13.8 Nano Banana 3 multi-turn and iterative editing rules

Sources verified against official Google documentation on
1 January 2027: `ai.google.dev/gemini-api/docs/image-generation`
(Interactions and `generateContent` variants), `interactions`,
`thought-signatures`, `pricing`, the `gemini-nano-banana-3` model
card and Interactions API reference, and Google's
`docs.cloud.google.com` guides (`gemini-nano-banana-3`,
`gemini-edit-images`, `mask-edit-images`, `upscale-images`,
`transparent-images`, `thinking`, `thought-signatures` and
Nano Banana 3 operational limitations).

#### 13.8.1 Endpoint, model and request hygiene

1. Endpoint. Iterative hero-plate work MUST use Google's
   direct Gemini API:
   `POST https://generativelanguage.googleapis.com/v1beta/interactions`
   with header `x-goog-api-key` read by path from
   `~/vunderland/keys/google.txt` (key value never printed or
   written to logs), `Content-Type: application/json`, and
   `Api-Revision: 2026-05-20`. Model MUST be
   `"gemini-nano-banana-3"`. Interactions API is Google's
   recommended interface (Generally Available since June
   2026); legacy `generateContent`
   (`POST .../v1beta/models/gemini-nano-banana-3:generateContent`)
   is a supported fallback when explicit `contents` history
   is preferred. Standard-library `urllib.request` (or the
   `google-genai` SDK when installed) satisfies this; no new
   package is required.
2. Unsupported parameters MUST NOT be sent. Nano Banana 3
   rejects `seed`, `temperature`, `top_p`/`topP`, `top_k`/`topK`,
   `logprobs`, `responseLogprobs`, `responseMimeType` in
   `generation_config`, `responseSchema` and `responseJsonSchema`
   with HTTP 400. On the Interactions API `max_output_tokens`
   is unsupported for image models and MUST be omitted (it can
   cause incomplete or failed requests). `temperature` does
   NOT lock diffusion pixels; determinism outside an edit
   comes from masks, local paste-back and checkpoint
   discipline, never sampling parameters.
3. `thinking_level` governs visual planning (generation
   `generation_config.thinking_level`):
   - `"minimal"`: lowest latency and thinking-token cost;
     MUST be the first choice for tight background
     preservation and straightforward local edits because it
     avoids re-interpreting unchanged areas. Even at
     `"minimal"` thought signatures are still generated and
     enforced in multi-turn history.
   - `"medium"` (default): balanced default for multi-turn
     edits where lighting, cast shadows and material
     integration matter.
   - `"high"`: reserve for complex spatial layouts, layer
     decomposition, multi-reference binding and dense layouts.
     Higher latency and thinking-token cost; greater risk of
     re-interpreting unchanged regions.
   When calling `generateContent` directly with
   `thinkingConfig`, use `thinkingLevel` (`minimal`, `medium`,
   `high`); Nano Banana 3 supports `minimal`, `medium`, `high`
   only (not `low` or `xhigh`).
4. Output format MUST be lossless PNG on every image call:
   `response_format: {"type": "image", "mime_type": "image/png"}`.
   Omitting `mime_type` defaults opaque outputs to
   `image/jpeg` on Nano Banana 3, and JPEG re-encoding alters
   protected pixels and compounds generation loss. Only
   `image/png` and `image/jpeg` are valid output MIME types
   (`image/webp` is rejected with HTTP 400). To receive
   conversational text alongside the image, pass
   `"response_modalities": ["text", "image"]` alongside the
   single image `response_format` object (never
   `response_modalities: ["text"]` alone), or pass the array
   form of `response_format`:

   ```json
   "response_format": [
     {"type": "text"},
     {"type": "image", "mime_type": "image/png",
      "aspect_ratio": "16:9", "image_size": "2K"}
   ]
   ```

   Using a single `response_format`
   object `{"type": "image", ...}` without `response_modalities`
   returns image-only output (and on hard masks the official
   examples pass `response_modalities: ["text", "image"]`
   with the single image `response_format` object).
5. Response extraction and timeouts:
   - Unary response `id` is the `interaction.id` to store and
     pass as `previous_interaction_id` on the next turn.
   - Extract images by iterating `steps` in order and
     collecting `content` blocks with `type == "image"` inside
     `type == "model_output"` steps (`step.content[].data` or
     `output_image.data` for a single-image reply). Multi-image
     tasks (layer decomposition, multi-image upsampling)
     return multiple `image` blocks in `steps` in z-order or
     input order — never read only `output_image` for
     multi-image responses. In `generateContent`, skip parts
     with `thought: true` and read `inlineData.data` from
     `candidates[0].content.parts`.
   - Check `status` / finish reason before reading bytes
     (`status == "completed"`, or `finishReason` ending in
     `STOP` on `generateContent`); a response with no image
     may carry refusal text or a safety/recitation block —
     handle it, never write a 0-byte PNG.
   - Configure a client timeout of at least 300 seconds for
     4K/8K outputs, layer decomposition and complex finishes.
   - Save raw response JSON metadata WITHOUT base64 payloads
     (strip or redact `data` fields before writing metadata
     JSON) and save each image as its own `.png` file outside
     the repository. Set HTTP body / payload guards: keep
     single inline request payloads modest (well below the
     256 MiB Interactions request limit; full inline history
     beyond 4 to 5 turns at 2K on `generateContent` risks
     payload limits — prefer `previous_interaction_id`).

#### 13.8.2 Multi-turn state, thought signatures and sessions

1. Stateful chaining (`previous_interaction_id`) is the
   default mechanism for conversational refinement on
   `gemini-nano-banana-3`. Turn 1 runs with `store: true`
   (the default). Each follow-up turn MUST pass:
   - `"model": "gemini-nano-banana-3"`,
   - `"previous_interaction_id": "<prior turn id>"`,
   - `"input"` containing ONLY the new instruction (and any
     new reference, sketch or mask needed for that turn),
   - explicit `"response_format"` and `"generation_config"`
     again (see rule 2 of this subsection).
   Google keeps prior `user_input`, `thought` (with
   `signature`), `model_output` and processing steps on the
   server, passes thought signatures automatically, retains
   prompt/rule history across turns and improves implicit
   cache hit rates. Never rely on memory or chat transcripts
   to carry the model's rules — chain the interaction IDs
   and persist the ID chain to disk after every turn.
2. Request-scoped parameters do NOT carry over across
   `previous_interaction_id`. Only conversation history is
   inherited. `response_format` (including `mime_type`,
   `aspect_ratio` and `image_size`), `generation_config`
   (including `thinking_level`), `system_instruction` and
   `tools` are ignored if omitted on a follow-up turn. Every
   follow-up request MUST explicitly resend `response_format`
   and `generation_config` — for example:

   ```json
   "response_format": {"type": "image", "mime_type": "image/png",
                       "aspect_ratio": "16:9", "image_size": "2K"},
   "generation_config": {"thinking_level": "minimal"}
   ```

   Never assume a prior turn's `aspect_ratio` or `image_size`
   persists.
3. Retention and `store` flag:
   - `previous_interaction_id` requires `store: true` on prior
     and current turns. `store: false` disables
     `previous_interaction_id` and `background: true`.
   - Paid Tier stores interactions for 55 days by default
     (configurable in AI Studio to 7, 14, 28 or 55 days);
     Free Tier stores 1 day and cannot call Nano Banana 3
     anyway. Clean up abandoned sessions with
     `DELETE /v1beta/interactions/{id}` once a branch is dead.
   - Hero plates contain no personal data (no people, no
     personal records), so `store: true` is appropriate;
     do not send private client or personal images into
     stored sessions.
4. Stateless fallback (`store: false`) and `generateContent`
   thought signatures (when server storage is unavailable
   or disabled):
   - Stateless Interactions API: maintain a list of `Step`
     dicts and pass it in `input`. Each prior turn
     contributes its `{"type": "user_input", "content": [...]}`
     step followed by the returned `thought` (including
     `"signature"`), `processing_call` / `processing_result`
     and `model_output` steps in exact order, then append the
     new `user_input` step. Do NOT send a top-level `steps`
     field (output-only; returns HTTP 400).
   - `generateContent`: append the ENTIRE prior
     `candidates[0].content` object (all parts, including
     every `thoughtSignature` field verbatim) before the next
     user `Content`. Do not merge or split parts that carry a
     `thought_signature`. Nano Banana 3 ENFORCES thought-
     signature validation in multi-turn edits (including at
     `thinking_level: "minimal"`) and returns HTTP 400 when a
     required signature is omitted. On the Interactions API,
     thought signatures live inside `type: "thought"` steps'
     `signature` fields — replay them intact in stateless
     mode. `include_thoughts` (`thinking_summaries` in
     Interactions `generation_config`) controls summary text
     only, never signature generation.
   - Replaying prior conversation steps rather than
     re-uploading only the rendered output image avoids
     quality drift and compounding invisible SynthID
     watermarks (every Nano Banana output carries SynthID).
5. Single-model session invariant. Multi-turn history from
   `gemini-nano-banana-3` MUST stay on `gemini-nano-banana-3`
   for every turn of that chain. Never chain an interaction
   produced by another model (for example `gemini-3-pro-image`
   or `gemini-nano-banana-2.1`) — incompatible thought
   signatures cause HTTP 400 or broken context. To switch
   models on operator instruction, start a brand-new
   interaction (`previous_interaction_id` omitted) with the
   rendered image and the full rule block restated.
6. Aspect ratio and size across turns:
   - Omitting `aspect_ratio` and `image_size` on a small
     in-place edit preserves input aspect ratio and input
     resolution up to 1K. Above 1K input (e.g. a 2K plate),
     omitting `image_size` drops output to the 1K tier, and a
     major scene change can change aspect ratio unless set.
   - Therefore for 2K iterative edits and major scene changes,
     set `image_size` (`"1K"` or `"2K"`) and `aspect_ratio`
     explicitly on every turn (`"16:9"` desktop, `"9:16"`
     portrait).
   - Nano Banana 3 preset `image_size` tiers in
     `response_format` are `"1K"`, `"2K"`, `"4K"`, `"8K"`
     (uppercase K required — `"1k"` is rejected). Preset 14
     aspect ratios are `1:1`, `2:3`, `3:2`, `3:4`, `4:3`,
     `4:5`, `5:4`, `9:16`, `16:9`, `21:9`, `1:8`, `8:1`, `1:4`,
     `4:1`. Unlisted ratios must be described in prompt text
     (or via custom `WIDTHxHEIGHT` set as `image_size` under
     `image_config` inside `generation_config`, omitting
     `aspect_ratio` so the two blocks do not conflict).
   - Exact 16:9 and 9:16 pixel tiers on `gemini-nano-banana-3`:
     16:9 = `1344x756` (1K), `2720x1530` (2K), `5440x3060`
     (4K); 9:16 = `756x1344` (1K), `1530x2720` (2K),
     `3060x5440` (4K). Note Nano Banana 3 1K/2K 16:9 sizes
     match the builder's exact logical space (`1344x756`)
     and 9:16 2K matches the exact mobile master size
     (`1530x2720`).

#### 13.8.3 Binary hard-mask editing (`BASE_IMAGE` + `MASK`)

1. Use for local bounded edits up to 2K: desk lip removal at
   the bottom rows, object replacement or pose change in a
   local region, small sky or mullion blemish fixes, LED-zone
   cleanup. Do NOT use whole-frame prompt edits to fix a
   local defect.
2. Payload structure on `/v1beta/interactions` (`v1beta`):
   - `input` array of three blocks: base image, binary mask
     image, and text instruction:

   ```json
   "input": [
     {
       "type": "image", "mime_type": "image/png", "data": "<BASE_B64>",
       "annotations": [
         {"type": "image_metadata", "reference_type": "base_image"}
       ]
     },
     {
       "type": "image", "mime_type": "image/png", "data": "<MASK_B64>",
       "annotations": [
         {"type": "image_metadata", "reference_type": "mask"}
       ]
     },
     {"type": "text", "text": "<SINGLE-CHANGE INSTRUCTION>"}
   ]
   ```
   - Set `response_modalities: ["text", "image"]`, and use
     `generation_config: {"thinking_level": "minimal"}` first
     (step up to `"medium"` only when lighting/shadow blending
     inside the mask fails). Always tag both `base_image` and
     `mask` explicitly: if 2 or more non-mask images accompany
     a `MASK` and none is tagged `base_image`, the API
     returns HTTP 400. Sending `BASE_IMAGE` without `MASK`
     also returns HTTP 400.
   - Equivalent `generateContent` tagging:
     `imageMetadata: {"referenceType": "BASE_IMAGE"}` and
     `"MASK"` (or Python `image_metadata` with
     `types.ImageMetadata(reference_type="BASE_IMAGE")` /
     `"MASK"`).
3. Hard-mask parameter and dimension rules (violating these
   causes HTTP 400 or silent ignore):
   - Output dimensions are ALWAYS pinned to the exact pixel
     width and height of `BASE_IMAGE`. Omit `image_size` and
     `aspect_ratio` from `response_format` on masked edits:
     `"4K"` or `"8K"` returns HTTP 400, while `"1K"`, `"2K"`,
     custom `WIDTHxHEIGHT` and `aspect_ratio` are IGNORED.
     Because output size equals base size, supply the exact
     resolution you want back (e.g. a `2720x1530` base yields
     `2720x1530`; a `1344x756` crop base yields `1344x756`).
     Also omit `image_config.aspect_ratio` for the same
     reason.
   - Size and aspect bounds: `BASE_IMAGE` between about
     `512x512` (0.26 MP) and the 2K patch budget (~4.2 MP,
     such as `2048x2048` or `2720x1530` at 16:9), with aspect
     ratio between 1:8 and 8:1. Larger frames (for example
     `5376x3024` or `5440x3060`) MUST be scaled down to <=2K
     or cropped to a <=2K working window first and upsampled
     or pasted back deterministically.
   - Base image MUST be fully opaque RGB/RGBA PNG with all
     alpha pixels at 255 (any transparent pixel is rejected)
     and EXIF orientation applied before building the mask.
   - Mask MUST be lossless `image/png` (`image/jpeg` fails
     with HTTP 400), exact same pixel width and height as
     the EXIF-oriented `BASE_IMAGE`, binary with white
     (`> 127`) = editable and black (`<= 127`) = preserved,
     and at least 1 white pixel (all-black masks are
     rejected). Alpha-only masks are unsupported; write
     opaque RGB white-on-black PNG masks. Custom `WIDTHxHEIGHT`
     generation config is likewise incompatible with masks.
   - At most ONE `MASK` and ONE `BASE_IMAGE` per turn.
     Binary mask editing MUST NOT be combined with
     `task: "upscale"`, `task: "svg_layering"`,
     `system_instruction` or non-image media such as video
     or PDF.
4. Masks are high-precision, not mathematically byte-exact
   upstream. Google documents a soft blended transition
   around the mask boundary so lighting and shadows blend:
   adjacent boundary pixels can change, and shadows outside
   the mask do NOT move or disappear unless included inside
   the mask. Therefore:
   - Dilate masks past the object's cast shadow, desk contact
     shadow, reflection and light spill BEFORE making the
     binary mask (never a tight silhouette mask).
   - Two masks MUST be maintained: a binary mask for the
     model edit, and a feathered paste-back alpha mask for
     compositing the returned patch into checkpoint `M_k`.
     Paste locally (`out = patch * M_paste + M_k * (1 - M_paste)`)
     so pixels outside the paste region are bit-identical by
     construction, and run `scripts/hero_gates.py` with
     `--parent` and `--edit-mask` to verify non-regression.
   - Do NOT assume a binary mask persists into later
     `previous_interaction_id` turns. Pass the `base_image`
     and `mask` parts explicitly on every masked turn unless
     persistence has been verified for that exact session.
   - Official two-step route from a mask-edited 2K plate to
     4K: run `task: "upscale"` on the mask-edited result
     (section 13.8.5), omitting all `BASE_IMAGE`/`MASK`
     metadata and text.

#### 13.8.4 Soft masks, visual markup and multi-reference cues

1. Soft masking (prose or drawn markup on a copy of the image)
   is Google's recommended default when surrounding lighting,
   reflections and cast shadows must adjust naturally, or
   when editing above 2K. Semantic template:
   "Using the provided image, change only [specific element]
   to [new description]. Keep everything else in the image
   exactly the same, preserving the original style, lighting,
   and composition."
2. Visual markup disambiguation: draw a bold coloured box,
   circle or arrow on a COPY of the frame. Either edit the
   marked image directly with an instruction to remove the
   markup completely, or pass Image 1 = clean original and
   Image 2 = marked copy and write explicitly: "Image 1 is the
   clean original photo. Image 2 has a red box marking where
   [change] should happen. Produce Image 1 with only that
   change and no red box or markup." Prefer this over bare
   numeric percentages, which models treat as weak hints.
3. Layout sketches and scene-relative anchors: pair target
   geometry with a labelled layout sketch (explicitly
   labelled "LAYOUT SKETCH ONLY — do not reproduce its lines
   or labels in the photograph") and scene-relative prose
   ("about half the visible window pane height", "its base on
   the same desk line"). Bare numeric percentages alone are
   prohibited as the sole size instruction.
4. Multi-reference roles: Nano Banana 3 accepts up to 14
   input images (recommended maximum; up to 10 object
   references with high fidelity). Give each image an
   explicit role in the text prompt ("Reference 1 is the
   scene to edit; Reference 2 locks the appliance design
   only; Reference 3 is a layout sketch only"). Never leave
   reference roles implicit.
5. High-fidelity detail preservation template: describe the
   preserved features explicitly inside the edit request
   ("The cuboid's matte-black finish, horizontal slot grille,
   full flat lid including its back corner, tiny unlit amber
   LED pin-light, and its 60–70% front / 30–40% side hero pose
   remain completely unchanged"). Combine with positive
   semantic negatives ("an empty desk surface with clean
   continuous wood grain to the bottom edge") rather than
   long lists of "no X".

#### 13.8.5 Direct upsampling (`task: "upscale"`) — native finish

1. Finish approved plates to 4K with DIRECT UPSAMPLING, not a
   "recreate this at 4K" prompt edit. Prompt-based 4K
   recreation re-renders pixels and caused painterly skylines
   and chopped lids (`?v` trials on 31 December 2026). Direct
   upsampling enlarges while preserving composition and
   aspect ratio, and writes its own detail-enrichment prompt
   (or reuses the previous turn's generation prompt when
   chained via `previous_interaction_id`).
2. Exact request contract on `gemini-nano-banana-3`:
   - `generation_config: {"image_config": {"task": "upscale"}}`.
   - `response_format` sets `"4K"` (or `"2K"` / `"8K"`) with
     `mime_type` `"image/png"`, and `generation_config` sets
     `image_config.task` to `"upscale"`:

   ```json
   "generation_config": {"image_config": {"task": "upscale"}},
   "response_format": {"type": "image", "image_size": "4K",
                       "mime_type": "image/png"}
   ```

   Default `image_size` when omitted is `"2K"`; custom
   `WIDTHxHEIGHT` targets are NOT accepted for upsampling
   (HTTP 400).
   - Input is EITHER image-only `input` (1 to 14 image parts,
     NO text part) OR `previous_interaction_id` pointing to
     the approved prior generation turn (omit `input`
     entirely or pass only image parts).
   - Including ANY user text with images returns HTTP 400.
     Omit `aspect_ratio` in both `response_format` and
     `image_config` (setting it returns HTTP 400). Omit
     `system_instruction`, `tools` (search grounding is
     rejected), and `BASE_IMAGE`/`MASK` annotations.
     `thinking_level` is accepted and ignored (billed at 0
     thinking tokens). Timeout >= 300 seconds.
3. Input bounds and output dimensions:
   - Inputs: each side 16 to 16,384 pixels, total area <=
     `8192x8192` (~67.1 MP), aspect ratio between 1:8 and 8:1.
   - Preserves the input aspect ratio. Output resolution
     follows input pixel area (patches of 32x32 px):
     - Requesting `"4K"`: inputs above 2,048 patches of 32x32
       px (~2.1 MP, e.g. `2720x1530`) scale by 2x (so a
       `2720x1530` 2K plate upscales to `5440x3060` 4K); inputs
       up to 2,048 patches scale by 4x (e.g. `1344x756` 1K is
       `42 * 23 = 966` whole 32x32 patches = 1.016 MP, which is
       <= 2,048 patches, so at `"4K"` it scales 4x to
       `5376x3024`).
     - Exact canonical mapping: `2720x1530` (2K 16:9) at `"4K"`
       -> `5440x3060`; `1344x756` (1K 16:9) at `"4K"` ->
       `5376x3024`; `1530x2720` (2K 9:16) at `"4K"` ->
       `3060x5440`. ALWAYS read the returned `PIL.Image.size`
       and confirm exact aspect ratio and dimensions before
       use. Convert to the scene's required master size
       (`5376x3024` or `5440x3060` desktop; `1530x2720` mobile
       via a `"2K"` 9:16 native plate or Lanczos downscale)
       only with an exact Lanczos resize after verifying no
       crop or stretch.
   - `8K` minimum input: an input for `"8K"` MUST already be
     at least 2K-class (more than 2,048 patches of 32x32 px or
     a long side >= 4,096 px); 1K inputs return HTTP 400 (go
     1K -> 2K -> 8K, not 1K -> 8K).
   - Billing: each upsampled input image bills 1,120 input
     tokens; output bills at the actual decoded output tier
     (1K = 1,120 tokens, 2K = 1,680, 4K = 3,780, 8K = 11,340).
4. After every direct upsample, re-measure `hw_box`, `hw_led`
   (and `desk_scr`/`desk_box` where relevant) from the 4K
   pixels, re-run all numeric gates and non-regression
   metrics against the approved 2K checkpoint (mullion x
   positions, skyline geometry, top/bottom bands), and inspect
   100% crops. Never waive gates on the 4K output because the
   2K checkpoint passed.
5. Mandatory cheap-draft-first workflow (operator decision,
   1 January 2027). Composition is explored and refined at
   cheap resolutions BEFORE any expensive high-resolution
   render is bought:
   - Stage 1 — 1K draft loop (composition lock): run initial
     drafts and conversational `previous_interaction_id`
     refinements at `"image_size": "1K"` (`1344x756` on
     desktop 16:9 — exact logical gate space — or `756x1344`
     on mobile 9:16) with `thinking_level: "minimal"` or
     `"medium"`. At $0.0336 per 1K output (plus ~$0.00168
     input and minimal thinking tokens), ten 1K turns cost
     roughly the same as two or three 4K renders. Use 1K for
     camera framing, skyline closeness and glow restraint,
     mullion positions, glass reflections, dark text zone,
     top/bottom border behaviour and approximate cuboid
     pose. Measure `hw_box`/`hw_led` directly in logical
     coordinates on the 1K output (`1344x756` is literally
     the desktop logical space, so pixel values equal
     logical values without scaling).
   - Stage 2 — targeted refinement (1K masks, optional 2K
     pose/material pass): run fine local hard-mask fixes
     (desk lip, small edge blemish, mullion-tower overlap)
     at 1K or on small crop bases. Remember both bounds on
     every mask `BASE_IMAGE`: each side must stay within
     roughly `512x512` to the 2K pixel budget (about 4.2 MP)
     with aspect ratio between 1:8 and 8:1 — never crop a
     mask base narrower or shorter than 512 px.
     Only when lighting, material grain or pose nuance
     needs more latent detail may the session run one 2K
     (`"image_size": "2K"`, `2720x1530`) refinement step via
     `previous_interaction_id` — because Nano Banana 3 does
     NOT re-lock prior pixels on a size change (the new tier
     re-renders), a 2K refinement must itself pass code
     gates, box/LED remeasurement and pairwise critic review
     against the approved 1K checkpoint before it becomes a
     new checkpoint `M_k`. Never assume 2K is "just a bigger
     version" of the 1K draft.
   - Stage 3 — one expensive native-resolution finish, ONLY
     after the operator approves (or two independent critics
     accept and the operator signs off on the checkpoint):
     from the FINAL approved checkpoint turn's
     `interaction_id` — which may belong to a 1K or a 2K
turn because `task: "upscale"` accepts both — at
     `"4K"`, run direct
     upsampling (`task: "upscale"`, `image_size: "4K"`,
     `mime_type: "image/png"`, NO text, NO `aspect_ratio`) to
     produce the high-detail 4K master (`$0.1134` at 4K).
     `task: "upscale"` is composition-preserving, which is
     exactly why the composition is finished cheaply at 1K
     first and handed to `"upscale"` rather than re-prompted
     into a fresh 4K generation. Never run a prompt-based
     `"image_size": "4K"` text/image edit as the default
     finish: that re-renders the composition at 4K prices
     and can regress pose, skyline or glass.
   - If the 4K direct upsample itself drifts locally (soft
     window lights, softened cuboid edge, lost reflection),
     do NOT restart 4K composition from scratch: either
     repeat `task: "upscale"` once from the approved
     checkpoint, or apply a small local correction on a
     <=2K crop of the 4K master and paste it back into the
     4K frame through a feathered mask (never a full-frame
     4K edit). Re-measure `hw_box`/`hw_led` on the final
     4K pixels regardless.

#### 13.8.6 Alpha transparency, cutouts and layer decomposition

1. Object segmentation / RGBA cutouts (`gemini-nano-banana-3`
   on `v1beta`, `response_format` with `type: "image"`,
   `background: "transparent"`, `mime_type: "image/png"`):
   - Use to extract the approved cuboid onto transparent RGBA
     at its original canvas position and scale:
     "Segment and extract only [cuboid description] onto a
     transparent background. Keep the object at its original
     canvas position, scale, lighting and edge detail. Remove
     all other objects, shadows on the counter, and
     background." Specify canvas-aligned placement when
     re-compositing (otherwise default cutouts can be
     centred). Can also be chained via
     `previous_interaction_id` — Google documents that for
     stateful follow-up edits you pass that identifier
     instead of re-uploading bytes — to edit a transparent
     asset while keeping alpha.
   - Why this is binding for box sizing: it replaces
     hand-drawn polygon mattes that chopped the lid's back
     corner (lesson of `canary_stageB_composite_4k.jpg`).
     Placing the RGBA cutout at the exact target width,
     height, centre-x and bottom-contact row in code satisfies
     numeric size/position gates deterministically; pair
     with a masked Nano Banana harmonisation pass over the
     cuboid + contact-shadow region so the pasted cutout does
     not read as a cut-out (a failure of early Stage A
     composites).
   - Alpha handling: compute tight bounding boxes with
     `alpha < 16` treated as empty (trace alpha 1–5 pixels
     exist); inspect min/max alpha (an RGBA image can still
     have all-255 alpha); avoid mentioning "checkerboard" or
     "white/black background" in transparency prompts (model
     paints grey squares or fringes); combine `background` set
     to `"transparent"` only with `mime_type` `"image/png"`
     (`image/jpeg` returns HTTP 400); glass, smoke and soft
     shadows have semi-transparent alpha (alpha stores
     coverage, not refraction).
2. Layer decomposition (`gemini-nano-banana-3` on `v1beta`):
   - Splits a scene into 3 to 6 full-canvas RGBA PNG layers in
     one request: Layer 0 (first returned image) is the
     inpainted background with foreground subjects removed
     and filled in; Layers 1..N are isolated foreground
     subjects/props on transparent backgrounds at their
     original canvas positions and scales.
   - Settings: `generation_config` sets `thinking_level` to
     `"high"`, `response_format` sets `mime_type` to
     `"image/png"` and `aspect_ratio` matching the source,
     and OMIT `response_format.background` (or set `"auto"`).
     Setting `background: "transparent"` forces transparency
     on Layer 0 as well — a common failure. Name each layer
     explicitly in the prompt ("separate the background room
     and window, the matte-black cuboid on the desk, and any
     other foreground props into separate layers"). Timeout
     >= 300 s (use `background: true` + `store: true` for
     very long runs and poll `interactions.get`).
   - Multi-image return: read ALL `image` blocks from
     `steps` `model_output` entries in order, not just
     `output_image`. Layer decomposition is single-purpose;
     only `task: "svg_layering"` is strictly single-turn
     (never multi-turn chained), whereas layer decomposition
     supports stateful follow-ups (for example editing
     `layer_0` in a follow-up while keeping foreground RGBA
     layers untouched and alpha-compositing them back in
     z-order).
   - Layer 0 non-regression caveat: Layer 0 is regenerated
     across the whole frame, so untouched pixels outside
     removed objects can shift. When byte-exact background
     preservation is required, keep the original frame and
     blend Layer 0 in ONLY inside a dilated mask of the
     removed foreground objects, then verify with
     `scripts/hero_gates.py` `--parent` / `--edit-mask`.
3. Promptable dense visual perception (instance segmentation
   RGB maps, monocular metric depth maps and camera-space 3D
   surface normal maps) is available on Nano Banana 3
   (`thinking_level: "high"`). It MAY be used to generate
   initial segmentation masks or verify cuboid orientation
   (surface normals distinguishing front and side faces),
   but automated numeric gates from `scripts/hero_gates.py`
   remain the source of truth unless a perception-derived
   measurement is itself validated by code.

#### 13.8.7 Grounding, watermarks, pricing and local session log

1. Grounding with Google Search (`tools: [{"type": "google_search"}]`)
   is supported on Nano Banana 3 (Web and Image Search;
   5,000 free search queries/month shared across Gemini 3+
   models then $14 per 1,000 queries; Image Search grounds
   visual references, not real-world images of people).
   Grounding tools MUST NOT be sent with `task: "upscale"`,
   `task: "svg_layering"` or `system_instruction` on upscale.
   Explicit context caching, custom function declarations,
   URL context, code execution and fine-tuning are NOT
   supported on `gemini-nano-banana-3`.
2. SynthID watermark: every generated or upsampled image
   includes Google's invisible SynthID watermark. Keep
   lossless PNG between turns and chain via
   `previous_interaction_id` or full step history so images
   are not repeatedly re-encoded or stripped of context.
3. Google direct Paid Tier pricing (verified 1 January 2027):
   - Input tokens: $1.50 per 1M tokens ($0.00168 per image at
     1,120 input tokens; `mediaResolution: "high"` default).
   - Image output tokens: $30.00 per 1M tokens — $0.0336 per
     1K image (1,120 tokens), $0.0504 per 2K image (1,680
     tokens), $0.1134 per 4K image (3,780 tokens; published
     summary rounds to $0.113), $0.3402 per 8K image (11,340
     tokens).
   - Text and thinking tokens: $7.50 per 1M tokens. This is
     why `thinking_level: "minimal"` for local patches keeps
     iterative loops cheap (thousands of thinking tokens at
     $7.50/1M add fractions of a cent, whereas blind `high`
     loops at 2K/4K cost much more). Batch API is 50% cheaper
     ($15/1M image output) but is asynchronous and MUST NOT
     be used for interactive multi-turn iteration.
4. Session and checkpoint persistence (binding, strengthened
   1 January 2027 by `AGENTS.local.md` policy 6):
   Operator standing rule: "When working on images I want you
   to take note of all of the session details so that work can
   continue later at a different time." Every image session
   MUST maintain BOTH a machine-readable `session.json` AND
   a human-readable `HANDOVER.md` (in the session folder under
   `~/.cache/heathandcity-hero-assets/sessions/`, with its path
   and current status also noted in `docs/HERO_VIDEO_PIPELINE.md`
   or a committed `docs/` handover so a new session finds it
   from the repository). `HANDOVER.md` and `session.json` MUST
   be updated after EVERY paid API call, local composite, gate
   run, critic round and operator feedback — never left to the
   end of the session and never held only in chat context.
   They MUST record: total spend (per call and running total,
   tokens and USD); every `interaction_id` and parent
   `previous_interaction_id` with branch lineage; verbatim
   prompts and exact `response_format`/`generation_config`;
   reference image paths, roles, URLs and licences; mask
   paths, dilation and feather values; deterministic crop/
   placement transforms; checkpoint file paths and SHA-256
   hashes; gate config JSON + hash and exact pass/fail
   measurements (never hiding failing gates); critic votes
   and caveats per round; operator feedback verbatim with
   decisions; working-tree code/script changes and running
   preview servers; and an explicit "NEXT STEPS TO RESUME"
   block. A new session MUST read `HANDOVER.md` and
   `session.json` first and verify master hashes before
   continuing from recorded checkpoints.
   Session directory layout (example):
   `~/.cache/heathandcity-hero-assets/sessions/`
   holds per-session folders and a top-level `LATEST_HANDOVER.md`
   pointer updated on every pause or checkpoint.
   Per-call session directory:
   `~/.cache/heathandcity-hero-assets/sessions/<scene>-<date>/`)
   so a fresh session or compacted context can resume the
   EXACT Nano Banana conversation and rule history:
   - `session.json` holding scene and plate role, model
     (`gemini-nano-banana-3`), endpoint, key file path (path
     only, never the key value) and root `interaction_id`,
     plus an ordered list of turn records. Each turn record
     stores: `turn_index`, `interaction_id`,
     `parent_interaction_id`, `checkpoint_id`,
     `parent_checkpoint`, `role` (`"conversation"`,
     `"mask_edit"` or `"upscale"`), prompt verbatim,
     `response_format`, `generation_config`, input image
     paths and roles, mask paths with dilation and feather
     values, output PNG paths and pixel sizes, token usage
     (input, cached, thought and image output tokens) with
     computed USD cost, and HTTP status or error if any.
   - Immutable checkpoint directory storing `M0.png`,
     `M1.png`, …, each approved checkpoint's measured
     `hw_box` / `hw_led` / `desk_box` / `desk_scr`, frozen
     `gate_config.json` and its `gate_config_hash` from
     `scripts/hero_gates.py`, and pairwise critic records.
   - Persist state immediately after each API response
     (atomic write via temporary file + rename) BEFORE
     running gates or critics, so an interrupted run never
     loses an `interaction_id` and never orphans a paid
     result.
5. Non-regression and promotion remain unchanged and
   binding: `previous_interaction_id` improves instruction
   and history retention, but a conversational turn without a
   hard mask still redraws pixels. Therefore:
   - One variable changed per turn; failed attempts branch
     again from checkpoint `M_k`, never from a rejected
     candidate's `interaction_id` (when retrying from an
     earlier branch point, pass the `interaction_id` of the
     APPROVED checkpoint turn `M_k` as `previous_interaction_id`,
     NOT the rejected child's ID — this is a key branching
     benefit of server-side state). Record which checkpoint
     `interaction_id` each candidate forked from in
     `session.json`.
   - Frozen code gates (`scripts/hero_gates.py` with the
     plate's calibrated `text_zone_roi` and box target ROI
     configured and hashed) run before critics; never loosen
     a threshold mid-loop.
   - Two independent critic ACCEPTs (photographic realism and
     brand fit per rule 13.7.2) plus pairwise
     champion-vs-challenger promotion (ties/flips keep the
     incumbent) before presenting any candidate to the
     operator, who must approve the specific candidate before
     any master is installed, committed or pushed.

#### 13.8.8 Hard anti-drift multi-turn guardrails (code-enforced, 1 January 2027)

Operator instruction (1 January 2027), after V6–V8 abandoned
multi-turn history by pasting RGBA cutouts in Python and running
standalone unchained `mask-edit` calls: *"How can we drift away
from the multi-turn features! That is the whole point of the
exercise. How can we put in guardrails to prevent this from
happening again?"* Policy prose alone failed; the guardrails
below are enforced in code and bind every session and subagent
(`AGENTS.local.md` policy 7).

1. Single runner entry point. All model API calls for hero
   plates MUST run through `scripts/nb_hero_session.py`
   against `https://generativelanguage.googleapis.com/v1beta/interactions`
   with model `gemini-nano-banana-3`, `store: true` and a
   dedicated session `--out-dir`. Never write ad-hoc Python
   scripts that call the API directly or bypass `session.json`.
2. Runner-enforced chaining (`enforce_multi_turn_guardrails`,
   runs under the session lock BEFORE any HTTP request):
   - Non-root `converse` and `upscale` calls without an explicit
     `--previous-interaction-id` automatically inherit
     `session["active_approved_interaction_id"]` (auto-chaining).
   - `previous_interaction_id` pointing to any turn in
     `session["rejected_interaction_ids"]` raises `ValueError`
     (zero network spend) — rejected candidates can never be
     branched from. Mark rejected turns with
     `python3 scripts/nb_hero_session.py reject --out-dir <DIR> --interaction-id <N_or_ID> --reason "<why>"`
     and set the approved parent branch point with `approve`.
   - Standalone `mask-edit` or `cutout` after Turn 1 without
     chaining raises `ValueError` unless `--allow-standalone-reason`
     is explicitly passed (logged and treated as reference-asset
     extraction only, never a candidate).
   - External / unknown `previous_interaction_id` values not
     present in `session.json` also raise `ValueError` unless
     explicitly justified (logged as a fork).
3. No Python pixel compositing on candidates. A candidate
   plate MUST be the exact byte-for-byte PNG saved by
   `nb_hero_session.py` from an HTTP 200 model response. Using
   PIL/NumPy/cv2 to paste a cutout, draw synthetic Gaussian
   shadows, splice shadow bands from another render, or
   composite multiple candidates outside the model is
   prohibited. All visual edits — lighting, shadows, box size,
   grille detail, LED placement, background brightness,
   reflection strength — MUST be requested through chained
   `converse` soft-mask prompts (or visual-markup reference
   images passed via `--ref-image` on a chained `converse`
   turn). Hard binary `mask-edit` may be used only for tight
   non-lighting object patches within a chain, and the result
   for presentation must be a `conversation` turn output.
4. Pre-presentation lineage + critic gate (MUST PASS before
   showing the operator):
   - Every critic vote is recorded on the exact candidate PNG
     hash:
     `python3 scripts/nb_hero_session.py record-critic --out-dir <DIR> --target-image <PNG> --critic-session-id <SUBAGENT_SESSION_ID> --critic-role "<ROLE>" --verdict ACCEPT|REJECT --reason "<summary>"`
   - Lineage checker:
     `python3 scripts/verify_hero_lineage.py --candidate <PNG> --session-dir <DIR>`
     Exits 0 ONLY if: candidate SHA-256 matches an unmodified
     logged `conversation` output; `previous_interaction_id`
     chain traces back to root with no rejected turns, broken
     links or model mixing; and >=3 distinct `critic_session_id`s
     have `ACCEPT` with zero `REJECT` on that exact hash.
   - Never bypass this checker, never edit `session.json` by
     hand to fake hashes or votes, and never crop/save a new
     filename of an existing image thinking it counts (resizing
     or re-saving changes its SHA-256 hash, which the checker
     detects and blocks).

#### 13.8.9 Automated box, pose, LED and strict-lip gates

1. `scripts/hero_gates.py` now implements code-measured box,
   pose and LED gates inside `evaluate()`, merged cleanly over
   `DEFAULT_CONFIG` via `merge_config()`:
   - Unconfigured callers keep exact `DEFAULT_CONFIG` keys and
     the legacy `1.0.0` hash `51a8cd5e67c73448`.
   - `--config` partial JSON merges over defaults (never raises
     `KeyError` on omitted keys) and rejects unknown top-level
     keys or unknown `box_target` keys with `ValueError` so
     typos fail loudly.
   - Optional config keys: `box_target_roi` (normalised
     `[x0,y0,x1,y1]` search window framing the cuboid clear of
     bright flanking window grids), `box_target` (dict of bands
     `[min, max]` for `w_pct`, `h_pct`, `cx_pct`, `top_pct`,
     `bottom_pct`), `pose_front_share_range` (`[0.60, 0.70]`),
     `led_inside_box_required` (bool). When active on a 16:9
     desktop plate, rulebook minimums (`w_pct >= 14`,
     `h_pct >= 14`, `cx_pct` 48.5–51.5, `bottom_pct` 78–89)
     are checked automatically alongside `box_target`.
   - `box_target_roi` MUST be drawn inside the central pane so
     bright background windows outside the cuboid do not win
     Sobel gradients (if `w_pct` reads wildly larger than the
     visible box, the search ROI included a bright window or
     mullion — tighten the ROI and re-measure on a NEW gate
     config version, never edit thresholds of a frozen one).
2. Strict interior bottom-lip gate: standard `bottom_lip` only
   compares the mean of the bottom 20 rows against rows 40–60
   above, which missed a dark lip stripe at rows 729–739 under
   a bright repainted bottom strip (`CAND_N1plusBox_v1` lesson,
   1 January 2027). Setting `bottom_lip_inner_min_ratio`
   (recommended `0.75`) and `bottom_lip_scan_rows` (`40`) in the
   plate's frozen config additionally requires EVERY row in
   the bottom 40 rows to hold luminance at or above 75% of the
   clean reference band `[h-52, h-36)`. New gate configs for
   plates MUST enable `bottom_lip_inner_min_ratio`.
3. Session runner: `scripts/nb_hero_session.py` implements
   stateful `converse`, native `mask-edit`, `cutout` and
   `upscale` on Google direct with `fcntl.flock` per session
   directory (serialises concurrent invocations so
   `turn_index` and `session.json` never collide), key read by
   path from `~/vunderland/keys/google.txt` (never printed or
   logged), atomic `session.json` persistence and immediate
   stop on HTTP 402 or 429.
4. Remaining measurement discipline: `pose_front_share` and
   `front_share` come from Lab silhouette bottom-vertex
   analysis — always cross-check on the 100% / 2x appliance
   crop (section 3, rules 11–13) and draw the magenta `hw_box`
   and cyan `hw_led` overlay before acceptance (section 11),
   never trusting exit code 0 alone without visual overlay
   confirmation.

---

## 12. Cross-scene proportion, single-LED and on-object ROI rules (2 Jan 2027)

**Rule 1 — Multi-landmark CV proportion verification with yaw awareness.**
Operator instruction (verbatim): *"Once finished do the same anylsis on the
other devices and fix any ratio issues."* Following the Lease Archive
(`hampstead-garden`) audit, the same native-pixel edge-detection audit ran on
`city-office` , `canary-wharf-night` , `mayfair-evening` and
`harley-street-clinic` . Never judge proportions from declared `box` tuples, 2D
bounding `W/H` alone, or hand-guessed verticals that latch onto LED grooves or
grille ribs. Combine: (a) front body height below parting seam divided by
front-face width (`Hb/Wf`), (b) interior planar-feature ratios on one plane
(City vent grille black-slit envelope `H/W` , Canary louvre `H/W` , Harley
`Hb/W_outer` ), and (c) front-plane homography rectification with focal
sensitivity (`f` 800–3500 logical px — AI lids often fail rectangle closure, so
weight front-plane ratios over lid `D/W` ). Oblique yaw compresses projected
`Wf` and inflates `Hb/Wf` while `Hb/W_outer` stays constant — never regenerate a
plate for yaw-only differences, and never restyle clean product finishes.

**Rule 2 — Per-scene audit outcomes and canonical ratios.**

- `city-office` : canonical `Hb_seam/Wf` 0.237 (`M-A1`) and 0.238 (`D-A2`),
  grille black-slit `H/W` 0.440–0.466. Desktop A1/A2 clean (not regenerated).
  Prior live mobile Act 2 was an outlier (`Hb_seam/Wf` 0.275, grille `H/W`
  0.534). Replaced with `city-prop-mob-a2-v2-2027-01-02` `turn02` (SHA-256
  `b373a34aa5e670af0adaa5320259a0e325b6fa1cf53e010de30a4504bd8d5105` , chain
  `1 → 2` ): `MOB_BOX` `(523.5, 1027.0, 733.5, 1097.0)` , `MOB_LED`
  `(560.12, 1081.09)` (bead above power button), `MOB_SCR`
  `(217.41, 865.69, 508.45, 1013.93)` unchanged; mobile `?v=50` (`?v=32`
  superseded), desktop stays `?v=38` .

- `canary-wharf-night` : all four master PNGs match (`H_seam/W` desktop
  0.472/0.468, mobile 0.514/0.504) — do NOT regenerate Canary masters. Stale
  `mob_hw_box` `(149.22, 888.92, 588.99, 1181.44)` sat 33 logical px left of and
  51 px above the true chassis on window mullions, causing `LOCAL AI` to overlap
  the box: corrected to `(182.0, 940.0, 589.0, 1166.0)` with
  `ACT1_MOBILE_BOX_TOP_MP4` `671.43` (exact `round(940.0*960/1344, 2)` ). Mobile
  rebuilt `--mobile-only` to `?v=51` (`?v=39` superseded for mobile); desktop
  `?v=37` untouched.

- `mayfair-evening` : proportions clean once wide-angle yaw is accounted for
  (`D-A1` left/right heights 170/149 px explains apparent height difference at
  telephoto `f≥1800` grids where AI lid homographies fail closure by >700 px).
  Do not regenerate Mayfair masters on telephoto-grid `D/W` figures. Live
  `?v=36` desktop and `?v=46` mobile unchanged; only `ACT2_KEYBOARD_MOUSE` ROIs
  recalibrated.

- `harley-street-clinic` : `Hb/W_outer` is 1.51, 1.50, 1.44 and 1.57 across
  D-A1, D-A2, M-A1, M-A2 — one slender tower chassis (`Hb/Wf` variation is yaw).
  Genuine defect on old live mobile Act 2 (`?v=45`): two baked amber lights
  (extra dot at logical `(544.0, 1067.4)` on cream panel plus groove LED at
  `(564.6, 1068.0)` ) with `mob_led` `(544.0, 1064.0)` firing on the extra dot.
  Fixed with `harley-ledfix-mob-a2-2027-01-02` `turn03` (SHA-256
  `4cdc11635fba30c85a5d0b1537d0fe06a53e459e09467462391c8897709362f0` , chain
  `1 → 2 → 3` ): one round warm-amber groove bead at `mob_led`
  `(564.28, 1067.93)` , `mob_box` unchanged `(506, 961, 571, 1080)` ,
  `ACT1_MOBILE_BOX_TOP_MP4` unchanged `529.41` . Mobile rebuilt `--mobile-only`
  to fresh `?v=49` ; desktop `?v=44` untouched.

**Rule 3 — Exactly one LED bead and exact `led` placement.** Each appliance must
carry one LED matching its siblings' placement and round bead shape (Harley:
right vertical groove, cream panel blank; City: tiny bead above power button).
Count warm clusters (`R−B > 55–60`, `R > 110` ) inside the appliance body on
native pixels to prove count = 1. Measure `led` on the bright bead centroid and
verify with a crosshair `read` crop — never on a power-button rim glint or an
extra baked dot.

**Rule 4 — On-object `ACT2_KEYBOARD_MOUSE` ROIs.** `ACT2_KEYBOARD_MOUSE` is
consumed only by `verify_hero_image_consistency.py` (never by film rendering),
so recalibrating ROIs requires no MP4 rebuild. Prior ROIs had false passes
(`mouse` on keyboard numpad/key edges on City mobile, Mayfair and Harley; City
desk `keyboard` on wood/coaster; Canary mob `wood_ref` on stand base). Enforced
offline in `check_act2_keyboard_and_mouse_rule` : (a) `keyboard` , `mouse` and
`wood_ref` all inside frame, **pairwise disjoint** and disjoint from `box` and
`scr` (`wood_ref` included); (b) honest `min_mouse_contrast` floors calibrated
on smooth mouse bodies (micro-contrast ~17–31 vs keys 40–80 and wood 8–17); (c)
`min_mouse_vs_ref_ratio` (default `1.2` ) requiring
`mc >= rc * min_mouse_vs_ref_ratio` so a `mouse` ROI on bare wood fails. Verify
every ROI set with `read` on annotated native-pixel overlays.

**Rule 5 — Preventing `--ref-image` background pull on room-preserving
`converse` edits.** Passing a full-frame Act 1 photograph as a second
`--ref-image` when editing an Act 2 room pulls Act 1's skyline/sky into Act 2's
window (observed on City v1 `turn02` : sky MAE 42.9 vs live — rejected and
`reject` ed). Instead: root Turn 1 on the exact live Act 2 master at
`thinking: high` ; pass only an isolated device-on-neutral-grey reference card
via `--ref-image` (no background sky); instruct the model explicitly to keep
sky/clouds/buildings/monitor/stand/cup/keyboard/mouse/desk identical to Turn 1;
and gate native MAE outside a padded target box (< 1.5 MAE and 0% of pixels
Δ>25, upper-sky MAE < 2) before requesting critic votes.

**Rule 6 — URL tag bump completeness and geometry locks.** In `index.html` ,
update `srcset` , `<source src>` and `SCENES` `mobilePoster` /`mobileVideo` for
every rebuilt mobile film, and update `js/app.js` `fallbackScene` mobile URLs
(aligning fallback desktop to live tag) without extra script-tag bumps. In this
release: City mobile `?v=32 → ?v=50` , Canary mobile `?v=39 → ?v=51` , Harley
mobile `?v=45 → ?v=49` ; desktop `?v=38` /`?v=37`/`?v=44` unchanged;
`js/app.js?v=20270102k` bumped once. `check_cross_scene_mobile_geometry_locks`
in `verify_hero_image_consistency.py` now locks City `MOB_BOX` /`MOB_LED`,
Harley `mob_box` /`mob_led` and Canary `mob_hw_box` /`mob_hw_led` to these
CV-audited values within ±0.6 logical px.
**Rule 7 — Mobile smooth-zoom anti-aliasing (mandatory Lanczos pre-filter +
supersample).** Operator report (verbatim): *"On some of the mobile images for
the devices I can see 'tears' or jagged edges on diagonal lines on the edges of
the devices"*, *"I can see this on the canary wharf device"* and *"And the
garden background where the door are open"* (Lease Archive mobile Act 1 open
Crittall door garden). Both scenes with mobile `smooth_zoom`
(`canary-wharf-night` and `hampstead-garden`) used `_crop_resize_float`
calling `Image.transform(AFFINE, BICUBIC)`. Pillow's `Image.transform`
point-samples at each output pixel centre without
area footprint averaging and does **not** support `Resampling.LANCZOS` — when
minifying `1530×2720`
masters to `540×960` (factor `2.83×` at push start), smooth diagonal lines break
into
blocky staircase 'tears' (verified by 4× NEAREST crops of decoded MP4 frames,
not present in native masters). Equally important:
`Image.resize(size, LANCZOS, box=(float...))` **truncates `box`
bounds to integers** internally (verified by `0.1 px` box shifts producing zero
sub-pixel movement for 10 steps), so using `resize(box=...)` for push-in would
re-introduce
pixel-quantised judder and lateral wobble. - MUST for every mobile `smooth_zoom`
call
(mobile Act 1 push-in and mobile Act 3 zoom on `smooth_zoom` scenes): call
`_crop_resize_float(..., anti_alias=True)`. That
path (1) pre-filters the master once to half size via Pillow C `LANCZOS`
(`_get_half_lanczos_master`,
cached thread-safely on `im.info`), (2) runs the exact float affine BICUBIC
matrix
into a `2×` supersampled target (`2*out_w × 2*out_h` = `1080×1920`) with pure
magnification (`scale >= 1.2×`
from the half-size plane — impossible to alias) and calibrated phase offset
`tx = vx0/2`, `ty = vy0/2` (`0.000 px` phase error measured on step edges), and
(3) downsamples 2×
with `LANCZOS` to `(out_w, out_h)`. Base crops are pure functions of float crop
window and
pre-warmed on `ThreadPoolExecutor(max_workers=4)` into `mob_aa_base_cache` in
the main thread, keeping compositing strictly
sequential and deterministic. - Desktop `smooth_zoom` keeps `anti_alias=False`
(unchanged behaviour;
desktop films are not rebuilt by a mobile-only AA change). Masters, `box`
constants, `mob_hw_box`, `ACT1_*_BOX_TOP_MP4` headline maps and frame
counts/durations are untouched
by AA-only re-renders — verified by `verify_hero_image_consistency.py` (headline
sync diff `0.00`, wobble
check PASS) and the new offline gate `check_mobile_smooth_zoom_anti_alias`
(checks `anti_alias=True` call sites and runs a
synthetic 24° diagonal on a `1530×2720` image requiring `anti_alias=True` RMS
deviation `< 65%` of
non-AA: measured `0.043` px vs `0.123` px). - Reference values for this AA
release
(2 January 2027): Canary mobile `?v=54` (was `?v=51`, desktop `?v=37` unchanged)
—
`hero-canary-wharf-mobile.mp4` **715,637 bytes**, duration **9.791667 s**,
`mob_crf` 26, poster **90,786
bytes**; Hampstead mobile `?v=55` (was `?v=48`, desktop `?v=47` unchanged) —
`hero-hampstead-garden-mobile.mp4`
**1,566,673 bytes**, duration **9.500000 s**, `mob_crf` 20, poster **127,796
bytes**. `js/app.js` script tag `?v=20270102l` (script content unchanged). All
master PNGs
unchanged (SHA-256 verified against pre-build snapshot).
