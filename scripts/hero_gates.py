#!/usr/bin/env python3
"""Frozen, code-measured gates for hero plate candidates.

Implements docs/HERO_IMAGE_REPEATABLE_PROTOCOL.md section 6 and
the box-gate requirements recorded in
docs/HERO_IMAGE_CONSISTENCY_RULES.md section 13.8.8. Every
enabled formula and ROI here is frozen for a given gate-config
hash: changing any enabled threshold creates a new gate-config
version and invalidates comparisons against candidates
measured under an older version.

Default behaviour for legacy callers is unchanged (version
"1.0.0" defaults and hash preserved). Optional box, LED and
pose gates activate only when the corresponding keys are
supplied in a per-plate ``--config`` JSON file. Supplied JSON
config files are merged over ``DEFAULT_CONFIG`` so partial
overrides never raise ``KeyError``.

Usage
-----
    python3 scripts/hero_gates.py --candidate <img> \
        [--parent <approved_master>] [--config <json>]

Prints JSON with measured numbers, pass/fail per gate and the
hash of the effective merged gate configuration used. Exits 0
only if every enabled gate passes. Runs entirely offline.

Language: British Professional English.
"""

import argparse
import hashlib
import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

# Frozen default gate configuration (protocol section 6).
# Kept key-for-key identical to version 1.0.0 so unconfigured
# callers keep the exact legacy hash 51a8cd5e67c73448. Optional
# box, pose and LED gates read keys via cfg.get(...) and activate
# only when explicitly set in --config.
DEFAULT_CONFIG = {
    "version": "1.0.0",
    "top_band_roi": [0.0, 0.0, 1.0, 0.04],
    "top_band_lum_p95_max": 210.0,
    "top_band_frac_ge_240_max": 0.02,
    "bottom_lip_band_rows": 20,
    "bottom_lip_ref_offset_rows": [40, 60],
    "bottom_lip_min_ratio": 0.85,
    "text_zone_roi": None,  # set per plate, e.g. [0.4, 0.6, 0.6, 0.66]
    "text_zone_lum_p95_max": 130.0,
    "text_zone_edge_density_max": 0.06,
    "box_target_roi": None,  # optional normalised search ROI [x0,y0,x1,y1]
    "box_tolerance_px": 0.03,  # legacy key kept for hash stability
    "protected_l1_threshold": 20,
    "protected_unchanged_min": 0.99,
    "line_match_tol_px": 5.0,
    "line_match_min_fraction": 0.90,
    "orb_median_disp_px_max": 2.0,
}

# Optional keys recognised by box_geometry_gate (validated so
# a typo in a config file fails loudly instead of passing).
OPTIONAL_BOX_KEYS = (
    "box_target_roi",
    "box_target",
    "pose_front_share_range",
    "led_inside_box_required",
    "bottom_lip_inner_min_ratio",
    "bottom_lip_scan_rows",
    "facade_parity",
    "led_front_offset",
)


def merge_config(overrides=None):
    """Return DEFAULT_CONFIG merged with optional overrides.

    Shallow merge at the top level so a partial JSON file only
    overrides the keys it names while every other default
    remains present. Rejects unknown top-level keys with
    ValueError so typos never silently disable a gate. Never
    mutates DEFAULT_CONFIG.
    """
    cfg = dict(DEFAULT_CONFIG)
    if overrides:
        known = set(DEFAULT_CONFIG) | set(OPTIONAL_BOX_KEYS)
        unknown = set(overrides) - known
        if unknown:
            raise ValueError(
                f"Unknown hero_gates config keys: {sorted(unknown)}"
            )
        cfg.update(overrides)
    return cfg


def load_rgb(path):
    """Return an RGB float32 image array."""
    return np.asarray(Image.open(path).convert("RGB"), dtype=np.float32)


def luminance(rgb):
    """Rec.709 luminance on sRGB values — frozen definition."""
    return 0.2126 * rgb[..., 0] + 0.7152 * rgb[..., 1] + 0.0722 * rgb[..., 2]


def roi_pixels(rgb, box):
    """Crop a normalised [x0, y0, x1, y1] region."""
    h, w = rgb.shape[:2]
    x0, y0, x1, y1 = [
        int(round(v * s)) for v, s in zip(box, (w, h, w, h))
    ]
    return rgb[y0:y1, x0:x1], (x0, y0, x1, y1)


