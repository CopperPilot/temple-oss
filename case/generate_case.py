"""Parametric enclosure generator for the Optical Wellness Data-Logger Pod.

Reads all dimensions and feature coordinates from rea/spec.yaml via
rea_hardware.cad.board_frame(), builds watertight STL parts in world
coordinates (X right, Y up, Z out of board front), and writes them to
case/out/*.stl.
"""

from __future__ import annotations

import math
from pathlib import Path

import manifold3d as m3d
import numpy as np
from scipy.spatial import cKDTree
from rea_hardware import cad


def make_bean_polygon(
    w: float,
    h: float,
    x_right: float,
    cy: float,
    waist_depth: float = 1.25,
    left_bulge: float = 0.30,
    waist_sigma: float = 5.2,
    left_sigma: float = 9.0,
    end_r: float = 7.0,
    n_pts: int = 240,
) -> np.ndarray:
    """Return a smooth (N, 2) CCW bean planform.

    Base is a rounded rectangle with ~7 mm end radii (envelope.corner_radius_mm), i.e. round lobes with a short,
    gently curved run across each end. A broad Gaussian bows the whole left flank outward (one gently convex
    arc, as in the hero/front shots) and a narrower waist term pulls the right flank inward by `waist_depth` mm, giving the pronounced
    concave right edge between two round lobes. The result is scaled to exact overall width `w` with its right
    extreme at `x_right`.
    """
    hw, hh = w / 2.0, h / 2.0
    r = min(end_r, hw - 1e-3)
    xs, ys = hw - r, hh - r
    quarter = 0.5 * math.pi * r
    seg = [quarter, 2 * xs, quarter, 2 * ys, quarter, 2 * xs, quarter, 2 * ys]
    centres = [(xs, ys), None, (-xs, ys), None, (-xs, -ys), None, (xs, -ys), None]
    total = sum(seg)
    pts = []
    for k in range(n_pts):
        s = total * k / n_pts
        i = 0
        while s >= seg[i] and i < 7:
            s -= seg[i]
            i += 1
        if i % 2 == 0:  # corner arc
            a0 = (i // 2) * 0.5 * math.pi
            a = a0 + s / r
            c = centres[i]
            pts.append((c[0] + r * math.cos(a), c[1] + r * math.sin(a)))
        elif i == 1:  # top, right -> left
            pts.append((xs - s, hh))
        elif i == 3:  # left flank, down
            pts.append((-hw, ys - s))
        elif i == 5:  # bottom, left -> right
            pts.append((-xs + s, -hh))
        else:  # right flank, up
            pts.append((hw, -ys + s))
    r_side = hw
    arr = np.asarray(pts, dtype=np.float64)
    g = np.exp(-((arr[:, 1] / waist_sigma) ** 2))
    g_left = np.exp(-((arr[:, 1] / left_sigma) ** 2))  # broad: the whole left flank reads as one convex arc
    side = arr[:, 0] / r_side  # -1 on the left flank, +1 on the right flank
    right = np.clip(side, 0.0, 1.0) ** 2
    left = np.clip(-side, 0.0, 1.0) ** 2
    arr[:, 0] += -waist_depth * g * right - left_bulge * g_left * left
    xmin, xmax = float(arr[:, 0].min()), float(arr[:, 0].max())
    arr[:, 0] = (arr[:, 0] - xmax) * (w / (xmax - xmin)) + x_right
    arr[:, 1] += cy
    return arr


def radial_project_to_rrect(
    pts: np.ndarray, cx: float, cy: float, x0: float, y0: float, x1: float, y1: float, rr: float
) -> np.ndarray:
    """For each point, the point on a rounded rectangle hit by the ray from (cx, cy) toward it."""
    out = np.empty_like(pts)
    for i, (px, py) in enumerate(pts):
        dx, dy = px - cx, py - cy
        lo, hi = 0.0, 1.0
        for _ in range(48):  # bisection on the ray parameter (rect is convex and contains the centre)
            t = 0.5 * (lo + hi)
            qx, qy = cx + dx * t, cy + dy * t
            ex = max(x0 + rr - qx, 0.0, qx - (x1 - rr))
            ey = max(y0 + rr - qy, 0.0, qy - (y1 - rr))
            inside = qx >= x0 and qx <= x1 and qy >= y0 and qy <= y1 and math.hypot(ex, ey) <= rr
            lo, hi = (t, hi) if inside else (lo, t)
        out[i] = (cx + dx * lo, cy + dy * lo)
    return out


def inset_polygon_radial(
    pts: np.ndarray,
    cx: float,
    cy: float,
    inset: float,
) -> np.ndarray:
    """Inward-offset a 2D polygon smoothly along inward normals."""
    prev_pts = np.roll(pts, 1, axis=0)
    next_pts = np.roll(pts, -1, axis=0)
    tangents = next_pts - prev_pts
    lengths = np.linalg.norm(tangents, axis=1, keepdims=True)
    tangents = tangents / np.maximum(lengths, 1e-9)
    normals = np.column_stack([-tangents[:, 1], tangents[:, 0]])
    out = pts + normals * inset
    dx = pts[:, 0] - cx
    dy = pts[:, 1] - cy
    r_max = np.hypot(dx, dy)
    if np.any(r_max - inset < 0.5):
        scale = np.maximum((r_max - inset) / np.maximum(r_max, 1e-6), 0.05)
        out_radial = np.column_stack([cx + dx * scale, cy + dy * scale])
        blend = np.clip((inset - 2.0) / 3.0, 0.0, 1.0)
        out = (1.0 - blend) * out + blend * out_radial
    return out


def loft_rings_manifold(
    rings: list[tuple[float, np.ndarray]],
    cx: float,
    cy: float,
) -> m3d.Manifold:
    """Build a watertight Manifold from a list of (z, (N, 2) CCW pts) rings."""
    n = len(rings[0][1])
    verts: list[list[float]] = []
    tris: list[list[int]] = []

    for z, pts in rings:
        for px, py in pts:
            verts.append([float(px), float(py), float(z)])

    for r_idx in range(len(rings) - 1):
        b0 = r_idx * n
        b1 = (r_idx + 1) * n
        for i in range(n):
            j = (i + 1) % n
            v00 = b0 + i
            v01 = b0 + j
            v10 = b1 + i
            v11 = b1 + j
            tris.append([v00, v01, v11])
            tris.append([v00, v11, v10])

    bot_center_idx = len(verts)
    verts.append([float(cx), float(cy), float(rings[0][0])])
    for i in range(n):
        j = (i + 1) % n
        tris.append([bot_center_idx, j, i])

    top_center_idx = len(verts)
    verts.append([float(cx), float(cy), float(rings[-1][0])])
    top_base = (len(rings) - 1) * n
    for i in range(n):
        j = (i + 1) % n
        tris.append([top_center_idx, top_base + i, top_base + j])

    mesh = m3d.Mesh(
        vert_properties=np.asarray(verts, dtype=np.float32),
        tri_verts=np.asarray(tris, dtype=np.uint32),
    )
    return m3d.Manifold(mesh)


def pcba_underside(step: float = 0.05):
    """Lowest PCBA point per grid cell on the bottom side, from the KiCad 3D export (cached on the PCB hash).

    Returns a function (x0, x1, y0, y1) -> (xs, ys, z) giving each cell's lowest part surface (np.inf where the ray
    misses or only hits the bare board), or None when no export is available (the case is then built without
    PCBA-driven reliefs, exactly as before).
    """
    try:
        import trimesh
        from rea_hardware import mech

        path, _ = mech.pcba_mesh(Path("."), Path("build/rea"))
        mesh = trimesh.load(path, force="mesh")
    except Exception as exc:  # noqa: BLE001 - no KiCad / no board: build without reliefs
        print(f"PCBA underside unavailable ({exc}); cradle/collar reliefs skipped")
        return None

    def sample(x0: float, x1: float, y0: float, y1: float):
        xs = np.arange(x0 + step / 2.0, x1, step)
        ys = np.arange(y0 + step / 2.0, y1, step)
        gx, gy = np.meshgrid(xs, ys)
        o = np.column_stack([gx.ravel(), gy.ravel(), np.full(gx.size, -5.0)])
        z = np.full(gx.size, np.inf)
        loc, ri, _ = mesh.ray.intersects_location(o, np.tile([0.0, 0.0, 1.0], (len(o), 1)), multiple_hits=False)
        z[ri] = loc[:, 2]
        z[z > -1e-3] = np.inf  # bare board underside (Z = 0): nothing hangs below it here
        return xs, ys, z.reshape(gx.shape)

    return sample


def part_relief(sample, zone_box: tuple[float, float, float, float], zone_top: float, clr: float,
                zone: m3d.Manifold, step: float = 0.05) -> m3d.Manifold | None:
    """Pocket that keeps `clr` between the case material (top at `zone_top`) and any PCBA part over the zone.

    Each part's underside is grown by `clr` in XY (disc filter) and lowered by `clr`; wherever that reaches below
    `zone_top`, the cell is cleared from there up to the board. Cells are merged into runs along X per row, and the
    result is clipped to `zone` (the cradle / collar solid), so it is exactly the material to remove.
    """
    x0, x1, y0, y1 = zone_box
    xs, ys, z = sample(x0 - clr, x1 + clr, y0 - clr, y1 + clr)
    k = int(math.ceil(clr / step))
    zp = np.pad(z, k, constant_values=np.inf)
    grown = z.copy()
    for dy in range(-k, k + 1):
        for dx in range(-k, k + 1):
            if dx * dx + dy * dy <= k * k:
                grown = np.minimum(grown, zp[k + dy:k + dy + z.shape[0], k + dx:k + dx + z.shape[1]])
    cut = np.floor((grown - clr) / step + 1e-6) * step  # pocket floor, quantised down (conservative) so runs merge
    hit = cut < zone_top - 1e-6
    hit &= (xs[None, :] >= x0) & (xs[None, :] <= x1) & (ys[:, None] >= y0) & (ys[:, None] <= y1)
    if not hit.any():
        return None
    boxes = []
    for j in range(len(ys)):
        i = 0
        while i < len(xs):
            if not hit[j, i]:
                i += 1
                continue
            i0, zc = i, cut[j, i]
            while i < len(xs) and hit[j, i] and cut[j, i] == zc:
                i += 1
            boxes.append(cad.box((i - i0) * step + 1e-3, step + 1e-3, -zc,
                                 at=(xs[i0] - step / 2.0, ys[j] - step / 2.0, zc)))
    relief = m3d.Manifold.batch_boolean(boxes, m3d.OpType.Add) ^ zone
    return None if relief.is_empty() or relief.volume() < 1e-6 else relief


def feature_world_xy(feat: dict, front_origin: list[float], env_w: float) -> tuple[float, float]:
    """Convert a rear/front feature center_mm to world (X, Y)."""
    fx, fy = feat["center_mm"]
    ox, oy, _ = front_origin
    view = feat.get("view", "front")
    if view == "rear":
        wx = ox + env_w - fx
    else:
        wx = ox + fx
    wy = oy - fy
    return wx, wy


# Planform (reviewer R1: convex left flank, round lobes). The bean's -X end corners hug both the PCB corners and the
# cell's corners, so a fuller left bow or rounder ends at fixed width pull them in. The longer body (28.9 mm, inside
# 28 +/- 1) and a slightly shallower right waist (shifts the outline -X) buy that room back: cap rim-to-cell gap
# >= 0.9 mm and >= 0.8 mm SLA wall outside the PCB pocket at the corners.
BEAN_H = 28.9
WAIST_DEPTH = 1.15  # mm the concave right waist is pulled in
END_R = 7.0  # end-lobe radius (round lobes; 7.5+ pulls the -X ends onto the cell and PCB corners)
LEFT_BULGE = 1.80  # mm of outward bow on the left flank (hero/front views)
LEFT_SIGMA = 12.0  # spread of that bow along the flank: one convex arc from end to end
# Outer cap: height of the silver dome from the parting line to the apex (owner R8: one continuous ~2.5 mm dome
# over a dominant black lower-shell band). The apex itself is fixed by the parts (cell top + 0.80 mm CNC wall).
DOME_H = 2.20
CAP_RIM_INSET = 0.30  # cap rim inside the bean outline: flush with the rounded top of the black band
# Rear edge of the black band (lateral x vertical, mm). 1.2 x 1.5 read as a set-back, thin band in the iso view;
# a tighter roll keeps the band full-height and upright under the cap, as in the reference side views.
REAR_ROUND_LAT, REAR_ROUND_UP = 0.75, 1.00
Q_MIN, Q_MAX = 2.0, 14.0  # dome-roll superellipse exponent range: 2 = elliptical roll (gentlest)
Q_SMOOTH_K = 24  # rim points (of CAP_RAYS) over which the dome-roll exponent is blended
N_LEVELS = 96  # dome height levels (rings), dense toward the plateau
CAP_RAYS = 480  # rays (vertices per ring) for the cap: 240 faceted the rings wrapping the cell corners
WALL_MARGIN = 0.03  # mm added to the 0.80 mm CNC side wall beside the cell (the local gap varies along the roll)
# F1 optical window offset in world X. U9 (SOT-23-6, light grey body) ends 0.2 mm inside the +X edge of a window
# centred at the spec position and read as a light sliver through the tinted window (rear view, left edge).
# Moving the aperture -0.25 mm puts that edge behind black shell; U3's emitters/PD stay well inside the window.
WIN_DX = -0.25


def main() -> None:
    bf = cad.board_frame("rea/spec.yaml")
    spec = bf["spec"]

    board_w = bf["board_w"]
    board_h = bf["board_h"]
    front_origin = bf["front_origin"]
    clearance = float(spec["enclosure"]["clearance_floor_mm"])

    ox, oy, oz = front_origin

    bat = bf["purchased"]["battery"]
    bat_x0, bat_y0, bat_z0 = bat["position_mm"]
    bat_w, bat_h, bat_d = bat["dims_mm"]
    bat_z1 = bat_z0 + bat_d  # 4.40

    # ---- Z stack (thinnest the locked stack-up and DFM minimums allow) ----
    # Rear: the 0.80 mm CNC window (min CNC wall) sits directly on U3's face (-1.645, pcba may_touch window).
    win_t = 0.80
    z_rear = -1.645 - win_t + 0.005  # -2.44
    # Cavity floor: 0.02 under the tallest bottom-side parts (SOT-23-6 Q1/U9 at -1.739) and 0.06 under the spec's
    # 1.7 mm B.Cu limit, so the round-3 DFE201610E L1/L2 (1.0 mm max) and 0603 COUT (0.9 mm max) fit anywhere in it.
    # 0.68 mm SLA floor (>= 0.60). Locally lower ceilings (pogo cradles, F2 collar) are relieved from the PCBA below.
    z_cav_bot = -1.76
    cap_wall = 0.80  # CNC minimum wall over the cell
    z_cap_inner_top = bat_z1  # cap pocket rests on the cell (battery is may_touch for outer_cap)
    z_front = z_cap_inner_top + cap_wall  # 5.40: dome apex, the thinnest the cell and CNC wall allow
    z_parting_cap = z_front - DOME_H  # ~2.90: thin silver cap over a ~5.3 mm black band
    z_parting_lower = z_parting_cap - 0.02

    # ---- Planform: bean with a pronounced concave right waist ----
    bean_w = 15.95  # fidelity.dims 15.0 +/- 1.0
    bean_h = BEAN_H  # fidelity.dims 28.0 +/- 1.0
    bean_cy = bat_y0 + bat_h / 2.0  # -12.5: centred on the cell
    waist_depth = WAIST_DEPTH
    # Right extreme placed so the deepest point of the waist keeps >= 0.80 mm SLA wall outside the PCB pocket.
    cav_clear = clearance + 0.02
    x_right = board_w + cav_clear + 0.82 + waist_depth
    bean = make_bean_polygon(bean_w, bean_h, x_right, bean_cy, waist_depth=waist_depth, left_bulge=LEFT_BULGE,
                             left_sigma=LEFT_SIGMA, end_r=END_R)
    bean_cx = float(bean[:, 0].min() + bean[:, 0].max()) / 2.0

    def inset(d: float) -> np.ndarray:
        return inset_polygon_radial(bean, bean_cx, bean_cy, d)

    feats = {f["id"]: f for f in spec["fidelity"]["must_match"]}
    f1, f2, f3, f4 = feats["F1"], feats["F2"], feats["F3"], feats["F4"]
    f1_x, f1_y = feature_world_xy(f1, front_origin, bf["env_w"])
    f1_x += WIN_DX
    f1_w, f1_h = f1["size_mm"]
    f2_x, f2_y = feature_world_xy(f2, front_origin, bf["env_w"])
    f2_d = float(f2["size_mm"][0])
    f3_x, f3_z = ox + float(f3["center_mm"][0]), oz - float(f3["center_mm"][1])
    f4_x, f4_z = ox + float(f4["center_mm"][0]), oz - float(f4["center_mm"][1])
    pin_d = float(f3["size_mm"][0])

    # 1. LOWER SHELL (SLA matte charcoal-black)
    # Soft elliptical rear edge (1.2 mm across x 1.5 mm up) so the band reads slimmer and pebble-like, as in the
    # reference side views, then a straight band and a 0.35 mm rounded top lip under the cap.
    lower_rings: list[tuple[float, np.ndarray]] = []
    r_lat, r_up = REAR_ROUND_LAT, REAR_ROUND_UP
    n_bot = 16
    for i in range(n_bot + 1):
        a = (i / n_bot) * (math.pi / 2.0)
        lower_rings.append((z_rear + r_up * (1.0 - math.cos(a)), inset(r_lat * (1.0 - math.sin(a)))))
    r_top = CAP_RIM_INSET - 0.05  # rounded top lip; the cap rim sits 0.05 mm inside it
    n_top = 8
    for i in range(n_top + 1):
        a = (i / n_top) * (math.pi / 2.0)
        z_i = (z_parting_lower - r_top) + r_top * math.sin(a)
        lower_rings.append((z_i, inset(r_top * (1.0 - math.cos(a)) + 1e-4 * i)))
    lower_outer_solid = loft_rings_manifold(lower_rings, bean_cx, bean_cy)
    lower_shell = lower_outer_solid

    board_r = float(spec["board"]["corner_radius_mm"])
    pcb_cavity = cad.rounded_box(
        board_w + 2.0 * cav_clear,
        board_h + 2.0 * cav_clear,
        (z_parting_lower - z_cav_bot) + 2.0,
        r=board_r + cav_clear,
        at=(-cav_clear, -board_h - cav_clear, z_cav_bot),
    )
    lower_shell = lower_shell - pcb_cavity

    bat_cav_lower = cad.box(
        bat_w + 2.0 * cav_clear,
        bat_h + 2.0 * cav_clear,
        (z_parting_lower - (bat_z0 - cav_clear)) + 1.0,
        at=(bat_x0 - cav_clear, bat_y0 - cav_clear, bat_z0 - cav_clear),
    )
    lower_shell = lower_shell - bat_cav_lower

    # F1 optical window: 0.015 mm bonded seat. The old 0.05 mm gap ring let the light bottom-side inductor behind
    # the window's +X edge show through as a bright sliver in the rear view.
    win_gap = 0.005  # 5 um bonded seat: the old 0.015 mm ring drew a dark outline round the pane (reviewer F1);
    # exactly coincident faces read as a collision in the seated-assembly check
    win_cut = cad.slot(f1_x, f1_y, w=f1_w + 2 * win_gap, h=f1_h + 2 * win_gap, depth=2.0, r=0.6 + win_gap,
                       z0=z_rear - 0.5)
    lower_shell = lower_shell - win_cut

    # F2 thermal disc bore with a 1.15 mm inner bonding collar (clears U5/U4 at Z=-1.105).
    collar = cad.cylinder(r=2.15, h=1.15, at=(f2_x, f2_y, z_rear), axis="z")
    lower_shell = lower_shell + collar
    lower_shell = lower_shell - cad.hole(f2_x, f2_y, d=f2_d + 0.02, depth=2.0, z0=z_rear - 0.5)

    # F3/F4 pogo contacts: pins slide in from outside (+Y) through a ~2.5 mm keyhole bore in the bottom wall and
    # on along a U-channel cradle moulded up from the cavity floor. Each pin ends in a 0.9 x 0.82 mm tail under
    # the board whose flat top seats on the bottom-side J1/J2 pad (soldered / conductive epoxy). The wall bore and
    # cradle carry the charger clip's side and down loads and the captured PCBA backs the pin, so the pad joint
    # is not the only thing holding it. The bore is keyhole-shaped so the tail can pass; the contact face itself stays round.
    pad_z = -0.135  # J1/J2 pad face
    tail_y1 = -22.05  # pads span Y -23.3..-21.8
    pin_y0 = -27.5
    pin_full_y1 = -24.0  # full round shank stops outside the board's rounded corner
    tail_hw, tail_z0 = 0.45, -0.95

    def pin_profile(fx: float, fz: float, y0: float, y1: float, grow: float = 0.0) -> m3d.Manifold:
        rod = cad.cylinder(r=pin_d / 2.0 + grow, h=y1 - y0, at=(fx, y0, fz), axis="y")
        key = cad.box(2 * (tail_hw + grow), y1 - y0, (fz - (fz + tail_z0)) + grow,
                      at=(fx - tail_hw - grow, y0, fz + tail_z0 - grow))
        return rod + key

    cradles = []
    for fx, fz in ((f3_x, f3_z), (f4_x, f4_z)):
        cradle = cad.box(2.6, tail_y1 + 0.15 - (-24.6), (-0.30) - (z_cav_bot - 0.05),
                         at=(fx - 1.3, -24.6, z_cav_bot - 0.05))
        cradles.append(cradle)
        lower_shell = lower_shell + cradle
        lower_shell = lower_shell - pin_profile(fx, fz, pin_y0, tail_y1 + 0.2, grow=0.02)

    # PCBA-driven reliefs. The cradles (top Z -0.30) and the F2 bonding collar (top Z -1.29) are the only case
    # material above the cavity floor under the board, so a B.Cu part placed over them (e.g. the round-3 1.0 mm
    # DFE201610E L1/L2 or 0.9 mm 0603 COUT being re-placed beside U2/U7) gets a pocket keeping the clearance floor
    # to its exported 3D body. With nothing intruding, the shell is unchanged.
    sample = pcba_underside()
    if sample is not None:
        zones = [((fx - 1.3, fx + 1.3, -24.6, tail_y1 + 0.15), -0.30, cradles[i], f"pogo cradle {name}")
                 for i, (fx, name) in enumerate(((f3_x, "F3"), (f4_x, "F4")))]
        zones.append(((f2_x - 2.15, f2_x + 2.15, f2_y - 2.15, f2_y + 2.15), z_rear + 1.15, collar, "F2 collar"))
        for box_xy, top, zone, name in zones:
            relief = part_relief(sample, box_xy, top, clearance, zone)
            if relief is not None:
                lower_shell = lower_shell - relief
                print(f"relief: {name} notched {relief.volume():.4f} mm^3 to keep {clearance} mm to a PCBA part")
        # Report the remaining bottom-side budget: cavity floor everywhere, window inner face over F1.
        xs, ys, zb = sample(0.0, board_w, -board_h, 0.0)
        lowest = float(np.min(zb))
        print(f"PCBA underside: lowest part Z {lowest:.3f} vs cavity floor {z_cav_bot:.2f} "
              f"(gap {lowest - z_cav_bot:.3f} mm)")
        if lowest < z_cav_bot:
            raise RuntimeError(f"a B.Cu part reaches Z {lowest:.3f}, below the cavity floor {z_cav_bot}: "
                               "keep bottom-side parts within the spec's 1.7 mm limit")
        gx, gy = np.meshgrid(xs, ys)
        in_win = (np.abs(gx - f1_x) <= f1_w / 2.0) & (np.abs(gy - f1_y) <= f1_h / 2.0)
        win_low = float(np.min(zb[in_win]))
        print(f"window: lowest part over F1 at Z {win_low:.3f}, inner face {z_rear + win_t:.3f} "
              "(U3's face rests on it by design; every other part must stay above)")

    # 2. OPTICAL WINDOW (F1: 6.0 x 4.0 mm dark-tinted acrylic, 0.80 mm, flush with the back)
    optical_window = cad.slot(f1_x, f1_y, w=f1_w, h=f1_h, depth=win_t, r=0.6, z0=z_rear)

    # 3. THERMAL DISC (F2: 3.0 mm brushed metal, 1.30 mm, flush with the back)
    thermal_disc = cad.hole(f2_x, f2_y, d=f2_d, depth=1.30, z0=z_rear)

    # 4. POGO CONTACTS (F3/F4: 1.8 mm gold-plated brass, face contoured flush with the bottom rim)
    pins = []
    for fx, fz in ((f3_x, f3_z), (f4_x, f4_z)):
        shank = cad.cylinder(r=pin_d / 2.0, h=pin_full_y1 - pin_y0, at=(fx, pin_y0, fz), axis="y") ^ lower_outer_solid
        tail = cad.box(2 * tail_hw, tail_y1 - pin_full_y1 + 0.05, pad_z - tail_z0,
                       at=(fx - tail_hw, pin_full_y1 - 0.05, fz + tail_z0))
        pins.append(shank + tail)
    pogo_contacts = pins[0] + pins[1]

    # 5. OUTER CAP (CNC 6061-T6, bead-blasted) - one continuous ~2.5 mm dome (owner R8).
    # Height is fixed by the parts: the cell top (bat_z1) + 0.80 mm CNC wall is the apex, so the dome is built down
    # from there to a parting line DOME_H lower, leaving the black lower shell as the dominant side band.
    # The surface is a height field over the planform. With d = distance in from the cap rim and c = distance out
    # from the cell pocket's footprint, t = d / (d + c) runs 0 at the rim to 1 at the pocket, and
    #     z = z_parting + DOME_H * (1 - (1 - t)^q)^(1/q)     (quarter superellipse)
    # gives a vertical tangent at the rim (a thin silver edge band), a horizontal tangent where it meets the
    # plateau over the cell (no crease or step) and a roll spread over the full rim-to-cell distance. The plateau
    # over the 10 x 20 mm cell is flat: with the apex at cell + 0.80 mm wall and the depth capped at 7.85 mm there is
    # no thickness left for a crown there. The wall to the pocket depends only on c and z, so the
    # smallest exponent that keeps >= 0.80 mm is a function of the local gap g = d + c alone: q = 2 (elliptical)
    # wherever g allows, steeper only where the cell's corners and the right waist come close to the rim.
    cap_rim_inset = CAP_RIM_INSET
    # Denser planform for the cap (CAP_RAYS rays) than the lower shell.
    bean_dense = make_bean_polygon(bean_w, bean_h, x_right, bean_cy, waist_depth=waist_depth, left_bulge=LEFT_BULGE,
                                   left_sigma=LEFT_SIGMA, end_r=END_R, n_pts=CAP_RAYS)
    rim = inset_polygon_radial(bean_dense, bean_cx, bean_cy, cap_rim_inset)
    bat_cx = bat_x0 + bat_w / 2.0
    ctr = np.array([bat_cx, bean_cy])
    bat_cap_clear = 0.02
    pk_x0, pk_x1 = bat_x0 - bat_cap_clear, bat_x0 + bat_w + bat_cap_clear
    pk_y0, pk_y1 = bat_y0 - bat_cap_clear, bat_y0 + bat_h + bat_cap_clear
    H = z_front - z_parting_cap
    lvl_4v6 = (z_cap_inner_top - z_parting_cap) / H  # pocket-top height as a fraction of the dome

    seg_d = np.roll(rim, -1, axis=0) - rim
    n_sub = np.maximum(np.ceil(np.linalg.norm(seg_d, axis=1) / 0.01).astype(int), 1)
    rim_fine = np.concatenate([rim[i] + seg_d[i] * (np.arange(n)[:, None] / n) for i, n in enumerate(n_sub)])
    rim_tree = cKDTree(rim_fine)

    def d_rim(p: np.ndarray) -> np.ndarray:
        """Distance from points (M, 2) to the rim (polyline resampled at 0.01 mm)."""
        return rim_tree.query(p)[0]

    def c_pocket(p: np.ndarray) -> np.ndarray:
        dx = np.maximum(np.maximum(pk_x0 - p[:, 0], p[:, 0] - pk_x1), 0.0)
        dy = np.maximum(np.maximum(pk_y0 - p[:, 1], p[:, 1] - pk_y1), 0.0)
        return np.hypot(dx, dy)

    def phi(t: np.ndarray, q: np.ndarray) -> np.ndarray:
        return np.clip(1.0 - np.clip(1.0 - t, 0.0, 1.0) ** q, 0.0, 1.0) ** (1.0 / q)

    # q_min(g): smallest exponent whose profile across a gap g keeps the CNC wall to the pocket (exact in (c, z)).
    c_s = np.linspace(0.0, 1.0, 801)

    def wall_ok(g: float, q: float) -> bool:
        c = c_s * g
        z = H * phi(1.0 - c / g, np.full_like(c, q))  # height above the parting line
        dz = np.maximum(z - H * lvl_4v6, 0.0)
        need = np.where(z <= H * lvl_4v6, cap_wall + WALL_MARGIN, cap_wall - 1e-4)  # margin on the side wall
        return bool(np.all(np.hypot(c, dz) >= need))

    g_tab = np.linspace(0.80, 8.0, 145)
    q_tab = []
    for g in g_tab:
        q = Q_MIN
        while not wall_ok(g, q) and q < Q_MAX:
            q += 0.02
        q_tab.append(q)
    q_tab = np.maximum.accumulate(np.asarray(q_tab)[::-1])[::-1]  # never steeper for a wider gap

    # The surface is lofted from rings traced along rays from the cell centre: each ray runs from the rim
    # (z = parting) to the pocket footprint (z = apex) and the height rises monotonically along it. The exponent is
    # held per ray, from the narrowest gap on that ray, smoothed along the rim from the steep side (a min filter then
    # a box average never exceeds its input), so the steeper roll beside the cell's corners and the right waist
    # blends over a wide arc instead of standing up as a fin.
    rays = rim - ctr
    pk_ring = radial_project_to_rrect(rim, bat_cx, bean_cy, pk_x0, pk_y0, pk_x1, pk_y1, 1e-4)
    s_pk = np.hypot(*(pk_ring - ctr).T) / np.hypot(*rays.T)  # ray parameter of the pocket footprint (1 = rim)
    s_smp = np.linspace(0.0, 1.0, 41)
    g_ray = np.full(len(rim), np.inf)
    for f in s_smp:
        pts = ctr + rays * (s_pk + (1.0 - s_pk) * f)[:, None]
        g_ray = np.minimum(g_ray, d_rim(pts) + c_pocket(pts))

    def along_rim_min_smooth(a: np.ndarray, k: int) -> np.ndarray:
        out = a
        for _ in range(2):
            wrap = np.r_[out[-k:], out, out[:k]]
            m = np.lib.stride_tricks.sliding_window_view(wrap, 2 * k + 1).min(axis=1)
            wrap = np.r_[m[-k:], m, m[:k]]
            out = np.lib.stride_tricks.sliding_window_view(wrap, 2 * k + 1).mean(axis=1)
        return np.minimum(out, a)

    q_ray = np.interp(along_rim_min_smooth(g_ray, Q_SMOOTH_K), g_tab, q_tab)

    def trace(q_ray: np.ndarray) -> list[tuple[float, np.ndarray]]:
        def height(p: np.ndarray) -> np.ndarray:
            d, c = d_rim(p), c_pocket(p)
            t = np.where(c <= 0.0, 1.0, d / np.maximum(d + c, 1e-9))
            return z_parting_cap + H * phi(t, q_ray)

        rings: list[tuple[float, np.ndarray]] = [(z_parting_cap, rim.copy())]
        for v in np.sin(np.linspace(0.0, math.pi / 2.0, N_LEVELS))[1:]:
            lo, hi = s_pk.copy(), np.ones(len(rim))  # height(lo) >= level > height(hi)
            z_lvl = z_parting_cap + H * float(v)
            for _ in range(36):
                mid = 0.5 * (lo + hi)
                above = height(ctr + rays * mid[:, None]) >= z_lvl
                lo, hi = np.where(above, mid, lo), np.where(above, hi, mid)
            rings.append((z_lvl, ctr + rays * lo[:, None]))
        return rings

    def ray_walls(rings: list[tuple[float, np.ndarray]]) -> np.ndarray:
        return np.min([np.hypot(c_pocket(r), max(z - z_cap_inner_top, 0.0)) for z, r in rings], axis=0)

    for _ in range(40):  # confirm the CNC wall on the traced surface; steepen (and re-smooth) any ray that is short
        cap_rings = trace(q_ray)
        walls = ray_walls(cap_rings)
        if walls.min() >= cap_wall - 1e-4:
            break
        bump = np.where(walls < cap_wall - 1e-4, 0.25, 0.0)
        q_ray = np.maximum(q_ray, -along_rim_min_smooth(-(q_ray + bump), 6))
    else:
        raise RuntimeError(f"outer cap: wall over the cell {walls.min():.3f} mm < {cap_wall} mm after steepening")
    outer_cap = loft_rings_manifold(cap_rings, bat_cx, bean_cy)
    g_rim = c_pocket(rim)
    print(f"cap: parting Z {z_parting_cap:.2f}, dome {H:.2f} mm, rim-to-cell gap {g_rim.min():.2f}..{g_rim.max():.2f} mm, "
          f"q {q_ray.min():.2f}..{q_ray.max():.2f}, min wall over cell {walls.min():.3f} mm")

    bat_cav = cad.box(
        bat_w + 2.0 * bat_cap_clear,
        bat_h + 2.0 * bat_cap_clear,
        (z_cap_inner_top - z_parting_cap) + 0.5,
        at=(bat_x0 - bat_cap_clear, bat_y0 - bat_cap_clear, z_parting_cap - 0.5),
    )
    outer_cap = outer_cap - bat_cav

    out_dir = Path("case/out")
    out_dir.mkdir(parents=True, exist_ok=True)
    cad.export(lower_shell, out_dir / "lower_shell.stl")
    cad.export(optical_window, out_dir / "optical_window.stl")
    cad.export(thermal_disc, out_dir / "thermal_disc.stl")
    cad.export(pogo_contacts, out_dir / "pogo_contacts.stl")
    cad.export(outer_cap, out_dir / "outer_cap.stl")
    print(f"Exported 5 enclosure STLs to case/out/ (overall depth {z_front - z_rear:.2f} mm)")


if __name__ == "__main__":
    main()
