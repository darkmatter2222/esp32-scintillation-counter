# ESP32 scintillation counter

A portable gross-gamma counter for locating elevated radiation by comparing local counts per second. A sealed scintillator couples to a factory-mounted SiPM on the **analog board**. The **digital board** supplies power and sends counts from an ESP32-S3 over USB, Wi-Fi or Bluetooth LE.

**v0.2 · Revision A, draft 1.** Both boards have editable component-level schematics, component placement and priced candidate BOMs. Copper routing, firmware and prototype measurements are pending. Use this release for design review.

![Optical head and board faces](docs/figures/assembly-revA.png)

| Artifact | Analog board | Digital board |
|---|---|---|
| Editable KiCad project | [Analog CAD](hardware/analog) | [Digital CAD](hardware/digital) |
| Circuit drawing | [Analog PDF](docs/pdf/analog-revA-draft1.pdf) | [Digital PDF](docs/pdf/digital-revA-draft1.pdf) |
| Parts and unit allowances | [Analog BOM](bom/revA-analog.csv) | [Digital BOM](bom/revA-digital.csv) |

[Design and pinout](docs/architecture.md) · [Complete budget](bom/README.md) · [Factory and owner assembly](manufacturing/pcbway/revA-draft1.md) · [Measurement plan](docs/validation.md) · [Engineering references](docs/references.md)

[History](CHANGELOG.md) · [Release guide](docs/releases.md) · [Contributor guide](AGENTS.md)