def roi_stats(rgb, box):
    """Percentile and edge-density statistics for a fixed ROI."""
    patch, _ = roi_pixels(rgb, box)
    lum = luminance(patch)
    edges = cv2.Canny(np.clip(lum, 0, 255).astype(np.uint8), 50, 150)
    return {
        "p50": round(float(np.percentile(lum, 50)), 2),
        "p95": round(float(np.percentile(lum, 95)), 2),
        "frac_ge_240": round(float((lum >= 240).mean()), 4),
        "edge_density": round(float((edges > 0).mean()), 4),
    }


def bottom_lip_check(rgb, cfg):
    """Compare bottom rows against desk wood above them.

    Legacy check compares the mean of the bottom `n` rows with
    the mean of reference rows `[h - r1, h - r0)`. Because a
    model can place a narrow dark lip band at rows `h-30..h-16`
    and repaint only the bottom 12 rows bright (which passed
    the mean ratio on `CAND_N1plusBox_v1`), an optional stricter
    check is available via `bottom_lip_inner_min_ratio` and
    `bottom_lip_scan_rows` in `cfg`: EVERY row inside the bottom
    `scan_rows` (default 40) must keep a mean luminance at least
    `inner_min_ratio` (recommended 0.75) of the clean reference
    band `[h - 52, h - 36)` — catching interior dark stripes
    without touching the `1.0.0` default behaviour.
    """
    h = rgb.shape[0]
    n = cfg["bottom_lip_band_rows"]
    r0, r1 = cfg["bottom_lip_ref_offset_rows"]
    lum = luminance(rgb)
    bottom = float(lum[h - n:].mean())
    ref = float(lum[h - r1:h - r0].mean())
    ratio = bottom / max(ref, 1.0)
    out = {
        "bottom_mean": round(bottom, 2),
        "ref_mean": round(ref, 2),
        "ratio": round(ratio, 3),
        "pass": ratio >= cfg["bottom_lip_min_ratio"],
    }
    if cfg.get("bottom_lip_inner_min_ratio") is not None:
        scan = int(cfg.get("bottom_lip_scan_rows") or 40)
        ir0, ir1 = 52, 36
        iref = float(lum[h - ir0:h - ir1].mean())
        rows_l = lum[h - scan:].mean(axis=1)
        # Use a moving mean scaled to scan_rows so natural wood
        # grain streaks (1–3 logical rows, ~12–14 px at 4K) never
        # trip the lip gate while a real apron or bevel band
        # (8–25 logical rows) still fails at any master scale.
        k = max(5, int(round(scan * 0.12)) | 1)
        k = min(k, len(rows_l) if len(rows_l) % 2 == 1 else len(rows_l) - 1)
        k = max(1, k | 1)
        rows_sm = np.convolve(rows_l, np.ones(k) / k, mode="valid")
        min_row_mean = float(rows_sm.min())
        min_rel = min_row_mean / max(iref, 1.0)
        inner_min = float(cfg["bottom_lip_inner_min_ratio"])
        ok_inner = bool(min_rel >= inner_min)
        out.update({
            "inner_scan_rows": scan,
            "inner_ref_mean": round(iref, 2),
            "inner_min_row_mean": round(min_row_mean, 2),
            "inner_min_row_ratio": round(min_rel, 3),
            "pass": bool(out["pass"] and ok_inner),
        })
    return out


