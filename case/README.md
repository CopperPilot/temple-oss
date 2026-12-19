# Enclosure

`generate_case.py` builds every enclosure part listed in `rea/spec.yaml` (`enclosure.parts`) with
`rea_hardware.cad` (manifold3d) and writes closed STL solids to `case/out/`, in rea's world frame:
X right, Y up, Z out of the board's front face; the board occupies X 0..W, Y -H..0, Z 0..t.

## Bottom-side (B.Cu) height budget

The stack-up is unchanged by the round-3 owner amendments (envelope 7.34 mm, cell at Z 1.60..4.10, cap apex
+4.90). Under the board, the case leaves:

| Region (world XY) | Case material top | Max part height below B.Cu |
|---|---|---|
| Open cavity (everywhere else under the board) | floor Z -1.76 | 1.74 mm (spec limit 1.7 mm) |
| F1 optical window, 6.0 x 4.0 at the U3 position | inner face Z -1.64 | U3 rests on it; others < 1.64 mm |
| F2 bonding collar, r 2.15 around U5 | Z -1.29 | 1.14 mm at 0.15 mm clearance |
| F3/F4 pogo cradles, X J1/J2 +/-1.3, Y -24.6..-21.9 | Z -0.30 | 0.15 mm (pads only) |

The round-3 DFE201610E-2R2M=P2 inductors (L1/L2, 1.0 mm max) and the 0603 22 uF COUT (C7/C32, 0.9 mm max) fit
anywhere in the open cavity and over the collar. In case one lands over a cradle or the collar anyway,
`generate_case.py` exports the PCBA (KiCad 3D, cached in `build/rea/` on the PCB hash), ray-casts its underside,
and notches the cradle/collar to keep `enclosure.clearance_floor_mm` (0.15 mm) to the part. If no part reaches in,
the shell is unchanged. The generator aborts if any part hangs below the cavity floor. **After any B.Cu placement
change, re-run `python case/generate_case.py` and then the mechanical gates.**
