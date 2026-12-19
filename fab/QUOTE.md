# Manufacturing estimate: Optical Wellness Data-Logger Pod

**$661.80 for 5 units ($132.36 each).** A real quote is likely between $469 and $855.

| | Amount |
|---|---:|
| Circuit boards | $69.47 |
| Board assembly | $154.32 |
| Electronic parts | $138.35 |
| 3D printed parts | $5.00 |
| CNC machined parts | $216.66 |
| Bought parts | $10.50 |
| Shipping | $67.50 |
| **Total for 5** | **$661.80** |

Where the numbers come from: $283.44 assumption, $214.57 published, $138.35 live, $25.44 agent.

## Circuit boards: $69.47

### Main board: FR-4, 6 layers (JLCPCB): $69.47

size mm [12.0, 24.0], layers 6, thickness mm 0.8, finish ENIG, quantity 5

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Engineering fee | $60.00 | published | https://jlcpcb.com/blog/42-special-offer-for-6-8-layer-high-precision-pcbs |
| 5 boards, 14 cm2 at $130 per m2 | $0.19 | assumption | our estimate between the 4 and 8 layer rates |
| 0.8 mm thickness | $9.03 | assumption | no published price |
| Small board (under 15 mm) | $0.25 | published | https://jlcpcb.com/help/article/in-what-cases-will-there-be-charged-extra |

## Board assembly: $154.32

### Main board: Standard PCBA, one or both sides (JLCPCB): $154.32

sides 2, smt joints 249, through hole joints 0, part types 39, extended types 0, quantity 5

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Setup, both sides | $51.12 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| Stencil, both sides | $16.42 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| Loading 39 part type(s) | $59.67 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| 2 assembly fixture(s) | $16.42 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| Packing | $0.50 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| 249 SMT joints x 5 boards | $1.99 | published | https://jlcpcb.com/help/article/pcb-assembly-price |
| X-ray of 5 BGA/QFN/LGA part type(s) | $8.20 | published | added automatically when the BOM has such parts |

- Warning: boards under 70 x 70 mm are assembled as a panel with rails on Standard PCBA
- Warning: Standard PCBA because of parts on both sides

## Electronic parts: $138.35

### Main board: 39 BOM lines (LCSC): $138.35

bom lines 39, parts per board 66, quantity 5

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
| 10 x 22uF (C7, C32) | $0.35 | live | C84419 GRM188R61A226ME15D |
| 15 x 10uF (C4, C5, C6) | $0.28 | live | C15525 CL05A106MQ5NUNC |
| 5 x PESD5V0S1BBN (D1) | $0.12 | live | C314264 PESD5V0S1BBN |
| 5 x BSMD0603-075-6V (F1) | $0.34 | live | C914092 BSMD0603-075-6V |
| 10 x 2.2uH (L1, L2) | $1.38 | live | C337891 DFE201610E-2R2M=P2 |
| 5 x 3.9nH (L3) | $0.04 | live | C76775 MLG1005S3N9BT000 |
| 5 x FS8205A (Q1) | $0.25 | live | C2830320 FS8205A |
| 5 x SI2301CDS-T1-GE3 (Q2) | $0.43 | live | C10487 SI2301CDS-T1-GE3 |
| 5 x 49.9k (R1) | $0.01 | live | C25897 0402WGF4992TCE |
| 20 x 4.7k (R12, R13, R14, R15) | $0.02 | live | C25900 0402WGF4701TCE |
| 15 x 10k (R3, R16, R17) | $0.01 | live | C25744 0402WGF1002TCE |
| 5 x 909k (R18) | $0.01 | live | C25799 0402WGF9093TCE |
| 5 x 249k (R19) | $0.01 | live | C11425 0402WGF2493TCE |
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
| 5 x TPS61099DRVR (U7) | $6.16 | live | C2842395 TPS61099DRVR |
| 5 x MCP73832T-2ACI/OT (U8) | $4.24 | live | C38066 MCP73832T-2ACI/OT |
| 5 x DW01A (U9) | $0.26 | live | C351410 DW01A |
| 5 x 32MHz 12pF (Y1) | $0.47 | live | C9009 X322532MOB4SI |
| 5 x 32.768kHz 12.5pF (Y2) | $0.74 | live | C32346 Q13FC13500004 |

## 3D printed parts: $5.00

### lower_shell: SLA resin (smooth, detailed; appearance parts) (JLC3DP): $5.00

