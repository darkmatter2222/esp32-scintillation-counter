# ESP32 scintillation counter

A portable gross-gamma counter for locating elevated radiation by comparing local counts per second. A sealed scintillator couples to a factory-mounted SiPM on the **analog board**. The **digital board** supplies power and sends counts from an ESP32-S3 over USB, Wi-Fi or Bluetooth LE.

**v0.3 · Mechanical revision A1.** The first enclosure design includes independent board mounts, a metal-rim crystal seat and a removable optical hood. Download the [CAD, fit-study STLs and illustrated assembly guide](hardware/mechanical/revA1/README.md). The PCB sources remain at revision A draft 1; copper routing, firmware and prototype measurements are pending.

![Assembled, exploded and cutaway views](docs/figures/mechanical/overview.jpg)

[Exploded assembly](docs/figures/mechanical/exploded.jpg) · [Cutaway](docs/figures/mechanical/cutaway.jpg) · [Optical interface](docs/figures/mechanical/optical-interface.png) · [Board placement](docs/figures/assembly-revA.png)

| Artifact | Analog board | Digital board |
|---|---|---|
| Editable KiCad project | [Analog CAD](hardware/analog) | [Digital CAD](hardware/digital) |
| Circuit drawing | [Analog PDF](docs/pdf/analog-revA-draft1.pdf) | [Digital PDF](docs/pdf/digital-revA-draft1.pdf) |
| Parts and unit allowances | [Analog BOM](bom/revA-analog.csv) | [Digital BOM](bom/revA-digital.csv) |

[Design and pinout](docs/architecture.md) · [Complete budget](bom/README.md) · [Factory and owner assembly](manufacturing/pcbway/revA-draft1.md) · [Measurement plan](docs/validation.md) · [Engineering references](docs/references.md)

[History](CHANGELOG.md) · [Release guide](docs/releases.md) · [Contributor guide](AGENTS.md)
