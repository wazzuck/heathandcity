#!/usr/bin/env python3
"""
==============================================================================
FILE: scripts/build_hero_demo.py
==============================================================================

PURPOSE:
Generates dual art-directed H.264 MP4 hero openers and Frame-0 WebP posters
for heathandcity.com:
- Desktop 16:9 HD (1440x810): sunlit London executive office zooming smoothly
  into the monitor, typing a realistic revenue query for a fictional oil
  exploration company, revealing a multi-currency GBP table and total, and
  displaying suggested follow-up prompts.
- Mobile 9:16 portrait (540x960): vertical London office zooming smoothly into
  a mobile-native portrait assistant interface with stacked currency cards,
  highlighted GBP total, and stacked follow-up prompt chips.

OUTPUTS:
- img/hero-office-desktop.mp4
- img/hero-office-poster-desktop.webp
- img/hero-office-mobile.mp4
- img/hero-office-poster-mobile.webp

INVARIANTS:
1. Requires Pillow, NumPy, and imageio-ffmpeg (bundled static ffmpeg binary).
2. Streams 24 fps RGB frames directly into ffmpeg stdin for low RAM usage.
3. Strips audio (-an) and writes faststart MP4s (+faststart) for instant play.
4. Every comment wraps at or below 80 columns in British English.
==============================================================================
"""

import argparse
from collections import OrderedDict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import math
import multiprocessing
import os
from pathlib import Path
import queue
import shutil
import subprocess
import sys
import threading
import time
import traceback
from typing import List, Optional, Tuple

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