def protected_metrics(ref, cand, edit_mask_u8):
    """Non-regression metrics outside a dilated edit mask."""
    assert ref.shape == cand.shape, "Parent and candidate sizes differ"
    protected = (
        cv2.dilate(edit_mask_u8, np.ones((9, 9), np.uint8)) == 0
    )
    l1 = np.abs(ref - cand).sum(axis=2)
    gr = np.clip(luminance(ref), 0, 255).astype(np.uint8)
    gc = np.clip(luminance(cand), 0, 255).astype(np.uint8)
    er = (cv2.Canny(gr, 50, 150) > 0) & protected
    ec = (cv2.Canny(gc, 50, 150) > 0) & protected
    dice = 2.0 * (er & ec).sum() / max(1, int(er.sum() + ec.sum()))
    orb = cv2.ORB_create(2000)
    mask = (protected.astype(np.uint8) * 255)
    kp1, d1 = orb.detectAndCompute(gr, mask)
    kp2, d2 = orb.detectAndCompute(gc, mask)
    disp = []
    if d1 is not None and d2 is not None:
        for pair in cv2.BFMatcher(cv2.NORM_HAMMING).knnMatch(d1, d2, k=2):
            if len(pair) == 2 and pair[0].distance < 0.75 * pair[1].distance:
                p1 = np.array(kp1[pair[0].queryIdx].pt)
                p2 = np.array(kp2[pair[0].trainIdx].pt)
                disp.append(float(np.linalg.norm(p1 - p2)))
    disp_a = np.array(disp) if disp else np.array([0.0])
    return {
        "unchanged_ratio_l1_lt20": round(float((l1[protected] < 20).mean()), 5),
        "edge_dice_protected": round(float(dice), 4),
        "orb_median_disp_px": round(float(np.median(disp_a)), 2),
    }


def vertical_line_xs(rgb, roi, min_len_px=80):
    """Hough vertical line x positions inside a normalised ROI."""
    patch, (x0, y0, _, _) = roi_pixels(rgb, roi)
    u8 = np.clip(luminance(patch), 0, 255).astype(np.uint8)
    lines = cv2.HoughLinesP(
        cv2.Canny(u8, 50, 150), 1, np.pi / 180,
        threshold=60, minLineLength=min_len_px, maxLineGap=12,
    )
    xs = []
    if lines is not None:
        for a, b, c, d in lines.reshape(-1, 4):
            if abs(c - a) <= max(2, 0.05 * abs(d - b)):
                xs.append((a + c) / 2.0 + x0)
    clusters = []
    for x in sorted(xs):
        if clusters and x - clusters[-1][-1] <= 4:
            clusters[-1].append(x)
        else:
            clusters.append([x])
    return [round(float(np.median(c)), 1) for c in clusters]


def line_match_fraction(ref_xs, cand_xs, tol_px):
    """Symmetric fraction of line positions matching within tol_px."""
    def f(src, dst):
        if not src:
            return 1.0
        return float(np.mean([
            any(abs(s - d) <= tol_px for d in dst) for s in src
        ]))
    return round(f(ref_xs, cand_xs), 4), round(f(cand_xs, ref_xs), 4)


def config_hash(cfg):
    """Stable hash of the effective merged gate configuration."""
    raw = json.dumps(cfg, sort_keys=True).encode("utf-8")
    return hashlib.sha256(raw).hexdigest()[:16]


