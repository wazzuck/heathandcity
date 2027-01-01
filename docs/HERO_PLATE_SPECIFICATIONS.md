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
| `city-office` | `city_office_hw_hero_4x.png` | `city_office_hw_mob_4x.png` | `city_office_desktop_4x.png` | `city_office_mobile_4x.png` | To be completed |
| `canary-wharf-night` | `canary_wharf_night_hw_hero_4x.png` | `canary_wharf_night_hw_mob_4x.png` | `canary_wharf_night_desktop_4x.png` | `canary_wharf_night_mobile_4x.png` | Act 1 desktop specified (§4); others to be completed |
| `hampstead-garden` | `hampstead_garden_hw_hero_4x.png` | `hampstead_garden_hw_mob_4x.png` | `hampstead_garden_desktop_4x.png` | `hampstead_garden_mobile_4x.png` | To be completed |
| `mayfair-evening` | `mayfair_evening_hw_hero_4x.png` | `mayfair_evening_hw_mob_4x.png` | `mayfair_evening_desktop_4x.png` | `mayfair_evening_mobile_4x.png` | To be completed |
| `harley-street-clinic` | `harley_street_clinic_hw_hero_4x.png` | `harley_street_clinic_hw_mob_4x.png` | `harley_street_clinic_desktop_4x.png` | `harley_street_clinic_mobile_4x.png` | To be completed |

Current builder constants for every plate live in
`scripts/build_hero_demo.py` (`TWO_SHOT_SCENES`, Act 1) and
`scripts/hero_scenes.py` (`NEW_SCENES`, Act 2), with `city-office`
Act 2 constants in `scripts/build_hero_demo.py`. An entry is not
complete until its measured current values are copied here.

---

## 4. `canary-wharf-night` — Act 1 desktop hero

Status: specified 31 December 2026; box-size target (field 7b)
and front-mainly hero angle (field 3, corrected same day)
confirmed by the operator on 31 December 2026. Stage A trial
failed its inspection (field 10). The FLUX plate installed
on 31 December 2026 was reverted on operator review the
same day; the shipped master is unchanged and the view must
be replaced by a real photograph (field 10 outcome).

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
   subtle pinpoint profile (`led_glow_style: "pinpoint"` in
   `scripts/build_hero_demo.py` for canary desktop Act 1):
   tiny warm amber point with a small local aura, removing
   the big whole-box backlight haze and bright desk flood
   pool (`_apply_box_glow` backlight alpha 165 / bounce alpha
   175 / LED bloom radius 38*gs was too strong).

8. Glass reflections subtle and restrained (operator,
   1 January 2027):
