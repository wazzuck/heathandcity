#!/usr/bin/env python3
"""
==============================================================================
FILE: scripts/hero_scenes.py
==============================================================================

PURPOSE:
Scene manifests and desktop/mobile UI renderers for the 4 additional London
Cinema Opener videos on heathandcity.com:
- canary-wharf-night:   Payment Fraud & Compliance Guardrails
- hampstead-garden:     Cited Private Lease Archive Search
- mayfair-evening:      Family Office 8am Priority Briefing
- harley-street-clinic: Private Medical Clinic Bundle & Fee Summary

INVARIANTS:
1. All addresses use .example domains; all phone numbers use Ofcom drama
   ranges (020 7946 0xxx).
2. Every comment wraps at or below 80 columns in British English.
3. Reuses colours, fonts, and vector drawing helpers from build_hero_demo.py.
4. Master filenames are relative to the assets directory passed to the CLI.
==============================================================================
"""

from typing import Dict, List, Optional, Tuple

from PIL import Image, ImageDraw, ImageFilter

# Shared colours extending the Warm Paper executive palette.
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
C_RED = (153, 27, 27)
C_RED_BG = (254, 242, 242)
C_RED_BORDER = (245, 180, 180)
C_AMBER = (146, 64, 14)
C_AMBER_BG = (255, 247, 237)

DESK_W, DESK_H = 1440, 810
UI_SCALE = 2
MOB_W, MOB_H = 540, 960


class ScaledDraw:
    """Thin Pillow ImageDraw wrapper scaling logical coords by a factor."""

    def __init__(self, img: Image.Image, scale: float = 1.0) -> None:
        self._d = ImageDraw.Draw(img)
        self.s = float(scale)

    def _sc(self, coords):
        if coords and isinstance(coords[0], (tuple, list)):
            return [(c[0] * self.s, c[1] * self.s) for c in coords]
        return [c * self.s for c in coords]

    def _sw(self, width: int) -> int:
        return max(1, int(round(width * self.s))) if width else 0

    def rectangle(self, xy, fill=None, outline=None, width=1):
        self._d.rectangle(
            self._sc(xy), fill=fill, outline=outline, width=self._sw(width)
        )

    def rounded_rectangle(
        self, xy, radius=0, fill=None, outline=None, width=1
    ):
        self._d.rounded_rectangle(
            self._sc(xy),
            radius=radius * self.s,
            fill=fill,
            outline=outline,
            width=self._sw(width),
        )

    def ellipse(self, xy, fill=None, outline=None, width=1):
        self._d.ellipse(
            self._sc(xy), fill=fill, outline=outline, width=self._sw(width)
        )

    def line(self, xy, fill=None, width=0):
        self._d.line(
            self._sc(xy), fill=fill, width=self._sw(width or 1)
        )

    def polygon(self, xy, fill=None, outline=None):
        self._d.polygon(self._sc(xy), fill=fill, outline=outline)

    def text(self, xy, text, fill=None, font=None):
        self._d.text((xy[0] * self.s, xy[1] * self.s), text, fill=fill, font=font)

    def textlength(self, text, font=None) -> float:
        return self._d.textlength(text, font=font) / self.s

