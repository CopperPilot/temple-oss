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


def make_kidney_polygon(
    cx: float,
    cy: float,
    w: float,
    h: float,
    r: float,
    shift_left: float = 0.78,
    n_pts: int = 160,
) -> np.ndarray:
    """Return a smooth C1-continuous 2D kidney/bean polygon (N, 2) in CCW order.

    Starts from a stadium of width (w - shift_left) and height h, then applies a
    smooth raised-cosine lateral bend toward -X in the waist so the left edge is
    convex, the right edge has a pronounced concave waist, and overall X span is w.
    """
    base_w = w - shift_left
    half_w = base_w / 2.0
    half_h = h / 2.0
    r = min(r, half_w - 0.05, half_h - 0.05)

    y_flat = half_h - r
    x_arc = half_w - r

    # Uniformly sample perimeter of base rounded rectangle in CCW order
    pts: list[tuple[float, float]] = []
    # 1. Top-right arc: 0 -> pi/2
    n_q = n_pts // 6
    n_s = n_pts // 6
    for i in range(n_q):
        a = (i / n_q) * (math.pi / 2.0)
        pts.append((x_arc + r * math.cos(a), y_flat + r * math.sin(a)))
    # Top straight if x_arc > 0
    if x_arc > 1e-4:
        pts.append((0.0, half_h))
    # 2. Top-left arc: pi/2 -> pi
    for i in range(n_q):
        a = math.pi / 2.0 + (i / n_q) * (math.pi / 2.0)
        pts.append((-x_arc + r * math.cos(a), y_flat + r * math.sin(a)))
    # 3. Left flank: +y_flat -> -y_flat
    for i in range(n_s):
        t = i / n_s
        pts.append((-half_w, y_flat * (1.0 - 2.0 * t)))
    # 4. Bottom-left arc: pi -> 3pi/2
    for i in range(n_q):
        a = math.pi + (i / n_q) * (math.pi / 2.0)
        pts.append((-x_arc + r * math.cos(a), -y_flat + r * math.sin(a)))
    if x_arc > 1e-4:
        pts.append((0.0, -half_h))
    # 5. Bottom-right arc: 3pi/2 -> 2pi
    for i in range(n_q):
        a = 1.5 * math.pi + (i / n_q) * (math.pi / 2.0)
        pts.append((x_arc + r * math.cos(a), -y_flat + r * math.sin(a)))
    # 6. Right flank: -y_flat -> +y_flat
    for i in range(n_s):
        t = i / n_s
        pts.append((half_w, -y_flat * (1.0 - 2.0 * t)))

    arr = np.asarray(pts, dtype=np.float64)
    # Apply smooth global kidney bend: x_shift(y) = -shift_left * cos^3(pi * y / h)
    # At y = 0 (waist), shifts -shift_left; at y = +-half_h (tips), shifts 0.
    # Using cos^3 concentrates the bend in the waist so upper/lower lobes stay wide
    # and the concave waist is clearly visible.
    bend = -shift_left * (np.cos(math.pi * arr[:, 1] / h) ** 3)
    arr[:, 0] = arr[:, 0] + bend
    # Normalize X span to exact [cx - w/2, cx + w/2] so overall_width == w
    xmin = float(arr[:, 0].min())
    xmax = float(arr[:, 0].max())
    cur_w = xmax - xmin
    cur_cx = (xmin + xmax) / 2.0
    arr[:, 0] = cx + (arr[:, 0] - cur_cx) * (w / cur_w)
    arr[:, 1] = arr[:, 1] + cy
    return arr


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


