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
the skyline, the cross-scene native portrait box gates
hold for every scene with a native master, and every
native portrait master is sharp full-bleed imagery and
not a blurred backdrop, measured by the mean absolute
error (MAE) gate on its top strip, and the mobile
headline box-top map in `js/app.js` still mirrors the
builder `mob_hw_box` tops. It exits 0 on pass and 1 on
any hard failure.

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
   `TWO_SHOT_SCENES`: LED inside box, box inside bounds,
   horizontal centre at 50% plus or minus 1.5%, and box
   width and height each at least 14% of the frame.
4. Run `city-office` geometry checks: LED containment for
   the desktop, mobile and native mobile pairs, and screen
   rectangle bounds plus aspect for desktop and mobile.
5. Run the `city-office` native mobile Act 1 box rules on
   `mob_hw_box`: the tighter width, height, centre, top
   and bottom share ranges.
6. Run cross-scene native mobile Act 1 geometry for each
   other scene with `mob_hw_base`, from builder constants
   on every run: width 35% to 80%, height 13% to 36%,
   centre 50% plus or minus 5%, and LED inside box. The
   city tighter ranges are a subset, so city is not
   repeated here.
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
   same step asserts the Act 1 push-in sync: builder and
   script breath, window frames and frame rate, the
   script tracking helper and class toggle, and the
   bottom-anchor precondition the mirrored formula needs.
   The stylesheet pushing rule is asserted alongside the
   critique presence markers.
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
# Universal Act 1 box gates (rulebook section 3).
CENTRE_TARGET_PCT = 50.0
CENTRE_TOLERANCE_PCT = 1.5
MIN_BOX_SHARE_PCT = 14.0
# Screen aspect tolerance: a 16:9 inner fit with 1.5 to 2.05
# allowed for bezel groove measurement variation.
MIN_SCREEN_ASPECT = 1.5
MAX_SCREEN_ASPECT = 2.05
# City-office native mobile Act 1 tighter gates
# (rulebook section 5.1, rule 5), as (low, high)
# percentage ranges against the logical frame. These
# ranges are a subset of the cross-scene ranges below.
MOB_HW_WIDTH_RANGE = (55.0, 80.0)
MOB_HW_HEIGHT_RANGE = (13.0, 24.0)
MOB_HW_CENTRE_RANGE = (49.0, 51.0)
MOB_HW_TOP_RANGE = (60.0, 74.0)
MOB_HW_BOTTOM_RANGE = (78.0, 88.0)
# Cross-scene native portrait gates (rulebook section
# 5.1, rules 1 to 3), applied to every non-city scene
# with `mob_hw_base`. The centre range is 50% plus or
# minus 5% of frame width.
NATIVE_MOB_HW_WIDTH_RANGE = (35.0, 80.0)
NATIVE_MOB_HW_HEIGHT_RANGE = (13.0, 36.0)
NATIVE_MOB_HW_CENTRE_RANGE = (45.0, 55.0)
# Dead-space top gate for native mobile Act 1 boxes
# (rulebook section 5.3, rule 13). The preferred band
# after trimming is a box top at 55% to 70% of frame
# height. The hard gate sits at 76% because the width
# gate above binds first on wide low boxes: trimming
# hampstead-garden deeper than a 74.5% top would push
# its width past the 80% gate, so 76% is the tightest
# feasible hard bound across all five scenes.
NATIVE_MOB_HW_TOP_RANGE = (0.0, 76.0)
# Desktop Act 1 box-top hard gate (same rule). Desktop
# preferred band after trimming is 58% to 68% where the
# scenery allows; 72% is the hard ceiling, which the
# untrimmed city-office plate (71.83%) already meets.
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
# carries act1_breath and mob_act1_breath of 0.1304 in the
# builder, giving a box-centred crop from magnification
# 1.00 to 1.15 (1 / (1 - 0.1304) = 1.1499) over frames 0 to
# 68 at 24 frames per second. The same three numbers are
# tabulated in `js/app.js` as ACT1_PUSH_BREATH,
# ACT1_PUSH_START_FRAME, ACT1_PUSH_END_FRAME and
# ACT1_PUSH_FPS, and the headline tracking there mirrors
# the builder `_act1_crop` bottom-anchored transform. The
# checker asserts the builder values, the script values
# and the bottom-anchor precondition for every scene.
EXPECTED_ACT1_PUSH_BREATH = 0.1304
EXPECTED_ACT1_PUSH_START_FRAME = 0
EXPECTED_ACT1_PUSH_END_FRAME = 68
EXPECTED_ACT1_PUSH_FPS = 24
ACT1_PUSH_BREATH_TOLERANCE = 0.0001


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
    enforce_size,
):
    """Run the file-based gates on one native Act 1 master.

    Purpose: the pixel half of rulebook section 5.1 for
    one scene: exact 1530x2720 master size where this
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
        size_ok = actual == MOBILE_MASTER_SIZE
        status = "PASS" if size_ok else "FAIL"
        print(
            f"[{status}] master size {master_name}: "
            f"{actual[0]}x{actual[1]} "
            f"(expected {MOBILE_MASTER_SIZE[0]}x"
            f"{MOBILE_MASTER_SIZE[1]})"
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
    # mirrors that crop, so the breath, window frames and
    # frame rate must agree in both files. The script
    # formula assumes the clamped crop is bottom-anchored,
    # which holds exactly when the box centre fraction sits
    # at or below the frame bottom minus half the smallest
    # crop window: centre fraction at least
    # 1 - (1 - breath) / 2. Both form factors of every scene
    # are gated on that precondition.
    push_scalars = (
        (
            "ACT1_PUSH_BREATH",
            r"const ACT1_PUSH_BREATH\s*=\s*([0-9.]+)\s*;",
            EXPECTED_ACT1_PUSH_BREATH,
            ACT1_PUSH_BREATH_TOLERANCE,
        ),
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
    # Per-scene breath values and the bottom-anchor
    # precondition, in both form factors.
    min_centre_frac = 1.0 - (1.0 - EXPECTED_ACT1_PUSH_BREATH) / 2.0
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
            ok = (
                abs(breath - EXPECTED_ACT1_PUSH_BREATH)
                <= ACT1_PUSH_BREATH_TOLERANCE
            )
            status = "PASS" if ok else "FAIL"
            print(
                f"[{status}] {label}: "
                f"expected {EXPECTED_ACT1_PUSH_BREATH:.4f}, "
                f"found {breath:.4f}"
            )
            if not ok:
                failures.append(label)
            centre_frac = (box[1] + box[3]) / 2.0 / size[1]
            label = (
                f"push-in bottom anchor {scene_id} {form_label}"
            )
            ok = centre_frac >= min_centre_frac
            status = "PASS" if ok else "FAIL"
            print(
                f"[{status}] {label}: centre "
                f"{centre_frac * 100.0:.2f}% "
                f"(required >= {min_centre_frac * 100.0:.2f}%)"
            )
            if not ok:
                failures.append(label)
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


def check_canary_single_brief_led_pulse(
    builder_text: str, builder_globals: dict | None = None
) -> list[str]:
    """Verify canary-wharf-night single brief LED pulse rule.

    Rule (rulebook section 3 rule 14 and `AGENTS.local.md` policy 5,
    operator 1 January 2027): canary-wharf-night Act 1 and Act 2 must
    each have one single brief LED pulse (`led_pulse_style` =
    `"single_brief"`), subtle pinpoint glow (`led_glow_style` =
    `"pinpoint"`, `led_ripples` False) and no double-swell loop on
    canary. Also checks `_single_brief_curve` is unimodal (one peak)
    and settles to its baseline when the function is importable.
    """
    failures: list[str] = []
    required_markers = [
        '"led_pulse_style": "single_brief"',
        '"led_glow_style": "pinpoint"',
        '"led_ripples": False',
        'style=pulse_style',
        '_single_brief_curve(i - 1, 0, 45, 14, 0.22)',
        'led_glow=lg',
        'if led_glow > 0.02:\n            # Single brief Act-2 LED pulse',
        '"smooth_zoom": True',
        'def _crop_resize_float(',
        'def _whip_pan_continuous(',
        '"act2_led_glow": True',
    ]
    for marker in required_markers:
        ok = marker in builder_text
        label = f"canary single-brief marker {marker[:36]!r}"
        print(f"[{'PASS' if ok else 'FAIL'}] {label}")
        if not ok:
            failures.append(label)

    if builder_globals and "_single_brief_curve" in builder_globals:
        fn = builder_globals["_single_brief_curve"]
        vals = [fn(i, 0, 45, 14, 0.22) for i in range(46)]
        pk = max(range(len(vals)), key=lambda i: vals[i])
        uni = (
            all(vals[i] <= vals[i + 1] + 1e-9 for i in range(pk))
            and all(
                vals[i] >= vals[i + 1] - 1e-9
                for i in range(pk, len(vals) - 1)
            )
        )
        print(f"[{'PASS' if uni else 'FAIL'}] canary single-brief curve unimodal")
        if not uni:
            failures.append("canary single-brief curve unimodal")
    return failures


def check_smooth_mobile_act1_no_wobble(builder_text: str, ns: dict) -> list:
    """Verify smooth_zoom mobile Act 1 push-in has zero horizontal reversal.

    Operator 2 January 2027 on Canary Wharf mobile: *"The mobile
    movie zoom in for Canary wharf moves just a tiny bit left and
    right which makes the zoom in look wobbly and not smooth."*
    Cause was `_act1_crop` left-edge clamp (`vx0 = 0`) releasing
    mid-push for `mob_hw_box` centres left of 50%, so left
    features drifted right then reversed left. Smooth scenes
    must use `_act1_mobile_smooth_crop` and produce strictly
    monotonic left/right feature drift on frames 0..68 and a
    bottom-anchored `vy0` identical to `_act1_crop`.
    """
    failures = []
    marker = "vx0, vy0, cw, ch = _act1_mobile_smooth_crop("
    if marker not in builder_text:
        print(f"[FAIL] smooth mobile Act 1 marker {marker!r}")
        failures.append("smooth mobile Act 1 helper call missing")
    fn = ns.get("_act1_mobile_smooth_crop")
    crop_old = ns.get("_act1_crop")
    push_fn = ns.get("_act1_push_zoom")
    if fn is None or crop_old is None or push_fn is None:
        print("[FAIL] smooth mobile Act 1 helper missing from builder namespace")
        return failures + ["smooth mobile Act 1 helper missing"]
    cfg = ns["TWO_SHOT_SCENES"].get("canary-wharf-night", {})
    mb = cfg.get("mob_hw_box")
    omw, omh = cfg.get("orig_mob_hw_size", (756.0, 1344.0))
    breath = float(cfg.get("mob_act1_breath", 0.1304))
    if not mb:
        print("[FAIL] canary mob_hw_box missing for wobble check")
        return failures + ["canary mob_hw_box missing"]
    bw2, bh2 = 1530.0, 2720.0
    cx_frac = (mb[0] + mb[2]) / (2.0 * omw)
    cy_frac = (mb[1] + mb[3]) / (2.0 * omh)
    l_xs, r_xs = [], []
    for i in range(69):
        z = push_fn(i, 0, 68)
        msf = 1.0 - breath * z
        vx0, vy0, cw, ch = fn(bw2, bh2, cx_frac, cy_frac, msf, z)
        _, vy0_ref, _, _ = crop_old(bw2, bh2, cx_frac, cy_frac, msf)
        if abs(vy0 - vy0_ref) > 1e-6:
            print(f"[FAIL] smooth mobile vy0 diverges from bottom clamp at f{i}")
            failures.append("smooth mobile vy0 diverges from bottom clamp")
            break
        l_xs.append(((0.25 * bw2) - vx0) / cw * 540.0)
        r_xs.append(((0.75 * bw2) - vx0) / cw * 540.0)
    l_mono = all(l_xs[i + 1] <= l_xs[i] + 1e-7 for i in range(len(l_xs) - 1))
    r_mono = all(r_xs[i + 1] >= r_xs[i] - 1e-7 for i in range(len(r_xs) - 1))
    ok = l_mono and r_mono
    print(
        f"[{'PASS' if ok else 'FAIL'}] canary mobile Act 1 smooth_zoom "
        f"monotonic lateral motion (left feature {l_xs[0]:.2f}->{l_xs[-1]:.2f}, "
        f"right feature {r_xs[0]:.2f}->{r_xs[-1]:.2f})"
    )
    if not ok:
        failures.append("canary mobile Act 1 monotonic lateral motion")
    return failures


# Forensic CV-verified Lease Archive chassis proportion audit
# (2 January 2027, independent native Canny/Hough + sub-pixel Sobel
# measurement — operator 2 January 2027: *"Have an agent critique the
# proportions as there appears to be 2 different paid of sizes that
# are masked by the fact that your vision can't do edge detection on
# the 2d surfaces"*). Measured chassis `FbH/Fw` below parting seam:
# `desk_a1` 0.289, `mob_a1` 0.289, `desk_a2` 0.257, `mob_a2` 0.257
# (cross-form-factor body-to-outer-width shares all 0.231–0.236).
HAMPSTEAD_VERIFIED_BOXES = {
    "hw_box": (506.45, 485.95, 835.75, 644.58),
    "desk_box": (875.32, 528.53, 1048.43, 614.89),
    "mob_hw_box": (138.95, 961.43, 615.71, 1210.8),
    "mob_box": (476.2, 995.2, 610.0, 1080.1),
}


# Cross-scene native-CV-audited mobile Act 2 and Canary Act 1
# geometry locks (2 January 2027 cross-scene proportion audit —
# operator: *"Once finished do the same anylsis on the other
# devices and fix any ratio issues"*):
# - `city-office` `MOB_BOX` / `MOB_LED` locked to the CV-verified
#   slim chassis of `city-prop-mob-a2-v2` `turn02` (the live Act 2
#   chassis had `Hb/Wf` 0.275 vs canonical 0.237, fixed to ~0.22).
# - `harley-street-clinic` `mob_box` / `mob_led` locked to the
#   single round groove-bead LED master of `harley-ledfix-mob-a2`
#   `turn03` (old master had a second amber dot at (544, 1067) on
#   the cream panel and `mob_led` pointed at that extra dot).
# - `canary-wharf-night` `mob_hw_box` locked to true outer chassis
#   bounds (old stale box x0=149.22 sat on window/desk 33 px left
#   of the device and top 888.92 sat 51 px above the lid).
VERIFIED_MOBILE_GEOMETRY_LOCKS = {
    "city-office": {
        "kind": "city_mob_box",
        "box_expected": (523.5, 1027.0, 733.5, 1097.0),
        "led_expected": (560.12, 1081.09),
    },
    "harley-street-clinic": {
        "kind": "new_scene_mob",
        "box_expected": (506, 961, 571, 1080),
        "led_expected": (564.28, 1067.93),
    },
    "canary-wharf-night": {
        "kind": "mob_hw_box",
        "box_expected": (182.0, 940.0, 589.0, 1166.0),
        "led_expected": (451.72, 1029.94),
    },
}


def check_mobile_smooth_zoom_anti_alias(
    builder_text: str, builder
) -> list:
    """Verify mobile smooth_zoom crops use anti-aliased Lanczos pipeline.

    Rule (operator, 2 January 2027: *"On some of the mobile images for
    the devices I can see 'tears' or jagged edges on diagonal lines on
    the edges of the devices... I can see this on the canary wharf
    device... And the garden background where the door are open"*):
    `Image.transform(AFFINE, BICUBIC)` point-samples without area
    anti-aliasing (Pillow's `transform` does not support LANCZOS),
    producing staircase tears on diagonal edges when minifying 1530×2720
    masters to 540×960. Mobile `smooth_zoom` scenes must call
    `_crop_resize_float` with `anti_alias=True` (half-size Lanczos
    pre-filter + 2x supersampled float affine + Lanczos downsample).
    Checks:
    1. `anti_alias=True` appears in `scripts/build_hero_demo.py` at the
       mobile `smooth_zoom` call sites (`anti_alias=True,` >= 4 sites).
    2. Functional test: renders a sharp 24° diagonal on a synthetic
       1530×2720 master and verifies that `anti_alias=True` reduces
       centreline RMS deviation from the true geometric line to less
       than 65% of the un-antialiased render (`0.043` px vs `0.123` px
       measured on introduction — catches both removal of the flag
       and silent regression to point-sampling).
    Returns list of failure strings (empty on pass).
    """
    failures = []
    count_aa = builder_text.count("anti_alias=True")
    ok_markers = (
        count_aa >= 4
        and "_get_half_lanczos_master" in builder_text
        and "def _crop_resize_float(" in builder_text
    )
    print(
        f"[{'PASS' if ok_markers else 'FAIL'}] mobile smooth_zoom "
        f"anti_alias=True markers present ({count_aa} call sites >= 4)"
    )
    if not ok_markers:
        failures.append("mobile smooth_zoom anti_alias markers missing")

    h_m, w_m = 2720, 1530
    yy, xx = np.mgrid[0:h_m, 0:w_m]
    dist = np.abs(yy - (1000.0 + 0.42 * (xx - 500.0)))
    arr = np.where(dist < 6.0, 235, 25).astype(np.uint8)
    im = Image.fromarray(arr).convert("RGB")
    vx0, vy0, cw, ch = 20.0, 50.0, 1480.0, 2630.0
    fn = getattr(builder, "_crop_resize_float", None)
    if fn is None:
        failures.append("_crop_resize_float missing")
        return failures

    def _rms(flag):
        out = np.asarray(
            fn(im, vx0, vy0, cw, ch, 540, 960, anti_alias=flag),
            dtype=np.float32,
        ).mean(axis=2)
        ys_m, ys_e = [], []
        for j in range(180, 360):
            y_exp = (
                1000.0 + 0.42 * (vx0 + (j + 0.5) * cw / 540.0 - 500.0) - vy0
            ) / ch * 960.0
            yc = int(round(y_exp))
            seg = np.maximum(0.0, out[yc - 14:yc + 14, j] - 40.0)
            if seg.sum() > 50:
                ys_m.append(
                    yc - 14
                    + float(
                        np.sum(np.arange(len(seg)) * seg) / seg.sum()
                    )
                )
                ys_e.append(y_exp)
        res = np.array(ys_m) - np.array(ys_e)
        xa = np.arange(len(res))
        m, c = np.polyfit(xa, res, 1)
        r = res - (m * xa + c)
        return float(np.sqrt(np.mean(r * r)))

    try:
        r_noaa = _rms(False)
        r_aa = _rms(True)
    except Exception as exc:
        print(f"[FAIL] mobile anti-alias functional check raised: {exc}")
        return failures + [f"mobile anti-alias check raised {exc}"]
    ok_aa = r_aa < 0.65 * max(1e-6, r_noaa)
    print(
        f"[{'PASS' if ok_aa else 'FAIL'}] mobile anti-alias synthetic "
        f"diagonal RMS: AA={r_aa:.4f} px vs non-AA={r_noaa:.4f} px "
        f"(AA < 65% of non-AA)"
    )
    if not ok_aa:
        failures.append("mobile anti-alias functional diagonal RMS")
    return failures


def check_cross_scene_mobile_geometry_locks(builder) -> list:
    """Verify mobile Act 2 and Canary Act 1 mobile constants stay CV-locked.

    Purpose: fail closed if `MOB_BOX`/`MOB_LED` (`city-office`),
    `NEW_SCENES[sid]["mob_box"]`/`["mob_led"]` (Harley) or
    `mob_hw_box`/`mob_hw_led` (Canary) drift away from the exact
    tuples verified by native Canny/Sobel edge detection and
    3-critic proportion review. Tolerance 0.6 logical px (builder
    rounding safe, stale/off-LED values rejected).
    Args:
        builder: imported `scripts/build_hero_demo.py` module.
    Returns:
        List of failure label strings (empty on pass).
    """
    failures = []
    cfg_city = builder.TWO_SHOT_SCENES.get("city-office", {})
    for sid, spec in VERIFIED_MOBILE_GEOMETRY_LOCKS.items():
        kind = spec["kind"]
        if kind == "city_mob_box":
            act_box = getattr(builder, "MOB_BOX", None)
            act_led = getattr(builder, "MOB_LED", None)
        elif kind == "new_scene_mob":
            ncfg = getattr(builder, "NEW_SCENES", {}).get(sid, {})
            act_box = ncfg.get("mob_box")
            act_led = ncfg.get("mob_led")
        else:
            cfg = builder.TWO_SHOT_SCENES.get(sid, {})
            act_box = cfg.get("mob_hw_box")
            act_led = cfg.get("mob_hw_led")
        exp_box, exp_led = spec["box_expected"], spec["led_expected"]
        for label, act, exp in (("box", act_box, exp_box), ("led", act_led, exp_led)):
            if not act or len(act) != len(exp):
                print(f"[FAIL] {sid} mobile {label} missing or malformed: {act}")
                failures.append(f"{sid} mobile {label} malformed")
                continue
            max_d = max(abs(float(a) - float(e)) for a, e in zip(act, exp))
            ok = max_d <= 0.6
            print(
                f"[{'PASS' if ok else 'FAIL'}] {sid} mobile {label} matches "
                f"CV-audited value (max delta {max_d:.2f} logical px <= 0.6)"
            )
            if not ok:
                failures.append(f"{sid} mobile {label} deviates from CV audit")
    return failures


def check_hampstead_act_pair_proportions(builder, assets_dir: Path) -> list:
    """Verify Lease Archive keeps its forensic-CV-verified proportions.

    Locks `hw_box`, `desk_box`, `mob_hw_box` and `mob_box` to the exact
    tuples verified by native Canny/Hough + sub-pixel Sobel proportion
    audit (tolerance 0.6 logical px) so any future silent coordinate
    change that breaks cross-act chassis parity or drifts `box` off the
    device body fails closed. Also checks 2D `W/H` parity (<=12% on
    desktop pair and <=25% on mobile pair, which sits at a slightly
    different Act 2 elevation) and `led` containment. Returns failure
    label strings (empty on pass).
    """
    failures = []
    cfg = builder.TWO_SHOT_SCENES.get("hampstead-garden", {})
    ncfg = getattr(builder, "NEW_SCENES", {}).get("hampstead-garden", {})
    actual_map = {
        "hw_box": cfg.get("hw_box"),
        "desk_box": ncfg.get("desk_box"),
        "mob_hw_box": cfg.get("mob_hw_box"),
        "mob_box": ncfg.get("mob_box"),
    }
    for key, expected in HAMPSTEAD_VERIFIED_BOXES.items():
        act = actual_map.get(key)
        if not act or len(act) != 4:
            print(f"[FAIL] hampstead {key} missing or malformed: {act}")
            failures.append(f"hampstead {key} malformed")
            continue
        max_d = max(abs(float(a) - float(e)) for a, e in zip(act, expected))
        ok = max_d <= 0.6
        print(
            f"[{'PASS' if ok else 'FAIL'}] hampstead {key} matches "
            f"forensic-CV-audited box (max delta {max_d:.2f} logical px <= 0.6)"
        )
        if not ok:
            failures.append(f"hampstead {key} deviates from forensic audit")

    for label, b1, b2, tol in (
        ("desktop", cfg.get("hw_box"), ncfg.get("desk_box"), 0.12),
        ("mobile", cfg.get("mob_hw_box"), ncfg.get("mob_box"), 0.25),
    ):
        if b1 and b2:
            r1 = (b1[2] - b1[0]) / max(1e-6, b1[3] - b1[1])
            r2 = (b2[2] - b2[0]) / max(1e-6, b2[3] - b2[1])
            diff = abs(r1 - r2) / r2
            ok = diff <= tol
            print(
                f"[{'PASS' if ok else 'FAIL'}] hampstead {label} 2D W/H "
                f"parity (A1={r1:.3f}, A2={r2:.3f}, diff {diff*100:.1f}%)"
            )
            if not ok:
                failures.append(f"hampstead {label} 2D W/H parity")

    for lbl, led, box in (
        ("hw_led in hw_box", cfg.get("hw_led"), cfg.get("hw_box")),
        ("desk_led in desk_box", ncfg.get("desk_led"), ncfg.get("desk_box")),
        ("mob_hw_led in mob_hw_box", cfg.get("mob_hw_led"), cfg.get("mob_hw_box")),
        ("mob_led in mob_box", ncfg.get("mob_led"), ncfg.get("mob_box")),
    ):
        if led and box and not (box[0] < led[0] < box[2] and box[1] < led[1] < box[3]):
            print(f"[FAIL] hampstead {lbl}: {led} not in {box}")
            failures.append(f"hampstead {lbl}")
    return failures


def _patch_micro_contrast(rgb_float, roi, logical_w, logical_h):
    """Mean p90-p10 contrast over 12x6 sub-tiles in canonical space."""
    import cv2

    h, w = rgb_float.shape[:2]
    x0, y0, x1, y1 = roi
    px0 = max(0, int(round(x0 * w / logical_w)))
    py0 = max(0, int(round(y0 * h / logical_h)))
    px1 = min(w, int(round(x1 * w / logical_w)))
    py1 = min(h, int(round(y1 * h / logical_h)))
    if px1 - px0 < 6 or py1 - py0 < 4:
        return 0.0
    patch = rgb_float[py0:py1, px0:px1]
    lum = 0.2126 * patch[..., 0] + 0.7152 * patch[..., 1] + 0.0722 * patch[..., 2]
    small = cv2.resize(lum.astype(np.float32), (160, 48), interpolation=cv2.INTER_AREA)
    vals = []
    for yy in range(0, 48 - 6 + 1, 6):
        for xx in range(0, 160 - 12 + 1, 12):
            tile = small[yy:yy + 6, xx:xx + 12]
            vals.append(
                float(np.percentile(tile, 90) - np.percentile(tile, 10))
            )
    return float(np.mean(vals)) if vals else 0.0


def check_act2_keyboard_and_mouse_rule(
    failures: list[str], builder, assets_dir: Path
) -> None:
    """Enforce Act 2 keyboard + mouse across every scene (all scenes).

    Rule (operator, 1 January 2027 — `AGENTS.local.md` policy 5 and
    rulebook section 3.1): every Two-Shot Act 2 room master
    (`desk_base` and `mob_base`, desktop and mobile) must contain a
    keyboard and mouse in front of the monitor's stand base, clear
    of the screen rectangle and appliance box. Checks:
    1. Presence of calibrated `ACT2_KEYBOARD_MOUSE` ROIs for every
       Two-Shot scene in `builder.TWO_SHOT_SCENES` for both `desk`
       and `mob`, with `wood_ref` provided.
    2. Non-overlap of keyboard/mouse ROIs with `desk_scr`/`mob_scr`
       and with `desk_box`/`mob_box` (pure geometry check).
    3. When the master file is staged in `assets_dir`, measures
       micro-contrast of keyboard and mouse patches vs the adjacent
       bare wood reference strip — a keyboard-free bare desk fails.
    """
    kb_cfg = getattr(builder, "ACT2_KEYBOARD_MOUSE", {})
    for scene_id in sorted(builder.TWO_SHOT_SCENES):
        if scene_id not in kb_cfg:
            failures.append(f"act2 keyboard config missing {scene_id}")
            print(f"[FAIL] act2 keyboard config missing {scene_id}")
            continue
        for form in ("desk", "mob"):
            spec = kb_cfg[scene_id].get(form)
            label = f"act2 kbd/mouse {scene_id} {form}"
            if not spec or not all(k in spec for k in ("keyboard", "mouse", "wood_ref")):
                print(f"[FAIL] {label} config incomplete")
                failures.append(f"{label} config")
                continue

            # Pure geometry: ROIs must be inside frame, and keyboard
            # and mouse must NOT overlap screen or appliance box.
            lw, lh = (1344.0, 756.0) if form == "desk" else (756.0, 1344.0)
            scr_key = "desk_scr" if form == "desk" else "mob_scr"
            box_key = "desk_box" if form == "desk" else "mob_box"
            if scene_id == "city-office":
                scr = builder.DESK_SCR if form == "desk" else builder.MOB_SCR
                box = builder.DESK_BOX if form == "desk" else builder.MOB_BOX
                master_name = (
                    builder.DESK_BASE_NAME if form == "desk"
                    else builder.MOB_BASE_NAME
                )
            else:
                ncfg = builder.NEW_SCENES[scene_id]
                scr, box = ncfg[scr_key], ncfg[box_key]
                master_name = ncfg["desk_base" if form == "desk" else "mob_base"]
            def overlaps(r1, r2):
                return (
                    r1[0] < r2[2] and r1[2] > r2[0]
                    and r1[1] < r2[3] and r1[3] > r2[1]
                )

            # Operator cross-scene audit (2 January 2027): a
            # `mouse` ROI sitting on keyboard numpad keys or a
            # `wood_ref` ROI touching stand bases/keyboards gave
            # false-pass contrast. Require all three ROIs to sit
            # wholly inside frame and be pairwise disjoint and
            # disjoint from `scr` and `box` (`wood_ref` included).
            kb, ms, wr = spec["keyboard"], spec["mouse"], spec["wood_ref"]
            geom_ok = (
                kb[0] >= 0 and kb[2] <= lw and kb[1] >= 0 and kb[3] <= lh
                and ms[0] >= 0 and ms[2] <= lw and ms[1] >= 0 and ms[3] <= lh
                and wr[0] >= 0 and wr[2] <= lw and wr[1] >= 0 and wr[3] <= lh
                and not overlaps(kb, scr) and not overlaps(ms, scr)
                and not overlaps(wr, scr)
                and not overlaps(kb, box) and not overlaps(ms, box)
                and not overlaps(wr, box)
                and not overlaps(kb, ms) and not overlaps(kb, wr)
                and not overlaps(ms, wr)
            )
            print(
                f"[{'PASS' if geom_ok else 'FAIL'}] {label} "
                f"clear of screen/box/pairwise overlap"
            )
            if not geom_ok:
                failures.append(f"{label} overlap")

            mpath = assets_dir / master_name
            if not mpath.is_file():
                print(f"[INFO] {label} pixel check skipped (master absent)")
                continue
            with Image.open(mpath) as im:
                rgb = np.asarray(im.convert("RGB"), dtype=np.float64)
            kc = _patch_micro_contrast(rgb, kb, lw, lh)
            mc = _patch_micro_contrast(rgb, ms, lw, lh)
            rc = _patch_micro_contrast(rgb, spec["wood_ref"], lw, lh)
            min_mouse_vs_ref = float(spec.get("min_mouse_vs_ref_ratio", 1.2))
            pix_ok = (
                kc >= spec["min_kbd_contrast"]
                and mc >= spec["min_mouse_contrast"]
                and kc >= rc * spec["min_kbd_vs_ref_ratio"]
                and mc >= rc * min_mouse_vs_ref
            )
            print(
                f"[{'PASS' if pix_ok else 'FAIL'}] {label} pixels: "
                f"kbd={kc:.1f} (>={spec['min_kbd_contrast']}), "
                f"mouse={mc:.1f} (>={spec['min_mouse_contrast']}, "
                f"{mc / max(1e-6, rc):.2f}x ref >={min_mouse_vs_ref}), "
                f"wood_ref={rc:.1f}"
            )
            if not pix_ok:
                failures.append(f"{label} pixels")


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
    # Each scene contributes centre, width, height, bounds
    # and LED containment gates at desktop logical size.
    for scene_id in sorted(builder.TWO_SHOT_SCENES):
        cfg = builder.TWO_SHOT_SCENES[scene_id]
        size = cfg.get("orig_hw_size", (1344.0, 756.0))
        shares = box_shares(cfg["hw_box"], size)
        prefix = f"{scene_id} hw_box"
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
    # Step 6: cross-scene native mobile Act 1 geometry
    # for the four converted scenes (rulebook section
    # 5.1, rules 1 to 4). These gates read builder
    # constants directly, so they run on every invocation
    # even when a staging directory holds no master
    # files. `city-office` is skipped here: its tighter
    # Step 5 ranges are a subset of the cross-scene
    # ranges (55-80 inside 35-80, 13-24 inside 13-36 and
    # 49-51 inside 45-55) and its LED containment ran in
    # Step 4, so wider city gates would add nothing.
    for scene_id in sorted(builder.TWO_SHOT_SCENES):
        if scene_id == "city-office":
            continue
        cfg = builder.TWO_SHOT_SCENES[scene_id]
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
        prefix = f"{scene_id} mob_hw_box"
        check_range(
            failures, f"{prefix} width",
            shares["width_pct"], *NATIVE_MOB_HW_WIDTH_RANGE,
        )
        check_range(
            failures, f"{prefix} height",
            shares["height_pct"], *NATIVE_MOB_HW_HEIGHT_RANGE,
        )
        check_range(
            failures, f"{prefix} centre",
            shares["centre_pct"], *NATIVE_MOB_HW_CENTRE_RANGE,
        )
        check_range(
            failures, f"{prefix} top",
            shares["top_pct"], *NATIVE_MOB_HW_TOP_RANGE,
        )
        check_led(
            failures,
            f"{scene_id} mob_hw_led in mob_hw_box",
            cfg["mob_hw_led"],
            cfg["mob_hw_box"],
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
    # Step 10b: cross-scene Act 2 keyboard and mouse rule.
    try:
        check_act2_keyboard_and_mouse_rule(failures, builder, assets_dir)
    except Exception as error:
        print(f"[FAIL] act2 keyboard/mouse check error: {error}")
        failures.append("act2 keyboard/mouse check error")

    # Step 10c: canary single brief LED pulse presence and curve check.
    try:
        builder_path = Path(__file__).resolve().parent / "build_hero_demo.py"
        builder_text = builder_path.read_text(encoding="utf-8")
        ns: dict = {"__file__": str(builder_path)}
        exec(compile(builder_text, str(builder_path), "exec"), ns)
        failures.extend(check_canary_single_brief_led_pulse(builder_text, ns))
        failures.extend(check_smooth_mobile_act1_no_wobble(builder_text, ns))
        failures.extend(check_hampstead_act_pair_proportions(builder, assets_dir))
        failures.extend(check_cross_scene_mobile_geometry_locks(builder))
        failures.extend(
            check_mobile_smooth_zoom_anti_alias(builder_text, builder)
        )
    except Exception as error:
        print(f"[FAIL] canary single-brief check error: {error}")
        failures.append("canary single-brief check error")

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
