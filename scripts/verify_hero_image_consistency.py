#!/usr/bin/env python3
"""
==============================================================================
FILE: scripts/verify_hero_image_consistency.py
==============================================================================

PURPOSE:
Offline checker for the binding hero image rules in
`docs/HERO_IMAGE_CONSISTENCY_RULES.md`. It verifies that the
builder constants in `scripts/build_hero_demo.py` still match
the installed hero masters: every Light-Emitting Diode (LED)
point sits inside its box, every box has the prominence the
rules require, every screen rectangle keeps its aspect, the
four `city-office` masters exist at their exact pixel sizes,
the native mobile Act 1 master has no excess sky above
the skyline, the four rescaled non-city scenes match
their Act 2 appliance scale (the scale-ratio gates), and
every native portrait master is sharp full-bleed imagery
and not a blurred backdrop, measured by the mean
absolute error (MAE) gate on its top strip, and the
mobile headline box-top map in `js/app.js` still mirrors
the builder `mob_hw_box` tops. It also checks the
per-scene Act 1 push-in breath maps and the canary-wharf
focus-pull bokeh configuration. It exits 0 on pass and
1 on any hard failure.

WHAT IT IS DELIBERATELY NOT FOR:
1. It does not rebuild films, posters or masters. Rebuilding
   is the builder script's job; this checker only verifies.
2. It does not judge taste. Framing, perspective lean, pair
   background continuity, grade and patch artefacts are
   verified by inspection steps in the rulebook, not here.
3. It makes no network calls. Everything runs offline from
   local constants and local master files, using only the
   Pillow imaging library and NumPy arrays.

INVARIANTS RELIED ON:
1. `build_hero_demo` is importable from this script's folder
   and exposes `TWO_SHOT_SCENES`, `NEW_SCENES`, `DESK_SCR`,
   `DESK_BOX`, `DESK_LED`, `MOB_SCR`, `MOB_BOX`, `MOB_LED`,
   `DESK_BASE_NAME` and `MOB_BASE_NAME`.
2. All box, LED and screen coordinates are in logical
   units: 1344x756 for desktop plates, 756x1344 for mobile
   plates, unless a scene config states its own size.
3. Master files are Portable Network Graphics (PNG) images
   in one assets directory: desktop 5440x3060 pixels,
   mobile 1530x2720 pixels.
4. The sky gate applies only to the `city-office` native
   mobile Act 1 master, the one plate trimmed in `?v=29`.
   Red-Green-Blue (RGB) values are 0 to 255 per channel.
5. The no-blur MAE reference for a scene is built from
   that scene mobile Act 2 room master: `MOB_BASE_NAME`
   for `city-office`, which has no `NEW_SCENES` entry,
   otherwise `NEW_SCENES[scene]["mob_base"]`. The formula
   is the builder blurred-backdrop recipe at 540x960:
   Lanczos resize, Gaussian blur radius 4.5 pixels, then
   a (14, 15, 18, 84) scrim composited over it.
6. `js/app.js` is located relative to this checker file
   as `Path(__file__).resolve().parent.parent / "js" /
   "app.js"`, so the check reads the same checkout the
   checker belongs to. The headline constants are
   declared inside `initCinemaOpener`, not at module
   level, so the checker parses the file text with
   regular expressions rather than importing it.

NARRATIVE WALKTHROUGH (execution order, steps 1 to 11):
1. Parse the optional `--assets-dir` command line argument.
2. Resolve the assets directory: argument first, then the
   `HERO_ASSETS_DIR` environment variable, then the default
   cache path under the home directory.
3. Run universal checks over every scene in
   `TWO_SHOT_SCENES`: LED inside box and box inside
   bounds for all scenes. `city-office` also keeps its
   absolute hero gates (centre 50% plus or minus 1.5%,
   width and height each at least 14%, top at most 72%).
   The four rescaled scenes skip those absolute gates;
   step 6 governs them by scale ratio to Act 2 instead.
4. Run `city-office` geometry checks: LED containment for
   the desktop, mobile and native mobile pairs, and screen
   rectangle bounds plus aspect for desktop and mobile.
5. Run the `city-office` native mobile Act 1 box rules on
   `mob_hw_box`: the tighter width, height, centre, top
   and bottom share ranges.
6. Run the scale-ratio gates for the four rescaled
   non-city scenes, from builder constants on every run:
   Act 1 frame-0 box height and width shares divided by
   the Act 2 box shares (`desk_box` over
   `orig_desk_size`, and `mob_box` over `orig_mob_size`
   for scenes with `mob_hw_base`), with LED inside box
   and inside-frame bounds in both form factors. The
   old absolute width, height and centre ranges for
   these four scenes are retired: scale-matched Act 1
   boxes sit on the right of the desk (Act 2 box centre
   x at about 60% to 68%), so a centre-near-50% gate
   would reject the correct rescale. `city-office` is
   not gated here; step 3 and step 5 keep its absolute
   hero gates untouched.
7. Verify the four `city-office` master files exist and
   match their exact pixel sizes; report other scenes'
   desktop hero masters as information only, never a fail,
   so the checker works on a partially staged directory.
8. Run the sky gate on the native mobile master: downscale
   it to one third size, take the sky colour baseline from
   the top rows, then find the first row where skyline
   pixels occupy enough of the centre glass strip. The
   detected onset must lie within the top 12% of height.
9. Run native portrait pixel checks for every scene with
   `mob_hw_base`: exact 1530x2720 size for the non-city
   masters when present (the city size is already a hard
   gate in step 7), and the blurred-backdrop MAE gate at
   or above 20.0 whenever the master and its mobile room
   master are present. An absent file in a staging
   directory prints an `[INFO]` skip for that check; the
   default assets directory holds every file.
10. Run the mobile headline map sync: read `js/app.js`
   from this checker file's repository root, parse the
   `ACT1_MOBILE_BOX_TOP_MP4` map and the two scalar
   constants with regular expressions, and compare each
   box top with the builder value scaled by 960/1344. The
   same step asserts the Act 1 push-in sync: the script
   `ACT1_PUSH_BREATH_DESKTOP` and `ACT1_PUSH_BREATH_MOBILE`
   maps against each builder breath within 0.001, the
   window frames and frame rate, the script tracking
   helper and class toggle, the bottom-anchor
   precondition the mirrored formula needs (per-scene
   breath), and the push-end height gate. It then
   asserts the canary-wharf bokeh configuration: only
   `canary-wharf-night` sets `act3_bokeh`, with the
   documented maximum radii. The stylesheet pushing rule
   is asserted alongside the critique presence markers.
11. Print one `[PASS]`, `[FAIL]` or `[INFO]` line per check,
   with the measured value, so failures explain themselves,
   then print a summary and return 0 if all hard checks
   passed, else 1. The caller maps this to the exit code.
==============================================================================
"""

import argparse
import os
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageFilter

# Step 0 (setup): put this script's own folder on the import
# path. When the script runs as
# `python3 scripts/verify_hero_image_consistency.py`, Python
# already places `scripts/` first on `sys.path`, so this is
# a no-op in that case; it also makes absolute-path runs
# from any working directory import the builder correctly.
_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

import build_hero_demo as builder

