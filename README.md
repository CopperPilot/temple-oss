# Optical Wellness Data-Logger Pod

Compact kidney-shaped skin-adhesive optical wearable pod capturing raw multi-wavelength PPG, 3-axis motion, and skin temperature with local 2 Gbit SPI NAND flash buffering (>=48 h raw) and BLE 5.x streaming.

Generated from photos with [rea-hardware](https://github.com/CopperPilot/rea-hardware): KiCad schematic and PCB, enclosure, manufacturing files, and a gated test suite.

![front: input photo vs build](docs/compare-front.png)

| Front | Rear | Exploded |
|---|---|---|
| ![](docs/render-front.png) | ![](docs/render-rear.png) | ![](docs/render-exploded.png) |

**Build video:** [docs/build-video.mp4](docs/build-video.mp4). Assembly order and insertion paths come from `rea/spec.yaml`, the same ones the collision tests check.

## Verification

Verdict **FAIL**: 62 pass, 3 warn, 2 fail, 0 error, 0 skipped (generated 2026-12-19T17:32:21Z).

| Gate | Status | Detail |
|---|---|---|
| `spec.valid` Scope contract rea/spec.yaml is complete and consistent | PASS | must_match=4, blocks=5, placements=6, purchased=1, enclosure_parts=5, assembly_steps=7, requirements=8, prompt_chars=122 |
| `inputs.present` Input images and prompt are inside the workspace | PASS | images=8 |
| `brand.clean` No third-party brand marks in names, silkscreen, case or docs | PASS | hits=0 |
| `scope.board_fits` Every board fits inside the product's rounded outline, inside its wall | PASS | boards=1 |
| `sourcing.bom` Every placed part has a live, in-stock part at the fab's parts source | PASS | placed_symbols=65, unique_parts=35, extended_parts=20 |
| `kicad.erc` Schematic ERC: 0 errors | PASS | errors=0, warnings=0 |
| `kicad.drc` PCB DRC with schematic parity + zone refill: 0/0/0 | WARN | errors=0, warnings=73, unconnected=0, parity=0, as_saved_errors=0, as_saved_unconnected=0 |
| `kicad.rules` Project rules are no looser than the fab profile; nothing silenced | PASS | fab=jlcpcb, copper_layers=6, tracks=686, vias=106 |
| `board.contract` Board outline, holes and user-facing parts match the spec | PASS | width_mm=12.0, height_mm=24.0, off_centre_mm=0.0 |
| `kicad.models` Every placed footprint has a 3D model on disk | PASS | lcsc_models_misplaced=0, footprints=73, missing=0, unresolved=0, tampered=0 |
| `kicad.refs` Modules with a verified reference symbol use it (no hand-drawn pinouts) | PASS |  |
| `board.antenna` A module's printed antenna sits at the board edge with nothing around it | PASS |  |
| `kicad.parts` Every part sits on the footprint of that exact LCSC part, with its real 3D model (no placeholders) | PASS | parts=68, lcsc_codes=35, wrong_footprint=0, placeholders=0 |
| `board.cable_pinout` Both ends of each board-to-board cable carry the same signal on each wire | PASS |  |
| `board.stackup` The board's layer count, thickness and stackup match the spec and the fab | PASS | stack_mm:main=0.78 |
| `board.high_speed` Declared high-speed groups (DDR, MIPI, USB) are routed, length-matched and on target impedance | PASS |  |
| `board.user_ports` Every receptacle a person plugs into sits behind a case opening | PASS | user_receptacles:main=0 |
| `board.cc_protection` USB-C CC lines are not clamped to VBUS by a rail-referenced ESD array | PASS |  |
| `board.ground_pins` No ground pin is left unconnected | PASS |  |
| `board.cellular_module` The LTE smart module's ground, supply, antennas, SIM, USB and power key are wired as its maker requires | PASS |  |
| `board.pd_autonomous` A USB-PD charging input negotiates with no processor running | PASS |  |
| `board.connector_mating` Every connector mates from a known side, toward its cable, with a clear mating zone in its footprint | PASS | connectors:main=0 |
| `board.ddr` LPDDR4/4X/5 routing meets the SoC design guide: every DDR net grouped, delay/length matched, over solid planes, few vias, on impedance | PASS |  |
| `board.via_structure` Every via is a span the declared build makes (fab.hdi): no stray blind/buried spans, laser and drill limits | PASS | vias=106, via_spans=1, via_types=1, hdi=none |
| `board.courtyards` Every footprint's courtyard encloses all of its pads | WARN | pads_outside_courtyard=11 |
| `board.smd_spacing` Review populated SMD spacing against JLCPCB recommendations | WARN |  |
| `board.routability` Every BGA can escape with this board's rules and layers (channel arithmetic, fan-out room) | PASS |  |
| `board.decoupling` Every decoupling cap on a BGA rail sits within a few mm of a ball of its rail | PASS |  |
| `board.routing_plan` A routing plan (rea/routing-plan.yaml) orders the work and the board follows it | PASS |  |
| `board.route_quality` High-speed routing looks engineered: octilinear, few bends, pairs together, lanes on one layer | PASS |  |
| `board.critical` Critical assembly, timing, USB and power checks have no unresolved findings | PASS |  |
| `board.prototype` Prototype design review with bounded risks and local evidence | PASS |  |
| `board.height_zones` Parts under an overhead part stay below the zone's height limit | PASS |  |
| `board.port_facing` Every user-facing port's connector opens towards its case opening (3D model) | PASS |  |
| `schematic.plan` The schematic follows a written block plan: every part in one block, each block in its own titled area | PASS | blocks=5, sheets=4, parts_in_blocks=73 |
| `schematic.drawing` The schematic is drawn, not listed: parts wired to their neighbours, sheets that are not crowded | PASS | parts=73, sheets=4, wired_share=0.783, island_share=0.0 |
| `review.design` Datasheet-level design review (CopperPilot validate): no open P0 or P1 findings | FAIL | [main] P0: Buck/boost inductors L1 and L2 (MLZ1608A2R2WT000) have Isat = 130 mA, saturating under converter switching cu |
| `schematic.review` Schematic drawing review (looked at, block by block): no open P0 or P1 findings | FAIL | [main] P1: The drawing shows U8 STAT (pin 1) pulled up to +1V8 by R3 and wired as CHG_STAT_N to nRF52832 P0.07, but U8 i |
| `mech.meshes` Enclosure parts exist, are closed solids, and fit the envelope | PASS |  |
| `mech.openings` Every front/rear/edge feature has an opening in the shell, at its size | PASS | features_tested=3 |
| `mech.assembly` Draft assembly: no collisions seated or along insertion paths | PASS | parts=7, pairs=21, sweep_hits=0, min_clearance_mm=0.0 |
| `mech.dfm` Each enclosure part is manufacturable by its process (walls, build size) | PASS |  |
| `fidelity.dims` Key proportions (bezel, edge and centre thickness, overall size) match the reference | PASS | overall_width=15.95, overall_height=28.9, overall_depth=7.34, bezel=4.98, edge_thickness=6.69, center_thickness=7.34, co |
| `integration.assembly` Final assembly with the KiCad-exported PCBA: no collisions | PASS | parts=7, pairs=21, sweep_hits=0, min_clearance_mm=0.0 |
| `integration.cables` Every cable joins two real connectors and fits its route in every pose | PASS |  |
| `integration.actuators` Every button, crown, dial or sensor window physically works its part | PASS |  |
| `integration.ports` Every port opening has its connector right behind it (a plug can mate) | PASS | ports_tested=2 |
| `integration.mating` Every connector faces what mates with it, and every mounting hole sits on a boss (checked on the 3D models) | PASS | checked=0 |
| `integration.band` A wrist band closes round the wrist, its sensor faces the wrist, and a slide-on charger meets its contacts | PASS |  |
| `integration.retention` Every assembled part is held in place by something real (snap, clip, screw, adhesive, press fit, captured) | PASS |  |
| `integration.rf` A radio's antenna is not sealed inside metal (an RF window exists) | PASS |  |
| `integration.battery_fill` In a laptop- or tablet-sized product the battery fills the free space at its height | PASS | fill=0.67, cavity_mm2=298, battery_mm2=200, free_mm2=98 |
| `integration.camera_view` Every camera sees out: its whole field of view clears the case | PASS |  |
| `integration.containment` Nothing internal crosses the outer skin (only keys, windows, lenses and port parts show through) | PASS | checked=3 |
| `fab.package` Gerbers, drill, BOM and CPL exist and agree with the PCB | PASS | placement_errors=0, overlapping_pad_pairs=0, bom_lines=37, placements=65, gerber_files=18, gerber_copper_layers_checked= |
| `video.build` 3D build video exists and actually shows motion | PASS | seconds=31.1, frames=932, moving_fraction=0.84 |
| `film.motion` Build film: no part passes through another, camera outside every part, product in frame and facing the viewer, no z-fighting | PASS |  |
| `tests.integrity` Generated test suite is the rea template, unmodified | PASS |  |
| `fidelity.judge` Independent visual judge: renders match the reference photos | PASS | score=7.0, features=4, requirements_score=7 |
| `board.fit` Internal board: the outline fits the space the vehicle model gives it | PASS | applies=False |
| `film.review` Film critic: a viewer understands the product from the build film | PASS |  |
| `spec.locked` Scope contract unchanged since scope (or changes justified) | PASS | changed_keys=0 |
| `system.valid` System spec: modules, interfaces, power tree, assembly order are consistent | PASS |  |
| `system.modules` Every built module passes all of its own gates | PASS |  |
| `system.assembly` Modules do not collide with each other, seated or along system insertion paths | PASS |  |
| `system.cables` Every inter-module cable plugs into a real port on each module and is long enough | PASS |  |
| `system.film` System film: the camera never inside a module | PASS |  |

Run them yourself: `pip install rea-hardware[video]` then `make test` (one pytest case per gate).

## Bill of materials

39 lines; full file: `fab/optical-wellness-pod-bom.csv`.

| Designators | Part | LCSC |
|---|---|---|
| ANT1 | ANT016008LCS2442MA1 | C76585 |
| C1,C2 | 1uF 25V | C52923 |
| C9,C10 | 18pF | C1549 |
| C11,C12 | 22pF | C1555 |
| C3,C8,C13,C14,C15,C17,C18,C24,C26,C28,C2 | 100nF | C1525 |
| C16,C25 | 4.7uF | C23733 |
| C19 | 100pF | C1546 |
| C20,C23,C27,C30 | 1uF | C52923 |
| C21 | 0.8pF | C88902 |
| C22 | DNP (0.8pF) | C88902 |
| C7,C32 | 22uF | C84419 |
| C4,C5,C6 | 10uF | C15525 |
| D1 | PESD5V0S1BBN | C314264 |
| F1 | BSMD0603-075-6V | C914092 |
| L1,L2 | 2.2uH | C337891 |
| L3 | 3.9nH | C76775 |
| Q1 | FS8205A | C2830320 |
| Q2 | SI2301CDS-T1-GE3 | C10487 |
| R1 | 49.9k | C25897 |
| R12,R13,R14,R15 | 4.7k | C25900 |
| R3,R16,R17 | 10k | C25744 |
| R18 | 909k | C25799 |
| R19 | 249k | C11425 |
| R5 | 100R | C25076 |
| R6 | 1k | C11702 |
| R7 | 100k | C25741 |
| R8 | 2.2M | C11490 |
| R9 | 1M | C26083 |
| U1 | NRF52832-QFAA-R | C77540 |
| U2 | TPS62740DSSR | C128606 |
| U3 | MAX30101EFD+T | C2859066 |
| U4 | LIS2DW12TR | C189624 |
| U5 | TMP117AIDRVR | C699536 |
| U6 | W25N02JWZEIF | C2962014 |
| U7 | TPS61099DRVR | C2842395 |
| U8 | MCP73832T-2ACI/OT | C38066 |
| U9 | DW01A | C351410 |
| Y1 | 32MHz 12pF | C9009 |
| Y2 | 32.768kHz 12.5pF | C32346 |

Off-board parts:

- **battery**: Single-cell >=40 mAh (44 mAh nominal) high-energy-density ultra-thin bare LiPo pouch cell, 10.0 x 20.0 x 2.5 mm max, 3.7 V / 4.2 V, no PCM (protection is on-board), nickel tab leads soldered to PCB B+/B- CMB ultra-thin LiPo 3.7V 40mAh-min 2.5x10x20 (custom size of the CMB 3.7V 55mAh 2.5x14x16 ultra-thin cell) (https://cmbatteries.com/?p=22753)

## Manufacture

Fab profile: `jlcpcb`, 6 layers, 0.8 mm. Upload `fab/*-gerbers.zip`, then the BOM and CPL CSVs for assembly. Print the enclosure STLs in `case/out/` (sla).

## Rebuild

```
make all      # case, fab, renders, video, tests, README
make test     # gates only
```

## Scope

- In scope: flush dark-tinted optical PPG window, flush brushed metal thermal contact disc, VBUS gold pogo charging contact, GND gold pogo charging contact
- Out of scope: disposable medical-grade double-sided skin adhesive patch, external 2-pin 4.5 mm pitch pogo charging clip/cradle, firmware and companion mobile application
- Decision: How do LiPo cell, 0.6 mm double-sided PCB, and 1.55 mm MAX30101 fit within the 15% thickness growth limit (<= 7.475 mm)? -> Use 2.0 mm thick 30 mAh LP201020 cell (Z = 1.75..3.75 mm) and set envelope.depth_mm to 6.95 mm (+6.9% vs 6.5 mm target) (Stack-up: rear lower_shell/optical_window to Z = -2.55 mm (clears B.Cu down to -1.74 mm with >=0.80 mm window thickness) + PCB (-0.30..+0.30 mm) + F.Cu components (+0.30..+1.595 mm) + 0.155 mm Z-gap to 2.0 mm LP201020 at Z = +1.75..+3.75 mm + 0.65 mm smoothly domed CNC Al outer_cap apex to Z = +4.40 mm = 6.95 mm total depth (within 10% target and well below 15% cap).)
- Decision: Round 1 visual & mechanical fixes: U3 optical alignment, window tint, and outer cap dome -> Rotate U3 (MAX30101EFD+T) from 0 to 90 deg in board.placement, specify dark smoke tint on optical_window, and specify smooth continuous dome on outer_cap (MAX30101 OESIP-14 package is 3.3 x 5.6 mm at rot_deg=0; rotating 90 deg aligns its 5.6 mm length with the horizontal 6.0 x 4.0 mm F1 optical window without clipping. Darker tint conceals internal PCB/passives while passing green/red/IR PPG.)
- Decision: Power budget and battery life estimate -> 1.8 V digital rail (TPS62740, 360 nA Iq) + fixed 3.6 V VLED boost (TPS610995, 1 uA Iq) from 30 mAh LP201020 cell (Average current: MAX30101 (100 Hz duty-cycled LEDs ~0.75 mA at 3.6 V -> ~1.6 mW; ~0.55 mA from 3.7 V cell) + nRF52832 BLE/logging (~0.45 mA at 1.8 V -> ~0.25 mA from cell) + LIS2DW12 50 Hz (~0.005 mA) + TMP117 1 Hz (~0.004 mA) + W25Q128JW periodic page write (~0.10 mA) = ~0.91 mA avg (peak ~35 mA during brief BLE TX/LED pulse). 30 mAh / 0.91 mA = ~33 h runtime (>=24 h target). Surface temp rise < 0.3 C (< 1.5 C limit).)
- Decision: Optical crosstalk isolation -> MAX30101EFD+T with integrated internal optical barrier + opaque charcoal-black SLA lower shell pocket (MAX30101 includes an internal opaque barrier between LEDs and photodiode; flush 6.0x4.0 mm window sits in a tight opaque black SLA pocket directly against the sensor face to prevent light piping.)
- Decision: BLE antenna detuning near skin and aluminium cap -> 2450AT42A100E chip antenna at upper PCB tip (y_mm=2.0) in 4.0 mm ground-clear keep-out zone, enclosed by SLA resin lower shell and dielectric gap under Al cap (Upper 4 mm of PCB is kept clear of battery and ground planes; SLA resin rim/keep-out and >1.5 mm gap to the Al cap dome allow pi-network tuning to compensate for skin/cap loading.)
- Decision: VBUS charging headroom, battery protection, thermal safety, and JLCPCB DFM -> DW01A + FS8205A 1S protection + BQ24040DSQR set to 24.5 mA (R1=22k C25768, 0.61C for 40 mAh LP301020) with 10k NTC + ESD5Z5.0 + low-R PPTC MF-FSMF035X-2 (C116602, 1.4 ohm max) + NSR0520V2T1G; fixed TPS610995DRVR (C2071098); 0.8 mm 6-layer JLCPCB process (Replacing 10 ohm SMD0603-010-24V with 1.4 ohm max MF-FSMF035X-2 keeps VBUS drop <=0.30 V across F1+D2 so 4.75 V min USB input still charges to 4.20 V. All BOM parts verified in stock on LCSC; 0402 passives and >=0.4 mm pitch QFN/WSON packages with JLCPCB 6-layer via-in-pad.)
- Decision: How to resolve 12x24 mm 4-layer PCB routing infeasibility (40 DRC unconnected items)? -> Upgrade fab.layers from 4 (0.6 mm) to 6 (0.8 mm JLCPCB standard with free filled/capped via-in-pad) and swap U6 NOR flash from W25Q128JWPIQ (WSON-8 5x6 mm) to W25Q64JWUUIQ (USON-8 3x4 mm, LCSC C6604692) (Adding In3.Cu and In4.Cu signal layers plus JLCPCB 6-layer via-in-pad eliminates GND/+1V8 plane fragmentation and provides escape channels for 0.4 mm-pitch U1 (QFN-48) and U8 (WSON-10). Switching U6 to W25Q64JWUUIQ (3x4 mm, 12 mm^2 vs 30 mm^2) frees 18 mm^2 on F.Cu while still meeting the brief's 64-128 Mbit >=48h storage requirement.)
- Decision: How to restore requested 40-50 mAh battery capacity within the 15% thickness limit (<= 7.475 mm)? -> Replace 30 mAh LP201020 (2.0 mm thick) with 40 mAh LP301020 (20.0 x 10.0 x 3.0 mm) at Z = 1.40..4.40 mm and set envelope.depth_mm to 7.45 mm (+14.6% vs 6.5 mm target) (F.Cu components under the battery (U1 QFN-48 0.85 mm, U6 USON-8 0.60 mm, 0402 passives) sit <= +1.25 mm on the 0.8 mm PCB (ANT1 at 1.1 mm is in the top 4 mm keep-out clear of the battery). With 0.15 mm Kapton isolation, LP301020 sits at Z = 1.40..4.40 mm, plus 0.60 mm Al cap apex (Z = +5.00 mm) and rear shell to Z = -2.45 mm = 7.45 mm total depth (<= 7.475 mm 15% limit), yielding ~44 h runtime at 0.91 mA avg.)
- Decision: How to eliminate the 2.7 mm thermal disc (F2) vs TMP117 (U5) vertical offset, 0.12 mm pogo protrusion, and J2/R25 courtyard overlap? -> Move F2.center_mm from [7.5, 10.5] to [7.5, 7.8] and U5 board.placement y_mm from 8.5 to 5.8 (both world Y = -5.8 mm); mandate 0.0 mm flush pogo protrusion for F3/F4; enforce >= 0.25 mm courtyard clearance between J2 and R25 on B.Cu (Aligning F2 and U5 at world Y = -5.8 mm places TMP117 directly behind the 3.0 mm thermal disc for optimal skin-temperature coupling. Setting F3/F4 pogo pins flush (0.0 mm proudness) removes the bottom-rim bumps visible in renders, and the freed 6-layer routing/area resolves the J2/R25 courtyard overlap on B.Cu.)
- Decision: Owner P1 #1: How to fix charger ISET out of BQ24040DSQR datasheet range (50 mA minimum)? -> Replace U8 (BQ24040DSQR) with MCP73831T-2ACI/OT (LCSC C424093, SOT-23-5, 15-500 mA range) and size R1 to 36k 1% 0402 (0402WGF3602TCE, LCSC C43676) (MCP73831T-2ACI/OT is characterized down to 15 mA (R_PROG 2.0-66.7 kohm). With R1 = 36k 1%, I_CHG = 1000/36 = 27.8 mA (inside 20-30 mA, 0.69C for 40 mAh LP301020) and 7.5% termination = 2.08 mA (inside 2-3 mA).)
- Decision: Owner P1 #2: How to meet TPS610995DRVR >= 20 uF minimum output capacitance on +3V6_VLED under 3.6 V DC bias? -> Add C32 (10 uF 10 V X5R 0402, CGA0402X5R106M100GT, LCSC C6119763) in parallel with C7 right at U7 output (Two 10 uF 10 V X5R caps (C7+C32) at U7.VOUT plus downstream MAX30101 VLED+ bypass (4.7 uF + 100 nF) provide >= 24.8 uF nominal COUT on +3V6_VLED, maintaining >= 20 uF effective capacitance under 3.6 V DC bias. Superseded 2026-12-19: that figure was not datasheet-based; see the C33 decision below.)
- Decision: Owner P1 #3: How to keep U8.IN >= 4.50 V at 4.75 V USB minimum input? -> Replace D2 (NSR0520V2T1G) with P-MOSFET reverse-polarity ideal-diode stage Q2 (SI2301CDS-T1-GE3, LCSC C10487, <=100 mohm) and replace F1 (MF-FSMF035X-2, 1.4 ohm) with BSMD0603-075-6V (LCSC C914092, <=0.45 ohm) (At 50 mA peak input current and 4.75 V min USB, combined drop across F1 (<=22.5 mV) and Q2 (<=5 mV) is <=28 mV, keeping U8.VDD >= 4.72 V (>= 4.50 V). MCP73831 internal reverse blocking limits VBAT back-leakage to <= 2 uA when VBUS=0.)
- Decision: Owner DRC & routing: How to clear all 76 DRC violations, 68 unconnected items, and courtyard overlaps? -> Enforce JLCPCB 6-layer standard rules (0.09 mm trace/space, 0.2/0.4 mm via, 0.30 mm edge clearance), In1.Cu solid GND, In2.Cu +1V8, 4 signal layers (F.Cu, In3.Cu, In4.Cu, B.Cu), separate D1/Q2/F1 and J2/R25 courtyards, rip up broken manual tracks, run FreeRouting to 0/0/0, and refill all zones (Replacing overlapping SOD-523 D2 with separated SOT-23 Q2, removing manual pad-colliding vias/tracks, and routing cleanly with FreeRouting under JLCPCB 6-layer rules eliminates hole_clearance, solder_mask_bridge, shorting_items, and unconnected nets.)
- Decision: Owner fidelity & metadata sync: Restore >=7/10 enclosure fidelity and sync ANT1/L1/L2 MPNs -> Maintain exact 8/10 enclosure appearance in fidelity/enclosure/R8; update ANT1 to ANT016008LCS2442MA1 (LCSC C76585) and set L1/L2 to explicit 2.2 uH MPN MLZ1608A2R2WT000 (LCSC C76797) (Preserves the verified bead-blasted silver CNC Al dome, ~1 mm matte black resin rim, flush rear optical window/thermal disc, and flush bottom pogo contacts without protrusions, while aligning spec.yaml MPNs with power.kicad_sch and TPS62740/TPS610995 2.2 uH datasheet specs.)
- Decision: Reviewer R5: 64 Mbit (8 MB) U6 holds only ~2-3 h of raw PPG+IMU+temp (~977 B/s, ~169 MB per 48 h); how is the >=48 h buffer met? -> Replace U6 W25Q64JWUUIQ (USON-8 3x4 mm, 64 Mbit) with W25Q512NWEIQ (WSON-8 6x8 mm, 512 Mbit / 64 MiB, LCSC C5830893, 1215 in stock; alternate GD25LB512MEYIGR C3202803), placed on F.Cu under the battery (board.placement U6 top x=6.0 y=17.0 rot 90, +/-1.5 mm), and adopt a documented tiered decimation/compression storage scheme (Largest in-stock 1.8 V SPI NOR that fits: 1 Gbit parts are unavailable on LCSC, 512 Mbit BGA options (W25Q512NWBIQ, S26KS512) have zero stock, and 256 Mbit (W25Q256JWPIQ 5x6) would give only 188 B/s for 48 h, forcing IMU below the R3 25 Hz floor. WSON-8 6x8 (48 mm^2, 0.75 mm max height) fits on F.Cu below the LP301020 cell (<= +1.25 mm F.Cu limit) away from the ANT1 4 mm keep-out; same 8-pin SPI pinout so U6.CLK/DI/DO/CS nets are unchanged. Storage proof (64 MiB x 0.97 usable = 65.0 MB): Tier 0 lossless (PPG 3x100 Hz 2nd-order delta+Rice ~7 bit, IMU 25 Hz delta+Rice, temp 1 Hz, 3% framing) ~330 B/s -> 57.0 MB/48 h (54.7 h); Tier 1 fixed-width worst case (green 50 Hz/16 bit, red+IR 25 Hz/16 bit, IMU 25 Hz 3x12 bit, temp, 2% framing) 321 B/s -> 55.4 MB/48 h (56.2 h) regardless of signal entropy; a rate governor switches to Tier 1 if projected capacity < 50 h. Flash power: one 256 B page program per ~0.8 s plus one 4 KB sector erase per ~12 s averages <= 0.1 mA, unchanged from the existing power budget (R6 still >= 24 h). Board stays 6-layer (see the 2026-12-19 owner R7 decision). Superseded on 2026-12-19 by the W25N02JWZEIF owner decision below.)
- Decision: Owner R5 (2026-12-19): which storage part, and how is >=48 h met without lossy decimation? -> Replace U6 W25Q512NWEIQ (512 Mbit NOR, C5830893) with W25N02JWZEIF (2 Gbit SPI NAND, WSON-8-EP 6x8 mm, LCSC C2962014, checked live: 282 in stock, extended part). Same 8-pin SPI pinout and nets (U1.P0.14-P0.17 to CLK/DI/DO/CS); exposed pad to GND. Placement stays top, x=6.0 y=17.0 rot 90 (+/-1.5 mm); the electrical stage installs the real LCSC symbol/footprint/STEP with rea-hw lcsc-part and places U6 at rot 90 so board.contract matches. bom/placement role renamed nor_flash -> nand_flash. Tier-0/Tier-1 decimation scheme dropped. (Raw capture is ~977 B/s = ~169 MB per 48 h. 256 MiB = 268.4 MB stores ~76 h raw, ~70 h after the bad-block reserve (<=40 of 2048 128 KB blocks), ECC/spare handling and page framing: ~50% margin with no compression. Power: 2 KB page program every ~2.1 s and a 128 KB block erase every ~2.2 min plus <=20 uA standby average <= ~0.03 mA, below the 0.1 mA NOR allowance, so R6 is unchanged.)
- Decision: Owner R5 consequence: where does a 0.80 mm-max WSON-8 6x8 fit, and what does it cost in thickness? -> U6 stays on the PCB top under the cell. Lift purchased.battery from Z=1.40 to Z=1.60 mm (keep the 40 mAh LP301020), set envelope.depth_mm to 7.85 mm and fidelity overall_depth to 7.6 +/-0.3 mm. The mechanical stage must recover what it can toward 6.5 mm. (The previous W25Q512NWEIQ attempt (same 6x8 WSON body, 0.751 mm STEP) failed integration.assembly by 0.15 mm against the cell: the PCBA exporter puts the board top at Z=0.795, not +0.40, so the real headroom under the cell is 0.605 mm. The bottom side cannot take a 6x8 mm part: its 24 mm length is already used by U5/thermal disc, the 6x6 mm U1, U3 behind the window and the J1/J2 contacts. The top outside the cell has only 1 mm side strips and the antenna end. Measured case today: Z -2.44..+5.20 = 7.64 mm; +0.20 mm gives 7.84 mm (+20.6% vs 6.5 mm). This exceeds the brief's 15% cap (7.475 mm), as the previous 7.64-7.75 mm build already did. The owner should know: staying <=7.475 mm with this NAND needs a thinner cell (e.g. 2.5 mm / ~25 mAh class, ~7.4 mm, ~27 h at 0.93 mA). That trades R6 margin and the brief's 40-50 mAh cell, so it was not chosen without the owner.)
- Decision: Owner R7 (2026-12-19): 4-layer brief vs 6-layer board -> Owner decision: accept the JLCPCB 6-layer 0.8 mm standard stackup; it supersedes the brief's 4-layer request. R7 is met by the 6-layer JLCPCB board. (Owner's reason: a 24 x 12 mm double-sided board carries a 0.4 mm-pitch QFN-48 SoC, an RF match and a PPG front end; JLCPCB 6-layer standard process covers 0.09 mm trace/space and resin-filled, capped via-in-pad. The earlier 4-layer route left 40 unconnected items.)
- Decision: Owner R8 (2026-12-19): enclosure form -> outer_cap is one gentle continuous ~2.5 mm dome (no mesa, no steep shoulder); the black lower shell is the dominant side band with the silver cap edge a thin band above it; thickness as close to 6.5 mm as parts allow (<=7.85 mm envelope, see U6 decision); optical window flush with no light sliver at its left edge. (Owner review of the reference iso/side views against the last render. Implemented in case/ by the mechanical stage; the spec carries it in R8, enclosure finish and envelope.)
- Decision: Owner electrical cleanup (2026-12-19): boost output capacitance note vs C7/C32 -> Add C33 (10 uF 10 V X5R 0402, CGA0402X5R106M100GT, LCSC C6119763, same part as C7/C32) in parallel at U7.VOUT: 3x10 uF = 30 uF nominal. Correct the note to the datasheet: TPS61099x needs >=20 uF nominal output capacitance with a 1-2.2 uH inductor (SLVSD88 8.2.2), and ROC COUT is 10 uF min / 20 nom / 100 max. (The old '>=24.8 uF' figure was not from the datasheet, and 2x10 uF 0402 X5R derates to ~8-10 uF at 3.6 V, at the 10 uF ROC floor. Three parts give ~13-15 uF effective, plus 4.7 uF at U3 VLED. The other cleanup items (U3/U1/U4 schematic P1s, ERC symbol sync, D1/F1 pin types, PCB silk, dangling vias, Q1/U9 and Q1/U1 spacing) are hardware/ work with no spec change; R7 now states them as acceptance criteria.)
- Decision: Reviewer R1 not_met (2026-12-19): the 7.85 mm envelope is +20.8% over 6.5 mm and breaks the brief's 15% hard limit (<= 7.475 mm). How does the U6 NAND / cell stack-up change? -> Keep U6 W25N02JWZEIF (owner R5 decision, LCSC C2962014, 282 in stock) at its top-side placement under the cell. Replace the 3.0 mm 40 mAh LP301020 with a 2.5 mm 25 mAh LP251020-class bare cell (20 x 10 x 2.5 mm max), still at Z = 1.60..4.10 mm. Set envelope.depth_mm 7.85 -> 7.35 and fidelity overall_depth 7.6 +/-0.30 -> 7.3 +/-0.15 mm (7.15..7.45 mm, under 7.475 mm). Re-size the charge current for the smaller cell: R1 36k (C43676) -> 49.9k 1% 0402WGF4992TCE (LCSC C25897, 629k in stock), I_CHG = 1000/49.9 = 20.0 mA (0.80C), 7.5% termination = 1.50 mA. Supersedes the 2026-12-19 'Owner R5 consequence' cell/envelope choice, the 7.85 mm figure in the R8 enclosure decision, and the 27.8 mA charge setting. (Stack-up in the exporter frame: rear face Z = -2.44, PCB top +0.80, U6 top <= +1.60 (0.80 mm max WSON-8), cell 1.60..4.10, cap apex 0.80 mm above the cell top at <= +4.90 mm: 7.34 mm (+12.9%). Other ways out were checked and rejected. (1) Thinner NAND: the only 1.8 V SPI NAND packages on LCSC are WSON-8 6x8 at 0.75-0.80 mm (W25N01GWZEIG C2940194, W25N02KWZEIR C17401814, ZD35M1GA-IB C2986353, XTSDQ02GWSIGA C7429713), the same height as U6. The 0.55-0.65 mm Micron U-PDFN-8 MT29F2G01ABBGDWB-IT:G (C5330479) has only 21 in stock, and even with the cell back at Z = 1.40 the case measured 7.64 mm, still over 7.475 mm. A 3.0 mm cell cannot meet the limit at any feasible U6 height. (2) Moving U6 off the cell footprint: the 6x8 mm body does not fit the 1 mm top side strips, the ANT1 4 mm keep-out end, or the full bottom side (see the earlier U6 decision); a 5x6 WSON (GD5F1GM7REWIGR C9900320736) is 0 stock and still 0.75 mm. (3) An owner waiver over 15% is not available in this step. Cost: capacity drops below the brief's 40-50 mAh. R6 still holds: 25 mAh / 0.91-0.93 mA avg = ~27 h >= 24 h (about 12% margin, down from ~44 h). The MCP73831 range is 15-500 mA, so 20.0 mA is in range; it sits at the low end of the brief's ~25-50 mA charge range and is kept at 0.8C (<= 1C) to protect the smaller cell. Charge time is ~1.5-2 h. The cell is a few tenths of a gram lighter, which helps R1's < 6.0 g. The battery source is the vendor's 251020 3.7 V 25 mAh listing; its datasheet page could not be fetched (HTTP 403), so the dims are the 251020 size-code maxima and must be confirmed against the vendor drawing before purchase. hardware/ must change R1 to 49.9k (C25897); case/ must drop the cap by 0.50 mm to the new cell top.)
- Decision: Reviewer R6 partial (2026-12-19): the brief fixes a 40-50 mAh cell, but the 25 mAh LP251020 gives 24 h only at an optimistic ~0.92 mA (about 12% margin) and only 14-17 h at the brief's 1.5-1.8 mA target. Which cell restores 40-50 mAh without breaking the 7.475 mm (+15%) thickness cap? -> Replace purchased.battery LP251020 25 mAh with a high-energy-density ultra-thin LiPo pouch from the vendor of the 3.7 V 55 mAh 2.5 x 14 x 16 mm cell (cmbatteries.com, spec sheet CMB01010138). Order it in a custom 10.0 x 20.0 x 2.5 mm max body rated >=40 mAh min / ~44 mAh nominal, with bare nickel tabs and no PCM. The body is identical to the LP251020's, so position_mm [1.0, -22.5, 1.60], envelope.depth_mm 7.35, fidelity overall_depth 7.3 +/-0.15 mm, the board, placement and case geometry are all unchanged. R1 stays 49.9k (C25897): I_CHG = 20.0 mA = 0.50C of the 40 mAh minimum, which matches the vendor's 0.5C max charge (0.028 A on the 55 mAh cell); 1.50 mA termination = 0.04C. Keep the LP251020 25 mAh as a drop-in fallback only (same dims and leads, ~27 h). (Thickness: 7.475 - 2.44 (rear face) - 1.60 (U6 top) - 0.80 (CNC cap wall) leaves 2.635 mm for the cell, so 3.0 mm LP301020 and 3.8 mm LP381018 cannot fit (each needs >= 7.84 mm). Moving U6 off the cell does not help: the 0402s under the cell still set the floor at ~1.25-1.30, and a 3.0 mm cell then gives >= 7.49-7.64 mm. Planform: the bean minus 0.83 mm walls fits at most 10 x 22.25, 11 x 20.5 or 12 x 16.5 mm (measured from the current outer_cap parting section), only ~10% more than 10 x 20. That growth also widens the flat area under the dome the reviewer already flagged. Catalog 2.5 mm cells at ~0.05-0.067 mAh/mm^3 (LP251020 25 mAh, LP301020 40 mAh at 600 mm^3) therefore top out near 25-33 mAh. A larger catalog footprint (the 2.5 x 14 x 16 cell) does not fit: it needs 14 mm across, but the bean is ~13 mm inside at the right waist. So capacity has to come from energy density at the same 10 x 20 x 2.5 body. The vendor's ultra-thin cell is 55 mAh nominal / 50 min in 560 mm^3 (~0.098 mAh/mm^3, ~1.6x the LP251020). Scaling the active area at equal seal margins ((10-3) x (20-1.5) = 129.5 vs (14-3) x (16-1.5) = 159.5 mm^2) gives ~44.6 mAh nominal / ~40.6 mAh min. Runtime: 40 mAh / 0.92 mA = ~43 h. 40 mAh / 1.67 mA = 24 h, so the brief's own budget holds even at the minimum capacity, and 44 mAh / 1.5-1.8 mA = 24-29 h. Charge: 20.0 mA sits just under the brief's ~25-50 mA range. It is held there to stay within the vendor's 0.5C limit; a 1C-rated build could move R1 to 40.2k (~25 mA) with no layout change. Weight is ~2 g vs ~1.6 g, still well inside R1 < 6.0 g. Risks: this is a custom-size order (MOQ and lead time), and the 40 mAh minimum is an estimate until the vendor quotes the drawing. Buyer action: send the 10.0 x 20.0 x 2.5 mm max drawing with >=40 mAh min, 4.2 V, no PCM and nickel tabs, and confirm >=0.5C charge, IEC 62133 and UN38.3 before ordering. hardware/ and case/ need no change. Supersedes the cell (not the envelope) in the 2026-12-19 R1 thickness decision and its 0.80C charge note.)
- Decision: Owner round 3, design review P0 #1 (2026-12-19): L1/L2 MLZ1608A2R2WT000 saturates at 130 mA, far below the TPS62740 and TPS61099 switch peaks. What replaces it? -> L1 and L2 become Murata DFE201610E-2R2M=P2 (2.2 uH 20%, 0806 2.0 x 1.6 x 1.0 mm max, Isat 2.4 A, Itemp 1.7 A, 140 mOhm, LCSC C337891, 5309 in stock per parts search). hardware/ installs the LCSC footprint and 3D model. (Owner-specified part. 2.4 A Isat clears the TPS61099 peak switch current limit (0.8 A min, ~1 A typ) and the TPS62740 peak with margin. The value stays 2.2 uH, which the TPS61099 datasheet (SLVSD88 8.2.2.4) recommends for VOUT > 3.0 V and the TPS62740 is designed around. Both inductors are on B.Cu, and 1.0 mm max is under the 1.7 mm bottom limit (also under the 1.4 mm top limit if moved). The footprint grows from 0603 to 0806, so hardware/ must re-place L1/L2 next to U2/U7.)
- Decision: Owner round 3, design review P0 #2 (2026-12-19): the fixed 3.6 V TPS610995 leaves too little VLED+ headroom for the MAX30101 green LED. How is VLED set to about 4.7 V? -> U7 becomes TPS61099DRVR (adjustable, LCSC C2842395, 12998 in stock, same WSON-6-EP 2x2 footprint and pinout). Add R18 909k 1% 0402 (0402WGF9093TCE, C25799) from VOUT to FB and R19 249k 1% 0402 (0402WGF2493TCE, C11425) from FB to GND: VOUT = 1.00 x (1 + 909/249) = 4.65 V nominal. Rename the net +3V6_VLED to +4V7_VLED. COUT becomes C7 + C32 = 2x 22 uF 10 V X5R 0603 (GRM188R61A226ME15D, C84419), and C33 is removed. The schematic notes, power tree (electrical.power), R2 and R6 text are updated. (Datasheet SLVSD88M (read this round): VREF 0.98/1.00/1.02 V, FB leakage 10 nA typ / 50 nA max, VOUT 1.8-5.5 V, ROC COUT 10 min / 20 nom / 100 max uF, >=20 uF nominal with 1-2.2 uH (8.2.2.5), and divider current should be 100x the FB leakage for best accuracy (8.2.2.2). Worst case with VREF +/-2%, 1% resistors and 50 nA leakage through R18: 4.49-4.86 V, inside the MAX30101 VLED+ 3.1-5.0 V range with 0.14 V to spare at the top. The 4.65 V center (not 4.70 V, the 931k E96 step) keeps that top margin. R19 = 249k is the datasheet's example R2: 4.0 uA divider current (80x max / 400x typ leakage) costs ~0.004 mA from the cell, and only while VLED_EN is high, because U7 disconnects VOUT in shutdown. Caps: the old 3x 10 uF 10 V 0402 derate to ~3 uF each at 4.65 V (~9-10 uF, under the 10 uF floor). 2x 22 uF 10 V 0603 give 44 uF nominal and ~16-20 uF effective at 4.65 V. The 10 V rating is 2x the 4.86 V worst case, and the U3 VLED+ 4.7 uF (C16/C25) is already 10 V. The 0603 parts are 0.9 mm max, so they must go on B.Cu beside U7, or on F.Cu outside the cell footprint. Max output at VIN 3.0 V (Eq. 2, 0.8 A ILIM min, 85%) is ~0.3 A, well above the MAX30101 LED pulses. Battery cost: LED energy is drawn at 4.65 V instead of 3.6 V, about +0.16 mA average from the cell, so the budget is ~1.07-1.10 mA and the 40 mAh min cell gives ~36 h (R6 still met).)
- Decision: Owner round 3, design review P0 #3 (2026-12-19): MCP73831 STAT is push-pull to VDD (~5 V) and back-drives the 1.8 V nRF52832 GPIO through R3. What changes? -> U8 becomes MCP73832T-2ACI/OT (LCSC C38066, 2713 in stock, same SOT-23-5 footprint; the symbol lib_id already matches). STAT is open-drain: low while charging, Hi-Z when charge is done, the battery is absent, or VBUS is absent. R3 10k pulls it to +1V8 (<= 0.18 mA while charging). Value, MPN, LCSC fields and the BOM are updated. R1 49.9k (20.0 mA, 7.5% termination) is unchanged. (Owner-specified part. The MCP73832 has the same PROG equation, 4.20 V regulation (-2AC code), and 15-500 mA range as the MCP73831. Only the STAT output stage differs, so the pin can never source VDD into the 1.8 V GPIO. Also in hardware/ this round, with no spec change: the U8 STAT drawing/note shows open-drain, F1 is drawn with a visible PPTC body, and a note at the RF pi-match (C21/L3/C22) says the values come from the antenna/nRF reference layout and must be tuned with a VNA on the assembled board.)
- Decision: Owner round 3 DFM cleanup (2026-12-19): an SMD pair below JLCPCB recommended spacing, LCSC courtyards that do not enclose their pads, and DRC lib_footprint_mismatch warnings -> No part change. R7 now lists these as acceptance criteria. hardware/: fix the spacing, enlarge the courtyards of Q1, U8, U9, D1, F1, U5, U7, U1, U6, Y1, U2 and U4 in the project footprint library (pads and 3D models unchanged, kicad.parts must still pass), update the board from the library, and keep DRC 0/0/0 and ERC 0. (These are layout/library fixes that need no change to parts, board size or placement. The new L1/L2 0806 and C7/C32 0603 footprints come from LCSC and get the same courtyard check.)

Not affiliated with or endorsed by the maker of any product shown in the reference photos.