def measure_box_in_roi(rgb, search_roi):
    """Measure the cuboid bounding box, pose shares and LED point.

    Purpose: deterministic pixel measurement on a declared
    normalised search region (protocol section 6, rule 3), so
    gates never rely on visual-language-model estimates.
    Parameters:
        rgb: HxWx3 float32 RGB image array in sRGB 0..255.
        search_roi: [x0, y0, x1, y1] fractions of frame width
            and height that bracket the cuboid and avoid tall
            window mullions where possible. Width and height
            of the ROI must be large enough to contain the box
            with margin on all four sides.
    Returns: dict with logical-space (1344x756) ``bbox``, pixel
        space ``bbox_px``, shares (``w_pct``, ``h_pct``,
        ``cx_pct``, ``top_pct``, ``bottom_pct``), ``front_share``,
        ``side_share``, ``led_px`` and ``led_logical`` (estimated
        from local amber R-B excess on the front face) and
        ``led_inside_box``.
    Raises: ValueError if the ROI is degenerate or has no
        clear horizontal extent inside the frame.
    Side effects: none (pure array arithmetic).
    """
    h, w = rgb.shape[:2]
    x0 = int(round(search_roi[0] * w))
    y0 = int(round(search_roi[1] * h))
    x1 = int(round(search_roi[2] * w))
    y1 = int(round(search_roi[3] * h))
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(w, x1), min(h, y1)
    if x1 - x0 < 20 or y1 - y0 < 20:
        raise ValueError("box_target_roi is degenerate or empty")

    u8 = np.clip(rgb, 0, 255).astype(np.uint8)
    lab = cv2.cvtColor(u8, cv2.COLOR_RGB2LAB).astype(np.float32)
    L_chan = lab[..., 0]
    lum = luminance(rgb)
    gx = np.abs(cv2.Sobel(lum, cv2.CV_32F, 1, 0, ksize=3))
    gy = np.abs(cv2.Sobel(lum, cv2.CV_32F, 0, 1, ksize=3))
    bw_roi = x1 - x0
    cx_mid = 0.5 * (x0 + x1)
    bx0, bx1 = int(cx_mid - 0.2 * bw_roi), int(cx_mid + 0.2 * bw_roi)

    # Step 1: bottom contact from steepest upward L transition
    # from dark body (L ~20) to warmer, brighter walnut desk.
    L_col = L_chan[:, bx0:bx1].mean(axis=1)
    L_sm = cv2.GaussianBlur(
        L_col.reshape(-1, 1).astype(np.float32), (1, 5), 1.2
    ).ravel()
    dL = np.gradient(L_sm)
    blo, bhi = int(y0 + 0.35 * (y1 - y0)), y1
    by_edge = blo + int(np.argmax(dL[blo:bhi]))
    body_L = float(np.median(L_sm[max(0, by_edge - 18):max(1, by_edge - 8)]))
    desk_L = float(
        np.median(L_sm[min(h - 1, by_edge + 8):min(h, by_edge + 20)])
    )
    mid_L = body_L + 0.45 * (desk_L - body_L)
    cand_bot = [
        y for y in range(max(0, by_edge - 6), min(h, by_edge + 8))
        if L_sm[y] <= mid_L
    ]
    by = (max(cand_bot) + 1) if cand_bot else by_edge
    by = min(h, max(y0 + 10, by))

    # Step 2: outer left and right vertical edges from Sobel-x
    # maxima over clean body rows, well inside ROI bounds.
    ys0 = max(y0, int(by - 0.62 * max(1, by - y0)))
    ys1 = min(h, max(ys0 + 10, int(by - 14)))
    lx_lo, lx_hi = x0, max(x0 + 5, int(x0 + 0.42 * bw_roi))
    lx = lx_lo + int(np.argmax(gx[ys0:ys1, lx_lo:lx_hi].mean(axis=0)))
    rx_lo = int(x1 - 0.42 * bw_roi)
    rx_hi = min(x1, rx_lo + max(5, x1 - rx_lo))
    rx = rx_lo + int(np.argmax(gx[ys0:ys1, rx_lo:rx_hi].mean(axis=0)))
    if rx - lx < 10:
        raise ValueError("Box lateral edges could not be resolved")

    # Step 3: top lid edge from the strongest Sobel-y peak on
    # the FRONT lid line (where both left and right outer side
    # walls exist), then lid back edge slightly above it on the
    # sloping side-edge projection. Using outer-edge vertical
    # profiles prevents water ripples above the box being
    # mistaken for the lid.
    # Find top of continuous left/right vertical edges:
    # where outer side columns stop being stronger gradient
    # than background above them, or intersect Sobel-x envelope.
    tx0, tx1 = int(lx + 0.12 * (rx - lx)), int(lx + 0.72 * (rx - lx))
    gx_side = np.minimum(
        gx[:, lx:lx + 3].mean(axis=1),
        gx[:, max(lx + 3, rx - 3):max(rx, rx - 2) + 1].mean(axis=1),
    )
    # Horizontal lid-front edge: strong horizontal Sobel-y line
    # spanning at least 55% of the box width contiguously.
    row_grad = gy[:, tx0:tx1].mean(axis=1)
    # Restrict candidates to rows above midpoint of ROI height
    # and within the vertical span supported by side gradients.
    ty_lo, ty_hi = y0, max(y0 + 5, int(by - 0.45 * (by - y0)))
    # Prefer the lowest strong horizontal peak within 12% of
    # frame height above `by` (front top face edge), then walk
    # upward along the left/right side-edge slope to the lid's
    # highest (back) corner so full cuboid height is measured.
    band_lo = max(y0, by - int(0.45 * h))
    band_hi = max(band_lo + 5, by - int(0.12 * h))
    front_top = band_lo + int(np.argmax(row_grad[band_lo:band_hi]))
    # Side-edge outer vertices: on rows [front_top - 0.08*h, front_top],
    # locate left/right Sobel-x peaks near lx, rx and trace lid top.
    # Locate the top of the front face body (first row above the
    # base where mean L drops below 52 and stays dark for >=24
    # contiguous rows — excludes bright lid plane above it).
    txl, txr = int(lx + 0.08 * (rx - lx)), int(lx + 0.55 * (rx - lx))
    Lrow = L_chan[:, txl:txr].mean(axis=1)
    body_start = max(y0 + 10, by - int(0.25 * (by - y0)))
    y_body = body_start
    for yy in range(max(y0 + 10, by - int(0.35 * h)), by - 12):
        seg = Lrow[yy:min(h, yy + 24)]
        if len(seg) >= 20 and float((seg < 52.0).mean()) >= 0.92:
            y_body = yy
            break

    # Walk upward from y_body across the lid plane (front bevel +
    # lid surface): the lid plane has low internal luminance spread
    # (p90-p10 < 42 over 4-row bands) compared with lit window
    # mullions and transoms (spread > 60). Find the highest smooth
    # lid band contiguous with y_body within 9% of frame height.
    lid_scan_lo = max(y0, y_body - int(0.10 * h))
    smooth_rows = []
    for yy in range(lid_scan_lo, y_body + 1):
        band = L_chan[yy:min(h, yy + 4), txl:txr]
        if band.shape[0] < 3:
            continue
        spread = float(
            np.percentile(band, 90) - np.percentile(band, 10)
        )
        m_l = float(band.mean())
        smooth_rows.append((yy, spread < 43.0 and 32.0 < m_l < 135.0))
    # Find the last contiguous smooth run ending at/above y_body,
    # allowing up to 3 non-smooth rows for the lid front bevel.
    smooth_set = {yy for yy, ok in smooth_rows if ok}
    back_edge = y_body
    run_end = None
    gap = 0
    for yy in range(y_body, lid_scan_lo - 1, -1):
        if yy in smooth_set:
            if run_end is None:
                run_end = yy
            back_edge = yy
            gap = 0
        else:
            gap += 1
            if run_end is not None and gap > 4:
                break
    ty = int(back_edge)

    # Step 4: front-side arris x = deepest bottom vertex of the
    # cuboid body silhouette on the front face. Computed per
    # column between measured outer edges `lx` and `rx` by
    # finding the longest contiguous non-desk, non-bright-water
    # body run in Lab space (desk is warm: b > 141.5 and L > 65;
    # water reflections bright-blue: b < 124 and L > 55; body
    # paint is dark neutral with L < 95). This tracks the true
    # bottom silhouette even on matte-black paint where Sobel
    # gradients are weak.
    B_chan = lab[..., 2]
    body_mask = (
        ~(((B_chan > 141.5) & (L_chan > 65))
          | ((B_chan < 124.0) & (L_chan > 55)))
        & (L_chan < 95)
    )
    scan_y0 = max(y0, int(ty + 0.12 * (by - ty)))
    scan_y1 = min(h, by + 14)
    body_xs = []
    body_bots = []
    for xx in range(lx, rx + 1):
        col = body_mask[scan_y0:scan_y1, xx]
        best_len, cur, best_end = 0, 0, 0
        for idx_v, val in enumerate(col):
            if val:
                if cur == 0:
                    start_i = idx_v
                cur += 1
                if cur > best_len:
                    best_len = cur
                    best_end = scan_y0 + idx_v
            else:
                cur = 0
        if best_len >= max(12, int(0.25 * (by - ty))):
            body_xs.append(xx)
            body_bots.append(best_end)
    if body_xs and len(body_xs) >= 5:
        bxs_arr = np.array(body_xs)
        bby_arr = np.array(body_bots, dtype=np.float32)
        sm_b = np.convolve(bby_arr, np.ones(5) / 5, mode="same")
        q_lo, q_hi = int(0.35 * len(bxs_arr)), int(0.85 * len(bxs_arr))
        q_hi = max(q_lo + 1, q_hi)
        arris = int(bxs_arr[q_lo + int(np.argmax(sm_b[q_lo:q_hi]))])
    else:
        arris = int(lx + 0.67 * (rx - lx))
    front_share = (arris - lx) / max(1.0, float(rx - lx))

    # Step 5: amber LED pin-light on front face via local R-B
    # excess above a 19x19 median baseline.
    ex0 = int(lx + 0.07 * (arris - lx))
    ex1 = max(ex0 + 4, int(arris - 0.07 * (arris - lx)))
    ey0 = int(ty + 0.25 * (by - ty))
    ey1 = max(ey0 + 4, int(ty + 0.78 * (by - ty)))
    ex0, ey0 = min(ex0, w - 5), min(ey0, h - 5)
    ex1, ey1 = min(ex1, w), min(ey1, h)
    warm = rgb[ey0:ey1, ex0:ex1, 0] - rgb[ey0:ey1, ex0:ex1, 2]
    warm_u8 = np.clip(warm + 100, 0, 255).astype(np.uint8)
    med = cv2.medianBlur(warm_u8, 19).astype(np.float32) - 100
    excess = warm - med
    ly, lxi = np.unravel_index(np.argmax(excess), excess.shape)
    led_x, led_y = int(ex0 + lxi), int(ey0 + ly)
    led_inside = bool(lx < led_x < rx and ty < led_y < by)

    sx, sy = 1344.0 / w, 756.0 / h
    return {
        "bbox_logical": [
            round(lx * sx, 1), round(ty * sy, 1),
            round(rx * sx, 1), round(by * sy, 1),
        ],
        "bbox_px": [int(lx), int(ty), int(rx), int(by)],
        "w_pct": round((rx - lx) / w * 100, 2),
        "h_pct": round((by - ty) / h * 100, 2),
        "cx_pct": round(((lx + rx) / 2) / w * 100, 2),
        "top_pct": round(ty / h * 100, 2),
        "bottom_pct": round(by / h * 100, 2),
        "front_share": round(front_share, 3),
        "side_share": round(1.0 - front_share, 3),
        "led_px": [led_x, led_y],
        "led_logical": [round(led_x * sx, 1), round(led_y * sy, 1)],
        "led_inside_box": led_inside,
    }