# --- Documented constants (every magic number explained) ---
# Default assets location when neither the `--assets-dir`
# argument nor `HERO_ASSETS_DIR` is supplied.
DEFAULT_ASSETS_DIR = (
    Path.home() / ".cache/heathandcity-hero-assets/upscaled_4x"
)
# Exact master pixel sizes enforced for `city-office`.
DESKTOP_MASTER_SIZE = (5440, 3060)
MOBILE_MASTER_SIZE = (1530, 2720)
# City-office Act 1 absolute hero gates (rulebook
# section 3). These stay in force for `city-office`
# only. The four rescaled scenes are governed by the
# scale-ratio gates below instead (operator instruction:
# the Act 1 appliance must match its Act 2 apparent
# size across the whip-pan, sitting on the right of the
# desk like its Act 2 counterpart).
CENTRE_TARGET_PCT = 50.0
CENTRE_TOLERANCE_PCT = 1.5
MIN_BOX_SHARE_PCT = 14.0
# Screen aspect tolerance: a 16:9 inner fit with 1.5 to 2.05
# allowed for bezel groove measurement variation.
MIN_SCREEN_ASPECT = 1.5
MAX_SCREEN_ASPECT = 2.05
# City-office native mobile Act 1 tighter gates
# (rulebook section 5.1, rule 5), as (low, high)
# percentage ranges against the logical frame. Retained
# unchanged for `city-office` alongside its desktop
# absolute hero gates above.
MOB_HW_WIDTH_RANGE = (55.0, 80.0)
MOB_HW_HEIGHT_RANGE = (13.0, 24.0)
MOB_HW_CENTRE_RANGE = (49.0, 51.0)
MOB_HW_TOP_RANGE = (60.0, 74.0)
MOB_HW_BOTTOM_RANGE = (78.0, 88.0)
# Scale-ratio gates for the four rescaled non-city
# scenes (rulebook sections 3 and 5.1). Each ratio is
# the Act 1 frame-0 box share divided by the Act 2 box
# share in the same form factor, so 1.0 means the
# appliance keeps exactly its Act 2 apparent size. The
# height band 0.55 to 1.40 is tighter than the width
# band 0.65 to 1.50 because vertical drift across the
# whip-pan reads more strongly than horizontal drift,
# and appliance chassis proportions (a tall tower
# against a low box) legitimately differ a little
# between the two plates. These ratios replace the
# retired absolute width, height, centre and top ranges
# for the four scenes: a scale-matched box sits on the
# right of the desk (Act 2 centre x about 60% to 68%),
# so no centre-near-50% gate may apply to them.
SCALE_RATIO_HEIGHT_RANGE = (0.55, 1.40)
SCALE_RATIO_WIDTH_RANGE = (0.65, 1.50)
# Push-end box height share gate (rulebook section
# 5.3, rule 14), in percent of frame height at full
# push-in magnification. The band is deliberately wide
# (8% to 75%) because per-scene breaths may differ
# between scenes and form factors once finalised; it
# rejects only a box that would end the push either
# invisibly small or larger than the frame allows.
PUSH_END_HEIGHT_RANGE_PCT = (8.0, 75.0)
# Desktop Act 1 box-top hard gate, city-office only
# (same rulebook rule). Desktop preferred band after
# trimming is 58% to 68% where the scenery allows; 72%
# is the hard ceiling, which the city-office plate
# already meets. Rescaled scenes carry no top gate:
# their box sits where its Act 2 counterpart sits.
HW_TOP_MAX_PCT = 72.0
# No-blur gate constants (rulebook section 5.1, rule
# 15). The reference backdrop and the Act 1 master are
# both compared at the 540x960 mobile output size.
MAE_REFERENCE_SIZE = (540, 960)
# Gaussian blur radius in pixels at that size; this is
# the builder helper radius for the legacy backdrop.
MAE_BLUR_RADIUS = 4.5
# Dim scrim composited over the blurred reference, as
# an (red, green, blue, alpha) tuple at alpha 84.
MAE_SCRIM_RGBA = (14, 15, 18, 84)
# Top strip slice bounds as a Python slice [10:120]:
# rows 10 to 119 inclusive, 110 rows, clear of any
# one-pixel top edge artefact in either image.
MAE_TOP_STRIP_START = 10
MAE_TOP_STRIP_STOP = 120
# Hard minimum: a native master must differ from the
# blurred backdrop by at least this mean absolute RGB
# difference over the top strip. Measured calibration,
# 31 December 2026: legacy blurred-band frames 1.3 to
# 8.7 (fail by more than a factor of two); the five
# native masters 35.1 to 77.0 (pass by more than 1.7
# times the threshold; city-office measures 71.49).
MAE_MINIMUM = 20.0
# Sky gate geometry. The master is downscaled to exactly
# one third (510x907) with Lanczos resampling, which keeps
# the check fast and light while preserving the skyline.
SKY_RESIZE_SIZE = (510, 907)
# Centre glass strip: x fractions 0.30 to 0.70 of width.
# The centre pane spans 21.3% to 78.2% of master width, so
# this strip sits safely inside glass, clear of mullions.
SKY_STRIP_X0 = 0.30
SKY_STRIP_X1 = 0.70
# Sky baseline rows: fractions 0.003 to 0.02 of height,
# where only sky is present in a correctly trimmed plate.
SKY_BASELINE_TOP = 0.003
SKY_BASELINE_BOTTOM = 0.02
# Sky distance threshold: RGB Euclidean distance from the
# baseline above 40 counts a pixel as skyline, not sky.
SKY_COLOUR_DISTANCE = 40.0
# A row counts as skyline onset when more than 5% of its
# centre-strip pixels exceed the distance threshold.
SKY_ROW_FRACTION = 0.05
# Onset must be sustained for 3 consecutive rows, so one
# noisy row (a speck or compression artefact) cannot trip
# or satisfy the gate on its own. Measured calibration,
# 31 December 2026, at these exact settings:
# trimmed master onset 4.30% (pass); pre-trim master onset
# 25.03% (fail). A plain per-row median colour was tested
# and rejected: the trimmed tower peak is narrow, so the
# row median stays sky-coloured until about 26% even on
# the trimmed master. The fraction test detects the peak.
SKY_SUSTAINED_ROWS = 3
# Hard limit: detected onset at or below 12% of height.
SKY_ONSET_LIMIT_PCT = 12.0
# Mobile headline map sync constants (rulebook section
# 5.3, rule 5). The map `ACT1_MOBILE_BOX_TOP_MP4` in
# `js/app.js` holds appliance box tops in finished
# 540x960 mobile video pixels. Each value is the builder
# `mob_hw_box[1]` logical top, measured in the
# 1344-pixel-tall mobile master, scaled by 960/1344 into
# video pixels. The 0.05-pixel tolerance absorbs the
# rounding of the tabulated values to two decimals.
HEADLINE_MAP_VIDEO_HEIGHT = 960.0
HEADLINE_MAP_MASTER_HEIGHT = 1344.0
HEADLINE_MAP_TOLERANCE_PX = 0.05
# Scalar tolerance: the two headline scalars in
# `js/app.js` are whole numbers, so 0.01 allows only
# exact equality in practice while keeping one rule
# for both comparisons.
HEADLINE_SCALAR_TOLERANCE = 0.01
# Expected callout offset in video pixels. The builder
# helper `_apply_device_cue` draws the `LOCAL AI` capital
# top 75 video pixels above the box top on mobile:
# 12 stem anchor + 36 stem + 11 gap + 16 capital height.
# The checker asserts the simple numeric value 75.
EXPECTED_CALLOUT_CAP_OFFSET_MP4 = 75.0
# Expected gap in Cascading Style Sheets (CSS) pixels
# between the headline foot and the callout capital top.
EXPECTED_HEADLINE_CALLOUT_GAP_PX = 10.0
# Desktop headline map sync constants. Desktop box tops
# tabulated in `js/app.js` are the builder `hw_box[1]`
# logical tops, measured in the 756-pixel-tall desktop
# logical frame, scaled by 1440/756 into finished
# 2560x1440 video pixels. The 0.05-pixel tolerance is
# the same rounding allowance as the mobile map.
DESKTOP_HEADLINE_VIDEO_HEIGHT = 1440.0
DESKTOP_HEADLINE_MASTER_HEIGHT = 756.0
# Expected desktop callout offset in finished video
# pixels. The builder helper `_apply_device_cue` draws
# the desktop `LOCAL AI` capital top above the box top
# by a 10-unit stem anchor, a 38-unit stem and a 10-unit
# gap below the rule (58 scaled units at 2560/1440 =
# 103.11 pixels), plus a measured capital height of 21
# pixels at the 29-pixel builder font size: 124.11 in
# total. The checker asserts that simple numeric value.
EXPECTED_DESKTOP_CALLOUT_CAP_OFFSET_MP4 = 124.11
# Expected wake-fade windows in film seconds, each a
# [fade start, fade end] pair for the mobile headline. The
# fade runs during the Act 2 wake and ends strictly before
# the zoom starts: on city-office the wake runs frames 96
# to 113 (4.00 to 4.75 seconds at 24 frames per second)
# and the zoom starts at frame 114 (4.75 seconds), so the
# city window ends at 4.71 seconds, inside the wake. On
# each other scene the wake runs frames 88 to 103 (3.67 to
# 4.33 seconds) and the zoom starts at frame 104 (4.33
# seconds), so the shared window ends at 4.29 seconds,
# likewise inside the wake and before every cursor and
# typing frame. The checker asserts these exact pairs.
EXPECTED_ACT1_WAKE_FADE = {
    "city-office": (4.21, 4.71),
    "canary-wharf-night": (3.79, 4.29),
    "hampstead-garden": (3.79, 4.29),
    "mayfair-evening": (3.79, 4.29),
    "harley-street-clinic": (3.79, 4.29),
}
# Tolerance in seconds for wake-fade window endpoints. The
# tabulated windows carry two decimals, so 0.01 seconds
# allows only exact equality in practice.
WAKE_FADE_TOLERANCE_S = 0.01
# Act 1 push-in constants (31 December 2026). Every scene
# carries act1_breath (desktop) and mob_act1_breath
# (mobile) in the builder, both initially 0.1304 for
# every scene, giving a box-centred crop from
# magnification 1.00 to 1.15 (1 / (1 - 0.1304) = 1.1499)
# over frames 0 to 68 at 24 frames per second. Per-scene
# breaths may later differ, so no single expected breath
# is asserted any more. Instead the script maps
# ACT1_PUSH_BREATH_DESKTOP and ACT1_PUSH_BREATH_MOBILE in
# `js/app.js` must each equal the matching builder
# constant within PUSH_BREATH_MAP_TOLERANCE (0.001), and
# the headline tracking there mirrors the builder
# `_act1_crop` bottom-anchored transform using the
# scene breath. The checker asserts the map sync, the
# script window scalars, and the bottom-anchor
# precondition (computed per scene from its own breath)
# for every scene.
EXPECTED_ACT1_PUSH_START_FRAME = 10
EXPECTED_ACT1_PUSH_END_FRAME = 68
EXPECTED_ACT1_PUSH_FPS = 24
PUSH_BREATH_MAP_TOLERANCE = 0.001
# Canary-wharf focus-pull bokeh expectations (rulebook
# section 5.3, rule 15). Only `canary-wharf-night` may
# set `act3_bokeh`, and the builder maxima must keep
# these documented radii: desktop and mobile Act 2/3
# room radii, and the smaller Act 1 exterior radii, in
# finished output pixels. The checker asserts the
# configuration only; the pixel behaviour (interior
# sharp, exterior softened, radius 0 untouched) is
# verified through the builder helper at test time.
EXPECTED_BOKEH_SCENE = "canary-wharf-night"
EXPECTED_BOKEH_RADII_PX = {
    "CANARY_BOKEH_DESKTOP_MAX_RADIUS_PX": 5.5,
    "CANARY_BOKEH_MOBILE_MAX_RADIUS_PX": 3.2,
    "CANARY_ACT1_BOKEH_DESKTOP_MAX_RADIUS_PX": 2.0,
    "CANARY_ACT1_BOKEH_MOBILE_MAX_RADIUS_PX": 1.2,
}


def point_in_box(point, box):
    """Check whether a point lies strictly inside a box.

    Purpose: LED containment, the core geometry invariant.
    Args:
        point: (x, y) tuple in logical units.
        box: (x0, y0, x1, y1) tuple in logical units, with
            x0 < x1 and y0 < y1.
    Returns:
        True when x0 <= x <= x1 and y0 <= y <= y1. Edge
        points count as inside; a point outside never does.
    Raises:
        Nothing. Malformed input returns False indirectly
        through comparison errors at the call site; callers
        pass builder constants, which are well formed.
    Side effects: none. This is a pure function.
    """
    # Step 1: unpack the point coordinates.
    x, y = point
    # Step 2: unpack the box corners.
    x0, y0, x1, y1 = box
    # Step 3: require the point within both axis ranges.
    return x0 <= x <= x1 and y0 <= y <= y1


def box_shares(box, size):
    """Compute a box's shares of its logical frame.

    Purpose: express box geometry as percentages so rule
    thresholds in the rulebook compare directly.
    Args:
        box: (x0, y0, x1, y1) in logical units.
        size: (width, height) of the logical frame, both
            strictly positive (1344x756 or 756x1344).
    Returns:
        Dict with `width_pct`, `height_pct`, `centre_pct`,
        `top_pct` and `bottom_pct`, each a float percent.
        `centre_pct` is the horizontal centre as a percent
        of frame width; top and bottom are percents of
        frame height measured from the top edge.
    Raises:
        ZeroDivisionError if a frame dimension is zero.
    Side effects: none. This is a pure function.
    """
    # Step 1: unpack box corners and frame size.
    x0, y0, x1, y1 = box
    width, height = size
    # Step 2: width and height shares of the frame.
    width_pct = (x1 - x0) / width * 100.0
    height_pct = (y1 - y0) / height * 100.0
    # Step 3: horizontal centre share of frame width.
    centre_pct = (x0 + x1) / 2.0 / width * 100.0
    # Step 4: vertical edge shares of frame height.
    top_pct = y0 / height * 100.0
    bottom_pct = y1 / height * 100.0
    # Step 5: return all five measured shares together.
    return {
        "width_pct": width_pct,
        "height_pct": height_pct,
        "centre_pct": centre_pct,
        "top_pct": top_pct,
        "bottom_pct": bottom_pct,
    }


