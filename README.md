# ESP32 scintillation counter

USB-C-powered scintillation counter with a separate analog SiPM head and ESP32-S3 digital board. An owner-supplied OLED shows CPS and a rolling minute count. No battery, radio operation, navigation buttons or dose-rate conversion is required. The XIAO ESP32S3's existing USB-C port powers and programs the whole device.

## Revision C cylindrical probe

The [Rev C assembly guide](docs/revC-probe.md) covers the round PCBs, direct optical coupling, USB port, rear OLED and printed screw-fastened stages. Start with the [fit-check STLs](hardware/mechanical/revC/fit-check-STLs.zip) and [owner parts list](bom/revC-owner.csv). The [Rev C PCBWay kit](manufacturing/pcbway/Rev-C-PCBWay.zip) contains fabrication and assembly inputs for both circular boards. Physical fit, optical sealing and powered performance await first-article testing.

![Assembled and exploded Rev C probe](hardware/mechanical/revC/assembly.png)

## Archived rectangular prototype

**Rev B.1 analog + Rev B digital: engineering first article.** The bias regulation/shutdown overlap has been corrected in the routed design. Physical USB, optical and fault qualification remains outstanding. See the [end-to-end audit](docs/assembly-only-audit.md).

**Ordering from PCBWay:** [Download the upload kit](manufacturing/pcbway/PCBWay-upload-kit.zip) and extract it once. Open one PCB + Assembly inquiry per folder. Each contains its own Gerbers, BOM, centroid and assembly details. The included START-HERE.txt lists the order settings.

- [Download the complete first-article ZIP](manufacturing/pcbway/revB-first-article.zip)
- [PCBWay package and assembly instructions](manufacturing/pcbway/revB/README.md)
- [Analog fabrication/assembly files](manufacturing/pcbway/revB/analog) · [Digital fabrication/assembly files](manufacturing/pcbway/revB/digital)
- [Firmware, build and flashing instructions](firmware/README.md)
- [Rev B enclosure, OLED guide, spacers and fit-check STLs](hardware/mechanical/revB/README.md)
- [CAD and firmware verification](verification/revB/README.md)

| Item | Analog | Digital |
|---|---|---|
| Size / layers | 80 × 60 mm / 4 | 60 × 60 mm / 4 |
| Editable source | [KiCad](hardware/analog) | [KiCad](hardware/digital) |
| Circuit PDF | [Schematic](manufacturing/pcbway/revB/analog/schematic.pdf) | [Schematic](manufacturing/pcbway/revB/digital/schematic.pdf) |
| BOM with planning allowances | [Analog](bom/revB-analog.csv) | [Digital](bom/revB-digital.csv) |
| Material allowance per board | $49.72 | $12.65 |

The $62.37 combined material allowance is **not a PCBWay quote**. It excludes fabrication, setup, assembly/test labor, shipping/tax, harness, mechanical hardware and optical coupling parts. The owner supplies the screen, crystal and printed enclosure. PCBWay should populate the socket and all electronic parts and ship both populated PCBAs with R4 fitted. The owner installs the harness, display, crystal and enclosure and flashes the firmware. No programming, powered test, threshold adjustment or final device assembly is ordered.

Rev B adds hardware bias shutdown, stronger filtering, branch current limiting, low-capacitance input clamps, a nonzero threshold floor, and a bias-monitor signal. The firmware displays an error for missing/out-of-range bias. Valid bias alone cannot verify an intact pulse wire or a functioning sensor.

[Board interface](docs/architecture.md) · [Budget basis](bom/README.md) · [Engineering references](docs/references.md) · [History](CHANGELOG.md) · [Release process](docs/releases.md)

Historical Rev A/A1 material and v0.3 release files remain for traceability. Their dimensions, unrouted layout and old pin-4 assignment do not apply to Rev B. Use only matching Rev B boards, harness documentation and firmware.

Ryan Susman · In collaboration with Astra