def main() -> None:
    bf = cad.board_frame("rea/spec.yaml")
    spec = bf["spec"]

    board_w = bf["board_w"]
    board_h = bf["board_h"]
    board_t = bf["board_t"]
    env_w = bf["env_w"]
    env_h = bf["env_h"]
    corner_r = bf["corner_r"]
    front_origin = bf["front_origin"]
    clearance = float(spec["enclosure"]["clearance_floor_mm"])

    ox, oy, oz = front_origin
    env_cx = ox + env_w / 2.0  # 6.0
    env_cy = oy - env_h / 2.0  # -12.0

    max_bot_h = float(spec["board"]["max_component_height_mm"]["bottom"])  # 1.7
    max_top_h = float(spec["board"]["max_component_height_mm"]["top"])     # 1.4
    bat = bf["purchased"]["battery"]
    bat_x0, bat_y0, bat_z0 = bat["position_mm"]
    bat_w, bat_h, bat_d = bat["dims_mm"]
    bat_z1 = bat_z0 + bat_d  # 4.75

    z_rear = -2.45
    z_cav_bot = -1.76  # clears pcba (-1.7395) with 0.69 mm SLA floor (>= 0.60 mm)
    z_parting_lower = 1.85
    z_parting_cap = 1.87  # balanced parting line matching reference side profile
    z_cap_inner_top = bat_z1 - 0.10  # 4.30 (0.10 mm may_touch with battery)
    z_front = 5.24  # 7.69 mm total depth (0.94 mm CNC cap apex >= 0.80 mm DFM, within envelope 7.75 mm)

    kidney_cx = env_cx - 0.25
    kidney_cy = env_cy - 0.50  # -12.50: centered on battery Y=-22.5..-2.5
    kidney_pts = make_kidney_polygon(
        cx=kidney_cx,
        cy=kidney_cy,
        w=15.90,   # within fidelity.dims (15.0 +/- 1.0) and mech.meshes (+1.0 mm)
        h=28.40,   # within fidelity.dims (28.0 +/- 1.0) and mech.meshes (+1.0 mm)
        r=6.8,     # smooth end radius within envelope.corner_radius_mm=7.0
        shift_left=0.78,
    )

    feats = {f["id"]: f for f in spec["fidelity"]["must_match"]}
    f1, f2, f3, f4 = feats["F1"], feats["F2"], feats["F3"], feats["F4"]

    f1_x, f1_y = feature_world_xy(f1, front_origin, env_w)
    f1_w, f1_h = f1["size_mm"]

    f2_x, f2_y = feature_world_xy(f2, front_origin, env_w)
    f2_d = float(f2["size_mm"][0])

    f3_x = ox + float(f3["center_mm"][0])
    f3_z = oz - float(f3["center_mm"][1])
    f3_d = float(f3["size_mm"][0])

    f4_x = ox + float(f4["center_mm"][0])
    f4_z = oz - float(f4["center_mm"][1])
    f4_d = float(f4["size_mm"][0])

    # 1. LOWER SHELL (SLA matte charcoal-black)
    lower_rings: list[tuple[float, np.ndarray]] = []
    r_bot = 0.85
    n_bot = 12
    for i in range(n_bot + 1):
        a = (i / n_bot) * (math.pi / 2.0)
        z_i = z_rear + r_bot * (1.0 - math.cos(a))
        inset_i = r_bot * (1.0 - math.sin(a))
        lower_rings.append((z_i, inset_polygon_radial(kidney_pts, kidney_cx, kidney_cy, inset_i)))
    # Crisp top rim bevel (0.15 mm) so the full-width black rim uniformly frames the silver cap in front view
    r_top_rim = 0.15
    r_top_z = 0.20
    n_top_rim = 6
    for i in range(n_top_rim + 1):
        a = (i / n_top_rim) * (math.pi / 2.0)
        z_i = (z_parting_lower - r_top_z) + r_top_z * math.sin(a)
        inset_i = r_top_rim * (1.0 - math.cos(a))
        lower_rings.append((z_i, inset_polygon_radial(kidney_pts, kidney_cx, kidney_cy, inset_i)))
    lower_outer_solid = loft_rings_manifold(lower_rings, kidney_cx, kidney_cy)
    lower_shell = lower_outer_solid

    # Hollow out PCB cavity (12.0 x 24.0, r=5.5 + 0.17 clearance)
    cav_clear = clearance + 0.02
    board_r = float(spec["board"]["corner_radius_mm"])
    cav_w = board_w + 2.0 * cav_clear
    cav_h = board_h + 2.0 * cav_clear
    cav_r = board_r + cav_clear
    pcb_cavity = cad.rounded_box(
        cav_w,
        cav_h,
        (z_parting_lower - z_cav_bot) + 2.0,
        r=cav_r,
        at=(-cav_clear, -board_h - cav_clear, z_cav_bot),
    )
    lower_shell = lower_shell - pcb_cavity

    # Clear battery rectangular corners above PCB top
    bat_cav_lower = cad.box(
        bat_w + 2.0 * cav_clear,
        bat_h + 2.0 * cav_clear,
        (z_parting_lower - (bat_z0 - cav_clear)) + 1.0,
        at=(bat_x0 - cav_clear, bat_y0 - cav_clear, bat_z0 - cav_clear),
    )
    lower_shell = lower_shell - bat_cav_lower

    # Cut F1 optical window opening
    fit_gap = 0.05
    win_cut = cad.slot(
        f1_x,
        f1_y,
        w=f1_w + 2.0 * fit_gap,
        h=f1_h + 2.0 * fit_gap,
        depth=2.0,
        r=0.6 + fit_gap,
        z0=z_rear - 0.5,
    )
    lower_shell = lower_shell - win_cut

    # Cut F2 thermal disc bore with a 1.15 mm tall inner bonding collar (clears U5 & U4 at Z=-1.105)
    disc_collar = cad.cylinder(r=2.15, h=1.15, at=(f2_x, f2_y, z_rear), axis="z")
    lower_shell = lower_shell + disc_collar
    disc_cut = cad.hole(f2_x, f2_y, d=f2_d + 0.02, depth=2.0, z0=z_rear - 0.5)
    lower_shell = lower_shell - disc_cut

    # Compute outer Y at F3 and F4 so pogo pins sit flush with the bottom rim
    lower_pts = kidney_pts[kidney_pts[:, 1] < env_cy]
    order = np.argsort(lower_pts[:, 0])
    lower_pts = lower_pts[order]
    y_outer_f3 = float(np.interp(f3_x, lower_pts[:, 0], lower_pts[:, 1]))
    y_outer_f4 = float(np.interp(f4_x, lower_pts[:, 0], lower_pts[:, 1]))

    # Cut F3 & F4 pogo contact bores on bottom rim (-Y) (>= 2.5 mm deep for mech.openings)
    pin_len = 1.15
    pin_protrude = 0.0
    pogo_fit_gap = 0.02
    pogo_bore_len = 4.5
    pogo_bore_y0 = -27.0
    bore_f3 = cad.cylinder(r=f3_d / 2.0 + pogo_fit_gap, h=pogo_bore_len, at=(f3_x, pogo_bore_y0, f3_z), axis="y")
    bore_f4 = cad.cylinder(r=f4_d / 2.0 + pogo_fit_gap, h=pogo_bore_len, at=(f4_x, pogo_bore_y0, f4_z), axis="y")
    lower_shell = lower_shell - bore_f3 - bore_f4

    # 2. OPTICAL WINDOW (F1: 6.0 x 4.0 mm, CNC dark-tinted acrylic, 0.80 mm thick; clears U3 at Z=-1.7395 with <=0.10 mm may_touch)
    optical_window = cad.slot(f1_x, f1_y, w=f1_w, h=f1_h, depth=0.80, r=0.6, z0=z_rear)

    # 3. THERMAL DISC (F2: 3.0 mm dia, CNC brushed 316L/Cu, 1.30 mm thick; clears B.Cu at Y=-5.8)
    thermal_disc = cad.hole(f2_x, f2_y, d=f2_d, depth=1.30, z0=z_rear)

    # 4. POGO CONTACTS (F3 & F4: 1.8 mm dia gold-plated brass pins, contoured flush with outer lower_shell
    # surface and extending inward to PCB bottom edge at Y=-24.0)
    pin_r = f3_d / 2.0
    pin_y0 = -27.0
    pin_y1 = -23.95
    pin_f3 = cad.cylinder(r=pin_r, h=pin_y1 - pin_y0, at=(f3_x, pin_y0, f3_z), axis="y") ^ lower_outer_solid
    pin_f4 = cad.cylinder(r=pin_r, h=pin_y1 - pin_y0, at=(f4_x, pin_y0, f4_z), axis="y") ^ lower_outer_solid
    pogo_contacts = pin_f3 + pin_f4

    # 5. OUTER CAP (CNC 6061-T6 Aluminium, bead-blasted silver smooth continuous dome)
    # 0.70 mm rim inset exposes a uniform ~0.7 mm black lower-shell rim around the cap in front view
    # while keeping smooth continuous pebble curvature and clearing the 10x20x3 mm battery.
    cap_rings: list[tuple[float, np.ndarray]] = []
    cap_rim_inset = 0.65
    crown_end_inset = 5.80
    dome_h = z_front - z_parting_cap
    n_dome = 50
    for i in range(n_dome + 1):
        s = i / n_dome
        theta = s * (math.pi / 2.0)
        inset_i = cap_rim_inset + (crown_end_inset - cap_rim_inset) * ((1.0 - math.cos(theta)) ** 2.5)
        v = math.sin(theta) ** 0.70
        z_i = z_parting_cap + dome_h * v
        cap_rings.append((z_i, inset_polygon_radial(kidney_pts, kidney_cx, kidney_cy, inset_i)))

    outer_cap = loft_rings_manifold(cap_rings, kidney_cx, kidney_cy)

    # Hollow out outer_cap over the battery (battery is in may_touch for outer_cap)
    # ANT1 (0.4 mm tall on 0.4 mm PCB top = Z=0.80 mm) clears z_parting_cap=1.87 without cutting outer_cap.
    bat_cap_clear = 0.02
    bat_cav = cad.box(
        bat_w + 2.0 * bat_cap_clear,
        bat_h + 2.0 * bat_cap_clear,
        (z_cap_inner_top - z_parting_cap) + 0.5,
        at=(bat_x0 - bat_cap_clear, bat_y0 - bat_cap_clear, z_parting_cap - 0.5),
    )
    # Clear F.Cu components (e.g. Q2) that extend past battery X=11.0 up to Z=1.895 + clearance
    pcb_top_cav = cad.box(
        0.90,
        4.20,
        (2.25 - z_parting_cap) + 0.5,
        at=(10.90, -20.50, z_parting_cap - 0.5),
    )
    outer_cap = outer_cap - bat_cav - pcb_top_cav

    out_dir = Path("case/out")
    out_dir.mkdir(parents=True, exist_ok=True)
    cad.export(lower_shell, out_dir / "lower_shell.stl")
    cad.export(optical_window, out_dir / "optical_window.stl")
    cad.export(thermal_disc, out_dir / "thermal_disc.stl")
    cad.export(pogo_contacts, out_dir / "pogo_contacts.stl")
    cad.export(outer_cap, out_dir / "outer_cap.stl")
    print("Exported 5 enclosure STLs to case/out/")


if __name__ == "__main__":
    main()