from hero_scenes import (
    NEW_SCENES,
    ScaledDraw,
    UI_SCALE,
    render_scene_desktop_ui,
    render_scene_mobile_ui,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
IMG_DIR = REPO_ROOT / "img"
DEFAULT_ASSETS_DIR = Path(
    os.environ.get(
        "HERO_ASSETS_DIR",
        str(Path.home() / ".cache/heathandcity-hero-assets/upscaled_4x"),
    )
)
DEFAULT_SCRATCH_DIR = Path.home() / ".cache/heathandcity-hero-assets/scratch"
ASSETS_DIR = DEFAULT_ASSETS_DIR
SCRATCH_DIR = DEFAULT_SCRATCH_DIR
FAST_ENCODE = False

# Scene-level parallel build gates (see _decide_workers).
# Auto mode allows two scene workers only on hosts with
# at least four cores, a 1-minute load average below
# 75 per cent of the core count, and at least 6 GiB of
# available memory.  The cap of two exists because each
# scene build already runs internal thread pools plus
# x264 encoder threads, so more workers would
# oversubscribe the cores during burst phases.
PAR_JOBS_MAX_AUTO = 2
PAR_MIN_CPU = 4
PAR_LOAD_FRAC = 0.75
PAR_MIN_MEM_KB = 6 * 1024 * 1024

DESK_BASE_NAME = "city_office_desktop_4x.png"
MOB_BASE_NAME = "city_office_mobile_4x.png"
ORIG_DESK_W, ORIG_DESK_H = 1344.0, 756.0
ORIG_MOB_W, ORIG_MOB_H = 756.0, 1344.0

# Logical UI dimensions (DESK_W/H) and QHD output video dimensions.
FPS = 24
DESK_W, DESK_H = 1440, 810
OUT_DESK_W, OUT_DESK_H = 2560, 1440
MOB_W, MOB_H = 540, 960

# Measured inner screen rectangles, device boxes, and LED coordinates,
# in the 1344x756 (desktop) and 756x1344 (mobile) logical space.
# city-office values were measured on the v21 plates (30 December
# 2026) inside the monitor bezel groove so the UI does not cover the
# bezel: desktop (2101, 1627, 3343, 2310) and mobile (440, 1752,
# 1029, 2052), divided by 5440/1344 = 4.0476 and 1530/756 = 2.0238.
DESK_SCR = (519.56, 402.21, 825.42, 570.95)
DESK_BOX = (899.54, 544.02, 1173.04, 640.87)
DESK_LED = (954.64, 609.0)
MOB_SCR = (217.41, 865.69, 508.45, 1013.93)
# Measured on CV-verified slim mobile Act 2 master (2 Jan 2027,
# city-prop-mob-a2-v2 turn02) fixing the previous 16% too-tall chassis:
MOB_BOX = (523.5, 1027.0, 733.5, 1097.0)
MOB_LED = (560.12, 1081.09)

# Optional panoramic Wes Anderson lateral-pan master for city-office.
CITY_PANO_NAME = "city_office_pano_4x.png"
CITY_PANO_ORIG = (1344.0, 756.0)
CITY_PANO_BOX = (312.0, 505.0, 488.0, 593.0)
CITY_PANO_LED = (342.0, 571.0)
CITY_PANO_SCR = (799.0, 300.0, 1182.0, 520.0)
# (cam_w, cam_h, vy0) keeps Act 1 and Act 2 strictly level during the pan.
CITY_PANO_DESK_CAM = (776.0, 436.0, 238.0)
CITY_PANO_DESK_ACT1_X = 8.0
CITY_PANO_DESK_ACT2_X = 568.0
CITY_PANO_MOB_CAM = (425.0, 756.0, 0.0)
CITY_PANO_MOB_ACT1_X = 187.0
CITY_PANO_MOB_ACT2_X = 774.0

# Optional dedicated sculptural Act-1 hardware hero plates for Two-Shot
# Architectural Cinema (full-height hero -> whip-pan -> full room -> zoom).
# Act 1 push-in (31 December 2026): every scene carries
# explicit act1_breath (desktop) and mob_act1_breath
# (mobile), both 0.1304, giving a box-centred slow
# push-in from magnification 1.00 to 1.15 during Act 1
# (see _act1_crop). Hero gates are measured at frame 0,
# where the scale factor is exactly 1.0, so the static
# gate values in the rulebook are unaffected. The push
# runs frames 0 to 68 at 24 frames per second, so it
# completes (2.833 seconds) exactly as the earliest
# baked callout fade begins and then holds at full
# magnification through that fade and the whip-pan.
ACT1_PUSH_START_FRAME = 0
ACT1_PUSH_END_FRAME = 68
# Act 2 keyboard and mouse rule (operator, 1 January 2027:
# "in act two there is no keyboard / mouse in front of the screen...
# This should be a rule across the board"). Every Two-Shot Act 2
# room (`desk_base` and `mob_base`) must show a keyboard and mouse
# in front of the monitor stand base, clear of the appliance and
# screen rectangle. Each entry holds logical-coordinate ROIs:
# `keyboard`, `mouse` and `wood_ref` (bare desk wood immediately
# above/below the keyboard, between stand base and keyboard), plus
# calibrated minimum mean sub-tile micro-contrast floors so a
# bare-desk master cannot pass (bare-wood micro-contrast is well
# below keyboard keycap contrast on every scene).
ACT2_KEYBOARD_MOUSE = {
    # All ROIs below were recalibrated on native master pixels
    # (2 Jan 2027) after an on-object overlay audit found earlier
    # `mouse` ROIs sitting on keyboard numpad keys or mouse-mat
    # (false micro-contrast passes) and `wood_ref` touching stand
    # bases or mats. Each ROI is now strictly on its named object.
    "city-office": {
        "desk": {
            "keyboard": (545, 646, 775, 692),
            "mouse": (806, 649, 870, 690),
            "wood_ref": (432, 626, 520, 644),
            "min_kbd_contrast": 22.0,
            "min_mouse_contrast": 16.0,
            "min_kbd_vs_ref_ratio": 1.40,
        },
        "mob": {
            "keyboard": (305, 1110, 478, 1152),
            "mouse": (490, 1122, 533, 1158),
            "wood_ref": (172, 1082, 268, 1098),
            "min_kbd_contrast": 22.0,
            "min_mouse_contrast": 18.0,
            "min_kbd_vs_ref_ratio": 1.40,
        },
    },
    "canary-wharf-night": {
        "desk": {
            "keyboard": (534, 658, 818, 704),
            "mouse": (848, 662, 918, 708),
            "wood_ref": (540, 641, 820, 653),
            "min_kbd_contrast": 30.0,
            "min_mouse_contrast": 20.0,
            "min_kbd_vs_ref_ratio": 1.35,
        },
        "mob": {
            "keyboard": (112, 1098, 354, 1136),
            "mouse": (416, 1108, 462, 1144),
            "wood_ref": (140, 1152, 340, 1168),
            "min_kbd_contrast": 25.0,
            "min_mouse_contrast": 20.0,
            "min_kbd_vs_ref_ratio": 1.35,
        },
    },
    "hampstead-garden": {
        # Recalibrated on CV-verified brushed-silver Act 2 masters
        # (2 Jan 2027) so keyboard/mouse ROIs sit strictly on keys and
        # mouse (never overlapping or straddling keys).
        "desk": {
            "keyboard": (490, 647, 848, 698),
            "mouse": (882, 649, 948, 702),
            "wood_ref": (490, 708, 848, 722),
            "min_kbd_contrast": 30.0,
            "min_mouse_contrast": 20.0,
            "min_kbd_vs_ref_ratio": 1.40,
        },
        "mob": {
            "keyboard": (205, 1104, 505, 1158),
            "mouse": (540, 1110, 608, 1156),
            "wood_ref": (200, 1085, 470, 1099),
            "min_kbd_contrast": 28.0,
            "min_mouse_contrast": 35.0,
            "min_kbd_vs_ref_ratio": 1.25,
        },
    },
    "mayfair-evening": {
        "desk": {
            "keyboard": (550, 583, 776, 599),
            "mouse": (807, 585, 837, 601),
            "wood_ref": (370, 582, 470, 602),
            "min_kbd_contrast": 20.0,
            "min_mouse_contrast": 16.0,
            "min_kbd_vs_ref_ratio": 1.25,
        },
        "mob": {
            "keyboard": (245, 1116, 488, 1144),
            "mouse": (497, 1120, 533, 1144),
            "wood_ref": (25, 1110, 95, 1160),
            "min_kbd_contrast": 20.0,
            "min_mouse_contrast": 14.0,
            "min_kbd_vs_ref_ratio": 1.25,
        },
    },
    "harley-street-clinic": {
        "desk": {
            "keyboard": (514, 619, 802, 640),
            "mouse": (847, 621, 893, 644),
            "wood_ref": (540, 649, 800, 660),
            "min_kbd_contrast": 25.0,
            "min_mouse_contrast": 16.0,
            "min_kbd_vs_ref_ratio": 1.25,
        },
        "mob": {
            "keyboard": (178, 1090, 492, 1110),
            "mouse": (541, 1095, 593, 1118),
            "wood_ref": (96, 1092, 158, 1116),
            "min_kbd_contrast": 25.0,
            "min_mouse_contrast": 15.0,
            "min_kbd_vs_ref_ratio": 1.25,
        },
    },
}


TWO_SHOT_SCENES = {
    "city-office": {
        "hw_base": "city_office_hw_hero_4x.png",
        # Head-on front angle with slightly elevated camera so top
        # lid surface is visible (operator 1 Jan 2027; M3 chained
        # 4K `turn03` of city-desk-lid-2027-01-01). Mobile unchanged.
        "orig_hw_size": (1344.0, 756.0),
        "hw_box": (435.07, 510.92, 908.19, 644.33),
        "hw_led": (482.26, 588.0),
        "hw_label": "LOCAL AI \u00b7 OFFLINE",
        # Desktop dead-space trim (31 December 2026): cropped
        # (354, 400, 5083, 3060) from the 5440x3060 hero
        # master (exact 16:9, centred on the box, bottom edge
        # kept; the tallest tower peak near row 650 stays
        # clear of the new top), resized back to 5440x3060,
        # with hw_box and hw_led mapped by that exact crop.
        "mob_hw_x": (336.0, 1008.0),
        # Mobile Act 1 was sky-trimmed on 31 December 2026 to a
        # closer hardware-hero framing: crop
        # (326.0, 960.0, 1196.0, 2506.67) from the 1530x2720
        # master (exact centre glass pane width 870 px, removing
        # excess sky above the towers and the side mug), resized
        # to 1530x2720, with mob_hw_box and mob_hw_led mapped by
        # that exact crop.
        "mob_hw_base": "city_office_hw_mob_4x.png",
        "orig_mob_hw_size": (756.0, 1344.0),
        "mob_hw_box": (140.77, 953.26, 616.09, 1143.56),
        "mob_hw_led": (188.57, 1085.35),
        "act1_breath": 0.1304,
        "mob_act1_breath": 0.1304,
        "cue_tone": "light",
        # v20/v21: a light scrim and blur so the cue never hides the skyline.
        "cue_scrim": 115,
        "cue_blur": 3.0,
        # CRF 25 keeps desktop MP4 under the 3.5 MB cap with the new
        # satin top lid master (~3.34 MB at CRF 25 vs ~3.74 MB at 24).
        "desk_crf": 25,
        "mob_crf": 20,
    },
    "canary-wharf-night": {
        "hw_base": "canary_wharf_night_hw_hero_4x.png",
        # Logical 1344x756 space (master is native 5376x3024 from
        # chained `upscale` on approved W3, turn 8, 1 Jan 2027).
        # `hw_box` 4K pixels [2050, 2054, 3314, 2657]; `hw_led` 4K
        # centroid (2844.0, 2245.6) -> logical below.
        "orig_hw_size": (1344.0, 756.0),
        "hw_box": (512.5, 513.5, 828.5, 664.25),
        "hw_led": (710.97, 561.4),
        "hw_label": "LOCAL AI \u00b7 OFFLINE",
        "mob_hw_x": (392.0, 952.0),
        # Native full-bleed 9:16 portrait Act-1 plate: removes the
        # blurred top and bottom band backdrop. `mob_hw_x` fallback only.
        # Dead-space trim (31 December 2026): cropped
        # (197, 700, 1333, 2720) from the 1530x2720 master
        # (exact 9:16, centred on the box, bottom edge kept),
        # resized back to 1530x2720; mob_hw_box and mob_hw_led
        # remapped by that exact crop.
        "mob_hw_base": "canary_wharf_night_hw_mob_4x.png",
        "orig_mob_hw_size": (756.0, 1344.0),
        # Relit flat-frontal native 2K portrait master (turn07 of
        # canary-mob-bright-act1-2027-01-02, 2 Jan 2027 — lifted for
        # 50% phone brightness on the flat-frontal master).
        # Logical 756x1344 coords measured on 1530x2720.
        # True outer chassis bounds remeasured on the native 1530x2720
        # master (2 Jan 2027) — the earlier box (149.22, 888.92, 588.99,
        # 1181.44) sat 33 logical px left of the box on window/desk and
        # 51 px above the lid on window mullions. New bounds pass all
        # native share gates and smooth_zoom monotonic wobble check.
        "mob_hw_box": (182.0, 940.0, 589.0, 1166.0),
        "mob_hw_led": (451.72, 1029.94),
        "act1_breath": 0.1304,
        "mob_act1_breath": 0.1304,
        "cue_tone": "light",
        "led_glow_style": "pinpoint",
        "led_ripples": False,
        "led_pulse_style": "single_brief",
        # Sub-pixel floating-point affine zoom (no integer crop
        # pixel-quantisation stutter during Act 1 push-in and
        # Act 3 glide; operator reported non-smooth zoom 1 Jan 2027).
        "smooth_zoom": True,
        "cue_scrim": 225,
        "cue_blur": 14.0,
        # CRF 29 keeps the sub-pixel smooth_zoom desktop MP4
        # (true sliding whip-pan + continuous zoom) under
        # 3.5 MB (~3.08 MB at CRF 29 vs 3.55 MB at CRF 28).
        "desk_crf": 29,
        # CRF 26 keeps smooth_zoom mobile MP4 under 1.5 MB (~1.29 MB).
        "mob_crf": 26,
    },
    "hampstead-garden": {
        "hw_base": "hampstead_garden_hw_hero_4x.png",
        "orig_hw_size": (1344.0, 756.0),
        # Desktop dead-space trim (31 December 2026): cropped
        # (360, 400, 5025, 3024) from the 5376x3024 hero
        # master (exact 16:9, centred on the box, bottom edge
        # kept), resized back to 5376x3024, with hw_box and
        # hw_led mapped by that exact crop.
        # Black Crittall steel framing + off-white plaster (operator
        # 2 Jan 2027: replace pine door frames, sharper zoom detail).
        # Master turn09 of hampstead-door-frames-2027-01-01 (5440x3060).
        "hw_box": (506.45, 485.95, 835.75, 644.58),
        "hw_led": (808.9, 580.6),
        "hw_label": "LOCAL AI \u00b7 OFFLINE",
        "mob_hw_x": (412.0, 934.0),
        # Native full-bleed 9:16 portrait Act-1 plate: removes the
        # blurred top and bottom band backdrop. `mob_hw_x` fallback only.
        # Dead-space trim (31 December 2026): cropped
        # (223, 790, 1309, 2720) from the 1530x2720 master
        # (exact 9:16, centred on the box, bottom edge kept),
        # resized back to 1530x2720; mob_hw_box and mob_hw_led
        # remapped by that exact crop.
        "mob_hw_base": "hampstead_garden_hw_mob_4x.png",
        "orig_mob_hw_size": (756.0, 1344.0),
        "mob_hw_box": (138.95, 961.43, 615.71, 1210.8),
        "mob_hw_led": (578.0, 1100.3),
        "act1_breath": 0.1304,
        "mob_act1_breath": 0.1304,
        "cue_tone": "light",
        "cue_scrim": 185,
        "cue_blur": 11.0,
        # Sub-pixel smooth zoom + rail whip-pan + zoom sharpening
        # for crisp garden detail around monitor (operator 2 Jan 2027:
        # "zoomed in photo looks a bit low rez on the desktop version").
        "smooth_zoom": True,
        "zoom_sharpen_strong": True,
        # CRF 31 keeps brushed-metal port/seam detail and sharper garden
        # under the 3.5 MB desktop MP4 budget (measured <3.5 MB).
        "desk_crf": 31,
        "mob_crf": 20,
    },
    "mayfair-evening": {
        "hw_base": "mayfair_evening_hw_hero_4x.png",
        # Logical 1344x756 space on native 4K master (5376x3024,
        # 4K hw_box [1853, 1731, 3561, 2515], 4K LED centroid
        # (3381.53, 1990.86)). Reduced from 37.65%w to 31.77%w on
        # operator approval 1 Jan 2027 (M2 -> chained 4K upscale).
        "orig_hw_size": (1344.0, 756.0),
        "hw_box": (463.25, 432.75, 890.25, 628.75),
        "hw_led": (845.38, 497.72),
        "hw_label": "LOCAL AI \u00b7 OFFLINE",
        # Mobile full-width sculptural crop (x0, x1) feathered into room.
        "mob_hw_x": (300.0, 1058.0),
        # Native full-bleed 9:16 portrait Act-1 plate: removes the
        # blurred top and bottom band backdrop. `mob_hw_x` fallback only.
        # Dead-space trim (31 December 2026): cropped
        # (81, 300, 1442, 2720) from the 1530x2720 master
        # (exact 9:16, centred on the box, bottom edge kept),
        # resized back to 1530x2720; mob_hw_box and mob_hw_led
        # remapped by that exact crop.
        "mob_hw_base": "mayfair_evening_hw_mob_4x.png",
        "orig_mob_hw_size": (756.0, 1344.0),
        "mob_hw_box": (84.74, 867.35, 671.49, 1165.56),
        "mob_hw_led": (595.11, 1003.09),
        # Mobile-only pinpoint LED glow without ripple rings
        # (operator 2 Jan 2027: Mayfair mobile Act 1 brightness
        # lift — prevents legacy halo backlight ellipse and
        # ripple rings drawing a glowing arc along the top line
        # on mobile while leaving desktop glow untouched).
        "mob_led_glow_style": "pinpoint",
        "mob_led_ripples": False,
        "act1_breath": 0.1304,
        "mob_act1_breath": 0.1304,
        "cue_tone": "light",
        "cue_scrim": 115,
        "cue_blur": 4.0,
        "desk_crf": 22,
        "mob_crf": 20,
    },
    "harley-street-clinic": {
        "hw_base": "harley_street_clinic_hw_hero_4x.png",
        "orig_hw_size": (1344.0, 756.0),
        # Natural arris-peak top slope with lid hidden, Act-2
        # slender proportions and solid matte dark metallic
        # strip (no reflection gradient — operator 2 Jan 2027);
        # LED on strip, cream panel blank, pinpoint glow.
        # Master turn13 of medical-top-angle-2027-01-02 (5440x3060).
        "hw_box": (569.96, 325.87, 772.8, 643.34),
        "hw_led": (755.44, 596.1),
        "led_glow_style": "pinpoint",
        "led_ripples": False,
        "act2_led_glow": True,
        "hw_label": "LOCAL AI \u00b7 OFFLINE",
        "mob_hw_x": (431.0, 911.0),
        # Native full-bleed 9:16 portrait Act-1 plate: removes the
        # blurred top and bottom band backdrop. `mob_hw_x` fallback only.
        # Dead-space trim (31 December 2026): cropped
        # (59, 110, 1527, 2720) from the 1530x2720 master
        # (exact 9:16, centred on the box, bottom edge kept),
        # resized back to 1530x2720; mob_hw_box and mob_hw_led
        # remapped by that exact crop. Minimal by design: the
        # box is already tall, and a deeper crop would breach
        # the native height gate.
        "mob_hw_base": "harley_street_clinic_hw_mob_4x.png",
        "orig_mob_hw_size": (756.0, 1344.0),
        "mob_hw_box": (222.85, 741.18, 533.65, 1200.21),
        "mob_hw_led": (508.94, 1132.59),
        "act1_breath": 0.1304,
        "mob_act1_breath": 0.1304,
        "cue_tone": "dark",
        "cue_scrim": 0,
        "cue_blur": 0.0,
        "desk_crf": 21,
        "mob_crf": 20,
    },
}

# Warm Paper & British executive UI colour palette.
C_BG = (250, 249, 246)
C_SIDEBAR = (241, 239, 234)
C_WHITE = (255, 255, 255)
C_INK = (15, 23, 42)
C_BEZEL = (20, 18, 16)
C_TEXT = (51, 65, 85)
C_MUTED = (100, 116, 139)
C_BORDER = (224, 220, 212)
C_GOLD = (138, 93, 18)
C_GOLD_BG = (249, 244, 234)
C_TEAL = (17, 94, 89)
C_TEAL_BG = (232, 244, 242)
C_USER_BUBBLE = (240, 236, 227)
C_ROW_ALT = (248, 247, 243)

def _resolve_font(candidates: List[str]) -> str:
    """Return the first existing font path from candidates."""
    for path in candidates:
        if Path(path).is_file():
            return path
    raise FileNotFoundError(f"No font found in: {candidates}")


FONT_REG = _resolve_font(
    [
        "/usr/share/fonts/chromeos/roboto/Roboto-Regular.ttf",
        "/usr/share/fonts/truetype/roboto/unhinted/RobotoTTF/"
        "Roboto-Regular.ttf",
    ]
)
FONT_MED = _resolve_font(
    [
        "/usr/share/fonts/chromeos/roboto/Roboto-Medium.ttf",
        "/usr/share/fonts/truetype/roboto/unhinted/RobotoTTF/"
        "Roboto-Medium.ttf",
    ]
)
FONT_BOLD = _resolve_font(
    [
        "/usr/share/fonts/chromeos/roboto/Roboto-Bold.ttf",
        "/usr/share/fonts/truetype/roboto/unhinted/RobotoTTF/Roboto-Bold.ttf",
    ]
)
FONT_EDITORIAL = _resolve_font(
    [
        "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
        "/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf",
        "/usr/share/fonts/opentype/inter/Inter-Medium.otf",
        FONT_BOLD,
    ]
)
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
FONT_MONO_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"

QUERY_TEXT = (
    "What was our revenue from Caledonian North Sea Exploration Ltd?"
)

# Illustrative multi-currency revenue breakdown (exact GBP sums to £2,478,660).
REVENUE_ROWS = [
    ("USD ($)", "$1,420,000", "0.7880", "\u00a31,118,960"),
    ("EUR (\u20ac)", "\u20ac685,000", "0.8520", "\u00a3583,620"),
    ("NOK (kr)", "kr 4,900,000", "0.0742", "\u00a3363,580"),
    ("GBP (\u00a3)", "\u00a3412,500", "1.0000", "\u00a3412,500"),
]

FOLLOW_UPS = [
    ("Want me to help you reduce currency exposure?", True),
    ("Compare margin by currency vs. last year", False),
    ("Draft a board summary for renewal", False),
]


def load_desktop_fonts(scale: int = UI_SCALE) -> dict:
    """Load TrueType fonts scaled for super-sampled desktop UI."""
    s = scale
    return {
        "xs": ImageFont.truetype(FONT_MED, 16 * s),
        "sm": ImageFont.truetype(FONT_REG, 20 * s),
        "sm_med": ImageFont.truetype(FONT_MED, 20 * s),
        "sm_bold": ImageFont.truetype(FONT_BOLD, 20 * s),
        "base": ImageFont.truetype(FONT_REG, 22 * s),
        "base_med": ImageFont.truetype(FONT_MED, 22 * s),
        "base_bold": ImageFont.truetype(FONT_BOLD, 22 * s),
        "title": ImageFont.truetype(FONT_BOLD, 24 * s),
        "mono": ImageFont.truetype(FONT_MONO, 19 * s),
        "mono_bold": ImageFont.truetype(FONT_MONO_BOLD, 21 * s),
        "mono_total": ImageFont.truetype(FONT_MONO_BOLD, 23 * s),
        "mono_xs": ImageFont.truetype(FONT_MONO_BOLD, 16 * s),
    }


def load_mobile_fonts() -> dict:
    """Load larger high-legibility fonts for 540x960 portrait mobile UI."""
    return {
        "xs": ImageFont.truetype(FONT_MED, 14),
        "sm": ImageFont.truetype(FONT_REG, 16),
        "sm_med": ImageFont.truetype(FONT_MED, 16),
        "sm_bold": ImageFont.truetype(FONT_BOLD, 16),
        "base": ImageFont.truetype(FONT_REG, 18),
        "base_med": ImageFont.truetype(FONT_MED, 18),
        "base_bold": ImageFont.truetype(FONT_BOLD, 18),
        "title": ImageFont.truetype(FONT_BOLD, 21),
        "mono": ImageFont.truetype(FONT_MONO, 15),
        "mono_bold": ImageFont.truetype(FONT_MONO_BOLD, 18),
        "mono_total": ImageFont.truetype(FONT_MONO_BOLD, 22),
        "mono_xs": ImageFont.truetype(FONT_MONO_BOLD, 13),
    }


def ease_in_out_cubic(t: float) -> float:
    """Smooth cubic ease-in-out curve for cinematic camera zoom."""
    if t < 0.5:
        return 4.0 * t * t * t
    return 1.0 - ((-2.0 * t + 2.0) ** 3) / 2.0


def ease_in_out_quint(t: float) -> float:
    """Crisp quintic ease-in-out for Wes Anderson lateral tracking pans."""
    if t < 0.5:
        return 16.0 * t * t * t * t * t
    return 1.0 - ((-2.0 * t + 2.0) ** 5) / 2.0


def smoothstep(t: float) -> float:
    """Smooth cubic Hermite curve (3t^2 - 2t^3) clamped to [0, 1]."""
    x = max(0.0, min(1.0, t))
    return x * x * (3.0 - 2.0 * x)


def smootherstep(t: float) -> float:
    """Quintic smootherstep (6t^5 - 15t^4 + 10t^3), zero end velocity."""
    x = max(0.0, min(1.0, t))
    return x * x * x * (x * (x * 6.0 - 15.0) + 10.0)


def _act1_crop(bw, bh, box_cx_frac, box_cy_frac, scale_factor):
    """Return a box-centred clamped crop window for Act 1.

    The window is ``scale_factor`` of the full frame in
    each axis, centred as closely as the frame allows on
    the appliance box centre.  The old frame-centre breath
    centred on the image middle, but appliance centres sit
    at 66 to 87 per cent of frame height, so a frame-centre
    crop pushed the box off its intended centre and
    drifted vertically.  Centring on the box keeps the
    push-in on the subject; clamping to the frame edges
    makes the crop bottom-anchored in the operating range
    (box centres below the clamp limit), which the script
    headline tracking mirrors exactly.

    Args:
        bw, bh: Master width and height in pixels.
        box_cx_frac, box_cy_frac: Box centre as fractions
            of master width and height (0 to 1).
        scale_factor: Crop size as a fraction of the full
            frame (1.0 is the whole frame; 0.8696 at the
            end of the push-in).

    Returns:
        ``(vx0, vy0, cw, ch)`` crop origin and size in
        master pixels, as floats for PIL cropping.
    """
    # Step 1: window size from the scale factor.
    cw = bw * scale_factor
    ch = bh * scale_factor
    # Step 2: desired centre is the box centre, clamped
    # so the window never leaves the master.
    cx = max(cw / 2.0, min(bw - cw / 2.0, box_cx_frac * bw))
    cy = max(ch / 2.0, min(bh - ch / 2.0, box_cy_frac * bh))
    # Step 3: origin from centre minus half the window.
    return cx - cw / 2.0, cy - ch / 2.0, cw, ch


def _act1_mobile_smooth_crop(
    bw, bh, box_cx_frac, box_cy_frac, scale_factor, zoom
):
    """Return a wobble-free box-centred crop window for mobile Act 1.

    Purpose: ``_act1_crop`` clamps the window centre to ``cw / 2``.
    When a box sits slightly left of frame centre (Canary mobile
    ``box_cx_frac = 0.4882``), the left edge pins ``vx0 = 0`` for
    the first ~21 push-in frames and then releases mid-push, so
    left skyline features first drift right (+3.2 px on 540w)
    and then snap left (-16 px) — the left-right wobble the
    operator reported on Canary Wharf mobile zoom (2 January
    2027). Here the horizontal centre blends smoothly with
    smootherstep ``zoom`` from frame centre (``zoom = 0`` ->
    ``vx0 = 0``) to ``box_cx_frac`` with no clamp release, and
    ``vy0`` uses the exact same clamp as ``_act1_crop`` so it
    stays bottom-anchored bit-for-bit and JS headline tracking
    (``ACT1_MOBILE_BOX_TOP_MP4``) is unchanged.

    Args:
        bw, bh: Master width and height in pixels.
        box_cx_frac, box_cy_frac: Box centre fractions (0 to 1).
        scale_factor: Crop size as a fraction of full frame.
        zoom: Eased push-in progress in [0, 1].

    Returns:
        ``(vx0, vy0, cw, ch)`` float crop window in master pixels.
    """
    cw = float(bw) * float(scale_factor)
    ch = float(bh) * float(scale_factor)
    cx_eff_frac = 0.5 + (float(box_cx_frac) - 0.5) * float(zoom)
    cx = max(cw / 2.0, min(bw - cw / 2.0, cx_eff_frac * bw))
    cy = max(ch / 2.0, min(bh - ch / 2.0, box_cy_frac * bh))
    return cx - cw / 2.0, cy - ch / 2.0, cw, ch


def _get_half_lanczos_master(im: Image.Image) -> Image.Image:
    """Return (cached) half-resolution Lanczos pre-filtered master.

    Purpose: pure magnification pre-filter plane for anti-aliased
    float affine crops. Built once per master via Pillow's C Lanczos
    to `(im.width // 2, im.height // 2)` and cached on `im.info` under
    a lock. Mapping from original float window `(vx0, vy0, cw, ch)`
    to pre-filtered pixel-index coordinates uses `m = (cw / 2) / out_w`
    and `b = vx0 / 2` — empirically calibrated to `0.000 px` phase
    error on sharp step edges (see `docs/HERO_IMAGE_CONSISTENCY_RULES.md`
    rulebook section 12).

    Args:
        im: Full-resolution source master image.
    Returns:
        Half-resolution Lanczos-filtered `Image.Image`.
    """
    key = "_hc_half_lanczos_cache"
    with _CACHE_LOCK:
        cached = im.info.get(key)
        if (
            cached is not None
            and cached.size == (im.width // 2, im.height // 2)
        ):
            return cached
    half = im.resize(
        (im.width // 2, im.height // 2),
        Image.Resampling.LANCZOS,
    )
    with _CACHE_LOCK:
        im.info[key] = half
    return half


def _crop_resize_float(
    im: Image.Image,
    vx0: float,
    vy0: float,
    cw: float,
    ch: float,
    out_w: int,
    out_h: int,
    anti_alias: bool = False,
) -> Image.Image:
    """Crop and resize with exact floating-point affine coordinates.

    Purpose: `Image.crop` rounds its bounding box to integer master
    pixels before resizing, so on a 4K/5K master every Act 1 push-in
    or Act 3 zoom steps magnification in irregular whole-source-pixel
    jumps (crop widths changing by 0, 0, 1, 2, 5, 4... px per frame
    and vertical origins jumping whole pixels), which reads as
    non-smooth judder on crisp skyline lines. `Image.transform` with
    an `AFFINE` matrix keeps the source window continuous across
    frames.

    Anti-aliasing (`anti_alias=True` — used by mobile `smooth_zoom`
    scenes on operator report of 'tears' / jagged diagonal edges on
    Canary Wharf and the Hampstead open-door garden, 2 January 2027):
    Pillow's `Image.transform(AFFINE, BICUBIC)` point-samples without
    an area filter (`Image.transform` does not support LANCZOS), so
    minifying a 1530x2720 master to 540x960 produced staircase tears
    along diagonal lid edges and angled door mullions. `Image.resize`
    with `box=` cannot be used because Pillow rounds `box` bounds to
    integers (causing lateral wobble). Instead, when `anti_alias` is
    True we (1) pre-filter the master once to half size with true
    Lanczos (kernel footprint covers half-size minification) and
    (2) run the exact float affine BICUBIC transform from that
    half-size plane to a 2x supersampled target (`2*out_w` x
    `2*out_h`, where magnification from the half-size plane is always
    >= 1.2x — pure upscaling, zero aliasing), then (3) downsample 2x
    with LANCZOS. Pixel coordinates map with `b = vx0 / 2` (`0.000 px`
    phase offset), so `box_px` and JS headline tracking stay exact and
    motion remains sub-pixel smooth (measured judder RMS <= 0.03 px).
    Desktop calls keep `anti_alias=False` (unchanged behaviour).

    Parameters: image `im`, float source window `(vx0, vy0, cw, ch)`,
    integer output `(out_w, out_h)` and boolean `anti_alias`.
    Returns: resized RGB image. Side effects: caches the half-size
    Lanczos master on `im.info`.
    """
    if anti_alias:
        half = _get_half_lanczos_master(im)
        out_w_i, out_h_i = int(out_w), int(out_h)
        ss_w, ss_h = out_w_i * 2, out_h_i * 2
        a = (float(cw) / 2.0) / float(ss_w)
        e = (float(ch) / 2.0) / float(ss_h)
        tx = float(vx0) / 2.0
        ty = float(vy0) / 2.0
        up = half.transform(
            (ss_w, ss_h),
            Image.Transform.AFFINE,
            (a, 0.0, tx, 0.0, e, ty),
            resample=Image.Resampling.BICUBIC,
        )
        return up.resize(
            (out_w_i, out_h_i), Image.Resampling.LANCZOS
        )
    a = float(cw) / float(out_w)
    e = float(ch) / float(out_h)
    return im.transform(
        (int(out_w), int(out_h)),
        Image.Transform.AFFINE,
        (a, 0.0, float(vx0), 0.0, e, float(vy0)),
        resample=Image.Resampling.BICUBIC,
    )


def _act1_push_zoom(frame_index, start_frame, end_frame):
    """Return eased Act 1 push-in progress for a frame.

    Progress is zero before ``start_frame``, one at and
    after ``end_frame``, and smootherstep-eased between,
    so the push starts and settles with zero velocity
    and holds at full magnification through the cue fade
    and whip-pan that follow.

    Args:
        frame_index: Act 1 frame number (0-based).
        start_frame: First pushing frame.
        end_frame: First fully pushed frame.

    Returns:
        Eased progress in the range 0 to 1.
    """
    # Step 1: a degenerate window means fully pushed.
    if end_frame <= start_frame:
        return 1.0
    # Step 2: smootherstep clamps outside the window.
    span = float(end_frame - start_frame)
    return smootherstep((frame_index - start_frame) / span)


def _draw_sparkle(
    draw: ImageDraw.ImageDraw,
    cx: float,
    cy: float,
    r: float,
    fill: Tuple[int, int, int],
) -> None:
    """Draw a crisp four-point vector sparkle icon."""
    ri = r * 0.34
    pts = [
        (cx, cy - r),
        (cx + ri, cy - ri),
        (cx + r, cy),
        (cx + ri, cy + ri),
        (cx, cy + r),
        (cx - ri, cy + ri),
        (cx - r, cy),
        (cx - ri, cy - ri),
    ]
    draw.polygon(pts, fill=fill)


def _draw_arrow_right(
    draw: ImageDraw.ImageDraw,
    x0: float,
    cy: float,
    length: float,
    fill: Tuple[int, int, int],
    width: int = 2,
) -> None:
    """Draw a crisp right-pointing vector arrow icon."""
    x1 = x0 + length
    head = max(4.0, length * 0.42)
    draw.line([(x0, cy), (x1, cy)], fill=fill, width=width)
    draw.line([(x1 - head, cy - head), (x1, cy)], fill=fill, width=width)
    draw.line([(x1 - head, cy + head), (x1, cy)], fill=fill, width=width)


def _draw_right(
    draw: ImageDraw.ImageDraw,
    right_x: float,
    y: float,
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: Tuple[int, int, int],
) -> None:
    """Draw right-aligned text anchored at right_x."""
    w = draw.textlength(text, font=font)
    draw.text((right_x - w, y), text, font=font, fill=fill)


def _wrap_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    max_width: float,
) -> List[str]:
    """Wrap text into multiple lines fitting within max_width pixels."""
    words = text.split(" ")
    lines: List[str] = []
    cur = ""
    for word in words:
        cand = f"{cur} {word}".strip()
        if not cur or draw.textlength(cand, font=font) <= max_width:
            cur = cand
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def render_desktop_ui(
    fonts: dict,
    typed_chars: int = 0,
    cursor_on: bool = False,
    submitted: bool = False,
    thinking_step: int = -1,
    rows_shown: int = 0,
    show_total: bool = False,
    followups_alpha: float = 0.0,
) -> Image.Image:
    """Render the super-sampled 2880x1620 desktop office assistant UI."""
    img = Image.new(
        "RGBA", (DESK_W * UI_SCALE, DESK_H * UI_SCALE), C_BG + (255,)
    )
    draw = ScaledDraw(img, UI_SCALE)

    # 1. Left navigation sidebar (scaled 1.5x from 960x540 layout).
    sb_w = 306
    draw.rectangle([0, 0, sb_w, DESK_H], fill=C_SIDEBAR)
    draw.line([sb_w, 0, sb_w, DESK_H], fill=C_BORDER, width=2)

    draw.rounded_rectangle([24, 24, 60, 60], radius=9, fill=C_INK)
    draw.text((34, 31), "H", font=fonts["sm_bold"], fill=(245, 217, 143))
    draw.text((72, 24), "Office AI", font=fonts["base_bold"], fill=C_INK)
    draw.text((72, 50), "Local Workstation", font=fonts["xs"], fill=C_MUTED)

    draw.rounded_rectangle(
        [24, 84, sb_w - 24, 129],
        radius=12,
        fill=C_WHITE,
        outline=C_BORDER,
        width=2,
    )
    draw.text(
        (42, 96), "+  New private chat", font=fonts["sm_med"], fill=C_INK
    )

    draw.text((27, 159), "RECENT", font=fonts["mono_xs"], fill=C_MUTED)
    recents = [
        ("Caledonian North Sea", True),
        ("Q4 Currency Exposure", False),
        ("2025/26 Invoice Ledger", False),
        ("Renewal Fee Summary", False),
        ("Audit Pack Citations", False),
    ]
    ry = 192
    for label, active in recents:
        if active:
            draw.rounded_rectangle(
                [18, ry - 7, sb_w - 18, ry + 34],
                radius=10,
                fill=(229, 224, 214),
            )
            draw.text((33, ry + 2), label, font=fonts["sm_bold"], fill=C_INK)
        else:
            draw.text((33, ry + 2), label, font=fonts["sm"], fill=C_TEXT)
        ry += 51

    draw.rounded_rectangle(
        [21, DESK_H - 81, sb_w - 21, DESK_H - 24],
        radius=12,
        fill=C_TEAL_BG,
        outline=(180, 215, 210),
        width=2,
    )
    draw.ellipse([36, DESK_H - 59, 48, DESK_H - 47], fill=C_TEAL)
    draw.text(
        (60, DESK_H - 63),
        "100% On-Site \u00b7 Private",
        font=fonts["xs"],
        fill=C_TEAL,
    )

    # 2. Main pane top header bar.
    main_x0 = sb_w + 2
    draw.rectangle([main_x0, 0, DESK_W, 69], fill=C_BG)
    draw.line([main_x0, 69, DESK_W, 69], fill=C_BORDER, width=2)
    draw.text(
        (main_x0 + 36, 22),
        "Private Practice Assistant",
        font=fonts["base_bold"],
        fill=C_INK,
    )
    pill_x0 = DESK_W - 279
    draw.rounded_rectangle(
        [pill_x0, 18, DESK_W - 33, 51],
        radius=16,
        fill=C_TEAL_BG,
        outline=(180, 215, 210),
        width=2,
    )
    draw.ellipse([pill_x0 + 15, 29, pill_x0 + 25, 39], fill=C_TEAL)
    draw.text(
        (pill_x0 + 35, 24),
        "Local Ledger Connected",
        font=fonts["xs"],
        fill=C_TEAL,
    )

    content_x0 = main_x0 + 42
    content_x1 = DESK_W - 42
    content_w = content_x1 - content_x0

    # 3. Idle state greeting before submission.
    if not submitted:
        cy = 282
        cx_mid = content_x0 + content_w // 2
        draw.rounded_rectangle(
            [cx_mid - 33, cy - 78, cx_mid + 33, cy - 12],
            radius=18,
            fill=C_INK,
        )
        draw.text(
            (cx_mid - 9, cy - 59),
            "H",
            font=fonts["title"],
            fill=(245, 217, 143),
        )
        greeting = "Good morning. Ask anything across your office records."
        gw = draw.textlength(greeting, font=fonts["title"])
        draw.text(
            (content_x0 + (content_w - gw) / 2, cy + 12),
            greeting,
            font=fonts["title"],
            fill=C_INK,
        )
        sub = (
            "Invoices, shared emails, statements and archives indexed locally."
        )
        sw = draw.textlength(sub, font=fonts["sm"])
        draw.text(
            (content_x0 + (content_w - sw) / 2, cy + 51),
            sub,
            font=fonts["sm"],
            fill=C_MUTED,
        )

    # 4. Submitted conversation thread.
    if submitted:
        qw = draw.textlength(QUERY_TEXT, font=fonts["base_med"])
        bw = min(content_w - 30, int(qw) + 52)
        bx0 = content_x1 - bw
        by0, by1 = 93, 147
        draw.rounded_rectangle(
            [bx0, by0, content_x1, by1],
            radius=21,
            fill=C_USER_BUBBLE,
            outline=C_BORDER,
            width=2,
        )
        draw.text(
            (bx0 + 26, by0 + 15),
            QUERY_TEXT,
            font=fonts["base_med"],
            fill=C_INK,
        )

        ay0 = 174
        draw.ellipse([content_x0, ay0, content_x0 + 39, ay0 + 39], fill=C_TEAL)
        draw.text(
            (content_x0 + 11, ay0 + 10), "AI", font=fonts["xs"], fill=C_WHITE
        )

        ax0 = content_x0 + 57
        if thinking_step >= 0 and rows_shown == 0:
            dots = "." * ((thinking_step % 3) + 1)
            draw.text(
                (ax0, ay0 + 8),
                f"Searching local invoices & FX ledger{dots}",
                font=fonts["sm_med"],
                fill=C_MUTED,
            )
        elif rows_shown > 0:
            draw.text(
                (ax0, ay0 + 6),
                "Revenue from Caledonian North Sea Exploration Ltd "
                "(FY 2025/26 \u00b7 14 invoices):",
                font=fonts["sm_bold"],
                fill=C_INK,
            )

            tx0, tx1, ty0 = ax0, content_x1, ay0 + 45
            header_h, row_h = 45, 47
            total_h = 60 if show_total else 0
            table_h = header_h + rows_shown * row_h + total_h

            draw.rounded_rectangle(
                [tx0, ty0, tx1, ty0 + table_h],
                radius=15,
                fill=C_WHITE,
                outline=C_BORDER,
                width=2,
            )
            draw.rounded_rectangle(
                [tx0 + 2, ty0 + 2, tx1 - 2, ty0 + header_h],
                radius=13,
                fill=C_SIDEBAR,
            )
            draw.rectangle(
                [tx0 + 2, ty0 + header_h - 12, tx1 - 2, ty0 + header_h],
                fill=C_SIDEBAR,
            )
            col_c = tx0 + 24
            col_nat = tx0 + 435
            col_fx = tx0 + 645
            col_gbp = tx1 - 27

            draw.text(
                (col_c, ty0 + 13),
                "CURRENCY",
                font=fonts["mono_xs"],
                fill=C_MUTED,
            )
            _draw_right(
                draw,
                col_nat,
                ty0 + 13,
                "BILLED AMOUNT",
                fonts["mono_xs"],
                C_MUTED,
            )
            _draw_right(
                draw, col_fx, ty0 + 13, "FX RATE", fonts["mono_xs"], C_MUTED
            )
            _draw_right(
                draw,
                col_gbp,
                ty0 + 13,
                "GBP EQUIVALENT",
                fonts["mono_xs"],
                C_MUTED,
            )

            for idx in range(rows_shown):
                cur, native, fx, gbp = REVENUE_ROWS[idx]
                ry0 = ty0 + header_h + idx * row_h
                if idx % 2 == 1:
                    draw.rectangle(
                        [tx0 + 2, ry0, tx1 - 2, ry0 + row_h], fill=C_ROW_ALT
                    )
                draw.line([tx0 + 2, ry0, tx1 - 2, ry0], fill=C_BORDER, width=1)
                draw.text(
                    (col_c, ry0 + 12), cur, font=fonts["sm_bold"], fill=C_INK
                )
                _draw_right(
                    draw, col_nat, ry0 + 13, native, fonts["mono"], C_TEXT
                )
                _draw_right(draw, col_fx, ry0 + 13, fx, fonts["mono"], C_MUTED)
                _draw_right(
                    draw, col_gbp, ry0 + 12, gbp, fonts["mono_bold"], C_INK
                )

            if show_total:
                tot_y0 = ty0 + header_h + rows_shown * row_h
                draw.rounded_rectangle(
                    [tx0 + 2, tot_y0, tx1 - 2, tot_y0 + total_h - 2],
                    radius=13,
                    fill=C_GOLD_BG,
                )
                draw.rectangle(
                    [tx0 + 2, tot_y0, tx1 - 2, tot_y0 + 15], fill=C_GOLD_BG
                )
                draw.line(
                    [tx0 + 2, tot_y0, tx1 - 2, tot_y0], fill=C_GOLD, width=3
                )
                draw.text(
                    (col_c, tot_y0 + 17),
                    "Total Revenue (converted to GBP)",
                    font=fonts["base_bold"],
                    fill=C_INK,
                )
                _draw_right(
                    draw,
                    col_gbp,
                    tot_y0 + 17,
                    "\u00a32,478,660",
                    fonts["mono_total"],
                    C_GOLD,
                )

            if followups_alpha > 0.01:
                chip_layer = Image.new(
                    "RGBA",
                    (DESK_W * UI_SCALE, DESK_H * UI_SCALE),
                    (0, 0, 0, 0),
                )
                cdraw = ScaledDraw(chip_layer, UI_SCALE)
                fy = ty0 + table_h + 24
                cdraw.text(
                    (tx0, fy),
                    "SUGGESTED FOLLOW-UPS",
                    font=fonts["mono_xs"],
                    fill=C_MUTED,
                )
                fy += 30

                primary_label = FOLLOW_UPS[0][0]
                pw = int(
                    cdraw.textlength(primary_label, font=fonts["sm_bold"])
                )
                cdraw.rounded_rectangle(
                    [tx0, fy, tx0 + pw + 66, fy + 48],
                    radius=24,
                    fill=C_TEAL_BG,
                    outline=C_TEAL,
                    width=2,
                )
                _draw_sparkle(cdraw, tx0 + 27, fy + 24, 9.0, C_TEAL)
                cdraw.text(
                    (tx0 + 46, fy + 12),
                    primary_label,
                    font=fonts["sm_bold"],
                    fill=C_TEAL,
                )

                fy2 = fy + 60
                cx = tx0
                for label, _ in FOLLOW_UPS[1:]:
                    lw = int(cdraw.textlength(label, font=fonts["sm_med"]))
                    cdraw.rounded_rectangle(
                        [cx, fy2, cx + lw + 62, fy2 + 45],
                        radius=22,
                        fill=C_WHITE,
                        outline=C_BORDER,
                        width=2,
                    )
                    _draw_arrow_right(
                        cdraw, cx + 18, fy2 + 23, 14, C_MUTED, width=2
                    )
                    cdraw.text(
                        (cx + 42, fy2 + 11),
                        label,
                        font=fonts["sm_med"],
                        fill=C_TEXT,
                    )
                    cx += lw + 78

                if followups_alpha < 0.99:
                    alpha = chip_layer.getchannel("A").point(
                        lambda p: int(p * followups_alpha)
                    )
                    chip_layer.putalpha(alpha)
                img = Image.alpha_composite(img, chip_layer)
                draw = ScaledDraw(img, UI_SCALE)

    # 5. Bottom prompt composer bar.
    comp_y0, comp_y1 = DESK_H - 87, DESK_H - 21
    draw.rounded_rectangle(
        [content_x0, comp_y0, content_x1, comp_y1],
        radius=33,
        fill=C_WHITE,
        outline=C_GOLD if (typed_chars > 0 and not submitted) else C_BORDER,
        width=3 if (typed_chars > 0 and not submitted) else 2,
    )
    if typed_chars > 0 and not submitted:
        shown = QUERY_TEXT[:typed_chars]
        draw.text(
            (content_x0 + 27, comp_y0 + 20),
            shown,
            font=fonts["base_med"],
            fill=C_INK,
        )
        if cursor_on:
            tw = draw.textlength(shown, font=fonts["base_med"])
            cx = content_x0 + 27 + tw + 3
            draw.line(
                [cx, comp_y0 + 16, cx, comp_y1 - 16], fill=C_GOLD, width=3
            )
    else:
        placeholder = (
            "Ask a follow-up about currency exposure or invoices..."
            if submitted
            else "Message your private office assistant..."
        )
        draw.text(
            (content_x0 + 27, comp_y0 + 20),
            placeholder,
            font=fonts["sm"],
            fill=C_MUTED,
        )

    btn_r = 22
    btn_cx = content_x1 - 36
    btn_cy = (comp_y0 + comp_y1) // 2
    btn_col = (
        C_GOLD if (typed_chars > 0 and not submitted) else (203, 213, 225)
    )
    draw.ellipse(
        [btn_cx - btn_r, btn_cy - btn_r, btn_cx + btn_r, btn_cy + btn_r],
        fill=btn_col,
    )
    draw.line(
        [btn_cx, btn_cy + 9, btn_cx, btn_cy - 9], fill=C_WHITE, width=3
    )
    draw.line(
        [btn_cx - 7, btn_cy - 2, btn_cx, btn_cy - 9], fill=C_WHITE, width=3
    )
    draw.line(
        [btn_cx + 7, btn_cy - 2, btn_cx, btn_cy - 9], fill=C_WHITE, width=3
    )

    return img


def render_mobile_ui(
    fonts: dict,
    typed_chars: int = 0,
    cursor_on: bool = False,
    submitted: bool = False,
    thinking_step: int = -1,
    rows_shown: int = 0,
    show_total: bool = False,
    followups_alpha: float = 0.0,
    backdrop_bg: Optional[Image.Image] = None,
) -> Image.Image:
    """Render the crisp 540x960 mobile-native portrait assistant UI."""
    # Generous top/bottom safe margins so short phones never clip top/bottom.
    pad_x, pad_top, pad_bot = 12, 108, 92
    uw, uh = MOB_W - 2 * pad_x, MOB_H - pad_top - pad_bot
    if backdrop_bg is not None:
        outer = backdrop_bg.convert("RGBA").resize((MOB_W, MOB_H))
    else:
        outer = Image.new("RGBA", (MOB_W, MOB_H), C_BEZEL + (255,))
    img = Image.new("RGBA", (uw, uh), C_BG + (255,))
    draw = ImageDraw.Draw(img)

    # 1. Compact mobile top bar (no sidebar so text stays large & crisp).
    draw.rectangle([0, 0, uw, 56], fill=C_SIDEBAR)
    draw.line([0, 56, uw, 56], fill=C_BORDER, width=2)
    draw.rounded_rectangle([16, 12, 46, 42], radius=7, fill=C_INK)
    draw.text((25, 17), "H", font=fonts["base_bold"], fill=(245, 217, 143))
    draw.text((58, 10), "Office AI", font=fonts["base_bold"], fill=C_INK)
    draw.text((58, 30), "Local Workstation", font=fonts["xs"], fill=C_MUTED)

    pill_x0 = uw - 162
    draw.rounded_rectangle(
        [pill_x0, 15, uw - 16, 41],
        radius=13,
        fill=C_TEAL_BG,
        outline=(180, 215, 210),
        width=1,
    )
    draw.ellipse([pill_x0 + 10, 24, pill_x0 + 18, 32], fill=C_TEAL)
    draw.text(
        (pill_x0 + 25, 20),
        "On-Site \u00b7 Private",
        font=fonts["xs"],
        fill=C_TEAL,
    )

    mx0, mx1 = 20, uw - 20
    mw = mx1 - mx0

    # 2. Idle greeting.
    if not submitted:
        cy = uh // 2 - 40
        cx_mid = uw // 2
        draw.rounded_rectangle(
            [cx_mid - 26, cy - 66, cx_mid + 26, cy - 14],
            radius=13,
            fill=C_INK,
        )
        draw.text(
            (cx_mid - 7, cy - 52),
            "H",
            font=fonts["title"],
            fill=(245, 217, 143),
        )
        g_lines = _wrap_text(
            draw,
            "Good morning. Ask anything across your office records.",
            fonts["title"],
            mw - 20,
        )
        gy = cy + 6
        for ln in g_lines:
            lw = draw.textlength(ln, font=fonts["title"])
            draw.text(
                ((uw - lw) / 2, gy), ln, font=fonts["title"], fill=C_INK
            )
            gy += 27
        sub_lines = _wrap_text(
            draw,
            "Invoices, emails and archives indexed locally.",
            fonts["sm"],
            mw - 20,
        )
        gy += 8
        for ln in sub_lines:
            lw = draw.textlength(ln, font=fonts["sm"])
            draw.text(
                ((uw - lw) / 2, gy), ln, font=fonts["sm"], fill=C_MUTED
            )
            gy += 21

    # 3. Submitted thread with stacked mobile currency cards.
    if submitted:
        q_lines = _wrap_text(draw, QUERY_TEXT, fonts["base_med"], mw - 56)
        bh = 18 + len(q_lines) * 22
        bx0 = mx0 + 26
        by0 = 66
        draw.rounded_rectangle(
            [bx0, by0, mx1, by0 + bh],
            radius=14,
            fill=C_USER_BUBBLE,
            outline=C_BORDER,
            width=1,
        )
        qy = by0 + 9
        for ln in q_lines:
            draw.text((bx0 + 16, qy), ln, font=fonts["base_med"], fill=C_INK)
            qy += 22

        ay = by0 + bh + 14
        draw.ellipse([mx0, ay, mx0 + 28, ay + 28], fill=C_TEAL)
        draw.text((mx0 + 7, ay + 6), "AI", font=fonts["xs"], fill=C_WHITE)

        if thinking_step >= 0 and rows_shown == 0:
            dots = "." * ((thinking_step % 3) + 1)
            draw.text(
                (mx0 + 40, ay + 5),
                f"Searching local invoices & FX ledger{dots}",
                font=fonts["sm_med"],
                fill=C_MUTED,
            )
        elif rows_shown > 0:
            draw.text(
                (mx0 + 40, ay + 5),
                "FY 2025/26 Revenue \u00b7 14 local invoices",
                font=fonts["sm_bold"],
                fill=C_INK,
            )

            cy = ay + 40
            card_h = 54
            for idx in range(rows_shown):
                cur, native, fx, gbp = REVENUE_ROWS[idx]
                draw.rounded_rectangle(
                    [mx0, cy, mx1, cy + card_h],
                    radius=11,
                    fill=C_WHITE,
                    outline=C_BORDER,
                    width=1,
                )
                draw.text(
                    (mx0 + 15, cy + 8), cur, font=fonts["base_bold"], fill=C_INK
                )
                draw.text(
                    (mx0 + 15, cy + 31),
                    f"{native}  \u00b7  FX {fx}",
                    font=fonts["mono"],
                    fill=C_MUTED,
                )
                _draw_right(
                    draw,
                    mx1 - 15,
                    cy + 16,
                    gbp,
                    fonts["mono_bold"],
                    C_INK,
                )
                cy += card_h + 8

            if show_total:
                tot_h = 62
                draw.rounded_rectangle(
                    [mx0, cy + 2, mx1, cy + 2 + tot_h],
                    radius=12,
                    fill=C_GOLD_BG,
                    outline=C_GOLD,
                    width=2,
                )
                draw.text(
                    (mx0 + 16, cy + 11),
                    "TOTAL REVENUE (GBP)",
                    font=fonts["mono_xs"],
                    fill=C_GOLD,
                )
                draw.text(
                    (mx0 + 16, cy + 31),
                    "All currencies converted",
                    font=fonts["sm"],
                    fill=C_TEXT,
                )
                _draw_right(
                    draw,
                    mx1 - 16,
                    cy + 20,
                    "\u00a32,478,660",
                    fonts["mono_total"],
                    C_GOLD,
                )
                cy += tot_h + 14

            if followups_alpha > 0.01:
                cl = Image.new("RGBA", (uw, uh), (0, 0, 0, 0))
                cd = ImageDraw.Draw(cl)
                cd.text(
                    (mx0, cy),
                    "SUGGESTED FOLLOW-UPS",
                    font=fonts["mono_xs"],
                    fill=C_MUTED,
                )
                cy += 20
                for label, is_primary in FOLLOW_UPS:
                    ch = 40 if is_primary else 36
                    fill_c = C_TEAL_BG if is_primary else C_WHITE
                    out_c = C_TEAL if is_primary else C_BORDER
                    txt_c = C_TEAL if is_primary else C_TEXT
                    fnt = fonts["sm_bold"] if is_primary else fonts["sm_med"]
                    cd.rounded_rectangle(
                        [mx0, cy, mx1, cy + ch],
                        radius=12,
                        fill=fill_c,
                        outline=out_c,
                        width=2 if is_primary else 1,
                    )
                    if is_primary:
                        _draw_sparkle(cd, mx0 + 19, cy + ch / 2, 6.5, C_TEAL)
                    else:
                        _draw_arrow_right(
                            cd, mx0 + 14, cy + ch / 2, 10, C_MUTED, width=2
                        )
                    cd.text(
                        (mx0 + 34, cy + (ch - 18) // 2),
                        label,
                        font=fnt,
                        fill=txt_c,
                    )
                    cy += ch + 7

                if followups_alpha < 0.99:
                    alpha = cl.getchannel("A").point(
                        lambda p: int(p * followups_alpha)
                    )
                    cl.putalpha(alpha)
                img = Image.alpha_composite(img, cl)
                draw = ImageDraw.Draw(img)

    # 4. Bottom mobile composer pill (supports 2-line typing cleanly).
    comp_h = 60
    comp_y1 = uh - 12
    comp_y0 = comp_y1 - comp_h
    draw.rounded_rectangle(
        [mx0, comp_y0, mx1, comp_y1],
        radius=18,
        fill=C_WHITE,
        outline=C_GOLD if (typed_chars > 0 and not submitted) else C_BORDER,
        width=2 if (typed_chars > 0 and not submitted) else 1,
    )
    if typed_chars > 0 and not submitted:
        shown = QUERY_TEXT[:typed_chars]
        lines = _wrap_text(draw, shown, fonts["sm_med"], mw - 72)
        ty = comp_y0 + (9 if len(lines) > 1 else 20)
        for li, ln in enumerate(lines[:2]):
            draw.text((mx0 + 15, ty), ln, font=fonts["sm_med"], fill=C_INK)
            if li == len(lines[:2]) - 1 and cursor_on:
                tw = draw.textlength(ln, font=fonts["sm_med"])
                cx = mx0 + 15 + tw + 2
                draw.line([cx, ty + 1, cx, ty + 18], fill=C_GOLD, width=2)
            ty += 20
    else:
        ph = (
            "Ask a follow-up..."
            if submitted
            else "Ask your office assistant..."
        )
        draw.text((mx0 + 15, comp_y0 + 20), ph, font=fonts["sm"], fill=C_MUTED)

    btn_r = 16
    btn_cx, btn_cy = mx1 - 26, (comp_y0 + comp_y1) // 2
    btn_col = (
        C_GOLD if (typed_chars > 0 and not submitted) else (203, 213, 225)
    )
    draw.ellipse(
        [btn_cx - btn_r, btn_cy - btn_r, btn_cx + btn_r, btn_cy + btn_r],
        fill=btn_col,
    )
    draw.line(
        [btn_cx, btn_cy + 6, btn_cx, btn_cy - 6], fill=C_WHITE, width=2
    )
    draw.line(
        [btn_cx - 5, btn_cy - 1, btn_cx, btn_cy - 6], fill=C_WHITE, width=2
    )
    draw.line(
        [btn_cx + 5, btn_cy - 1, btn_cx, btn_cy - 6], fill=C_WHITE, width=2
    )

    # Round inner screen corners inside the dark monitor bezel frame.
    mask = Image.new("L", (uw, uh), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, uw - 1, uh - 1], radius=14, fill=255
    )
    if backdrop_bg is not None:
        sh = Image.new("RGBA", (MOB_W, MOB_H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle(
            [pad_x, pad_top + 6, pad_x + uw - 1, pad_top + uh + 5],
            radius=14,
            fill=(10, 12, 16, 135),
        )
        sh = sh.filter(ImageFilter.GaussianBlur(radius=10))
        outer = Image.alpha_composite(outer, sh)
    outer.paste(img, (pad_x, pad_top), mask)
    return outer


def _resolve_ffmpeg() -> str:
    """Prefer system ffmpeg on PATH, falling back to imageio-ffmpeg."""
    system_exe = shutil.which("ffmpeg")
    if system_exe:
        return system_exe
    import imageio_ffmpeg  # pylint: disable=import-outside-toplevel

    return imageio_ffmpeg.get_ffmpeg_exe()


def _opening_glow(
    frame_idx: int, total_frames: int, style: str = "double_swell"
) -> float:
    """Return an amber LED glow intensity in [0.0, 1.0].

    Purpose: drive the builder's Act-1 LED glow curve on the
    physical LED point (`_apply_box_glow`); never a pixel edit
    of the master. Parameters:
        frame_idx: integer frame index within Act 1 (0-based).
        total_frames: total Act 1 frames (e.g. 84 desktop, 80 mobile).
        style: `"double_swell"` (default — unchanged legacy two-swell
            sine curve for all existing scenes) or `"single_brief"`
            (one single smooth pulse peaking once near frame 22 and
            settling to a calm steady 0.12 baseline — operator rule
            1 January 2027: "Have a single brief led pulse on both
            the act 1 and act 2 images to draw the users eye").
    Returns: float intensity for `_apply_box_glow`.
    Side effects: none (pure function).
    """
    if style == "single_brief":
        return _single_brief_curve(frame_idx, 0, 58, 22, 0.12)
    t = frame_idx / max(1, total_frames)
    # Two tasteful warm pulses starting at 0.50 on Frame 0 (matches poster).
    wave = 0.5 + 0.5 * math.sin(2.0 * math.pi * (2.0 * t))
    return 0.44 + 0.56 * wave


def _single_brief_curve(
    frame_idx: float,
    start_frame: float,
    end_frame: float,
    peak_frame: float,
    settle_level: float = 0.30,
) -> float:
    """One smooth bell-shaped swell from 0 that settles to `settle_level`.

    Purpose: one brief LED attention pulse with exactly ONE peak
    (unimodal — never a repeating blink). Parameters:
        frame_idx: current frame index (float allowed for normalised
            curves). Before `start_frame` or at/before frame 0 the
            value is 0 (unlit until the pulse begins).
        start_frame: frame where glow rises from 0.
        end_frame: frame where glow settles flat at `settle_level`.
        peak_frame: frame of the single maximum (value 1.0).
        settle_level: calm steady level after `end_frame` (in [0,1]).
    Returns: smooth intensity in [0, 1]. Pure, deterministic.
    """
    if frame_idx <= start_frame:
        return 0.0
    if frame_idx >= end_frame:
        return float(settle_level)
    # Split normalised phase into rise (0..1 at peak) and fall (1..settle):
    u = (frame_idx - start_frame) / max(1e-6, (end_frame - start_frame))
    p = (peak_frame - start_frame) / max(1e-6, (end_frame - start_frame))
    p = min(0.9, max(0.05, p))
    if u <= p:
        s = u / p
        smooth = s * s * (3.0 - 2.0 * s)
        return float(smooth)
    v = (u - p) / max(1e-6, (1.0 - p))
    smooth = v * v * (3.0 - 2.0 * v)
    return float(1.0 - (1.0 - settle_level) * smooth)


# Thread-safe bounded caches for ROI-scoped glow, bokeh, scrim, and text.
_CACHE_LOCK = threading.Lock()
_BOX_GLOW_CACHE: "OrderedDict[tuple, list]" = OrderedDict()
_CUE_BOKEH_CACHE: "OrderedDict[tuple, tuple]" = OrderedDict()
_CUE_SCRIM_CACHE: "OrderedDict[tuple, Image.Image]" = OrderedDict()
_CUE_TEXT_CACHE: "OrderedDict[tuple, Image.Image]" = OrderedDict()
_MAX_CACHE_ENTRIES = 64


def _lru_get(cache: "OrderedDict[tuple, object]", key: tuple):
    with _CACHE_LOCK:
        val = cache.get(key)
        if val is not None:
            cache.move_to_end(key)
        return val


def _lru_set(cache: "OrderedDict[tuple, object]", key: tuple, val) -> None:
    with _CACHE_LOCK:
        cache[key] = val
        cache.move_to_end(key)
        while len(cache) > _MAX_CACHE_ENTRIES:
            cache.popitem(last=False)


def _scale_rgba_alpha(patch: Image.Image, factor: float) -> Image.Image:
    """Return patch with alpha channel multiplied by factor in [0, 1]."""
    if factor >= 0.995:
        return patch
    if factor <= 0.0:
        return Image.new("RGBA", patch.size, (0, 0, 0, 0))
    lut = [min(255, int(i * factor + 0.5)) for i in range(256)]
    scaled = patch.copy()
    scaled.putalpha(scaled.getchannel("A").point(lut))
    return scaled


def _apply_box_glow(
    crop: Image.Image,
    box_px: Tuple[float, float, float, float],
    led_px: Tuple[float, float],
    intensity: float,
    is_mobile: bool = False,
    glow_style: str = "halo",
) -> Image.Image:
    """Composite ROI-cached amber glow on the appliance LED.

    Purpose: render the builder's Light-Emitting Diode (LED)
    glow strictly centred on the physical LED point at build
    time (rulebook section 3, rule 7). It is NOT for drawing
    light inside the source master PNG — the master keeps an
    unlit pin-light and the builder renders the glow.
    Parameters:
        crop: RGBA frame to composite onto (not mutated in place).
        box_px: appliance bounding box `(x0, y0, x1, y1)` in
            output frame pixels (used only by the legacy
            `"halo"` profile's backlight ellipse).
        led_px: physical LED centre `(x, y)` in output pixels.
        intensity: glow strength scalar (0 disables glow).
        is_mobile: True for portrait 540x960 output (uses
            portrait glow scale rather than 2560/1440 scale).
        glow_style: `"halo"` (default, unchanged legacy wide
            box backlight + desk bounce + wide LED bloom) or
            `"pinpoint"` (subtle operator-requested profile for
            `canary-wharf-night` Act 1: tiny LED core and tight
            short aura only, no whole-box backlight ellipse and
            no bright desk-bounce pool — rulebook section 3
            rule 14 and `HERO_PLATE_SPECIFICATIONS.md` section
            4.0 rule 7).
    Returns: new RGBA image with glow alpha-composited.
    Raises: none (returns `crop` unchanged for intensity <= 0.02).
    Side effects: reads and writes `_BOX_GLOW_CACHE` (thread-safe
        via `_lru_get`/`_lru_set`); cached by `glow_style` so the
        two profiles never collide in cache.
    """
    if intensity <= 0.02:
        return crop
    w, h = crop.size
    bx0, by0, bx1, by1 = box_px
    lx, ly = led_px
    if bx1 < 0 or bx0 > w or by1 < 0 or by0 > h:
        return crop

    cache_key = (
        w,
        h,
        round(bx0, 1),
        round(by0, 1),
        round(bx1, 1),
        round(by1, 1),
        round(lx, 1),
        round(ly, 1),
        is_mobile,
        glow_style,
    )
    patches = _lru_get(_BOX_GLOW_CACHE, cache_key)
    if patches is None:
        gs = (w / 1440.0) if not is_mobile else 1.0
        patches = []

        if glow_style == "pinpoint":
            # Pinpoint profile: tight amber indicator dot with a
            # small short-range warm aura (outer aura radius ~11px,
            # Gaussian blur ~4.2px at 2560w — NO wide disc, NO ring
            # and NO box backlight/desk pool). Stored at full glow
            # alpha so `_scale_rgba_alpha(patch, intensity)` scales
            # the whole pulse smoothly from unlit (0.0) to peak (1.0).
            r_wide = (11.0 if not is_mobile else 8.0) * gs
            b_led_r = (4.2 if not is_mobile else 3.0) * gs
            led_pad = int(math.ceil(r_wide + b_led_r * 3.0))
            lx0 = max(0, int(math.floor(lx)) - led_pad)
            ly0 = max(0, int(math.floor(ly)) - led_pad)
            lx1 = min(w, int(math.ceil(lx)) + led_pad)
            ly1 = min(h, int(math.ceil(ly)) + led_pad)
            lw, lh = max(1, lx1 - lx0), max(1, ly1 - ly0)
            clx, cly = lx - lx0, ly - ly0

            bloom = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
            ImageDraw.Draw(bloom).ellipse(
                [clx - r_wide, cly - r_wide, clx + r_wide, cly + r_wide],
                fill=(248, 158, 26, 205),
            )
            bloom = bloom.filter(ImageFilter.GaussianBlur(radius=b_led_r))

            r_core = (2.8 if not is_mobile else 2.0) * gs
            core = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
            ImageDraw.Draw(core).ellipse(
                [clx - r_core, cly - r_core, clx + r_core, cly + r_core],
                fill=(255, 198, 88, 250),
            )
            core = core.filter(ImageFilter.GaussianBlur(radius=0.9 * gs))
            led_patch = Image.alpha_composite(bloom, core)

            r_dot = (1.2 if not is_mobile else 0.9) * gs
            dot = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
            ImageDraw.Draw(dot).ellipse(
                [clx - r_dot, cly - r_dot, clx + r_dot, cly + r_dot],
                fill=(255, 232, 175, 255),
            )
            dot = dot.filter(ImageFilter.GaussianBlur(radius=0.4 * gs))
            led_patch = Image.alpha_composite(led_patch, dot)
            patches.append((led_patch, (lx0, ly0)))

        else:
            # 1. Box backlight + bounce (legacy).
            px = int(round((22 if not is_mobile else 15) * gs))
            py = int(round((18 if not is_mobile else 12) * gs))
            halo_r = (36 if not is_mobile else 24) * gs
            bp = int(round((18 if not is_mobile else 12) * gs))
            bd = int(round((22 if not is_mobile else 15) * gs))
            bt = int(round((5 if not is_mobile else 4) * gs))
            b_rad = (14 if not is_mobile else 10) * gs
            pad_x = int(math.ceil(max(px + halo_r * 3.0, bp + b_rad * 3.0)))
            pad_y_t = int(math.ceil(py + halo_r * 3.0))
            pad_y_b = int(math.ceil(max(py + halo_r * 3.0, bd + b_rad * 3.0)))
            gx0 = max(0, int(math.floor(bx0)) - pad_x)
            gy0 = max(0, int(math.floor(by0)) - pad_y_t)
            gx1 = min(w, int(math.ceil(bx1)) + pad_x)
            gy1 = min(h, int(math.ceil(by1)) + pad_y_b)
            gw, gh = max(1, gx1 - gx0), max(1, gy1 - gy0)

            halo = Image.new("RGBA", (gw, gh), (0, 0, 0, 0))
            ImageDraw.Draw(halo).ellipse(
                [bx0 - px - gx0, by0 - py - gy0, bx1 + px - gx0, by1 + py - gy0],
                fill=(245, 162, 16, 165),
            )
            halo = halo.filter(ImageFilter.GaussianBlur(radius=halo_r))
            cutout = Image.new("L", (gw, gh), 255)
            inset = int(round((4 if not is_mobile else 3) * gs))
            ImageDraw.Draw(cutout).rounded_rectangle(
                [
                    bx0 + inset - gx0,
                    by0 + inset - gy0,
                    bx1 - inset - gx0,
                    by1 - inset - gy0,
                ],
                radius=(10 if not is_mobile else 7) * gs,
                fill=0,
            )
            cutout = cutout.filter(
                ImageFilter.GaussianBlur(radius=(10 if not is_mobile else 7) * gs)
            )
            halo.putalpha(ImageChops.multiply(halo.getchannel("A"), cutout))

            bounce = Image.new("RGBA", (gw, gh), (0, 0, 0, 0))
            ImageDraw.Draw(bounce).ellipse(
                [
                    bx0 - bp - gx0,
                    by1 - bt - gy0,
                    bx1 + bp - gx0,
                    by1 + bd - gy0,
                ],
                fill=(251, 182, 28, 175),
            )
            bounce = bounce.filter(ImageFilter.GaussianBlur(radius=b_rad))
            desk_mask = Image.new("L", (gw, gh), 0)
            cut_y = by1 - int(round((3 if not is_mobile else 2) * gs)) - gy0
            ImageDraw.Draw(desk_mask).rectangle([0, cut_y, gw, gh], fill=255)
            desk_mask = desk_mask.filter(ImageFilter.GaussianBlur(radius=4 * gs))
            bounce.putalpha(ImageChops.multiply(bounce.getchannel("A"), desk_mask))
            patches.append((Image.alpha_composite(halo, bounce), (gx0, gy0)))

            # 2. Radiant three-ring amber flare on the front LED dot.
            if 0 <= lx < w and 0 <= ly < h:
                r_wide = (38 if not is_mobile else 26) * gs
                b_led_r = (14 if not is_mobile else 10) * gs
                led_pad = int(math.ceil(r_wide + b_led_r * 3.0))
                lx0 = max(0, int(math.floor(lx)) - led_pad)
                ly0 = max(0, int(math.floor(ly)) - led_pad)
                lx1 = min(w, int(math.ceil(lx)) + led_pad)
                ly1 = min(h, int(math.ceil(ly)) + led_pad)
                lw, lh = max(1, lx1 - lx0), max(1, ly1 - ly0)
                clx, cly = lx - lx0, ly - ly0

                bloom = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
                ImageDraw.Draw(bloom).ellipse(
                    [clx - r_wide, cly - r_wide, clx + r_wide, cly + r_wide],
                    fill=(251, 178, 24, 130),
                )
                bloom = bloom.filter(ImageFilter.GaussianBlur(radius=b_led_r))

                r_mid = (14 if not is_mobile else 10) * gs
                mid = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
                ImageDraw.Draw(mid).ellipse(
                    [clx - r_mid, cly - r_mid, clx + r_mid, cly + r_mid],
                    fill=(255, 206, 72, 230),
                )
                mid = mid.filter(
                    ImageFilter.GaussianBlur(
                        radius=(5 if not is_mobile else 4) * gs
                    )
                )
                led_patch = Image.alpha_composite(bloom, mid)

                r_core = (4 if not is_mobile else 3) * gs
                core = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
                ImageDraw.Draw(core).ellipse(
                    [clx - r_core, cly - r_core, clx + r_core, cly + r_core],
                    fill=(255, 250, 224, 255),
                )
                core = core.filter(ImageFilter.GaussianBlur(radius=1 * gs))
                led_patch = Image.alpha_composite(led_patch, core)
                patches.append((led_patch, (lx0, ly0)))

            _lru_set(_BOX_GLOW_CACHE, cache_key, patches)

    out = crop.copy()
    for patch, dest in patches:
        out.alpha_composite(_scale_rgba_alpha(patch, intensity), dest=dest)
    return out


def _render_sleeping_screen(size: Tuple[int, int]) -> Image.Image:
    """Render a clean, flat matte-charcoal sleeping monitor surface."""
    sw, sh = max(1, size[0]), max(1, size[1])
    img = Image.new("RGBA", (sw, sh), (20, 23, 28, 255))
    draw = ImageDraw.Draw(img)
    # Subtle dark inner bezel edge without distracting diagonal glare.
    draw.rectangle(
        [0, 0, sw - 1, sh - 1],
        outline=(12, 14, 18, 140),
        width=2,
    )
    return img


def _paste_screen_ui(
    crop: Image.Image, ui: Image.Image, xy: Tuple[int, int]
) -> None:
    """Paste monitor UI clipped to rounded inner-screen corners.

    The monitor plates have rounded bezel corners; a square paste would
    show white corners outside the pale bezel. The corner radius is
    1.5% of the screen height, matching the measured bezel radius, and
    the mask is supersampled four times for a clean anti-aliased edge.
    """
    w, h = ui.size
    radius = max(2, int(round(0.015 * h)))
    ss = 4
    mask = Image.new("L", (w * ss, h * ss), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, w * ss - 1, h * ss - 1], radius=radius * ss, fill=255
    )
    mask = mask.resize((w, h), Image.Resampling.LANCZOS)
    if ui.mode == "RGBA":
        alpha = ImageChops.multiply(ui.getchannel("A"), mask)
        crop.paste(ui, xy, alpha)
    else:
        crop.paste(ui, xy, mask)


def _draw_partial_polyline(
    draw: ImageDraw.ImageDraw,
    pts: List[Tuple[float, float]],
    progress: float,
    color: Tuple[int, int, int, int],
    width: int,
) -> Tuple[float, float]:
    """Draw fraction [0..1] of a polyline and return its tip point."""
    if len(pts) < 2 or progress <= 0.0:
        return pts[0]
    p = min(1.0, max(0.0, progress))
    seg_lens: List[float] = []
    total = 0.0
    for i in range(len(pts) - 1):
        dx = pts[i + 1][0] - pts[i][0]
        dy = pts[i + 1][1] - pts[i][1]
        d = math.hypot(dx, dy)
        seg_lens.append(d)
        total += d
    if total <= 0.0:
        return pts[0]
    target = total * p
    rem = target
    out_pts: List[Tuple[float, float]] = [pts[0]]
    for i, slen in enumerate(seg_lens):
        if rem >= slen:
            out_pts.append(pts[i + 1])
            rem -= slen
        else:
            t = rem / slen if slen > 0 else 0.0
            nx = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * t
            ny = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * t
            out_pts.append((nx, ny))
            break
    if len(out_pts) >= 2:
        draw.line(out_pts, fill=color, width=width, joint="curve")
    return out_pts[-1]


def _arc_points(
    cx: float,
    cy: float,
    r: float,
    start_deg: float,
    end_deg: float,
    steps: int = 20,
) -> List[Tuple[float, float]]:
    """Sample points along a circular arc from start_deg to end_deg."""
    pts: List[Tuple[float, float]] = []
    for k in range(steps + 1):
        ang = math.radians(start_deg + (end_deg - start_deg) * (k / steps))
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    return pts


def _rounded_rect_halves(
    x0: float,
    y0: float,
    x1: float,
    y1: float,
    r: float,
    entry_side: str,
) -> Tuple[List[Tuple[float, float]], List[Tuple[float, float]]]:
    """Return symmetric CW and CCW perimeter halves from entry midpoint."""
    rr = max(1.0, min(r, (x1 - x0) / 2.0, (y1 - y0) / 2.0))
    mx, my = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    if entry_side == "bottom":
        cw = (
            [(mx, y1), (x0 + rr, y1)]
            + _arc_points(x0 + rr, y1 - rr, rr, 90, 180)
            + [(x0, y0 + rr)]
            + _arc_points(x0 + rr, y0 + rr, rr, 180, 270)
            + [(mx, y0)]
        )
        ccw = (
            [(mx, y1), (x1 - rr, y1)]
            + _arc_points(x1 - rr, y1 - rr, rr, 90, 0)
            + [(x1, y0 + rr)]
            + _arc_points(x1 - rr, y0 + rr, rr, 0, -90)
            + [(mx, y0)]
        )
        return cw, ccw
    if entry_side == "top":
        cw = (
            [(mx, y0), (x1 - rr, y0)]
            + _arc_points(x1 - rr, y0 + rr, rr, -90, 0)
            + [(x1, y1 - rr)]
            + _arc_points(x1 - rr, y1 - rr, rr, 0, 90)
            + [(mx, y1)]
        )
        ccw = (
            [(mx, y0), (x0 + rr, y0)]
            + _arc_points(x0 + rr, y0 + rr, rr, -90, -180)
            + [(x0, y1 - rr)]
            + _arc_points(x0 + rr, y1 - rr, rr, 180, 90)
            + [(mx, y1)]
        )
        return cw, ccw
    # Default: entry at midpoint of left vertical edge.
    cw = (
        [(x0, my), (x0, y0 + rr)]
        + _arc_points(x0 + rr, y0 + rr, rr, 180, 270)
        + [(x1 - rr, y0)]
        + _arc_points(x1 - rr, y0 + rr, rr, -90, 0)
        + [(x1, my)]
    )
    ccw = (
        [(x0, my), (x0, y1 - rr)]
        + _arc_points(x0 + rr, y1 - rr, rr, 180, 90)
        + [(x1 - rr, y1)]
        + _arc_points(x1 - rr, y1 - rr, rr, 90, 0)
        + [(x1, my)]
    )
    return cw, ccw


def _tracked_text_width(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    tracking: float,
) -> float:
    """Return total advance width of text including extra letter spacing."""
    if not text:
        return 0.0
    return sum(draw.textlength(ch, font=font) for ch in text) + tracking * max(
        0, len(text) - 1
    )


def _draw_tracked_text(
    draw: ImageDraw.ImageDraw,
    pos: Tuple[float, float],
    text: str,
    font: ImageFont.FreeTypeFont,
    fill: Tuple[int, int, int, int],
    tracking: float,
) -> None:
    """Render text glyph by glyph with uniform architectural tracking."""
    x, y = pos
    for idx, ch in enumerate(text):
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font)
        if idx < len(text) - 1:
            x += tracking


def _apply_device_cue(
    crop: Image.Image,
    box_px: Tuple[float, float, float, float],
    led_px: Tuple[float, float],
    scr_px: Tuple[float, float, float, float],
    cue_alpha: float,
    pulse_t: float,
    is_mobile: bool = False,
    line_p: float = 1.0,
    border_p: float = 1.0,
    fill_a: float = 1.0,
    label: str = "LOCAL AI",
    scrim_alpha: int = 86,
    bg_blur: float = 0.0,
    tone: str = "light",
    static_bg_key: Optional[str] = None,
    led_ripples: bool = True,
) -> Image.Image:
    """Composite LED ripples and boxless editorial hairline rule callout.

    Args:
        crop: Base frame in RGBA mode.
        box_px: Appliance bounding box in output pixels (x0, y0, x1, y1).
        led_px: Front Light-Emitting Diode (LED) coordinates (x, y).
        scr_px: Monitor screen bounds (x0, y0, x1, y1); off-canvas indicates
            the lone-appliance Act-1 opening frame.
        cue_alpha: Overall opacity multiplier in [0.0, 1.0].
        pulse_t: Normalised ripple animation phase in [0.0, 1.0).
        is_mobile: True when rendering the 540x960 portrait output.
        line_p: Stem leader draw progress in [0.0, 1.0].
        border_p: Baseline hairline rule sweep progress in [0.0, 1.0].
        fill_a: Text, local bokeh, and optical scrim reveal in [0.0, 1.0].
        label: Callout wording rendered uppercase with wide tracking.
        scrim_alpha: Peak alpha (0-255) for the feathered dual-layer scrim.
        bg_blur: Logical Gaussian radius for feathered local background
            defocus (0.0 disables optical bokeh).
        tone: Ink palette ("light" for alabaster on dark/complex backdrops;
            "dark" for deep slate ink on smooth sunlit walls).
        static_bg_key: Optional cache key for locked-off Act-1 plates so the
            local Gaussian bokeh patch is blurred once instead of per frame.
        led_ripples: when False, skip the two expanding concentric gold
            LED ripple rings (used with `led_glow_style="pinpoint"` on
            `canary-wharf-night` Act 1 so only a subtle pinpoint dot is
            shown — operator rule 1 January 2027). Default True keeps
            all other scenes unchanged.

    Returns:
        Composited RGBA image matching crop dimensions.
    """
    if cue_alpha <= 0.02:
        return crop
    w, h = crop.size
    bx0, by0, bx1, by1 = box_px
    lx, ly = led_px
    gs = (w / 1440.0) if not is_mobile else 1.0
    is_dark = tone == "dark"

    out = crop.copy()

    # 1. Two slow expanding warm-gold concentric ripples strictly in LED ROI.
    # Skipped when led_ripples is False (pinpoint glow profile).
    max_r = (36.0 if not is_mobile else 26.0) * gs
    min_r = (6.0 if not is_mobile else 4.0) * gs
    ring_w = max(1, int(round((1.4 if not is_mobile else 1.2) * gs)))
    if led_ripples and 0 <= lx < w and 0 <= ly < h:
        led_pad = int(math.ceil(max_r + ring_w + 4.0 * gs))
        lrx0 = max(0, int(math.floor(lx)) - led_pad)
        lry0 = max(0, int(math.floor(ly)) - led_pad)
        lrx1 = min(w, int(math.ceil(lx)) + led_pad)
        lry1 = min(h, int(math.ceil(ly)) + led_pad)
        ripple_roi = Image.new(
            "RGBA", (max(1, lrx1 - lrx0), max(1, lry1 - lry0)), (0, 0, 0, 0)
        )
        rd = ImageDraw.Draw(ripple_roi)
        clx, cly = lx - lrx0, ly - lry0
        drew_ring = False
        for phase_off in (0.0, 0.5):
            pt = (pulse_t + phase_off) % 1.0
            rad = min_r + (max_r - min_r) * pt
            alpha_r = int(round(165 * (1.0 - pt) * (1.0 - pt)))
            if alpha_r > 4:
                rd.ellipse(
                    [clx - rad, cly - rad, clx + rad, cly + rad],
                    outline=(243, 210, 133, alpha_r),
                    width=ring_w,
                )
                drew_ring = True
        if drew_ring:
            ripple_roi = ripple_roi.filter(
                ImageFilter.GaussianBlur(radius=0.8 * gs)
            )
            out.alpha_composite(
                _scale_rgba_alpha(ripple_roi, cue_alpha), dest=(lrx0, lry0)
            )

    # 2. Compute boxless editorial typography, stem, and baseline rule layout.
    label_text = label.upper()
    font_sz = int(round((16.5 * gs) if not is_mobile else 21.0))
    font_sz = max(9, font_sz)
    tracking = (0.20 if not is_mobile else 0.15) * font_sz
    fnt_1x = ImageFont.truetype(FONT_EDITORIAL, font_sz)
    _probe_d = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    text_w = _tracked_text_width(_probe_d, label_text, fnt_1x, tracking)
    # Measure uppercase cap bounds using letters only so middots do not shift
    # the vertical baseline alignment above the hairline rule.
    cap_bbox = _probe_d.textbbox((0, 0), "LOCALAI", font=fnt_1x)
    cap_top = cap_bbox[1]
    cap_bot = cap_bbox[3]
    cap_h = max(1.0, float(cap_bot - cap_top))

    rule_pad_x = (14.0 * gs) if not is_mobile else 14.0
    rule_w = text_w + rule_pad_x * 2.0
    gap_rule = (10.0 * gs) if not is_mobile else 11.0
    stem_h = (38.0 * gs) if not is_mobile else 36.0

    bcx = (bx0 + bx1) / 2.0
    if is_dark:
        stem_col = (138, 93, 18, 245)
        rule_col = (138, 93, 18, 245)
        ink_rgb = (15, 23, 42)
        ink_peak_a = 250
    else:
        stem_col = (244, 218, 156, 245)
        rule_col = (244, 218, 156, 245)
        ink_rgb = (252, 251, 248)
        ink_peak_a = 255
    line_w = (1.45 * gs) if not is_mobile else 1.8
    anchor_r = (2.8 * gs) if not is_mobile else 3.2

    sx0, sx1 = scr_px[0], scr_px[2]
    screen_off = sx0 >= w - 10 or sx1 <= 10
    text_above = True
    sweep_mode = "centre"

    if screen_off:
        # Lone appliance hero shot: vertical hairline rising straight above.
        ax, ay = bcx, by0 - (10.0 * gs if not is_mobile else 12.0)
        ex, ey = ax, ay - stem_h
        rule_x0 = ex - rule_w / 2.0
        rule_y = ey
        leader_pts = [(ax, ay), (ex, ey)]
    elif not is_mobile:
        if bcx > sx1 + 95.0 * gs:
            # Clear headroom straight above appliance beside monitor.
            ax, ay = bcx, by0 - 10.0 * gs
            ex, ey = ax, ay - stem_h
            rule_x0 = ex - rule_w / 2.0
            rule_y = ey
            leader_pts = [(ax, ay), (ex, ey)]
        else:
            # Angle cleanly up-right to stay well clear of monitor bezel.
            ax = min(bx1 - 18.0 * gs, max(bcx + 12.0 * gs, sx1 + 12.0 * gs))
            ay = by0 - 6.0 * gs
            kx, ky = ax + 42.0 * gs, ay - 42.0 * gs
            ex, ey = kx + 18.0 * gs, ky
            rule_x0 = ex
            rule_y = ey
            leader_pts = [(ax, ay), (kx, ky), (ex, ey)]
            sweep_mode = "right"
    else:
        # Mobile room shot: drop below keyboard/mouse with rule above copy.
        ax, ay = bcx, by1 + 5.0 * gs
        ex, ey = ax, min(822.0, by1 + 48.0)
        rule_x0 = ex - rule_w / 2.0
        rule_y = ey
        leader_pts = [(ax, ay), (ex, ey)]
        text_above = False

    margin_x = 16.0 * gs if not is_mobile else 18.0
    rule_x0 = max(margin_x, min(w - margin_x - rule_w, rule_x0))
    rule_x1 = rule_x0 + rule_w
    rule_y = max(
        (24.0 + cap_h + gap_rule) if text_above else 16.0 * gs,
        min(h - 16.0 * gs - (0.0 if text_above else cap_h + gap_rule), rule_y),
    )

    y_lift = (1.0 - fill_a) * 4.0 * gs
    text_x = rule_x0 + (rule_w - text_w) / 2.0
    if text_above:
        text_y = rule_y - gap_rule - cap_bot + y_lift
        text_vis_y0 = rule_y - gap_rule - cap_h
        text_vis_y1 = rule_y - gap_rule
    else:
        text_y = rule_y + gap_rule - cap_top - y_lift
        text_vis_y0 = rule_y + gap_rule
        text_vis_y1 = rule_y + gap_rule + cap_h

    # Compute local Region of Interest (ROI) with generous padding so the
    # feathered bokeh and dual-layer scrim never clip at the ROI border.
    all_xs = [pt[0] for pt in leader_pts] + [
        ax - anchor_r,
        ax + anchor_r,
        rule_x0,
        rule_x1,
        text_x,
        text_x + text_w,
    ]
    all_ys = [pt[1] for pt in leader_pts] + [
        ay - anchor_r,
        ay + anchor_r,
        rule_y,
        text_vis_y0,
        text_vis_y1,
    ]
    outer_blur = 38.0 * gs if not is_mobile else 34.0
    s_pad_x = 64.0 * gs if not is_mobile else 52.0
    s_pad_y = 30.0 * gs if not is_mobile else 24.0
    pad_roi = int(math.ceil(outer_blur * 2.5 + s_pad_x * 0.5))
    rx0 = max(0, int(math.floor(min(all_xs))) - pad_roi)
    ry0 = max(0, int(math.floor(min(all_ys))) - pad_roi)
    rx1 = min(w, int(math.ceil(max(all_xs))) + pad_roi)
    ry1 = min(h, int(math.ceil(max(all_ys))) + pad_roi)
    rw = max(1, rx1 - rx0)
    rh = max(1, ry1 - ry0)

    # 2b. Feathered local optical bokeh directly behind complex textures.
    bokeh_eff = fill_a * cue_alpha
    if bokeh_eff > 0.01 and bg_blur > 0.1:
        b_pad_x = 30.0 * gs if not is_mobile else 26.0
        b_pad_y = 18.0 * gs if not is_mobile else 16.0
        b_blur = 22.0 * gs if not is_mobile else 20.0
        roi_bg = out.crop((rx0, ry0, rx1, ry1))
        cached_b = None
        if static_bg_key is not None:
            bkey = (
                static_bg_key,
                rx0,
                ry0,
                rx1,
                ry1,
                round(bg_blur, 2),
                round(gs, 3),
                round(rule_x0, 1),
                round(rule_y, 1),
            )
            cached_b = _lru_get(_CUE_BOKEH_CACHE, bkey)
        if cached_b is None:
            blurred_bg = roi_bg.filter(
                ImageFilter.GaussianBlur(radius=bg_blur * gs)
            )
            bmask_full = Image.new("L", (rw, rh), 0)
            ImageDraw.Draw(bmask_full).ellipse(
                [
                    rule_x0 - b_pad_x - rx0,
                    min(text_vis_y0, rule_y) - b_pad_y - ry0,
                    rule_x1 + b_pad_x - rx0,
                    max(text_vis_y1, rule_y) + b_pad_y - ry0,
                ],
                fill=255,
            )
            bmask_full = bmask_full.filter(
                ImageFilter.GaussianBlur(radius=b_blur)
            )
            if static_bg_key is not None:
                _lru_set(_CUE_BOKEH_CACHE, bkey, (blurred_bg, bmask_full))
        else:
            blurred_bg, bmask_full = cached_b
        bmask = (
            bmask_full
            if bokeh_eff >= 0.995
            else bmask_full.point(
                [min(255, int(i * bokeh_eff + 0.5)) for i in range(256)]
            )
        )
        out.paste(Image.composite(blurred_bg, roi_bg, bmask), (rx0, ry0))

    # Build callout overlay strictly inside ROI (rw x rh), never full frame.
    overlay_roi = Image.new("RGBA", (rw, rh), (0, 0, 0, 0))

    # 3. Cached dual-layer feathered atmospheric scrim (scaled by fill_a).
    if fill_a > 0.01 and scrim_alpha > 0:
        ell_y0 = min(text_vis_y0, rule_y)
        ell_y1 = max(text_vis_y1, rule_y)
        scrim_key = (
            rw,
            rh,
            round(rule_x0 - rx0, 1),
            round(rule_x1 - rx0, 1),
            round(ell_y0 - ry0, 1),
            round(ell_y1 - ry0, 1),
            scrim_alpha,
            is_dark,
            round(gs, 3),
            is_mobile,
        )
        scrim_unit = _lru_get(_CUE_SCRIM_CACHE, scrim_key)
        if scrim_unit is None:
            if is_dark:
                outer_rgb, inner_rgb = (238, 232, 220), (242, 237, 226)
                outer_mul, inner_mul = 0.65, 0.85
            else:
                outer_rgb, inner_rgb = (10, 13, 20), (10, 13, 20)
                outer_mul, inner_mul = 0.58, 0.78
            outer_roi = Image.new("RGBA", (rw, rh), (0, 0, 0, 0))
            ImageDraw.Draw(outer_roi).ellipse(
                [
                    rule_x0 - s_pad_x - rx0,
                    ell_y0 - s_pad_y - ry0,
                    rule_x1 + s_pad_x - rx0,
                    ell_y1 + s_pad_y - ry0,
                ],
                fill=(*outer_rgb, int(round(scrim_alpha * outer_mul))),
            )
            outer_roi = outer_roi.filter(
                ImageFilter.GaussianBlur(radius=outer_blur)
            )
            in_pad_x = 26.0 * gs if not is_mobile else 24.0
            in_pad_y = 13.0 * gs if not is_mobile else 12.0
            in_blur = 16.0 * gs if not is_mobile else 15.0
            inner_roi = Image.new("RGBA", (rw, rh), (0, 0, 0, 0))
            ImageDraw.Draw(inner_roi).ellipse(
                [
                    rule_x0 - in_pad_x - rx0,
                    ell_y0 - in_pad_y - ry0,
                    rule_x1 + in_pad_x - rx0,
                    ell_y1 + in_pad_y - ry0,
                ],
                fill=(*inner_rgb, int(round(scrim_alpha * inner_mul))),
            )
            inner_roi = inner_roi.filter(
                ImageFilter.GaussianBlur(radius=in_blur)
            )
            scrim_unit = Image.alpha_composite(outer_roi, inner_roi)
            _lru_set(_CUE_SCRIM_CACHE, scrim_key, scrim_unit)
        overlay_roi.alpha_composite(
            _scale_rgba_alpha(scrim_unit, fill_a), dest=(0, 0)
        )

    # 4. Render anchor dot, vertical stem, and baseline rule at 4x ROI.
    ss = 4
    vec_hi = Image.new("RGBA", (rw * ss, rh * ss), (0, 0, 0, 0))
    vd = ImageDraw.Draw(vec_hi)

    def _spx(x: float, y: float) -> Tuple[float, float]:
        return ((x - rx0) * ss, (y - ry0) * ss)

    lw_s = max(1, int(round(line_w * ss)))
    if line_p > 0.01:
        anc_a = int(round(245 * min(1.0, line_p / 0.25)))
        ax_s, ay_s = _spx(ax, ay)
        ar_s = anchor_r * ss
        vd.ellipse(
            [ax_s - ar_s, ay_s - ar_s, ax_s + ar_s, ay_s + ar_s],
            fill=(stem_col[0], stem_col[1], stem_col[2], anc_a),
        )
        pts_s = [_spx(px, py) for px, py in leader_pts]
        _draw_partial_polyline(vd, pts_s, line_p, stem_col, lw_s)

    if border_p > 0.01:
        if sweep_mode == "right":
            rx_end = rule_x0 + (rule_x1 - rule_x0) * border_p
            p0 = _spx(rule_x0, rule_y)
            p1 = _spx(rx_end, rule_y)
            vd.line([p0, p1], fill=rule_col, width=lw_s)
        else:
            cx_r = (rule_x0 + rule_x1) / 2.0
            half_len = (rule_x1 - rule_x0) / 2.0 * border_p
            p0 = _spx(cx_r - half_len, rule_y)
            p1 = _spx(cx_r + half_len, rule_y)
            vd.line([p0, p1], fill=rule_col, width=lw_s)

    vec_lo = vec_hi.resize((rw, rh), Image.Resampling.LANCZOS)
    if border_p > 0.01 or line_p > 0.01:
        if not is_dark:
            v_alpha = vec_lo.getchannel("A").point(
                lambda p: int(round(p * 0.82))
            )
            v_sh = Image.new("RGBA", (rw, rh), (8, 10, 16, 0))
            v_sh.putalpha(v_alpha)
            v_sh = v_sh.filter(ImageFilter.GaussianBlur(radius=1.8 * gs))
            overlay_roi.alpha_composite(
                v_sh, dest=(0, max(1, int(round(1.0 * gs))))
            )
        elif scrim_alpha > 0:
            v_alpha = vec_lo.getchannel("A").point(
                lambda p: int(round(p * 0.45))
            )
            v_sh = Image.new("RGBA", (rw, rh), (250, 247, 240, 0))
            v_sh.putalpha(v_alpha)
            v_sh = v_sh.filter(ImageFilter.GaussianBlur(radius=1.8 * gs))
            overlay_roi.alpha_composite(v_sh, dest=(0, 0))
    overlay_roi.alpha_composite(vec_lo, dest=(0, 0))

    # 5. Render tracked lettering + shadow at 4x ROI (cached at steady fill).
    if fill_a > 0.01:
        steady_key = (
            (
                label_text,
                rw,
                rh,
                round(text_x - rx0, 1),
                round(text_y - ry0, 1),
                font_sz,
                is_dark,
                scrim_alpha,
                round(gs, 3),
            )
            if fill_a >= 0.995
            else None
        )
        txt_comp = (
            _lru_get(_CUE_TEXT_CACHE, steady_key)
            if steady_key is not None
            else None
        )
        if txt_comp is None:
            txt_hi = Image.new("RGBA", (rw * ss, rh * ss), (0, 0, 0, 0))
            td = ImageDraw.Draw(txt_hi)
            fnt_hi = ImageFont.truetype(FONT_EDITORIAL, max(9, font_sz * ss))
            tx_s, ty_s = _spx(text_x, text_y)
            _draw_tracked_text(
                td,
                (tx_s, ty_s),
                label_text,
                fnt_hi,
                (*ink_rgb, int(round(ink_peak_a * fill_a))),
                tracking * ss,
            )
            txt_lo = txt_hi.resize((rw, rh), Image.Resampling.LANCZOS)
            txt_comp = Image.new("RGBA", (rw, rh), (0, 0, 0, 0))
            if not is_dark:
                for mul, rad, dy in (
                    (0.92, 1.1, 0.5),
                    (0.85, 3.2, 1.5),
                    (0.55, 8.0, 2.5),
                ):
                    t_alpha = txt_lo.getchannel("A").point(
                        [min(255, int(i * mul + 0.5)) for i in range(256)]
                    )
                    t_sh = Image.new("RGBA", (rw, rh), (8, 10, 16, 0))
                    t_sh.putalpha(t_alpha)
                    t_sh = t_sh.filter(ImageFilter.GaussianBlur(radius=rad * gs))
                    txt_comp.alpha_composite(
                        t_sh, dest=(0, int(round(dy * gs)))
                    )
            else:
                lift_layers = (
                    ((0.65, 1.6), (0.45, 4.5))
                    if scrim_alpha > 0
                    else ((0.35, 2.5),)
                )
                for mul, rad in lift_layers:
                    t_alpha = txt_lo.getchannel("A").point(
                        [min(255, int(i * mul + 0.5)) for i in range(256)]
                    )
                    t_sh = Image.new("RGBA", (rw, rh), (248, 244, 236, 0))
                    t_sh.putalpha(t_alpha)
                    t_sh = t_sh.filter(ImageFilter.GaussianBlur(radius=rad * gs))
                    txt_comp.alpha_composite(t_sh, dest=(0, 0))
            txt_comp.alpha_composite(txt_lo, dest=(0, 0))
            if steady_key is not None:
                _lru_set(_CUE_TEXT_CACHE, steady_key, txt_comp)
        overlay_roi.alpha_composite(txt_comp, dest=(0, 0))

    out.alpha_composite(
        _scale_rgba_alpha(overlay_roi, cue_alpha), dest=(rx0, ry0)
    )
    return out


def _opening_wake_and_cue(
    frame_idx: int, total_frames: int
) -> Tuple[float, float, float, float, float, float]:
    """Return (wake, cue_a, pulse_t, line_p, border_p, fill_a) for frame."""
    is_desk = total_frames >= 50
    if is_desk:
        l_start, l_end = 5, 15
        b_start, b_end = 15, 24
        f_start, f_end = 16, 25
        fade_start, fade_end = 38, 48
        wake_start = 40
    else:
        l_start, l_end = 4, 13
        b_start, b_end = 13, 21
        f_start, f_end = 14, 22
        fade_start, fade_end = 34, 43
        wake_start = 36

    def _ramp(idx: int, s: int, e: int) -> float:
        if idx <= s:
            return 0.0
        if idx >= e:
            return 1.0
        return ease_in_out_cubic((idx - s) / float(e - s))

    line_p = _ramp(frame_idx, l_start, l_end)
    border_p = _ramp(frame_idx, b_start, b_end)
    fill_a = _ramp(frame_idx, f_start, f_end)
    wake = min(1.0, max(0.0, (frame_idx - wake_start + 1) / (total_frames - wake_start)))
    if frame_idx < wake_start:
        wake = 0.0

    if frame_idx < fade_start:
        cue_a = 1.0
    elif frame_idx < fade_end:
        cue_a = 1.0 - (frame_idx - fade_start) / float(fade_end - fade_start)
    else:
        cue_a = 0.0
    pulse_t = frame_idx / max(1, total_frames - 10)
    return wake, max(0.0, min(1.0, cue_a)), pulse_t, line_p, border_p, fill_a


def _open_ffmpeg_writer(
    out_path: Path, width: int, height: int, crf: int = 20,
    preset: str = "slow",
) -> subprocess.Popen:
    """Spawn ffmpeg reading raw 24-bit RGB frames from stdin."""
    exe = _resolve_ffmpeg()
    level = "5.0" if width >= 2048 else "4.0"
    vaapi_dev = Path("/dev/dri/renderD128")
    if FAST_ENCODE and vaapi_dev.exists():
        # Fast draft preview using Intel VA-API hardware encoder (larger file).
        cmd = [
            exe,
            "-y",
            "-vaapi_device",
            str(vaapi_dev),
            "-f",
            "rawvideo",
            "-vcodec",
            "rawvideo",
            "-s",
            f"{width}x{height}",
            "-pix_fmt",
            "rgb24",
            "-r",
            str(FPS),
            "-i",
            "-",
            "-an",
            "-vf",
            "format=nv12,hwupload",
            "-c:v",
            "h264_vaapi",
            "-qp",
            str(crf + 2),
            "-movflags",
            "+faststart",
            str(out_path),
        ]
    else:
        eff_preset = "veryfast" if FAST_ENCODE else preset
        cmd = [
            exe,
            "-y",
            "-f",
            "rawvideo",
            "-vcodec",
            "rawvideo",
            "-s",
            f"{width}x{height}",
            "-pix_fmt",
            "rgb24",
            "-r",
            str(FPS),
            "-i",
            "-",
            "-an",
            "-c:v",
            "libx264",
            "-profile:v",
            "high",
            "-level:v",
            level,
            "-pix_fmt",
            "yuv420p",
            "-crf",
            str(crf),
            "-preset",
            eff_preset,
            "-movflags",
            "+faststart",
            str(out_path),
        ]
    return subprocess.Popen(
        cmd,
        stdin=subprocess.PIPE,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.PIPE,
    )


class _AsyncFrameWriter:
    """Overlaps Pillow frame rendering with ffmpeg stdin pipe writes."""

    def __init__(self, proc: subprocess.Popen, maxsize: int = 8) -> None:
        self._proc = proc
        self._q: "queue.Queue[Optional[Tuple[bytes, int]]]" = queue.Queue(
            maxsize=maxsize
        )
        self._err: Optional[BaseException] = None
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def _run(self) -> None:
        stdin = self._proc.stdin
        assert stdin is not None
        try:
            while True:
                item = self._q.get()
                if item is None:
                    break
                raw, count = item
                for _ in range(count):
                    stdin.write(raw)
        except BaseException as exc:  # pylint: disable=broad-except
            self._err = exc

    def write(self, frame: Image.Image, count: int = 1) -> None:
        if self._err is not None:
            raise self._err
        raw = frame.convert("RGB").tobytes()
        self._q.put((raw, count))

    def finish(self, label: str) -> None:
        self._q.put(None)
        self._thread.join()
        if self._err is not None:
            raise self._err
        _finish_ffmpeg(self._proc, label)


def _write_frames(proc, frame: Image.Image, count: int) -> None:
    """Write count identical RGB frame bytes into ffmpeg stdin."""
    if isinstance(proc, _AsyncFrameWriter):
        proc.write(frame, count)
        return
    raw = frame.convert("RGB").tobytes()
    assert proc.stdin is not None
    for _ in range(count):
        proc.stdin.write(raw)


def _finish_ffmpeg(proc, label: str) -> None:
    """Close stdin and fail loudly if ffmpeg returns non-zero."""
    if isinstance(proc, _AsyncFrameWriter):
        proc.finish(label)
        return
    assert proc.stdin is not None
    proc.stdin.close()
    err = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
    code = proc.wait()
    if code != 0:
        raise RuntimeError(f"ffmpeg failed for {label} (exit {code}): {err}")


def compose_desktop_frame(
    office_img: Image.Image,
    ui_img: Image.Image,
    zoom: float,
    led_glow: float = 0.0,
    screen_wake: float = 1.0,
    cue_alpha: float = 0.0,
    pulse_t: float = 0.0,
    line_p: float = 1.0,
    border_p: float = 1.0,
    fill_a: float = 1.0,
) -> Image.Image:
    """Composite super-sampled UI onto 5K master at crisp 2560x1440."""
    bw, bh = office_img.size
    sx = bw / ORIG_DESK_W
    sy = bh / ORIG_DESK_H
    sx0_b = DESK_SCR[0] * sx
    sy0_b = DESK_SCR[1] * sy
    sx1_b = DESK_SCR[2] * sx
    sy1_b = DESK_SCR[3] * sy

    # Sweet-spot zoom leaves 23.0% top headroom and 17.0% bottom margin so
    # text stays crisp above the monitor bezel across laptop and wide screens.
    scr_h = sy1_b - sy0_b
    target_h = scr_h / 0.60
    target_w = target_h * (OUT_DESK_W / OUT_DESK_H)
    scr_cx = (sx0_b + sx1_b) / 2.0
    target_cy = sy0_b + 0.270 * target_h

    cur_w = bw + (target_w - bw) * zoom
    cur_h = bh + (target_h - bh) * zoom
    cur_cx = (bw / 2.0) + (scr_cx - bw / 2.0) * zoom
    cur_cy = (bh / 2.0) + (target_cy - bh / 2.0) * zoom

    vx0, vy0 = cur_cx - cur_w / 2.0, cur_cy - cur_h / 2.0
    vx1, vy1 = cur_cx + cur_w / 2.0, cur_cy + cur_h / 2.0

    crop = (
        office_img.crop((vx0, vy0, vx1, vy1))
        .resize((OUT_DESK_W, OUT_DESK_H), Image.Resampling.LANCZOS)
        .filter(ImageFilter.UnsharpMask(radius=0.85, percent=42, threshold=2))
        .convert("RGBA")
    )

    dx0 = int(round((sx0_b - vx0) / cur_w * OUT_DESK_W))
    dy0 = int(round((sy0_b - vy0) / cur_h * OUT_DESK_H))
    dx1 = int(round((sx1_b - vx0) / cur_w * OUT_DESK_W))
    dy1 = int(round((sy1_b - vy0) / cur_h * OUT_DESK_H))
    ui_sz = (max(1, dx1 - dx0), max(1, dy1 - dy0))
    ui_scaled = ui_img.resize(ui_sz, Image.Resampling.LANCZOS)

    if screen_wake < 0.999:
        sleep_img = _render_sleeping_screen(ui_sz)
        ui_scaled = Image.blend(
            sleep_img, ui_scaled, ease_in_out_cubic(max(0.0, screen_wake))
        )
    elif zoom < 0.85:
        sheen_alpha = int(18 * (1.0 - zoom / 0.85))
        sheen = Image.new("RGBA", ui_scaled.size, (0, 0, 0, 0))
        sw, sh = ui_scaled.size
        ImageDraw.Draw(sheen).polygon(
            [(0, 0), (int(sw * 0.56), 0), (int(sw * 0.26), sh), (0, sh)],
            fill=(255, 255, 255, sheen_alpha),
        )
        ui_scaled = Image.alpha_composite(ui_scaled, sheen)

    crop.paste(ui_scaled, (dx0, dy0), ui_scaled)

    box_px = (
        (DESK_BOX[0] * sx - vx0) / cur_w * OUT_DESK_W,
        (DESK_BOX[1] * sy - vy0) / cur_h * OUT_DESK_H,
        (DESK_BOX[2] * sx - vx0) / cur_w * OUT_DESK_W,
        (DESK_BOX[3] * sy - vy0) / cur_h * OUT_DESK_H,
    )
    lx = (DESK_LED[0] * sx - vx0) / cur_w * OUT_DESK_W
    ly = (DESK_LED[1] * sy - vy0) / cur_h * OUT_DESK_H

    if led_glow > 0.02 and zoom < 0.45:
        eff = led_glow * (1.0 - zoom / 0.45)
        crop = _apply_box_glow(crop, box_px, (lx, ly), eff, is_mobile=False)
    if cue_alpha > 0.02 and zoom < 0.15:
        crop = _apply_device_cue(
            crop,
            box_px,
            (lx, ly),
            (dx0, dy0, dx1, dy1),
            cue_alpha,
            pulse_t,
            is_mobile=False,
            line_p=line_p,
            border_p=border_p,
            fill_a=fill_a,
        )

    return crop.convert("RGB")


def compose_mobile_wide(
    office_img: Image.Image,
    desk_idle_ui: Image.Image,
    zoom: float,
    led_glow: float = 0.0,
    screen_wake: float = 1.0,
    cue_alpha: float = 0.0,
    pulse_t: float = 0.0,
    line_p: float = 1.0,
    border_p: float = 1.0,
    fill_a: float = 1.0,
) -> Image.Image:
    """Render portrait office zoom from 5K master before UI morph."""
    bw, bh = office_img.size
    sx = bw / ORIG_MOB_W
    sy = bh / ORIG_MOB_H
    sx0_b = MOB_SCR[0] * sx
    sy0_b = MOB_SCR[1] * sy
    sx1_b = MOB_SCR[2] * sx
    sy1_b = MOB_SCR[3] * sy

    target_w = (sx1_b - sx0_b) + 28.0 * sx
    target_h = target_w * (MOB_H / MOB_W)
    scr_cx = (sx0_b + sx1_b) / 2.0
    scr_cy = (sy0_b + sy1_b) / 2.0

    cur_w = bw + (target_w - bw) * zoom
    cur_h = bh + (target_h - bh) * zoom
    cur_cx = (bw / 2.0) + (scr_cx - bw / 2.0) * zoom
    cur_cy = (bh / 2.0) + (scr_cy - bh / 2.0) * zoom

    vx0, vy0 = cur_cx - cur_w / 2.0, cur_cy - cur_h / 2.0
    vx1, vy1 = cur_cx + cur_w / 2.0, cur_cy + cur_h / 2.0

    crop = (
        office_img.crop((vx0, vy0, vx1, vy1))
        .resize((MOB_W, MOB_H), Image.Resampling.LANCZOS)
        .convert("RGBA")
    )

    dx0 = int(round((sx0_b - vx0) / cur_w * MOB_W))
    dy0 = int(round((sy0_b - vy0) / cur_h * MOB_H))
    dx1 = int(round((sx1_b - vx0) / cur_w * MOB_W))
    dy1 = int(round((sy1_b - vy0) / cur_h * MOB_H))
    ui_sz = (max(1, dx1 - dx0), max(1, dy1 - dy0))
    ui_scaled = desk_idle_ui.resize(ui_sz, Image.Resampling.LANCZOS)
    if screen_wake < 0.999:
        sleep_img = _render_sleeping_screen(ui_sz)
        ui_scaled = Image.blend(
            sleep_img, ui_scaled, ease_in_out_cubic(max(0.0, screen_wake))
        )
    crop.paste(ui_scaled, (dx0, dy0), ui_scaled)

    box_px = (
        (MOB_BOX[0] * sx - vx0) / cur_w * MOB_W,
        (MOB_BOX[1] * sy - vy0) / cur_h * MOB_H,
        (MOB_BOX[2] * sx - vx0) / cur_w * MOB_W,
        (MOB_BOX[3] * sy - vy0) / cur_h * MOB_H,
    )
    lx = (MOB_LED[0] * sx - vx0) / cur_w * MOB_W
    ly = (MOB_LED[1] * sy - vy0) / cur_h * MOB_H

    if led_glow > 0.02 and zoom < 0.45:
        eff = led_glow * (1.0 - zoom / 0.45)
        crop = _apply_box_glow(crop, box_px, (lx, ly), eff, is_mobile=True)
    if cue_alpha > 0.02 and zoom < 0.15:
        crop = _apply_device_cue(
            crop,
            box_px,
            (lx, ly),
            (dx0, dy0, dx1, dy1),
            cue_alpha,
            pulse_t,
            is_mobile=True,
            line_p=line_p,
            border_p=border_p,
            fill_a=fill_a,
        )

    return crop.convert("RGB")


def _opening_pano_cue(
    frame_idx: int, total_frames: int
) -> Tuple[float, float, float, float, float]:
    """Return (cue_a, pulse_t, line_p, border_p, fill_a) for Act 1 alone."""
    is_desk = total_frames >= 44
    if is_desk:
        l_s, l_e = 4, 12
        b_s, b_e = 12, 20
        f_s, f_e = 13, 21
        fade_s, fade_e = 34, 42
    else:
        l_s, l_e = 4, 11
        b_s, b_e = 11, 19
        f_s, f_e = 12, 20
        fade_s, fade_e = 32, 40

    def _ramp(idx: int, s: int, e: int) -> float:
        if idx <= s:
            return 0.0
        if idx >= e:
            return 1.0
        return ease_in_out_cubic((idx - s) / float(e - s))

    lp = _ramp(frame_idx, l_s, l_e)
    bp = _ramp(frame_idx, b_s, b_e)
    fa = _ramp(frame_idx, f_s, f_e)
    if frame_idx < fade_s:
        cue_a = 1.0
    elif frame_idx < fade_e:
        cue_a = 1.0 - (frame_idx - fade_s) / float(fade_e - fade_s)
    else:
        cue_a = 0.0
    pulse_t = frame_idx / max(1, total_frames - 6)
    return max(0.0, min(1.0, cue_a)), pulse_t, lp, bp, fa


def compose_pano_desktop_frame(
    pano_img: Image.Image,
    ui_img: Image.Image,
    pan: float,
    zoom: float,
    led_glow: float = 0.0,
    screen_wake: float = 1.0,
    cue_alpha: float = 0.0,
    pulse_t: float = 0.0,
    line_p: float = 1.0,
    border_p: float = 1.0,
    fill_a: float = 1.0,
) -> Image.Image:
    """Composite QHD desktop frame along the Wes Anderson lateral pan."""
    bw, bh = pano_img.size
    sx = bw / CITY_PANO_ORIG[0]
    sy = bh / CITY_PANO_ORIG[1]
    sx0_b = CITY_PANO_SCR[0] * sx
    sy0_b = CITY_PANO_SCR[1] * sy
    sx1_b = CITY_PANO_SCR[2] * sx
    sy1_b = CITY_PANO_SCR[3] * sy

    # Level Act-1 -> Act-2 tracking camera window (fixed height and vy0).
    cam_w0 = CITY_PANO_DESK_CAM[0] * sx
    cam_h0 = CITY_PANO_DESK_CAM[1] * sy
    vy0_base = CITY_PANO_DESK_CAM[2] * sy
    act1_x0 = CITY_PANO_DESK_ACT1_X * sx
    act2_x0 = CITY_PANO_DESK_ACT2_X * sx
    pan_x0 = act1_x0 + (act2_x0 - act1_x0) * pan
    base_cx = pan_x0 + cam_w0 / 2.0
    base_cy = vy0_base + cam_h0 / 2.0

    # Act-3 sweet-spot zoom: 60% screen height, 23% top headroom.
    scr_h = sy1_b - sy0_b
    target_h = scr_h / 0.60
    target_w = target_h * (OUT_DESK_W / OUT_DESK_H)
    scr_cx = (sx0_b + sx1_b) / 2.0
    target_cy = sy0_b + 0.270 * target_h

    cur_w = cam_w0 + (target_w - cam_w0) * zoom
    cur_h = cam_h0 + (target_h - cam_h0) * zoom
    cur_cx = base_cx + (scr_cx - base_cx) * zoom
    cur_cy = base_cy + (target_cy - base_cy) * zoom
    vx0, vy0 = cur_cx - cur_w / 2.0, cur_cy - cur_h / 2.0
    vx1, vy1 = cur_cx + cur_w / 2.0, cur_cy + cur_h / 2.0

    crop = (
        pano_img.crop((vx0, vy0, vx1, vy1))
        .resize((OUT_DESK_W, OUT_DESK_H), Image.Resampling.LANCZOS)
        .filter(ImageFilter.UnsharpMask(radius=0.85, percent=42, threshold=2))
        .convert("RGBA")
    )

    dx0 = int(round((sx0_b - vx0) / cur_w * OUT_DESK_W))
    dy0 = int(round((sy0_b - vy0) / cur_h * OUT_DESK_H))
    dx1 = int(round((sx1_b - vx0) / cur_w * OUT_DESK_W))
    dy1 = int(round((sy1_b - vy0) / cur_h * OUT_DESK_H))
    if dx1 > 0 and dx0 < OUT_DESK_W and dy1 > 0 and dy0 < OUT_DESK_H:
        ui_sz = (max(1, dx1 - dx0), max(1, dy1 - dy0))
        ui_scaled = ui_img.resize(ui_sz, Image.Resampling.LANCZOS)
        if screen_wake < 0.999:
            sleep_img = _render_sleeping_screen(ui_sz)
            ui_scaled = Image.blend(
                sleep_img, ui_scaled, ease_in_out_cubic(max(0.0, screen_wake))
            )
        crop.paste(ui_scaled, (dx0, dy0), ui_scaled)

    box_px = (
        (CITY_PANO_BOX[0] * sx - vx0) / cur_w * OUT_DESK_W,
        (CITY_PANO_BOX[1] * sy - vy0) / cur_h * OUT_DESK_H,
        (CITY_PANO_BOX[2] * sx - vx0) / cur_w * OUT_DESK_W,
        (CITY_PANO_BOX[3] * sy - vy0) / cur_h * OUT_DESK_H,
    )
    lx = (CITY_PANO_LED[0] * sx - vx0) / cur_w * OUT_DESK_W
    ly = (CITY_PANO_LED[1] * sy - vy0) / cur_h * OUT_DESK_H

    if led_glow > 0.02 and box_px[2] > -60 and box_px[0] < OUT_DESK_W + 60:
        crop = _apply_box_glow(crop, box_px, (lx, ly), led_glow, is_mobile=False)
    if cue_alpha > 0.02 and pan < 0.05 and zoom < 0.05:
        crop = _apply_device_cue(
            crop,
            box_px,
            (lx, ly),
            (dx0, dy0, dx1, dy1),
            cue_alpha,
            pulse_t,
            is_mobile=False,
            line_p=line_p,
            border_p=border_p,
            fill_a=fill_a,
        )

    return crop.convert("RGB")


def compose_pano_mobile_wide(
    pano_img: Image.Image,
    desk_idle_ui: Image.Image,
    pan: float,
    zoom: float,
    led_glow: float = 0.0,
    screen_wake: float = 1.0,
    cue_alpha: float = 0.0,
    pulse_t: float = 0.0,
    line_p: float = 1.0,
    border_p: float = 1.0,
    fill_a: float = 1.0,
) -> Image.Image:
    """Composite 540x960 portrait mobile frame along the lateral pan."""
    bw, bh = pano_img.size
    sx = bw / CITY_PANO_ORIG[0]
    sy = bh / CITY_PANO_ORIG[1]
    sx0_b = CITY_PANO_SCR[0] * sx
    sy0_b = CITY_PANO_SCR[1] * sy
    sx1_b = CITY_PANO_SCR[2] * sx
    sy1_b = CITY_PANO_SCR[3] * sy

    cam_w0 = CITY_PANO_MOB_CAM[0] * sx
    cam_h0 = CITY_PANO_MOB_CAM[1] * sy
    vy0_base = CITY_PANO_MOB_CAM[2] * sy
    act1_x0 = CITY_PANO_MOB_ACT1_X * sx
    act2_x0 = CITY_PANO_MOB_ACT2_X * sx
    pan_x0 = act1_x0 + (act2_x0 - act1_x0) * pan
    base_cx = pan_x0 + cam_w0 / 2.0
    base_cy = vy0_base + cam_h0 / 2.0

    target_w = (sx1_b - sx0_b) + 28.0 * sx
    target_h = target_w * (MOB_H / MOB_W)
    scr_cx = (sx0_b + sx1_b) / 2.0
    scr_cy = (sy0_b + sy1_b) / 2.0

    cur_w = cam_w0 + (target_w - cam_w0) * zoom
    cur_h = cam_h0 + (target_h - cam_h0) * zoom
    cur_cx = base_cx + (scr_cx - base_cx) * zoom
    cur_cy = base_cy + (scr_cy - base_cy) * zoom
    vx0, vy0 = cur_cx - cur_w / 2.0, cur_cy - cur_h / 2.0
    vx1, vy1 = cur_cx + cur_w / 2.0, cur_cy + cur_h / 2.0

    crop = (
        pano_img.crop((vx0, vy0, vx1, vy1))
        .resize((MOB_W, MOB_H), Image.Resampling.LANCZOS)
        .convert("RGBA")
    )

    dx0 = int(round((sx0_b - vx0) / cur_w * MOB_W))
    dy0 = int(round((sy0_b - vy0) / cur_h * MOB_H))
    dx1 = int(round((sx1_b - vx0) / cur_w * MOB_W))
    dy1 = int(round((sy1_b - vy0) / cur_h * MOB_H))
    if dx1 > 0 and dx0 < MOB_W and dy1 > 0 and dy0 < MOB_H:
        ui_sz = (max(1, dx1 - dx0), max(1, dy1 - dy0))
        ui_scaled = desk_idle_ui.resize(ui_sz, Image.Resampling.LANCZOS)
        if screen_wake < 0.999:
            sleep_img = _render_sleeping_screen(ui_sz)
            ui_scaled = Image.blend(
                sleep_img, ui_scaled, ease_in_out_cubic(max(0.0, screen_wake))
            )
        crop.paste(ui_scaled, (dx0, dy0), ui_scaled)

    box_px = (
        (CITY_PANO_BOX[0] * sx - vx0) / cur_w * MOB_W,
        (CITY_PANO_BOX[1] * sy - vy0) / cur_h * MOB_H,
        (CITY_PANO_BOX[2] * sx - vx0) / cur_w * MOB_W,
        (CITY_PANO_BOX[3] * sy - vy0) / cur_h * MOB_H,
    )
    lx = (CITY_PANO_LED[0] * sx - vx0) / cur_w * MOB_W
    ly = (CITY_PANO_LED[1] * sy - vy0) / cur_h * MOB_H

    if led_glow > 0.02 and box_px[2] > -40 and box_px[0] < MOB_W + 40:
        crop = _apply_box_glow(crop, box_px, (lx, ly), led_glow, is_mobile=True)
    if cue_alpha > 0.02 and pan < 0.05 and zoom < 0.05:
        crop = _apply_device_cue(
            crop,
            box_px,
            (lx, ly),
            (dx0, dy0, dx1, dy1),
            cue_alpha,
            pulse_t,
            is_mobile=True,
            line_p=line_p,
            border_p=border_p,
            fill_a=fill_a,
        )

    return crop.convert("RGB")


def build_desktop_video() -> None:
    """Encode 2560x1440 QHD desktop MP4 opener and Frame-0 WebP poster."""
    hw_cfg = TWO_SHOT_SCENES.get("city-office")
    if hw_cfg and (ASSETS_DIR / hw_cfg["hw_base"]).is_file():
        _build_two_shot_city_videos(hw_cfg, desktop_only=True)
        return
    pano_path = ASSETS_DIR / CITY_PANO_NAME
    if pano_path.is_file():
        _build_pano_desktop_video(pano_path)
        return
    office_img = Image.open(ASSETS_DIR / DESK_BASE_NAME).convert("RGB")
    fonts = load_desktop_fonts()
    idle_ui = render_desktop_ui(fonts, typed_chars=0, submitted=False)

    out_mp4 = IMG_DIR / "hero-office-desktop.mp4"
    poster_path = IMG_DIR / "hero-office-poster-desktop.webp"
    proc = _open_ffmpeg_writer(out_mp4, OUT_DESK_W, OUT_DESK_H, crf=20)

    # Save Frame-0 poster (clean hardware-first opening) + stage PNGs.
    frame0 = compose_desktop_frame(
        office_img,
        idle_ui,
        zoom=0.0,
        led_glow=0.68,
        screen_wake=0.0,
        cue_alpha=1.0,
        pulse_t=0.12,
        line_p=0.0,
        border_p=0.0,
        fill_a=0.0,
    )
    frame0.save(poster_path, format="WEBP", quality=85, method=6)
    frame0.save(SCRATCH_DIR / "city_desk_wide.png")
    compose_desktop_frame(
        office_img, idle_ui, 0.0, 0.85, 0.0, 1.0, 0.28, 0.65, 0.0, 0.0
    ).save(SCRATCH_DIR / "city_desk_draw_mid.png")
    compose_desktop_frame(
        office_img, idle_ui, 0.0, 0.90, 0.0, 1.0, 0.45, 1.0, 0.55, 0.55
    ).save(SCRATCH_DIR / "city_desk_border_mid.png")
    compose_desktop_frame(
        office_img, idle_ui, 0.0, 1.0, 0.0, 1.0, 0.60, 1.0, 1.0, 1.0
    ).save(SCRATCH_DIR / "city_desk_cue_full.png")

    # 1. Establishing wide shot: sleeping screen -> progressive Mini-PC cue.
    for i in range(54):
        glow = _opening_glow(i, 54)
        wake, cue_a, pulse_t, lp, bp, fa = _opening_wake_and_cue(i, 54)
        _write_frames(
            proc,
            compose_desktop_frame(
                office_img,
                idle_ui,
                zoom=0.0,
                led_glow=glow,
                screen_wake=wake,
                cue_alpha=cue_a,
                pulse_t=pulse_t,
                line_p=lp,
                border_p=bp,
                fill_a=fa,
            ),
            1,
        )

    # 2. Smooth 1.5s camera zoom into the monitor (glow fades cleanly).
    for i in range(1, 37):
        z = ease_in_out_cubic(i / 36.0)
        _write_frames(
            proc,
            compose_desktop_frame(office_img, idle_ui, zoom=z, led_glow=0.62),
            1,
        )

    # 3. Cursor blink pause before typing.
    for cursor in (True, False, True):
        ui = render_desktop_ui(fonts, typed_chars=0, cursor_on=cursor)
        _write_frames(
            proc, compose_desktop_frame(office_img, ui, zoom=1.0), 4
        )

    # 4. Type query cleanly (2 chars per 2 frames -> crisp cadence).
    ui = idle_ui
    idx = 0
    while idx < len(QUERY_TEXT):
        idx = min(len(QUERY_TEXT), idx + 2)
        ui = render_desktop_ui(fonts, typed_chars=idx, cursor_on=True)
        _write_frames(
            proc, compose_desktop_frame(office_img, ui, zoom=1.0), 1
        )
    _write_frames(proc, compose_desktop_frame(office_img, ui, zoom=1.0), 8)

    # 5. Submitted search pulse (~0.9s).
    for step in range(6):
        ui = render_desktop_ui(
            fonts, submitted=True, thinking_step=step, rows_shown=0
        )
        _write_frames(
            proc, compose_desktop_frame(office_img, ui, zoom=1.0), 4
        )

    # 6. Multi-currency rows + GBP total reveal.
    for rows in range(1, len(REVENUE_ROWS) + 1):
        ui = render_desktop_ui(
            fonts, submitted=True, rows_shown=rows, show_total=False
        )
        _write_frames(
            proc, compose_desktop_frame(office_img, ui, zoom=1.0), 6
        )

    ui_tot = render_desktop_ui(
        fonts, submitted=True, rows_shown=len(REVENUE_ROWS), show_total=True
    )
    _write_frames(
        proc, compose_desktop_frame(office_img, ui_tot, zoom=1.0), 10
    )

    # 7. Fade in follow-up chips and stop cleanly zoomed in (no pull-back).
    ui_fu = ui_tot
    for a in (0.25, 0.55, 0.82, 1.0):
        ui_fu = render_desktop_ui(
            fonts,
            submitted=True,
            rows_shown=len(REVENUE_ROWS),
            show_total=True,
            followups_alpha=a,
        )
        hold = 18 if a == 1.0 else 2
        _write_frames(
            proc, compose_desktop_frame(office_img, ui_fu, zoom=1.0), hold
        )

    compose_desktop_frame(office_img, ui_fu, zoom=1.0).save(
        SCRATCH_DIR / "city_desk_final.png"
    )

    _finish_ffmpeg(proc, "desktop")
    print(
        f"Desktop MP4: {out_mp4.stat().st_size / 1024:.1f} KB | "
        f"Poster: {poster_path.stat().st_size / 1024:.1f} KB"
    )


def build_mobile_video() -> None:
    """Encode 540x960 portrait mobile MP4 opener and Frame-0 WebP poster."""
    hw_cfg = TWO_SHOT_SCENES.get("city-office")
    if hw_cfg and (ASSETS_DIR / hw_cfg["hw_base"]).is_file():
        _build_two_shot_city_videos(hw_cfg, mobile_only=True)
        return
    pano_path = ASSETS_DIR / CITY_PANO_NAME
    if pano_path.is_file():
        _build_pano_mobile_video(pano_path)
        return
    office_img = Image.open(ASSETS_DIR / MOB_BASE_NAME).convert("RGB")
    desk_fonts = load_desktop_fonts()
    mob_fonts = load_mobile_fonts()
    desk_idle = render_desktop_ui(desk_fonts, typed_chars=0, submitted=False)
    mob_idle = render_mobile_ui(mob_fonts, typed_chars=0, submitted=False)
    mob_idle_rgb = mob_idle.convert("RGB")

    out_mp4 = IMG_DIR / "hero-office-mobile.mp4"
    poster_path = IMG_DIR / "hero-office-poster-mobile.webp"
    proc = _open_ffmpeg_writer(out_mp4, MOB_W, MOB_H)

    frame0 = compose_mobile_wide(
        office_img,
        desk_idle,
        zoom=0.0,
        led_glow=0.68,
        screen_wake=0.0,
        cue_alpha=1.0,
        pulse_t=0.12,
        line_p=0.0,
        border_p=0.0,
        fill_a=0.0,
    )
    frame0.save(poster_path, format="WEBP", quality=86, method=6)
    frame0.save(SCRATCH_DIR / "city_mob_wide.png")
    compose_mobile_wide(
        office_img, desk_idle, 0.0, 1.0, 0.0, 1.0, 0.55, 1.0, 1.0, 1.0
    ).save(SCRATCH_DIR / "city_mob_cue_full.png")

    # 1. Establishing portrait shot: sleeping screen -> progressive cue.
    for i in range(48):
        glow = _opening_glow(i, 48)
        wake, cue_a, pulse_t, lp, bp, fa = _opening_wake_and_cue(i, 48)
        _write_frames(
            proc,
            compose_mobile_wide(
                office_img,
                desk_idle,
                zoom=0.0,
                led_glow=glow,
                screen_wake=wake,
                cue_alpha=cue_a,
                pulse_t=pulse_t,
                line_p=lp,
                border_p=bp,
                fill_a=fa,
            ),
            1,
        )

    # 2. Smooth 1.4s zoom into monitor morphing to portrait mobile UI.
    for i in range(1, 35):
        t = i / 34.0
        z = ease_in_out_cubic(t)
        base = compose_mobile_wide(office_img, desk_idle, zoom=z, led_glow=0.62)
        if t > 0.45:
            blend = min(1.0, (t - 0.45) / 0.5)
            base = Image.blend(base, mob_idle_rgb, ease_in_out_cubic(blend))
        _write_frames(proc, base, 1)

    # 3. Blinking cursor + typing query onto 2 wrapped lines.
    for cursor in (True, False, True):
        ui = render_mobile_ui(mob_fonts, typed_chars=0, cursor_on=cursor)
        _write_frames(proc, ui, 4)

    ui = mob_idle
    idx = 0
    while idx < len(QUERY_TEXT):
        idx = min(len(QUERY_TEXT), idx + 2)
        ui = render_mobile_ui(mob_fonts, typed_chars=idx, cursor_on=True)
        _write_frames(proc, ui, 1)
    _write_frames(proc, ui, 8)

    # 4. Searching local invoices pulse.
    for step in range(6):
        ui = render_mobile_ui(
            mob_fonts, submitted=True, thinking_step=step, rows_shown=0
        )
        _write_frames(proc, ui, 4)

    # 5. Reveal stacked currency cards + GBP total banner.
    for rows in range(1, len(REVENUE_ROWS) + 1):
        ui = render_mobile_ui(
            mob_fonts, submitted=True, rows_shown=rows, show_total=False
        )
        _write_frames(proc, ui, 6)

    ui_tot = render_mobile_ui(
        mob_fonts, submitted=True, rows_shown=len(REVENUE_ROWS), show_total=True
    )
    _write_frames(proc, ui_tot, 10)

    # 6. Fade in follow-up chips and stop cleanly zoomed in (no pull-back).
    ui_fu = ui_tot
    for a in (0.25, 0.55, 0.82, 1.0):
        ui_fu = render_mobile_ui(
            mob_fonts,
            submitted=True,
            rows_shown=len(REVENUE_ROWS),
            show_total=True,
            followups_alpha=a,
        )
        hold = 18 if a == 1.0 else 2
        _write_frames(proc, ui_fu, hold)

    ui_fu.convert("RGB").save(SCRATCH_DIR / "city_mob_final.png")
    _finish_ffmpeg(proc, "mobile")
    print(
        f"Mobile MP4: {out_mp4.stat().st_size / 1024:.1f} KB | "
        f"Poster: {poster_path.stat().st_size / 1024:.1f} KB"
    )


def _build_pano_desktop_video(pano_path: Path) -> None:
    """Encode city-office Wes Anderson lateral-pan QHD desktop MP4."""
    pano_img = Image.open(pano_path).convert("RGB")
    fonts = load_desktop_fonts()
    idle_ui = render_desktop_ui(fonts, typed_chars=0, submitted=False)

    out_mp4 = IMG_DIR / "hero-office-desktop.mp4"
    poster_path = IMG_DIR / "hero-office-poster-desktop.webp"
    proc = _open_ffmpeg_writer(out_mp4, OUT_DESK_W, OUT_DESK_H, crf=20)

    # Frame-0 poster: lone brushed-silver Mini-PC dead-centre.
    frame0 = compose_pano_desktop_frame(
        pano_img, idle_ui, 0.0, 0.0, 0.68, 0.0, 1.0, 0.12, 0.0, 0.0, 0.0
    )
    frame0.save(poster_path, format="WEBP", quality=85, method=6)
    frame0.save(SCRATCH_DIR / "city_pano_desk_0.png")
    compose_pano_desktop_frame(
        pano_img, idle_ui, 0.0, 0.0, 1.0, 0.0, 1.0, 0.55, 1.0, 1.0, 1.0
    ).save(SCRATCH_DIR / "city_pano_desk_cue.png")
    compose_pano_desktop_frame(
        pano_img, idle_ui, 0.5, 0.0, 0.0, 0.0, 0.0
    ).save(SCRATCH_DIR / "city_pano_desk_pan_mid.png")
    compose_pano_desktop_frame(
        pano_img, idle_ui, 1.0, 0.0, 0.0, 1.0, 0.0
    ).save(SCRATCH_DIR / "city_pano_desk_act2.png")

    # 1. Act 1 (44 frames): lone Mini-PC + progressive LOCAL AI pill.
    for i in range(44):
        glow = _opening_glow(i, 44)
        cue_a, pulse_t, lp, bp, fa = _opening_pano_cue(i, 44)
        _write_frames(
            proc,
            compose_pano_desktop_frame(
                pano_img, idle_ui, 0.0, 0.0, glow, 0.0, cue_a, pulse_t,
                lp, bp, fa,
            ),
            1,
        )

    # 2. Act 2 (20 frames): dead-level Wes Anderson lateral tracking pan.
    for i in range(1, 21):
        p = ease_in_out_quint(i / 20.0)
        wake = max(0.0, (i - 14) / 12.0)
        _write_frames(
            proc,
            compose_pano_desktop_frame(pano_img, idle_ui, p, 0.0, 0.0, wake),
            1,
        )
    # Symmetrical lock & screen finish waking (6 frames).
    for i in range(1, 7):
        wake = (6 + i) / 12.0
        _write_frames(
            proc,
            compose_pano_desktop_frame(pano_img, idle_ui, 1.0, 0.0, 0.0, wake),
            1,
        )

    # 3. Act 3 (32 frames): smooth zoom into 60% sweet-spot monitor frame.
    for i in range(1, 33):
        z = ease_in_out_cubic(i / 32.0)
        _write_frames(
            proc,
            compose_pano_desktop_frame(pano_img, idle_ui, 1.0, z, 0.0, 1.0),
            1,
        )

    # 4. Cursor blink, query typing, thinking pulse, answer & hold.
    for cursor in (True, False, True):
        ui = render_desktop_ui(fonts, typed_chars=0, cursor_on=cursor)
        _write_frames(
            proc,
            compose_pano_desktop_frame(pano_img, ui, 1.0, 1.0, 0.0, 1.0),
            4,
        )

    ui = idle_ui
    idx = 0
    while idx < len(QUERY_TEXT):
        idx = min(len(QUERY_TEXT), idx + 2)
        ui = render_desktop_ui(fonts, typed_chars=idx, cursor_on=True)
        _write_frames(
            proc,
            compose_pano_desktop_frame(pano_img, ui, 1.0, 1.0, 0.0, 1.0),
            1,
        )
    _write_frames(
        proc, compose_pano_desktop_frame(pano_img, ui, 1.0, 1.0, 0.0, 1.0), 8
    )

    for step in range(6):
        ui = render_desktop_ui(
            fonts, submitted=True, thinking_step=step, rows_shown=0
        )
        _write_frames(
            proc,
            compose_pano_desktop_frame(pano_img, ui, 1.0, 1.0, 0.0, 1.0),
            4,
        )

    for rows in range(1, len(REVENUE_ROWS) + 1):
        ui = render_desktop_ui(
            fonts, submitted=True, rows_shown=rows, show_total=False
        )
        _write_frames(
            proc,
            compose_pano_desktop_frame(pano_img, ui, 1.0, 1.0, 0.0, 1.0),
            6,
        )

    ui_tot = render_desktop_ui(
        fonts, submitted=True, rows_shown=len(REVENUE_ROWS), show_total=True
    )
    _write_frames(
        proc,
        compose_pano_desktop_frame(pano_img, ui_tot, 1.0, 1.0, 0.0, 1.0),
        10,
    )

    ui_fu = ui_tot
    for a in (0.25, 0.55, 0.82, 1.0):
        ui_fu = render_desktop_ui(
            fonts,
            submitted=True,
            rows_shown=len(REVENUE_ROWS),
            show_total=True,
            followups_alpha=a,
        )
        hold = 18 if a == 1.0 else 2
        _write_frames(
            proc,
            compose_pano_desktop_frame(pano_img, ui_fu, 1.0, 1.0, 0.0, 1.0),
            hold,
        )

    compose_pano_desktop_frame(pano_img, ui_fu, 1.0, 1.0, 0.0, 1.0).save(
        SCRATCH_DIR / "city_pano_desk_final.png"
    )
    _finish_ffmpeg(proc, "desktop-pano")
    print(
        f"Desktop Pano MP4: {out_mp4.stat().st_size / 1024:.1f} KB | "
        f"Poster: {poster_path.stat().st_size / 1024:.1f} KB"
    )


def _build_pano_mobile_video(pano_path: Path) -> None:
    """Encode city-office Wes Anderson lateral-pan portrait mobile MP4."""
    pano_img = Image.open(pano_path).convert("RGB")
    desk_fonts = load_desktop_fonts()
    mob_fonts = load_mobile_fonts()
    desk_idle = render_desktop_ui(desk_fonts, typed_chars=0, submitted=False)
    mob_idle = render_mobile_ui(mob_fonts, typed_chars=0, submitted=False)
    mob_idle_rgb = mob_idle.convert("RGB")

    out_mp4 = IMG_DIR / "hero-office-mobile.mp4"
    poster_path = IMG_DIR / "hero-office-poster-mobile.webp"
    proc = _open_ffmpeg_writer(out_mp4, MOB_W, MOB_H)

    frame0 = compose_pano_mobile_wide(
        pano_img, desk_idle, 0.0, 0.0, 0.68, 0.0, 1.0, 0.12, 0.0, 0.0, 0.0
    )
    frame0.save(poster_path, format="WEBP", quality=86, method=6)
    frame0.save(SCRATCH_DIR / "city_pano_mob_0.png")
    compose_pano_mobile_wide(
        pano_img, desk_idle, 0.0, 0.0, 1.0, 0.0, 1.0, 0.55, 1.0, 1.0, 1.0
    ).save(SCRATCH_DIR / "city_pano_mob_cue.png")
    compose_pano_mobile_wide(
        pano_img, desk_idle, 0.5, 0.0, 0.0, 0.0, 0.0
    ).save(SCRATCH_DIR / "city_pano_mob_pan_mid.png")
    compose_pano_mobile_wide(
        pano_img, desk_idle, 1.0, 0.0, 0.0, 1.0, 0.0
    ).save(SCRATCH_DIR / "city_pano_mob_act2.png")

    # 1. Act 1 (42 frames): lone Mini-PC + progressive LOCAL AI pill.
    for i in range(42):
        glow = _opening_glow(i, 42)
        cue_a, pulse_t, lp, bp, fa = _opening_pano_cue(i, 42)
        _write_frames(
            proc,
            compose_pano_mobile_wide(
                pano_img, desk_idle, 0.0, 0.0, glow, 0.0, cue_a, pulse_t,
                lp, bp, fa,
            ),
            1,
        )

    # 2. Act 2 (20 frames): dead-level Wes Anderson lateral pan.
    for i in range(1, 21):
        p = ease_in_out_quint(i / 20.0)
        wake = max(0.0, (i - 14) / 12.0)
        _write_frames(
            proc,
            compose_pano_mobile_wide(pano_img, desk_idle, p, 0.0, 0.0, wake),
            1,
        )
    for i in range(1, 7):
        wake = (6 + i) / 12.0
        _write_frames(
            proc,
            compose_pano_mobile_wide(pano_img, desk_idle, 1.0, 0.0, 0.0, wake),
            1,
        )

    # 3. Act 3 (30 frames): zoom into monitor morphing to mobile UI.
    for i in range(1, 31):
        t = i / 30.0
        z = ease_in_out_cubic(t)
        base = compose_pano_mobile_wide(
            pano_img, desk_idle, 1.0, z, 0.0, 1.0
        )
        if t > 0.45:
            blend = min(1.0, (t - 0.45) / 0.5)
            base = Image.blend(base, mob_idle_rgb, ease_in_out_cubic(blend))
        _write_frames(proc, base, 1)

    # 4. Cursor blink, typing, thinking pulse, answer & hold.
    for cursor in (True, False, True):
        ui = render_mobile_ui(mob_fonts, typed_chars=0, cursor_on=cursor)
        _write_frames(proc, ui, 4)

    ui = mob_idle
    idx = 0
    while idx < len(QUERY_TEXT):
        idx = min(len(QUERY_TEXT), idx + 2)
        ui = render_mobile_ui(mob_fonts, typed_chars=idx, cursor_on=True)
        _write_frames(proc, ui, 1)
    _write_frames(proc, ui, 8)

    for step in range(6):
        ui = render_mobile_ui(
            mob_fonts, submitted=True, thinking_step=step, rows_shown=0
        )
        _write_frames(proc, ui, 4)

    for rows in range(1, len(REVENUE_ROWS) + 1):
        ui = render_mobile_ui(
            mob_fonts, submitted=True, rows_shown=rows, show_total=False
        )
        _write_frames(proc, ui, 6)

    ui_tot = render_mobile_ui(
        mob_fonts, submitted=True, rows_shown=len(REVENUE_ROWS), show_total=True
    )
    _write_frames(proc, ui_tot, 10)

    ui_fu = ui_tot
    for a in (0.25, 0.55, 0.82, 1.0):
        ui_fu = render_mobile_ui(
            mob_fonts,
            submitted=True,
            rows_shown=len(REVENUE_ROWS),
            show_total=True,
            followups_alpha=a,
        )
        hold = 18 if a == 1.0 else 2
        _write_frames(proc, ui_fu, hold)

    ui_fu.convert("RGB").save(SCRATCH_DIR / "city_pano_mob_final.png")
    _finish_ffmpeg(proc, "mobile-pano")
    print(
        f"Mobile Pano MP4: {out_mp4.stat().st_size / 1024:.1f} KB | "
        f"Poster: {poster_path.stat().st_size / 1024:.1f} KB"
    )


def _horizontal_motion_blur(img: Image.Image, radius: int) -> Image.Image:
    """Apply fast 1D horizontal box motion blur via NumPy cumulative sum."""
    r = max(0, int(radius))
    if r <= 1:
        return img
    arr = np.asarray(img.convert("RGB"), dtype=np.float32)
    h, w, _ = arr.shape
    pad = np.pad(arr, ((0, 0), (r, r), (0, 0)), mode="edge")
    cs = np.cumsum(pad, axis=1, dtype=np.float32)
    k = 2 * r + 1
    out = np.empty_like(arr)
    out[:, 0, :] = cs[:, k - 1, :] / k
    out[:, 1:, :] = (cs[:, k:, :] - cs[:, :-k, :]) / k
    return Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8))


