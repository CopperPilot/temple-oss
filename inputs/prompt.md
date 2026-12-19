Build a small, kidney/bean-shaped, skin-adhesive optical temple wearable pod like the one in these images. It continuously captures raw multi-wavelength PPG, 3-axis motion, and skin temperature, buffers data in local flash, and streams over Bluetooth Low Energy as a hobbyist wellness data-logger (not a medical device).

The images are concept renders of this product; the file names say the view. Orientation used below: front view, the curved end with the two gold pogo charging contacts at the bottom; "left" and "right" are as seen from the front (convex curve on the left, gentle concave curve on the right).
The names "Temple", "temple.com" must never appear on the design.

## Size
- Overall: 28.0 x 15.0 x 6.5 mm (length x width x thickness). Keep within 1 mm / 10%. Grow only if real parts cannot fit, never by more than 15% on any axis, and record what forced it in `decisions`.
- Kidney/bean planform with smoothly rounded ends (end radii ~7.0 mm), gentle convex left edge and subtle concave right edge. Gently domed outer cap (~2.5 mm dome height), flat skin-facing base (~4.0 mm lower shell height). Target assembled weight < 6.0 g (excluding adhesive pad).

## What it does (all decided with the owner)
- Multi-wavelength reflective PPG (green + IR, plus red) at 100–400 Hz configurable sample rate and programmable LED drive current, with ambient-light rejection and optical isolation between emitter and photodiode.
- 3-axis motion capture at 25–100 Hz with hardware FIFO and interrupt for motion-artifact rejection and activity/posture.
- Skin temperature logging at 1 Hz with ≤0.1–0.2 °C accuracy via direct thermal coupling to the skin-facing side.
- Local non-volatile buffering for ≥48 hours of raw PPG + IMU + temperature data when disconnected from a phone.
- Bluetooth Low Energy (BLE 5.x) wireless streaming with store-and-forward fallback.
- Continuous logging runtime ≥24 hours per charge (target average system current ≤1.5–1.8 mA from a 40–50 mAh LiPo cell), with surface temperature rise < 1.5 °C above skin temperature.
- Battery voltage / state-of-charge monitoring and safe 5 V pogo-pin charging with on-board LiPo protection and thermal limiting.

## Parts decided
- Processor / radio: Ultra-low-power BLE 5.x SoC (nRF52840 or nRF52832-class bare QFN/WLCSP preferred for size; ultra-compact certified module acceptable only if it fits cleanly inside the 24 x 12 mm PCB with antenna keep-out), paired with a 2.4 GHz ceramic chip antenna at the upper end of the PCB with matching network and clear keep-out from ground and the aluminium cap.
- Display: None.
- Optical front end: Integrated multi-wavelength PPG optical sensor module (MAX30101 / MAXM86161 / MAX30102-class package with integrated green/red/IR LEDs, photodiode, ambient-light cancellation, and internal optical barrier), placed on the skin-facing side of the PCB directly behind the flush 6 x 4 mm optical window.
- Motion sensor: Ultra-low-power 3-axis MEMS accelerometer with FIFO and interrupt (e.g., LIS2DW12 / BMA400 / BMA456 class).
- Temperature sensor: Small high-accuracy digital I2C temperature sensor (e.g., TMP117 / MAX30205 class) placed on the skin-facing side of the PCB, thermally coupled via copper vias/thermal pad to the 3.0 mm flush metal thermal disc in the lower shell.
- Local storage: 64 Mbit or 128 Mbit low-power SPI/QSPI NOR flash (e.g., W25Q64JW / W25Q128JW / MX25R6435F class, 1.8 V or 3.3 V matching system rail).
- Battery: Single-cell ~40–50 mAh bare LiPo pouch cell (LP301020 or LP381018 class, ~20 x 10 x 3.0 mm or ~18 x 10 x 3.8 mm, not user-removable), paired with an on-board single-cell LiPo protection IC (DW01/BQ2970-class) and low-Iq linear LiPo charger (~25–50 mA charge current, NTC/thermal regulation, ESD protection on the external 2-pin charging contacts).
- Charging and data: Two flush 1.8 mm diameter gold-plated circular pogo charging contacts (5 V VBUS and GND, 4.5 mm centre-to-centre) on the bottom edge of the matte black resin lower shell. Data over BLE only.
- Debug: Internal SWD (SWDIO, SWCLK, GND, VDD, RESET) test pads on the PCB inner face; zero external footprint.
- Everything not listed is the designer's choice: pick common, in-stock LCSC/JLCPCB parts (prefer 0402 passives and JLCPCB standard 4-layer assembly rules, avoid microvias/BGA <0.4 mm pitch where practical), note choices and power/risk analysis in `decisions`, and move on.

