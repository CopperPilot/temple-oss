# Manufacturing estimate: Optical Wellness Data-Logger Pod

**$784.70 for 5 units ($156.94 each).** A real quote is likely between $520 and $1,049.

| | Amount |
|---|---:|
| Circuit boards | $69.47 |
| Board assembly | $156.04 |
| Electronic parts | $110.30 |
| 3D printed parts | $1.65 |
| CNC machined parts | $353.44 |
| Bought parts | $26.30 |
| Shipping | $67.50 |
| **Total for 5** | **$784.70** |

Where the numbers come from: $431.81 assumption, $216.29 published, $110.30 live, $26.30 agent.

## Circuit boards: $69.47

### Main board: FR-4, 6 layers (JLCPCB): $69.47

size mm [12.0, 24.0], layers 6, thickness mm 0.8, finish ENIG, quantity 5

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Engineering fee | $60.00 | published | https://jlcpcb.com/blog/42-special-offer-for-6-8-layer-high-precision-pcbs |
| 5 boards, 14 cm2 at $130 per m2 | $0.19 | assumption | our estimate between the 4 and 8 layer rates |
| 0.8 mm thickness | $9.03 | assumption | no published price |
| Small board (under 15 mm) | $0.25 | published | https://jlcpcb.com/help/article/in-what-cases-will-there-be-charged-extra |

## Board assembly: $156.04

### Main board: Standard PCBA, one or both sides (JLCPCB): $156.04

sides 2, smt joints 259, through hole joints 0, part types 39, extended types 0, quantity 5

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Setup, both sides | $51.12 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| Stencil, both sides | $16.42 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| Loading 39 part type(s) | $59.67 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| 2 assembly fixture(s) | $16.42 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| Packing | $0.50 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| 259 SMT joints x 5 boards | $2.07 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| X-ray of 6 BGA/QFN/LGA part type(s) | $9.84 | published | added automatically when the BOM has such parts |

- Warning: boards under 70 x 70 mm are assembled as a panel with rails on Standard PCBA
- Warning: Standard PCBA because of parts on both sides

## Electronic parts: $110.30

### Main board: 39 BOM lines (LCSC): $110.30

bom lines 39, parts per board 68, quantity 5

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 x ANT016008LCS2442MA1 (ANT1) | $1.15 | live | C76585 ANT016008LCS2442MA1 |
| 10 x 1uF 25V (C1, C2) | $0.05 | live | C52923 CL05A105KA5NQNC |
| 10 x 18pF (C9, C10) | $0.02 | live | C1549 0402CG180J500NT |
| 10 x 22pF (C11, C12) | $0.02 | live | C1555 0402CG220J500NT |
| 60 x 100nF (C3, C8, C13, C14...) | $0.13 | live | C1525 CL05B104KO5NNNC |
| 10 x 4.7uF (C16, C25) | $0.06 | live | C23733 CL05A475MP5NRNC |
| 5 x 100pF (C19) | $0.01 | live | C1546 0402CG101J500NT |
| 20 x 1uF (C20, C23, C27, C30) | $0.09 | live | C52923 CL05A105KA5NQNC |
| 5 x 0.8pF (C21) | $0.20 | live | C88902 GJM1555C1HR80WB01D |
| 5 x DNP (0.8pF) (C22) | $0.20 | live | C88902 GJM1555C1HR80WB01D |
| 15 x 10uF (C4, C5, C6) | $0.29 | live | C15525 CL05A106MQ5NUNC |
| 5 x 10uF 10V (C7) | $0.10 | live | C315248 CL05A106MP5NUNC |
| 5 x PESD5V0S1BBN (D1) | $0.12 | live | C314264 PESD5V0S1BBN |
| 5 x NSR0520V2T1G (D2) | $1.59 | live | C99683 NSR0520V2T1G |
| 5 x MF-FSMF035X-2 (F1) | $0.14 | live | C116602 MF-FSMF035X-2 |
| 10 x 2.2uH (L1, L2) | $0.46 | live | C76797 MLZ1608A2R2WT000 |
| 5 x 3.9nH (L3) | $0.04 | live | C76775 MLG1005S3N9BT000 |
| 5 x FS8205A (Q1) | $0.25 | live | C2830320 FS8205A |
| 5 x 22k (R1) | $0.01 | live | C25768 0402WGF2202TCE |
| 30 x 10k (R3, R11, R16, R17...) | $0.03 | live | C25744 0402WGF1002TCE |
| 20 x 4.7k (R12, R13, R14, R15) | $0.02 | live | C25900 0402WGF4701TCE |
| 5 x 2k (R25) | $0.01 | live | C4109 0402WGF2001TCE |
| 5 x 100R (R5) | $0.01 | live | C25076 0402WGF1000TCE |
| 5 x 1k (R6) | $0.01 | live | C11702 0402WGF1001TCE |
| 5 x 100k (R7) | $0.01 | live | C25741 0402WGF1003TCE |
| 5 x 2.2M (R8) | $0.01 | live | C11490 0402WGF2204TCE |
| 5 x 1M (R9) | $0.01 | live | C26083 0402WGF1004TCE |
| 5 x 10k NTC (TH1) | $0.08 | live | C77131 NCP15XH103F03RC |
| 5 x NRF52832-QFAA-R (U1) | $25.46 | live | C77540 NRF52832-QFAA-R |
| 5 x TPS62740DSSR (U2) | $2.77 | live | C128606 TPS62740DSSR |
| 5 x MAX30101EFD+T (U3) | $39.10 | live | C2859066 MAX30101EFD+T |
| 5 x LIS2DW12TR (U4) | $4.51 | live | C189624 LIS2DW12TR |
| 5 x TMP117AIDRVR (U5) | $7.34 | live | C699536 TMP117AIDRVR |
| 5 x W25Q64JWUUIQ (U6) | $14.29 | live | C6604692 W25Q64JWUUIQ |
| 5 x TPS610995DRVR (U7) | $8.22 | live | C2071098 TPS610995DRVR |
| 5 x BQ24040DSQR (U8) | $2.08 | live | C81080 BQ24040DSQR |
| 5 x DW01A (U9) | $0.19 | live | C351410 DW01A |
| 5 x 32MHz 12pF (Y1) | $0.47 | live | C9009 X322532MOB4SI |
| 5 x 32.768kHz 12.5pF (Y2) | $0.75 | live | C32346 Q13FC13500004 |

