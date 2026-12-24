#!/usr/bin/env python3
"""
==============================================================================
FILE: scripts/build_og_card.py
==============================================================================

PURPOSE:
Generates the 1200x630 Open Graph and Twitter large-summary social preview card
(img/og-card.png) in the Warm Paper, Deep Oxford Navy, British Racing
Teal-Emerald, and Antique Gold design language of heathandcity.com.

INVARIANTS:
1. Requires Pillow (PIL) plus repository assets img/logo-square.png and
   img/HP_Z2_Mini_G1a_1_a6d77de7d7.jpg.
2. Output dimensions are strictly 1200x630 pixels.
3. Every comment wraps at or below 80 columns.
==============================================================================
"""

from pathlib import Path
import sys
from PIL import Image, ImageDraw, ImageFont

REPO_ROOT = Path(__file__).resolve().parent.parent
OUT_PATH = REPO_ROOT / "img" / "og-card.png"
LOGO_PATH = REPO_ROOT / "img" / "logo-square.png"
BOX_PATH = REPO_ROOT / "img" / "HP_Z2_Mini_G1a_1_a6d77de7d7.jpg"

W, H = 1200, 630
BG = (247, 245, 240)
NAVY = (30, 58, 138)
EMERALD = (17, 94, 89)
GOLD = (138, 93, 18)
INK = (15, 23, 42)
MUTED = (71, 85, 105)
WHITE = (255, 255, 255)
BORDER = (218, 212, 200)


def load_font(bold: bool, size: int) -> ImageFont.FreeTypeFont:
    """Load a clean sans-serif TrueType font with safe fallbacks."""
    candidates = (
        [
            "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        ]
        if bold
        else [
            "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        ]
    )
    for path in candidates:
        if Path(path).is_file():
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def main() -> int:
    """Compose and save the 1200x630 Open Graph preview image."""
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # 1. Top accent bar (Deep Oxford Navy + Antique Gold stripe).
    draw.rectangle([0, 0, W, 12], fill=NAVY)
    draw.rectangle([0, 12, 340, 18], fill=GOLD)

    # 2. Brand logo and header text.
    if LOGO_PATH.is_file():
        logo = Image.open(LOGO_PATH).convert("RGBA").resize((68, 68))
        img.paste(logo, (64, 58), logo)
    f_brand = load_font(True, 26)
    f_meta = load_font(False, 19)
    draw.text((148, 66), "Heath & City Technology Hampstead", fill=INK, font=f_brand)
    draw.text((148, 99), "NW3 · NW6 · NW8 · NW11 · N6 · Harley St · The City", fill=MUTED, font=f_meta)

    # 3. Emerald pill badge.
    f_badge = load_font(True, 18)
    draw.rounded_rectangle([64, 166, 444, 206], radius=20, fill=EMERALD)
    draw.text((88, 176), "100% AIR-GAPPED  ·  LONDON OFFICES", fill=WHITE, font=f_badge)

    # 4. Main headline and subtitle.
    f_h1 = load_font(True, 56)
    f_sub = load_font(False, 26)
    f_price = load_font(True, 25)
    draw.text((64, 232), "Private & Local AI", fill=INK, font=f_h1)
    draw.text((64, 298), "Consultancy London", fill=GOLD, font=f_h1)
    draw.text(
        (64, 386),
        "Quiet, on-premises systems installed in person\n"
        "on hardware owned outright by your practice.",
        fill=MUTED,
        font=f_sub,
        spacing=8,
    )

    # 5. Pricing anchor strip and domain footer.
    draw.line([(64, 486), (690, 486)], fill=BORDER, width=2)
    draw.text(
        (64, 508),
        "Typical first project: £5,000 – £10,000 + compact workstation",
        fill=NAVY,
        font=f_price,
    )
    f_url = load_font(True, 21)
    draw.text((64, 556), "heathandcity.com  ·  020 4520 9114", fill=EMERALD, font=f_url)

    # 6. Framed hardware photograph on the right.
    if BOX_PATH.is_file():
        box = Image.open(BOX_PATH).convert("RGB")
        target_w, target_h = 412, 340
        src_ratio = box.width / box.height
        dst_ratio = target_w / target_h
        if src_ratio > dst_ratio:
            new_w = int(box.height * dst_ratio)
            left = (box.width - new_w) // 2
            box = box.crop((left, 0, left + new_w, box.height))
        else:
            new_h = int(box.width / dst_ratio)
            top = (box.height - new_h) // 2
            box = box.crop((0, top, box.width, top + new_h))
        box = box.resize((target_w, target_h), Image.Resampling.LANCZOS)
        frame = (734, 152, 734 + target_w + 16, 152 + target_h + 16)
        draw.rounded_rectangle(frame, radius=18, fill=WHITE, outline=BORDER, width=2)
        img.paste(box, (742, 160))

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT_PATH, format="PNG", optimize=True)
    print(f"WROTE {OUT_PATH} ({img.size[0]}x{img.size[1]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
