# Observation & Scope Notes: Optical Temple Wellness Data-Logger Pod

## Product Form & Visual Reference
- **Silhouette:** Kidney/bean-shaped wearable pod, `28.0 x 15.0 x 6.5 mm` (length x width x thickness), smoothly rounded ends (`r ~ 7.0 mm`), gentle convex left edge, subtle concave right edge (viewed from front).
- **2-Piece Enclosure:**
  - **Outer cap (front):** Gently domed bead-blasted silver CNC 6061-T6 aluminium (`~2.5 mm` dome height), framed by a `~1 mm` matte charcoal-black SLA resin rim. Zero logos, text, buttons, or LEDs.
  - **Lower shell (rear / skin-facing):** Matte charcoal-black SLA resin (`~4.0 mm` height), flat skin-facing base with:
    - Flush `6.0 x 4.0 mm` dark-tinted optical PPG window centered on lower half (`[7.5, 19.5]` in rear view).
    - Flush `3.0 mm` diameter brushed metallic thermal contact disc centered on upper half (`[7.5, 10.5]` in rear view).
  - **Bottom edge:** Two flush `1.8 mm` diameter gold-plated brass pogo charging contacts (`4.5 mm` center-to-center pitch) at `[5.25, 4.5]` (VBUS) and `[9.75, 4.5]` (GND) in bottom view.

## Photo Measurements
- Measured `inputs/02_front.jpg`, `inputs/03_back.jpg`, and `inputs/07_bottom.jpg` using `rea_hardware measure --width-mm 15.0`.
- `03_back.jpg` confirms the upper-half circular thermal disc (`#1`) and lower-half dark optical window centered horizontally on the back face.
- `07_bottom.jpg` confirms the two circular gold pogo contacts centered horizontally on the bottom black resin wall below the parting seam.
- Per brief, binding dimensions are `28.0 x 15.0 x 6.5 mm`.

## Electronics & Z-Stackup Summary
- **PCB:** `24.0 x 12.0 mm` kidney/bean 4-layer rigid PCB, `0.6 mm` thickness (JLCPCB), two-sided assembly.
- **Z-Stackup (exact 6.50 mm):**
  - `Z = -2.00 .. 0.00 mm`: Lower shell back face (`-2.00 mm`), `0.45 mm` flush optical window / `3.0 mm` thermal disc, `1.55 mm` MAX30101EFD+T + bottom-side ICs (`nRF52832`, `LIS2DW12`, `TMP117`, `W25Q128JW`).
  - `Z = 0.00 .. 0.60 mm`: 4-layer PCB.
  - `Z = 0.60 .. 3.80 mm`: `0.20 mm` Kapton isolation + `LP301020` `20 x 10 x 3.0 mm` LiPo cell (top `4 mm` of PCB kept clear for `2450AT42A100E` chip antenna).
  - `Z = 3.80 .. 4.50 mm`: CNC aluminium outer cap (`0.70 mm` wall at dome apex).
