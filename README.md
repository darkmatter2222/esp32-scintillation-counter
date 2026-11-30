# ESP32 scintillation counter

## Revision 2A · Civil Defense meter retrofit

The active build uses a **Landers, Frary & Clark CD V-715 Model 1A** case, two rectangular PCBs, a crystal head suspended from the four original lid posts and an OLED behind the original sight glass. One longitudinal half of the case is reserved for the owner's USB power bank. Rev 2A names the retrofit assembly. PCB silkscreens and the order kit identify its matched boards as analog B.1 and digital B.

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