## Every control, port and opening
| Face | What | Where | Size |
|---|---|---|---|
| Back (skin-facing) | Flush dark-tinted optical PPG window | Centred on lower half of back face | 6.0 x 4.0 mm |
| Back (skin-facing) | Flush brushed metal thermal contact disc | Centred on upper half of back face, ~5 mm above optical window | 3.0 mm diameter |
| Bottom edge | Two flush gold circular pogo charging contacts (VBUS, GND) | Centred on bottom edge of black resin lower shell, 4.5 mm pitch | 1.8 mm diameter each |

Nothing else is visible from outside: no other button, LED, hole, screw, or seam feature. Front, left, right, and top faces have zero controls, ports, or openings.

## Construction and build order
- Separate bodies: 1. Bead-blasted silver CNC aluminium domed outer cap (~2.5 mm domed height, with internal clearance/dielectric gap above the upper-end BLE chip antenna to minimize RF detuning); 2. Matte charcoal-black SLA resin lower shell (~4.0 mm height, flat skin-facing base with molded seat for the 6 x 4 mm optical window and 3.0 mm metal thermal disc, press-fit/bonded seating for the two 1.8 mm gold pogo contact pins on the bottom rim, and internal bosses/rails for the PCB and LiPo cell); 3. Single bean-shaped 4-layer rigid PCB (~24 x 12 mm, KiCad edge-cut exported as DXF).
- How it goes together: Press/bond the optical window, 3.0 mm thermal disc, and two bottom-edge gold pogo contacts into the black SLA lower shell; seat the populated 4-layer PCB (PPG module aligned flush behind the optical window, temp sensor thermally coupled to the 3.0 mm disc, pogo pins soldered/contacted to PCB pads); place the LiPo pouch cell with foam/kapton isolation and solder cell leads to PCB B+/B- pads; align and bond/snap the CNC aluminium outer cap onto the lower shell along the perimeter parting lip.
- Build order for the build video: Lower SLA resin shell -> optical window, thermal disc & gold pogo contacts -> 4-layer PCB -> LiPo pouch cell -> CNC aluminium outer cap closing onto the seam.
- Enclosure process: CNC aluminium (outer cap, JLCCNC) + matte charcoal-black SLA resin (lower shell, JLC3DP). The single 4-layer PCB is manufactured and assembled by JLCPCB with LCSC parts.

## Look
- Outer cap: bead-blasted silver CNC aluminium, smooth matte metallic finish.
- Lower shell: matte charcoal-black SLA resin, smooth skin-safe matte finish.
- Pogo contacts: gold-plated brass. Thermal disc: brushed stainless steel/nickel-plated copper. Optical window: flush dark-tinted clear optical acrylic/glass.
- No logo, no text, no markings anywhere on the outside.

## How to work
- Write a complete `rea/spec.yaml` in your first 20 minutes from this brief, then refine it. A part you have not confirmed gets a provisional choice and a `decisions` entry; it does not hold up the spec.
- If a number is still missing after one look, take the typical value, write it in `decisions`, and move on.
- Document in `decisions` / design notes: power budget (average and peak current per block + resulting battery life), optical crosstalk isolation, BLE antenna detuning near skin and metal cap, battery protection & thermal safety, and JLCPCB DFM/LCSC stock notes.


---

## Product brief (agreed with the owner)

# Optical Temple Wearable Pod

A compact, skin-adhesive optical and motion data-logging wearable worn vertically on the temple/forehead. Captures raw multi-wavelength photoplethysmography (PPG), 3-axis motion, and skin temperature for wellness and research indices (heart rate, sleep, optical blood-flow-related proxies, thermal trends), streaming over Bluetooth Low Energy (BLE) with local flash buffering. Not a medical device; makes no clinical or diagnostic claims.