def box_geometry_gate(rgb, cfg):
    """Evaluate optional box, pose and LED gates from config."""
    roi = cfg.get("box_target_roi")
    target = cfg.get("box_target")
    pose_range = cfg.get("pose_front_share_range")
    led_req = cfg.get("led_inside_box_required")
    if not roi and not target and not pose_range and not led_req:
        return None
    if not roi:
        raise ValueError(
            "box_target_roi (search ROI) is required when any "
            "box, pose or LED gate is enabled"
        )
    measured = measure_box_in_roi(rgb, roi)
    checks = {}

    # Explicit target bands: keys cx_pct, w_pct, h_pct, top_pct,
    # bottom_pct each mapping to [min, max].
    if target:
        allowed = ("w_pct", "h_pct", "cx_pct", "top_pct", "bottom_pct")
        for key, band in target.items():
            if key not in allowed:
                raise ValueError(f"Unknown box_target band key: {key}")
            if not isinstance(band, (list, tuple)) or len(band) != 2:
                raise ValueError(f"box_target[{key}] must be [min, max]")
            lo, hi = float(band[0]), float(band[1])
            checks[key] = bool(lo <= measured[key] <= hi)

    # Hard rulebook section 3.1.2 cross-scene desktop minimums
    # and bounds whenever box gate is active on desktop 16:9:
    # width >= 14%, height >= 14%, centre 50% +/- 1.5%.
    if abs(rgb.shape[1] / rgb.shape[0] - 16 / 9) < 0.02:
        checks["rulebook_min_width_14"] = bool(measured["w_pct"] >= 14.0)
        checks["rulebook_min_height_14"] = bool(measured["h_pct"] >= 14.0)
        checks["rulebook_centre_50_pm1_5"] = bool(
            48.5 <= measured["cx_pct"] <= 51.5
        )
        checks["rulebook_bottom_78_89"] = bool(
            78.0 <= measured["bottom_pct"] <= 89.0
        )

    if pose_range:
        lo, hi = float(pose_range[0]), float(pose_range[1])
        checks["pose_front_share"] = bool(
            lo <= measured["front_share"] <= hi
        )
        # Never dead front-on: side face at least 1 - hi (and
        # pose_range pairs naturally enforce side = 1 - front).
    if led_req:
        checks["led_inside_box"] = bool(measured["led_inside_box"])

    measured["checks"] = checks
    measured["pass"] = all(checks.values()) if checks else True
    return measured


