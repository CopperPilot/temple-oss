# Optical Wellness Data-Logger Pod

Compact kidney-shaped skin-adhesive optical wearable pod capturing raw multi-wavelength PPG, 3-axis motion, and skin temperature with local NOR flash buffering and BLE 5.x streaming.

Generated from photos with [rea-hardware](https://github.com/CopperPilot/rea-hardware): KiCad schematic and PCB, enclosure, manufacturing files, and a gated test suite.

![front: input photo vs build](docs/compare-front.png)

| Front | Rear | Exploded |
|---|---|---|
| ![](docs/render-front.png) | ![](docs/render-rear.png) | ![](docs/render-exploded.png) |

**Build video:** [docs/build-video.mp4](docs/build-video.mp4). Assembly order and insertion paths come from `rea/spec.yaml`, the same ones the collision tests check.

## Verification

Verdict **FAIL**: 59 pass, 5 warn, 2 fail, 1 error, 0 skipped (generated 2026-12-19T14:51:41Z).

| Gate | Status | Detail |
|---|---|---|
| `spec.valid` Scope contract rea/spec.yaml is complete and consistent | PASS | must_match=4, blocks=5, placements=6, purchased=1, enclosure_parts=5, assembly_steps=7, requirements=8, prompt_chars=122 |
| `inputs.present` Input images and prompt are inside the workspace | PASS | images=8 |
| `brand.clean` No third-party brand marks in names, silkscreen, case or docs | PASS | hits=0 |
| `scope.board_fits` Every board fits inside the product's rounded outline, inside its wall | PASS | boards=1 |
| `sourcing.bom` Every placed part has a live, in-stock part at the fab's parts source | PASS | placed_symbols=67, unique_parts=35, extended_parts=20 |
| `kicad.erc` Schematic ERC: 0 errors | WARN | errors=0, warnings=115 |
| `kicad.drc` PCB DRC with schematic parity + zone refill: 0/0/0 | WARN | errors=0, warnings=507, unconnected=0, parity=0, as_saved_errors=0, as_saved_unconnected=0 |
| `kicad.rules` Project rules are no looser than the fab profile; nothing silenced | PASS | fab=jlcpcb, copper_layers=6, tracks=794, vias=112 |
| `board.contract` Board outline, holes and user-facing parts match the spec | WARN | width_mm=12.0, height_mm=24.0, off_centre_mm=0.0 |
| `kicad.models` Every placed footprint has a 3D model on disk | PASS | lcsc_models_misplaced=0, footprints=75, missing=0, unresolved=0, tampered=0 |
| `kicad.refs` Modules with a verified reference symbol use it (no hand-drawn pinouts) | PASS |  |
| `board.antenna` A module's printed antenna sits at the board edge with nothing around it | PASS |  |
| `kicad.parts` Every part sits on the footprint of that exact LCSC part, with its real 3D model (no placeholders) | PASS | parts=70, lcsc_codes=35, wrong_footprint=0, placeholders=0 |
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
| `board.via_structure` Every via is a span the declared build makes (fab.hdi): no stray blind/buried spans, laser and drill limits | PASS | vias=112, via_spans=1, via_types=1, hdi=none |
| `board.courtyards` Every footprint's courtyard encloses all of its pads | WARN | pads_outside_courtyard=12 |
| `board.smd_spacing` Review populated SMD spacing against JLCPCB recommendations | WARN |  |
| `board.routability` Every BGA can escape with this board's rules and layers (channel arithmetic, fan-out room) | PASS |  |
| `board.decoupling` Every decoupling cap on a BGA rail sits within a few mm of a ball of its rail | PASS |  |
| `board.routing_plan` A routing plan (rea/routing-plan.yaml) orders the work and the board follows it | PASS |  |
| `board.route_quality` High-speed routing looks engineered: octilinear, few bends, pairs together, lanes on one layer | PASS |  |
| `board.critical` Critical assembly, timing, USB and power checks have no unresolved findings | PASS |  |
| `board.prototype` Prototype design review with bounded risks and local evidence | PASS |  |
| `board.height_zones` Parts under an overhead part stay below the zone's height limit | PASS |  |
| `board.port_facing` Every user-facing port's connector opens towards its case opening (3D model) | PASS |  |
| `schematic.plan` The schematic follows a written block plan: every part in one block, each block in its own titled area | PASS | blocks=5, sheets=4, parts_in_blocks=75 |
| `schematic.drawing` The schematic is drawn, not listed: parts wired to their neighbours, sheets that are not crowded | PASS | parts=75, sheets=4, wired_share=0.795, island_share=0.0 |
| `review.design` Datasheet-level design review (CopperPilot validate): no open P0 or P1 findings | ERROR | [main] review could not run: review check(s) ['arch.review'] errored; see build/rea/validate-main/runs/20261219T145018Z- |
| `schematic.review` Schematic drawing review (looked at, block by block): no open P0 or P1 findings | FAIL | [main] P1: The GND symbol on U3 pin 12 hangs straight down onto the pin-11 VDD wire just below it, so its triangle touch |
| `mech.meshes` Enclosure parts exist, are closed solids, and fit the envelope | PASS |  |
| `mech.openings` Every front/rear/edge feature has an opening in the shell, at its size | PASS | features_tested=3 |
| `mech.assembly` Draft assembly: no collisions seated or along insertion paths | PASS | parts=7, pairs=21, sweep_hits=0, min_clearance_mm=0.0 |
| `mech.dfm` Each enclosure part is manufacturable by its process (walls, build size) | PASS |  |
| `fidelity.dims` Key proportions (bezel, edge and centre thickness, overall size) match the reference | PASS | overall_width=15.95, overall_height=28.4, overall_depth=7.64, bezel=4.97, edge_thickness=7.41, center_thickness=7.64, co |
| `integration.assembly` Final assembly with the KiCad-exported PCBA: no collisions | PASS | parts=7, pairs=21, sweep_hits=0, min_clearance_mm=0.0 |
| `integration.cables` Every cable joins two real connectors and fits its route in every pose | PASS |  |
| `integration.actuators` Every button, crown, dial or sensor window physically works its part | PASS |  |
| `integration.ports` Every port opening has its connector right behind it (a plug can mate) | PASS | ports_tested=2 |
| `integration.mating` Every connector faces what mates with it, and every mounting hole sits on a boss (checked on the 3D models) | PASS | checked=0 |
| `integration.band` A wrist band closes round the wrist, its sensor faces the wrist, and a slide-on charger meets its contacts | PASS |  |
| `integration.retention` Every assembled part is held in place by something real (snap, clip, screw, adhesive, press fit, captured) | PASS |  |
| `integration.rf` A radio's antenna is not sealed inside metal (an RF window exists) | PASS |  |
| `integration.battery_fill` In a laptop- or tablet-sized product the battery fills the free space at its height | PASS | fill=0.69, cavity_mm2=292, battery_mm2=200, free_mm2=92 |
| `integration.camera_view` Every camera sees out: its whole field of view clears the case | PASS |  |
| `integration.containment` Nothing internal crosses the outer skin (only keys, windows, lenses and port parts show through) | PASS | checked=3 |
| `fab.package` Gerbers, drill, BOM and CPL exist and agree with the PCB | PASS | placement_errors=0, overlapping_pad_pairs=0, bom_lines=37, placements=67, gerber_files=18, gerber_copper_layers_checked= |
| `video.build` 3D build video exists and actually shows motion | PASS | seconds=31.1, frames=932, moving_fraction=0.82 |
| `film.motion` Build film: no part passes through another, camera outside every part, product in frame and facing the viewer, no z-fighting | PASS |  |
| `tests.integrity` Generated test suite is the rea template, unmodified | PASS |  |
| `fidelity.judge` Independent visual judge: renders match the reference photos | FAIL | fidelity score 6.0 < 7.0 |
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

37 lines; full file: `fab/optical-wellness-pod-bom.csv`.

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
| C7,C32 | 10uF 10V | C6119763 |
| C4,C5,C6 | 10uF | C15525 |
| D1 | PESD5V0S1BBN | C314264 |
| F1 | BSMD0603-075-6V | C914092 |
| L1,L2 | 2.2uH | C76797 |
| L3 | 3.9nH | C76775 |
| Q1 | FS8205A | C2830320 |
| Q2 | SI2301CDS-T1-GE3 | C10487 |
| R1 | 36k | C43676 |
| R3,R11,R16,R17,R18,R19 | 10k | C25744 |
| R12,R13,R14,R15 | 4.7k | C25900 |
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
| U6 | W25Q64JWUUIQ | C6604692 |
| U7 | TPS610995DRVR | C2071098 |
| U8 | MCP73831T-2ACI/OT | C424093 |
| U9 | DW01A | C351410 |
| Y1 | 32MHz 12pF | C9009 |
| Y2 | 32.768kHz 12.5pF | C32346 |

Off-board parts:

- **battery**: Single-cell 40 mAh bare LiPo pouch cell (LP301020 class, soldered leads to PCB B+/B-) LP301020 3.7V 40mAh (https://www.electrokit.com/en/battery-lipo-3.7v-40mah-bec)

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
- Decision: Owner P1 #2: How to meet TPS610995DRVR >= 20 uF minimum output capacitance on +3V6_VLED under 3.6 V DC bias? -> Add C32 (10 uF 10 V X5R 0402, CGA0402X5R106M100GT, LCSC C6119763) in parallel with C7 right at U7 output (Two 10 uF 10 V X5R caps (C7+C32) at U7.VOUT plus downstream MAX30101 VLED+ bypass (4.7 uF + 100 nF) provide >= 24.8 uF nominal COUT on +3V6_VLED, maintaining >= 20 uF effective capacitance under 3.6 V DC bias.)
- Decision: Owner P1 #3: How to keep U8.IN >= 4.50 V at 4.75 V USB minimum input? -> Replace D2 (NSR0520V2T1G) with P-MOSFET reverse-polarity ideal-diode stage Q2 (SI2301CDS-T1-GE3, LCSC C10487, <=100 mohm) and replace F1 (MF-FSMF035X-2, 1.4 ohm) with BSMD0603-075-6V (LCSC C914092, <=0.45 ohm) (At 50 mA peak input current and 4.75 V min USB, combined drop across F1 (<=22.5 mV) and Q2 (<=5 mV) is <=28 mV, keeping U8.VDD >= 4.72 V (>= 4.50 V). MCP73831 internal reverse blocking limits VBAT back-leakage to <= 2 uA when VBUS=0.)
- Decision: Owner DRC & routing: How to clear all 76 DRC violations, 68 unconnected items, and courtyard overlaps? -> Enforce JLCPCB 6-layer standard rules (0.09 mm trace/space, 0.2/0.4 mm via, 0.30 mm edge clearance), In1.Cu solid GND, In2.Cu +1V8, 4 signal layers (F.Cu, In3.Cu, In4.Cu, B.Cu), separate D1/Q2/F1 and J2/R25 courtyards, rip up broken manual tracks, run FreeRouting to 0/0/0, and refill all zones (Replacing overlapping SOD-523 D2 with separated SOT-23 Q2, removing manual pad-colliding vias/tracks, and routing cleanly with FreeRouting under JLCPCB 6-layer rules eliminates hole_clearance, solder_mask_bridge, shorting_items, and unconnected nets.)
- Decision: Owner fidelity & metadata sync: Restore >=7/10 enclosure fidelity and sync ANT1/L1/L2 MPNs -> Maintain exact 8/10 enclosure appearance in fidelity/enclosure/R8; update ANT1 to ANT016008LCS2442MA1 (LCSC C76585) and set L1/L2 to explicit 2.2 uH MPN MLZ1608A2R2WT000 (LCSC C76797) (Preserves the verified bead-blasted silver CNC Al dome, ~1 mm matte black resin rim, flush rear optical window/thermal disc, and flush bottom pogo contacts without protrusions, while aligning spec.yaml MPNs with power.kicad_sch and TPS62740/TPS610995 2.2 uH datasheet specs.)
- Decision: Reviewer R5: 64 Mbit (8 MB) U6 holds only ~2-3 h of raw PPG+IMU+temp (~977 B/s, ~169 MB per 48 h); how is the >=48 h buffer met? -> Replace U6 W25Q64JWUUIQ (USON-8 3x4 mm, 64 Mbit) with W25Q512NWEIQ (WSON-8 6x8 mm, 512 Mbit / 64 MiB, LCSC C5830893, 1215 in stock; alternate GD25LB512MEYIGR C3202803), placed on F.Cu under the battery (board.placement U6 top x=6.0 y=17.0 rot 90, +/-1.5 mm), and adopt a documented tiered decimation/compression storage scheme (Largest in-stock 1.8 V SPI NOR that fits: 1 Gbit parts are unavailable on LCSC, 512 Mbit BGA options (W25Q512NWBIQ, S26KS512) have zero stock, and 256 Mbit (W25Q256JWPIQ 5x6) would give only 188 B/s for 48 h, forcing IMU below the R3 25 Hz floor. WSON-8 6x8 (48 mm^2, 0.75 mm max height) fits on F.Cu below the LP301020 cell (<= +1.25 mm F.Cu limit) away from the ANT1 4 mm keep-out; same 8-pin SPI pinout so U6.CLK/DI/DO/CS nets are unchanged. Storage proof (64 MiB x 0.97 usable = 65.0 MB): Tier 0 lossless (PPG 3x100 Hz 2nd-order delta+Rice ~7 bit, IMU 25 Hz delta+Rice, temp 1 Hz, 3% framing) ~330 B/s -> 57.0 MB/48 h (54.7 h); Tier 1 fixed-width worst case (green 50 Hz/16 bit, red+IR 25 Hz/16 bit, IMU 25 Hz 3x12 bit, temp, 2% framing) 321 B/s -> 55.4 MB/48 h (56.2 h) regardless of signal entropy; a rate governor switches to Tier 1 if projected capacity < 50 h. Flash power: one 256 B page program per ~0.8 s plus one 4 KB sector erase per ~12 s averages <= 0.1 mA, unchanged from the existing power budget (R6 still >= 24 h). Board stays 6-layer here; the 4-layer request is tracked separately.)

Not affiliated with or endorsed by the maker of any product shown in the reference photos.
