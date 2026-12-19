# Optical Wellness Data-Logger Pod

Compact kidney-shaped skin-adhesive optical wearable pod capturing raw multi-wavelength PPG, 3-axis motion, and skin temperature with local NOR flash buffering and BLE 5.x streaming.

> **Open-source release.** This is the full design of a small skin-adhesive optical wearable pod (PPG, motion, skin temperature, BLE data logger), generated end to end by [CopperPilot Builder](https://builder.copperpilot.ai) from a text prompt and eight concept images (`inputs/`). It is released as it stands after the last build (12 Dec 2026), **including its open issues**: 4 of 58 gates still fail (27 unconnected PCB items, one design-review P1, schematic drawing review findings, one visual-fidelity miss), see Verification below. Treat it as a starting point, not a fab-ready board.
>
> Not affiliated with or endorsed by Temple or any other company. Hobbyist wellness data-logger, not a medical device. Hardware licensed under [CERN-OHL-P-2.0](LICENSE).

## What's here

| Path | Contents |
|---|---|
| `hardware/` | KiCad 10 project: schematic (4 sheets), 4-layer PCB, LCSC symbols, footprints and 3D models |
| `fab/` | Gerbers + drill (zip and loose), BOM and CPL for JLCPCB, schematic PDF, board and enclosure STEP files, cost quote |
| `case/` | Parametric enclosure generator (`generate_case.py`) and the STLs it produced |
| `docs/` | Renders, input-vs-build comparisons, 3D build video |
| `rea/` | Scope contract (`spec.yaml`), schematic plan, review notes and per-run metrics from the generating pipeline |
| `inputs/` | The prompt and reference images the design was generated from |
| `tests/` | The gate suite (`make test`, needs `rea-hardware`) |
Generated from photos with [rea-hardware](https://github.com/CopperPilot/rea-hardware): KiCad schematic and PCB, enclosure, manufacturing files, and a gated test suite.

![front: input photo vs build](docs/compare-front.png)

| Front | Rear | Exploded |
|---|---|---|
| ![](docs/render-front.png) | ![](docs/render-rear.png) | ![](docs/render-exploded.png) |

**Build video:** [docs/build-video.mp4](docs/build-video.mp4). Assembly order and insertion paths come from `rea/spec.yaml`, the same ones the collision tests check.

## Verification

Verdict **FAIL**: 52 pass, 2 warn, 4 fail, 0 error, 0 skipped (generated 2026-12-10T01:58:40Z).

| Gate | Status | Detail |
|---|---|---|
| `spec.valid` Scope contract rea/spec.yaml is complete and consistent | PASS | must_match=4, blocks=5, placements=5, purchased=1, enclosure_parts=5, assembly_steps=7, requirements=6, prompt_chars=122 |
| `inputs.present` Input images and prompt are inside the workspace | PASS | images=8 |
| `brand.clean` No third-party brand marks in names, silkscreen, case or docs | PASS | hits=0 |
| `scope.board_fits` Every board fits inside the product's rounded outline, inside its wall | PASS | boards=1 |
| `sourcing.bom` Every placed part has a live, in-stock part at the fab's parts source | PASS | placed_symbols=68, unique_parts=37, extended_parts=22 |
| `kicad.erc` Schematic ERC: 0 errors | WARN | errors=0, warnings=328 |
| `kicad.drc` PCB DRC with schematic parity + zone refill: 0/0/0 | FAIL | 27 unconnected items (+1V8 x4, GND x3, /mcu_rf/PPG_INT_N x2, /mcu_rf/I2C1_SCL x2) |
| `kicad.rules` Project rules are no looser than the fab profile; nothing silenced | PASS | fab=jlcpcb, copper_layers=4, tracks=2643, vias=174 |
| `board.contract` Board outline, holes and user-facing parts match the spec | PASS | width_mm=12.0, height_mm=24.0, off_centre_mm=0.0 |
| `kicad.models` Every placed footprint has a 3D model on disk | PASS | lcsc_models_misplaced=0, footprints=78, missing=0, unresolved=0, tampered=0 |
| `kicad.refs` Modules with a verified reference symbol use it (no hand-drawn pinouts) | PASS |  |
| `board.antenna` A module's printed antenna sits at the board edge with nothing around it | PASS |  |
| `kicad.parts` Every part sits on the footprint of that exact LCSC part, with its real 3D model (no placeholders) | PASS | parts=73, lcsc_codes=38, wrong_footprint=0, placeholders=0 |
| `board.cable_pinout` Both ends of each board-to-board cable carry the same signal on each wire | PASS |  |
| `board.stackup` The board's layer count, thickness and stackup match the spec and the fab | WARN |  |
| `board.high_speed` Declared high-speed groups (DDR, MIPI, USB) are routed, length-matched and on target impedance | PASS |  |
| `board.user_ports` Every receptacle a person plugs into sits behind a case opening | PASS | user_receptacles:main=0 |
| `board.cc_protection` USB-C CC lines are not clamped to VBUS by a rail-referenced ESD array | PASS |  |
| `board.ground_pins` No ground pin is left unconnected | PASS |  |
| `board.cellular_module` The LTE smart module's ground, supply, antennas, SIM, USB and power key are wired as its maker requires | PASS |  |
| `board.pd_autonomous` A USB-PD charging input negotiates with no processor running | PASS |  |
| `board.connector_mating` Every connector mates from a known side, toward its cable, with a clear mating zone in its footprint | PASS | connectors:main=0 |
| `board.ddr` LPDDR4/4X/5 routing meets the SoC design guide: every DDR net grouped, delay/length matched, over solid planes, few vias, on impedance | PASS |  |
| `board.height_zones` Parts under an overhead part stay below the zone's height limit | PASS |  |
| `board.port_facing` Every user-facing port's connector opens towards its case opening (3D model) | PASS |  |
| `schematic.plan` The schematic follows a written block plan: every part in one block, each block in its own titled area | PASS | blocks=5, sheets=4, parts_in_blocks=76 |
| `schematic.drawing` The schematic is drawn, not listed: parts wired to their neighbours, sheets that are not crowded | PASS | parts=76, sheets=4, wired_share=0.701, island_share=0.118 |
| `review.design` Datasheet-level design review (CopperPilot validate): no open P0 or P1 findings | FAIL | [main] P1: Charger ISET resistor R1 value mismatch (15.4k schematic vs 10.7k PCB) risks >1C charge rate |
| `schematic.review` Schematic drawing review (looked at, block by block): no open P0 or P1 findings | FAIL | [main] P0: Power symbols +5V_VLED and VBAT are stacked on top of each other, BOOST_SW and L2 labels overlap, U7 has VIN  |
| `mech.meshes` Enclosure parts exist, are closed solids, and fit the envelope | PASS |  |
| `mech.openings` Every front/rear/edge feature has an opening in the shell, at its size | PASS | features_tested=3 |
| `mech.assembly` Draft assembly: no collisions seated or along insertion paths | PASS | parts=7, pairs=21, sweep_hits=0, min_clearance_mm=0.01 |
| `mech.dfm` Each enclosure part is manufacturable by its process (walls, build size) | PASS |  |
| `fidelity.dims` Key proportions (bezel, edge and centre thickness, overall size) match the reference | PASS | overall_width=16.0, overall_height=28.4, overall_depth=7.75, bezel=5.0, edge_thickness=7.66, center_thickness=7.75, corn |
| `integration.assembly` Final assembly with the KiCad-exported PCBA: no collisions | PASS | parts=7, pairs=21, sweep_hits=0, min_clearance_mm=0.01 |
| `integration.cables` Every cable joins two real connectors and fits its route in every pose | PASS |  |
| `integration.actuators` Every button, crown, dial or sensor window physically works its part | PASS |  |
| `integration.ports` Every port opening has its connector right behind it (a plug can mate) | PASS | ports_tested=2 |
| `integration.mating` Every connector faces what mates with it, and every mounting hole sits on a boss (checked on the 3D models) | PASS | checked=0 |
| `integration.band` A wrist band closes round the wrist, its sensor faces the wrist, and a slide-on charger meets its contacts | PASS |  |
| `integration.retention` Every assembled part is held in place by something real (snap, clip, screw, adhesive, press fit, captured) | PASS |  |
| `integration.rf` A radio's antenna is not sealed inside metal (an RF window exists) | PASS |  |
| `integration.battery_fill` In a laptop- or tablet-sized product the battery fills the free space at its height | PASS | fill=0.78, cavity_mm2=257, battery_mm2=200, free_mm2=57 |
| `integration.camera_view` Every camera sees out: its whole field of view clears the case | PASS |  |
| `integration.containment` Nothing internal crosses the outer skin (only keys, windows, lenses and port parts show through) | PASS | checked=3 |
| `fab.package` Gerbers, drill, BOM and CPL exist and agree with the PCB | PASS | bom_lines=40, placements=70, gerber_files=16 |
| `video.build` 3D build video exists and actually shows motion | PASS | seconds=31.1, frames=932, moving_fraction=0.84 |
| `film.motion` Build film: no part passes through another, camera outside every part, product in frame and facing the viewer, no z-fighting | PASS |  |
| `tests.integrity` Generated test suite is the rea template, unmodified | PASS |  |
| `fidelity.judge` Independent visual judge: renders match the reference photos | FAIL | feature F3: missing - No flush gold VBUS pogo contact is present on the exterior bottom edge of the lower shell; only an |
| `board.fit` Internal board: the outline fits the space the vehicle model gives it | PASS | applies=False |
| `film.review` Film critic: a viewer understands the product from the build film | PASS |  |
| `spec.locked` Scope contract unchanged since scope (or changes justified) | PASS | changed_keys=1 |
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
| C4,C5,C6 | 10uF | C15525 |
| C7 | 10uF 10V | C315248 |
| D1 | PESD5V0S1BBN | C314264 |
| D2 | NSR0520V2T1G | C99683 |
| F1 | MF-FSMF035X-2 | C116602 |
| L1,L2 | 2.2uH | C76797 |
| L3 | 3.9nH | C76775 |
| Q1 | FS8205A | C2830320 |
| R1 | 22k | C25768 |
| R3,R11,R16,R17,R18,R19 | 10k | C25744 |
| R12,R13,R14,R15 | 4.7k | C25900 |
| R25 | 2k | C4109 |
| R5 | 100R | C25076 |
| R6 | 1k | C11702 |
| R7 | 100k | C25741 |
| R8 | 2.2M | C11490 |
| R9 | 1M | C26083 |
| TH1 | 10k NTC | C77131 |
| U1 | NRF52832-QFAA-R | C77540 |
| U2 | TPS62740DSSR | C128606 |
| U3 | MAX30101EFD+T | C2859066 |
| U4 | LIS2DW12TR | C189624 |
| U5 | TMP117AIDRVR | C699536 |
| U6 | W25Q64JWUUIQ | C6604692 |
| U7 | TPS610995DRVR | C2071098 |
| U8 | BQ24040DSQR | C81080 |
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

Not affiliated with or endorsed by the maker of any product shown in the reference photos.
