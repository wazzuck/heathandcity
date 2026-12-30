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
from concurrent.futures import ThreadPoolExecutor
import math
import os
from pathlib import Path
import shutil
import subprocess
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

DESK_BASE_NAME = "city_office_desktop_4x.png"
MOB_BASE_NAME = "city_office_mobile_4x.png"
ORIG_DESK_W, ORIG_DESK_H = 1344.0, 756.0
ORIG_MOB_W, ORIG_MOB_H = 756.0, 1344.0

# Logical UI dimensions (DESK_W/H) and QHD output video dimensions.
FPS = 24
DESK_W, DESK_H = 1440, 810
OUT_DESK_W, OUT_DESK_H = 2560, 1440
MOB_W, MOB_H = 540, 960

# Measured inner monitor screen rectangles, device boxes, and LED coordinates.
DESK_SCR = (469, 258, 873, 491)
DESK_BOX = (916, 458, 1244, 567)
DESK_LED = (985.0, 537.5)
MOB_SCR = (101, 660, 441, 857)
MOB_BOX = (473, 822, 734, 931)
MOB_LED = (521.2, 906.8)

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
TWO_SHOT_SCENES = {
    "city-office": {
        "hw_base": "city_office_hw_hero_4x.png",
        "orig_hw_size": (1344.0, 756.0),
        "hw_box": (389.0, 344.0, 954.0, 526.0),
        "hw_led": (445.7, 464.0),
        "hw_label": "LOCAL AI \u00b7 OFFLINE",
        "mob_hw_x": (336.0, 1008.0),
        # Native 9:16 portrait Act-1 hero removes blurred letterbox bands.
        "mob_hw_base": "city_office_hw_mob_4x.png",
        "orig_mob_hw_size": (756.0, 1344.0),
        "mob_hw_box": (122.0, 785.0, 636.0, 974.0),
        "mob_hw_led": (176.2, 917.4),
        "act1_breath": 0.0,
        "cue_tone": "light",
        "cue_scrim": 195,
        "cue_blur": 14.0,
        "desk_crf": 24,
        "mob_crf": 20,
    },
    "canary-wharf-night": {
        "hw_base": "canary_wharf_night_hw_hero_4x.png",
        "orig_hw_size": (1344.0, 756.0),
        "hw_box": (502.0, 460.0, 842.0, 660.0),
        "hw_led": (695.0, 589.0),
        "hw_label": "LOCAL AI \u00b7 OFFLINE",
        "mob_hw_x": (392.0, 952.0),
        "act1_breath": 0.0,
        "cue_tone": "light",
        "cue_scrim": 225,
        "cue_blur": 14.0,
        "desk_crf": 21,
        "mob_crf": 20,
    },
    "hampstead-garden": {
        "hw_base": "hampstead_garden_hw_hero_4x.png",
        "orig_hw_size": (1344.0, 756.0),
        "hw_box": (522.0, 542.0, 824.0, 658.0),
        "hw_led": (806.0, 604.0),
        "hw_label": "LOCAL AI \u00b7 OFFLINE",
        "mob_hw_x": (412.0, 934.0),
        "act1_breath": 0.0,
        "cue_tone": "light",
        "cue_scrim": 185,
        "cue_blur": 11.0,
        "desk_crf": 24,
        "mob_crf": 20,
    },
    "mayfair-evening": {
        "hw_base": "mayfair_evening_hw_hero_4x.png",
        "orig_hw_size": (1344.0, 756.0),
        "hw_box": (426.0, 412.0, 932.0, 628.0),
        "hw_led": (882.0, 484.0),
        "hw_label": "LOCAL AI \u00b7 OFFLINE",
        # Mobile full-width sculptural crop (x0, x1) feathered into room.
        "mob_hw_x": (300.0, 1058.0),
        "cue_tone": "light",
        "cue_scrim": 115,
        "cue_blur": 4.0,
        "desk_crf": 22,
        "mob_crf": 20,
    },
    "harley-street-clinic": {
        "hw_base": "harley_street_clinic_hw_hero_4x.png",
        "orig_hw_size": (1344.0, 756.0),
        "hw_box": (570.0, 355.0, 772.0, 646.0),
        "hw_led": (756.0, 602.0),
        "hw_label": "LOCAL AI \u00b7 OFFLINE",
        "mob_hw_x": (431.0, 911.0),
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


def _opening_glow(frame_idx: int, total_frames: int) -> float:
    """Return a smooth double-swell amber attention curve (0.42 to 1.0)."""
    t = frame_idx / max(1, total_frames)
    # Two tasteful warm pulses starting at 0.50 on Frame 0 (matches poster).
    wave = 0.5 + 0.5 * math.sin(2.0 * math.pi * (2.0 * t))
    return 0.44 + 0.56 * wave


def _apply_box_glow(
    crop: Image.Image,
    box_px: Tuple[float, float, float, float],
    led_px: Tuple[float, float],
    intensity: float,
    is_mobile: bool = False,
) -> Image.Image:
    """Composite a photographic masked amber-gold glow around the AI box."""
    if intensity <= 0.02:
        return crop
    w, h = crop.size
    bx0, by0, bx1, by1 = box_px
    lx, ly = led_px
    if bx1 < 0 or bx0 > w or by1 < 0 or by0 > h:
        return crop

    # 1. Soft elliptical backlight halo masked out over the device face so
    #    silver, white, and black housings keep their true crisp finish.
    gs = (w / 1440.0) if not is_mobile else 1.0
    halo = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px = int(round((22 if not is_mobile else 15) * gs))
    py = int(round((18 if not is_mobile else 12) * gs))
    ImageDraw.Draw(halo).ellipse(
        [bx0 - px, by0 - py, bx1 + px, by1 + py],
        fill=(245, 162, 16, int(165 * intensity)),
    )
    halo = halo.filter(
        ImageFilter.GaussianBlur(
            radius=(36 if not is_mobile else 24) * gs
        )
    )
    cutout = Image.new("L", (w, h), 255)
    inset = int(round((4 if not is_mobile else 3) * gs))
    ImageDraw.Draw(cutout).rounded_rectangle(
        [bx0 + inset, by0 + inset, bx1 - inset, by1 - inset],
        radius=(10 if not is_mobile else 7) * gs,
        fill=0,
    )
    cutout = cutout.filter(
        ImageFilter.GaussianBlur(
            radius=(10 if not is_mobile else 7) * gs
        )
    )
    halo_a = halo.getchannel("A")
    halo.putalpha(ImageChops.multiply(halo_a, cutout))
    out = Image.alpha_composite(crop, halo)

    # 2. Warm under-glow desk-bounce pool strictly beneath the device base.
    bounce = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    bp = int(round((18 if not is_mobile else 12) * gs))
    bd = int(round((22 if not is_mobile else 15) * gs))
    bt = int(round((5 if not is_mobile else 4) * gs))
    ImageDraw.Draw(bounce).ellipse(
        [bx0 - bp, by1 - bt, bx1 + bp, by1 + bd],
        fill=(251, 182, 28, int(175 * intensity)),
    )
    bounce = bounce.filter(
        ImageFilter.GaussianBlur(
            radius=(14 if not is_mobile else 10) * gs
        )
    )
    desk_mask = Image.new("L", (w, h), 0)
    cut_y = by1 - int(round((3 if not is_mobile else 2) * gs))
    ImageDraw.Draw(desk_mask).rectangle([0, cut_y, w, h], fill=255)
    desk_mask = desk_mask.filter(ImageFilter.GaussianBlur(radius=4 * gs))
    bounce.putalpha(ImageChops.multiply(bounce.getchannel("A"), desk_mask))
    out = Image.alpha_composite(out, bounce)

    # 3. Radiant three-ring warm amber flare at the front power LED dot.
    if 0 <= lx < w and 0 <= ly < h:
        r_wide = (38 if not is_mobile else 26) * gs
        bloom = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(bloom).ellipse(
            [lx - r_wide, ly - r_wide, lx + r_wide, ly + r_wide],
            fill=(251, 178, 24, int(130 * intensity)),
        )
        bloom = bloom.filter(
            ImageFilter.GaussianBlur(
                radius=(14 if not is_mobile else 10) * gs
            )
        )
        out = Image.alpha_composite(out, bloom)

        r_mid = (14 if not is_mobile else 10) * gs
        mid = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(mid).ellipse(
            [lx - r_mid, ly - r_mid, lx + r_mid, ly + r_mid],
            fill=(255, 206, 72, int(230 * intensity)),
        )
        mid = mid.filter(
            ImageFilter.GaussianBlur(radius=(5 if not is_mobile else 4) * gs)
        )
        out = Image.alpha_composite(out, mid)

        r_core = (4 if not is_mobile else 3) * gs
        core = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        ImageDraw.Draw(core).ellipse(
            [lx - r_core, ly - r_core, lx + r_core, ly + r_core],
            fill=(255, 250, 224, int(255 * intensity)),
        )
        core = core.filter(ImageFilter.GaussianBlur(radius=1 * gs))
        out = Image.alpha_composite(out, core)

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

    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)

    # 1. Two slow expanding warm-gold concentric ripples at the front LED.
    ripple_layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    rd = ImageDraw.Draw(ripple_layer)
    max_r = (36.0 if not is_mobile else 26.0) * gs
    min_r = (6.0 if not is_mobile else 4.0) * gs
    ring_w = max(1, int(round((1.4 if not is_mobile else 1.2) * gs)))
    if 0 <= lx < w and 0 <= ly < h:
        for phase_off in (0.0, 0.5):
            pt = (pulse_t + phase_off) % 1.0
            rad = min_r + (max_r - min_r) * pt
            alpha_r = int(round(165 * (1.0 - pt) * (1.0 - pt)))
            if alpha_r > 4:
                rd.ellipse(
                    [lx - rad, ly - rad, lx + rad, ly + rad],
                    outline=(243, 210, 133, alpha_r),
                    width=ring_w,
                )
        ripple_layer = ripple_layer.filter(
            ImageFilter.GaussianBlur(radius=0.8 * gs)
        )
        overlay = Image.alpha_composite(overlay, ripple_layer)
        od = ImageDraw.Draw(overlay)

    # 2. Compute boxless editorial typography, stem, and baseline rule layout.
    label_text = label.upper()
    font_sz = int(round((16.5 * gs) if not is_mobile else 21.0))
    font_sz = max(9, font_sz)
    tracking = (0.20 if not is_mobile else 0.15) * font_sz
    fnt_1x = ImageFont.truetype(FONT_EDITORIAL, font_sz)
    text_w = _tracked_text_width(od, label_text, fnt_1x, tracking)
    # Measure uppercase cap bounds using letters only so middots do not shift
    # the vertical baseline alignment above the hairline rule.
    cap_bbox = od.textbbox((0, 0), "LOCALAI", font=fnt_1x)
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
    # Multiply mask by fill_a * cue_alpha so the patch returns to razor-sharp
    # as the callout fades out prior to the whip-pan.
    bokeh_eff = fill_a * cue_alpha
    if bokeh_eff > 0.01 and bg_blur > 0.1:
        b_pad_x = 30.0 * gs if not is_mobile else 26.0
        b_pad_y = 18.0 * gs if not is_mobile else 16.0
        b_blur = 22.0 * gs if not is_mobile else 20.0
        crop = crop.copy()
        roi_bg = crop.crop((rx0, ry0, rx1, ry1))
        blurred_bg = roi_bg.filter(ImageFilter.GaussianBlur(radius=bg_blur * gs))
        bmask = Image.new("L", (rw, rh), 0)
        bmd = ImageDraw.Draw(bmask)
        bmd.ellipse(
            [
                rule_x0 - b_pad_x - rx0,
                min(text_vis_y0, rule_y) - b_pad_y - ry0,
                rule_x1 + b_pad_x - rx0,
                max(text_vis_y1, rule_y) + b_pad_y - ry0,
            ],
            fill=255,
        )
        bmask = bmask.filter(ImageFilter.GaussianBlur(radius=b_blur))
        if bokeh_eff < 0.995:
            bmask = bmask.point(lambda p: int(round(p * bokeh_eff)))
        roi_comp = Image.composite(blurred_bg, roi_bg, bmask)
        crop.paste(roi_comp, (rx0, ry0))

    # 3. Dual-layer feathered atmospheric scrim (wide halo + soft cushion).
    if fill_a > 0.01 and scrim_alpha > 0:
        if is_dark:
            outer_rgb, inner_rgb = (238, 232, 220), (242, 237, 226)
            outer_mul, inner_mul = 0.65, 0.85
        else:
            outer_rgb, inner_rgb = (10, 13, 20), (10, 13, 20)
            outer_mul, inner_mul = 0.58, 0.78

        ell_y0 = min(text_vis_y0, rule_y)
        ell_y1 = max(text_vis_y1, rule_y)

        outer_roi = Image.new("RGBA", (rw, rh), (0, 0, 0, 0))
        osd = ImageDraw.Draw(outer_roi)
        osd.ellipse(
            [
                rule_x0 - s_pad_x - rx0,
                ell_y0 - s_pad_y - ry0,
                rule_x1 + s_pad_x - rx0,
                ell_y1 + s_pad_y - ry0,
            ],
            fill=(*outer_rgb, int(round(scrim_alpha * outer_mul * fill_a))),
        )
        outer_roi = outer_roi.filter(
            ImageFilter.GaussianBlur(radius=outer_blur)
        )
        overlay.alpha_composite(outer_roi, dest=(rx0, ry0))

        in_pad_x = 26.0 * gs if not is_mobile else 24.0
        in_pad_y = 13.0 * gs if not is_mobile else 12.0
        in_blur = 16.0 * gs if not is_mobile else 15.0
        inner_roi = Image.new("RGBA", (rw, rh), (0, 0, 0, 0))
        isd = ImageDraw.Draw(inner_roi)
        isd.ellipse(
            [
                rule_x0 - in_pad_x - rx0,
                ell_y0 - in_pad_y - ry0,
                rule_x1 + in_pad_x - rx0,
                ell_y1 + in_pad_y - ry0,
            ],
            fill=(*inner_rgb, int(round(scrim_alpha * inner_mul * fill_a))),
        )
        inner_roi = inner_roi.filter(ImageFilter.GaussianBlur(radius=in_blur))
        overlay.alpha_composite(inner_roi, dest=(rx0, ry0))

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
            overlay.alpha_composite(
                v_sh, dest=(rx0, ry0 + max(1, int(round(1.0 * gs))))
            )
        elif scrim_alpha > 0:
            v_alpha = vec_lo.getchannel("A").point(
                lambda p: int(round(p * 0.45))
            )
            v_sh = Image.new("RGBA", (rw, rh), (250, 247, 240, 0))
            v_sh.putalpha(v_alpha)
            v_sh = v_sh.filter(ImageFilter.GaussianBlur(radius=1.8 * gs))
            overlay.alpha_composite(v_sh, dest=(rx0, ry0))
    overlay.alpha_composite(vec_lo, dest=(rx0, ry0))

    # 5. Render tracked lettering at 4x ROI with optical shadow/halo.
    if fill_a > 0.01:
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

        if not is_dark:
            # Three-layer optical shadow matching .cinema-headline styling.
            for mul, rad, dy in (
                (0.92, 1.1, 0.5),
                (0.85, 3.2, 1.5),
                (0.55, 8.0, 2.5),
            ):
                t_alpha = txt_lo.getchannel("A").point(
                    lambda p, m=mul: int(round(p * m))
                )
                t_sh = Image.new("RGBA", (rw, rh), (8, 10, 16, 0))
                t_sh.putalpha(t_alpha)
                t_sh = t_sh.filter(ImageFilter.GaussianBlur(radius=rad * gs))
                overlay.alpha_composite(
                    t_sh, dest=(rx0, ry0 + int(round(dy * gs)))
                )
        else:
            # Subtle warm alabaster lift keeps slate ink crisp off plaster.
            lift_layers = (
                ((0.65, 1.6), (0.45, 4.5))
                if scrim_alpha > 0
                else ((0.35, 2.5),)
            )
            for mul, rad in lift_layers:
                t_alpha = txt_lo.getchannel("A").point(
                    lambda p, m=mul: int(round(p * m))
                )
                t_sh = Image.new("RGBA", (rw, rh), (248, 244, 236, 0))
                t_sh.putalpha(t_alpha)
                t_sh = t_sh.filter(ImageFilter.GaussianBlur(radius=rad * gs))
                overlay.alpha_composite(t_sh, dest=(rx0, ry0))

        overlay.alpha_composite(txt_lo, dest=(rx0, ry0))

    if cue_alpha < 0.995:
        scaled_a = overlay.getchannel("A").point(
            lambda p: int(round(p * cue_alpha))
        )
        overlay.putalpha(scaled_a)

    return Image.alpha_composite(crop, overlay)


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


def _write_frames(
    proc: subprocess.Popen, frame: Image.Image, count: int
) -> None:
    """Write count identical RGB frame bytes into ffmpeg stdin."""
    raw = frame.convert("RGB").tobytes()
    assert proc.stdin is not None
    for _ in range(count):
        proc.stdin.write(raw)


def _finish_ffmpeg(proc: subprocess.Popen, label: str) -> None:
    """Close stdin and fail loudly if ffmpeg returns non-zero."""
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
    hw_desk_static = (
        hw_img.resize(
            (OUT_DESK_W, OUT_DESK_H), Image.Resampling.LANCZOS
        ).convert("RGBA")
        if hw_breath == 0.0
        else None
    )
    mob_hw_static = (
        mob_hw_img.resize((MOB_W, MOB_H), Image.Resampling.LANCZOS).convert(
            "RGBA"
        )
        if mob_hw_img is not None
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
            cw, ch = bw * scale, bh * scale
            cx = bw / 2.0
            cy = bh * (0.50 + (0.015 * hw_breath / 0.04) * zoom)
            vx0, vy0 = cx - cw / 2.0, cy - ch / 2.0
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
        crop.paste(ui_s, (dx0, dy0), ui_s)
        return crop.convert("RGB")

    # --- Desktop 16:9 ---
    if not mobile_only:
        d_mp4 = IMG_DIR / "hero-office-desktop.mp4"
        d_poster = IMG_DIR / "hero-office-poster-desktop.webp"
        proc = _open_ffmpeg_writer(
            d_mp4, OUT_DESK_W, OUT_DESK_H, crf=hw_cfg.get("desk_crf", 21)
        )
        f0 = comp_hw_desk(0.0, 0.68, 1.0, 0.12, 0.0, 0.0, 0.0)
        f0.save(d_poster, format="WEBP", quality=85, method=6)
        f0.save(SCRATCH_DIR / "city_ts_desk_0.png")
        comp_hw_desk(0.5, 0.95, 1.0, 0.55, 1.0, 1.0, 1.0).save(
            SCRATCH_DIR / "city_ts_desk_cue.png"
        )
        # Frames 0..83: locked Act-1 appliance hold; callout fades by frame 82.
        last_a1 = f0
        for i in range(84):
            glow = _opening_glow(i, 84)
            ca, pt, lp, bp, fa = _cue_curve(i, 84)
            last_a1 = comp_hw_desk(i / 83.0, glow, ca, pt, lp, bp, fa)
            _write_frames(proc, last_a1, 1)
        # Frames 84..87: quiet micro-breath hold on clean hardware plate.
        last_a1.save(SCRATCH_DIR / "city_ts_desk_cut_before.png")
        _write_frames(proc, last_a1, 4)
        # Frame 88 (3.667 s): editorial straight cut to sleeping workstation.
        # Pre-warm static room bases (reused across hold, wake, and UI frames).
        room_desk_cache[(0.0, True)] = _build_room_desk_base(0.0, True)
        room_desk_cache[(1.0, True)] = _build_room_desk_base(1.0, True)
        # Frames 88..95: still room hold with warm Mini-PC LED recognition.
        r_hold = comp_room_desk(
            desk_idle, 0.0, 0.0, sharpen=True, box_glow=0.72
        )
        r_hold.save(SCRATCH_DIR / "city_ts_desk_cut_after.png")
        _write_frames(proc, r_hold, 8)
        # Frames 96..113: stationary monitor wake (zero zoom creep).
        for i in range(1, 19):
            t = i / 18.0
            led_handoff = 0.72 * max(0.0, 1.0 - 1.6 * t)
            fr = comp_room_desk(
                desk_idle, 0.0, t, sharpen=True, box_glow=led_handoff
            )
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
        for cursor in (True, False):
            ui = render_desktop_ui(desk_fonts, typed_chars=0, cursor_on=cursor)
            _write_frames(proc, comp_room_desk(ui, 1.0, 1.0), 3)
        idx = 0
        ui = desk_idle
        while idx < len(QUERY_TEXT):
            idx = min(len(QUERY_TEXT), idx + 3)
            ui = render_desktop_ui(
                desk_fonts, typed_chars=idx, cursor_on=True
            )
            _write_frames(proc, comp_room_desk(ui, 1.0, 1.0), 1)
        _write_frames(proc, comp_room_desk(ui, 1.0, 1.0), 4)
        for step in range(4):
            ui = render_desktop_ui(
                desk_fonts, submitted=True, thinking_step=step, rows_shown=0
            )
            _write_frames(proc, comp_room_desk(ui, 1.0, 1.0), 3)
        for r in range(1, len(REVENUE_ROWS) + 1):
            ui = render_desktop_ui(
                desk_fonts, submitted=True, rows_shown=r, show_total=False
            )
            _write_frames(proc, comp_room_desk(ui, 1.0, 1.0), 4)
        ui_tot = render_desktop_ui(
            desk_fonts,
            submitted=True,
            rows_shown=len(REVENUE_ROWS),
            show_total=True,
        )
        _write_frames(proc, comp_room_desk(ui_tot, 1.0, 1.0), 10)
        ui_fu = ui_tot
        for a in (0.25, 0.55, 0.82, 1.0):
            ui_fu = render_desktop_ui(
                desk_fonts,
                submitted=True,
                rows_shown=len(REVENUE_ROWS),
                show_total=True,
                followups_alpha=a,
            )
            _write_frames(
                proc, comp_room_desk(ui_fu, 1.0, 1.0), 24 if a == 1.0 else 2
            )
        comp_room_desk(ui_fu, 1.0, 1.0).save(
            SCRATCH_DIR / "city_ts_desk_final.png"
        )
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
    ) -> Image.Image:
        if mob_hw_static is not None:
            # Native full-bleed 9:16 portrait Act-1 plate (cached RGBA base).
            canvas = mob_hw_static.copy()
            omw, omh = hw_cfg["orig_mob_hw_size"]
            mb = hw_cfg["mob_hw_box"]
            box_px = (
                mb[0] / omw * MOB_W,
                mb[1] / omh * MOB_H,
                mb[2] / omw * MOB_W,
                mb[3] / omh * MOB_H,
            )
            lx = hw_cfg["mob_hw_led"][0] / omw * MOB_W
            ly = hw_cfg["mob_hw_led"][1] / omh * MOB_H
        else:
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
        crop.paste(ui_s, (dx0, dy0), ui_s)
        return crop.convert("RGB")

    proc = _open_ffmpeg_writer(
        m_mp4, MOB_W, MOB_H, crf=hw_cfg.get("mob_crf", 20)
    )
    mf0 = comp_hw_mob(0.68, 1.0, 0.12, 0.0, 0.0, 0.0)
    mf0.save(m_poster, format="WEBP", quality=85, method=6)
    mf0.save(SCRATCH_DIR / "city_ts_mob_0.png")
    comp_hw_mob(0.95, 1.0, 0.55, 1.0, 1.0, 1.0).save(
        SCRATCH_DIR / "city_ts_mob_cue.png"
    )
    # Frames 0..83: match desktop 84-frame Act-1 cadence identically.
    last_m1 = mf0
    for i in range(84):
        glow = _opening_glow(i, 84)
        ca, pt, lp, bp, fa = _cue_curve(i, 84)
        last_m1 = comp_hw_mob(glow, ca, pt, lp, bp, fa)
        _write_frames(proc, last_m1, 1)
    # Frames 84..87: quiet micro-breath hold on clean portrait plate.
    last_m1.save(SCRATCH_DIR / "city_ts_mob_cut_before.png")
    _write_frames(proc, last_m1, 4)
    # Frame 88 (3.667 s): editorial straight cut to sleeping workstation.
    room_mob_cache[0.0] = _build_room_mob_base(0.0)
    room_mob_cache[1.0] = _build_room_mob_base(1.0)
    # Frames 88..95: still room hold with warm Mini-PC LED recognition.
    m_hold = comp_room_mob(0.0, 0.0, box_glow=0.72)
    m_hold.save(SCRATCH_DIR / "city_ts_mob_cut_after.png")
    _write_frames(proc, m_hold, 8)
    # Frames 96..113: stationary monitor wake (zero zoom creep).
    for i in range(1, 19):
        t = i / 18.0
        led_handoff = 0.72 * max(0.0, 1.0 - 1.6 * t)
        fr = comp_room_mob(0.0, t, box_glow=led_handoff)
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
    ui_cur_on = render_mobile_ui(
        mob_fonts, typed_chars=0, cursor_on=True, backdrop_bg=mob_bg
    )
    _write_frames(proc, ui_cur_on, 2)
    idx = 0
    ui = mob_idle
    while idx < len(QUERY_TEXT):
        idx = min(len(QUERY_TEXT), idx + 3)
        ui = render_mobile_ui(
            mob_fonts, typed_chars=idx, cursor_on=True, backdrop_bg=mob_bg
        )
        _write_frames(proc, ui, 1)
    _write_frames(proc, ui, 4)
    for step in range(4):
        ui = render_mobile_ui(
            mob_fonts,
            submitted=True,
            thinking_step=step,
            rows_shown=0,
            backdrop_bg=mob_bg,
        )
        _write_frames(proc, ui, 3)
    for r in range(1, len(REVENUE_ROWS) + 1):
        ui = render_mobile_ui(
            mob_fonts,
            submitted=True,
            rows_shown=r,
            show_total=False,
            backdrop_bg=mob_bg,
        )
        _write_frames(proc, ui, 4)
    ui_tot = render_mobile_ui(
        mob_fonts,
        submitted=True,
        rows_shown=len(REVENUE_ROWS),
        show_total=True,
        backdrop_bg=mob_bg,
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
            backdrop_bg=mob_bg,
        )
        _write_frames(proc, ui_fu, 24 if a == 1.0 else 2)
    ui_fu.convert("RGB").save(SCRATCH_DIR / "city_ts_mob_final.png")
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
            cw, ch = bw * scale, bh * scale
            cx, cy = bw / 2.0, bh * (0.50 + 0.015 * zoom)
            vx0, vy0 = cx - cw / 2.0, cy - ch / 2.0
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
            )
        return crop.convert("RGB")

    # Helper: Act-2/3 full room desktop frame with motion-gated sharpening.
    def comp_room_desk(
        ui: Image.Image,
        zoom: float,
        screen_wake: float = 1.0,
        sharpen: bool = True,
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
        crop = desk_img.crop((vx0, vy0, vx0 + cur_w, vy0 + cur_h)).resize(
            (OUT_DESK_W, OUT_DESK_H), Image.Resampling.LANCZOS
        )
        if sharpen:
            crop = crop.filter(
                ImageFilter.UnsharpMask(radius=0.85, percent=42, threshold=2)
            )
        crop = crop.convert("RGBA")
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

        # 1. Act 1 (84f, 0.00-3.50s): calm hardware linger + breath.
        last_act1 = f0
        for i in range(84):
            glow = _opening_glow(i, 84)
            ca, pt, lp, bp, fa = _cue_curve(i, 84)
            last_act1 = comp_hw_desk(i / 83.0, glow, ca, pt, lp, bp, fa)
            _write_frames(proc, last_act1, 1)

        # 2. Directional 8-frame whip-pan (2.00-2.33s) into full room.
        room_start = comp_room_desk(desk_idle, 0.0, 0.0, sharpen=False)
        for i in range(1, 9):
            wf = _whip_pan_frame(last_act1, room_start, i / 9.0, max_blur=130)
            if i == 4:
                wf.save(SCRATCH_DIR / f"{cfg['slug']}_ts_desk_whip.png")
            _write_frames(proc, wf, 1)

        # 3. Act 2 (18f, 2.33-3.08s): full uncropped room + screen wake.
        for i in range(1, 19):
            t = i / 18.0
            fr = comp_room_desk(desk_idle, 0.04 * t, t, sharpen=(i >= 14))
            if i == 14:
                fr.save(SCRATCH_DIR / f"{cfg['slug']}_ts_desk_act2.png")
            _write_frames(proc, fr, 1)

        # 4. Act 3 (28f, 3.08-4.25s): single glide into 60% sweet-spot.
        for i in range(1, 29):
            z = 0.04 + 0.96 * ease_in_out_cubic(i / 28.0)
            _write_frames(
                proc, comp_room_desk(desk_idle, z, 1.0, sharpen=False), 1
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
    ) -> Image.Image:
        if mob_hw_img is not None:
            # Native full-bleed 9:16 portrait Act-1 plate (zero blur bands).
            canvas = mob_hw_img.resize(
                (MOB_W, MOB_H), Image.Resampling.LANCZOS
            ).convert("RGBA")
            omw, omh = hw_cfg["orig_mob_hw_size"]
            mb = hw_cfg["mob_hw_box"]
            box_px = (
                mb[0] / omw * MOB_W,
                mb[1] / omh * MOB_H,
                mb[2] / omw * MOB_W,
                mb[3] / omh * MOB_H,
            )
            lx = hw_cfg["mob_hw_led"][0] / omw * MOB_W
            ly = hw_cfg["mob_hw_led"][1] / omh * MOB_H
        else:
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
            )
        return canvas.convert("RGB")

    def comp_room_mob(zoom: float, screen_wake: float = 1.0) -> Image.Image:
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
                sleep_img, ui_s, ease_in_out_cubic(max(0.0, screen_wake))
            )
        crop.paste(ui_s, (dx0, dy0), ui_s)
        return crop.convert("RGB")

    proc = _open_ffmpeg_writer(
        m_mp4, MOB_W, MOB_H, crf=hw_cfg.get("mob_crf", 20)
    )
    mf0 = comp_hw_mob(0.68, 1.0, 0.12, 0.0, 0.0, 0.0)
    mf0.save(m_poster, format="WEBP", quality=85, method=6)
    mf0.save(SCRATCH_DIR / f"{cfg['slug']}_ts_mob_0.png")
    comp_hw_mob(0.95, 1.0, 0.55, 1.0, 1.0, 1.0).save(
        SCRATCH_DIR / f"{cfg['slug']}_ts_mob_cue.png"
    )

    last_m1 = mf0
    for i in range(80):
        glow = _opening_glow(i, 80)
        ca, pt, lp, bp, fa = _cue_curve(i, 80)
        last_m1 = comp_hw_mob(glow, ca, pt, lp, bp, fa)
        _write_frames(proc, last_m1, 1)

    m_room_0 = comp_room_mob(0.0, 0.0)
    for i in range(1, 9):
        wf = _whip_pan_frame(last_m1, m_room_0, i / 9.0, max_blur=72)
        if i == 4:
            wf.save(SCRATCH_DIR / f"{cfg['slug']}_ts_mob_whip.png")
        _write_frames(proc, wf, 1)

    for i in range(1, 17):
        t = i / 16.0
        fr = comp_room_mob(0.03 * t, t)
        if i == 12:
            fr.save(SCRATCH_DIR / f"{cfg['slug']}_ts_mob_act2.png")
        _write_frames(proc, fr, 1)

    for i in range(1, 27):
        t = i / 26.0
        z = 0.03 + 0.97 * ease_in_out_cubic(t)
        base = comp_room_mob(z, 1.0)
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
    args = parser.parse_args()
    ASSETS_DIR = args.assets_dir.expanduser()
    SCRATCH_DIR = args.scratch_dir.expanduser()
    FAST_ENCODE = bool(args.fast)
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    SCRATCH_DIR.mkdir(parents=True, exist_ok=True)
    if args.scene in ("all", "city-office"):
        if not args.mobile_only:
            build_desktop_video()
        if not args.desktop_only:
            build_mobile_video()
    if args.scene in ("all", "new"):
        for sid in NEW_SCENES:
            build_new_scene_videos(
                sid,
                desktop_only=args.desktop_only,
                mobile_only=args.mobile_only,
            )
    elif args.scene in NEW_SCENES:
        build_new_scene_videos(
            args.scene,
            desktop_only=args.desktop_only,
            mobile_only=args.mobile_only,
        )


if __name__ == "__main__":
    main()