def facade_parity_check(rgb, spec):
    """Compare central building brightness with flanking facades.

    Purpose: enforce operator rule 8 of Canary Wharf spec
    section 4.0 and rulebook section 3 rule 14 — the foreground
    building behind the cuboid must not be noticeably darker
    than neighbouring office buildings.
    Parameters:
        rgb: HxWx3 float32 RGB array.
        spec: dict with keys:
          - ``centre_roi``: normalised [x0, y0, x1, y1];
          - ``flank_rois``: list of 2 or more normalised ROIs;
          - ``lum_ratio_range`` (default [0.70, 1.35]);
          - ``lit_frac_ratio_range`` (default [0.50, 1.60]),
            where lit pixel = Rec.709 luminance >= 80.
    Returns: measurement and pass/fail dictionary.
    Raises: ValueError on empty or malformed ROIs.
    Side effects: none.
    """
    lmin, lmax = spec.get("lum_ratio_range", [0.70, 1.35])
    fmin, fmax = spec.get("lit_frac_ratio_range", [0.50, 1.60])

    def stats(box):
        p, _ = roi_pixels(rgb, box)
        if p.size == 0:
            raise ValueError(f"Empty facade_parity ROI: {box}")
        l = luminance(p)
        return float(l.mean()), float((l >= 80.0).mean())

    cm, cl = stats(spec["centre_roi"])
    fms, fls = [], []
    for r in spec["flank_rois"]:
        m, l = stats(r)
        fms.append(m)
        fls.append(l)
    flank_mean = float(np.mean(fms))
    flank_lit = float(np.mean(fls))
    lr = cm / max(flank_mean, 1.0)
    fr = cl / max(flank_lit, 1e-4)
    return {
        "centre_mean_lum": round(cm, 2),
        "flank_mean_lum": round(flank_mean, 2),
        "lum_ratio": round(lr, 3),
        "centre_lit_frac": round(cl, 4),
        "flank_lit_frac": round(flank_lit, 4),
        "lit_frac_ratio": round(fr, 3),
        "pass": bool(lmin <= lr <= lmax and fmin <= fr <= fmax),
    }


