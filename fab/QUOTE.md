# Manufacturing estimate: Optical Wellness Data-Logger Pod

**$654.04 for 5 units ($130.81 each).** A real quote is likely between $463 and $845.

| | Amount |
|---|---:|
| Circuit boards | $69.47 |
| Board assembly | $151.25 |
| Electronic parts | $138.91 |
| 3D printed parts | $5.00 |
| CNC machined parts | $216.66 |
| Bought parts | $5.25 |
| Shipping | $67.50 |
| **Total for 5** | **$654.04** |

Where the numbers come from: $283.44 assumption, $211.50 published, $138.91 live, $20.19 agent.

## Circuit boards: $69.47

### Main board: FR-4, 6 layers (JLCPCB): $69.47

size mm [12.0, 24.0], layers 6, thickness mm 0.8, finish ENIG, quantity 5

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Engineering fee | $60.00 | published | https://jlcpcb.com/blog/42-special-offer-for-6-8-layer-high-precision-pcbs |
| 5 boards, 14 cm2 at $130 per m2 | $0.19 | assumption | our estimate between the 4 and 8 layer rates |
| 0.8 mm thickness | $9.03 | assumption | no published price |
| Small board (under 15 mm) | $0.25 | published | https://jlcpcb.com/help/article/in-what-cases-will-there-be-charged-extra |

## Board assembly: $151.25

### Main board: Standard PCBA, one or both sides (JLCPCB): $151.25

sides 2, smt joints 247, through hole joints 0, part types 37, extended types 0, quantity 5

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Setup, both sides | $51.12 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| Stencil, both sides | $16.42 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| Loading 37 part type(s) | $56.61 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| 2 assembly fixture(s) | $16.42 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| Packing | $0.50 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| 247 SMT joints x 5 boards | $1.98 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| X-ray of 5 BGA/QFN/LGA part type(s) | $8.20 | published | added automatically when the BOM has such parts |

- Warning: boards under 70 x 70 mm are assembled as a panel with rails on Standard PCBA
- Warning: Standard PCBA because of parts on both sides

## Electronic parts: $138.91

### Main board: 37 BOM lines (LCSC): $138.91

bom lines 37, parts per board 65, quantity 5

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
| 15 x 10uF (C7, C32, C33) | $0.26 | live | C6119763 CGA0402X5R106M100GT |
| 15 x 10uF (C4, C5, C6) | $0.28 | live | C15525 CL05A106MQ5NUNC |
| 5 x PESD5V0S1BBN (D1) | $0.12 | live | C314264 PESD5V0S1BBN |
| 5 x BSMD0603-075-6V (F1) | $0.34 | live | C914092 BSMD0603-075-6V |
| 10 x 2.2uH (L1, L2) | $0.44 | live | C76797 MLZ1608A2R2WT000 |
| 5 x 3.9nH (L3) | $0.04 | live | C76775 MLG1005S3N9BT000 |
| 5 x FS8205A (Q1) | $0.25 | live | C2830320 FS8205A |
| 5 x SI2301CDS-T1-GE3 (Q2) | $0.43 | live | C10487 SI2301CDS-T1-GE3 |
| 5 x 49.9k (R1) | $0.01 | live | C25897 0402WGF4992TCE |
| 20 x 4.7k (R12, R13, R14, R15) | $0.02 | live | C25900 0402WGF4701TCE |
| 15 x 10k (R3, R16, R17) | $0.01 | live | C25744 0402WGF1002TCE |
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
| 5 x W25N02JWZEIF (U6) | $43.68 | live | C2962014 W25N02JWZEIF |
| 5 x TPS610995DRVR (U7) | $8.18 | live | C2071098 TPS610995DRVR |
| 5 x MCP73831T-2ACI/OT (U8) | $3.83 | live | C424093 MCP73831T-2ACI/OT |
| 5 x DW01A (U9) | $0.26 | live | C351410 DW01A |
| 5 x 32MHz 12pF (Y1) | $0.47 | live | C9009 X322532MOB4SI |
| 5 x 32.768kHz 12.5pF (Y2) | $0.74 | live | C32346 Q13FC13500004 |

## 3D printed parts: $5.00

### lower_shell: SLA resin (smooth, detailed; appearance parts) (JLC3DP): $5.00

process SLA resin (smooth, detailed; appearance parts), copies 5, volume cm3 0.8, bbox mm [16.0, 28.9, 5.1], material JLC Black Resin, mass g 0.9

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 parts, price found by the review | $5.00 | agent | JLC Black Resin 'Price: From $1.0' per part; 5 x $1.00. A from-price: the instant quote may be slightly higher. |

