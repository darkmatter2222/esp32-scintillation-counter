# Rev B engineering update — 2026-11-29

## Revision C engineering prototype

Circular analog and digital layouts, a sealed crystal cup and optical head, rear OLED and side USB. Added KiCad reports, owner harness and fasteners, CAD interference checks, fit-check STLs and a revision-specific PCBWay kit. See [assembly and physical acceptance](docs/revC-probe.md).

Routed both boards; corrected SiPM footprint; added independent bias OVP, filtering, branch current limiting, threshold safeguards and ADC health reporting. Added nominal OLED mounting/guide/housing, detailed silk legends and real PCBWay exports. Physical qualification and vendor acceptance remain outstanding. VERSION remains the historical tagged release; this engineering revision is not a qualified production release.

# Unreleased — USB OLED audit

- Added circuit audit with explicit fabrication hold, fault calculations and first-article acceptance scope.
- Added OLED socket, bypass capacitor, connector documentation and prototype CPS/CPM firmware with host tests.
- Added author/repository silkscreen. Routing, full component legends, optical fit and physical qualification remain open.

# Changelog

## [v0.3](releases/v0.3.md)

Added the enclosure fit study, metal-rim crystal mount, printable dummy parts and assembly renders.

## [v0.2](releases/v0.2.md)

Drafted analog and digital circuitry, placement, protected 5 V interconnect, board BOMs and turnkey assembly brief.

## [v0.1](releases/v0.1.md)

Established the count-only design baseline, optical and electrical interfaces, cost model, validation targets and revision-aware repository structure.