## 3D printed parts: $1.65

### lower_shell: SLA resin (smooth, detailed; appearance parts) (JLC3DP): $1.65

process SLA resin (smooth, detailed; appearance parts), copies 5, volume cm3 0.66, bbox mm [15.9, 28.4, 4.3], material Imagine Black Resin, mass g 0.8

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 x 0.8 g of Imagine Black Resin at $0.150 per gram | $1.50 | assumption | no per-gram price published; JLC3DP's guide gives $100 to 300 per kg for resin service prints |
| Sandblasting | $0.15 | assumption | no published fee |

- Warning: finish "bead blasting" is not one JLC3DP lists for printed parts

## CNC machined parts: $353.44

### optical_window: 3-axis milling (JLCCNC): $107.11

process 3-axis milling, copies 5, volume cm3 0.02, bbox mm [6.0, 4.0, 0.8], material PMMA (Acrylic), mass g 0.0

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Setup and programming | $25.00 | assumption | no published price |
| 5 x machining from a 0.2 cm3 block of PMMA (Acrylic) | $42.11 | assumption | no published price |
| Mirror polishing | $40.00 | assumption | no published price |

- Warning: smaller than the minimum part for this process (5x5x1 mm)

### thermal_disc: 3-axis milling (JLCCNC): $79.61

process 3-axis milling, copies 5, volume cm3 0.01, bbox mm [3.0, 3.0, 1.3], material SUS304, mass g 0.1

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Setup and programming | $25.00 | assumption | no published price |
| 5 x machining from a 0.2 cm3 block of SUS304 | $42.11 | assumption | no published price |
| Brushing | $12.50 | assumption | no published price |

- Warning: smaller than the minimum part for this process (5x5x1 mm)

### pogo_contacts: 3-axis milling (JLCCNC): $67.11

process 3-axis milling, copies 5, volume cm3 0.01, bbox mm [6.3, 1.6, 1.8], material Brass - H59, mass g 0.1

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Setup and programming | $25.00 | assumption | no published price |
| 5 x machining from a 0.2 cm3 block of Brass - H59 | $42.11 | assumption | no published price |

- Warning: smaller than the minimum part for this process (5x5x1 mm)

### outer_cap: 3-axis milling (JLCCNC): $99.61

