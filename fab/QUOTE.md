# Manufacturing estimate: Optical Wellness Data-Logger Pod

**$658.51 for 5 units ($131.70 each).** A real quote is likely between $463 and $854.

| | Amount |
|---|---:|
| Circuit boards | $69.47 |
| Board assembly | $151.29 |
| Electronic parts | $109.38 |
| 3D printed parts | $5.00 |
| CNC machined parts | $226.62 |
| Bought parts | $29.25 |
| Shipping | $67.50 |
| **Total for 5** | **$658.51** |

Where the numbers come from: $283.44 assumption, $211.54 published, $109.38 live, $54.15 agent.

## Circuit boards: $69.47

### Main board: FR-4, 6 layers (JLCPCB): $69.47

size mm [12.0, 24.0], layers 6, thickness mm 0.8, finish ENIG, quantity 5

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Engineering fee | $60.00 | published | https://jlcpcb.com/blog/42-special-offer-for-6-8-layer-high-precision-pcbs |
| 5 boards, 14 cm2 at $130 per m2 | $0.19 | assumption | our estimate between the 4 and 8 layer rates |
| 0.8 mm thickness | $9.03 | assumption | no published price |
| Small board (under 15 mm) | $0.25 | published | https://jlcpcb.com/help/article/in-what-cases-will-there-be-charged-extra |

## Board assembly: $151.29

### Main board: Standard PCBA, one or both sides (JLCPCB): $151.29

sides 2, smt joints 252, through hole joints 0, part types 37, extended types 0, quantity 5

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Setup, both sides | $51.12 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| Stencil, both sides | $16.42 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| Loading 37 part type(s) | $56.61 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| 2 assembly fixture(s) | $16.42 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| Packing | $0.50 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| 252 SMT joints x 5 boards | $2.02 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| X-ray of 5 BGA/QFN/LGA part type(s) | $8.20 | published | added automatically when the BOM has such parts |

- Warning: boards under 70 x 70 mm are assembled as a panel with rails on Standard PCBA
- Warning: Standard PCBA because of parts on both sides

## Electronic parts: $109.38

### Main board: 37 BOM lines (LCSC): $109.38