def _whip_pan_frame(
    img_a: Image.Image, img_b: Image.Image, t: float, max_blur: int = 120
) -> Image.Image:
    """Render one frame of a directional whip-pan cut between two plates."""
    w, h = img_a.size
    e = ease_in_out_cubic(max(0.0, min(1.0, t)))
    # Blur bell peaks sharply mid-swipe (t=0.5) for seamless match cut.
    bell = math.sin(math.pi * max(0.0, min(1.0, t))) ** 1.35
    rad = int(round(max_blur * bell))
    shift = int(round(w * 0.24 * bell))

    # Cross-fade cleanly inside peak blur window (t in 0.30..0.70).
    if t < 0.30:
        blend_w = 0.0
    elif t > 0.70:
        blend_w = 1.0
    else:
        blend_w = (t - 0.30) / 0.40

    def _slide(im: Image.Image, dx: int) -> Image.Image:
        if dx == 0:
            return im
        arr = np.asarray(im.convert("RGB"))
        if dx > 0:
            pad = np.pad(arr, ((0, 0), (dx, 0), (0, 0)), mode="edge")[:, :w, :]
        else:
            d = -dx
            pad = np.pad(arr, ((0, 0), (0, d), (0, 0)), mode="edge")[:, d:, :]
        return Image.fromarray(pad)

    if blend_w <= 0.0:
        frame = _slide(img_a, -int(round(shift * e)))
    elif blend_w >= 1.0:
        frame = _slide(img_b, int(round(shift * (1.0 - e))))
    else:
        sa = _slide(img_a, -int(round(shift * 0.5)))
        sb = _slide(img_b, int(round(shift * 0.5)))
        frame = Image.blend(sa, sb, ease_in_out_cubic(blend_w))
    return _horizontal_motion_blur(frame, rad)


