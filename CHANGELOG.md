# Changelog

## 2026-12-01 — PCBWay quotation BOM correction

Reformatted and consolidated both B.3 assembly BOMs to PCBWay's required sourcing fields after quotation T-1C24W1098548A. Analog: 49 sourcing lines covering 67 fitted components; digital: 17 sourcing lines covering 27 fitted components, including the THT OLED socket. The corrected CSVs are at `manufacturing/pcbway/revB3/{analog,digital}/PCBWay-BOM.csv`. The package builder now verifies grouped references, per-board quantities, source MPNs, soldering type and side before embedding the corrected CSVs in the regenerated R1 turnkey ZIP; manifests were refreshed. PCBWay independently flagged analog vias in solder pads, requiring a resin-fill fabrication quote/decision. No PCB copper, component values or firmware were modified.

## [v0.4](releases/v0.4.md)

Released B.3 R1 for owner-authorized turnkey prototype assembly after fresh desktop checks. Tightened manufacturing minima, thickened legends and added SiPM orientation marking; added complete source provenance, rotation/quantity checks, order guide and matched upload kit. Physical performance remains unmeasured.

## [v0.3](releases/v0.3.md)

Added the enclosure fit study, metal-rim crystal mount, printable dummy parts and assembly renders.

## [v0.2](releases/v0.2.md)

Drafted analog and digital circuitry, placement, protected 5 V interconnect, board BOMs and turnkey assembly brief.

## [v0.1](releases/v0.1.md)

Established the count-only design baseline, optical and electrical interfaces, cost model, validation targets and revision-aware repository structure.