def rect_inside_frame(rect, size):
    """Check whether a rectangle lies inside its frame.

    Purpose: bounds gate for boxes and screen rectangles.
    Args:
        rect: (x0, y0, x1, y1) in logical units.
        size: (width, height) of the logical frame.
    Returns:
        True when 0 <= x0 < x1 <= width and likewise for y.
    Raises: nothing. Side effects: none. Pure function.
    """
    # Step 1: unpack the rectangle and the frame size.
    x0, y0, x1, y1 = rect
    width, height = size
    # Step 2: require a well-formed rect inside the frame.
    return 0.0 <= x0 < x1 <= width and 0.0 <= y0 < y1 <= height


def rect_aspect(rect):
    """Compute a rectangle's aspect ratio (width / height).

    Purpose: screen rectangle gate against the 16:9 fit.
    Args:
        rect: (x0, y0, x1, y1) in logical units, height > 0.
    Returns:
        Float aspect ratio; 16:9 gives approximately 1.78.
    Raises:
        ZeroDivisionError if the rectangle height is zero.
    Side effects: none. This is a pure function.
    """
    # Step 1: unpack corners. Step 2: divide width by height.
    x0, y0, x1, y1 = rect
    return (x1 - x0) / (y1 - y0)


def check_range(failures, label, value, low, high, unit="%"):
    """Record one inclusive range check with its measurement.

    Purpose: keep every gate's pass/fail line self-explanatory
    by always printing the measured value and allowed range.
    Args:
        failures: list of failed labels, appended in place.
        label: short check name printed with the result.
        value: measured float being gated.
        low: inclusive lower bound (same unit as value).
        high: inclusive upper bound (same unit as value).
        unit: unit suffix printed after each number.
    Returns:
        True when low <= value <= high, else False.
    Raises: nothing.
    Side effects: prints one line; appends to `failures`
        on failure. This shared mutation is deliberate: the
        caller keeps one failure list for the whole run.
    """
    # Step 1: decide pass or fail from the inclusive range.
    ok = low <= value <= high
    # Step 2: print the measured value either way.
    status = "PASS" if ok else "FAIL"
    print(
        f"[{status}] {label}: {value:.2f}{unit} "
        f"(allowed {low:.2f} to {high:.2f}{unit})"
    )
    # Step 3: record the failure label when the gate fails.
    if not ok:
        failures.append(label)
    # Step 4: return the verdict for caller convenience.
    return ok


def check_minimum(failures, label, value, minimum, unit=""):
    """Record one minimum-only gate with its measurement.

    Purpose: gates with a floor but no ceiling, such as
    the no-blur MAE gate in rulebook section 5.1, rule
    15. The printed line always shows the measured
    value and the required floor, so a failure explains
    itself without opening this file.
    Args:
        failures: list of failed labels, appended in place.
        label: short check name printed with the result.
        value: measured float being gated.
        minimum: inclusive lower bound (same unit).
        unit: unit suffix printed after each number.
    Returns:
        True when value is at or above minimum.
    Raises: nothing.
    Side effects: prints one line; appends to `failures`
        on failure, by the same deliberate shared
        mutation as `check_range`.
    """
    # Step 1: decide pass or fail from the inclusive floor.
    ok = value >= minimum
    # Step 2: print the measured value and the floor.
    status = "PASS" if ok else "FAIL"
    print(
        f"[{status}] {label}: {value:.2f}{unit} "
        f"(required >= {minimum:.2f}{unit})"
    )
    # Step 3: record the failure label when the gate fails.
    if not ok:
        failures.append(label)
    # Step 4: return the verdict for caller convenience.
    return ok


def check_led(failures, label, led, box):
    """Record one LED containment check with both values.

    Purpose: the LED inside BOX invariant, with the measured
    coordinates printed so a failure is diagnosable at once.
    Args:
        failures: list of failed labels, appended in place.
        label: short check name, for example "DESK_LED in BOX".
        led: (x, y) LED point in logical units.
        box: (x0, y0, x1, y1) box rectangle in logical units.
    Returns:
        True when the LED lies inside the box, else False.
    Raises: nothing.
    Side effects: prints one line; appends label on failure.
    """
    # Step 1: test containment with the pure helper.
    ok = point_in_box(led, box)
    # Step 2: print verdict with the measured coordinates.
    status = "PASS" if ok else "FAIL"
    print(
        f"[{status}] {label}: led={led} box={box} "
        f"inside={ok}"
    )
    # Step 3: record the failure label when outside.
    if not ok:
        failures.append(label)
    # Step 4: return the verdict.
    return ok


def skyline_onset_percent(path):
    """Detect where the skyline first appears in a master.

    Purpose: the sky gate. Finds the first row, scanning
    from the top, where skyline pixels (colour far from the
    sky baseline) occupy more than 5% of the centre glass
    strip for 3 consecutive rows. See the calibration note
    at `SKY_SUSTAINED_ROWS` for measured values.
    Args:
        path: `Path` to a PNG master of any size; it is
            downscaled internally to 510x907 pixels.
    Returns:
        Float onset row as a percent of downscaled height
        (0.0 at the top edge). Returns 100.0 when no row
        satisfies the test, which correctly fails the gate.
    Raises:
        OSError from PIL when the file cannot be opened;
        the caller converts that into a recorded failure.
    Side effects: reads the image file. No writes, no
        network. Memory stays small after downscaling.
    """
    # Step 1: open, convert to RGB, downscale to one third.
    with Image.open(path) as image:
        small = image.convert("RGB").resize(
            SKY_RESIZE_SIZE, Image.LANCZOS
        )
    # Step 2: convert pixels to a float array (H x W x 3).
    array = np.asarray(small).astype(np.float64)
    height = array.shape[0]
    width = array.shape[1]
    # Step 3: slice the centre glass strip columns.
    x0 = int(SKY_STRIP_X0 * width)
    x1 = int(SKY_STRIP_X1 * width)
    strip = array[:, x0:x1, :]
    # Step 4: baseline colour = median RGB of the top rows,
    # where a correctly trimmed plate shows only sky.
    row0 = max(0, int(SKY_BASELINE_TOP * height))
    row1 = max(row0 + 1, int(SKY_BASELINE_BOTTOM * height))
    baseline = np.median(
        array[row0:row1, x0:x1, :].reshape(-1, 3), axis=0
    )
    # Step 5: per-pixel RGB Euclidean distance from baseline.
    delta = strip - baseline
    distance = np.sqrt(np.sum(delta * delta, axis=2))
    # Step 6: per-row fraction of skyline-coloured pixels.
    fraction = np.mean(
        distance > SKY_COLOUR_DISTANCE, axis=1
    )
    # Step 7: first row sustained above the fraction gate.
    last_start = height - SKY_SUSTAINED_ROWS
    for start in range(0, last_start + 1):
        window = fraction[start : start + SKY_SUSTAINED_ROWS]
        if np.all(window > SKY_ROW_FRACTION):
            return start / height * 100.0
    # Step 8: no onset found; report 100% so the gate fails.
    return 100.0


def master_pixel_size(path):
    """Read a master file's exact pixel size via PIL.

    Purpose: verify canonical master dimensions cheaply;
    `Image.open` reads the header without decoding pixels.
    Args:
        path: `Path` to an image file that exists.
    Returns:
        (width, height) tuple of ints in master pixels.
    Raises:
        OSError from PIL when the file cannot be opened.
    Side effects: reads the image header only.
    """
    # Step 1: open the image. Step 2: return its size tuple.
    with Image.open(path) as image:
        return image.size


def mobile_room_master_name(scene_id):
    """Resolve a scene mobile Act 2 room master filename.

    Purpose: the no-blur MAE reference image is built
    from the scene room master, and the filename lives
    in two different places depending on the scene.
    Args:
        scene_id: scene identifier string, for example
            `"city-office"` or `"canary-wharf-night"`.
    Returns:
        The room master filename, or None when the scene
        has no room master entry. `city-office` has no
        `NEW_SCENES` entry, so its module constant
        `MOB_BASE_NAME` is returned for that scene; every
        other scene returns its
        `NEW_SCENES[scene_id]["mob_base"]` value.
    Raises: nothing.
    Side effects: none. This reads builder constants
        only and touches no files.
    """
    # Step 1: city-office is the special case. It is not
    # in `NEW_SCENES`; its mobile room master is held by
    # the `MOB_BASE_NAME` module constant instead.
    if scene_id == "city-office":
        return builder.MOB_BASE_NAME
    # Step 2: look the scene up in `NEW_SCENES`, treating
    # a missing scene as an empty configuration.
    room_cfg = builder.NEW_SCENES.get(scene_id) or {}
    # Step 3: return its `mob_base` filename, or None
    # when the configuration does not name one.
    return room_cfg.get("mob_base")


def make_blurred_room_backdrop(room_path):
    """Build the blurred reference backdrop for the MAE gate.

    Purpose: reproduce, step for step, the legacy
    builder backdrop that the no-blur gate exists to
    exclude: the builder helper
    `_make_blurred_room_backdrop` in
    `scripts/build_hero_demo.py`, at the 540x960 mobile
    output size, with Gaussian blur radius 4.5 pixels
    and a scrim at alpha 84. A native full-bleed master
    must differ strongly from this reference in its top
    strip; a master built from this backdrop differs
    hardly at all.
    Args:
        room_path: `Path` to the scene mobile Act 2 room
            master PNG (1530x2720 or 3024x5376 pixels).
    Returns:
        A Red-Green-Blue (RGB) PIL image of 540x960
        pixels holding the blurred, scrim-dimmed room.
    Raises:
        OSError from PIL when the file cannot be opened;
        the caller converts that into a recorded failure.
    Side effects: reads the room master file. No writes.
    """
    # Step 1: load the room master as RGB, resize it to
    # mobile output size with Lanczos resampling, then
    # apply the legacy Gaussian blur radius.
    with Image.open(room_path) as image:
        blurred = (
            image.convert("RGB")
            .resize(MAE_REFERENCE_SIZE, Image.LANCZOS)
            .filter(ImageFilter.GaussianBlur(MAE_BLUR_RADIUS))
        )
    # Step 2: promote the blurred image to RGBA and make
    # the dark scrim panel at the identical size.
    backdrop = blurred.convert("RGBA")
    scrim = Image.new("RGBA", MAE_REFERENCE_SIZE, MAE_SCRIM_RGBA)
    # Step 3: composite scrim over backdrop, then flatten
    # back to plain RGB for the numeric comparison.
    return Image.alpha_composite(backdrop, scrim).convert("RGB")