bom lines 37, parts per board 67, quantity 5

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 x ANT016008LCS2442MA1 (ANT1) | $1.14 | live | C76585 ANT016008LCS2442MA1 |
| 10 x 1uF 25V (C1, C2) | $0.04 | live | C52923 CL05A105KA5NQNC |
| 10 x 18pF (C9, C10) | $0.02 | live | C1549 0402CG180J500NT |
| 10 x 22pF (C11, C12) | $0.02 | live | C1555 0402CG220J500NT |
| 60 x 100nF (C3, C8, C13, C14...) | $0.17 | live | C1525 CL05B104KO5NNNC |
| 10 x 4.7uF (C16, C25) | $0.06 | live | C23733 CL05A475MP5NRNC |
| 5 x 100pF (C19) | $0.01 | live | C1546 0402CG101J500NT |
| 20 x 1uF (C20, C23, C27, C30) | $0.09 | live | C52923 CL05A105KA5NQNC |
| 5 x 0.8pF (C21) | $0.20 | live | C88902 GJM1555C1HR80WB01D |
| 5 x DNP (0.8pF) (C22) | $0.20 | live | C88902 GJM1555C1HR80WB01D |
| 10 x 10uF 10V (C7, C32) | $0.17 | live | C6119763 CGA0402X5R106M100GT |
| 15 x 10uF (C4, C5, C6) | $0.28 | live | C15525 CL05A106MQ5NUNC |
| 5 x PESD5V0S1BBN (D1) | $0.12 | live | C314264 PESD5V0S1BBN |
| 5 x BSMD0603-075-6V (F1) | $0.34 | live | C914092 BSMD0603-075-6V |
| 10 x 2.2uH (L1, L2) | $0.44 | live | C76797 MLZ1608A2R2WT000 |
| 5 x 3.9nH (L3) | $0.04 | live | C76775 MLG1005S3N9BT000 |
| 5 x FS8205A (Q1) | $0.25 | live | C2830320 FS8205A |
| 5 x SI2301CDS-T1-GE3 (Q2) | $0.43 | live | C10487 SI2301CDS-T1-GE3 |
| 5 x 36k (R1) | $0.01 | live | C43676 0402WGF3602TCE |
| 30 x 10k (R3, R11, R16, R17...) | $0.03 | live | C25744 0402WGF1002TCE |
| 20 x 4.7k (R12, R13, R14, R15) | $0.02 | live | C25900 0402WGF4701TCE |
| 5 x 100R (R5) | $0.01 | live | C25076 0402WGF1000TCE |
| 5 x 1k (R6) | $0.01 | live | C11702 0402WGF1001TCE |
| 5 x 100k (R7) | $0.00 | live | C25741 0402WGF1003TCE |
| 5 x 2.2M (R8) | $0.01 | live | C11490 0402WGF2204TCE |
| 5 x 1M (R9) | $0.00 | live | C26083 0402WGF1004TCE |
| 5 x NRF52832-QFAA-R (U1) | $25.35 | live | C77540 NRF52832-QFAA-R |
| 5 x TPS62740DSSR (U2) | $2.76 | live | C128606 TPS62740DSSR |
| 5 x MAX30101EFD+T (U3) | $37.66 | live | C2859066 MAX30101EFD+T |
| 5 x LIS2DW12TR (U4) | $4.49 | live | C189624 LIS2DW12TR |
| 5 x TMP117AIDRVR (U5) | $7.31 | live | C699536 TMP117AIDRVR |
| 5 x W25Q64JWUUIQ (U6) | $14.22 | live | C6604692 W25Q64JWUUIQ |
| 5 x TPS610995DRVR (U7) | $8.18 | live | C2071098 TPS610995DRVR |
| 5 x MCP73831T-2ACI/OT (U8) | $3.83 | live | C424093 MCP73831T-2ACI/OT |
| 5 x DW01A (U9) | $0.26 | live | C351410 DW01A |
| 5 x 32MHz 12pF (Y1) | $0.47 | live | C9009 X322532MOB4SI |
| 5 x 32.768kHz 12.5pF (Y2) | $0.74 | live | C32346 Q13FC13500004 |

## 3D printed parts: $5.00

### lower_shell: SLA resin (smooth, detailed; appearance parts) (JLC3DP): $5.00

process SLA resin (smooth, detailed; appearance parts), copies 5, volume cm3 0.65, bbox mm [15.9, 28.4, 4.3], material JLC Black Resin, mass g 0.8

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 parts, price found by the review | $5.00 | agent | JLC Black Resin is 'From $1.0' a part; 5 x $1.00. A from-price: the instant quote may be a little higher with the oil finish. |

- Warning: thinnest wall 0.68 mm is under this process's 0.8 mm

## CNC machined parts: $226.62

### optical_window: 3-axis milling (JLCCNC): $107.11

process 3-axis milling, copies 5, volume cm3 0.02, bbox mm [6.0, 4.0, 0.8], material PMMA (Acrylic), mass g 0.0

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Setup and programming | $25.00 | assumption | no published price |
| 5 x machining from a 0.2 cm3 block of PMMA (Acrylic) | $42.11 | assumption | no published price |
| Mirror polishing | $40.00 | assumption | no published price |

- Warning: smaller than the minimum part for this process (5x5x1 mm)

### thermal_disc: CNC turning (round parts: knobs, crowns, standoffs) (JLCCNC): $13.15

process CNC turning (round parts: knobs, crowns, standoffs), copies 5, volume cm3 0.01, bbox mm [3.0, 3.0, 1.3], material SUS304, mass g 0.1

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 parts, price found by the review | $13.15 | agent | 25-pack of 3 mm 18-8 stainless dowel pins (Boltsandnuts M3X8DPA2-25), $13.15. Material only: cutting 1.3 mm slugs and facing them is extra (you or a local shop) |

### pogo_contacts: 3-axis milling (JLCCNC): $6.75

