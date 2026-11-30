# ESP32 scintillation counter

**SAFETY HOLD — 30 November 2026. Do not order, assemble or power B.2 from these files. The misuse audit found unresolved protection gaps. Previous readiness statements and numerical transient safety claims are superseded. See [complete audit](docs/safety-audit-2026-11-30.md).**

## Current electronics: B.2 adjustable low-energy prototype

**Engineering first article — physical performance unqualified.** The analog head now has an OPA2320 preamplifier, 11x/21x gain switch, multiturn threshold control and explicit trigger hysteresis. The digital board has increased head startup current headroom. Both board outlines and the five-wire interface are retained.

[B.2 safety hold](docs/safety-audit-2026-11-30.md) · [Tuning and acceptance procedure](docs/revB2-low-energy.md) · [Verification results](verification/revB2/README.md) · [Analog BOM](bom/revB2-analog.csv) · [Digital BOM](bom/revB2-digital.csv)

The B.2 ordering archives have been withdrawn pending a protection revision. The B.1/B kits referenced in historical mechanical documents are archived electronics and omit the amplifier. Mechanical Rev 2B below remains the suspension design; confirm access/clearance for the new component-side controls. Existing count-only firmware is compatible; no calibrated keV threshold is claimed.

## Revision 2B · Widthwise suspended detector

The sealed crystal, SiPM and analog board move together on four captive printed flexures inside a Landers, Frary & Clark CD V-715 Model 1A. The digital board and battery bank stay on the lid carrier. The four original lid posts are preserved.

![Installed detector and original lid mounting concept](hardware/mechanical/rev2B/installed.jpg)

[Engineering drawing set (PDF)](hardware/mechanical/rev2B/assembly-views.pdf) · [Assembly and fit dimensions](docs/rev2B-suspension.md) · [Fit-check STL kit](hardware/mechanical/rev2B/fit-check-STLs.zip) · [Parts and five-wire cable](bom/rev2B-owner.csv) · [Motion and circuit audit](verification/rev2B/README.md) · [B.2 safety hold](docs/safety-audit-2026-11-30.md)

## Archived Revision 2A · Civil Defense meter retrofit

The 2A build used a **Landers, Frary & Clark CD V-715 Model 1A** case, two rectangular PCBs, a crystal head suspended from the four original lid posts and an OLED behind the original sight glass. One longitudinal half of the case is reserved for the owner's USB power bank. Rev 2A names the retrofit assembly. PCB silkscreens and the order kit identify its matched boards as analog B.1 and digital B.

![Revision 2A insert layout](hardware/mechanical/rev2A/insert-layout.png)

| What you need | Current file |
|---|---|
| Assembly, donor dimensions, power modes and optical tests | [Rev 2A guide](docs/rev2A-retrofit.md) |
| Original LF&C manual and schematic | [Factory drawing, Figure 8-1](https://www.orau.org/health-physics-museum/files/library/civil-defense/lfc715-1a.pdf#page=11) |
| First print | [Fit-check STLs](hardware/mechanical/rev2A/fit-check-STLs.zip), start with **template.stl** and the original board hole pattern |
| Editable insert | [OpenSCAD](hardware/mechanical/rev2A/insert.scad) |
| Crystal, wiring, seals and owner hardware | [Shopping list](bom/rev2A-owner.csv) |
| Two populated boards | [PCBWay upload kit](manufacturing/pcbway/Rev-2A-PCBWay.zip) |
| Circuit sources | [Analog](hardware/analog) · [Digital](hardware/digital) |
| Code and firmware image | [Flash guide](firmware/README.md) |
| Verification and pending physical checks | [2A audit](verification/rev2A/README.md) |

Engineering first article. The ruler photographs establish the approximate opening. Transfer the factory PCB holes to the new carrier and check the suspended assembly under the closed lid and confirm optical stack tolerance before ordering. The instrument displays CPS and a rolling count. The donor's historical R/h scale and calibration belong to its original ion-chamber circuitry.

### Previous builds

[Round Rev C probe](docs/revC-probe.md) · [Rev B desktop housing](hardware/mechanical/revB/README.md) · [Electronics audit](docs/assembly-only-audit.md) · [Revision history](CHANGELOG.md)