NEW_SCENES: Dict[str, dict] = {
    "canary-wharf-night": {
        "slug": "canary-wharf",
        "layout": "guardrails",
        "desk_base": "canary_wharf_night_desktop_4x.png",
        "mob_base": "canary_wharf_night_mobile_4x.png",
        "orig_desk_size": (1344, 756),
        "orig_mob_size": (756, 1344),
        # Pair-matched Act 2 room on W3 background (turn 10 4K
        # upscale of turn 9, 1 Jan 2027). Logical 1344x756 coords
        # (native 4K master 5376x3024 scales by sx=4, sy=4).
        "desk_scr": (492.0, 329.0, 852.0, 553.5),
        "desk_box": (888.0, 511.5, 1149.25, 652.5),
        "desk_led": (1123.25, 554.34),
        # Pair-matched flat-frontal mobile Act 2 room (turn 8 of
        # canary-mobile-2027-01-01, 1 Jan 2027, 1530x2720 master;
        # logical 756x1344 coordinates).
        # Measured on relit Canary mobile Act 2 master
        # (canary-mob-bright-act2-2027-01-02 Turn 2, 2 Jan 2027):
        # inner screen rect and LED centroid on relit plate.
        "mob_scr": (70.40, 798.15, 437.49, 1007.43),
        "mob_box": (480.78, 940.31, 710.54, 1099.91),
        "mob_led": (685.13, 1002.75),
        "desk_pad_x": 96.0,
        "mob_pad_w": 28.0,
        "out_prefix": "hero-canary-wharf",
        "header_pill": "Guardrails Active",
        "recents": [
            ("Thames Maritime Alert", True),
            ("Lloyd's Binder Checks", False),
            ("Verified Vendor Master", False),
            ("Q4 Bank Exceptions", False),
            ("Partner Call-Back Log", False),
        ],
        "greeting": "Fraud guardrails active across every payment email.",
        "greeting_sub": "Vendor master, mail headers and tone verified locally.",
        "query": "Check the \u00a3184,500 bank change request from Thames Maritime Brokers",
        "searching": "Checking vendor master, headers & tone",
        "result_title": "QUARANTINED \u00b7 RISK SCORE 94 / 100",
        "result_sub": "Inbound payment change held automatically",
        "rows": [
            ("FAIL", "bad", "Lookalike domain", "thames-maritime-uk.example vs verified .example"),
            ("FAIL", "bad", "Reply-To mismatch", "clearing@offshore-remit-desk.example"),
            ("FAIL", "bad", "Unregistered bank", "00-00-99 / 00008417 differs from 2022 master"),
            ("FAIL", "bad", "Coercion cues", "Unreachable by phone \u00b7 settle before 15:00"),
        ],
        "summary_label": "MANDATORY CALL-BACK",
        "summary_text": "Verify via directory line 020 7946 0612",
        "followups": [
            ("Draft urgent alert for senior partner", True),
            ("Show verified vendor master history", False),
            ("Inspect Q4 payment exceptions", False),
        ],
        "placeholder_idle": "Ask about a supplier, payment or policy...",
        "placeholder_done": "Ask a follow-up about Thames Maritime...",
    },
    "hampstead-garden": {
        "slug": "hampstead-garden",
        "layout": "archive",
        "desk_base": "hampstead_garden_desktop_4x.png",
        "mob_base": "hampstead_garden_mobile_4x.png",
        "orig_desk_size": (1344, 756),
        "orig_mob_size": (756, 1344),
        # Pair-matched Hampstead Act 2 on new black-steel + plaster
        # room (turn10 of hampstead-door-frames-2027-01-01, 5440x3060;
        # logical 1344x756 coordinates). Keyboard + mouse in front.
        "desk_scr": (498.0, 333.0, 843.0, 529.0),
        "desk_box": (875.32, 528.53, 1048.43, 614.89),
        "desk_led": (1024.4, 584.4),
        "mob_scr": (108, 679, 646, 982),
        "mob_box": (476.2, 995.2, 610.0, 1080.1),
        "mob_led": (597.4, 1056.7),
        "desk_pad_x": 96.0,
        "mob_pad_w": 28.0,
        "out_prefix": "hero-hampstead-garden",
        "header_pill": "2,480 Local Files Indexed",
        "recents": [
            ("NW3 Lease Break Audit", True),
            ("Meridian Holdings Retainer", False),
            ("Fitzjohns Yard Counterpart", False),
            ("Belsize Mews Deeds", False),
            ("2027 Diary Deadlines", False),
        ],
        "greeting": "Ask anything across years of private documents.",
        "greeting_sub": "Leases, deeds and opinions cited to page & clause.",
        "query": "Find every break clause and rent review across our NW3 leases",
        "searching": "Searching local PDFs with exact citations",
        "result_title": "3 NW3 lease clauses cited verbatim from local vault:",
        "result_sub": "2,480 local PDFs searched \u00b7 zero cloud upload",
        "rows": [
            ("Lease_2022.pdf \u00b7 p.19 Cl.14.2", "ref", "18 Fitzjohns Yard", "Break 30 Sep 2027 \u00b7 Notice 31 Mar 2027"),
            ("Chambers_2023.pdf \u00b7 p.11 Cl.9.1", "ref", "44 Heath Street", "Rent review 29 Sep 2027 \u00b7 \u00a394,000 p.a."),
            ("Mews_Deed.pdf \u00b7 p.7 Cl.4.4", "ref", "7 Belsize Mews", "Rolling 6-mo break \u00b7 Next 30 Jun 2027"),
        ],
        "summary_label": "EARLIEST STRICT NOTICE",
        "summary_text": "31 March 2027 (6 months' written notice)",
        "followups": [
            ("Draft break notice reminder for Meridian Holdings", True),
            ("Check dilapidations & vacant possession terms", False),
            ("Export 2027 lease deadlines to Outlook", False),
        ],
        "placeholder_idle": "Search leases, contracts or client bundles...",
        "placeholder_done": "Ask a follow-up about NW3 leases...",
    },
    "mayfair-evening": {
        "slug": "mayfair-evening",
        "layout": "briefing",
        "desk_base": "mayfair_evening_desktop_4x.png",
        "mob_base": "mayfair_evening_mobile_4x.png",
        "orig_desk_size": (1344, 756),
        "orig_mob_size": (756, 1344),
        "desk_scr": (493, 288, 849, 490),
        "desk_box": (848, 514, 978, 577),
        "desk_led": (960.0, 544.0),
        "mob_scr": (192, 795, 563, 1004),
        "mob_box": (517, 1025, 631, 1089),
        "mob_led": (616.0, 1064.0),
        "desk_pad_x": 96.0,
        "mob_pad_w": 24.0,
        "out_prefix": "hero-mayfair-evening",
        "header_pill": "42 Routine Emails Filed",
        "recents": [
            ("08:00 Morning Briefing", True),
            ("Family Trust Liquidity", False),
            ("Belsize Gallery Endorsement", False),
            ("14 Willow Mews Chain", False),
            ("42 Routine Emails Filed", False),
        ],
        "greeting": "Good evening. Your calm morning briefing is ready.",
        "greeting_sub": "Urgent trust calls and deadlines surfaced before 08:00.",
        "query": "Prepare my 8am briefing across family trusts and overdue items",
        "searching": "Synthesising overnight inbox & trust ledger",
        "result_title": "Morning briefing (3 priority items \u00b7 42 routine filed):",
        "result_sub": "Drafts prepared locally awaiting sign-off",
        "rows": [
            ("P0", "bad", "Nordic Infra Fund IV \u2014 Capital Call", "\u20ac640,000 due Thu 14:00 \u00b7 Custodian check"),
            ("P1", "warn", "Belsize Gallery \u2014 Transit Endorsement", "\u00a3250k NSI Gold courier \u00b7 Alarm cert 15 Jan"),
            ("P1", "warn", "14 Willow Mews \u2014 Exchange Moved", "Brought forward to Thu 16:00 \u00b7 3 items due"),
        ],
        "summary_label": "HUMAN SIGN-OFF GATE",
        "summary_text": "3 Items Awaiting Sign-Off \u00b7 Nothing Sent Automatically",
        "followups": [
            ("Draft the \u20ac640,000 custodian instruction", True),
            ("Chase the 3 missing Willow Mews items", False),
            ("Summarise this week's trust liquidity", False),
        ],
        "placeholder_idle": "Ask for a briefing, draft or deadline...",
        "placeholder_done": "Ask a follow-up on tomorrow's briefing...",
    },
    "harley-street-clinic": {
        "slug": "harley-street",
        "layout": "briefing",
        "desk_base": "harley_street_clinic_desktop_4x.png",
        "mob_base": "harley_street_clinic_mobile_4x.png",
        "orig_desk_size": (1344, 756),
        "orig_mob_size": (756, 1344),
        "desk_scr": (471, 267, 872, 495),
        "desk_box": (877, 481, 956, 604),
        # Single clean round amber LED on the vertical metallic
        # trim strip on right side (cream panel blank; operator 2 Jan 2027).
        "desk_led": (947.6, 583.04),
        "mob_scr": (188, 724, 567, 942),
        "mob_box": (506, 961, 571, 1080),
        "mob_led": (564.28, 1067.93),
        "desk_pad_x": 112.0,
        "mob_pad_w": 24.0,
        "out_prefix": "hero-harley-street",
        "header_pill": "On-Site \u00b7 Clinic Vault",
        "recents": [
            ("Part 35 Bundle Chronology", True),
            ("Insurer Fee Reconciliation", False),
            ("GP Dictation Letters", False),
            ("Theatre List & Pre-Auth", False),
            ("Clinic Secretary Queue", False),
        ],
        "greeting": "Good morning, Doctor. Private clinic admin ready.",
        "greeting_sub": "Letters, bundles and insurer checks run strictly on-site.",
        "query": "Summarise the Part 35 bundle and flag unpaid insurer invoices",
        "searching": "Indexing local PDFs & remittance ledger",
        "result_title": "Private clinic summary (2,140-page bundle & Q4 fees):",
        "result_sub": "2,140 pages indexed locally \u00b7 zero cloud",
        "rows": [
            ("BUNDLE", "ref", "Part 35 Chronology \u2014 Mr Arthur Bramwell", "18 clinic dates extracted \u00b7 2 missing MRI reports"),
            ("FEE GAP", "bad", "Insurer Remittance Underpayment", "\u00a31,480 shortfall across 3 theatre codes (OPCS mismatch)"),
            ("LETTER", "warn", "GP Referral Reply \u2014 Dr Fiona MacLeod", "Draft staged for consultant sign-off \u00b7 6-week review"),
        ],
        "summary_label": "CALDICOTT & UK GDPR",
        "summary_text": "Zero Patient Data Leaves The Room \u00b7 Sign-Off Required",
        "followups": [
            ("Draft the insurer fee shortfall query", True),
            ("List the 2 missing MRI dates for solicitors", False),
            ("Prepare Dr MacLeod's clinic letter for sign-off", False),
        ],
        "placeholder_idle": "Ask about clinic bundles, letters or remittances...",
        "placeholder_done": "Ask a follow-up on Mr Bramwell or Q4 fees...",
    },
}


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