process 3-axis milling, copies 5, volume cm3 0.66, bbox mm [15.1, 27.6, 3.4], material Aluminum 6061, mass g 1.8

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Setup and programming | $25.00 | assumption | no published price |
| 5 x machining from a 3.5 cm3 block of Aluminum 6061 | $42.11 | assumption | no published price |
| Anodizing | $22.50 | assumption | no published price |
| Bead blasting | $10.00 | assumption | no published price |

## Bought parts: $26.30

### Single-cell 40 mAh bare LiPo pouch cell (LP301020 class, soldered leads to PCB B+/B-) (another supplier): $26.30

mpn LP301020 3.7V 40mAh, copies 5

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 x LP301020 3.7V 40mAh | $26.30 | agent | Electrokit, Akyga LP301020 3.7V 40mAh (55 SEK incl. 25% VAT at 1-9 pcs; 24 in stock) |

## Shipping: $67.50

### Express shipping (JLC): $67.50

parcels 3, mass kg 0.02

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 3 express parcel(s), 0.0 kg in all | $67.50 | assumption | each JLC site (boards, printed parts, machined parts) ships its own parcel |

## Not done by JLC

- Putting the boards, enclosure and bought parts together (box build): you, or a contract manufacturer
- Writing firmware (JLCPCB only loads a file you give it, on Standard PCBA): you
- FCC, CE and safety certification: a test lab
- optical_window (6.0 x 4.0 x 0.8 mm dark-tinted PMMA): laser-cutting or optics supplier (below JLCCNC 5x5x1 mm min part and 1.5 mm plastic wall; dark-tinted optical PMMA not stocked by JLCCNC)
- thermal_disc (3.0 x 3.0 x 1.3 mm brushed 316L / Ni-plated Cu): Swiss-turning / micro-machining shop or off-the-shelf 3 mm stainless pin/disc (below JLCCNC 5x5x1 mm min; 316L and electroplating not offered)
- pogo_contacts (two 1.8 x 1.8 x 1.15 mm gold-plated brass pins): off-the-shelf gold-plated contact supplier (e.g. Mill-Max) or Swiss-turning + plating shop (below JLCCNC 5x5x1 mm min; electroplating not offered)
- Final assembly and box build of 5 units (bonding window/disc/contacts, Kapton insulation, soldering battery leads to B+/B-, bonding outer_cap): you, or a contract manufacturer
- Firmware development, SWD flashing, and functional/PPG/RF test: you (JLCPCB only flashes a provided HEX/BIN on Standard PCBA as a custom-quoted extra)
- FCC/CE/safety certification, UN38.3 battery shipping compliance, and skin-adhesive patch: test lab / external suppliers

## Risks

- U3 (MAX30101EFD+T, LCSC C2859066) has only 69 units in stock on LCSC (5 needed plus attrition).
- lower_shell rear floor thickness (0.69 mm in case/generate_case.py) is below JLC3DP SLA's 0.8 mm minimum wall limit, and 0.01-0.05 mm recess clearances are tighter than SLA's +/-0.2 mm tolerance.
- JLC3DP standard SLA resins (Imagine Black Resin / JLC Black Resin) are not ISO 10993 skin-safe certified for prolonged wearable skin contact.
- main PCB uses 0.09 mm (3.54 mil) minimum track/space, which is at JLCPCB's 6-layer limit and may trigger the 1.20x fine-track surcharge and void the $2 6-layer promo.
- LP301020 LiPo cells (24 in stock at Electrokit, Sweden) carry UN3480 air-freight restrictions and separate shipping cost.

## Notes from the review

- Standard PCBA ($156.04, published) is required for main due to two-sided placement (52 top, 16 bottom) and 12 x 24 mm size (< 70 x 70 mm requires panel with rails).
- Removing the 3 non-JLC CNC parts (optical_window $107.11, thermal_disc $79.61, pogo_contacts $67.11 = $253.83) and updating battery to $26.30 brings the JLC + battery total to ~$530.72, excluding third-party micro-parts.
- C22 (0.8 pF) is marked DNP in the BOM but was included in the 39-line LCSC parts total ($0.20 for 5).

## How to read this

- Priced for 5 units, JLCPCB's minimum board order.
- Prices marked "published" are printed on a JLC page; "live" were read from the parts catalogue when this was made; "assumption" are ours, because JLC gives that price only in its quote tool; "agent" were found and cited by the review.
- Not included: import duty and tax, firmware, certification, packaging, and putting the product together.
- This is an estimate, not a quote. The first real JLC quote should be compared with it line by line.
