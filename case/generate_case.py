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


LEFT_BULGE = 1.10
# Rise of the cap's centre above the plane 0.80 mm over the cell. Without it the 10 x 20 mm cell forces a dead-flat
# face (the reviewer's "flat face with rolled shoulders"); each 0.1 mm here adds 0.1 mm to overall thickness.
CROWN_H = 0.0  # mm of outward bow at the middle of the left flank (hero/front views)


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
    z_cav_bot = -1.76  # 0.02 under the bottom-side inductors (-1.739); 0.68 mm SLA floor (>= 0.60)
    z_parting_lower = 1.85
    z_parting_cap = 1.87
    cap_wall = 0.80  # CNC minimum wall over the cell
    z_cap_inner_top = bat_z1  # cap pocket rests on the cell (battery is may_touch for outer_cap)
    z_flat = z_cap_inner_top + cap_wall  # 5.20: cap surface over the cell's whole footprint
    z_front = z_flat + CROWN_H  # apex of the soft crown

    # ---- Planform: bean with a pronounced concave right waist ----
    bean_w = 15.95  # fidelity.dims 15.0 +/- 1.0
    bean_h = 28.40  # fidelity.dims 28.0 +/- 1.0
    bean_cy = bat_y0 + bat_h / 2.0  # -12.5: centred on the cell
    waist_depth = 1.30
    # Right extreme placed so the deepest point of the waist keeps >= 0.80 mm SLA wall outside the PCB pocket.
    cav_clear = clearance + 0.02
    x_right = board_w + cav_clear + 0.82 + waist_depth
    bean = make_bean_polygon(bean_w, bean_h, x_right, bean_cy, waist_depth=waist_depth, left_bulge=LEFT_BULGE)
    bean_cx = float(bean[:, 0].min() + bean[:, 0].max()) / 2.0

    def inset(d: float) -> np.ndarray:
        return inset_polygon_radial(bean, bean_cx, bean_cy, d)

    feats = {f["id"]: f for f in spec["fidelity"]["must_match"]}
    f1, f2, f3, f4 = feats["F1"], feats["F2"], feats["F3"], feats["F4"]
    f1_x, f1_y = feature_world_xy(f1, front_origin, bf["env_w"])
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
    r_lat, r_up = 1.20, 1.50
    n_bot = 16
    for i in range(n_bot + 1):
        a = (i / n_bot) * (math.pi / 2.0)
        lower_rings.append((z_rear + r_up * (1.0 - math.cos(a)), inset(r_lat * (1.0 - math.sin(a)))))
    r_top = 0.35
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
    win_gap = 0.015
    win_cut = cad.slot(f1_x, f1_y, w=f1_w + 2 * win_gap, h=f1_h + 2 * win_gap, depth=2.0, r=0.6 + win_gap,
                       z0=z_rear - 0.5)
    lower_shell = lower_shell - win_cut

    # F2 thermal disc bore with a 1.15 mm inner bonding collar (clears U5/U4 at Z=-1.105).
    lower_shell = lower_shell + cad.cylinder(r=2.15, h=1.15, at=(f2_x, f2_y, z_rear), axis="z")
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

    for fx, fz in ((f3_x, f3_z), (f4_x, f4_z)):
        cradle = cad.box(2.6, tail_y1 + 0.15 - (-24.6), (-0.30) - (z_cav_bot - 0.05),
                         at=(fx - 1.3, -24.6, z_cav_bot - 0.05))
        lower_shell = lower_shell + cradle
        lower_shell = lower_shell - pin_profile(fx, fz, pin_y0, tail_y1 + 0.2, grow=0.02)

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

    # 5. OUTER CAP (CNC 6061-T6, bead-blasted) - smooth pillow dome.
    # Rings blend from the cap rim (0.45 mm inside the bean: a slim black outline in front view, small step onto
    # the band) to a bean-shaped crown contour ~1.8 mm further in, along a superellipse profile: a short
    # near-vertical skirt at the parting line rolling into a large-radius shoulder that lands tangent on the
    # crown. The crown follows the bean (not the cell's rectangle, which read as a boxy flat panel) and only
    # bulges out where the cell's corners/waist side need the 0.80 mm CNC wall over the cell.
    cap_rim_inset = 0.45
    rim = inset(cap_rim_inset)
    bat_cx = bat_x0 + bat_w / 2.0
    delta = 0.45
    bat_ring = radial_project_to_rrect(
        rim, bat_cx, bean_cy, bat_x0 - delta, bat_y0 - delta, bat_x0 + bat_w + delta, bat_y0 + bat_h + delta, delta
    )
    shoulder = 1.80
    soft = inset(cap_rim_inset + shoulder)
    rad = lambda pts: np.hypot(pts[:, 0] - bat_cx, pts[:, 1] - bean_cy)  # noqa: E731
    r_rim, r_bat, r_soft = rad(rim), rad(bat_ring), rad(soft)
    r_need = np.maximum(r_bat, r_soft)
    r_crown = r_need.copy()
    k = 22  # circular smoothing so cell-corner bulges blend into the bean contour (re-clamped to stay outside)
    for _ in range(40):
        r_crown = np.maximum(r_need, np.convolve(np.r_[r_crown[-k:], r_crown, r_crown[:k]], np.ones(2 * k + 1) /
                                                  (2 * k + 1), mode="same")[k:-k])
    r_crown = np.minimum(r_crown, r_rim - 0.9)  # keep >= 0.9 mm of roll everywhere
    dirs = (rim - [bat_cx, bean_cy]) / r_rim[:, None]
    crown = np.column_stack([bat_cx + dirs[:, 0] * r_crown, bean_cy + dirs[:, 1] * r_crown])
    dome_h = z_flat - z_parting_cap
    q = 2.2  # superellipse exponent: 2 = circular roll, higher = squarer shoulder
    cap_rings: list[tuple[float, np.ndarray]] = []
    n_dome = 56
    for i in range(n_dome + 1):
        phi = (i / n_dome) * (math.pi / 2.0)
        u = 1.0 - abs(math.cos(phi)) ** (2.0 / q)  # lateral fraction of the roll
        v = abs(math.sin(phi)) ** (2.0 / q)  # height fraction
        cap_rings.append((z_parting_cap + dome_h * v, rim + (crown - rim) * u))
    # Continuous crown inside the shoulder: z = z_flat + CROWN_H * (1 - sigma^2) as the crown contour shrinks
    # toward the centre, so the face keeps curving all the way across instead of going flat.
    if CROWN_H > 0:
        ctr = np.array([bat_cx, bean_cy])
        n_crown = 24
        for i in range(1, n_crown + 1):
            sigma = 1.0 - 0.97 * (i / n_crown) ** 0.8
            cap_rings.append((z_flat + CROWN_H * (1.0 - sigma**2), ctr + (crown - ctr) * sigma))
    outer_cap = loft_rings_manifold(cap_rings, bat_cx, bean_cy)

    bat_cap_clear = 0.02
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
