# ESP32 scintillation counter

A portable gross-gamma counter for locating elevated radiation by comparing local counts per second. A sealed scintillator couples to a factory-mounted SiPM on the **analog board**. The **digital board** supplies power and sends counts from an ESP32-S3 to an owner-supplied OLED and USB diagnostics.

**Fabrication HOLD — [29 November circuit audit](docs/audit-2026-11-29.md).** USB-only OLED prototype firmware and a female display socket have been added. Both boards remain unrouted; do not send these files for fabrication.

**v0.3 baseline · Mechanical revision A1.** The first enclosure design includes independent board mounts, a metal-rim crystal seat and a removable optical hood. Download the [CAD, fit-study STLs and illustrated assembly guide](hardware/mechanical/revA1/README.md). The PCB sources remain at revision A draft 1; copper routing and prototype measurements are pending. [Firmware source and tests](firmware/README.md) are now available for engineering validation.

![Assembled, exploded and cutaway views](docs/figures/mechanical/overview.jpg)

[Exploded assembly](docs/figures/mechanical/exploded.jpg) · [Cutaway](docs/figures/mechanical/cutaway.jpg) · [Optical interface](docs/figures/mechanical/optical-interface.png) · [Board placement](docs/figures/assembly-revA.png)

| Artifact | Analog board | Digital board |
|---|---|---|
| Editable KiCad project | [Analog CAD](hardware/analog) | [Digital CAD](hardware/digital) |
| Circuit drawing | [Analog PDF](docs/pdf/analog-revA-draft1.pdf) | [Digital PDF](docs/pdf/digital-revA-draft1.pdf) |
| Parts and unit allowances | [Analog BOM](bom/revA-analog.csv) | [Digital BOM](bom/revA-digital.csv) |

[Design and pinout](docs/architecture.md) · [Complete budget](bom/README.md) · [Factory and owner assembly](manufacturing/pcbway/revA-draft1.md) · [Measurement plan](docs/validation.md) · [Engineering references](docs/references.md)

[History](CHANGELOG.md) · [Release guide](docs/releases.md) · [Contributor guide](AGENTS.md)