def top_strip_mae(master_path, reference_image):
    """Measure top-strip difference from the blurred reference.

    Purpose: the numeric heart of the no-blur gate in
    rulebook section 5.1, rule 15. A sharp native master
    differs from the blurred reference by a large mean
    absolute error (MAE) in the top strip; a blurred-band
    frame differs by almost nothing there.
    Args:
        master_path: `Path` to the native mobile Act 1
            master PNG under test (1530x2720 pixels).
        reference_image: RGB PIL image of 540x960 pixels
            from `make_blurred_room_backdrop`.
    Returns:
        Float mean absolute RGB difference over rows
        [10:120] at 540x960, on the 0 to 255 scale.
    Raises:
        OSError from PIL when the master cannot be read;
        the caller records that as a gate failure.
    Side effects: reads the master file. No writes.
    """
    # Step 1: load the master as RGB and resize it to the
    # same 540x960 mobile output size, Lanczos resampling.
    with Image.open(master_path) as image:
        small = image.convert("RGB").resize(
            MAE_REFERENCE_SIZE, Image.LANCZOS
        )
    # Step 2: convert both images to float arrays. Pixel
    # values stay on the 0 to 255 scale, so the result is
    # directly comparable with the 20.0 threshold.
    master_array = np.asarray(small).astype(np.float64)
    reference_array = np.asarray(reference_image).astype(
        np.float64
    )
    # Step 3: slice the top strip rows from both arrays.
    # The slice is [10:120], rows 10 to 119 inclusive.
    master_strip = master_array[
        MAE_TOP_STRIP_START:MAE_TOP_STRIP_STOP
    ]
    reference_strip = reference_array[
        MAE_TOP_STRIP_START:MAE_TOP_STRIP_STOP
    ]
    # Step 4: mean absolute difference over every pixel
    # and colour channel in the strip. Return it as a
    # plain float for the gate and the printed report.
    difference = np.abs(master_strip - reference_strip)
    return float(np.mean(difference))


def check_native_mobile_master_pixels(
    failures, scene_id, master_name, room_name, assets_dir,
    enforce_size, expected_size=None):
    """Run the file-based gates on one native Act 1 master.

    Purpose: the pixel half of rulebook section 5.1 for
    one scene: master size equal to the Act 2 room master size
    where this
    call enforces it, plus the no-blur MAE gate against
    the blurred room reference. Geometry gates run from
    constants in `main` whether or not files are staged;
    these pixel gates run only when the files are
    present, and an absent file in a staging directory
    is an `[INFO]` skip, never a failure. The default
    assets directory holds every file, so on a default
    run every gate here runs and must pass.
    Args:
        failures: list of failed labels, appended in place.
        scene_id: scene identifier, used in every label.
        master_name: native Act 1 master filename inside
            `assets_dir`, for example
            `"canary_wharf_night_hw_mob_4x.png"`.
        room_name: mobile Act 2 room master filename for
            the MAE reference, or None when unresolved.
        assets_dir: `Path` of the directory holding the
            master files.
        enforce_size: True to enforce the exact master
            size here (the four non-city scenes). False
            for `city-office`, whose size is already a
            hard gate in `main` step 7, so enforcing it
            again would only duplicate the verdict; the
            MAE gate still runs for city-office.
    Returns:
        True when this call recorded no failure (an
        `[INFO]` skip counts as no failure), else False.
    Raises:
        Nothing. PIL `OSError` on unreadable files is
        caught here and recorded as a labelled failure.
    Side effects: prints one line per gate or skip;
        appends failure labels; reads master files.
    """
    # Step 1: resolve both file paths. A missing room
    # name is kept as None and handled at step 4 below.
    master_path = assets_dir / master_name
    room_path = assets_dir / room_name if room_name else None
    ok = True
    # Step 2: an absent master skips both pixel checks.
    # This is the staging-directory case: report it as
    # information and record no failure.
    if not master_path.is_file():
        print(
            f"[INFO] {scene_id} native pixel checks skipped: "
            f"master not staged: {master_name}"
        )
        return True
    # Step 3: exact pixel size, where this call enforces
    # it. A wrong size fails here; the MAE gate below
    # still runs, because it resizes before comparing
    # and its measured value aids diagnosis.
    if enforce_size:
        try:
            actual = master_pixel_size(master_path)
        except OSError as error:
            print(
                f"[FAIL] master readable {scene_id}: {error}"
            )
            failures.append(f"master readable {scene_id}")
            return False
        if expected_size is None:
            expected_size = master_pixel_size(
                assets_dir / room_name
            )
        size_ok = actual == expected_size
        status = "PASS" if size_ok else "FAIL"
        print(
            f"[{status}] master size {master_name}: "
            f"{actual[0]}x{actual[1]} "
            f"(expected {expected_size[0]}x"
            f"{expected_size[1]})"
        )
        if not size_ok:
            failures.append(f"master size {master_name}")
            ok = False
    # Step 4: the MAE gate needs the room reference. An
    # unresolved name or an absent room file in a staging
    # directory is an information skip, not a failure.
    if room_name is None:
        print(
            f"[INFO] {scene_id} blurred-backdrop MAE skipped: "
            f"no mobile room master resolved"
        )
        return ok
    if not room_path.is_file():
        print(
            f"[INFO] {scene_id} blurred-backdrop MAE skipped: "
            f"room master not staged: {room_name}"
        )
        return ok
    # Step 5: build the blurred reference from the room
    # master, then measure the top-strip difference.
    try:
        reference = make_blurred_room_backdrop(room_path)
        mae = top_strip_mae(master_path, reference)
    except OSError as error:
        print(f"[FAIL] {scene_id} MAE readable: {error}")
        failures.append(f"{scene_id} MAE readable")
        return False
    # Step 6: apply the minimum gate at 20.0. Legacy
    # blurred bands measure far below it; native masters
    # measure far above it (see `MAE_MINIMUM`).
    if not check_minimum(
        failures,
        f"{scene_id} blurred-backdrop MAE",
        mae,
        MAE_MINIMUM,
    ):
        ok = False
    # Step 7: report this scene pixel verdict, including
    # any size failure recorded at step 3.
    return ok