process 3-axis milling, copies 5, volume cm3 0.02, bbox mm [6.3, 4.7, 1.8], material Brass - H59, mass g 0.2

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 parts, price found by the review | $6.75 | agent | 10 x Mill-Max 1947-0-00-15-00-00-03-0 at $0.675 (qty 10 break), 205 in stock; 2 per unit x 5 units. DigiKey shipping not included. |

- Warning: smaller than the minimum part for this process (5x5x1 mm)

### outer_cap: 3-axis milling (JLCCNC): $99.61

process 3-axis milling, copies 5, volume cm3 0.64, bbox mm [15.1, 27.5, 3.3], material Aluminum 6061, mass g 1.7

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Setup and programming | $25.00 | assumption | no published price |
| 5 x machining from a 3.5 cm3 block of Aluminum 6061 | $42.11 | assumption | no published price |
| Anodizing | $22.50 | assumption | no published price |
| Bead blasting | $10.00 | assumption | no published price |

## Bought parts: $29.25

### Single-cell 40 mAh bare LiPo pouch cell (LP301020 class, soldered leads to PCB B+/B-) (Electrokit): $29.25

mpn Akyga LP301020 (AKY0471), copies 5

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 x Akyga LP301020 (AKY0471) | $29.25 | agent | Electrokit (Sweden), Akyga LP301020 3.7 V 40 mAh. 55 SEK each at 1-9 pcs incl. 25% VAT; USD at an assumed 9.4 SEK/USD (rate not checked). 24 in stock on 2026-12 |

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
- Optical window: 6.0 x 4.0 x 0.8 mm light-smoke PMMA, laser-cut and edge-polished (5 + spares): a laser-cutting service, e.g. Ponoko ('from $50' for one acrylic order; no 0.8 mm thickness listed, so 1 mm may be needed), or a local acrylic shop; or a 0.75 mm tinted polycarbonate film cut to size
- Thermal disc: part-off and face five 3.0 x 1.3 mm slugs from a 3 mm stainless dowel pin: you on a small lathe, or a local machine shop (about an hour of work)
- Charging contacts: Mill-Max 1947 target contacts and the wire or solder link from each contact to the J1/J2 pad: DigiKey for the parts; you for fitting them
- LiPo cell (Akyga LP301020): buying and shipping it, and its lithium-shipping paperwork: Electrokit or another cell supplier; outside the EU, a local LiPo distributor
- Charging cradle or clip with 2 spring pogo pins at 4.5 mm pitch (not in the design or BOM): you: a pogo-pin clip or cradle, printed at JLC3DP, with a bought 2-pin pogo connector
- Final assembly of the five units: bond the window, disc and contacts into the shell, Kapton the board, solder the cell leads, seat the PCBA, bond the cap: you; about 30-45 minutes each, plus adhesive cure time
- Firmware, SWD flashing and functional test (PPG on skin, BLE range, charge/protection, flash logging): you; JLCPCB only loads a HEX/BIN you supply, on Standard PCBA
- Skin-adhesive patch (disposable, medical-grade, double-sided): a medical adhesive supplier, e.g. 3M; not priced
- Certification: FCC/CE radio, Bluetooth SIG listing, skin-contact biocompatibility (ISO 10993) of the resin and adhesive, and UN38.3 cell documents for shipping: a test lab; UN38.3 papers come from the cell maker

## Risks