def _whip_pan_continuous(
    img_a: Image.Image,
    img_b: Image.Image,
    frame_index: int,
    steps: int = 8,
) -> Image.Image:
    """Render one frame of a continuous directional rail whip-pan.

    Purpose: legacy `_whip_pan_frame` froze both plates at fixed
    offsets (`-shift*0.5` and `+shift*0.5`) during its blend window
    and only crossfaded them while blur popped on/off — a stop-flash
    rather than camera motion. This helper slides `img_a` smoothly
    off to the left and `img_b` smoothly in from the right on one
    continuous rail with `smootherstep` easing (`u(0)=0`,
    `u(steps)=1` exactly so the final whip frame IS `img_b`), and
    horizontal motion blur scaled to that frame's travel so
    velocity reads as one smooth camera swipe. Parameters:
    `img_a` outgoing RGB frame, `img_b` incoming RGB frame,
    `frame_index` 1-based whip frame index (1..`steps`), `steps`
    total whip frames. Returns RGB `Image.Image`.
    Side effects: none.
    """
    w, h = img_a.size
    u_prev = smootherstep(max(0.0, (frame_index - 1) / float(steps)))
    u = smootherstep(min(1.0, frame_index / float(steps)))
    # Seamless 2w rail: img_a occupies [0, w), img_b occupies [w, 2w),
    # viewport starts at rail x = u*w (so u=0 -> viewport [0, w) is
    # exactly img_a and u=1 -> viewport [w, 2w) is exactly img_b).
    speed_px = (u - u_prev) * w

    # Seamless 2w rail (img_a occupies [0, w), img_b occupies [w, 2w)),
    # viewport origin at rail coordinate `u * w` in [0, w):
    # rail coordinate of output column x is `u*w + x`, which is exact
    # because `bx - ax = w`. Linear interpolation on float column
    # indices keeps sub-pixel motion continuous with zero seam offset.
    arr_a = np.asarray(img_a.convert("RGB"), dtype=np.float32)
    arr_b = np.asarray(img_b.convert("RGB"), dtype=np.float32)
    rail = np.concatenate([arr_a, arr_b], axis=1)
    rail_x = np.arange(w, dtype=np.float32) + u * w
    x0 = np.clip(np.floor(rail_x).astype(np.int32), 0, 2 * w - 2)
    frac = (rail_x - x0)[None, :, None]
    out_arr = rail[:, x0, :] * (1.0 - frac) + rail[:, x0 + 1, :] * frac

    frame = Image.fromarray(np.clip(out_arr + 0.5, 0, 255).astype(np.uint8))
    # Motion blur kernel radius ~ shutter angle (0.5 * travel per frame):
    rad = int(round(speed_px * 0.45))
    return _horizontal_motion_blur(frame, rad)


