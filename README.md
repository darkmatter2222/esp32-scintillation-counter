# ESP32 scintillation counter

A modular gamma counter for measuring changes in counts per second (CPS). The proposed instrument pairs a sealed Ø25 × 25 mm NaI(Tl) crystal and a silicon photomultiplier (SiPM) with a USB-powered ESP32-S3 controller for Wi-Fi and Bluetooth Low Energy readout.

**v0.1 · Design baseline.** The hardware, firmware and fabrication outputs are planned. The material estimate is about $157 for one hand-assembled prototype. Sensitivity and maximum count rate await measurement.

| Start here | Contents |
|---|---|
| [Architecture](docs/architecture.md) | Optical stack, board partition and electrical interface |
| [Hardware](hardware/README.md) | Editable circuit diagrams, board layouts and enclosure work |
| [Bill of materials](bom/README.md) | Cost assumptions and downloadable CSV |
| [Firmware](firmware/README.md) | Counter and telemetry scope |
| [Validation](docs/validation.md) | Count-rate, sensitivity and noise tests |
| [References](docs/references.md) | Open designs, suppliers and technical documentation |
| [PDF exports](docs/pdf/README.md) | Revision-matched drawings and reports |
| [Manufacturing](manufacturing/pcbway/README.md) | PCBWay package contents and naming |
| [Release history](CHANGELOG.md) | Version notes and artifact status |

See [AGENTS.md](AGENTS.md) for repository conventions and the [release guide](docs/releases.md) for the distinction between a project release and a board revision.
