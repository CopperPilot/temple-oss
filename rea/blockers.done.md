# Mechanical / Integration Blocker (`integration.assembly`)

`/opt/venv/bin/python -m rea_hardware gates . --only mech.meshes,mech.openings,integration.assembly,integration.cables,integration.actuators,integration.ports,integration.mating,integration.band,integration.retention,integration.battery_fill,integration.camera_view,integration.containment` passes 14/15 gates and fails only `integration.assembly` due to a collision between the KiCad-exported PCBA (`build/rea/pcba-8e92f78b4cba2e37.stl`) and `purchased.battery` (`rea/spec.yaml`), neither of which can be modified by `case/generate_case.py`:

1. **`integration.assembly` (`pcba intersects battery by 0.55 mm at [6.8, -3.0, 1.5] @ near U4`):**
   - `rea/spec.yaml` locks `purchased.battery` (`LP301020`, `10.0 x 20.0 x 3.0 mm`) at `position_mm: [1.0, -22.5, 1.40]` (`X = 1.0..11.0 mm`, `Y = -22.5..-2.5 mm`, `Z = 1.40..4.40 mm`).
   - In `build/rea/pcba-8e92f78b4cba2e37.stl`, the `0.8 mm` PCB sits at `Z = 0.0..+0.80 mm`, and `ANT1` (`2450AT42A100E`, `5.0 x 2.0 mm`, placed at `x_mm=6.0, y_mm=2.05` on `F.Cu`, i.e., `X = 3.50..8.50 mm`, `Y = -3.05..-1.05 mm`) reaches `Z_max = +1.795 mm`.
   - This causes `ANT1` (`Y >= -3.05 mm`, `Z = 0.80..1.795 mm`) to intersect `purchased.battery` (`Y <= -2.50 mm`, `Z = 1.40..4.40 mm`) by `0.55 mm` in Y (`0.395 mm` in Z).
   - `case/generate_case.py` only generates the 5 enclosure STLs (`lower_shell`, `optical_window`, `thermal_disc`, `pogo_contacts`, `outer_cap`), which all pass with zero collisions.
   - `purchased.battery` is locked by `spec.locked`, and `ANT1` is locked to `side: top, y_mm: 2.0 ± 0.5 mm` in `board.placement` (even at `y_mm = 1.50 mm`, `ANT1` extends to `Y = -2.50 mm`, leaving zero clearance to `battery` at `Y = -2.50 mm`).

## Required Change to Unblock
- Either raise `purchased.battery.position_mm[2]` from `1.40` to `>= 1.95 mm` (and increase `envelope.depth_mm` accordingly if needed to maintain `>= 0.80 mm` `outer_cap` CNC wall thickness above the raised battery), **or** shift `purchased.battery.position_mm[1]` / `ANT1.y_mm` (if `board.placement` is updated) so `ANT1` clears `battery` by at least `0.15 mm` (`enclosure.clearance_floor_mm`).