def _make_blurred_room_backdrop(
    mob_room: Image.Image, blur_r: float = 4.5, scrim_a: int = 86
) -> Image.Image:
    """Create softly blurred, dimmed full-height room backdrop for mobile."""
    bg = (
        mob_room.convert("RGB")
        .resize((MOB_W, MOB_H), Image.Resampling.LANCZOS)
        .filter(ImageFilter.GaussianBlur(radius=blur_r))
        .convert("RGBA")
    )
    scrim = Image.new("RGBA", (MOB_W, MOB_H), (14, 15, 18, scrim_a))
    return Image.alpha_composite(bg, scrim)


def _build_two_shot_city_videos(
    hw_cfg: dict,
    desktop_only: bool = False,
    mobile_only: bool = False,
) -> None:
    """Encode city-office Two-Shot Architectural Cinema MP4s + posters."""
    desk_fonts = load_desktop_fonts()
    mob_fonts = load_mobile_fonts()
    label = hw_cfg.get("hw_label", "LOCAL AI")
    hw_img = Image.open(ASSETS_DIR / hw_cfg["hw_base"]).convert("RGB")
    mob_hw_name = hw_cfg.get("mob_hw_base")
    mob_hw_img = (
        Image.open(ASSETS_DIR / mob_hw_name).convert("RGB")
        if mob_hw_name and (ASSETS_DIR / mob_hw_name).is_file()
        else None
    )
    desk_img = Image.open(ASSETS_DIR / DESK_BASE_NAME).convert("RGB")
    mob_img = Image.open(ASSETS_DIR / MOB_BASE_NAME).convert("RGB")
    desk_idle = render_desktop_ui(desk_fonts, typed_chars=0, submitted=False)
    # Pre-resize static plates once instead of repeating 16MP LANCZOS passes.
    hw_breath = float(hw_cfg.get("act1_breath", 0.0))
    mob_breath = float(hw_cfg.get("mob_act1_breath", 0.0))
    hw_desk_static = (
        hw_img.resize(
            (OUT_DESK_W, OUT_DESK_H), Image.Resampling.LANCZOS
        ).convert("RGBA")
        if hw_breath == 0.0
        else None
    )
    # The static cache exists only when the mobile push-in
    # is disabled; with breath above zero every Act 1 frame
    # crops differently and must be rendered per frame.
    mob_hw_static = (
        mob_hw_img.resize((MOB_W, MOB_H), Image.Resampling.LANCZOS).convert(
            "RGBA"
        )
        if mob_hw_img is not None and mob_breath == 0.0
        else None
    )
    room_desk_cache = {}
    room_mob_cache = {}

    def _cue_curve(i: int, total: int):
        # Unified 84-frame Act-1 cue cadence across desktop and mobile.
        l_s, l_e = (6, 15)
        b_s, b_e = (15, 23)
        f_s, f_e = (16, 24)
        fade_s, fade_e = (72, 82)
        pulse_div = 38.0

        def _r(idx: int, s: int, e: int) -> float:
            if idx <= s:
                return 0.0
            if idx >= e:
                return 1.0
            return ease_in_out_cubic((idx - s) / float(e - s))

        if i < fade_s:
            cue_a = 1.0
        elif i < fade_e:
            cue_a = 1.0 - smoothstep((i - fade_s) / float(fade_e - fade_s))
        else:
            cue_a = 0.0
        return (
            cue_a,
            (i / pulse_div) % 1.0,
            _r(i, l_s, l_e),
            _r(i, b_s, b_e),
            _r(i, f_s, f_e),
        )

    def comp_hw_desk(
        zoom: float,
        led_glow: float,
        cue_alpha: float = 0.0,
        pulse_t: float = 0.0,
        line_p: float = 1.0,
        border_p: float = 1.0,
        fill_a: float = 1.0,
    ) -> Image.Image:
        bw, bh = hw_img.size
        ow, oh = hw_cfg["orig_hw_size"]
        sx, sy = bw / ow, bh / oh
        if hw_desk_static is not None:
            cw, ch = float(bw), float(bh)
            vx0, vy0 = 0.0, 0.0
            crop = hw_desk_static.copy()
        else:
            scale = 1.0 - hw_breath * zoom
            hb0 = hw_cfg["hw_box"]
            vx0, vy0, cw, ch = _act1_crop(
                bw, bh,
                (hb0[0] + hb0[2]) / (2.0 * ow),
                (hb0[1] + hb0[3]) / (2.0 * oh),
                scale,
            )
            crop = (
                hw_img.crop((vx0, vy0, vx0 + cw, vy0 + ch))
                .resize((OUT_DESK_W, OUT_DESK_H), Image.Resampling.LANCZOS)
                .convert("RGBA")
            )
        hb = hw_cfg["hw_box"]
        box_px = (
            (hb[0] * sx - vx0) / cw * OUT_DESK_W,
            (hb[1] * sy - vy0) / ch * OUT_DESK_H,
            (hb[2] * sx - vx0) / cw * OUT_DESK_W,
            (hb[3] * sy - vy0) / ch * OUT_DESK_H,
        )
        lx = (hw_cfg["hw_led"][0] * sx - vx0) / cw * OUT_DESK_W
        ly = (hw_cfg["hw_led"][1] * sy - vy0) / ch * OUT_DESK_H
        if led_glow > 0.02:
            crop = _apply_box_glow(crop, box_px, (lx, ly), led_glow, False)
        if cue_alpha > 0.02:
            crop = _apply_device_cue(
                crop,
                box_px,
                (lx, ly),
                (OUT_DESK_W + 200, 0, OUT_DESK_W + 400, 100),
                cue_alpha,
                pulse_t,
                is_mobile=False,
                line_p=line_p,
                border_p=border_p,
                fill_a=fill_a,
                label=label,
                scrim_alpha=int(hw_cfg.get("cue_scrim", 86)),
                bg_blur=float(hw_cfg.get("cue_blur", 0.0)),
                tone=str(hw_cfg.get("cue_tone", "light")),
                static_bg_key=(
                    "city_hw_desk" if hw_desk_static is not None else None
                ),
            )
        return crop.convert("RGB")

    def _build_room_desk_base(zoom: float, sharpen: bool):
        bw, bh = desk_img.size
        sx, sy = bw / ORIG_DESK_W, bh / ORIG_DESK_H
        sx0_b, sy0_b = DESK_SCR[0] * sx, DESK_SCR[1] * sy
        sx1_b, sy1_b = DESK_SCR[2] * sx, DESK_SCR[3] * sy
        scr_h = sy1_b - sy0_b
        target_h = scr_h / 0.60
        target_w = target_h * (OUT_DESK_W / OUT_DESK_H)
        scr_cx = (sx0_b + sx1_b) / 2.0
        target_cy = sy0_b + 0.270 * target_h
        cur_w = bw + (target_w - bw) * zoom
        cur_h = bh + (target_h - bh) * zoom
        cur_cx = (bw / 2.0) + (scr_cx - bw / 2.0) * zoom
        cur_cy = (bh / 2.0) + (target_cy - bh / 2.0) * zoom
        vx0, vy0 = cur_cx - cur_w / 2.0, cur_cy - cur_h / 2.0
        crop = desk_img.crop((vx0, vy0, vx0 + cur_w, vy0 + cur_h)).resize(
            (OUT_DESK_W, OUT_DESK_H), Image.Resampling.LANCZOS
        )
        if sharpen:
            crop = crop.filter(
                ImageFilter.UnsharpMask(radius=0.85, percent=42, threshold=2)
            )
        dx0 = int(round((sx0_b - vx0) / cur_w * OUT_DESK_W))
        dy0 = int(round((sy0_b - vy0) / cur_h * OUT_DESK_H))
        dx1 = int(round((sx1_b - vx0) / cur_w * OUT_DESK_W))
        dy1 = int(round((sy1_b - vy0) / cur_h * OUT_DESK_H))
        return crop.convert("RGBA"), (sx, sy, vx0, vy0, cur_w, cur_h), (
            dx0,
            dy0,
            dx1,
            dy1,
        )

    def comp_room_desk(
        ui: Image.Image,
        zoom: float,
        screen_wake: float = 1.0,
        sharpen: bool = True,
        box_glow: float = 0.0,
    ) -> Image.Image:
        key = (round(zoom, 6), sharpen)
        if key in room_desk_cache:
            base, geom, scr_box = room_desk_cache[key]
            crop = base.copy()
        else:
            crop, geom, scr_box = _build_room_desk_base(zoom, sharpen)
        sx, sy, vx0, vy0, cur_w, cur_h = geom
        dx0, dy0, dx1, dy1 = scr_box
        # Subtle amber LED hand-off links the right-hand Mini-PC to the wake.
        if box_glow > 0.02:
            box_px = (
                (DESK_BOX[0] * sx - vx0) / cur_w * OUT_DESK_W,
                (DESK_BOX[1] * sy - vy0) / cur_h * OUT_DESK_H,
                (DESK_BOX[2] * sx - vx0) / cur_w * OUT_DESK_W,
                (DESK_BOX[3] * sy - vy0) / cur_h * OUT_DESK_H,
            )
            lx = (DESK_LED[0] * sx - vx0) / cur_w * OUT_DESK_W
            ly = (DESK_LED[1] * sy - vy0) / cur_h * OUT_DESK_H
            crop = _apply_box_glow(crop, box_px, (lx, ly), box_glow, False)
        ui_sz = (max(1, dx1 - dx0), max(1, dy1 - dy0))
        ui_s = ui.resize(ui_sz, Image.Resampling.LANCZOS)
        if screen_wake < 0.999:
            sleep_img = _render_sleeping_screen(ui_sz)
            ui_s = Image.blend(
                sleep_img, ui_s, ease_in_out_cubic(max(0.0, screen_wake))
            )
            _paste_screen_ui(crop, ui_s, (dx0, dy0))
        else:
            _paste_screen_ui(crop, ui_s, (dx0, dy0))
        return crop.convert("RGB")

    # --- Desktop 16:9 ---
    if not mobile_only:
        d_mp4 = IMG_DIR / "hero-office-desktop.mp4"
        d_poster = IMG_DIR / "hero-office-poster-desktop.webp"
        proc = _AsyncFrameWriter(
            _open_ffmpeg_writer(
                d_mp4, OUT_DESK_W, OUT_DESK_H, crf=hw_cfg.get("desk_crf", 21)
            )
        )
        f0 = comp_hw_desk(0.0, 0.68, 1.0, 0.12, 0.0, 0.0, 0.0)
        f0.save(d_poster, format="WEBP", quality=85, method=6)
        f0.save(SCRATCH_DIR / "city_ts_desk_0.png")
        # Pre-warm static glow, bokeh, scrim, and steady text caches.
        comp_hw_desk(0.5, 0.95, 1.0, 0.55, 1.0, 1.0, 1.0).save(
            SCRATCH_DIR / "city_ts_desk_cue.png"
        )
        # Frames 0..83: box-centred Act-1 push-in across 4 CPU cores.
        def _act1_desk_task(i: int) -> Image.Image:
            glow = _opening_glow(i, 84)
            ca, pt, lp, bp, fa = _cue_curve(i, 84)
            push = _act1_push_zoom(
                i, ACT1_PUSH_START_FRAME, ACT1_PUSH_END_FRAME
            )
            return comp_hw_desk(push, glow, ca, pt, lp, bp, fa)

        last_a1 = f0
        with ThreadPoolExecutor(max_workers=4) as pool:
            for last_a1 in pool.map(_act1_desk_task, range(84)):
                _write_frames(proc, last_a1, 1)
        # Frames 84..87: hold at full push-in magnification.
        last_a1.save(SCRATCH_DIR / "city_ts_desk_cut_before.png")
        _write_frames(proc, last_a1, 4)
        # Frames 88..95: 8-frame directional whip-pan into the desk room,
        # matching the transition used by the other four scenes.
        room_desk_cache[(0.0, True)] = _build_room_desk_base(0.0, True)
        room_desk_cache[(1.0, True)] = _build_room_desk_base(1.0, True)
        room_start = comp_room_desk(desk_idle, 0.0, 0.0, sharpen=False)
        for i in range(1, 9):
            wf = _whip_pan_frame(last_a1, room_start, i / 9.0, max_blur=130)
            if i == 4:
                wf.save(SCRATCH_DIR / "city_ts_desk_whip.png")
            _write_frames(proc, wf, 1)
        # Frames 96..113: stationary monitor wake across 4 CPU cores.
        def _wake_desk_task(i: int) -> Image.Image:
            t = i / 18.0
            led_handoff = 0.72 * max(0.0, 1.0 - 1.6 * t)
            return comp_room_desk(
                desk_idle, 0.0, t, sharpen=True, box_glow=led_handoff
            )

        with ThreadPoolExecutor(max_workers=4) as pool:
            for i, fr in enumerate(pool.map(_wake_desk_task, range(1, 19)), 1):
                if i == 18:
                    fr.save(SCRATCH_DIR / "city_ts_desk_act2.png")
                _write_frames(proc, fr, 1)
        # Frames 114..149: 36-frame quintic glide rendered across 4 CPU cores.
        def _zoom_desk_task(idx: int) -> Image.Image:
            return comp_room_desk(
                desk_idle, smootherstep(idx / 35.0), 1.0, sharpen=(idx == 35)
            )

        with ThreadPoolExecutor(max_workers=4) as pool:
            for zf in pool.map(_zoom_desk_task, range(36)):
                _write_frames(proc, zf, 1)
        # Act 4 UI sequence rendered in parallel with thread-local fonts.
        _tl_desk = threading.local()

        def _get_df():
            f = getattr(_tl_desk, "fonts", None)
            if f is None:
                f = load_desktop_fonts()
                _tl_desk.fonts = f
            return f

        desk_ui_jobs = []
        for cursor in (True, False):
            desk_ui_jobs.append(
                (("typed", 0, cursor), 3)
            )
        idx = 0
        while idx < len(QUERY_TEXT):
            idx = min(len(QUERY_TEXT), idx + 3)
            desk_ui_jobs.append((("typed", idx, True), 1))
        desk_ui_jobs.append((("typed", idx, True), 4))
        for step in range(4):
            desk_ui_jobs.append((("think", step), 3))
        for r in range(1, len(REVENUE_ROWS) + 1):
            desk_ui_jobs.append((("row", r), 4))
        desk_ui_jobs.append((("total",), 10))
        for a in (0.25, 0.55, 0.82, 1.0):
            desk_ui_jobs.append((("fu", a), 24 if a == 1.0 else 2))

        def _ui_desk_task(spec: tuple) -> Image.Image:
            df = _get_df()
            kind = spec[0]
            if kind == "typed":
                u = render_desktop_ui(
                    df, typed_chars=spec[1], cursor_on=spec[2]
                )
            elif kind == "think":
                u = render_desktop_ui(
                    df, submitted=True, thinking_step=spec[1], rows_shown=0
                )
            elif kind == "row":
                u = render_desktop_ui(
                    df, submitted=True, rows_shown=spec[1], show_total=False
                )
            elif kind == "total":
                u = render_desktop_ui(
                    df,
                    submitted=True,
                    rows_shown=len(REVENUE_ROWS),
                    show_total=True,
                )
            else:
                u = render_desktop_ui(
                    df,
                    submitted=True,
                    rows_shown=len(REVENUE_ROWS),
                    show_total=True,
                    followups_alpha=spec[1],
                )
            return comp_room_desk(u, 1.0, 1.0)

        last_ui_d = None
        with ThreadPoolExecutor(max_workers=4) as pool:
            specs = [j[0] for j in desk_ui_jobs]
            counts = [j[1] for j in desk_ui_jobs]
            for frame_img, cnt in zip(pool.map(_ui_desk_task, specs), counts):
                last_ui_d = frame_img
                _write_frames(proc, frame_img, cnt)
        if last_ui_d is not None:
            last_ui_d.save(SCRATCH_DIR / "city_ts_desk_final.png")
        _finish_ffmpeg(proc, "city-twoshot-desktop")
        print(
            f"city-office TwoShot Desktop MP4: "
            f"{d_mp4.stat().st_size / 1024:.1f} KB | "
            f"Poster: {d_poster.stat().st_size / 1024:.1f} KB"
        )

    if desktop_only:
        return

    # --- Mobile 9:16 with live blurred City office backdrop ---
    mob_bg = _make_blurred_room_backdrop(mob_img, blur_r=4.5, scrim_a=84)
    mob_idle = render_mobile_ui(mob_fonts, backdrop_bg=mob_bg)
    mob_idle_rgb = mob_idle.convert("RGB")
    m_mp4 = IMG_DIR / "hero-office-mobile.mp4"
    m_poster = IMG_DIR / "hero-office-poster-mobile.webp"

    def comp_hw_mob(
        led_glow: float,
        cue_alpha: float = 0.0,
        pulse_t: float = 0.0,
        line_p: float = 1.0,
        border_p: float = 1.0,
        fill_a: float = 1.0,
        zoom: float = 0.0,
    ) -> Image.Image:
        if mob_hw_img is not None:
            # Native full-bleed 9:16 portrait Act-1 plate with
            # the box-centred push-in crop. At zoom 0 the
            # window is the full frame, exactly as shipped
            # before the push-in existed.
            bw2, bh2 = mob_hw_img.size
            omw, omh = hw_cfg["orig_mob_hw_size"]
            mb = hw_cfg["mob_hw_box"]
            msf = 1.0 - mob_breath * zoom
            vx0, vy0, cw, ch = _act1_crop(
                bw2, bh2,
                (mb[0] + mb[2]) / (2.0 * omw),
                (mb[1] + mb[3]) / (2.0 * omh),
                msf,
            )
            canvas = (
                mob_hw_img.crop((vx0, vy0, vx0 + cw, vy0 + ch))
                .resize((MOB_W, MOB_H), Image.Resampling.LANCZOS)
                .convert("RGBA")
            )
            msx, msy = bw2 / omw, bh2 / omh
            box_px = (
                (mb[0] * msx - vx0) / cw * MOB_W,
                (mb[1] * msy - vy0) / ch * MOB_H,
                (mb[2] * msx - vx0) / cw * MOB_W,
                (mb[3] * msy - vy0) / ch * MOB_H,
            )
            lx = (hw_cfg["mob_hw_led"][0] * msx - vx0) / cw * MOB_W
            ly = (hw_cfg["mob_hw_led"][1] * msy - vy0) / ch * MOB_H
        else:
            # Fallback slice-and-feather plate (not shipped):
            # the push-in zoom is deliberately ignored here.
            bw, bh = hw_img.size
            ow, oh = hw_cfg["orig_hw_size"]
            sx, sy = bw / ow, bh / oh
            mx0, mx1 = hw_cfg["mob_hw_x"]
            band = hw_img.crop((mx0 * sx, 0, mx1 * sx, bh))
            band_h = int(round(MOB_W * bh / ((mx1 - mx0) * sx)))
            band = band.resize(
                (MOB_W, band_h), Image.Resampling.LANCZOS
            ).convert("RGBA")
            top_y = (MOB_H - band_h) // 2 + 24
            fade = 68
            alpha_col = np.ones(band_h, dtype=np.float32) * 255.0
            alpha_col[:fade] = np.linspace(0.0, 255.0, fade)
            alpha_col[-fade:] = np.linspace(255.0, 0.0, fade)
            mask_arr = np.repeat(alpha_col[:, None], MOB_W, axis=1).astype(
                np.uint8
            )
            canvas = mob_bg.copy()
            canvas.paste(band, (0, top_y), Image.fromarray(mask_arr, mode="L"))
            hb = hw_cfg["hw_box"]
            cw_raw = mx1 - mx0
            box_px = (
                (hb[0] - mx0) / cw_raw * MOB_W,
                top_y + hb[1] / oh * band_h,
                (hb[2] - mx0) / cw_raw * MOB_W,
                top_y + hb[3] / oh * band_h,
            )
            lx = (hw_cfg["hw_led"][0] - mx0) / cw_raw * MOB_W
            ly = top_y + hw_cfg["hw_led"][1] / oh * band_h
        if led_glow > 0.02:
            canvas = _apply_box_glow(canvas, box_px, (lx, ly), led_glow, True)
        if cue_alpha > 0.02:
            canvas = _apply_device_cue(
                canvas,
                box_px,
                (lx, ly),
                (MOB_W + 100, 0, MOB_W + 200, 100),
                cue_alpha,
                pulse_t,
                is_mobile=True,
                line_p=line_p,
                border_p=border_p,
                fill_a=fill_a,
                label=label,
                scrim_alpha=int(hw_cfg.get("cue_scrim", 86)),
                bg_blur=float(hw_cfg.get("cue_blur", 0.0)),
                tone=str(hw_cfg.get("cue_tone", "light")),
                static_bg_key=(
                    "city_hw_mob" if mob_hw_static is not None else None
                ),
            )
        return canvas.convert("RGB")

    def _build_room_mob_base(zoom: float):
        bw, bh = mob_img.size
        sx, sy = bw / ORIG_MOB_W, bh / ORIG_MOB_H
        sx0_b, sy0_b = MOB_SCR[0] * sx, MOB_SCR[1] * sy
        sx1_b, sy1_b = MOB_SCR[2] * sx, MOB_SCR[3] * sy
        target_w = (sx1_b - sx0_b) + 28.0 * sx
        target_h = target_w * (MOB_H / MOB_W)
        scr_cx, scr_cy = (sx0_b + sx1_b) / 2.0, (sy0_b + sy1_b) / 2.0
        cur_w = bw + (target_w - bw) * zoom
        cur_h = bh + (target_h - bh) * zoom
        cur_cx = (bw / 2.0) + (scr_cx - bw / 2.0) * zoom
        cur_cy = (bh / 2.0) + (scr_cy - bh / 2.0) * zoom
        vx0, vy0 = cur_cx - cur_w / 2.0, cur_cy - cur_h / 2.0
        crop = (
            mob_img.crop((vx0, vy0, vx0 + cur_w, vy0 + cur_h))
            .resize((MOB_W, MOB_H), Image.Resampling.LANCZOS)
            .convert("RGBA")
        )
        dx0 = int(round((sx0_b - vx0) / cur_w * MOB_W))
        dy0 = int(round((sy0_b - vy0) / cur_h * MOB_H))
        dx1 = int(round((sx1_b - vx0) / cur_w * MOB_W))
        dy1 = int(round((sy1_b - vy0) / cur_h * MOB_H))
        return crop, (sx, sy, vx0, vy0, cur_w, cur_h), (dx0, dy0, dx1, dy1)

    def comp_room_mob(
        zoom: float, screen_wake: float = 1.0, box_glow: float = 0.0
    ) -> Image.Image:
        key = round(zoom, 6)
        if key in room_mob_cache:
            base, geom, scr_box = room_mob_cache[key]
            crop = base.copy()
        else:
            crop, geom, scr_box = _build_room_mob_base(zoom)
        sx, sy, vx0, vy0, cur_w, cur_h = geom
        dx0, dy0, dx1, dy1 = scr_box
        # Subtle amber LED hand-off links the right-hand Mini-PC to the wake.
        if box_glow > 0.02:
            box_px = (
                (MOB_BOX[0] * sx - vx0) / cur_w * MOB_W,
                (MOB_BOX[1] * sy - vy0) / cur_h * MOB_H,
                (MOB_BOX[2] * sx - vx0) / cur_w * MOB_W,
                (MOB_BOX[3] * sy - vy0) / cur_h * MOB_H,
            )
            lx = (MOB_LED[0] * sx - vx0) / cur_w * MOB_W
            ly = (MOB_LED[1] * sy - vy0) / cur_h * MOB_H
            crop = _apply_box_glow(crop, box_px, (lx, ly), box_glow, True)
        ui_sz = (max(1, dx1 - dx0), max(1, dy1 - dy0))
        ui_s = desk_idle.resize(ui_sz, Image.Resampling.LANCZOS)
        if screen_wake < 0.999:
            sleep_img = _render_sleeping_screen(ui_sz)
            ui_s = Image.blend(
                sleep_img, ui_s, ease_in_out_cubic(max(0.0, screen_wake))
            )
            _paste_screen_ui(crop, ui_s, (dx0, dy0))
        else:
            _paste_screen_ui(crop, ui_s, (dx0, dy0))
        return crop.convert("RGB")

    proc = _AsyncFrameWriter(
        _open_ffmpeg_writer(m_mp4, MOB_W, MOB_H, crf=hw_cfg.get("mob_crf", 20))
    )
    mf0 = comp_hw_mob(0.68, 1.0, 0.12, 0.0, 0.0, 0.0)
    mf0.save(m_poster, format="WEBP", quality=85, method=6)
    mf0.save(SCRATCH_DIR / "city_ts_mob_0.png")
    # Pre-warm static glow, bokeh, scrim, and steady text caches.
    comp_hw_mob(0.95, 1.0, 0.55, 1.0, 1.0, 1.0).save(
        SCRATCH_DIR / "city_ts_mob_cue.png"
    )
    # Frames 0..83: match desktop 84-frame Act-1 cadence across 4 CPU cores.
    def _act1_mob_task(i: int) -> Image.Image:
        glow = _opening_glow(i, 84)
        ca, pt, lp, bp, fa = _cue_curve(i, 84)
        push = _act1_push_zoom(
            i, ACT1_PUSH_START_FRAME, ACT1_PUSH_END_FRAME
        )
        return comp_hw_mob(glow, ca, pt, lp, bp, fa, zoom=push)

    last_m1 = mf0
    with ThreadPoolExecutor(max_workers=4) as pool:
        for last_m1 in pool.map(_act1_mob_task, range(84)):
            _write_frames(proc, last_m1, 1)
    # Frames 84..87: hold at full push-in magnification.
    last_m1.save(SCRATCH_DIR / "city_ts_mob_cut_before.png")
    _write_frames(proc, last_m1, 4)
    # Frames 88..95: 8-frame directional whip-pan into the mobile room,
    # matching the transition used by the other four scenes.
    room_mob_cache[0.0] = _build_room_mob_base(0.0)
    room_mob_cache[1.0] = _build_room_mob_base(1.0)
    m_room_0 = comp_room_mob(0.0, 0.0)
    for i in range(1, 9):
        wf = _whip_pan_frame(last_m1, m_room_0, i / 9.0, max_blur=72)
        if i == 4:
            wf.save(SCRATCH_DIR / "city_ts_mob_whip.png")
        _write_frames(proc, wf, 1)
    # Frames 96..113: stationary monitor wake across 4 CPU cores.
    def _wake_mob_task(i: int) -> Image.Image:
        t = i / 18.0
        led_handoff = 0.72 * max(0.0, 1.0 - 1.6 * t)
        return comp_room_mob(0.0, t, box_glow=led_handoff)

    with ThreadPoolExecutor(max_workers=4) as pool:
        for i, fr in enumerate(pool.map(_wake_mob_task, range(1, 19)), 1):
            if i == 18:
                fr.save(SCRATCH_DIR / "city_ts_mob_act2.png")
            _write_frames(proc, fr, 1)
    # Frames 114..149: uninterrupted 36-frame quintic zoom across 4 CPU cores.
    def _zoom_mob_task(idx: int) -> Image.Image:
        return comp_room_mob(smootherstep(idx / 35.0), 1.0)

    settled_mob = None
    with ThreadPoolExecutor(max_workers=4) as pool:
        for zf in pool.map(_zoom_mob_task, range(36)):
            settled_mob = zf
            _write_frames(proc, zf, 1)
    settled_mob.save(SCRATCH_DIR / "city_ts_mob_zoom_end.png")
    # Frames 150..155: clean stationary handover to crisp mobile UI.
    for k in range(4):
        bl = smootherstep((k + 1) / 4.0)
        _write_frames(proc, Image.blend(settled_mob, mob_idle_rgb, bl), 1)
    # Mobile UI frames rendered in parallel with thread-local fonts.
    _tl_mob = threading.local()

    def _get_mf():
        f = getattr(_tl_mob, "fonts", None)
        if f is None:
            f = load_mobile_fonts()
            _tl_mob.fonts = f
        return f

    mob_ui_jobs = [(("typed", 0), 2)]
    idx = 0
    while idx < len(QUERY_TEXT):
        idx = min(len(QUERY_TEXT), idx + 3)
        mob_ui_jobs.append((("typed", idx), 1))
    mob_ui_jobs.append((("typed", idx), 4))
    for step in range(4):
        mob_ui_jobs.append((("think", step), 3))
    for r in range(1, len(REVENUE_ROWS) + 1):
        mob_ui_jobs.append((("row", r), 4))
    mob_ui_jobs.append((("total",), 10))
    for a in (0.25, 0.55, 0.82, 1.0):
        mob_ui_jobs.append((("fu", a), 24 if a == 1.0 else 2))

    def _ui_mob_task(spec: tuple) -> Image.Image:
        mf = _get_mf()
        kind = spec[0]
        if kind == "typed":
            u = render_mobile_ui(
                mf, typed_chars=spec[1], cursor_on=True, backdrop_bg=mob_bg
            )
        elif kind == "think":
            u = render_mobile_ui(
                mf,
                submitted=True,
                thinking_step=spec[1],
                rows_shown=0,
                backdrop_bg=mob_bg,
            )
        elif kind == "row":
            u = render_mobile_ui(
                mf,
                submitted=True,
                rows_shown=spec[1],
                show_total=False,
                backdrop_bg=mob_bg,
            )
        elif kind == "total":
            u = render_mobile_ui(
                mf,
                submitted=True,
                rows_shown=len(REVENUE_ROWS),
                show_total=True,
                backdrop_bg=mob_bg,
            )
        else:
            u = render_mobile_ui(
                mf,
                submitted=True,
                rows_shown=len(REVENUE_ROWS),
                show_total=True,
                followups_alpha=spec[1],
                backdrop_bg=mob_bg,
            )
        return u.convert("RGB")

    last_ui_m = None
    with ThreadPoolExecutor(max_workers=4) as pool:
        specs = [j[0] for j in mob_ui_jobs]
        counts = [j[1] for j in mob_ui_jobs]
        for frame_img, cnt in zip(pool.map(_ui_mob_task, specs), counts):
            last_ui_m = frame_img
            _write_frames(proc, frame_img, cnt)
    if last_ui_m is not None:
        last_ui_m.save(SCRATCH_DIR / "city_ts_mob_final.png")
    _finish_ffmpeg(proc, "city-twoshot-mobile")
    print(
        f"city-office TwoShot Mobile MP4:  "
        f"{m_mp4.stat().st_size / 1024:.1f} KB | "
        f"Poster: {m_poster.stat().st_size / 1024:.1f} KB"
    )