process SLA resin (smooth, detailed; appearance parts), copies 5, volume cm3 0.8, bbox mm [16.0, 28.9, 5.1], material JLC Black Resin, mass g 0.9

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 parts, price found by the review | $5.00 | agent | JLC Black Resin, 'Price: From $1.0' per part; 5 x $1.00. This is a from-price; the instant quote may be slightly higher. |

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
| 5 parts, price found by the review | $3.19 | agent | One pack of 10 A4 stainless dowel pins, 3 x 10 mm, $3.19; each pin gives several 1.3 mm slices. Material only: slicing and facing are yours or a local shop's. Z |

- Warning: smaller than the minimum part for this process (5x5x1 mm)

### pogo_contacts: 3-axis milling (JLCCNC): $6.75

process 3-axis milling, copies 5, volume cm3 0.02, bbox mm [6.3, 4.9, 1.8], material Brass - H59, mass g 0.2

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 parts, price found by the review | $6.75 | agent | 10 x Mill-Max 1947-0-00-15-00-00-03-0 at $0.675 (qty-10 price), 205 in stock; 2 per unit x 5 units. Replaces the JLCCNC line because the part is too small for J |

- Warning: smaller than the minimum part for this process (5x5x1 mm)

### outer_cap: 3-axis milling (JLCCNC): $99.61

process 3-axis milling, copies 5, volume cm3 0.47, bbox mm [15.4, 28.3, 2.2], material Aluminum 6061, mass g 1.3

| Line | Amount | Basis | Note |
|---|---:|---|---|
| Setup and programming | $25.00 | assumption | no published price |
| 5 x machining from a 3.0 cm3 block of Aluminum 6061 | $42.11 | assumption | no published price |
| Anodizing | $22.50 | assumption | no published price |
| Bead blasting | $10.00 | assumption | no published price |

## Bought parts: $10.50

### Single-cell >=40 mAh (44 mAh nominal) high-energy-density ultra-thin bare LiPo pouch cell, 10.0 x 20.0 x 2.5 mm max, 3.7 V / 4.2 V, no PCM (protection is on-board), nickel tab leads soldered to PCB B+/B- (another supplier): $10.50

mpn CMB ultra-thin LiPo 3.7V 40mAh-min 2.5x10x20 (custom size of the CMB 3.7V 55mAh 2.5x14x16 ultra-thin cell), copies 5

| Line | Amount | Basis | Note |
|---|---:|---|---|
| 5 x CMB ultra-thin LiPo 3.7V 40mAh-min 2.5x10x20 (custom size of the CMB 3.7V 55mAh 2.5x14x16 ultra-thin cell) | $10.50 | agent | This is the spec's named fallback cell, a catalogue 251020 (2.5 x 10 x 20 mm) 3.7 V 25 mAh LiPo from an unnamed supplier listed on bestsuppliers.com. It costs $ |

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
- Optical window: 6.0 x 4.0 x 0.8 mm smoke-tinted PMMA, laser-cut and edge-polished (5 plus spares): a local acrylic/laser shop cutting from tinted sheet. Ponoko's grey translucent acrylic (2.2 mm minimum thickness, 6 mm minimum part) does not fit; LCSC's acrylic panel service is quote-only
- Thermal disc: slice and face five 3.0 x 1.3 mm discs from a 3 mm A4 stainless dowel pin, then brush them: you on a small lathe, or a local machine shop (about an hour)
- Charging contacts: Mill-Max 1947 target contacts, pressed into the shell and wired to J1/J2: DigiKey for the parts; you for fitting them
- LiPo cells: purchase, lithium shipping (UN3480, UN38.3 papers) and an incoming fit check: a cell supplier (a CMB custom quote, or a catalogue 251020 cell)
- Charging clip/cradle with 2 spring pogo pins at 4.5 mm pitch (named in the spec, but not in the design or BOM): you: a clip printed at JLC3DP with a bought 2-pin pogo connector
- Disposable medical-grade double-sided skin adhesive patch: a medical adhesive converter (3M 1577-type tape cut to shape); not priced
- Final assembly of the five units: bond window, disc and contacts into the shell, put Kapton on the board top, solder the cell tabs to B+/B-, seat the PCBA, bond the cap: you; about 30-45 minutes each, plus adhesive cure time
- Firmware, SWD programming and functional test (PPG on skin, BLE range, charging and protection, NAND logging), and RF match tuning of C21/L3/C22 with a VNA: you; JLCPCB only loads a file you supply, on Standard PCBA
- Certification: FCC/CE radio, Bluetooth SIG listing, skin-contact biocompatibility (ISO 10993) of the resin and adhesive, UN38.3 for the cell: a test lab; UN38.3 documents from the cell maker

