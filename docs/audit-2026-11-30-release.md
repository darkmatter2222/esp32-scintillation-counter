# B.3 R1 repository and manufacturing audit — 30 November 2026

## Disposition

Prepared for owner-authorized first prototype fabrication and turnkey assembly. This release supersedes the former B.3 engineering-review-only package and its mandatory custom factory-test gate. It does not convert unperformed tests into passing results. A guarantee of 100% physical functionality is not supported by desktop evidence.

Audit baseline: commit `8c2e7c2`. Scope: current hardware/analog and hardware/digital, firmware, B.3 BOMs/models, export scripts, package consistency and current operating/assembly documentation. Older Rev A/B/C/2A/2B snapshots are historical; enclosure fit is not newly certified. CAD source hashes in each assembly package identify the exact released files.

## Fixes in R1

1. Set explicit 0.15 mm global clearance/track-width floors and 0.15 mm via annular minimum. Existing default net clearance remains 0.20 mm. These floors were previously zero or less restrictive; existing routed copper still passes.
2. Increased silkscreen text strokes from 0.12 to 0.15 mm and enforced that minimum. Added front-side SiPM U3 and pin-1 identification. Board outlines, pad positions, copper routing, nets and component values are unchanged.
3. Corrected the EVENT timing explanation: 3.465 V is the assumed maximum MCU supply, not the required high threshold; 0.75 times that is approximately 2.599 V. Existing calculation already used the 0.75 factor.
4. Extended manufacturing provenance to project design rules, custom footprints, symbol libraries and library tables. Exports reject hidden DRC exclusions or weakened critical rule settings.
5. Added package checks for component rotation, footprint/package name and per-board quantity, alongside existing value/MPN/coordinate/side/net checks.
6. Created a complete turnkey upload kit with separate board uploads, drill maps, assembly specification, compiled firmware, audit, upload guide and SHA-256 manifest. Removed conflicting mandatory test language from the active order instructions; retained the historical engineering assessment with an explicit supersession notice.

## Audit results and boundaries

| Area | Desktop finding | Remaining physical uncertainty |
|---|---|---|
| ERC / netlist | Both schematics: zero ERC messages. PH-5 pin mapping, OLED order, comparator/protection pin mapping and all PCB pad nets agree | Assembly defects are not detectable from CAD |
| Routing / fabrication | Both boards: zero DRC violations, zero unconnected pads, zero footprint/parity errors; four layers; stricter minima pass; no DRC exclusions | Fabricated tolerances and solder quality |
| Power | USB-derived 5 V; current-limited head and OLED branches; analog reverse diode and LDO; bounded resistor-fault-power calculations pass | Inrush, ripple, sustained-fault temperatures, sequencing |
| Bias and OVP | 1,984 bounded DC cases at 10–40 °C; modeled bias approximately 25.88–27.29 V; independent analog OVP present | Startup overshoot, actual trip/recovery; no latching all-fault guarantee |
| Analog signal chain | Existing two-gain front-end model, hysteresis and trigger calculations pass their assumptions | Noise, pulse fidelity/pileup, optical sensitivity and keV cutoff |
| Digital protection | BAT54S pin mapping, LM4040 shunt sink and TMUX1511 powered-off isolator agree with specified parts; loaded ADC factor 13.10 | Clamp waveform/extreme-fault performance; the calculation is not a guarantee against arbitrary wiring |
| Sensor footprint | Compared custom 7 × 7 mm footprint, four pad locations/sizes and pin mapping with onsemi case 512AG issue O; added pin-1 label | Actual soldering and optical handling |
| MCU / OLED interface | GPIO1 bias, GPIO2 count, GPIO5 SDA, GPIO6 SCL match Seeed mapping; OLED female socket order explicit | Owner OLED must be SSD1306-compatible and correctly inserted |
| Firmware | Current source/binary hashes and flash offsets match the checked-in B.3 artifact; native health/rate/wrap tests pass | No physical flash, display or pulse test performed here |
| Assembly data | 67 analog + 27 digital fitted references; BOM/CPL sets, sides, quantities, values, MPNs, coordinates and rotations checked | Stock, supplier quote and any substitutions |
| Visual review | Front/back analog and front digital assembly plots inspected; updated pin-1/text and analog back/digital front copper plots inspected | Closed-case height, wire strain relief, insulation and suspension travel |
| Enclosure | Board outlines/mounting locations unchanged | Prior mechanical concept has not been validated as a complete B.3 assembly |

## Normal-use scope

Ordinary regulated 5 V USB only. No raw vehicle input. Owner supplies the compatible OLED, straight-through PH-5 cable, crystal, coupling and light-tight insulated enclosure. This package does not require custom factory bench tests or owner probing. RV1 remains an adjustable threshold; its shipped setting is not calibrated, so sensitivity may need tuning after optical assembly.

Firmware automatically checks ADC calibration/readout and bias range and reports OLED communication state. It suppresses valid rates on bias faults. It has no analog pulse-injection hardware, head-enable control, full-chain self-test or optical calibration. No counts alone do not prove failure; counts alone do not prove radiation detection. Outputs are CPS/CPM, not a spectrum or dose measurement.

## References reviewed

- [onsemi MICROFC data sheet](https://www.onsemi.com/download/data-sheet/pdf/microc-series-d.pdf) and [case 512AG](https://www.onsemi.com/pub/Collateral/512AG.PDF): sensor pinout, pad geometry and operating range.
- [TI TMUX1511](https://www.ti.com/lit/ds/symlink/tmux1511.pdf): TSSOP pin mapping and powered-off protection scope.
- [TI TLV3012B](https://www.ti.com/lit/ds/symlink/tlv3012b.pdf): independent OVP comparator pinout and reference.
- [TI TPS2553](https://www.ti.com/lit/ds/symlink/tps2553.pdf): branch current-limit device.
- [ADI MAX5026](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX5025-MAX5028.pdf): bias converter operating scope.
- [Seeed XIAO ESP32S3](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/): GPIO assignments, module type and USB.
- [PCBWay manufacturing tolerances](https://www.pcbway.com/pcb_prototype/PCB_Manufacturing_tolerances.html): track/space, annular and legend limits.

No source claims a guarantee for the assembled custom design. No manufacturer order or payment was placed during this audit.