def _build_two_shot_scene_videos(
    scene_id: str,
    cfg: dict,
    hw_cfg: dict,
    desk_fonts: dict,
    mob_fonts: dict,
    desktop_only: bool = False,
    mobile_only: bool = False,
) -> None:
    """Encode Two-Shot Architectural Cinema MP4s (hero plate -> whip-pan)."""
    prefix = cfg["out_prefix"]
    query = cfg["query"]
    n_rows = len(cfg["rows"])
    label = hw_cfg.get("hw_label", "LOCAL AI")
    hw_img = Image.open(ASSETS_DIR / hw_cfg["hw_base"]).convert("RGB")
    mob_hw_name = hw_cfg.get("mob_hw_base")
    mob_hw_img = (
        Image.open(ASSETS_DIR / mob_hw_name).convert("RGB")
        if mob_hw_name and (ASSETS_DIR / mob_hw_name).is_file()
        else None
    )
    desk_img = Image.open(ASSETS_DIR / cfg["desk_base"]).convert("RGB")
    mob_img = Image.open(ASSETS_DIR / cfg["mob_base"]).convert("RGB")
    desk_idle = render_scene_desktop_ui(cfg, desk_fonts)

    # Helper: full-height sculptural Act-1 desktop frame (locked or breath).
    act1_breath = float(hw_cfg.get("act1_breath", 0.04))
    mob_act1_breath = float(hw_cfg.get("mob_act1_breath", 0.0))
    smooth_zoom = bool(hw_cfg.get("smooth_zoom", False))
    hw_desk_cache = (
        hw_img.resize((OUT_DESK_W, OUT_DESK_H), Image.Resampling.LANCZOS)
        .convert("RGBA")
        if act1_breath <= 0.0
        else None
    )

    def comp_hw_desk(
        zoom: float,
        led_glow: float,
        cue_alpha: float = 0.0,
        pulse_t: float = 0.0,
        line_p: float = 1.0,
        border_p: float = 1.0,
        fill_a: float = 1.0,
    ) -> Image.Image:
        bw, bh = hw_img.size
        ow, oh = hw_cfg["orig_hw_size"]
        sx, sy = bw / ow, bh / oh
        if hw_desk_cache is not None:
            cw, ch = float(bw), float(bh)
            vx0, vy0 = 0.0, 0.0
            crop = hw_desk_cache.copy()
        else:
            scale = 1.0 - act1_breath * zoom
            hb0 = hw_cfg["hw_box"]
            vx0, vy0, cw, ch = _act1_crop(
                bw, bh,
                (hb0[0] + hb0[2]) / (2.0 * ow),
                (hb0[1] + hb0[3]) / (2.0 * oh),
                scale,
            )
            if smooth_zoom:
                crop = _crop_resize_float(
                    hw_img, vx0, vy0, cw, ch, OUT_DESK_W, OUT_DESK_H
                ).convert("RGBA")
            else:
                crop = (
                    hw_img.crop((vx0, vy0, vx0 + cw, vy0 + ch))
                    .resize((OUT_DESK_W, OUT_DESK_H), Image.Resampling.LANCZOS)
                    .convert("RGBA")
                )
        hb = hw_cfg["hw_box"]
        box_px = (
            (hb[0] * sx - vx0) / cw * OUT_DESK_W,
            (hb[1] * sy - vy0) / ch * OUT_DESK_H,
            (hb[2] * sx - vx0) / cw * OUT_DESK_W,
            (hb[3] * sy - vy0) / ch * OUT_DESK_H,
        )
        lx = (hw_cfg["hw_led"][0] * sx - vx0) / cw * OUT_DESK_W
        ly = (hw_cfg["hw_led"][1] * sy - vy0) / ch * OUT_DESK_H
        if led_glow > 0.02:
            crop = _apply_box_glow(
                crop, box_px, (lx, ly), led_glow, False,
                glow_style=str(hw_cfg.get("led_glow_style", "halo")),
            )
        if cue_alpha > 0.02:
            crop = _apply_device_cue(
                crop,
                box_px,
                (lx, ly),
                (OUT_DESK_W + 200, 0, OUT_DESK_W + 400, 100),
                cue_alpha,
                pulse_t,
                is_mobile=False,
                line_p=line_p,
                border_p=border_p,
                fill_a=fill_a,
                label=label,
                scrim_alpha=int(hw_cfg.get("cue_scrim", 86)),
                bg_blur=float(hw_cfg.get("cue_blur", 0.0)),
                tone=str(hw_cfg.get("cue_tone", "light")),
                led_ripples=bool(hw_cfg.get("led_ripples", True)),
                static_bg_key=(
                    f"{cfg['slug']}_hw_desk"
                    if hw_desk_cache is not None else None
                ),
            )
        return crop.convert("RGB")

    pulse_style = str(hw_cfg.get("led_pulse_style", "double_swell"))

    # Helper: Act-2/3 full room desktop frame with motion-gated sharpening.
    def comp_room_desk(
        ui: Image.Image,
        zoom: float,
        screen_wake: float = 1.0,
        sharpen: bool = True,
        led_glow: float = 0.0,
    ) -> Image.Image:
        bw, bh = desk_img.size
        ow, oh = cfg.get("orig_desk_size", (ORIG_DESK_W, ORIG_DESK_H))
        sx, sy = bw / float(ow), bh / float(oh)
        sx0_b, sy0_b = cfg["desk_scr"][0] * sx, cfg["desk_scr"][1] * sy
        sx1_b, sy1_b = cfg["desk_scr"][2] * sx, cfg["desk_scr"][3] * sy
        scr_h = sy1_b - sy0_b
        target_h = scr_h / 0.60
        target_w = target_h * (OUT_DESK_W / OUT_DESK_H)
        scr_cx = (sx0_b + sx1_b) / 2.0
        target_cy = sy0_b + 0.270 * target_h
        cur_w = bw + (target_w - bw) * zoom
        cur_h = bh + (target_h - bh) * zoom
        cur_cx = (bw / 2.0) + (scr_cx - bw / 2.0) * zoom
        cur_cy = (bh / 2.0) + (target_cy - bh / 2.0) * zoom
        vx0, vy0 = cur_cx - cur_w / 2.0, cur_cy - cur_h / 2.0
        if smooth_zoom:
            crop = _crop_resize_float(
                desk_img, vx0, vy0, cur_w, cur_h, OUT_DESK_W, OUT_DESK_H
            )
        else:
            crop = desk_img.crop(
                (vx0, vy0, vx0 + cur_w, vy0 + cur_h)
            ).resize((OUT_DESK_W, OUT_DESK_H), Image.Resampling.LANCZOS)
        if hw_cfg.get("zoom_sharpen_strong", False):
            # Crisp zoom-preserving detail on high-frequency foliage
            # and brick around the monitor (operator reported desktop
            # zoom looked low-res on hampstead-garden, 2 Jan 2027):
            crop = crop.filter(
                ImageFilter.UnsharpMask(radius=1.1, percent=72, threshold=1)
            )
        elif sharpen and not smooth_zoom:
            crop = crop.filter(
                ImageFilter.UnsharpMask(radius=0.85, percent=42, threshold=2)
            )
        crop = crop.convert("RGBA")
        if smooth_zoom:
            # Keep UI locked to the screen with float affine mapping
            # (avoids integer paste-coordinate jumps during Act 3):
            fdx0 = (sx0_b - vx0) / cur_w * OUT_DESK_W
            fdy0 = (sy0_b - vy0) / cur_h * OUT_DESK_H
            fdx1 = (sx1_b - vx0) / cur_w * OUT_DESK_W
            fdy1 = (sy1_b - vy0) / cur_h * OUT_DESK_H
            uw_f, uh_f = max(1.0, fdx1 - fdx0), max(1.0, fdy1 - fdy0)
            ui_sz = (max(1, int(round(uw_f))), max(1, int(round(uh_f))))
            ui_s = ui.resize(ui_sz, Image.Resampling.BICUBIC)
            if screen_wake < 0.999:
                sleep_img = _render_sleeping_screen(ui_sz)
                ui_s = Image.blend(
                    sleep_img, ui_s, ease_in_out_cubic(max(0.0, screen_wake))
                )
            # Place the UI layer via sub-pixel affine warp into canvas:
            # Source UI pixel u maps to canvas x = fdx0 + u * (ui_sz[0]/uw_f):
            # Canvas inverse map: u = (x - fdx0) * (uw_f / ui_sz[0]).
            sa_x = uw_f / float(ui_sz[0])
            sa_y = uh_f / float(ui_sz[1])
            ui_layer = ui_s.transform(
                (OUT_DESK_W, OUT_DESK_H),
                Image.Transform.AFFINE,
                (sa_x, 0.0, -fdx0 * sa_x, 0.0, sa_y, -fdy0 * sa_y),
                resample=Image.Resampling.BICUBIC,
            )
            crop = Image.alpha_composite(crop, ui_layer)
        else:
            dx0 = int(round((sx0_b - vx0) / cur_w * OUT_DESK_W))
            dy0 = int(round((sy0_b - vy0) / cur_h * OUT_DESK_H))
            dx1 = int(round((sx1_b - vx0) / cur_w * OUT_DESK_W))
            dy1 = int(round((sy1_b - vy0) / cur_h * OUT_DESK_H))
            ui_sz = (max(1, dx1 - dx0), max(1, dy1 - dy0))
            ui_s = ui.resize(ui_sz, Image.Resampling.LANCZOS)
            if screen_wake < 0.999:
                sleep_img = _render_sleeping_screen(ui_sz)
                ui_s = Image.blend(
                    sleep_img, ui_s, ease_in_out_cubic(max(0.0, screen_wake))
                )
            crop.paste(ui_s, (dx0, dy0), ui_s)
        if led_glow > 0.02:
            # Single brief Act-2 LED pulse on the appliance box LED
            # (`desk_led` inside `desk_box`) — drawn on the room
            # outside the monitor screen so UI is never covered.
            dbox = cfg["desk_box"]
            box_px = (
                (dbox[0] * sx - vx0) / cur_w * OUT_DESK_W,
                (dbox[1] * sy - vy0) / cur_h * OUT_DESK_H,
                (dbox[2] * sx - vx0) / cur_w * OUT_DESK_W,
                (dbox[3] * sy - vy0) / cur_h * OUT_DESK_H,
            )
            lx = (cfg["desk_led"][0] * sx - vx0) / cur_w * OUT_DESK_W
            ly = (cfg["desk_led"][1] * sy - vy0) / cur_h * OUT_DESK_H
            crop = _apply_box_glow(
                crop,
                box_px,
                (lx, ly),
                led_glow,
                False,
                glow_style=str(hw_cfg.get("led_glow_style", "halo")),
            )
        return crop.convert("RGB")

    # Cue timing curve for sculptural Act-1 linger (84f desk / 80f mob).
    def _cue_curve(i: int, total: int):
        is_d = total >= 82
        l_s, l_e = (6, 15) if is_d else (5, 14)
        b_s, b_e = (15, 23) if is_d else (14, 22)
        f_s, f_e = (16, 24) if is_d else (15, 23)
        fade_s, fade_e = (72, 82) if is_d else (68, 78)
        pulse_div = 38.0 if is_d else 36.0

        def _r(idx: int, s: int, e: int) -> float:
            if idx <= s:
                return 0.0
            if idx >= e:
                return 1.0
            return ease_in_out_cubic((idx - s) / float(e - s))

        cue_a = (
            1.0
            if i < fade_s
            else (
                max(0.0, 1.0 - (i - fade_s) / float(fade_e - fade_s))
                if i < fade_e
                else 0.0
            )
        )
        return (
            cue_a,
            (i / pulse_div) % 1.0,
            _r(i, l_s, l_e),
            _r(i, b_s, b_e),
            _r(i, f_s, f_e),
        )

    # --- Desktop 16:9 (2560x1440 QHD) ---
    if not mobile_only:
        d_mp4 = IMG_DIR / f"{prefix}-desktop.mp4"
        d_poster = IMG_DIR / f"{prefix}-poster-desktop.webp"
        proc = _open_ffmpeg_writer(
            d_mp4, OUT_DESK_W, OUT_DESK_H, crf=hw_cfg.get("desk_crf", 20)
        )
        f0 = comp_hw_desk(0.0, 0.68, 1.0, 0.12, 0.0, 0.0, 0.0)
        f0.save(d_poster, format="WEBP", quality=85, method=6)
        f0.save(SCRATCH_DIR / f"{cfg['slug']}_ts_desk_0.png")
        comp_hw_desk(0.5, 0.95, 1.0, 0.55, 1.0, 1.0, 1.0).save(
            SCRATCH_DIR / f"{cfg['slug']}_ts_desk_cue.png"
        )

        # 1. Act 1 (84f, 0.00-3.50s): calm hardware linger + push-in.
        last_act1 = f0
        for i in range(84):
            glow = _opening_glow(i, 84, style=pulse_style)
            ca, pt, lp, bp, fa = _cue_curve(i, 84)
            push = _act1_push_zoom(
                i, ACT1_PUSH_START_FRAME, ACT1_PUSH_END_FRAME
            )
            last_act1 = comp_hw_desk(push, glow, ca, pt, lp, bp, fa)
            _write_frames(proc, last_act1, 1)

        if smooth_zoom:
            # Smooth camera motion path for `canary-wharf-night`
            # (operator 1 Jan 2027: "keep going it is definitely the
            # animation"): true sliding rail whip-pan with zero
            # crossfade freeze + one continuous 46-frame smootherstep
            # glide from room view into the 60% screen sweet-spot
            # (halves peak travel from 86 px/frame to ~42 px/frame,
            # removes the frame-110 velocity jump and sharpness pop).
            room_start = comp_room_desk(desk_idle, 0.0, 0.0, sharpen=False)
            for i in range(1, 9):
                wf = _whip_pan_continuous(last_act1, room_start, i, steps=8)
                if i == 4:
                    wf.save(SCRATCH_DIR / f"{cfg['slug']}_ts_desk_whip.png")
                _write_frames(proc, wf, 1)

            for k in range(1, 47):
                t = k / 46.0
                z = smootherstep((k - 1) / 45.0)
                wake = min(1.0, t / (18.0 / 46.0))
                if hw_cfg.get("act2_led_glow", False) and pulse_style != "single_brief":
                    lg = 0.85 * ease_in_out_cubic(min(1.0, k / 14.0))
                else:
                    lg = (
                        _single_brief_curve(k - 1, 0, 45, 14, 0.12)
                        if pulse_style == "single_brief"
                        else 0.0
                    )
                fr = comp_room_desk(
                    desk_idle, z, wake, sharpen=False, led_glow=lg
                )
                if k == 14:
                    fr.save(SCRATCH_DIR / f"{cfg['slug']}_ts_desk_act2.png")
                _write_frames(proc, fr, 1)
        else:
            # 2. Directional 8-frame whip-pan (2.00-2.33s) into full room.
            room_start = comp_room_desk(desk_idle, 0.0, 0.0, sharpen=False)
            for i in range(1, 9):
                wf = _whip_pan_frame(last_act1, room_start, i / 9.0, max_blur=130)
                if i == 4:
                    wf.save(SCRATCH_DIR / f"{cfg['slug']}_ts_desk_whip.png")
                _write_frames(proc, wf, 1)

            # 3. Act 2 (18f): full uncropped room + screen wake.
            for i in range(1, 19):
                t = i / 18.0
                if hw_cfg.get("act2_led_glow", False) and pulse_style != "single_brief":
                    lg = min(1.0, 0.85 * ease_in_out_cubic(t)) if t < 0.8 else 0.85
                else:
                    lg = (
                        _single_brief_curve(i - 1, 0, 45, 14, 0.22)
                        if pulse_style == "single_brief"
                        else 0.0
                    )
                fr = comp_room_desk(
                    desk_idle, 0.04 * t, t, sharpen=(i >= 14), led_glow=lg
                )
                if i == 14:
                    fr.save(SCRATCH_DIR / f"{cfg['slug']}_ts_desk_act2.png")
                _write_frames(proc, fr, 1)

            # 4. Act 3 (28f): single glide into 60% sweet-spot.
            for i in range(1, 29):
                z = 0.04 + 0.96 * ease_in_out_cubic(i / 28.0)
                if hw_cfg.get("act2_led_glow", False) and pulse_style != "single_brief":
                    lg = 0.85
                else:
                    lg = (
                        _single_brief_curve(17 + i, 0, 45, 14, 0.22)
                        if pulse_style == "single_brief"
                        else 0.0
                    )
                _write_frames(
                    proc,
                    comp_room_desk(desk_idle, z, 1.0, sharpen=False, led_glow=lg),
                    1,
                )

        # 5. Act 4 (synced to 2.6s / 6.0s headlines): answer arrives < 6.0s.
        for cursor in (True, False):
            ui = render_scene_desktop_ui(cfg, desk_fonts, cursor_on=cursor)
            _write_frames(proc, comp_room_desk(ui, 1.0, 1.0), 3)
        idx = 0
        ui = desk_idle
        while idx < len(query):
            idx = min(len(query), idx + 3)
            ui = render_scene_desktop_ui(
                cfg, desk_fonts, typed_chars=idx, cursor_on=True
            )
            _write_frames(proc, comp_room_desk(ui, 1.0, 1.0), 1)
        _write_frames(proc, comp_room_desk(ui, 1.0, 1.0), 4)
        for step in range(4):
            ui = render_scene_desktop_ui(
                cfg, desk_fonts, submitted=True, thinking_step=step
            )
            _write_frames(proc, comp_room_desk(ui, 1.0, 1.0), 3)
        for r in range(1, n_rows + 1):
            ui = render_scene_desktop_ui(
                cfg, desk_fonts, submitted=True, rows_shown=r
            )
            _write_frames(proc, comp_room_desk(ui, 1.0, 1.0), 5)
        ui_sum = render_scene_desktop_ui(
            cfg, desk_fonts, submitted=True, rows_shown=n_rows, show_summary=True
        )
        _write_frames(proc, comp_room_desk(ui_sum, 1.0, 1.0), 10)
        ui_fu = ui_sum
        for a in (0.25, 0.55, 0.82, 1.0):
            ui_fu = render_scene_desktop_ui(
                cfg,
                desk_fonts,
                submitted=True,
                rows_shown=n_rows,
                show_summary=True,
                followups_alpha=a,
            )
            _write_frames(
                proc, comp_room_desk(ui_fu, 1.0, 1.0), 24 if a == 1.0 else 2
            )
        comp_room_desk(ui_fu, 1.0, 1.0).save(
            SCRATCH_DIR / f"{cfg['slug']}_ts_desk_final.png"
        )
        _finish_ffmpeg(proc, f"{scene_id}-twoshot-desktop")
        print(
            f"{scene_id} TwoShot Desktop MP4: "
            f"{d_mp4.stat().st_size / 1024:.1f} KB | "
            f"Poster: {d_poster.stat().st_size / 1024:.1f} KB"
        )

    if desktop_only:
        return

    # --- Mobile 9:16 (540x960) with live blurred Mayfair room backdrop ---
    mob_bg = _make_blurred_room_backdrop(mob_img, blur_r=4.5, scrim_a=84)
    mob_idle = render_scene_mobile_ui(cfg, mob_fonts, backdrop_bg=mob_bg)
    mob_idle_rgb = mob_idle.convert("RGB")
    m_mp4 = IMG_DIR / f"{prefix}-mobile.mp4"
    m_poster = IMG_DIR / f"{prefix}-poster-mobile.webp"

    # Build mobile Act-1 feathered sculptural band over blurred room.
    def comp_hw_mob(
        led_glow: float,
        cue_alpha: float = 0.0,
        pulse_t: float = 0.0,
        line_p: float = 1.0,
        border_p: float = 1.0,
        fill_a: float = 1.0,
        zoom: float = 0.0,
    ) -> Image.Image:
        if mob_hw_img is not None:
            # Native full-bleed 9:16 portrait Act-1 plate
            # (zero blur bands) with the box-centred push-in
            # crop. At zoom 0 the window is the full frame.
            bw2, bh2 = mob_hw_img.size
            omw, omh = hw_cfg["orig_mob_hw_size"]
            mb = hw_cfg["mob_hw_box"]
            msf = 1.0 - mob_act1_breath * zoom
            if smooth_zoom:
                vx0, vy0, cw, ch = _act1_mobile_smooth_crop(
                    bw2, bh2,
                    (mb[0] + mb[2]) / (2.0 * omw),
                    (mb[1] + mb[3]) / (2.0 * omh),
                    msf,
                    zoom,
                )
                ck = (
                    "hw_mob_aa",
                    round(vx0, 4), round(vy0, 4),
                    round(cw, 4), round(ch, 4),
                )
                cached_c = mob_aa_base_cache.get(ck)
                if cached_c is not None:
                    canvas = cached_c.copy()
                else:
                    canvas = _crop_resize_float(
                        mob_hw_img, vx0, vy0, cw, ch, MOB_W, MOB_H,
                        anti_alias=True,
                    ).convert("RGBA")
                    mob_aa_base_cache[ck] = canvas.copy()
            else:
                vx0, vy0, cw, ch = _act1_crop(
                    bw2, bh2,
                    (mb[0] + mb[2]) / (2.0 * omw),
                    (mb[1] + mb[3]) / (2.0 * omh),
                    msf,
                )
                canvas = (
                    mob_hw_img.crop((vx0, vy0, vx0 + cw, vy0 + ch))
                    .resize((MOB_W, MOB_H), Image.Resampling.LANCZOS)
                    .convert("RGBA")
                )
            msx, msy = bw2 / omw, bh2 / omh
            box_px = (
                (mb[0] * msx - vx0) / cw * MOB_W,
                (mb[1] * msy - vy0) / ch * MOB_H,
                (mb[2] * msx - vx0) / cw * MOB_W,
                (mb[3] * msy - vy0) / ch * MOB_H,
            )
            lx = (hw_cfg["mob_hw_led"][0] * msx - vx0) / cw * MOB_W
            ly = (hw_cfg["mob_hw_led"][1] * msy - vy0) / ch * MOB_H
        else:
            # Fallback slice-and-feather plate (not shipped):
            # the push-in zoom is deliberately ignored here.
            bw, bh = hw_img.size
            ow, oh = hw_cfg["orig_hw_size"]
            sx, sy = bw / ow, bh / oh
            mx0, mx1 = hw_cfg["mob_hw_x"]
            band = hw_img.crop((mx0 * sx, 0, mx1 * sx, bh))
            band_h = int(round(MOB_W * bh / ((mx1 - mx0) * sx)))
            band = band.resize(
                (MOB_W, band_h), Image.Resampling.LANCZOS
            ).convert("RGBA")
            top_y = (MOB_H - band_h) // 2 + 24
            # Smooth top/bottom alpha feather into blurred portrait room.
            fade = 68
            alpha_col = np.ones(band_h, dtype=np.float32) * 255.0
            alpha_col[:fade] = np.linspace(0.0, 255.0, fade)
            alpha_col[-fade:] = np.linspace(255.0, 0.0, fade)
            mask_arr = np.repeat(alpha_col[:, None], MOB_W, axis=1).astype(
                np.uint8
            )
            canvas = mob_bg.copy()
            canvas.paste(band, (0, top_y), Image.fromarray(mask_arr, mode="L"))
            hb = hw_cfg["hw_box"]
            cw_raw = mx1 - mx0
            box_px = (
                (hb[0] - mx0) / cw_raw * MOB_W,
                top_y + hb[1] / oh * band_h,
                (hb[2] - mx0) / cw_raw * MOB_W,
                top_y + hb[3] / oh * band_h,
            )
            lx = (hw_cfg["hw_led"][0] - mx0) / cw_raw * MOB_W
            ly = top_y + hw_cfg["hw_led"][1] / oh * band_h
        if led_glow > 0.02:
            canvas = _apply_box_glow(
                canvas, box_px, (lx, ly), led_glow, True,
                glow_style=str(
                    hw_cfg.get(
                        "mob_led_glow_style",
                        hw_cfg.get("led_glow_style", "halo"),
                    )
                ),
            )
        if cue_alpha > 0.02:
            canvas = _apply_device_cue(
                canvas,
                box_px,
                (lx, ly),
                (MOB_W + 100, 0, MOB_W + 200, 100),
                cue_alpha,
                pulse_t,
                is_mobile=True,
                line_p=line_p,
                border_p=border_p,
                fill_a=fill_a,
                label=label,
                scrim_alpha=int(hw_cfg.get("cue_scrim", 86)),
                bg_blur=float(hw_cfg.get("cue_blur", 0.0)),
                tone=str(hw_cfg.get("cue_tone", "light")),
                led_ripples=bool(
                    hw_cfg.get(
                        "mob_led_ripples",
                        hw_cfg.get("led_ripples", True),
                    )
                ),
                static_bg_key=(
                    f"{cfg['slug']}_hw_mob"
                    if mob_hw_img is not None
                    and mob_act1_breath == 0.0
                    else None
                ),
            )
        return canvas.convert("RGB")

    def comp_room_mob(
        zoom: float, screen_wake: float = 1.0, led_glow: float = 0.0
    ) -> Image.Image:
        bw, bh = mob_img.size
        ow, oh = cfg.get("orig_mob_size", (ORIG_MOB_W, ORIG_MOB_H))
        sx, sy = bw / float(ow), bh / float(oh)
        sx0_b, sy0_b = cfg["mob_scr"][0] * sx, cfg["mob_scr"][1] * sy
        sx1_b, sy1_b = cfg["mob_scr"][2] * sx, cfg["mob_scr"][3] * sy
        target_w = (sx1_b - sx0_b) + cfg["mob_pad_w"] * sx
        target_h = target_w * (MOB_H / MOB_W)
        scr_cx, scr_cy = (sx0_b + sx1_b) / 2.0, (sy0_b + sy1_b) / 2.0
        cur_w = bw + (target_w - bw) * zoom
        cur_h = bh + (target_h - bh) * zoom
        cur_cx = (bw / 2.0) + (scr_cx - bw / 2.0) * zoom
        cur_cy = (bh / 2.0) + (scr_cy - bh / 2.0) * zoom
        vx0, vy0 = cur_cx - cur_w / 2.0, cur_cy - cur_h / 2.0
        if smooth_zoom:
            ck = (
                "room_mob_aa",
                round(vx0, 4), round(vy0, 4),
                round(cur_w, 4), round(cur_h, 4),
            )
            cached_c = mob_aa_base_cache.get(ck)
            if cached_c is not None:
                crop = cached_c.copy()
            else:
                crop = _crop_resize_float(
                    mob_img, vx0, vy0, cur_w, cur_h, MOB_W, MOB_H,
                    anti_alias=True,
                ).convert("RGBA")
                mob_aa_base_cache[ck] = crop.copy()
            fdx0 = (sx0_b - vx0) / cur_w * MOB_W
            fdy0 = (sy0_b - vy0) / cur_h * MOB_H
            fdx1 = (sx1_b - vx0) / cur_w * MOB_W
            fdy1 = (sy1_b - vy0) / cur_h * MOB_H
            uw_f, uh_f = max(1.0, fdx1 - fdx0), max(1.0, fdy1 - fdy0)
            ui_sz = (
                max(1, int(round(uw_f))), max(1, int(round(uh_f)))
            )
            ui_s = desk_idle.resize(ui_sz, Image.Resampling.BICUBIC)
            if screen_wake < 0.999:
                sleep_img = _render_sleeping_screen(ui_sz)
                ui_s = Image.blend(
                    sleep_img,
                    ui_s,
                    ease_in_out_cubic(max(0.0, screen_wake)),
                )
            sa_x = uw_f / float(ui_sz[0])
            sa_y = uh_f / float(ui_sz[1])
            ui_layer = ui_s.transform(
                (MOB_W, MOB_H),
                Image.Transform.AFFINE,
                (sa_x, 0.0, -fdx0 * sa_x, 0.0, sa_y, -fdy0 * sa_y),
                resample=Image.Resampling.BICUBIC,
            )
            crop = Image.alpha_composite(crop, ui_layer)
        else:
            crop = (
                mob_img.crop((vx0, vy0, vx0 + cur_w, vy0 + cur_h))
                .resize((MOB_W, MOB_H), Image.Resampling.LANCZOS)
                .convert("RGBA")
            )
            dx0 = int(round((sx0_b - vx0) / cur_w * MOB_W))
            dy0 = int(round((sy0_b - vy0) / cur_h * MOB_H))
            dx1 = int(round((sx1_b - vx0) / cur_w * MOB_W))
            dy1 = int(round((sy1_b - vy0) / cur_h * MOB_H))
            ui_sz = (max(1, dx1 - dx0), max(1, dy1 - dy0))
            ui_s = desk_idle.resize(ui_sz, Image.Resampling.LANCZOS)
            if screen_wake < 0.999:
                sleep_img = _render_sleeping_screen(ui_sz)
                ui_s = Image.blend(
                    sleep_img,
                    ui_s,
                    ease_in_out_cubic(max(0.0, screen_wake)),
                )
            crop.paste(ui_s, (dx0, dy0), ui_s)
        if led_glow > 0.02:
            mbox = cfg["mob_box"]
            box_px = (
                (mbox[0] * sx - vx0) / cur_w * MOB_W,
                (mbox[1] * sy - vy0) / cur_h * MOB_H,
                (mbox[2] * sx - vx0) / cur_w * MOB_W,
                (mbox[3] * sy - vy0) / cur_h * MOB_H,
            )
            lx = (cfg["mob_led"][0] * sx - vx0) / cur_w * MOB_W
            ly = (cfg["mob_led"][1] * sy - vy0) / cur_h * MOB_H
            crop = _apply_box_glow(
                crop,
                box_px,
                (lx, ly),
                led_glow,
                True,
                glow_style=str(hw_cfg.get("led_glow_style", "halo")),
            )
        return crop.convert("RGB")

    # Mobile anti-aliased base-crop cache (smooth_zoom mobile scenes):
    # Base crops are pure functions of float crop window, pre-warmed
    # across 4 worker threads into `mob_aa_base_cache` in the main
    # thread so compositing below stays strictly sequential and
    # deterministic.
    mob_aa_base_cache = {}

    def _prewarm_mob_aa_crops(jobs):
        if not jobs:
            return
        with ThreadPoolExecutor(max_workers=4) as pool:
            imgs = list(pool.map(lambda jb: jb[1](), jobs))
        for (key, _), img in zip(jobs, imgs):
            mob_aa_base_cache[key] = img

    proc = _open_ffmpeg_writer(
        m_mp4, MOB_W, MOB_H, crf=hw_cfg.get("mob_crf", 20)
    )
    mf0 = comp_hw_mob(0.68, 1.0, 0.12, 0.0, 0.0, 0.0)
    mf0.save(m_poster, format="WEBP", quality=85, method=6)
    mf0.save(SCRATCH_DIR / f"{cfg['slug']}_ts_mob_0.png")
    comp_hw_mob(0.95, 1.0, 0.55, 1.0, 1.0, 1.0).save(
        SCRATCH_DIR / f"{cfg['slug']}_ts_mob_cue.png"
    )

    if smooth_zoom and mob_hw_img is not None:
        mb_a = hw_cfg["mob_hw_box"]
        omw_a, omh_a = hw_cfg["orig_mob_hw_size"]
        cx_f_a = (mb_a[0] + mb_a[2]) / (2.0 * omw_a)
        cy_f_a = (mb_a[1] + mb_a[3]) / (2.0 * omh_a)
        jobs_a = []
        for i in range(80):
            push_a = _act1_push_zoom(
                i, ACT1_PUSH_START_FRAME, ACT1_PUSH_END_FRAME
            )
            msf_a = 1.0 - mob_act1_breath * push_a
            vx, vy, cw, ch = _act1_mobile_smooth_crop(
                mob_hw_img.size[0], mob_hw_img.size[1],
                cx_f_a, cy_f_a, msf_a, push_a,
            )
            ck_a = (
                "hw_mob_aa",
                round(vx, 4), round(vy, 4),
                round(cw, 4), round(ch, 4),
            )
            def _make_hw_crop(vx=vx, vy=vy, cw=cw, ch=ch):
                return _crop_resize_float(
                    mob_hw_img, vx, vy, cw, ch, MOB_W, MOB_H,
                    anti_alias=True,
                ).convert("RGBA")
            jobs_a.append((ck_a, _make_hw_crop))
        _prewarm_mob_aa_crops(jobs_a)

    last_m1 = mf0
    for i in range(80):
        glow = _opening_glow(i, 80, style=pulse_style)
        ca, pt, lp, bp, fa = _cue_curve(i, 80)
        push = _act1_push_zoom(
            i, ACT1_PUSH_START_FRAME, ACT1_PUSH_END_FRAME
        )
        last_m1 = comp_hw_mob(glow, ca, pt, lp, bp, fa, zoom=push)
        _write_frames(proc, last_m1, 1)

    m_room_0 = comp_room_mob(0.0, 0.0)
    if smooth_zoom:
        if mob_aa_base_cache is not None:
            bwm, bhm = mob_img.size
            owm_a, ohm_a = cfg.get("orig_mob_size", (ORIG_MOB_W, ORIG_MOB_H))
            sx_a, sy_a = bwm / float(owm_a), bhm / float(ohm_a)
            sx0_a = cfg["mob_scr"][0] * sx_a
            sx1_a = cfg["mob_scr"][2] * sx_a
            sy0_a = cfg["mob_scr"][1] * sy_a
            sy1_a = cfg["mob_scr"][3] * sy_a
            tw_a = (sx1_a - sx0_a) + cfg["mob_pad_w"] * sx_a
            th_a = tw_a * (MOB_H / MOB_W)
            scx_a, scy_a = (sx0_a + sx1_a) / 2.0, (sy0_a + sy1_a) / 2.0
            jobs_r = []
            for k in range(1, 43):
                zr = smootherstep((k - 1) / 41.0)
                cwr = bwm + (tw_a - bwm) * zr
                chr_ = bhm + (th_a - bhm) * zr
                vx = (bwm / 2.0) + (scx_a - bwm / 2.0) * zr - cwr / 2.0
                vy = (bhm / 2.0) + (scy_a - bhm / 2.0) * zr - chr_ / 2.0
                ck_r = (
                    "room_mob_aa",
                    round(vx, 4), round(vy, 4),
                    round(cwr, 4), round(chr_, 4),
                )
                def _make_room_crop(vx=vx, vy=vy, cwr=cwr, chr_=chr_):
                    return _crop_resize_float(
                        mob_img, vx, vy, cwr, chr_, MOB_W, MOB_H,
                        anti_alias=True,
                    ).convert("RGBA")
                jobs_r.append((ck_r, _make_room_crop))
            _prewarm_mob_aa_crops(jobs_r)
        # Continuous mobile whip-pan (8 frames) + single smootherstep
        # glide (42 frames total = 16 + 26) into full-screen mobile UI.
        # Preserves exact total frame counts and blend-to-UI timing:
        for i in range(1, 9):
            wf = _whip_pan_continuous(last_m1, m_room_0, i, steps=8)
            if i == 4:
                wf.save(SCRATCH_DIR / f"{cfg['slug']}_ts_mob_whip.png")
            _write_frames(proc, wf, 1)

        for k in range(1, 43):
            # k = 1..16 corresponds to Act 2 wake (16f), 17..42 Act 3:
            # One single smootherstep curve from 0 -> 1 over 42 frames:
            z = smootherstep((k - 1) / 41.0)
            wake = min(1.0, k / 16.0)
            lg = (
                _single_brief_curve(k - 1, 0, 41, 12, 0.12)
                if pulse_style == "single_brief"
                else 0.0
            )
            base = comp_room_mob(z, wake, led_glow=lg)
            # Blend to crisp mobile UI on the same frames as legacy
            # loop (`t > 0.42` on frames 17..42 -> k >= 27):
            if k >= 27:
                t_equiv = (k - 16) / 26.0
                blend = min(1.0, (t_equiv - 0.42) / 0.52)
                base = Image.blend(
                    base, mob_idle_rgb, ease_in_out_cubic(blend)
                )
            if k == 12:
                base.save(SCRATCH_DIR / f"{cfg['slug']}_ts_mob_act2.png")
            _write_frames(proc, base, 1)
    else:
        for i in range(1, 9):
            wf = _whip_pan_frame(last_m1, m_room_0, i / 9.0, max_blur=72)
            if i == 4:
                wf.save(SCRATCH_DIR / f"{cfg['slug']}_ts_mob_whip.png")
            _write_frames(proc, wf, 1)

        for i in range(1, 17):
            t = i / 16.0
            lg = (
                _single_brief_curve(i - 1, 0, 41, 12, 0.22)
                if pulse_style == "single_brief"
                else 0.0
            )
            fr = comp_room_mob(0.03 * t, t, led_glow=lg)
            if i == 12:
                fr.save(SCRATCH_DIR / f"{cfg['slug']}_ts_mob_act2.png")
            _write_frames(proc, fr, 1)

        for i in range(1, 27):
            t = i / 26.0
            z = 0.03 + 0.97 * ease_in_out_cubic(t)
            lg = (
                _single_brief_curve(15 + i, 0, 41, 12, 0.22)
                if pulse_style == "single_brief"
                else 0.0
            )
            base = comp_room_mob(z, 1.0, led_glow=lg)
            if t > 0.42:
                blend = min(1.0, (t - 0.42) / 0.52)
                base = Image.blend(base, mob_idle_rgb, ease_in_out_cubic(blend))
            _write_frames(proc, base, 1)

    for cursor in (True, False):
        ui = render_scene_mobile_ui(
            cfg, mob_fonts, cursor_on=cursor, backdrop_bg=mob_bg
        )
        _write_frames(proc, ui, 3)
    idx = 0
    ui = mob_idle
    while idx < len(query):
        idx = min(len(query), idx + 3)
        ui = render_scene_mobile_ui(
            cfg, mob_fonts, typed_chars=idx, cursor_on=True, backdrop_bg=mob_bg
        )
        _write_frames(proc, ui, 1)
    _write_frames(proc, ui, 4)
    for step in range(4):
        ui = render_scene_mobile_ui(
            cfg,
            mob_fonts,
            submitted=True,
            thinking_step=step,
            backdrop_bg=mob_bg,
        )
        _write_frames(proc, ui, 3)
    for r in range(1, n_rows + 1):
        ui = render_scene_mobile_ui(
            cfg, mob_fonts, submitted=True, rows_shown=r, backdrop_bg=mob_bg
        )
        _write_frames(proc, ui, 5)
    ui_sum = render_scene_mobile_ui(
        cfg,
        mob_fonts,
        submitted=True,
        rows_shown=n_rows,
        show_summary=True,
        backdrop_bg=mob_bg,
    )
    _write_frames(proc, ui_sum, 10)
    ui_fu = ui_sum
    for a in (0.25, 0.55, 0.82, 1.0):
        ui_fu = render_scene_mobile_ui(
            cfg,
            mob_fonts,
            submitted=True,
            rows_shown=n_rows,
            show_summary=True,
            followups_alpha=a,
            backdrop_bg=mob_bg,
        )
        _write_frames(proc, ui_fu, 24 if a == 1.0 else 2)
    ui_fu.convert("RGB").save(SCRATCH_DIR / f"{cfg['slug']}_ts_mob_final.png")
    _finish_ffmpeg(proc, f"{scene_id}-twoshot-mobile")
    print(
        f"{scene_id} TwoShot Mobile MP4:  "
        f"{m_mp4.stat().st_size / 1024:.1f} KB | "
        f"Poster: {m_poster.stat().st_size / 1024:.1f} KB"
    )