def _wrap_text(
    draw: ImageDraw.ImageDraw,
    text: str,
    font,
    max_width: float,
) -> List[str]:
    """Wrap text into lines fitting within max_width pixels."""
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


def _pill_colours(kind: str) -> Tuple[Tuple[int, int, int], Tuple[int, int, int]]:
    """Return (bg, fg) RGB colours for badge kind."""
    if kind == "bad":
        return C_RED_BG, C_RED
    if kind == "warn":
        return C_AMBER_BG, C_AMBER
    return C_GOLD_BG, C_GOLD


def render_scene_desktop_ui(
    cfg: dict,
    fonts: dict,
    typed_chars: int = 0,
    cursor_on: bool = False,
    submitted: bool = False,
    thinking_step: int = -1,
    rows_shown: int = 0,
    show_summary: bool = False,
    followups_alpha: float = 0.0,
) -> Image.Image:
    """Render a super-sampled 2880x1620 desktop UI customised to cfg."""
    img = Image.new(
        "RGBA", (DESK_W * UI_SCALE, DESK_H * UI_SCALE), C_BG + (255,)
    )
    draw = ScaledDraw(img, UI_SCALE)

    # 1. Left sidebar.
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
    ry = 192
    for label, active in cfg["recents"]:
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

    # 2. Header bar.
    main_x0 = sb_w + 2
    draw.rectangle([main_x0, 0, DESK_W, 69], fill=C_BG)
    draw.line([main_x0, 69, DESK_W, 69], fill=C_BORDER, width=2)
    draw.text(
        (main_x0 + 36, 22),
        "Private Practice Assistant",
        font=fonts["base_bold"],
        fill=C_INK,
    )
    pill_txt = cfg["header_pill"]
    pw = int(draw.textlength(pill_txt, font=fonts["xs"])) + 56
    pill_x0 = DESK_W - 33 - pw
    draw.rounded_rectangle(
        [pill_x0, 18, DESK_W - 33, 51],
        radius=16,
        fill=C_TEAL_BG,
        outline=(180, 215, 210),
        width=2,
    )
    draw.ellipse([pill_x0 + 15, 29, pill_x0 + 25, 39], fill=C_TEAL)
    draw.text((pill_x0 + 35, 24), pill_txt, font=fonts["xs"], fill=C_TEAL)

    content_x0 = main_x0 + 42
    content_x1 = DESK_W - 42
    content_w = content_x1 - content_x0
    query = cfg["query"]

    # 3. Idle greeting.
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
        gw = draw.textlength(cfg["greeting"], font=fonts["title"])
        draw.text(
            (content_x0 + (content_w - gw) / 2, cy + 12),
            cfg["greeting"],
            font=fonts["title"],
            fill=C_INK,
        )
        sw = draw.textlength(cfg["greeting_sub"], font=fonts["sm"])
        draw.text(
            (content_x0 + (content_w - sw) / 2, cy + 51),
            cfg["greeting_sub"],
            font=fonts["sm"],
            fill=C_MUTED,
        )

    # 4. Submitted conversation thread.
    if submitted:
        qw = draw.textlength(query, font=fonts["base_med"])
        bw = min(content_w - 30, int(qw) + 52)
        bx0 = content_x1 - bw
        by0, by1 = 88, 142
        draw.rounded_rectangle(
            [bx0, by0, content_x1, by1],
            radius=21,
            fill=C_USER_BUBBLE,
            outline=C_BORDER,
            width=2,
        )
        draw.text(
            (bx0 + 26, by0 + 14),
            query,
            font=fonts["base_med"],
            fill=C_INK,
        )

        ay0 = 162
        draw.ellipse([content_x0, ay0, content_x0 + 39, ay0 + 39], fill=C_TEAL)
        draw.text(
            (content_x0 + 11, ay0 + 10), "AI", font=fonts["xs"], fill=C_WHITE
        )

        ax0 = content_x0 + 57
        if thinking_step >= 0 and rows_shown == 0:
            dots = "." * ((thinking_step % 3) + 1)
            draw.text(
                (ax0, ay0 + 8),
                f"{cfg['searching']}{dots}",
                font=fonts["sm_med"],
                fill=C_MUTED,
            )
        elif rows_shown > 0:
            layout = cfg["layout"]
            ry = ay0
            if layout == "guardrails":
                # Crimson quarantine alert header bar.
                draw.rounded_rectangle(
                    [ax0, ry, content_x1, ry + 48],
                    radius=12,
                    fill=C_RED_BG,
                    outline=C_RED_BORDER,
                    width=2,
                )
                draw.ellipse([ax0 + 18, ry + 18, ax0 + 30, ry + 30], fill=C_RED)
                draw.text(
                    (ax0 + 42, ry + 12),
                    cfg["result_title"],
                    font=fonts["base_bold"],
                    fill=C_RED,
                )
                ry += 60
                row_h = 56
                row_gap = 8
            else:
                draw.text(
                    (ax0, ry + 6),
                    cfg["result_title"],
                    font=fonts["sm_bold"],
                    fill=C_INK,
                )
                ry += 44
                row_h = 68
                row_gap = 10

            for idx in range(rows_shown):
                badge, kind, title, detail = cfg["rows"][idx]
                p_bg, p_fg = _pill_colours(kind)
                draw.rounded_rectangle(
                    [ax0, ry, content_x1, ry + row_h],
                    radius=12,
                    fill=C_WHITE,
                    outline=C_BORDER,
                    width=2,
                )
                if layout == "archive":
                    # Top row: property title + right-aligned citation pill.
                    draw.text(
                        (ax0 + 20, ry + 10),
                        title,
                        font=fonts["base_bold"],
                        fill=C_INK,
                    )
                    bw_p = int(draw.textlength(badge, font=fonts["mono_xs"])) + 24
                    px0 = content_x1 - 18 - bw_p
                    draw.rounded_rectangle(
                        [px0, ry + 10, content_x1 - 18, ry + 34],
                        radius=8,
                        fill=p_bg,
                    )
                    draw.text(
                        (px0 + 12, ry + 14),
                        badge,
                        font=fonts["mono_xs"],
                        fill=p_fg,
                    )
                    draw.text(
                        (ax0 + 20, ry + 38),
                        detail,
                        font=fonts["sm"],
                        fill=C_TEXT,
                    )
                else:
                    # Dynamic badge pill width so multi-letter tags fit cleanly.
                    min_w = 74 if layout == "guardrails" else 56
                    bw_p = max(
                        min_w,
                        int(draw.textlength(badge, font=fonts["mono_xs"])) + 24,
                    )
                    by_p = ry + (row_h - 28) // 2
                    draw.rounded_rectangle(
                        [ax0 + 16, by_p, ax0 + 16 + bw_p, by_p + 28],
                        radius=14,
                        fill=p_bg,
                    )
                    tw_b = draw.textlength(badge, font=fonts["mono_xs"])
                    draw.text(
                        (ax0 + 16 + (bw_p - tw_b) / 2, by_p + 6),
                        badge,
                        font=fonts["mono_xs"],
                        fill=p_fg,
                    )
                    tx = ax0 + 30 + bw_p
                    if layout == "guardrails":
                        draw.text(
                            (tx, ry + 16),
                            f"{title}:",
                            font=fonts["sm_bold"],
                            fill=C_INK,
                        )
                        off = draw.textlength(
                            f"{title}:  ", font=fonts["sm_bold"]
                        )
                        draw.text(
                            (tx + off, ry + 16),
                            detail,
                            font=fonts["sm"],
                            fill=C_TEXT,
                        )
                    else:
                        draw.text(
                            (tx, ry + 11),
                            title,
                            font=fonts["base_bold"],
                            fill=C_INK,
                        )
                        draw.text(
                            (tx, ry + 39),
                            detail,
                            font=fonts["sm"],
                            fill=C_TEXT,
                        )
                ry += row_h + row_gap

            if show_summary:
                sum_h = 54
                draw.rounded_rectangle(
                    [ax0, ry + 2, content_x1, ry + 2 + sum_h],
                    radius=12,
                    fill=C_GOLD_BG,
                    outline=C_GOLD,
                    width=2,
                )
                draw.text(
                    (ax0 + 20, ry + 19),
                    cfg["summary_label"],
                    font=fonts["mono_xs"],
                    fill=C_GOLD,
                )
                lbl_w = draw.textlength(
                    cfg["summary_label"] + "   ", font=fonts["mono_xs"]
                )
                draw.text(
                    (ax0 + 26 + lbl_w, ry + 16),
                    cfg["summary_text"],
                    font=fonts["base_bold"],
                    fill=C_INK,
                )
                ry += sum_h + 18

            if followups_alpha > 0.01:
                cl = Image.new(
                    "RGBA",
                    (DESK_W * UI_SCALE, DESK_H * UI_SCALE),
                    (0, 0, 0, 0),
                )
                cd = ScaledDraw(cl, UI_SCALE)
                fy = ry + 4
                cd.text(
                    (ax0, fy),
                    "SUGGESTED FOLLOW-UPS",
                    font=fonts["mono_xs"],
                    fill=C_MUTED,
                )
                fy += 28
                prim = cfg["followups"][0][0]
                pw_c = int(cd.textlength(prim, font=fonts["sm_bold"]))
                cd.rounded_rectangle(
                    [ax0, fy, ax0 + pw_c + 64, fy + 44],
                    radius=22,
                    fill=C_TEAL_BG,
                    outline=C_TEAL,
                    width=2,
                )
                _draw_sparkle(cd, ax0 + 26, fy + 22, 8.5, C_TEAL)
                cd.text(
                    (ax0 + 44, fy + 11),
                    prim,
                    font=fonts["sm_bold"],
                    fill=C_TEAL,
                )
                fy2 = fy + 54
                cx = ax0
                for lbl, _ in cfg["followups"][1:]:
                    lw = int(cd.textlength(lbl, font=fonts["sm_med"]))
                    cd.rounded_rectangle(
                        [cx, fy2, cx + lw + 58, fy2 + 40],
                        radius=20,
                        fill=C_WHITE,
                        outline=C_BORDER,
                        width=2,
                    )
                    _draw_arrow_right(cd, cx + 17, fy2 + 20, 13, C_MUTED, 2)
                    cd.text(
                        (cx + 39, fy2 + 9),
                        lbl,
                        font=fonts["sm_med"],
                        fill=C_TEXT,
                    )
                    cx += lw + 72

                if followups_alpha < 0.99:
                    alpha = cl.getchannel("A").point(
                        lambda p: int(p * followups_alpha)
                    )
                    cl.putalpha(alpha)
                img = Image.alpha_composite(img, cl)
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
        shown = query[:typed_chars]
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
        ph = cfg["placeholder_done"] if submitted else cfg["placeholder_idle"]
        draw.text(
            (content_x0 + 27, comp_y0 + 20),
            ph,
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
    draw.line([btn_cx, btn_cy + 9, btn_cx, btn_cy - 9], fill=C_WHITE, width=3)
    draw.line(
        [btn_cx - 7, btn_cy - 2, btn_cx, btn_cy - 9], fill=C_WHITE, width=3
    )
    draw.line(
        [btn_cx + 7, btn_cy - 2, btn_cx, btn_cy - 9], fill=C_WHITE, width=3
    )
    return img


def render_scene_mobile_ui(
    cfg: dict,
    fonts: dict,
    typed_chars: int = 0,
    cursor_on: bool = False,
    submitted: bool = False,
    thinking_step: int = -1,
    rows_shown: int = 0,
    show_summary: bool = False,
    followups_alpha: float = 0.0,
    backdrop_bg: Optional[Image.Image] = None,
) -> Image.Image:
    """Render a crisp 540x960 portrait mobile UI customised to cfg."""
    pad_x, pad_top, pad_bot = 12, 108, 92
    uw, uh = MOB_W - 2 * pad_x, MOB_H - pad_top - pad_bot
    if backdrop_bg is not None:
        outer = backdrop_bg.convert("RGBA").resize((MOB_W, MOB_H))
    else:
        outer = Image.new("RGBA", (MOB_W, MOB_H), C_BEZEL + (255,))
    img = Image.new("RGBA", (uw, uh), C_BG + (255,))
    draw = ImageDraw.Draw(img)

    # 1. Top bar.
    draw.rectangle([0, 0, uw, 54], fill=C_SIDEBAR)
    draw.line([0, 54, uw, 54], fill=C_BORDER, width=2)
    draw.rounded_rectangle([14, 11, 44, 41], radius=7, fill=C_INK)
    draw.text((23, 16), "H", font=fonts["base_bold"], fill=(245, 217, 143))
    draw.text((54, 10), "Office AI", font=fonts["base_bold"], fill=C_INK)
    draw.text((54, 30), "Local Workstation", font=fonts["xs"], fill=C_MUTED)

    pill_x0 = uw - 156
    draw.rounded_rectangle(
        [pill_x0, 14, uw - 14, 40],
        radius=13,
        fill=C_TEAL_BG,
        outline=(180, 215, 210),
        width=1,
    )
    draw.ellipse([pill_x0 + 9, 23, pill_x0 + 17, 31], fill=C_TEAL)
    draw.text(
        (pill_x0 + 23, 19),
        "On-Site \u00b7 Private",
        font=fonts["xs"],
        fill=C_TEAL,
    )

    mx0, mx1 = 18, uw - 18
    mw = mx1 - mx0
    query = cfg["query"]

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
        gy = cy + 6
        for ln in _wrap_text(draw, cfg["greeting"], fonts["title"], mw - 18):
            lw = draw.textlength(ln, font=fonts["title"])
            draw.text(((uw - lw) / 2, gy), ln, font=fonts["title"], fill=C_INK)
            gy += 26
        gy += 8
        for ln in _wrap_text(draw, cfg["greeting_sub"], fonts["sm"], mw - 18):
            lw = draw.textlength(ln, font=fonts["sm"])
            draw.text(((uw - lw) / 2, gy), ln, font=fonts["sm"], fill=C_MUTED)
            gy += 20

    # 3. Submitted conversation with stacked cards.
    if submitted:
        q_lines = _wrap_text(draw, query, fonts["base_med"], mw - 42)
        bh = 16 + len(q_lines) * 21
        bx0 = mx0 + 18
        by0 = 64
        draw.rounded_rectangle(
            [bx0, by0, mx1, by0 + bh],
            radius=14,
            fill=C_USER_BUBBLE,
            outline=C_BORDER,
            width=1,
        )
        qy = by0 + 8
        for ln in q_lines:
            draw.text((bx0 + 13, qy), ln, font=fonts["base_med"], fill=C_INK)
            qy += 21

        ay = by0 + bh + 12
        draw.ellipse([mx0, ay, mx0 + 26, ay + 26], fill=C_TEAL)
        draw.text((mx0 + 6, ay + 5), "AI", font=fonts["xs"], fill=C_WHITE)

        if thinking_step >= 0 and rows_shown == 0:
            dots = "." * ((thinking_step % 3) + 1)
            draw.text(
                (mx0 + 36, ay + 4),
                f"{cfg['searching']}{dots}",
                font=fonts["sm_med"],
                fill=C_MUTED,
            )
        elif rows_shown > 0:
            layout = cfg["layout"]
            cy = ay + 36
            if layout == "guardrails":
                draw.rounded_rectangle(
                    [mx0, cy, mx1, cy + 38],
                    radius=10,
                    fill=C_RED_BG,
                    outline=C_RED_BORDER,
                    width=2,
                )
                draw.text(
                    (mx0 + 12, cy + 9),
                    cfg["result_title"],
                    font=fonts["sm_bold"],
                    fill=C_RED,
                )
                cy += 46
                card_h = 54
            else:
                draw.text(
                    (mx0 + 36, ay + 4),
                    cfg["result_sub"],
                    font=fonts["sm_bold"],
                    fill=C_INK,
                )
                card_h = 72 if layout == "archive" else 68

            for idx in range(rows_shown):
                badge, kind, title, detail = cfg["rows"][idx]
                p_bg, p_fg = _pill_colours(kind)
                draw.rounded_rectangle(
                    [mx0, cy, mx1, cy + card_h],
                    radius=10,
                    fill=C_WHITE,
                    outline=C_BORDER,
                    width=1,
                )
                if layout == "archive":
                    draw.text(
                        (mx0 + 12, cy + 8),
                        title,
                        font=fonts["base_bold"],
                        fill=C_INK,
                    )
                    draw.rounded_rectangle(
                        [mx0 + 12, cy + 31, mx0 + 12 + int(draw.textlength(badge, font=fonts["mono_xs"])) + 14, cy + 48],
                        radius=6,
                        fill=p_bg,
                    )
                    draw.text(
                        (mx0 + 19, cy + 33),
                        badge,
                        font=fonts["mono_xs"],
                        fill=p_fg,
                    )
                    draw.text(
                        (mx0 + 12, cy + 52),
                        detail,
                        font=fonts["xs"],
                        fill=C_TEXT,
                    )
                else:
                    min_w = 46 if layout == "guardrails" else 44
                    bw_p = max(
                        min_w,
                        int(draw.textlength(badge, font=fonts["mono_xs"])) + 16,
                    )
                    draw.rounded_rectangle(
                        [mx0 + 10, cy + 10, mx0 + 10 + bw_p, cy + 30],
                        radius=9,
                        fill=p_bg,
                    )
                    tw_b = draw.textlength(badge, font=fonts["mono_xs"])
                    draw.text(
                        (mx0 + 10 + (bw_p - tw_b) / 2, cy + 13),
                        badge,
                        font=fonts["mono_xs"],
                        fill=p_fg,
                    )
                    tx = mx0 + 18 + bw_p
                    draw.text(
                        (tx, cy + 10),
                        title,
                        font=fonts["sm_bold"],
                        fill=C_INK,
                    )
                    d_lines = _wrap_text(draw, detail, fonts["xs"], mx1 - tx - 10)
                    draw.text(
                        (tx, cy + 32),
                        d_lines[0],
                        font=fonts["xs"],
                        fill=C_TEXT,
                    )
                cy += card_h + 7

            if show_summary:
                sum_h = 56
                draw.rounded_rectangle(
                    [mx0, cy + 2, mx1, cy + 2 + sum_h],
                    radius=11,
                    fill=C_GOLD_BG,
                    outline=C_GOLD,
                    width=2,
                )
                draw.text(
                    (mx0 + 14, cy + 10),
                    cfg["summary_label"],
                    font=fonts["mono_xs"],
                    fill=C_GOLD,
                )
                draw.text(
                    (mx0 + 14, cy + 29),
                    cfg["summary_text"],
                    font=fonts["sm_bold"],
                    fill=C_INK,
                )
                cy += sum_h + 12

            if followups_alpha > 0.01:
                cl = Image.new("RGBA", (uw, uh), (0, 0, 0, 0))
                cd = ImageDraw.Draw(cl)
                cd.text(
                    (mx0, cy),
                    "SUGGESTED FOLLOW-UPS",
                    font=fonts["mono_xs"],
                    fill=C_MUTED,
                )
                cy += 18
                for lbl, is_prim in cfg["followups"]:
                    ch = 36 if is_prim else 32
                    if cy + ch > uh - 78:
                        break
                    fill_c = C_TEAL_BG if is_prim else C_WHITE
                    out_c = C_TEAL if is_prim else C_BORDER
                    txt_c = C_TEAL if is_prim else C_TEXT
                    fnt = fonts["sm_bold"] if is_prim else fonts["xs"]
                    cd.rounded_rectangle(
                        [mx0, cy, mx1, cy + ch],
                        radius=10,
                        fill=fill_c,
                        outline=out_c,
                        width=2 if is_prim else 1,
                    )
                    if is_prim:
                        _draw_sparkle(cd, mx0 + 17, cy + ch / 2, 6.0, C_TEAL)
                    else:
                        _draw_arrow_right(
                            cd, mx0 + 12, cy + ch / 2, 9, C_MUTED, 2
                        )
                    cd.text(
                        (mx0 + 30, cy + (ch - 16) // 2),
                        lbl,
                        font=fnt,
                        fill=txt_c,
                    )
                    cy += ch + 6

                if followups_alpha < 0.99:
                    alpha = cl.getchannel("A").point(
                        lambda p: int(p * followups_alpha)
                    )
                    cl.putalpha(alpha)
                img = Image.alpha_composite(img, cl)
                draw = ImageDraw.Draw(img)

    # 4. Bottom composer pill.
    comp_h = 58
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
        shown = query[:typed_chars]
        lines = _wrap_text(draw, shown, fonts["sm_med"], mw - 68)
        ty = comp_y0 + (8 if len(lines) > 1 else 19)
        for li, ln in enumerate(lines[:2]):
            draw.text((mx0 + 14, ty), ln, font=fonts["sm_med"], fill=C_INK)
            if li == len(lines[:2]) - 1 and cursor_on:
                tw = draw.textlength(ln, font=fonts["sm_med"])
                cx = mx0 + 14 + tw + 2
                draw.line([cx, ty + 1, cx, ty + 18], fill=C_GOLD, width=2)
            ty += 19
    else:
        ph = cfg["placeholder_done"] if submitted else cfg["placeholder_idle"]
        draw.text((mx0 + 14, comp_y0 + 19), ph, font=fonts["xs"], fill=C_MUTED)

    btn_r = 15
    btn_cx, btn_cy = mx1 - 24, (comp_y0 + comp_y1) // 2
    btn_col = (
        C_GOLD if (typed_chars > 0 and not submitted) else (203, 213, 225)
    )
    draw.ellipse(
        [btn_cx - btn_r, btn_cy - btn_r, btn_cx + btn_r, btn_cy + btn_r],
        fill=btn_col,
    )
    draw.line([btn_cx, btn_cy + 6, btn_cx, btn_cy - 6], fill=C_WHITE, width=2)
    draw.line(
        [btn_cx - 5, btn_cy - 1, btn_cx, btn_cy - 6], fill=C_WHITE, width=2
    )
    draw.line(
        [btn_cx + 5, btn_cy - 1, btn_cx, btn_cy - 6], fill=C_WHITE, width=2
    )

    mask = Image.new("L", (uw, uh), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        [0, 0, uw - 1, uh - 1], radius=14, fill=255
    )
    if backdrop_bg is not None:
        # Soft elevation shadow so the Warm Paper card floats cleanly.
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
