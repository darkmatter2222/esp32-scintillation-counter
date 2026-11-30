## B.3 engineering protection revision — 2026-11-30

Resized/respecified R28, R14 and R8; added separate input clamp sink and powered-off isolation; changed input resistor/loading and firmware bias scale to 13.10; corrected C17 MPN; rerouted boards; updated current documentation, checks and review exports. HOLD remains for explicit unresolved protection and physical acceptance gates. See docs/revB3-protection.md.

# B.2 electronics — 2026-11-30

Added OPA2320 preamp/baseline, 11x/21x gold-contact switch, 12-turn threshold, controlled hysteresis and testpoints. Revised OVP margin/filter and head startup current allowance. Preserved outline/interface/compatible firmware. Added circuit models, source-comparison utility, tuning/acceptance procedure and matched fabrication exports. Hardware and optical performance remain unqualified.

# Revision history

## Revision 2B · Widthwise optical cassette

Four captive TPU flexures carry the sealed optical stage on a fixed spine. Added travel stops, fixed digital-board bosses, a strapped bank bay, dimensioned sections, sourced donor information and motion checks. [Assembly](docs/rev2B-suspension.md).

## Revision 2A · LF&C CD V-715 Model 1A retrofit

Matched rectangular B.1/B electronics, four-post lid-suspended internal detector mount, protected optical chamber, free-standing sight-glass OLED, panel USB and a full half-case reservation for the bank. Added factory references, owner-photo estimates, CAD checks and print meshes. [Assembly and physical acceptance](docs/rev2A-retrofit.md).

## Revision C engineering prototype

Circular analog and digital layouts, a sealed crystal cup and optical head, rear OLED and side USB. Added KiCad reports, owner harness and fasteners, CAD interference checks, fit-check STLs and a revision-specific PCBWay kit. See [assembly and physical acceptance](docs/revC-probe.md).

## Rev B engineering update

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