def build_new_scene_videos(
    scene_id: str,
    desktop_only: bool = False,
    mobile_only: bool = False,
) -> None:
    """Encode QHD desktop 16:9 and mobile 9:16 MP4s + posters for a scene."""
    cfg = NEW_SCENES[scene_id]
    prefix = cfg["out_prefix"]
    desk_fonts = load_desktop_fonts()
    mob_fonts = load_mobile_fonts()
    hw_cfg = TWO_SHOT_SCENES.get(scene_id)
    if hw_cfg and (ASSETS_DIR / hw_cfg["hw_base"]).is_file():
        _build_two_shot_scene_videos(
            scene_id,
            cfg,
            hw_cfg,
            desk_fonts,
            mob_fonts,
            desktop_only=desktop_only,
            mobile_only=mobile_only,
        )
        return
    query = cfg["query"]
    n_rows = len(cfg["rows"])

    # Local helper using this scene's scaled screen rectangle and LED.
    def comp_desk(
        office,
        ui,
        zoom,
        led_glow=0.0,
        screen_wake=1.0,
        cue_alpha=0.0,
        pulse_t=0.0,
        line_p=1.0,
        border_p=1.0,
        fill_a=1.0,
    ):
        bw, bh = office.size
        ow, oh = cfg.get("orig_desk_size", (ORIG_DESK_W, ORIG_DESK_H))
        sx, sy = bw / float(ow), bh / float(oh)
        sx0_b = cfg["desk_scr"][0] * sx
        sy0_b = cfg["desk_scr"][1] * sy
        sx1_b = cfg["desk_scr"][2] * sx
        sy1_b = cfg["desk_scr"][3] * sy
        # Sweet-spot zoom leaves 23.0% top headroom and 17.0% bottom margin
        # so text stays crisp above the monitor bezel across desktop screens.
        scr_h = sy1_b - sy0_b
        target_h = scr_h / 0.60
        target_w = target_h * (OUT_DESK_W / OUT_DESK_H)
        scr_cx = (sx0_b + sx1_b) / 2.0
        target_cy = sy0_b + 0.270 * target_h
        cur_w = bw + (target_w - bw) * zoom
        cur_h = bh + (target_h - bh) * zoom
        cur_cx = (bw / 2.0) + (scr_cx - bw / 2.0) * zoom
        cur_cy = (bh / 2.0) + (target_cy - bh / 2.0) * zoom
        vx0, vy0 = cur_cx - cur_w / 2.0, cur_cy - cur_h / 2.0
        vx1, vy1 = cur_cx + cur_w / 2.0, cur_cy + cur_h / 2.0
        crop = (
            office.crop((vx0, vy0, vx1, vy1))
            .resize((OUT_DESK_W, OUT_DESK_H), Image.Resampling.LANCZOS)
            .filter(
                ImageFilter.UnsharpMask(radius=0.85, percent=42, threshold=2)
            )
            .convert("RGBA")
        )
        dx0 = int(round((sx0_b - vx0) / cur_w * OUT_DESK_W))
        dy0 = int(round((sy0_b - vy0) / cur_h * OUT_DESK_H))
        dx1 = int(round((sx1_b - vx0) / cur_w * OUT_DESK_W))
        dy1 = int(round((sy1_b - vy0) / cur_h * OUT_DESK_H))
        ui_sz = (max(1, dx1 - dx0), max(1, dy1 - dy0))
        ui_s = ui.resize(ui_sz, Image.Resampling.LANCZOS)
        if screen_wake < 0.999:
            sleep_img = _render_sleeping_screen(ui_sz)
            ui_s = Image.blend(
                sleep_img, ui_s, ease_in_out_cubic(max(0.0, screen_wake))
            )
        elif zoom < 0.85:
            sa = int(16 * (1.0 - zoom / 0.85))
            shn = Image.new("RGBA", ui_s.size, (0, 0, 0, 0))
            sw, sh = ui_s.size
            ImageDraw.Draw(shn).polygon(
                [(0, 0), (int(sw * 0.56), 0), (int(sw * 0.26), sh), (0, sh)],
                fill=(255, 255, 255, sa),
            )
            ui_s = Image.alpha_composite(ui_s, shn)
        crop.paste(ui_s, (dx0, dy0), ui_s)
        dbox = cfg["desk_box"]
        box_px = (
            (dbox[0] * sx - vx0) / cur_w * OUT_DESK_W,
            (dbox[1] * sy - vy0) / cur_h * OUT_DESK_H,
            (dbox[2] * sx - vx0) / cur_w * OUT_DESK_W,
            (dbox[3] * sy - vy0) / cur_h * OUT_DESK_H,
        )
        lx = (cfg["desk_led"][0] * sx - vx0) / cur_w * OUT_DESK_W
        ly = (cfg["desk_led"][1] * sy - vy0) / cur_h * OUT_DESK_H
        if led_glow > 0.02 and zoom < 0.45:
            eff = led_glow * (1.0 - zoom / 0.45)
            crop = _apply_box_glow(crop, box_px, (lx, ly), eff, is_mobile=False)
        if cue_alpha > 0.02 and zoom < 0.15:
            crop = _apply_device_cue(
                crop,
                box_px,
                (lx, ly),
                (dx0, dy0, dx1, dy1),
                cue_alpha,
                pulse_t,
                is_mobile=False,
                line_p=line_p,
                border_p=border_p,
                fill_a=fill_a,
            )
        return crop.convert("RGB")

    def comp_mob_wide(
        office,
        desk_ui,
        zoom,
        led_glow=0.0,
        screen_wake=1.0,
        cue_alpha=0.0,
        pulse_t=0.0,
        line_p=1.0,
        border_p=1.0,
        fill_a=1.0,
    ):
        bw, bh = office.size
        ow, oh = cfg.get("orig_mob_size", (ORIG_MOB_W, ORIG_MOB_H))
        sx, sy = bw / float(ow), bh / float(oh)
        sx0_b = cfg["mob_scr"][0] * sx
        sy0_b = cfg["mob_scr"][1] * sy
        sx1_b = cfg["mob_scr"][2] * sx
        sy1_b = cfg["mob_scr"][3] * sy
        target_w = (sx1_b - sx0_b) + cfg["mob_pad_w"] * sx
        target_h = target_w * (MOB_H / MOB_W)
        scr_cx, scr_cy = (sx0_b + sx1_b) / 2.0, (sy0_b + sy1_b) / 2.0
        cur_w = bw + (target_w - bw) * zoom
        cur_h = bh + (target_h - bh) * zoom
        cur_cx = (bw / 2.0) + (scr_cx - bw / 2.0) * zoom
        cur_cy = (bh / 2.0) + (scr_cy - bh / 2.0) * zoom
        vx0, vy0 = cur_cx - cur_w / 2.0, cur_cy - cur_h / 2.0
        vx1, vy1 = cur_cx + cur_w / 2.0, cur_cy + cur_h / 2.0
        crop = (
            office.crop((vx0, vy0, vx1, vy1))
            .resize((MOB_W, MOB_H), Image.Resampling.LANCZOS)
            .convert("RGBA")
        )
        dx0 = int(round((sx0_b - vx0) / cur_w * MOB_W))
        dy0 = int(round((sy0_b - vy0) / cur_h * MOB_H))
        dx1 = int(round((sx1_b - vx0) / cur_w * MOB_W))
        dy1 = int(round((sy1_b - vy0) / cur_h * MOB_H))
        ui_sz = (max(1, dx1 - dx0), max(1, dy1 - dy0))
        ui_s = desk_ui.resize(ui_sz, Image.Resampling.LANCZOS)
        if screen_wake < 0.999:
            sleep_img = _render_sleeping_screen(ui_sz)
            ui_s = Image.blend(
                sleep_img, ui_s, ease_in_out_cubic(max(0.0, screen_wake))
            )
        crop.paste(ui_s, (dx0, dy0), ui_s)
        mbox = cfg["mob_box"]
        box_px = (
            (mbox[0] * sx - vx0) / cur_w * MOB_W,
            (mbox[1] * sy - vy0) / cur_h * MOB_H,
            (mbox[2] * sx - vx0) / cur_w * MOB_W,
            (mbox[3] * sy - vy0) / cur_h * MOB_H,
        )
        lx = (cfg["mob_led"][0] * sx - vx0) / cur_w * MOB_W
        ly = (cfg["mob_led"][1] * sy - vy0) / cur_h * MOB_H
        if led_glow > 0.02 and zoom < 0.45:
            eff = led_glow * (1.0 - zoom / 0.45)
            crop = _apply_box_glow(crop, box_px, (lx, ly), eff, is_mobile=True)
        if cue_alpha > 0.02 and zoom < 0.15:
            crop = _apply_device_cue(
                crop,
                box_px,
                (lx, ly),
                (dx0, dy0, dx1, dy1),
                cue_alpha,
                pulse_t,
                is_mobile=True,
                line_p=line_p,
                border_p=border_p,
                fill_a=fill_a,
            )
        return crop.convert("RGB")

    # --- Desktop 16:9 (2560x1440 QHD) ---
    desk_img = Image.open(ASSETS_DIR / cfg["desk_base"]).convert("RGB")
    desk_idle = render_scene_desktop_ui(cfg, desk_fonts)
    if not mobile_only:
        d_mp4 = IMG_DIR / f"{prefix}-desktop.mp4"
        d_poster = IMG_DIR / f"{prefix}-poster-desktop.webp"
        desk_crf = 21 if scene_id == "hampstead-garden" else 20
        proc = _open_ffmpeg_writer(d_mp4, OUT_DESK_W, OUT_DESK_H, crf=desk_crf)
        f0 = comp_desk(
            desk_img, desk_idle, 0.0, 0.68, 0.0, 1.0, 0.12, 0.0, 0.0, 0.0
        )
        f0.save(d_poster, format="WEBP", quality=85, method=6)
        f0.save(SCRATCH_DIR / f"{cfg['slug']}_desk_wide.png")
        comp_desk(
            desk_img, desk_idle, 0.0, 0.90, 0.0, 1.0, 0.45, 1.0, 0.55, 0.55
        ).save(SCRATCH_DIR / f"{cfg['slug']}_desk_border_mid.png")
        comp_desk(
            desk_img, desk_idle, 0.0, 1.0, 0.0, 1.0, 0.60, 1.0, 1.0, 1.0
        ).save(SCRATCH_DIR / f"{cfg['slug']}_desk_cue_full.png")

        for i in range(54):
            glow = _opening_glow(i, 54)
            wake, cue_a, pulse_t, lp, bp, fa = _opening_wake_and_cue(i, 54)
            _write_frames(
                proc,
                comp_desk(
                    desk_img,
                    desk_idle,
                    0.0,
                    glow,
                    wake,
                    cue_a,
                    pulse_t,
                    lp,
                    bp,
                    fa,
                ),
                1,
            )
        for i in range(1, 37):
            z = ease_in_out_cubic(i / 36.0)
            _write_frames(proc, comp_desk(desk_img, desk_idle, z, 0.62), 1)
        for cursor in (True, False, True):
            ui = render_scene_desktop_ui(cfg, desk_fonts, cursor_on=cursor)
            _write_frames(proc, comp_desk(desk_img, ui, 1.0), 4)
        idx = 0
        ui = desk_idle
        while idx < len(query):
            idx = min(len(query), idx + 2)
            ui = render_scene_desktop_ui(
                cfg, desk_fonts, typed_chars=idx, cursor_on=True
            )
            _write_frames(proc, comp_desk(desk_img, ui, 1.0), 1)
        _write_frames(proc, comp_desk(desk_img, ui, 1.0), 8)
        for step in range(6):
            ui = render_scene_desktop_ui(
                cfg, desk_fonts, submitted=True, thinking_step=step
            )
            _write_frames(proc, comp_desk(desk_img, ui, 1.0), 4)
        for r in range(1, n_rows + 1):
            ui = render_scene_desktop_ui(
                cfg, desk_fonts, submitted=True, rows_shown=r
            )
            _write_frames(proc, comp_desk(desk_img, ui, 1.0), 6)
        ui_sum = render_scene_desktop_ui(
            cfg, desk_fonts, submitted=True, rows_shown=n_rows, show_summary=True
        )
        _write_frames(proc, comp_desk(desk_img, ui_sum, 1.0), 10)
        ui_fu = ui_sum
        for a in (0.25, 0.55, 0.82, 1.0):
            ui_fu = render_scene_desktop_ui(
                cfg,
                desk_fonts,
                submitted=True,
                rows_shown=n_rows,
                show_summary=True,
                followups_alpha=a,
            )
            _write_frames(
                proc, comp_desk(desk_img, ui_fu, 1.0), 18 if a == 1.0 else 2
            )
        comp_desk(desk_img, ui_fu, 1.0).save(
            SCRATCH_DIR / f"{cfg['slug']}_desk_final.png"
        )
        _finish_ffmpeg(proc, f"{scene_id}-desktop")
        print(
            f"{scene_id} Desktop MP4: {d_mp4.stat().st_size / 1024:.1f} KB | "
            f"Poster: {d_poster.stat().st_size / 1024:.1f} KB"
        )

    if desktop_only:
        return

    # --- Mobile 9:16 ---
    mob_img = Image.open(ASSETS_DIR / cfg["mob_base"]).convert("RGB")
    mob_idle = render_scene_mobile_ui(cfg, mob_fonts)
    mob_idle_rgb = mob_idle.convert("RGB")
    m_mp4 = IMG_DIR / f"{prefix}-mobile.mp4"
    m_poster = IMG_DIR / f"{prefix}-poster-mobile.webp"
    proc = _open_ffmpeg_writer(m_mp4, MOB_W, MOB_H)
    mf0 = comp_mob_wide(
        mob_img, desk_idle, 0.0, 0.68, 0.0, 1.0, 0.12, 0.0, 0.0, 0.0
    )
    mf0.save(m_poster, format="WEBP", quality=84, method=6)
    mf0.save(SCRATCH_DIR / f"{cfg['slug']}_mob_wide.png")
    comp_mob_wide(
        mob_img, desk_idle, 0.0, 1.0, 0.0, 1.0, 0.55, 1.0, 1.0, 1.0
    ).save(SCRATCH_DIR / f"{cfg['slug']}_mob_cue_full.png")

    for i in range(48):
        glow = _opening_glow(i, 48)
        wake, cue_a, pulse_t, lp, bp, fa = _opening_wake_and_cue(i, 48)
        _write_frames(
            proc,
            comp_mob_wide(
                mob_img,
                desk_idle,
                0.0,
                glow,
                wake,
                cue_a,
                pulse_t,
                lp,
                bp,
                fa,
            ),
            1,
        )
    for i in range(1, 35):
        t = i / 34.0
        z = ease_in_out_cubic(t)
        base = comp_mob_wide(mob_img, desk_idle, z, 0.62)
        if t > 0.45:
            blend = min(1.0, (t - 0.45) / 0.5)
            base = Image.blend(base, mob_idle_rgb, ease_in_out_cubic(blend))
        _write_frames(proc, base, 1)
    for cursor in (True, False, True):
        ui = render_scene_mobile_ui(cfg, mob_fonts, cursor_on=cursor)
        _write_frames(proc, ui, 4)
    idx = 0
    ui = mob_idle
    while idx < len(query):
        idx = min(len(query), idx + 2)
        ui = render_scene_mobile_ui(
            cfg, mob_fonts, typed_chars=idx, cursor_on=True
        )
        _write_frames(proc, ui, 1)
    _write_frames(proc, ui, 8)
    for step in range(6):
        ui = render_scene_mobile_ui(
            cfg, mob_fonts, submitted=True, thinking_step=step
        )
        _write_frames(proc, ui, 4)
    for r in range(1, n_rows + 1):
        ui = render_scene_mobile_ui(
            cfg, mob_fonts, submitted=True, rows_shown=r
        )
        _write_frames(proc, ui, 6)
    ui_sum = render_scene_mobile_ui(
        cfg, mob_fonts, submitted=True, rows_shown=n_rows, show_summary=True
    )
    _write_frames(proc, ui_sum, 10)
    ui_fu = ui_sum
    for a in (0.25, 0.55, 0.82, 1.0):
        ui_fu = render_scene_mobile_ui(
            cfg,
            mob_fonts,
            submitted=True,
            rows_shown=n_rows,
            show_summary=True,
            followups_alpha=a,
        )
        _write_frames(proc, ui_fu, 18 if a == 1.0 else 2)
    ui_fu.convert("RGB").save(SCRATCH_DIR / f"{cfg['slug']}_mob_final.png")
    _finish_ffmpeg(proc, f"{scene_id}-mobile")
    print(
        f"{scene_id} Mobile MP4:  {m_mp4.stat().st_size / 1024:.1f} KB | "
        f"Poster: {m_poster.stat().st_size / 1024:.1f} KB"
    )