- Warning: thinnest wall 0.68 mm is under this process's 0.8 mm

## CNC machined parts: $216.66

### optical_window: 3-axis milling (JLCCNC): $107.11

process 3-axis milling, copies 5, volume cm3 0.02, bbox mm [6.0, 4.0, 0.8], material PMMA (Acrylic), mass g 0.0

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Setup and programming | $25.00 | assumption | no published price |
| 5 x machining from a 0.2 cm3 block of PMMA (Acrylic) | $42.11 | assumption | no published price |
| Mirror polishing | $40.00 | assumption | no published price |

- Warning: smaller than the minimum part for this process (5x5x1 mm)

### thermal_disc: 3-axis milling (JLCCNC): $3.19

process 3-axis milling, copies 5, volume cm3 0.01, bbox mm [3.0, 3.0, 1.3], material SUS304, mass g 0.1

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 parts, price found by the review | $3.19 | agent | Pack of 10 Zoro Select 3 x 10 mm A4 stainless dowel pins, $3.19; one pin gives several 1.3 mm slices. Material only: slicing and facing are extra (you or a loca |

- Warning: smaller than the minimum part for this process (5x5x1 mm)

### pogo_contacts: 3-axis milling (JLCCNC): $6.75

process 3-axis milling, copies 5, volume cm3 0.02, bbox mm [6.3, 4.9, 1.8], material Brass - H59, mass g 0.2

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 parts, price found by the review | $6.75 | agent | 10 x Mill-Max 1947-0-00-15-00-00-03-0 at $0.675 (qty-10 break), 205 in stock; 2 per unit x 5 units. Replaces the JLCCNC line (part too small for JLCCNC). DigiKe |

- Warning: smaller than the minimum part for this process (5x5x1 mm)

### outer_cap: 3-axis milling (JLCCNC): $99.61

process 3-axis milling, copies 5, volume cm3 0.47, bbox mm [15.4, 28.3, 2.2], material Aluminum 6061, mass g 1.3

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Setup and programming | $25.00 | assumption | no published price |
| 5 x machining from a 3.0 cm3 block of Aluminum 6061 | $42.11 | assumption | no published price |
| Anodizing | $22.50 | assumption | no published price |
| Bead blasting | $10.00 | assumption | no published price |

## Bought parts: $5.25

### Single-cell >=40 mAh (44 mAh nominal) high-energy-density ultra-thin bare LiPo pouch cell, 10.0 x 20.0 x 2.5 mm max, 3.7 V / 4.2 V, no PCM (protection is on-board), nickel tab leads soldered to PCB B+/B- (another supplier): $5.25

mpn CMB ultra-thin LiPo 3.7V 40mAh-min 2.5x10x20 (custom size of the CMB 3.7V 55mAh 2.5x14x16 ultra-thin cell), copies 5

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 x CMB ultra-thin LiPo 3.7V 40mAh-min 2.5x10x20 (custom size of the CMB 3.7V 55mAh 2.5x14x16 ultra-thin cell) | $5.25 | agent | Spec's named fallback cell, a catalogue 251020 (2.5 x 10 x 20 mm) 3.7 V 25 mAh LiPo: $1.05 each at the 10-piece minimum (no 5-piece tier), unnamed Alibaba suppl |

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
- Optical window: 6.0 x 4.0 x 0.8 mm smoke-tinted PMMA, laser-cut and edge-polished (5 + spares): a local acrylic/laser shop; or LCSC front panels in 1.0 mm black translucent acrylic (design change to 1.0 mm). Ponoko's thinnest grey translucent acrylic is 3.0 mm and its smallest part is 6 mm, so it does not fit.
- Thermal disc: slice and face five 3.0 x 1.3 mm discs from a 3 mm A4 stainless dowel pin: you on a small lathe, or a local machine shop (about an hour)
- Charging contacts: Mill-Max 1947 target contacts, pressed into the shell and wired to J1/J2: DigiKey for the parts; you for fitting them
- LiPo cells: buying, lithium shipping (UN3480/UN38.3 paperwork) and incoming fit check: a cell supplier (CMB custom quote, or a 251020 catalogue cell)
- Charging clip/cradle with 2 spring pogo pins at 4.5 mm pitch (named in the spec, not in the design or BOM): you: a clip printed at JLC3DP with a bought 2-pin pogo connector
- Final assembly of the five units: bond window, disc and contacts into the shell, Kapton the board top, solder cell tabs to B+/B-, seat the PCBA, bond the cap: you; about 30-45 minutes each plus adhesive cure
- Firmware, SWD programming and functional test (PPG on skin, BLE range, charge and protection, NAND logging): you; JLCPCB only loads a file you supply, on Standard PCBA, and there are no SWD pads called out for a fixture
- Disposable medical-grade double-sided skin adhesive patch: a medical adhesive converter (e.g. 3M 1577-type tape cut to shape); not priced
- Certification: FCC/CE radio, Bluetooth SIG listing, skin-contact biocompatibility (ISO 10993) of resin and adhesive, UN38.3 for the cell: a test lab; UN38.3 documents from the cell maker

## Risks

- Battery: the specified 44 mAh 10 x 20 x 2.5 mm cell is a custom CMB build (quote only, likely MOQ and lead time). The 251020 fallback is 25 mAh, which the spec itself rates at ~27 h; catalogue 251020 cells are often ~22 mm long once the seal/tabs are counted, past the 20.0 mm pocket. Measure a sample before releasing the CAD.
- MAX30101EFD+T (C2859066): stock could not be re-read today (LCSC/JLCPCB load stock dynamically); the earlier 2026-12-19 reading was 11 at LCSC with JLCPCB pre-sale. Standard PCBA panelising a 12 x 24 mm board will place more than 5 boards, so reserve parts or consign MAX30101s from another distributor.
- Standard PCBA needs a panel with rails; JLC will panelise the 12 x 24 mm board and may populate every board in the panel, multiplying the $138.91 parts line. Supply your own panel/CPL for 5-6 boards or confirm partial assembly with JLC before ordering.
- 6-layer at 0.8 mm: the 6-layer page's table lists 0.8 mm but its FAQ says 1.0-2.0 mm. If JLC forces 1.0 mm the pod grows ~0.2 mm, close to the 7.475 mm thickness cap.
- Vias (0.15/0.25 mm) and 0.09 mm track/space sit exactly at JLCPCB's multilayer minimums: no margin, and small-hole and fine-line surcharges may appear in the live quote.
- lower_shell: 0.005 mm window seat and 0.02 mm cell/component clearances are far finer than SLA's +/-0.2 mm tolerance, and the 0.68 mm floor is under the 0.8 mm minimum. Expect hand-fitting, shims or reprints.
- outer_cap: 0.80 mm wall is exactly JLCCNC's minimum for metal; anodise build-up and a rack mark need a hidden hanging point and pocket clearance above 0.02 mm.
- JLC Black Resin has no skin-contact or biocompatibility statement on its page, yet the shell back sits on skin through the adhesive patch.
- Optical window tint: the only off-the-shelf thin tinted acrylic found (LCSC 'black translucent', 1.0 mm) has no stated transmission at 527/660/880 nm; a dark tint may starve the green PPG channel. Test a sample.

## Notes from the review

- Expected total about $659 for 5 units (the model's $794.57 with the four line changes above), plus DigiKey, Zoro and lithium-cell shipping, which are not in the quote; the $107.11 optical-window line is still the model's placeholder.
- Board assembly fees check out against https://jlcpcb.com/help/article/pcb-assembly-price: Standard setup $51.12 double-side, stencil $16.42 double-side, $8.21 per fixture, $1.53 per part type feeder, X-ray $1.64 per part at 1-10 pcs. All BOM parts checked are Extended.
- The $60 engineering fee in the board line cites a blog page; https://jlcpcb.com/6-layer-pcb says '5pcs 6-layer PCBs starts from $2', ENIG listed and via-in-pad free, and mentions no engineering fee. Left unchanged; confirm in the live quote.
- C22 is DNP but its part (C88902) is in the parts total; dropping it saves $0.20.
- The thermal disc and pogo contacts remain under 'CNC machined parts' only because the model cannot move a line; they are bought/hand-made, not JLCCNC.
- Shipping left at the model's $67.50 (three JLC parcels); no public JLC shipping price could be verified.

## How to read this

- Priced for 5 units, JLCPCB's minimum board order.
- Prices marked "published" are printed on a JLC page; "live" were read from the parts catalogue when this was made; "assumption" are ours, because JLC gives that price only in its quote tool; "agent" were found and cited by the review.
- Not included: import duty and tax, firmware, certification, packaging, and putting the product together.
- This is an estimate, not a quote. The first real JLC quote should be compared with it line by line.