def check_headline_map_sync(text: str) -> list[str]:
    """Verify the headline maps against the builder.

    Purpose: enforce rulebook section 5.3, rule 5. The
    grouped overlay headline (mobile throughout, desktop
    through Act 1) rests above the baked-in `LOCAL AI`
    callout, whose position derives from the appliance
    box top. That box top is tabulated twice for each
    form factor: as `mob_hw_box` / `hw_box` in the
    builder, and as `ACT1_MOBILE_BOX_TOP_MP4` /
    `ACT1_DESKTOP_BOX_TOP_MP4` in `js/app.js`. This
    helper fails when the copies disagree, so a builder
    constant change cannot silently strand the overlay.
    Args:
        text: full text of `js/app.js` as a string. The
            caller reads the file located relative to
            this checker; tests may pass altered text.
    Returns:
        List of failure label strings (empty on pass).
        Each scene label contains the scene identifier,
        for example `"headline map city-office"`.
    Raises:
        Nothing. A missing block, a missing scene, an
        unparsable number or a wrong scalar is reported
        as a failure label with a printed `[FAIL]` line,
        never as an exception, so one run reports every
        defect at once.
    Side effects: prints one `[PASS]`, `[FAIL]` or
        `[INFO]` line per scene, per scalar and per
        wake-fade window. Reads builder constants only;
        touches no files.
    """
    # Step 1: locate the map block. The constants live
    # inside `initCinemaOpener`, so plain text parsing
    # with a regular expression is the robust route.
    failures = []
    block_match = re.search(
        r"const ACT1_MOBILE_BOX_TOP_MP4\s*=\s*\{(.*?)\};",
        text,
        re.S,
    )
    if block_match is None:
        print(
            "[FAIL] headline map block: "
            "ACT1_MOBILE_BOX_TOP_MP4 not found in js/app.js"
        )
        failures.append("headline map block missing")
        return failures
    # Step 2: parse every `"scene": number` entry in the
    # block into floats. A malformed number (the pattern
    # admits dots) is a recorded failure, not a crash.
    parsed = {}
    for scene_key, raw_value in re.findall(
        r'"([a-z0-9-]+)"\s*:\s*([0-9.]+)', block_match.group(1)
    ):
        try:
            parsed[scene_key] = float(raw_value)
        except ValueError:
            print(
                f"[FAIL] headline map {scene_key}: "
                f"unparsable value {raw_value!r}"
            )
            failures.append(f"headline map {scene_key}")
    # Step 3: compare each expected scene (every key in
    # `TWO_SHOT_SCENES`, five scenes today) with the
    # builder value scaled from the 1344-pixel-tall
    # master into 540x960 video pixels by 960/1344.
    scale = HEADLINE_MAP_VIDEO_HEIGHT / HEADLINE_MAP_MASTER_HEIGHT
    expected_scenes = sorted(builder.TWO_SHOT_SCENES)
    for scene_id in expected_scenes:
        cfg = builder.TWO_SHOT_SCENES[scene_id]
        expected = cfg["mob_hw_box"][1] * scale
        label = f"headline map {scene_id}"
        if scene_id not in parsed:
            print(
                f"[FAIL] {label}: missing from "
                f"ACT1_MOBILE_BOX_TOP_MP4 "
                f"(expected {expected:.2f})"
            )
            failures.append(label)
            continue
        found = parsed[scene_id]
        diff = abs(found - expected)
        ok = diff <= HEADLINE_MAP_TOLERANCE_PX
        status = "PASS" if ok else "FAIL"
        print(
            f"[{status}] {label}: "
            f"expected {expected:.2f}, found {found:.2f} "
            f"(diff {diff:.2f})"
        )
        if not ok:
            failures.append(label)
    # Step 4: report unknown extra keys as information
    # only. The five expected scenes are the hard gate;
    # an extra key cannot misplace the overlay.
    extras = sorted(set(parsed) - set(expected_scenes))
    if extras:
        print(
            "[INFO] headline map extra keys ignored: "
            + ", ".join(extras)
        )
    # Step 5: parse and compare the two scalars. The
    # offset 75 is the builder `_apply_device_cue`
    # mobile geometry (12 + 36 + 11 + 16, documented at
    # `EXPECTED_CALLOUT_CAP_OFFSET_MP4`); assert it as the
    # simple number 75. The gap 10 is the headline foot
    # clearance above the callout capital top.
    scalar_checks = (
        (
            "CALLOUT_CAP_OFFSET_MP4",
            r"const CALLOUT_CAP_OFFSET_MP4\s*=\s*([0-9.]+)\s*;",
            EXPECTED_CALLOUT_CAP_OFFSET_MP4,
        ),
        (
            "HEADLINE_CALLOUT_GAP_PX",
            r"const HEADLINE_CALLOUT_GAP_PX\s*=\s*([0-9.]+)\s*;",
            EXPECTED_HEADLINE_CALLOUT_GAP_PX,
        ),
    )
    for name, pattern, expected in scalar_checks:
        match = re.search(pattern, text)
        label = f"headline scalar {name}"
        if match is None:
            print(f"[FAIL] {label}: constant not found")
            failures.append(label)
            continue
        try:
            found = float(match.group(1))
        except ValueError:
            print(
                f"[FAIL] {label}: "
                f"unparsable value {match.group(1)!r}"
            )
            failures.append(label)
            continue
        ok = abs(found - expected) <= HEADLINE_SCALAR_TOLERANCE
        status = "PASS" if ok else "FAIL"
        print(
            f"[{status}] {label}: "
            f"expected {expected:.2f}, found {found:.2f}"
        )
        if not ok:
            failures.append(label)
    # Step 6: parse and compare the wake-fade windows.
    # The map `ACT1_WAKE_FADE` in `js/app.js` holds one
    # [fade start, fade end] pair per scene in film
    # seconds. Exact expected pairs are tabulated at
    # `EXPECTED_ACT1_WAKE_FADE` with their frame-range
    # justification; each fade end must also sit strictly
    # before its pair start plus the window length, which
    # the exact pair comparison already guarantees.
    fade_match = re.search(
        r"const ACT1_WAKE_FADE\s*=\s*\{(.*?)\};",
        text,
        re.S,
    )
    if fade_match is None:
        print(
            "[FAIL] headline wake fade block: "
            "ACT1_WAKE_FADE not found in js/app.js"
        )
        failures.append("headline wake fade block missing")
        return failures
    parsed_fade = {}
    for scene_key, raw_start, raw_end in re.findall(
        r'"([a-z0-9-]+)"\s*:\s*\[\s*([0-9.]+)\s*,'
        r"\s*([0-9.]+)\s*\]",
        fade_match.group(1),
    ):
        try:
            parsed_fade[scene_key] = (
                float(raw_start),
                float(raw_end),
            )
        except ValueError:
            print(
                f"[FAIL] headline wake fade {scene_key}: "
                f"unparsable window [{raw_start}, {raw_end}]"
            )
            failures.append(f"headline wake fade {scene_key}")
    for scene_id in expected_scenes:
        exp_start, exp_end = EXPECTED_ACT1_WAKE_FADE[
            scene_id
        ]
        label = f"headline wake fade {scene_id}"
        if scene_id not in parsed_fade:
            print(
                f"[FAIL] {label}: missing from "
                f"ACT1_WAKE_FADE "
                f"(expected [{exp_start:.2f}, {exp_end:.2f}])"
            )
            failures.append(label)
            continue
        found_start, found_end = parsed_fade[scene_id]
        ok = (
            abs(found_start - exp_start)
            <= WAKE_FADE_TOLERANCE_S
            and abs(found_end - exp_end)
            <= WAKE_FADE_TOLERANCE_S
            and found_start < found_end
        )
        status = "PASS" if ok else "FAIL"
        print(
            f"[{status}] {label}: "
            f"expected [{exp_start:.2f}, {exp_end:.2f}], "
            f"found [{found_start:.2f}, {found_end:.2f}]"
        )
        if not ok:
            failures.append(label)
    # Step 7: parse and compare the desktop headline
    # map and offset. The desktop grouped headline rests
    # above the same baked-in callout through Act 1, so
    # its box tops must track `hw_box[1]` scaled by
    # 1440/756 exactly as the mobile map tracks
    # `mob_hw_box[1]` at step 3.
    desk_match = re.search(
        r"const ACT1_DESKTOP_BOX_TOP_MP4\s*=\s*\{(.*?)\};",
        text,
        re.S,
    )
    if desk_match is None:
        print(
            "[FAIL] headline desktop map block: "
            "ACT1_DESKTOP_BOX_TOP_MP4 not found in js/app.js"
        )
        failures.append("headline desktop map block missing")
        return failures
    parsed_desk = {}
    for scene_key, raw_value in re.findall(
        r'"([a-z0-9-]+)"\s*:\s*([0-9.]+)',
        desk_match.group(1),
    ):
        try:
            parsed_desk[scene_key] = float(raw_value)
        except ValueError:
            print(
                f"[FAIL] headline desktop map {scene_key}: "
                f"unparsable value {raw_value!r}"
            )
            failures.append(f"headline desktop map {scene_key}")
    desk_scale = (
        DESKTOP_HEADLINE_VIDEO_HEIGHT
        / DESKTOP_HEADLINE_MASTER_HEIGHT
    )
    for scene_id in expected_scenes:
        cfg = builder.TWO_SHOT_SCENES[scene_id]
        expected = cfg["hw_box"][1] * desk_scale
        label = f"headline desktop map {scene_id}"
        if scene_id not in parsed_desk:
            print(
                f"[FAIL] {label}: missing from "
                f"ACT1_DESKTOP_BOX_TOP_MP4 "
                f"(expected {expected:.2f})"
            )
            failures.append(label)
            continue
        found = parsed_desk[scene_id]
        diff = abs(found - expected)
        ok = diff <= HEADLINE_MAP_TOLERANCE_PX
        status = "PASS" if ok else "FAIL"
        print(
            f"[{status}] {label}: "
            f"expected {expected:.2f}, found {found:.2f} "
            f"(diff {diff:.2f})"
        )
        if not ok:
            failures.append(label)
    # Step 8: parse and compare the desktop callout
    # offset scalar against its derivation constant.
    offset_match = re.search(
        r"const DESKTOP_CALLOUT_CAP_OFFSET_MP4\s*=\s*"
        r"([0-9.]+)\s*;",
        text,
    )
    label = "headline desktop scalar DESKTOP_CALLOUT_CAP_OFFSET_MP4"
    if offset_match is None:
        print(f"[FAIL] {label}: constant not found")
        failures.append(label)
    else:
        try:
            found_offset = float(offset_match.group(1))
        except ValueError:
            print(
                f"[FAIL] {label}: unparsable value "
                f"{offset_match.group(1)!r}"
            )
            failures.append(label)
        else:
            ok = (
                abs(
                    found_offset
                    - EXPECTED_DESKTOP_CALLOUT_CAP_OFFSET_MP4
                )
                <= HEADLINE_SCALAR_TOLERANCE
            )
            status = "PASS" if ok else "FAIL"
            print(
                f"[{status}] {label}: expected "
                f"{EXPECTED_DESKTOP_CALLOUT_CAP_OFFSET_MP4:.2f}"
                f", found {found_offset:.2f}"
            )
            if not ok:
                failures.append(label)
    # Step 9: Act 1 push-in sync. The builder crops a
    # box-centred window of (1 - breath * progress) during
    # frames 0 to 68, and the script headline tracking
    # mirrors that crop, so the per-scene breaths, window
    # frames and frame rate must agree in both files. The
    # script holds two breath maps (desktop and mobile);
    # each entry must equal the matching builder breath
    # within PUSH_BREATH_MAP_TOLERANCE. The script formula
    # assumes the clamped crop is bottom-anchored, which
    # holds exactly when the box centre fraction sits at
    # or below the frame bottom minus half the smallest
    # crop window: centre fraction at least
    # 1 - (1 - breath) / 2, computed per scene from its
    # own breath. Both form factors of every scene are
    # gated on that precondition and on the push-end
    # height gate below. Taking the script text as an
    # argument keeps this step mutation-testable: a test
    # may pass altered text and expect named failures.
    # Step 9a: per-scene breath map sync, both maps.
    breath_maps = (
        ("ACT1_PUSH_BREATH_DESKTOP", "act1_breath", "desktop"),
        ("ACT1_PUSH_BREATH_MOBILE", "mob_act1_breath", "mobile"),
    )
    for map_name, breath_key, form_label in breath_maps:
        block_label = f"headline push breath map {map_name}"
        map_match = re.search(
            rf"const {map_name}\s*=\s*\{{(.*?)\}};",
            text,
            re.S,
        )
        if map_match is None:
            print(
                f"[FAIL] {block_label}: "
                f"{map_name} not found in js/app.js"
            )
            failures.append(block_label)
            continue
        parsed_breath = {}
        for scene_key, raw_value in re.findall(
            r'"([a-z0-9-]+)"\s*:\s*([0-9.]+)',
            map_match.group(1),
        ):
            try:
                parsed_breath[scene_key] = float(raw_value)
            except ValueError:
                print(
                    f"[FAIL] push breath map {form_label} "
                    f"{scene_key}: unparsable value "
                    f"{raw_value!r}"
                )
                failures.append(
                    f"push breath map {form_label} {scene_key}"
                )
        for scene_id in expected_scenes:
            expected_breath = float(
                builder.TWO_SHOT_SCENES[scene_id].get(
                    breath_key, 0.0
                )
            )
            label = f"push breath map {form_label} {scene_id}"
            if scene_id not in parsed_breath:
                print(
                    f"[FAIL] {label}: missing from "
                    f"{map_name} (expected "
                    f"{expected_breath:.4f})"
                )
                failures.append(label)
                continue
            found_breath = parsed_breath[scene_id]
            diff_breath = abs(found_breath - expected_breath)
            ok = diff_breath <= PUSH_BREATH_MAP_TOLERANCE
            status = "PASS" if ok else "FAIL"
            print(
                f"[{status}] {label}: "
                f"expected {expected_breath:.4f}, "
                f"found {found_breath:.4f} "
                f"(diff {diff_breath:.4f})"
            )
            if not ok:
                failures.append(label)
    # Step 9b: window and frame-rate scalars (the scalar
    # breath is retired; the maps above replace it).
    push_scalars = (
        (
            "ACT1_PUSH_START_FRAME",
            r"const ACT1_PUSH_START_FRAME\s*=\s*([0-9.]+)\s*;",
            float(EXPECTED_ACT1_PUSH_START_FRAME),
            HEADLINE_SCALAR_TOLERANCE,
        ),
        (
            "ACT1_PUSH_END_FRAME",
            r"const ACT1_PUSH_END_FRAME\s*=\s*([0-9.]+)\s*;",
            float(EXPECTED_ACT1_PUSH_END_FRAME),
            HEADLINE_SCALAR_TOLERANCE,
        ),
        (
            "ACT1_PUSH_FPS",
            r"const ACT1_PUSH_FPS\s*=\s*([0-9.]+)\s*;",
            float(EXPECTED_ACT1_PUSH_FPS),
            HEADLINE_SCALAR_TOLERANCE,
        ),
    )
    for name, pattern, expected, tolerance in push_scalars:
        match = re.search(pattern, text)
        label = f"headline push-in scalar {name}"
        if match is None:
            print(f"[FAIL] {label}: constant not found")
            failures.append(label)
            continue
        try:
            found = float(match.group(1))
        except ValueError:
            print(
                f"[FAIL] {label}: unparsable value "
                f"{match.group(1)!r}"
            )
            failures.append(label)
            continue
        ok = abs(found - expected) <= tolerance
        status = "PASS" if ok else "FAIL"
        print(
            f"[{status}] {label}: "
            f"expected {expected:.4f}, found {found:.4f}"
        )
        if not ok:
            failures.append(label)
    # The tracking helper and its transition-dropping class
    # must both be present in the script.
    for label, marker in (
        (
            "headline push-in progress helper",
            "function act1PushProgressAt",
        ),
        (
            "headline push-in class toggle",
            'classList.toggle("act1-pushing"',
        ),
        (
            "headline push-in pushed box top",
            "pushedBoxTopMp4",
        ),
        (
            "headline push-in desktop breath lookup",
            "ACT1_PUSH_BREATH_DESKTOP[sceneId]",
        ),
        (
            "headline push-in mobile breath lookup",
            "ACT1_PUSH_BREATH_MOBILE[sceneId]",
        ),
    ):
        ok = marker in text
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {label}")
        if not ok:
            failures.append(label)
    # Builder window frames must match the expected values
    # the script scalars were just checked against.
    builder_window_ok = (
        builder.ACT1_PUSH_START_FRAME
        == EXPECTED_ACT1_PUSH_START_FRAME
        and builder.ACT1_PUSH_END_FRAME
        == EXPECTED_ACT1_PUSH_END_FRAME
    )
    status = "PASS" if builder_window_ok else "FAIL"
    print(
        f"[{status}] builder push-in window: "
        f"frames {builder.ACT1_PUSH_START_FRAME} to "
        f"{builder.ACT1_PUSH_END_FRAME} "
        f"(expected {EXPECTED_ACT1_PUSH_START_FRAME} to "
        f"{EXPECTED_ACT1_PUSH_END_FRAME})"
    )
    if not builder_window_ok:
        failures.append("builder push-in window")
    # Step 9c: per-scene breath validity, the bottom-
    # anchor precondition (per-scene breath), and the
    # push-end pure-math gate, in both form factors. The
    # push-end gate magnifies the frame-0 box height by
    # 1 / (1 - breath) and requires the pushed box to
    # stay inside the frame with end height share in
    # PUSH_END_HEIGHT_RANGE_PCT (wide, for varied breaths).
    for scene_id in expected_scenes:
        cfg = builder.TWO_SHOT_SCENES[scene_id]
        for form_label, breath_key, box, size in (
            (
                "desktop",
                "act1_breath",
                cfg["hw_box"],
                cfg.get("orig_hw_size", (1344.0, 756.0)),
            ),
            (
                "mobile",
                "mob_act1_breath",
                cfg["mob_hw_box"],
                cfg.get("orig_mob_hw_size", (756.0, 1344.0)),
            ),
        ):
            breath = float(cfg.get(breath_key, 0.0))
            label = f"push-in breath {scene_id} {form_label}"
            ok = 0.0 <= breath < 1.0
            status = "PASS" if ok else "FAIL"
            print(
                f"[{status}] {label}: builder {breath:.4f} "
                f"(required 0.0000 <= breath < 1.0000)"
            )
            if not ok:
                failures.append(label)
            centre_frac = (box[1] + box[3]) / 2.0 / size[1]
            label = f"push-in box centre {scene_id} {form_label}"
            ok = 0.0 < centre_frac < 1.0
            status = "PASS" if ok else "FAIL"
            print(
                f"[{status}] {label}: centre "
                f"{centre_frac * 100.0:.2f}% inside frame"
            )
            if not ok:
                failures.append(label)
            # Push-end pure-math gate mirrors the exact
            # clamped-centre crop helper in builder and JS.
            end_scale = 1.0 - breath
            end_label = f"push-in end height {scene_id} {form_label}"
            inside_label = f"push-in end inside frame {scene_id} {form_label}"
            if end_scale <= 0.0:
                print(f"[FAIL] {end_label}: non-positive scale")
                failures.append(end_label)
                failures.append(inside_label)
                continue
            end_height_pct = (
                box_shares(box, size)["height_pct"] / end_scale
            )
            check_range(
                failures,
                end_label,
                end_height_pct,
                PUSH_END_HEIGHT_RANGE_PCT[0],
                PUSH_END_HEIGHT_RANGE_PCT[1],
            )
            half = end_scale / 2.0
            cy_clamped = min(1.0 - half, max(half, centre_frac))
            vy0_frac = cy_clamped - half
            pushed_top_frac = (box[1] / size[1] - vy0_frac) / end_scale
            pushed_bottom_frac = (box[3] / size[1] - vy0_frac) / end_scale
            pushed_rect = (
                0.0,
                pushed_top_frac * size[1],
                size[0],
                pushed_bottom_frac * size[1],
            )
            inside_ok = rect_inside_frame(pushed_rect, size)
            status = "PASS" if inside_ok else "FAIL"
            print(
                f"[{status}] {inside_label}: top "
                f"{pushed_top_frac * 100.0:.2f}%, bottom "
                f"{pushed_bottom_frac * 100.0:.2f}% inside={inside_ok}"
            )
            if not inside_ok:
                failures.append(inside_label)
        # Centre maps mirror frame-0 box centres for exact push tracking.
    for map_name, logical_h, key_h in (
        ("ACT1_PUSH_BOX_CY_DESKTOP", 756.0, "hw_box"),
        ("ACT1_PUSH_BOX_CY_MOBILE", 1344.0, "mob_hw_box"),
    ):
        mpat = re.search(
            rf"const {map_name}\s*=\s*\{{(.*?)\}};",
            text,
            re.S,
        )
        if not mpat:
            failures.append(f"{map_name} missing")
            continue
        parsed = dict(
            (k, float(v)) for k, v in re.findall(
                r'"([a-z0-9-]+)"\s*:\s*([0-9.]+)', mpat.group(1)
            )
        )
        for scene_id, cfg in builder.TWO_SHOT_SCENES.items():
            expected_c = (
                (cfg[key_h][1] + cfg[key_h][3]) / 2.0 / logical_h
            )
            found_c = parsed.get(scene_id)
            ok = found_c is not None and abs(found_c - expected_c) <= 0.0002
            st = "PASS" if ok else "FAIL"
            print(
                f"[{st}] {map_name} {scene_id}: expected "
                f"{expected_c:.4f}, found {found_c}"
            )
            if not ok:
                failures.append(f"{map_name} {scene_id}")
    # Step 10: return every failure label found above.
    return failures