## Size & Weight Target
- **Overall:** 28.0 × 15.0 × 6.5 mm (length × width × thickness), kidney/bean silhouette (convex left edge, gentle concave right edge, smoothly rounded ends).
- **Target weight:** < 6 g excluding disposable adhesive patch.

## Enclosure & Materials (2-Piece Construction)
1. **Outer cap (front):** Gently domed, bead-blasted silver CNC aluminium (~2.5 mm domed height), clean matte metallic finish.
2. **Lower shell (skin-facing base):** Matte charcoal-black SLA resin (~4.0 mm height), providing an opaque light-blocking housing around the optical window, an RF-transparent zone for the 2.4 GHz chip antenna at the top end, and a flat skin-facing surface for double-sided medical-grade adhesive pads.
- Joined along a continuous horizontal parting seam (press-fit lip + adhesive/gasket seal; no external screws).

## External Features by Face
- **Front (outward-facing):** Smooth silver aluminium cap framed by a ~1 mm matte black resin rim. No buttons, LEDs, logos, or text.
- **Back (skin-facing):** Flat matte black resin with:
  - One flush 6.0 × 4.0 mm dark-tinted rectangular optical PPG window centred on the lower half.
  - One flush 3.0 mm diameter brushed metallic thermal contact disc centred on the upper half (~5 mm above the optical window).
- **Bottom edge:** Two flush 1.8 mm diameter gold-plated circular pogo charging contacts (4.5 mm centre-to-centre) set in the black resin lower wall.
- **Left, right, and top edges:** Smooth parting seam only; no buttons, holes, or ports.

## Inside (Electronics)
- **Processor & Radio:** Ultra-low-power BLE 5.x SoC (nRF52840/nRF52832-class bare QFN/WLCSP or micro-module) with 2.4 GHz ceramic chip antenna at the upper end (placed in the resin RF keep-out zone, tuned with skin/metal detuning margin).
- **Optical Front End:** Integrated multi-wavelength PPG sensor module (green + red + IR LEDs, photodiode, ambient-light rejection, internal light barrier, configurable LED drive current & 100–400 Hz sample rate) mounted on the skin-facing side of the PCB directly behind the 6 × 4 mm flush optical window.
- **Motion Sensor:** Ultra-low-power 3-axis MEMS accelerometer with hardware FIFO and interrupt (25–100 Hz) for motion-artifact rejection and posture/activity.
- **Temperature Sensor:** High-accuracy digital skin-temperature sensor (1 Hz, ±0.1 °C class) thermally coupled to the flush 3.0 mm metallic contact disc.
- **Local Storage:** 64–128 Mbit SPI/QSPI NOR flash for ≥48 hours of store-and-forward raw sensor logging when out of BLE range.
- **Power & Battery:** Single-cell ~40–50 mAh LiPo pouch cell (LP301020/LP381018 class) with on-board LiPo protection IC, low-Iq linear charger (NTC thermal cutoff), and battery voltage/SoC monitoring. Target runtime: ≥24 hours continuous PPG + IMU + temp logging per charge; multi-day at reduced duty cycle.
- **Board & Debug:** Single 4-layer rigid PCB (~24 × 12 mm bean outline, DXF edge-cut exported), JLCPCB standard process (0402 passives preferred), internal SWD test pads.

## Intentionally Left Out
- No external button or status LED (fully sealed, clean exterior; wake/pair via charger dock or motion tap).
- No USB-C port or wireless charging coil (keeps thickness ≤6.5 mm and avoids skin-side openings/heat).
- No charging dock/cradle in this build (pod only; pairs with a simple 2-pin 4.5 mm pitch pogo clip).
- Firmware and companion mobile app are outside the hardware build scope.


---

The images are a concept sheet of this one product (file names say the view). They are generated design renders, not photos of an existing product: match their form, proportions, colours and feature positions; where two views disagree, the hero and front views win. The size stated in the brief is binding and the renders are not to scale: never rescale the product from how large a connector, button or hand looks in an image. Every function in the brief is required; if a real part cannot fit, keep the function and record the smallest growth that makes it fit in `decisions`. Fabrication is JLCPCB with LCSC parts: boards, assembly, and JLC CNC or 3D printing for the enclosure.