def led_front_offset_gate(rgb, cfg):
    """Verify LED sits off-centre on the front face.

    Enforces operator rule 9 of Canary Wharf spec section 4.0
    and rulebook section 3 rule 14 ("the led should be off to
    the side like a real computer"). Measures LED relative x
    within the FRONT FACE span (`hw_box` left edge to front-side
    arris), not the whole bounding box (which includes the side
    face).

    Config `led_front_offset` dict:
      - `allowed_relative_ranges` (default [[0.05, 0.32],
        [0.68, 0.95]]): allowed front-face-relative LED x bands.
      - Optional `front_share_min`, `front_share_max` (default
        [0.55, 0.82]) for plausible face split.
    Returns: dict with measured front-face LED fraction and pass.
    """
    spec = cfg.get("led_front_offset") or {}
    roi = cfg.get("box_target_roi")
    if not roi:
        raise ValueError("led_front_offset requires box_target_roi")
    m = measure_box_in_roi(rgb, roi)
    ranges = spec.get("allowed_relative_ranges") or [
        [0.05, 0.32], [0.68, 0.95]
    ]
    fs_lo, fs_hi = spec.get("front_share_range", [0.55, 0.82])
    fs = max(0.05, min(0.95, float(m["front_share"])))
    lx, ly = m["led_logical"]
    x0, y0, x1, y1 = m["bbox_logical"]
    arris_x = x0 + fs * (x1 - x0)
    if arris_x <= x0 + 1:
        return {"pass": False, "reason": "degenerate front face"}
    rel_x = (lx - x0) / (arris_x - x0)
    in_range = any(float(a) <= rel_x <= float(b) for a, b in ranges)
    inside_box = bool(x0 < lx < x1 and y0 < ly < y1)
    return {
        "led_logical": [lx, ly],
        "bbox_logical": m["bbox_logical"],
        "front_share": m["front_share"],
        "led_rel_to_front_face": round(rel_x, 3),
        "allowed_ranges": ranges,
        "led_inside_box": inside_box,
        "pass": bool(in_range and inside_box and fs_lo <= fs <= fs_hi),
    }


