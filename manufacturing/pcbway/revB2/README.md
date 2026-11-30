**SAFETY HOLD — 30 November 2026. Do not order, assemble or power B.2 from these files. The misuse audit found unresolved protection gaps. Previous readiness statements and numerical transient safety claims are superseded. See [complete audit](../../../docs/safety-audit-2026-11-30.md).**

# PCBWay Rev B.2 engineering first article

**Matched engineering prototype: analog B.2, digital B.2.** The component scope includes U6–U9 (four LM4040AIM3-10.0/NOPB) and polarized C12 (positive to BOOST). The head adds an OPA2320 preamplifier, gain switch and multiturn threshold. See TUNING-AND-ACCEPTANCE.md.

**Engineering quote only. Order scope: board fabrication and component population only. Not a production-qualified release.** This package describes one matched analog + digital pair. Quote board fabrication and full assembly, including the XIAO module and female OLED socket. The owner supplies the OLED, sealed crystal and printed housing; exclude the OLED and crystal from the PCBA quote.

Submit each board's `gerbers.zip`, `BOM.csv`, `CPL.csv`, schematic and both assembly PDFs. The harness specification below is for owner assembly. VERIFICATION.md is the engineering record, outside the supplier scope. Do not use historical Rev A files.

| Fabrication item | Requirement |
|---|---|
| Boards | Analog 80 × 60 mm; digital 60 × 60 mm |
| Stackup | Four-layer FR-4, 1.6 mm nominal; F signal / In1 and In2 ground pours with local signal/power routing / B signal + GND |
| Copper | Quote standard 1 oz outer; fabricator standard inner stackup, confirm before fabrication |
| Surface / mask | ENIG, opaque solder mask, contrasting white silkscreen |
| Minimum design geometry | 0.20 mm tracks / clearance, 0.60 mm vias with 0.30 mm finished drills; see Gerbers for actual geometry |
| Vias | Tent on both sides; no exposed via or pasted pad under SiPM center paddle or unused XIAO underside contacts |
| Assembly | Analog both sides, digital front SMT plus through-hole OLED socket; testpoints are PCB copper, not purchased parts |
| Scope | Ship the two populated boards. Quote electrical acceptance/initial adjustment separately using TUNING-AND-ACCEPTANCE.md; no final optical assembly. |
| Substitutions | None without review, particularly OPA2320AIDR, 3224W-1-103E, JS102011SABN, TLV3012B, SiPM, MAX5026, comparator, reference divider, XIAO and OLED socket |
| First article | Fit R4 with the other BOM parts in the ordinary assembly pass |

CPL is KiCad's mm format: origin at the CAD board origin (upper-left outline corner), X positive right, Y negative downward in the exported file. Rotation and `top`/`bottom` side follow KiCad. Both assembly PDFs and the KiCad sources are authoritative for orientation; confirm the machine's rotation convention before placement. Do not blindly reinterpret a bottom-side angle as a top-side angle.

SiPM U3: use onsemi case 512AG's four small asymmetric contacts. Pin 1 = anode, pin 3 = cathode, pin 2 fast output unused, pin 4 soldered but floating. **No center-paddle paste or solder.** Keep its optical window free of flux, cleaning residue and handling damage. Follow onsemi moisture/reflow instructions and confirm the assembly sequence. The XIAO is a purchased module: confirm its permissible reflow/manual soldering process; no battery is fitted or connected. Its native USB-C supplies and programs the entire unit.

Harness: 1 × PH-5 keyed cable, 100–150 mm nominal, 26–28 AWG, JST PHR-5 housings and compatible crimp terminals at both ends, straight-through **1→1, 2→2, 3→3, 4→4, 5→5**. Pin functions: 1 GND, 2 HEAD_5V, 3 EVENT, 4 BIAS_MON, 5 GND. Verify by continuity, not wire colors or visual orientation. Pin 4 changed from Rev A's NC; do not mix board revisions. Owner sources the finished harness separately. No user soldering is intended.

Owner fits the optics, harness and OLED with power removed, closes the light-tight head, then applies USB power and flashes from a computer. This is an unqualified prototype.

Material numbers in repository BOMs are planning allowances, not a supplier quote. Assembly labor, setup, four-layer fabrication, shipping/tax, optical coupling disk, printed parts and mechanical hardware are separate.

B.2 controls: SW1 gold-contact JS102011SABN uses the same footprint geometry as SAQN. RV1 is a 3224W multiturn trimmer, not the old TC33X. Digital F1 is a 500 mA hold PTC; head limiter R3 is 100k. Initial qualified adjustment: gain 11x, threshold TP3 minus baseline TP8 = +0.20 V; owner performs final optical tuning.
