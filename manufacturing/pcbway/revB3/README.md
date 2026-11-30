# B.3 R1 fabrication and assembly specification

Status: owner-authorized turnkey prototype fabrication. No custom electrical qualification or programming service is ordered. Physical operation is not yet measured.

Analog 80 × 60 mm; digital 60 × 60 mm. Four-layer FR-4, 1.6 mm, ENIG, 1 oz copper, black mask, white legend, tented vias. Layer order: F.Cu, In1.Cu, In2.Cu, B.Cu. Inner layers carry ground and routed connections as plotted; use all four copper files unchanged. No controlled impedance. Minimum routed track width 0.20 mm; default net clearance 0.20 mm; global minimum clearance/width 0.15 mm; 0.30 mm via drill, at least 0.15 mm via annulus. Silkscreen text strokes are at least 0.15 mm, height at least 0.80 mm.

Analog has 67 fitted items on both sides. Digital has 27 fitted items: front SMT and a front through-hole female OLED socket. BOM quantities are per board. TP references are bare copper test pads and are deliberately absent from the purchasing BOM/CPL. All BOM components, including XIAO and SiPM, are to be sourced and populated. The loose OLED and crystal are not included in these BOMs.

Placement CSVs are millimetres, KiCad origin and rotation convention. Bottom assembly drawing is mirrored. Match BOM MPNs to package geometry and assembly drawing polarity. Do not infer sensor orientation from the active optical square alone. Sensor pin 1 is labeled on front silkscreen. No center paste deposit is specified for the SiPM; solder its four peripheral terminals, including the electrically unused terminals. Keep the optical face clear.

Use normal PCB and assembly inspection. Add assembly rails/fiducials at panel level as needed and return depanelized boards. No substitutions affecting electrical characteristics, dimensions or pinout without owner approval. Cut-tape supply of the exact specified silicon/part is acceptable; a full SiPM reel is not required for a small order.

The included source-sha256.json binds CAD, project rules, symbols, footprints and design data to these exports. Schematics and drawings are supporting assembly files; Gerbers and drills are fabrication files. See ASSEMBLY-NOTES.md in the upload kit for component-specific handling.