def check_critique_presence(app_js_text, css_text, index_text):
    """Verify the critique-fix markers across the three files.

    Purpose: keep the mobile headline critique fixes from
    silently unravelling, under the one-colour rule
    (rulebook section 5.3, rule 6). No per-scene dark
    variant class may appear in the script or the
    stylesheet; the grouped transform must carry no
    opacity transition (the script smoothstep drives
    opacity, so a stylesheet transition could trail
    past the wake fade); every scene must share the
    same dark translucent pill behind the grouped text
    over the same near-white base colour; and the page
    must carry the visually hidden film summary that
    assistive technology reaches instead of the
    aria-hidden headline and video.
    Args:
        app_js_text: full text of `js/app.js`.
        css_text: full text of `css/styles.css`.
        index_text: full text of `index.html`.
    Returns:
        List of failure label strings (empty on pass).
    Raises:
        Nothing. A missing marker is reported as a
        failure label with a printed `[FAIL]` line.
    Side effects: prints one `[PASS]` or `[FAIL]` line
        per marker. Reads nothing; touches no files.
    """
    # Step 1: simple presence markers in each file.
    failures = []
    presence_checks = (
        (
            "critique presence js no dark variant class",
            "act1-headline-dark" not in app_js_text,
        ),
        (
            "critique presence css no dark variant class",
            "act1-headline-dark" not in css_text,
        ),
        (
            "critique presence index sr summary",
            "cinema-headline-sr" in index_text,
        ),
        (
            "critique presence js act1-pushing toggle",
            'classList.toggle("act1-pushing"' in app_js_text,
        ),
    )
    for label, ok in presence_checks:
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {label}")
        if not ok:
            failures.append(label)
    # Step 2: the grouped headline rule must translate by
    # the custom property and must not transition opacity.
    rule_match = re.search(
        r"\.cinema-headline\.act1-near-box\s*\{(.*?)\}",
        css_text,
        re.S,
    )
    label = "critique presence css near-box rule"
    if rule_match is None:
        print(f"[FAIL] {label}: rule not found")
        failures.append(label)
    else:
        rule_body = rule_match.group(1)
        ok = (
            "translate3d(0, var(--act1-headline-dy" in rule_body
            and "transition: opacity" not in rule_body
        )
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {label}")
        if not ok:
            failures.append(label)
    # Step 3: the shared pill behind the grouped text
    # must keep its dark translucent background in every
    # scene. Legibility on bright scenes comes from this
    # pill over the one near-white text colour, never
    # from inverting the text colour per scene.
    pill_match = re.search(
        r"\.cinema-headline\.act1-near-box\s+"
        r"\.cinema-headline__text\s*\{(.*?)\}",
        css_text,
        re.S,
    )
    label = "critique presence css shared pill background"
    if pill_match is None:
        print(f"[FAIL] {label}: rule not found")
        failures.append(label)
    else:
        ok = "rgba(11, 17, 29, 0.42)" in pill_match.group(1)
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {label}")
        if not ok:
            failures.append(label)
    # Step 4: the base headline text colour must remain
    # the one near-white shared by every scene. The
    # pattern anchors at a line start so the grouped
    # pill selector (which begins a longer selector on
    # its own line) cannot be mistaken for the base rule.
    base_match = re.search(
        r"(?m)^\.cinema-headline__text\s*\{(.*?)\}",
        css_text,
        re.S,
    )
    label = "critique presence css base headline colour"
    if base_match is None:
        print(f"[FAIL] {label}: rule not found")
        failures.append(label)
    else:
        ok = "color: #f8f7f3" in base_match.group(1)
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {label}")
        if not ok:
            failures.append(label)
    # Step 5: the pushing rule must drop the transform
    # transition (and must not introduce an opacity
    # transition), so tracked writes land without lag while
    # the push-in runs.
    push_match = re.search(
        r"\.cinema-headline\.act1-near-box\.act1-pushing"
        r"\s*\{(.*?)\}",
        css_text,
        re.S,
    )
    label = "critique presence css act1-pushing rule"
    if push_match is None:
        print(f"[FAIL] {label}: rule not found")
        failures.append(label)
    else:
        rule_body = push_match.group(1)
        ok = (
            "transition: none" in rule_body
            and "transition: opacity" not in rule_body
        )
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {label}")
        if not ok:
            failures.append(label)
    # Step 6: return every failure label found above.
    return failures