def _decide_workers(cpu_count, load1, mem_available_kb,
                    requested, task_count):
    """Decide the scene-level worker count (pure, no I/O).

    Rules, in order: a single task always runs
    sequentially; an explicit ``requested`` count of 1
    or more is honoured as an operator override, capped
    by the task count; otherwise (``requested`` 0, the
    auto default) two workers are allowed only when the
    host has at least ``PAR_MIN_CPU`` cores, the load
    average is below ``PAR_LOAD_FRAC`` of the core
    count, and at least ``PAR_MIN_MEM_KB`` of memory is
    available, capped at ``PAR_JOBS_MAX_AUTO``.

    Args:
        cpu_count: Logical CPU count, or None/0 when
            unknown (treated as 0, so auto stays safe).
        load1: 1-minute load average.
        mem_available_kb: Available memory in kibibytes;
            0 when unreadable (auto then stays sequential).
        requested: Operator ``--jobs`` value (0 = auto).
        task_count: Number of scene tasks to run.

    Returns:
        Worker count between 1 and ``task_count``.
    """
    # Step 1: one task can never parallelise.
    if task_count <= 1:
        return 1
    # Step 2: explicit operator override, capped.
    if requested >= 1:
        return min(requested, task_count)
    # Step 3: auto gate on cores, load and memory.
    cpu = cpu_count or 0
    if (
        cpu >= PAR_MIN_CPU
        and load1 < cpu * PAR_LOAD_FRAC
        and mem_available_kb >= PAR_MIN_MEM_KB
    ):
        return min(PAR_JOBS_MAX_AUTO, task_count)
    return 1


def _read_mem_available_kb():
    """Read MemAvailable from /proc/meminfo, in kibibytes.

    Returns:
        Available memory in kibibytes, or 0 when the
        file or the field is missing or unparsable, so
        auto mode falls back to sequential work.
    """
    # Step 1: read the kernel memory summary.
    try:
        lines = Path("/proc/meminfo").read_text(
            encoding="utf-8"
        ).splitlines()
    except OSError:
        return 0
    # Step 2: find and parse the MemAvailable field.
    for line in lines:
        if line.startswith("MemAvailable:"):
            parts = line.split()
            if len(parts) >= 2:
                try:
                    return int(parts[1])
                except ValueError:
                    return 0
    return 0


def _scene_jobs(requested, task_count):
    """Read host resources and decide the worker count.

    This is the I/O wrapper around ``_decide_workers``:
    it samples CPU count, load average and available
    memory, applies the pure decision, and prints one
    decision line so operators can see why a full
    rebuild ran parallel or sequential.

    Args:
        requested: Operator ``--jobs`` value (0 = auto,
            1 or more = explicit worker override).
        task_count: Number of scene tasks to run.

    Returns:
        Worker count from ``_decide_workers``.
    """
    # Step 1: sample the host (guarding platforms
    # without load averages, treated as zero load).
    cpu = os.cpu_count() or 0
    try:
        load1 = os.getloadavg()[0]
    except (AttributeError, OSError):
        load1 = 0.0
    mem_kb = _read_mem_available_kb()
    # Step 2: decide and report with the live numbers.
    workers = _decide_workers(
        cpu, load1, mem_kb, requested, task_count
    )
    mem_gib = mem_kb / (1024 * 1024)
    if requested >= 1:
        print(
            f"[jobs] requested={requested} cpu={cpu} "
            f"load1={load1:.2f} "
            f"mem_available={mem_gib:.1f}GiB -> "
            f"workers={workers} (tasks={task_count})"
        )
    else:
        print(
            f"[jobs] auto: cpu={cpu} load1={load1:.2f} "
            f"mem_available={mem_gib:.1f}GiB -> "
            f"workers={workers} (tasks={task_count})"
        )
    return workers


def _build_scene_task(task, desktop_only, mobile_only):
    """Run one scene build (top-level, fork-picklable).

    Args:
        task: ``("city-office",)`` for the city scene
            (identical calls to the sequential path), or
            ``("new", scene_id)`` for a NEW_SCENES scene.
        desktop_only: Encode desktop outputs only.
        mobile_only: Encode mobile outputs only.

    Returns:
        None.  Raises whatever the build raises, for
        the parallel runner (or the caller, sequential)
        to report.
    """
    # Step 1: the city scene uses the city dispatchers,
    # which switch to the two-shot builder when its
    # hardware master exists (as in sequential runs).
    if task == ("city-office",):
        if not mobile_only:
            build_desktop_video()
        if not desktop_only:
            build_mobile_video()
        return
    # Step 2: a new-scene task encodes that one scene.
    build_new_scene_videos(
        task[1],
        desktop_only=desktop_only,
        mobile_only=mobile_only,
    )


def _run_scene_tasks(tasks, workers, desktop_only,
                     mobile_only):
    """Execute scene tasks in order, optionally in parallel.

    Sequential execution (``workers`` 1) calls the same
    in-process builders exactly as before.  Parallel
    execution forks a process pool whose workers inherit
    the already-set module globals (ASSETS_DIR,
    SCRATCH_DIR, FAST_ENCODE, IMG_DIR); that is safe
    because per-scene outputs are disjoint files
    (``hero-<prefix>-*``), so concurrent writes never
    touch the same path.  Two workers already
    oversubscribe the cores during burst phases because
    each scene internally uses 4-way thread pools plus
    x264 encoder threads; that trade-off is accepted
    and capped by ``_decide_workers``.

    Args:
        tasks: Ordered scene task tuples (see
            ``_build_scene_task``).
        workers: Scene-level worker count (1 = sequential).
        desktop_only: Encode desktop outputs only.
        mobile_only: Encode mobile outputs only.

    Returns:
        None on success.

    Exit behaviour:
        On any parallel task failure, pending futures
        are cancelled, the traceback is printed, the
        pool is shut down, and the process exits with
        status 1 — never a silent partial success.
        Sequential failures simply propagate, as before.
    """
    # Step 1: sequential path, identical to the
    # pre-parallel build order and calls.
    if workers <= 1:
        for task in tasks:
            started = time.time()
            _build_scene_task(
                task, desktop_only, mobile_only
            )
            elapsed = time.time() - started
            print(f"[jobs] done {task} in {elapsed:.1f}s")
        return
    # Step 2: fork the pool (globals already set by
    # main before this call, and inherited on fork).
    ctx = multiprocessing.get_context("fork")
    pool = ProcessPoolExecutor(
        max_workers=workers, mp_context=ctx
    )
    futures = []
    failed = False
    try:
        # Step 3: submit every task up front, then
        # collect results in submission order.
        for task in tasks:
            started = time.time()
            fut = pool.submit(
                _build_scene_task, task,
                desktop_only, mobile_only,
            )
            futures.append((fut, task, started))
        for fut, task, started in futures:
            fut.result()
            elapsed = time.time() - started
            print(f"[jobs] done {task} in {elapsed:.1f}s")
    except Exception:
        # Step 4: report, cancel what is still pending,
        # and remember to exit after shutdown below.
        traceback.print_exc()
        failed = True
        for fut, _task, _started in futures:
            fut.cancel()
        print("[jobs] FAILED: cancelling pending tasks",
              file=sys.stderr)
    finally:
        # Step 5: always shut the pool down cleanly
        # before any exit takes effect.
        pool.shutdown(wait=True, cancel_futures=True)
    if failed:
        sys.exit(1)


def main() -> None:
    """Build requested desktop 16:9 and mobile 9:16 hero MP4 openers."""
    global ASSETS_DIR, SCRATCH_DIR, FAST_ENCODE  # pylint: disable=global-statement
    parser = argparse.ArgumentParser(description="Build hero MP4 openers")
    parser.add_argument(
        "--scene",
        default="new",
        choices=["all", "new", "city-office"] + list(NEW_SCENES.keys()),
        help="Which scene(s) to encode (default: new)",
    )
    parser.add_argument(
        "--assets-dir",
        type=Path,
        default=DEFAULT_ASSETS_DIR,
        help="Directory holding 4x-upscaled master PNGs",
    )
    parser.add_argument(
        "--scratch-dir",
        type=Path,
        default=DEFAULT_SCRATCH_DIR,
        help="Directory for inspection PNG outputs",
    )
    parser.add_argument(
        "--desktop-only",
        action="store_true",
        help="Re-encode only 2560x1440 desktop MP4s and posters",
    )
    parser.add_argument(
        "--mobile-only",
        action="store_true",
        help="Re-encode only 540x960 mobile MP4s and posters",
    )
    parser.add_argument(
        "--fast",
        action="store_true",
        help="Use Intel VA-API hardware encoder (or veryfast) for drafts",
    )
    parser.add_argument(
        "--jobs",
        type=int,
        default=0,
        help="Scene-level parallelism for full rebuilds: "
        "0=auto (resource-checked, max 2), 1=sequential "
        "(default: 0)",
    )
    args = parser.parse_args()
    if args.jobs < 0:
        parser.error(
            "--jobs must be >= 0 (0=auto, 1=sequential)"
        )
    ASSETS_DIR = args.assets_dir.expanduser()
    SCRATCH_DIR = args.scratch_dir.expanduser()
    FAST_ENCODE = bool(args.fast)
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    SCRATCH_DIR.mkdir(parents=True, exist_ok=True)
    # Step 1: build the ordered scene task list,
    # preserving the historic output order (city first,
    # then the new scenes in declaration order).
    tasks = []
    if args.scene in ("all", "city-office"):
        tasks.append(("city-office",))
    if args.scene in ("all", "new"):
        for sid in NEW_SCENES:
            tasks.append(("new", sid))
    elif args.scene in NEW_SCENES:
        tasks.append(("new", args.scene))
    # Step 2: decide workers.  A single scene always
    # runs sequentially, whatever --jobs says; a full
    # rebuild asks the resource-checked decider.
    if len(tasks) == 1:
        print(
            f"[jobs] single scene ({args.scene}): "
            "sequential"
        )
        workers = 1
    else:
        workers = _scene_jobs(args.jobs, len(tasks))
    # Step 3: run the tasks (globals above are set
    # before any fork, so pool workers inherit them).
    _run_scene_tasks(
        tasks, workers,
        desktop_only=args.desktop_only,
        mobile_only=args.mobile_only,
    )


if __name__ == "__main__":
    main()
