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
and the native mobile Act 1 master has no excess sky above
the skyline. It exits 0 on pass and 1 on any hard failure.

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
   and exposes `TWO_SHOT_SCENES`, `DESK_SCR`, `DESK_BOX`,
   `DESK_LED`, `MOB_SCR`, `MOB_BOX`, `MOB_LED`,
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

NARRATIVE WALKTHROUGH (execution order, steps 1 to 9):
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
5. Run native mobile Act 1 box rules on `mob_hw_box`:
   width, height, centre, top and bottom share ranges.
6. Verify the four `city-office` master files exist and
   match their exact pixel sizes; report other scenes'
   desktop hero masters as information only, never a fail,
   so the checker works on a partially staged directory.
7. Run the sky gate on the native mobile master: downscale
   it to one third size, take the sky colour baseline from
   the top rows, then find the first row where skyline
   pixels occupy enough of the centre glass strip. The
   detected onset must lie within the top 12% of height.
8. Print one `[PASS]`, `[FAIL]` or `[INFO]` line per check,
   with the measured value, so failures explain themselves.
9. Print a summary and return 0 if all hard checks passed,
   else 1. The caller maps this to the process exit code.
==============================================================================
"""

import argparse
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image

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
# Native mobile Act 1 box gates (rulebook section 5.1), as
# (low, high) percentage ranges against the logical frame.
MOB_HW_WIDTH_RANGE = (55.0, 80.0)
MOB_HW_HEIGHT_RANGE = (13.0, 24.0)
MOB_HW_CENTRE_RANGE = (49.0, 51.0)
MOB_HW_TOP_RANGE = (60.0, 74.0)
MOB_HW_BOTTOM_RANGE = (78.0, 88.0)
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
    to 9 in the file header. Gathers every hard failure so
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
    # Step 5: native mobile Act 1 box gates (section 5.1).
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
    # Step 6: master existence and exact pixel sizes.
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
    # Step 7: sky gate on the native mobile Act 1 master.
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
    # Step 8: summary. Every failure was already printed
    # with its measurement; list the labels once more.
    # Step 9: return 0 only when the failure list is empty.
    if failures:
        print(f"RESULT: FAIL ({len(failures)} hard failure(s))")
        for label in failures:
            print(f"  FAILED: {label}")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    # Step 9 (process): map the verdict to the exit code.
    raise SystemExit(main())