## Risks

- MAX30101EFD+T (C2859066): LCSC showed 11 in stock (https://www.lcsc.com/product-image/C2859066.html), and 5 are needed. JLCPCB will panelise the 12 x 24 mm board with rails and may populate more than 5 boards, which could take all 11. DigiKey has 4,976 in stock at $12.46 each for 5 (https://www.digikey.com/en/products/detail/analog-devices-inc-maxim-integrated/MAX30101EFD-T/6188733) if the parts must be consigned.
- Standard PCBA on a 12 x 24 mm board means a panel with rails. Supply your own panel and CPL for exactly 5-6 boards, or confirm partial assembly with JLCPCB; otherwise the $138.35 parts line can multiply.
- Battery: the specified 44 mAh 10 x 20 x 2.5 mm cell is a custom CMB build, quote-only, probably with an MOQ and a lead time. The priced 251020 fallback is only 25 mAh, which the spec rates at about 27 h. Catalogue 251020 cells often measure about 22 mm once the seal and tabs are counted, past the 20.0 mm pocket. Measure a sample before ordering the case.
- The 0.15/0.25 mm vias and 0.09 mm track/space sit exactly at JLCPCB's 6-layer minimums, with no margin, so fine-line or small-hole surcharges may appear in the live quote.
- lower_shell: the 0.005 mm window seat and 0.02 mm clearances are far tighter than SLA's +/-0.2 mm tolerance, and the 0.68 mm floor is under the 0.8 mm recommended wall. Expect hand-fitting, shims or reprints.
- outer_cap: the 0.80 mm wall equals JLCCNC's metal minimum. Anodise build-up and the rack mark need a hidden hanging point and more than the 0.02 mm pocket clearance.
- JLC Black Resin's page makes no skin-contact or biocompatibility statement, yet the shell back sits on skin through the adhesive patch.
- Optical window tint: no thin tinted acrylic with a stated transmission at 527/660/880 nm was found. A dark smoke tint may starve the green PPG channel, so test a sample.
- Mill-Max 1947 contacts change the pogo design: the 0.84 mm press-fit pin replaces the flat tail that sits on J1/J2, so the shell bores and the pad connection need rework before the case is ordered.

## Notes from the review

- Expected total is about $662 for 5 units: the model's $797.08 with the four changes above (shell +$3.50, thermal disc -$76.42, contacts -$60.36, battery -$2.00). DigiKey, Zoro and lithium-cell shipping are not included, and the $107.11 optical-window line is still the model's placeholder.
- Board assembly fees match https://jlcpcb.com/help/article/pcb-assembly-price (updated Oct 22, 2026): Standard setup $51.12 for two sides, stencil $16.42 for two sides, $8.21 per fixture (2 for 1-29 boards), $1.53 feeder per part type, X-ray $1.64 per part at 1-10 boards, packing $0.50, handling at least $14.93.
- The $60 engineering fee in the board line cites https://jlcpcb.com/blog/42-special-offer-for-6-8-layer-high-precision-pcbs, which now returns 404. https://jlcpcb.com/6-layer-pcb says '5pcs 6-layer PCBs starts from $2', lists 0.8 mm and ENIG, offers free via-in-pad and mentions no engineering fee. The line is left unchanged; check it in the live quote.
- C22 is DNP, but its part (C88902) is counted in the parts total; dropping it saves $0.20.
- The thermal disc and pogo contacts stay under 'CNC machined parts' only because the model cannot move a line; they are bought or hand-made, not JLCCNC parts.
- Shipping stays at the model's $67.50 (three JLC parcels): https://jlcpcb.com/shipping shows no prices outside checkout.

## How to read this

- Priced for 5 units, JLCPCB's minimum board order.
- Prices marked "published" are printed on a JLC page; "live" were read from the parts catalogue when this was made; "assumption" are ours, because JLC gives that price only in its quote tool; "agent" were found and cited by the review.
- Not included: import duty and tax, firmware, certification, packaging, and putting the product together.
- This is an estimate, not a quote. The first real JLC quote should be compared with it line by line.