def evaluate(candidate, parent=None, edit_mask_path=None,
             line_roi=None, cfg=None):
    """Run the frozen gates and return the results dictionary."""
    cfg = merge_config(cfg)
    rgb = load_rgb(candidate)
    gates = {}
    top = roi_stats(rgb, cfg["top_band_roi"])
    gates["top_edge"] = {
        **top,
        "pass": (
            top["p95"] <= cfg["top_band_lum_p95_max"]
            and top["frac_ge_240"] <= cfg["top_band_frac_ge_240_max"]
        ),
    }
    gates["bottom_lip"] = bottom_lip_check(rgb, cfg)
    if cfg.get("facade_parity"):
        gates["facade_parity"] = facade_parity_check(
            rgb, cfg["facade_parity"]
        )
    if cfg.get("led_front_offset"):
        gates["led_front_offset"] = led_front_offset_gate(rgb, cfg)
    bg = box_geometry_gate(rgb, cfg)
    if bg is not None:
        gates["box_geometry"] = bg
    if cfg.get("text_zone_roi"):
        tz = roi_stats(rgb, cfg["text_zone_roi"])
        gates["text_zone"] = {
            **tz,
            "pass": (
                tz["p95"] <= cfg["text_zone_lum_p95_max"]
                and tz["edge_density"] <= cfg["text_zone_edge_density_max"]
            ),
        }
    non_reg = {}
    if parent and edit_mask_path:
        pref = load_rgb(parent)
        if pref.shape == rgb.shape:
            pm = np.asarray(
                Image.open(edit_mask_path).convert("L")
            )
            non_reg.update(protected_metrics(pref, rgb, pm))
            non_reg["unchanged_pass"] = (
                non_reg["unchanged_ratio_l1_lt20"]
                >= cfg["protected_unchanged_min"]
            )
        non_reg["orb_pass"] = (
            non_reg.get("orb_median_disp_px", 0.0)
            <= cfg["orb_median_disp_px_max"]
        )
    if parent and line_roi:
        ref_xs = vertical_line_xs(load_rgb(parent), line_roi)
        cand_xs = vertical_line_xs(rgb, line_roi)
        f1, f2 = line_match_fraction(
            ref_xs, cand_xs, cfg["line_match_tol_px"]
        )
        non_reg["line_positions"] = {
            "parent": ref_xs, "candidate": cand_xs,
            "frac": [f1, f2],
            "pass": min(f1, f2) >= cfg["line_match_min_fraction"],
        }
    hard_pass = all(g.get("pass", True) for g in gates.values())
    non_reg_pass = all(
        v.get("pass", True) for v in non_reg.values()
        if isinstance(v, dict)
    ) and non_reg.get("unchanged_pass", True) and non_reg.get("orb_pass", True)
    return {
        "candidate": str(candidate),
        "gate_config_hash": config_hash(cfg),
        "hard_gates": gates,
        "non_regression": non_reg,
        "pass": bool(hard_pass and non_reg_pass),
    }


def main():
    """CLI entry point."""
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--candidate", required=True)
    ap.add_argument("--parent")
    ap.add_argument("--edit-mask")
    ap.add_argument(
        "--line-roi",
        help="Normalised x0,y0,x1,y1 ROI for mullion line matching",
    )
    ap.add_argument("--config", help="JSON gate configuration file")
    args = ap.parse_args()
    cfg = merge_config(
        json.loads(Path(args.config).read_text(encoding="utf-8"))
        if args.config else None
    )
    line_roi = None
    if args.line_roi:
        line_roi = [float(v) for v in args.line_roi.split(",")]
    out = evaluate(
        args.candidate, parent=args.parent, edit_mask_path=args.edit_mask,
        line_roi=line_roi, cfg=cfg,
    )
    print(json.dumps(out, indent=2))
    raise SystemExit(0 if out["pass"] else 1)


if __name__ == "__main__":
    main()
