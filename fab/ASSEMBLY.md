# Optical Wellness Data-Logger Pod: manufacturing and assembly

Generated from `rea/spec.yaml` and the board package; the collision, retention and cable gates check the same steps. Directions are in the product frame (+Z is up through the board's top side).

## 1. Boards (fab house: PCB + assembly)

- Fab profile `jlcpcb` allows top and bottom (6 layers, 0.8 mm).
- Assemble on top and bottom. 51 placements on top, 16 on the bottom. (`fab/optical-wellness-pod-cpl.csv`)
- Files:
  - `fab/optical-wellness-pod-gerbers.zip`
  - `fab/optical-wellness-pod-cpl.csv`
  - `fab/optical-wellness-pod-bom.csv`
  - `fab/optical-wellness-pod.step`
  - `fab/optical-wellness-pod-schematic.pdf`

## 2. Bought parts fitted after soldering

| Part | MPN | What it is | Where it goes |
|---|---|---|---|
| battery | LP301020 3.7V 40mAh | Single-cell 40 mAh bare LiPo pouch cell (LP301020 class, soldered leads to PCB B+/B-) | - |

## 3. Final assembly, in order

1. **lower_shell (sla)**. The base the rest is built on.
2. **optical_window (cnc)**: insert along -Z (15 mm travel). Bonded.
   Seated flush into rear recess of lower_shell
3. **thermal_disc (cnc)**: insert along -Z (15 mm travel). Bonded.
   Seated flush into upper rear recess of lower_shell
4. **pogo_contacts (cnc)**: insert along +Y (12 mm travel). Bonded.
   Inserted into bottom rim bores of lower_shell
5. **the assembled board (PCBA)**: insert along -Z (20 mm travel). Held captive by a part fitted later.
6. **battery (Single-cell 40 mAh bare LiPo pouch cell (LP301020 class, soldered leads to PCB B+/B-))**: insert along -Z (20 mm travel). Bonded.
   Placed on Kapton-insulated PCB top face (Z=1.40..4.40 mm) and leads soldered to B+/B-
7. **outer_cap (cnc)**: insert along -Z (25 mm travel). Bonded.
   Aligned and bonded onto lower_shell perimeter parting lip

## 4. Enclosure parts

| Part | Qty | Process | Material | File |
|---|---|---|---|---|
| lower_shell | 1 | sla | Matte charcoal-black SLA resin (JLC3DP) | `fab/mech/lower_shell.stl` |
| optical_window | 1 | cnc | Dark-tinted clear optical acrylic/PMMA | `fab/mech/optical_window.stl` |
| thermal_disc | 1 | cnc | Brushed 316L stainless steel / nickel-plated copper | `fab/mech/thermal_disc.stl` |
| pogo_contacts | 1 | cnc | Gold-plated brass | `fab/mech/pogo_contacts.stl` |
| outer_cap | 1 | cnc | 6061-T6 Aluminium (JLCCNC) | `fab/mech/outer_cap.stl` |