def resolve_assets_dir(argument_value):
    """Resolve which assets directory to verify against.

    Purpose: precedence argument, then environment, then
    the default cache path. Kept separate for testability.
    Args:
        argument_value: the `--assets-dir` value, or None.
    Returns:
        `Path` to the assets directory to check.
    Raises: nothing. A missing directory is reported by the
        caller's file checks, not hidden here.
    Side effects: reads the environment once. No writes.
    """
    # Step 1: an explicit argument wins over everything.
    if argument_value is not None:
        return Path(argument_value)
    # Step 2: the environment variable wins over the default.
    env_value = os.environ.get("HERO_ASSETS_DIR")
    if env_value:
        return Path(env_value)
    # Step 3: fall back to the documented default cache path.
    return DEFAULT_ASSETS_DIR


def main(argv=None):
    """Run all hero consistency checks and print a summary.

    Purpose: entry point implementing walkthrough steps 1
    to 11 in the file header. Gathers every hard failure so
    one run reports all defects, not only the first.
    Args:
        argv: optional argument list (without program name);
            None means `argparse` reads `sys.argv`.
    Returns:
        0 when every hard check passes, else 1.
    Raises:
        SystemExit via `argparse` on a malformed command
        line. Builder import errors propagate: a checker
        that cannot read its constants must fail loudly.
    Side effects: prints check lines; reads master files
        and constants; writes nothing; no network calls.
    """
    # Step 1: parse the optional assets directory argument.
    parser = argparse.ArgumentParser(
        description="Verify hero image consistency rules."
    )
    parser.add_argument(
        "--assets-dir",
        type=Path,
        default=None,
        help="Hero masters directory (default: env "
        "HERO_ASSETS_DIR or the upscaled_4x cache).",
    )
    args = parser.parse_args(argv)
    # Step 2: resolve the assets directory by precedence.
    assets_dir = resolve_assets_dir(args.assets_dir)
    print(f"Assets directory: {assets_dir}")
    failures = []
    # Step 3: universal checks over every Two-Shot scene.
    # Bounds and LED containment gate every scene at
    # desktop logical size. Centre, minimum width/height
    # and top are absolute hero gates kept for
    # `city-office` only (unchanged). The four rescaled
    # scenes skip them: step 6 gates them by Act 1 to
    # Act 2 scale ratio instead, and their shares print
    # here as information for that comparison.
    for scene_id in sorted(builder.TWO_SHOT_SCENES):
        cfg = builder.TWO_SHOT_SCENES[scene_id]
        size = cfg.get("orig_hw_size", (1344.0, 756.0))
        shares = box_shares(cfg["hw_box"], size)
        prefix = f"{scene_id} hw_box"
        if scene_id == "city-office":
            check_range(
                failures,
                f"{prefix} centre",
                shares["centre_pct"],
                CENTRE_TARGET_PCT - CENTRE_TOLERANCE_PCT,
                CENTRE_TARGET_PCT + CENTRE_TOLERANCE_PCT,
            )
            check_range(
                failures,
                f"{prefix} width",
                shares["width_pct"],
                MIN_BOX_SHARE_PCT,
                100.0,
            )
            check_range(
                failures,
                f"{prefix} height",
                shares["height_pct"],
                MIN_BOX_SHARE_PCT,
                100.0,
            )
            check_range(
                failures,
                f"{prefix} top",
                shares["top_pct"],
                0.0,
                HW_TOP_MAX_PCT,
            )
        else:
            print(
                f"[INFO] {prefix} shares (scale-ratio "
                f"gated in step 6): width="
                f"{shares['width_pct']:.2f}% height="
                f"{shares['height_pct']:.2f}% centre="
                f"{shares['centre_pct']:.2f}% top="
                f"{shares['top_pct']:.2f}%"
            )
        bounds_ok = rect_inside_frame(cfg["hw_box"], size)
        status = "PASS" if bounds_ok else "FAIL"
        print(f"[{status}] {prefix} bounds: {cfg['hw_box']}")
        if not bounds_ok:
            failures.append(f"{prefix} bounds")
        check_led(
            failures,
            f"{scene_id} hw_led in hw_box",
            cfg["hw_led"],
            cfg["hw_box"],
        )
    # Step 4: `city-office` geometry from module constants.
    city = builder.TWO_SHOT_SCENES["city-office"]
    check_led(
        failures, "DESK_LED in DESK_BOX",
        builder.DESK_LED, builder.DESK_BOX,
    )
    check_led(
        failures, "MOB_LED in MOB_BOX",
        builder.MOB_LED, builder.MOB_BOX,
    )
    check_led(
        failures, "mob_hw_led in mob_hw_box",
        city["mob_hw_led"], city["mob_hw_box"],
    )
    desk_size = (builder.ORIG_DESK_W, builder.ORIG_DESK_H)
    mob_size = (builder.ORIG_MOB_W, builder.ORIG_MOB_H)
    for label, scr, size in (
        ("DESK_SCR", builder.DESK_SCR, desk_size),
        ("MOB_SCR", builder.MOB_SCR, mob_size),
    ):
        inside_ok = rect_inside_frame(scr, size)
        status = "PASS" if inside_ok else "FAIL"
        print(f"[{status}] {label} inside frame: {scr}")
        if not inside_ok:
            failures.append(f"{label} inside frame")
        check_range(
            failures,
            f"{label} aspect",
            rect_aspect(scr),
            MIN_SCREEN_ASPECT,
            MAX_SCREEN_ASPECT,
            unit="",
        )
    # Step 5: city-office native mobile Act 1 tighter
    # box gates (rulebook section 5.1, rule 5).
    mob_hw_size = city.get(
        "orig_mob_hw_size", (756.0, 1344.0)
    )
    mob_shares = box_shares(city["mob_hw_box"], mob_hw_size)
    print(
        "mob_hw_box shares: "
        f"width={mob_shares['width_pct']:.2f}% "
        f"height={mob_shares['height_pct']:.2f}% "
        f"centre={mob_shares['centre_pct']:.2f}% "
        f"top={mob_shares['top_pct']:.2f}% "
        f"bottom={mob_shares['bottom_pct']:.2f}%"
    )
    check_range(
        failures, "mob_hw_box width",
        mob_shares["width_pct"], *MOB_HW_WIDTH_RANGE,
    )
    check_range(
        failures, "mob_hw_box height",
        mob_shares["height_pct"], *MOB_HW_HEIGHT_RANGE,
    )
    check_range(
        failures, "mob_hw_box centre",
        mob_shares["centre_pct"], *MOB_HW_CENTRE_RANGE,
    )
    check_range(
        failures, "mob_hw_box top",
        mob_shares["top_pct"], *MOB_HW_TOP_RANGE,
    )
    check_range(
        failures, "mob_hw_box bottom",
        mob_shares["bottom_pct"], *MOB_HW_BOTTOM_RANGE,
    )
    # Step 6: scale-ratio gates for the four rescaled
    # non-city scenes (rulebook sections 3 and 5.1).
    # Each Act 1 frame-0 box share is divided by the
    # matching Act 2 box share: desktop `desk_box` over
    # `orig_desk_size`, mobile `mob_box` over
    # `orig_mob_size` (defaults 1344x756 and 756x1344).
    # A ratio of 1.0 means the appliance keeps its Act 2
    # apparent size across the whip-pan. Height must
    # land in SCALE_RATIO_HEIGHT_RANGE and width in
    # SCALE_RATIO_WIDTH_RANGE. This step replaces the
    # retired absolute width, height, centre and top
    # gates for these four scenes in both form factors:
    # scale-matched boxes sit on the right of the desk
    # (Act 2 centre x about 60% to 68%), so the only
    # positional gates here are inside-frame bounds and
    # LED containment. `city-office` is skipped: steps 3
    # and 5 keep its absolute hero gates untouched. The
    # step reads builder constants only, so it runs on
    # every invocation even with no masters staged; on
    # the pre-rescale oversized plates it correctly
    # FAILs until the scale-matched masters are installed.
    for scene_id in sorted(builder.TWO_SHOT_SCENES):
        if scene_id == "city-office":
            continue
        cfg = builder.TWO_SHOT_SCENES[scene_id]
        room_cfg = builder.NEW_SCENES.get(scene_id) or {}
        # Step 6a (desktop): Act 1 `hw_box` against the
        # Act 2 `desk_box` shares.
        if not room_cfg.get("desk_box"):
            print(
                f"[INFO] {scene_id} scale-ratio desktop "
                f"skipped: no desk_box in NEW_SCENES"
            )
        else:
            act1_desk_size = cfg.get(
                "orig_hw_size", (1344.0, 756.0)
            )
            act1_desk = box_shares(
                cfg["hw_box"], act1_desk_size
            )
            act2_desk_size = room_cfg.get(
                "orig_desk_size", (1344.0, 756.0)
            )
            act2_desk = box_shares(
                room_cfg["desk_box"], act2_desk_size
            )
            print(
                f"{scene_id} desktop scale shares: "
                f"Act1 width={act1_desk['width_pct']:.2f}% "
                f"height={act1_desk['height_pct']:.2f}% "
                f"Act2 width={act2_desk['width_pct']:.2f}% "
                f"height={act2_desk['height_pct']:.2f}%"
            )
            check_range(
                failures,
                f"{scene_id} scale ratio height desktop",
                act1_desk["height_pct"]
                / act2_desk["height_pct"],
                SCALE_RATIO_HEIGHT_RANGE[0],
                SCALE_RATIO_HEIGHT_RANGE[1],
                unit="x",
            )
            check_range(
                failures,
                f"{scene_id} scale ratio width desktop",
                act1_desk["width_pct"]
                / act2_desk["width_pct"],
                SCALE_RATIO_WIDTH_RANGE[0],
                SCALE_RATIO_WIDTH_RANGE[1],
                unit="x",
            )
        # Step 6b (mobile): only for scenes with a native
        # portrait Act 1 master. `mob_hw_box` against the
        # Act 2 `mob_box` shares, plus inside-frame
        # bounds (no centre gate) and LED containment.
        # The blurred-backdrop MAE gate in step 9 still
        # runs for every native master, unchanged.
        if not cfg.get("mob_hw_base"):
            continue
        native_size = cfg.get(
            "orig_mob_hw_size", (756.0, 1344.0)
        )
        shares = box_shares(cfg["mob_hw_box"], native_size)
        print(
            f"{scene_id} mob_hw_box shares: "
            f"width={shares['width_pct']:.2f}% "
            f"height={shares['height_pct']:.2f}% "
            f"centre={shares['centre_pct']:.2f}% "
            f"top={shares['top_pct']:.2f}%"
        )
        mob_bounds_ok = rect_inside_frame(
            cfg["mob_hw_box"], native_size
        )
        mob_status = "PASS" if mob_bounds_ok else "FAIL"
        print(
            f"[{mob_status}] {scene_id} mob_hw_box "
            f"bounds: {cfg['mob_hw_box']}"
        )
        if not mob_bounds_ok:
            failures.append(f"{scene_id} mob_hw_box bounds")
        check_led(
            failures,
            f"{scene_id} mob_hw_led in mob_hw_box",
            cfg["mob_hw_led"],
            cfg["mob_hw_box"],
        )
        if not room_cfg.get("mob_box"):
            print(
                f"[INFO] {scene_id} scale-ratio mobile "
                f"skipped: no mob_box in NEW_SCENES"
            )
            continue
        act2_mob_size = room_cfg.get(
            "orig_mob_size", (756.0, 1344.0)
        )
        act2_mob = box_shares(
            room_cfg["mob_box"], act2_mob_size
        )
        print(
            f"{scene_id} mobile scale shares: "
            f"Act1 width={shares['width_pct']:.2f}% "
            f"height={shares['height_pct']:.2f}% "
            f"Act2 width={act2_mob['width_pct']:.2f}% "
            f"height={act2_mob['height_pct']:.2f}%"
        )
        check_range(
            failures,
            f"{scene_id} scale ratio height mobile",
            shares["height_pct"] / act2_mob["height_pct"],
            SCALE_RATIO_HEIGHT_RANGE[0],
            SCALE_RATIO_HEIGHT_RANGE[1],
            unit="x",
        )
        check_range(
            failures,
            f"{scene_id} scale ratio width mobile",
            shares["width_pct"] / act2_mob["width_pct"],
            SCALE_RATIO_WIDTH_RANGE[0],
            SCALE_RATIO_WIDTH_RANGE[1],
            unit="x",
        )
    # Step 7: master existence and exact pixel sizes.
    # The four `city-office` files are hard requirements.
    required = {
        city["hw_base"]: DESKTOP_MASTER_SIZE,
        builder.DESK_BASE_NAME: DESKTOP_MASTER_SIZE,
        builder.MOB_BASE_NAME: MOBILE_MASTER_SIZE,
        city["mob_hw_base"]: MOBILE_MASTER_SIZE,
    }
    for filename, expected in required.items():
        path = assets_dir / filename
        if not path.is_file():
            print(f"[FAIL] master exists: {filename} missing")
            failures.append(f"master exists {filename}")
            continue
        try:
            actual = master_pixel_size(path)
        except OSError as error:
            print(f"[FAIL] master readable: {filename}: {error}")
            failures.append(f"master readable {filename}")
            continue
        size_ok = actual == expected
        status = "PASS" if size_ok else "FAIL"
        print(
            f"[{status}] master size {filename}: "
            f"{actual[0]}x{actual[1]} "
            f"(expected {expected[0]}x{expected[1]})"
        )
        if not size_ok:
            failures.append(f"master size {filename}")
    # Other scenes' hero masters: information only, so a
    # partially staged directory never fails on them.
    for scene_id in sorted(builder.TWO_SHOT_SCENES):
        if scene_id == "city-office":
            continue
        filename = builder.TWO_SHOT_SCENES[scene_id]["hw_base"]
        path = assets_dir / filename
        if path.is_file():
            print(f"[INFO] master present: {filename}")
        else:
            print(f"[INFO] master not staged: {filename}")
    # Step 8: sky gate on the native mobile Act 1 master.
    mob_hw_path = assets_dir / city["mob_hw_base"]
    if mob_hw_path.is_file():
        try:
            onset = skyline_onset_percent(mob_hw_path)
        except OSError as error:
            print(f"[FAIL] sky gate readable: {error}")
            failures.append("sky gate readable")
        else:
            check_range(
                failures,
                "skyline onset within top strip",
                onset,
                0.0,
                SKY_ONSET_LIMIT_PCT,
            )
    else:
        print("[FAIL] sky gate: native mobile master missing")
        failures.append("sky gate master missing")
    # Step 9: native portrait pixel checks for every
    # scene with `mob_hw_base` (all five scenes today):
    # exact master size for the non-city masters, whose
    # size no earlier step enforces, and the no-blur MAE
    # gate for all five, city-office included. Absent
    # files in a staging directory print an `[INFO]`
    # skip inside the helper; the default directory
    # holds every file, so all gates run there.
    for scene_id in sorted(builder.TWO_SHOT_SCENES):
        cfg = builder.TWO_SHOT_SCENES[scene_id]
        master_name = cfg.get("mob_hw_base")
        if not master_name:
            continue
        check_native_mobile_master_pixels(
            failures,
            scene_id,
            master_name,
            mobile_room_master_name(scene_id),
            assets_dir,
            enforce_size=scene_id != "city-office",
        )
    # Step 10: mobile headline map sync (rulebook
    # section 5.3, rule 5). Locate `js/app.js` relative
    # to this checker file, so the check reads the same
    # checkout the checker belongs to, never a fixed
    # absolute path. An unreadable file is one failure;
    # otherwise the helper prints its own verdicts and
    # returns its failure labels for the summary below.
    app_js_path = (
        Path(__file__).resolve().parent.parent
        / "js"
        / "app.js"
    )
    try:
        app_js_text = app_js_path.read_text(encoding="utf-8")
    except OSError as error:
        print(f"[FAIL] headline map readable: {error}")
        failures.append("headline map readable")
    else:
        failures.extend(check_headline_map_sync(app_js_text))
        # Step 10b: critique-fix presence markers. Read the
        # stylesheet and the page from the same checkout,
        # relative to this checker file, and verify the
        # markers that keep the wake fade, pill, dark
        # variant and screen-reader summary in place.
        repo_root = Path(__file__).resolve().parent.parent
        try:
            css_text = (repo_root / "css" / "styles.css").read_text(
                encoding="utf-8"
            )
            index_text = (repo_root / "index.html").read_text(
                encoding="utf-8"
            )
        except OSError as error:
            print(f"[FAIL] critique presence readable: {error}")
            failures.append("critique presence readable")
        else:
            failures.extend(
                check_critique_presence(
                    app_js_text, css_text, index_text
                )
            )
        # Step 10c: canary-wharf focus-pull bokeh
        # configuration (rulebook section 5.3, rule 15).
        # Only canary-wharf-night may set `act3_bokeh`;
        # every other scene, city-office included, must
        # leave it absent or False so the effect never
        # reaches an untouched scene. The builder maxima
        # must keep the documented radii, the helper must
        # exist, and both script breath maps must be
        # present (their values were synced in step 10).
        for scene_id in sorted(builder.TWO_SHOT_SCENES):
            bokeh_cfg = builder.TWO_SHOT_SCENES[scene_id]
            found_bokeh = bokeh_cfg.get("act3_bokeh")
            label = f"bokeh act3_bokeh {scene_id}"
            ok = (found_bokeh is True) == (
                scene_id == EXPECTED_BOKEH_SCENE
            )
            status = "PASS" if ok else "FAIL"
            print(
                f"[{status}] {label}: found "
                f"{found_bokeh!r} (expected "
                f"{'True' if scene_id == EXPECTED_BOKEH_SCENE else 'not True'})"
            )
            if not ok:
                failures.append(label)
        for radius_name, expected_radius in (
            EXPECTED_BOKEH_RADII_PX.items()
        ):
            found_radius = getattr(builder, radius_name, None)
            label = f"bokeh radius {radius_name}"
            ok = (
                found_radius is not None
                and abs(found_radius - expected_radius) <= 1e-9
            )
            status = "PASS" if ok else "FAIL"
            print(
                f"[{status}] {label}: found "
                f"{found_radius!r} (expected "
                f"{expected_radius})"
            )
            if not ok:
                failures.append(label)
        helper_ok = callable(
            getattr(builder, "_apply_focus_bokeh", None)
        )
        status = "PASS" if helper_ok else "FAIL"
        print(f"[{status}] bokeh helper _apply_focus_bokeh present")
        if not helper_ok:
            failures.append("bokeh helper present")
        for map_name in (
            "ACT1_PUSH_BREATH_DESKTOP",
            "ACT1_PUSH_BREATH_MOBILE",
        ):
            label = f"bokeh js breath map present {map_name}"
            ok = f"const {map_name}" in app_js_text
            status = "PASS" if ok else "FAIL"
            print(f"[{status}] {label}")
            if not ok:
                failures.append(label)
    # Step 11: summary, then return 0 only when the
    # failure list is empty. Every failure was already
    # printed with its measurement; list labels once more.
    if failures:
        print(f"RESULT: FAIL ({len(failures)} hard failure(s))")
        for label in failures:
            print(f"  FAILED: {label}")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    # Step 11 (process): map the verdict to the exit code.
    raise SystemExit(main())
