# KiCad project

Generated from `rea/spec.yaml` by rea-hardware (fab rules, stackup, outline at the origin, mounting
holes), then completed by the electrical agent. Every placed part carries an `LCSC` field.

Board: 12 x 24 mm, 0.8 mm, 6-layer JLCPCB stackup (F.Cu signal + GND pour, In1 GND, In2 +1V8,
In3 GND, In4 GND, B.Cu signal + GND pour), 0.09 mm track/space. The owner accepted 6 layers over
the brief's 4 (R7).

## Storage (R5)
U6 is a W25N02JWZEIF (LCSC C2962014): a 2 Gbit (256 MB), 1.7-1.95 V SPI NAND in WSON-8-EP 6x8 mm,
installed from its LCSC entry (symbol, footprint, 3D model). It sits at spec (6, 17) +0.3 mm, rotation
90, on the top side. Its pinout is the standard 8-pin SPI one (/CS DO /WP GND DI CLK /HOLD VCC). The
exposed pad (pin 9) goes to GND. /WP and /HOLD are tied directly to +1V8: the bus runs single-bit SPI,
and the nRF52832 has no QSPI. This removed the earlier R18/R19 pull-ups. It holds 48 h of raw
PPG + IMU + temperature data (~977 B/s, ~169 MB) with ~50% margin for ECC and bad blocks (~70 h raw).
The footprint courtyard was widened to enclose its pads (+/-4.45 x +/-3.05 mm).

## Part ratings (checked against each LCSC entry)
| Net (max V) | Parts | Rating | Needed (1.5x) |
|---|---|---|---|
| VBUS_5V / VBUS_POGO_RAW (5 V, PPTC 6 V) | C1 1 uF | 25 V | 7.5 V |
| VBAT (4.2 V) | C2 1 uF / C4, C6 10 uF | 25 V / 6.3 V | 6.3 V |
| DW01_VCC (4.2 V) | C3 100 nF | 16 V | 6.3 V |
| +3V6_VLED (3.6 V) | C7, C32, C33 10 uF; C25 4.7 uF; C26 100 nF | 10 V; 10 V; 16 V | 5.4 V |
| +1V8 (1.8 V) | C5 10 uF 6.3 V, 4.7/1 uF/100 nF parts >= 10 V | >= 6.3 V | 2.7 V |
| RF / crystal / DEC | C0G 50 V parts (0.8, 18, 22, 100 pF) | 50 V | < 2.7 V |

- Boost output (TPS610995, SLVSD88 8.2.2): C7 + C32 + C33 = 3 x 10 uF / 10 V X5R = 30 uF nominal. The
  datasheet asks for >= 20 uF nominal with 2.2 uH and >= 10 uF effective; this gives ~14 uF effective at
  3.6 V bias, plus 4.7 uF + 100 nF at U3 VLED.
- Q2 SI2301CDS (P-MOSFET reverse-polarity protection): its gate is at GND, so |V_GS| <= 5 V on the 5 V
  pogo input; the absolute maximum is +/-8 V.
- Q1 FS8205A: V_DS 20 V on a 4.2 V cell.
- Charge current (MCP73831T-2ACI/OT, I_REG = 1000 V / R_PROG): R1 = 49.9 k 1% (LCSC C25897) gives 20.0 mA,
  0.50C of the >= 40 mAh (44 mAh nominal) 10 x 20 x 2.5 mm ultra-thin cell, inside its 0.5C max charge rating,
  with 1.50 mA (7.5%) termination. The same setting is 0.80C (<= 1C) for the 25 mAh LP251020 drop-in fallback
  (same body and leads), so either cell is charged safely with no board change. BT1 is only the cell's B+/B-
  solder pads (not in the BOM).
- D1 PESD5V0S1BBN (5 V working, bidirectional) on the exposed pogo VBUS pad, followed by the
  BSMD0603-075-6V PPTC F1 (0.45 ohm, 6 V).
- MAX30101 INT (PPG_INT_N) is open drain. It is pulled up by the nRF52832's internal ~13 kohm pull-up on
  P0.03; firmware must enable it. There is no external resistor.

## Programming path
SWD reaches the nRF52832 through top-side pads TP1 SWDIO, TP2 SWDCLK, TP3 RESET_N, TP4 +1V8 and TP5 GND,
along the bottom edge of the board (y 21.5-22.85 mm). A pogo jig flashes the PCBA through them
before final assembly. The SWD pins are not shared with any button or interrupt.

## DFM notes
- Silkscreen: on a board this small every refdes, value and footprint outline is on F.Fab/B.Fab. No
  silkscreen is printed, so there are no silk-over-copper, silk-overlap or silk-edge warnings. Bottom-side
  fab text is mirrored.
- DRC is 0 errors, 0 unconnected, 0 schematic-parity issues. The only remaining warnings are
  `lib_footprint_mismatch`: board copies differ from their library footprints because silk was moved to
  Fab and the WSON courtyard was edited.
- JLCPCB SMD spacing: every pair meets the recommendation except Q1 (FS8205A, SOT-23-6) to U1 (nRF52832
  QFN-48), at 0.41 mm against a recommended 1.0 mm (was 0.21 mm; Q1/U9 is now 0.41 mm, against 0.4 mm).
  The bottom-right column next to U1 is 3.5 mm wide, and a SOT-23-6 land pattern is 2.5 mm across, so
  1.0 mm from the QFN would put Q1's pads inside the 0.3 mm copper-to-edge clearance. Meeting it would
  need the bottom-right cluster (Q1, U9, U7, L2) re-placed. Ask for an assembly review for this pair.