- Glass reflections subtle: interior ceiling / coffer
   reflections in the glass MUST be faint and restrained
   ("reflections of the ceiling in the mirror are a bit too
   heavy handed... making the reflection fainter would be
   less distracting" — operator, 1 January 2027). Glass must
   still read as real reflective glass (subtle soft warm
   ghost of ceiling lines rather than bold bright diagonal
   bars or high-contrast stencil shapes); never go to flat
   matte panes. Judge on upper glass ROI before/after and
   by critic review.

9. Foreground building brightness parity and shadow integrity
   (operator, 1 January 2027 — verbatim: "the building at the
   front is still much darker than the other buildings which
   is distracting. Also the box doesn't quite look right, it
   doesn't look like it's sitting on the desk as the shadowing
   underneath the box shows tears and it doesn't look like it's
   actually on the desk"):
   - The midground building directly behind the cuboid MUST
     have overall brightness and window occupancy comparable
     to the surrounding lit office buildings — NOT noticeably
     darker than them. Code-measured gate: mean luminance of
     its facade ROI within the band `[0.70, 1.35]` times the
     mean luminance of flanking facade reference ROIs at the
     same heights (and lit-window pixel fraction within
     reasonable band). Text legibility is provided by the
     builder's `cue_blur`/`cue_scrim` and the CSS pill, never by
     darkening this building.
   - Shadow and desk contact integrity: the cuboid's contact
     shadow, ambient occlusion and desk reflection MUST be a
     single continuous natural photographic shadow rendered
     together with the cuboid on the clean room (one generous
     binary mask with `medium` thinking and wide smooth feather
     on clean wood) — NEVER spliced or blended in from another
     render, and never cut by tight binary mask edges. Torn,
     stepped, streaky, polygonal or discontinuous shadows under
     the base, or a box that floats/slides off the desk plane,
     are an automatic rejection.

10. LED placement off to one side like a real computer
   (operator, 1 January 2027: "Also the led should be off to the
   side like a real computer make this a rule"):
   - The tiny amber LED pin-light MUST sit OFF to one side on
     the front face (like a real workstation/PC power indicator
     near a bottom corner or upper corner — for this angular
     cuboid, near the RIGHT side of the front face, as on real
     workstation towers, and never dead centre horizontally on
     the front face).
   - Code gate: LED position within the FRONT FACE width
     (from box left edge to front-side arris, not full bounding
     box width) MUST lie outside the central 30% band — i.e.
     front-face LED relative x fraction either <0.32 or >0.68.
     On `canary-wharf-night` Act 1 desktop the target is on the
     right third of the front face (0.75 to 0.90 of front-face
     width, inside the box with margin). `hw_led` must always
     match the physical LED pixel on the master so the builder's
     pinpoint glow and callout leader stay anchored to it.
   - LED must remain tiny, unbranded-looking and subtle (no
     text next to it, no glowing brand badge, no halo baked
     into the master).

11. Workstation industrial design research from real 2025–2026
   workstations (operator, 1 January 2027: "Also the led should
   be off to the side like a real computer make this a rule. Analsyse
   pictures of real 2026 workstation computers to generate a more
   realistic image"):
   - Research and download real product photographs of 2025–2026
     workstation computers before generating the hero appliance:
     analysed this session: Lenovo ThinkStation PGX (150x150x50.5 mm,
     honeycomb 3D intake grille, machined vertical arris strip),
     Apple Mac Studio M3 Ultra / 2025–2026 (197x197x95 mm, micro-
     perforated lower base intake mesh, tiny white LED off to the
     FAR RIGHT of the front face) and NVIDIA DGX Spark / ASUS Ascent
     GX10 / GB10 class (150x150x50.5 mm, porous metal-foam or mesh
     front intake, no front power button, no front port clutter).
   - Feed 2–3 real workstation product photographs into Nano
     Banana 3 as industrial-design reference inputs (design cues
     ONLY — zero brand names, logos, Citi/ThinkStation/Lenovo/PGX
     lettering, zero copied colour logos such as red Lenovo badges).
   - Target hero design synthesis for Canary Wharf:
     - Compact precision-engineered matte-black (or dark graphite)
       anodised/powder-coated workstation cuboid — width-to-height
       ratio around 1.3–1.6 for a composed low-profile desk appliance
       (visually substantial and wide enough to look like a serious
       workstation, not a tiny tall box and not a flat 3:1 slab), full
       flat lid with machined chamfer edge catching a thin soft
       highlight, full back corner visible.
     - Front face: a real 3D perforated / micro-mesh intake grille
       band (fine honeycomb or fine micro-perforated metal mesh,
       showing real depth and texture at 100% magnification, NOT a
       flat black lozenge sticker and NOT a smooth solid bar) running
       low across the front face, or clean upper face with textured
       intake band below.
     - LED: tiny unlit amber status pin-light OFF TO ONE SIDE on the
       front face — placed near the far RIGHT of the front face
       (like Mac Studio's corner status LED) around 78–88% of
       front-face width, never centred on the front face, no halo
       baked in and no text or logo beside it.
     - Chassis base sits on tiny low feet / bevelled base plinth with
       realistic ambient occlusion underneath so it physically
       sits ON the desk wood with contact shadow and a soft
       reflection rendered coherently in the same pass (no pasted
       cutout, no torn shadow edges).

12. Night lighting on the cuboid and multi-turn iteration method
   (operator, 1 January 2027 — V8 REJECTED with verbatim feedback:
   "no I do not approve. The lighting is totally wrong as it appears
   to be daylight lighting in the box when in fact it's artificiaal
   light with a nighttime backdrop", followed by "Note are we using
   the google api features to iterate correctly?"):
   - Rejection recorded: candidate V8 (`CAND_V8_hero_scale_1K.png`,
     although it passed 3 critic subagents and numeric gates) was
     REJECTED by the operator on lighting: the box looked studio /
     daylight-lit (bright grey-white lid top and evenly lit pale
     front face like a bright softbox product render) inside a dark
     night backdrop lit by artificial interior light and night city
     lights. Operator rejection OVERRIDES critic ACCEPTs — record
     critic blind spot: critics must judge lighting temperature and
     key-to-fill contrast against a night room explicitly, not only
     general realism scores.
   - Lighting MUST rules on the cuboid in a night scene:
     - NO bright daylight/studio softbox lighting on the cuboid.
       Front face must sit in warm, dark, low-key shadow lit by
       subtle warm artificial interior light (cove/lamp bounce
       from above/one side), NOT flat bright neutral-grey studio
       illumination.
     - Lid top must NOT be a bright pale grey slab — at night it
       catches only subdued warm interior sheen (dark bronze/
       warm-grey reflections, darker than daytime neutral grey)
       with soft falloff toward the back.
     - Directional light pool from the room's warm ceiling/cove
       lights gives a gentle warm gradient and natural soft cast
       shadow (not a uniform ambient ring), plus a faint cool
       blue rim from the night skyline/window on the edge facing
       the glass — tying interior and night view into ONE exposure
       (§7 rule 9 one-photograph coherence).
   - Root-cause method correction (recorded honestly): V6–V8 used
     transparent RGBA cutouts placed in Python (`numpy`/`cv2`)
     with hand-coded Gaussian shadows and standalone one-shot
     `mask-edit` calls WITHOUT `previous_interaction_id`. A cutout
     is generated on a studio-lit product canvas and pasted into
     a night room — Python shadows cannot light a body for the
     room's light. Going forward:
     - Iterate the hero scene itself on Google direct via
       **stateful multi-turn `converse` with `previous_interaction_id`**
       (`store: true`, `model: "gemini-nano-banana-3"`), resending
       `response_format` and `generation_config` every turn.
     - Use SOFT-MASK semantic lighting/relighting edits
       (`thinking_level: "medium"`, visual-markup reference or
       explicit prose on lighting) — Google's official docs
       recommend soft-mask semantic editing over binary masks for
       lighting harmony because binary masks prevent surrounding
       light and shadows from adjusting.
     - Always branch from the APPROVED checkpoint's `interaction_id`
       (never a rejected candidate's ID), log every interaction ID
       and parent in `session.json` and `HANDOVER.md`, and keep
       the 3-critic pre-presentation loop plus explicit lighting
       criterion in critic briefs.
   (operator, 1 January 2027: "The box is too small on the desk in
   the wide shot. I believe that we had agreed on making it bigger
   in hero shots? Is this a rule. Also look at the other boxes (not
   the st pauls one) as I find that they have good sizes / consistency
   already."):
   - Measured directly from frame 0 of the installed non-St Paul's
     Act 1 desktop MP4s (`builder hw_box` values and pixel shares):
     - `canary-wharf-night` current shipped `?v=18`: `hw_box`
       (502, 460, 842, 660) -> width 25.30%, height 26.46%,
       centre 50.0%, top 60.85%, bottom contact 87.30%.
     - `hampstead-garden`: `hw_box` (497.84, 509.38, 845.87, 643.06)
       -> width 25.90%, height 17.68%, centre 50.0%, bottom 85.06%.
     - `mayfair-evening`: `hw_box` (426, 412, 932, 628) -> width
       37.65%, height 28.57%, centre 50.52%, bottom 83.07%.
     - `harley-street-clinic` (tall narrow tower chassis): width
       15.03% with height 38.49% — hero scale comes from large
       linear dimension, NOT small 15% width on a compact box.
   - Rule: `canary-wharf-night` Act 1 desktop is a HERO CLOSE-UP —
     its appliance at frame 0 (scale 1.0, before the 1.15x push-in)
     MUST have hero presence comparable to Hampstead (25.9% wide),
     Canary Wharf's own shipped `?v=18` (25.3% wide x 26.5% high) and
     Mayfair (37.7% wide). Target box width **23% to 27% of frame
     width** (ideal ~25%) with true chassis aspect preserved
     preserving uniform scale AND rulebook minimum height >=14%
     (for a ~2.0:1 workstation silhouette, width ~25% gives ~12.5%
     height which fails the >=14% height gate, so choose width
     ~22.5–24.5% OR chassis aspect <=1.65 so width >=24% still gives
     height >=15%; hard rulebook minimums
     width >=14% and height >=14% and bottom contact 83–88% must ALL
     hold, with box top band measured so callout + headline sit
     above lid). Never shrink Canary Wharf Act 1 to 15% width.
   - Recorded earlier narrow `195–205 px` (15%) target in field 7b
     below is SUPERSEDED by this rule.

13. Act 1 hero scale benchmark — match the OTHER scenes, not St Paul's
   (operator, 1 January 2027: "The box is too small on the desk in
   the wide shot. I believe that we had agreed on making it bigger
   in hero shots? Is this a rule. Also look at the other boxes (not
   the st pauls one) as I find that they have good sizes / consistency
   already"):
   - Measured from frame 0 of installed non-St Paul's Act 1 desktop
     MP4s: `canary-wharf-night` shipped `?v=18` `hw_box` (502, 460,
     842, 660) = width 25.30%, height 26.46%, bottom 87.30%;
     `hampstead-garden` width 25.90%, height 17.68%, bottom 85.06%;
     `mayfair-evening` width 37.65%, height 28.57%, bottom 83.07%;
     `harley-street-clinic` tall tower width 15.03% height 38.49%.
   - Target for `canary-wharf-night` Act 1 desktop at frame 0:
     width **~23–26%** (ideal ~24–25%) with true uniform chassis
     aspect and height ≥18% (well above the ≥14% hard gate), centre
     50%, bottom contact ~85–88%. Field 7b's old 15% (195–205 px)
     target is superseded.

### 4.1 Edit prompt (Stage B, active route)

> Edit the supplied reference images. Reference 1 locks the
> camera position, framing, viewpoint, room, floor-to-ceiling
> glazing, mullions, horizon, desk geometry and lighting
> exactly. Reference 2 locks the exact design and materials
> of the matte-black cuboid (its orientation is changed below,
> per the hero-angle instruction). Keep the room unchanged.
> Remove only the monitor, its stand, the keyboard, the mouse
> and the small appliance beside the monitor from reference 1,
> and rebuild the clean window and desk behind them
> seamlessly. Landscape 16:9, native high resolution.
>
> Change only two things:
>
> 1. **Appliance scale and angle.** The same cuboid, smaller
>    and mainly front-facing with a slight three-quarter
>    turn: the front face dominates (about two-thirds of the
>    visible width), with the top face and one side face
>    visible; the corner must not point directly at the
>    camera. Approximately 15% of frame width and 17% of
>    frame height (about 200×130 in 1344×756 logical
>    coordinates, measured as the bounding box),
>    horizontally centred at 50% of frame width, with its
>    bottom contact point on the desk unchanged at about 87%
>    of frame height. More desk surface and cityscape become
>    visible around it; keep a natural contact shadow under
>    the footprint. The amber LED is a tiny unlit pin-light
>    on the front face, with no halo or flare.
>
> 2. **Cityscape grade.** Make the night skyline cinematic
>    and realistic but restrained and clean: lower the
>    luminance of the lit windows so highlights roll off
>    below blown-out white, with no sparkle, bloom or
>    starburst glare; tower silhouettes and edges stay
>    crisp; muted cool-blue night tones with soft warm
>    window points; interior cove lighting kept subtle.
>    Clean, low-noise rendering with no gritty texture or
>    heavy grain. The cuboid remains the sharpest element;
>    the distant towers are only very slightly softer.
>
> No people, no logos or branding, no readable text, no
> monitor, no second appliance, no extra furniture or props,
> and nothing cropped awkwardly at the frame edges.

  subtle pinpoint profile (`led_glow_style: "pinpoint"` in
   `scripts/build_hero_demo.py` for canary desktop Act 1):
   tiny warm amber point with a small local aura, removing
   the big whole-box backlight haze and bright desk flood
   pool (`_apply_box_glow` backlight alpha 165 / bounce alpha
   175 / LED bloom radius 38*gs was too strong).

   - Glass reflections subtle: interior ceiling / coffer
     reflections in the glass MUST be faint and restrained
     ("reflections of the ceiling in the mirror are a bit too
     heavy handed... making the reflection fainter would be
     less distracting" — operator, 1 January 2027). Glass must
     still read as real reflective glass (subtle soft warm
     ghost of ceiling lines rather than bold bright diagonal
     bars or high-contrast stencil shapes); never go to flat
     matte panes. Judge on upper glass ROI before/after and
     by critic review.
8. Foreground building brightness parity and shadow integrity
   (operator, 1 January 2027 — verbatim: "the building at the
   front is still much darker than the other buildings which
   is distracting. Also the box doesn't quite look right, it
   doesn't look like it's sitting on the desk as the shadowing
   underneath the box shows tears and it doesn't look like it's
   actually on the desk"):
   - The midground building directly behind the cuboid MUST
     have overall brightness and window occupancy comparable
     to the surrounding lit office buildings — NOT noticeably
     darker than them. Code-measured gate: mean luminance of
     its facade ROI within the band `[0.70, 1.35]` times the
     mean luminance of flanking facade reference ROIs at the
     same heights (and lit-window pixel fraction within
     reasonable band). Text legibility is provided by the
     builder's `cue_blur`/`cue_scrim` and the CSS pill, never by
     darkening this building.
   - Shadow and desk contact integrity: the cuboid's contact
     shadow, ambient occlusion and desk reflection MUST be a
     single continuous natural photographic shadow rendered
     together with the cuboid on the clean room (one generous
     binary mask with `medium` thinking and wide smooth feather
     on clean wood) — NEVER spliced or blended in from another
     render, and never cut by tight binary mask edges. Torn,
     stepped, streaky, polygonal or discontinuous shadows under
     the base, or a box that floats/slides off the desk plane,
     are an automatic rejection.