- U3 MAX30101EFD+T (LCSC C2859066): only 11 in stock at LCSC and at JLCPCB on 2026-12-19, and the JLCPCB record shows pre-sale -18. 5 are needed, and a panel build may need 6. Reserve or buy them now, or plan to consign parts from another distributor.
- Flash does not match the spec. rea/spec.yaml asks for 512 Mbit (>=48 h buffer), but the BOM and PCB carry W25Q64JWUUIQ (64 Mbit, C6604692, $2.89). An untracked WSON-8 8x6 footprint suggests a swap is in progress. The 1.8 V 512 Mbit part, W25Q512NWEIQ (LCSC C5830893), costs $17.68 each with a minimum of 10, so about $176.75 instead of $14.22: +$162. W25Q256JWEIQ (C2980994, 256 Mbit) is $5.99 each.
- 6-layer at 0.8 mm may not be offered. JLCPCB's impedance page lists 6-layer stackups only at 1.2/1.6/2.0 mm, and the 6-layer page's FAQ says 1.0-2.0 mm. If JLC forces 1.0 mm, the pod grows from 7.45 mm toward 7.65 mm, past the 15% thickness ceiling.
- All 112 vias are 0.15 mm drill / 0.25 mm pad. That is below the 0.2-0.5 mm range of JLC's free POFV via-in-pad process and inside the 'holes under 0.3 mm cost extra' band; the amount is only shown in an image. The 0.09 mm (3.54 mil) track/space sits at the 3.0-3.5 mil line that adds 20% to 4-8 layer orders.
- Standard PCBA needs a panel of at least 70 x 70 mm with 5 mm edge rails, and the board is 12 x 24 mm. With JLC panelising, a panel holds about 12-15 boards and at least 2 panels get assembled, so parts for 24-30 boards would be bought (about 5-6 x the $109 parts line), more than the 11 MAX30101 in stock. Supply your own panel whose CPL places only 3 boards per panel (6 boards on 2 panels), or confirm partial assembly with JLC support before ordering.
- The bought cell does not fit the cavity. The Electrokit/Akyga LP301020 is 20.5 x 10 x 3 mm with a protection PCM, but the cap and shell pockets are cut for 20.0 x 10.0 mm with 0.02 mm clearance. Measure a sample cell before releasing the CAD.
- lower_shell: the 0.015 mm window seat and 0.02 mm cell clearances are ten times finer than SLA's +/-0.2 mm tolerance, and the 0.68 mm rear floor is under the 0.8 mm minimum. Expect hand-fitting or re-printing.
- outer_cap: the 0.80 mm wall is exactly JLCCNC's minimum for metal. Anodising leaves a rack mark unless a hanging point is allowed on a hidden face, and a 0.02 mm pocket clearance will not survive anodise build-up.
- JLC3DP does not describe any of its black SLA resins as skin-safe or biocompatible, but the shell back touches skin through the adhesive patch.
- Electrokit has 24 cells in stock and ships only within the Nordics/EU. Lithium cells may not travel by air from other sellers.

## Notes from the review

- Economic PCBA does not apply: parts on both sides, and Economic is single-sided. Standard PCBA fees (setup $51.12, stencil $16.42, 2 fixtures $16.42, X-ray $1.64 per QFN/LGA type, feeder $1.53 per type) match https://jlcpcb.com/help/article/pcb-assembly-price. All 37 part types are Extended at JLCPCB.
- The $60 engineering fee in the board line cites https://jlcpcb.com/blog/42-special-offer-for-6-8-layer-high-precision-pcbs, which now returns 404. https://jlcpcb.com/6-layer-pcb says '5pcs 6-layer PCBs starts from $2' with ENIG and free via-in-pad, and states no engineering fee. Treat the board line as unverified until the live quote.
- C22 is DNP but its 0.8 pF part (C88902) was bought in the parts total; dropping it saves $0.20.
- The three micro-parts (window, disc, contacts) are kept under CNC only because the price model cannot remove a part. The disc and contacts carry real bought prices; the window keeps the model's $107 placeholder, and a laser-cut part is likely $50 or less (Ponoko's 'from $50' for one acrylic order, not verified for 0.8 mm).
- Shipping was left at the model's $67.50 for three JLC parcels. DigiKey (contacts) and Electrokit (cells) ship separately and are not included.
- LCSC unit prices for the ICs were re-read on 2026-12-19 and agree with the live lines within a few cents: nRF52832 $5.15, MAX30101 $7.60, W25Q64JW $2.89, TMP117 $1.48, TPS610995 $1.66.

## How to read this

- Priced for 5 units, JLCPCB's minimum board order.
- Prices marked "published" are printed on a JLC page; "live" were read from the parts catalogue when this was made; "assumption" are ours, because JLC gives that price only in its quote tool; "agent" were found and cited by the review.
- Not included: import duty and tax, firmware, certification, packaging, and putting the product together.
- This is an estimate, not a quote. The first real JLC quote should be compared with it line by line.
