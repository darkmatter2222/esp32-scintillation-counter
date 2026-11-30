> **Electronics update:** current CAD is B.2. Use [B.2 circuit, tuning and order files](revB2-low-energy.md). Electrical values and B.1/B order links below are historical. Mechanical fit remains subject to physical verification.

# Revision 2A · CD V-715 Model 1A retrofit

The detector hangs from the **four factory PCB mounting posts**. The factory screws hold an insulating replacement carrier. Four separate fasteners secure the sealed optical cartridge to its underside. The digital PCB sits on the lid-facing side of the carrier beside the cup. The other end is open for the strapped USB power bank after trimming the carrier to the donor. The OLED attaches behind the sight glass on flexible leads and the selector opening stays covered. Neither PCB carries the crystal's weight.

![Plan of the proposed retrofit](../hardware/mechanical/rev2A/insert-layout.png)

[Fit-check STLs](../hardware/mechanical/rev2A/fit-check-STLs.zip) · [Editable CAD](../hardware/mechanical/rev2A/insert.scad) · [Parts and cables](../bom/rev2A-owner.csv) · [PCBWay upload kit](../manufacturing/pcbway/Rev-2A-PCBWay.zip) · [Firmware](../firmware/README.md) · [Verification](../verification/rev2A/README.md)

## Which instrument and which drawings?

The owner's photographs show Landers, Frary & Clark, New Britain, Connecticut, the yellow case, a three-screw black meter bezel and a separate zero adjuster. The original PCB hangs from yellow lid posts and carries the battery holder and large round ion chamber. The empty lower shell has radiused floor edges, latch fasteners, two dark pads, a packet and a side-wall diagram. Preserve the diagram. Retain every lid post, its original screw, and the original PCB as a transfer pattern. Keep the chamber intact and store the removed assembly separately.

| Exact LF&C factory reference | What it establishes |
|---|---|
| Figure 8-1, PDF page 11 | Original circuit, including the D cell, converter, electrometer, range switch and meter. [Factory schematic](https://www.orau.org/health-physics-museum/files/library/civil-defense/lfc715-1a.pdf#page=11) |
| Figure 8-2, PDF page 12 | Original PCB arrangement. [Board drawing](https://www.orau.org/health-physics-museum/files/library/civil-defense/lfc715-1a.pdf#page=12) |
| Figures 8-3 and 8-4, PDF page 13 | Original switch and meter assemblies. [Lid hardware](https://www.orau.org/health-physics-museum/files/library/civil-defense/lfc715-1a.pdf#page=13) |
| Figure 8-5, PDF page 14 | Exploded enclosure, gasket, latches and lower shell. The drawing provides part references without manufacturing dimensions or boss coordinates. [Case drawing](https://www.orau.org/health-physics-museum/files/library/civil-defense/lfc715-1a.pdf#page=14) |

ORAU lists a nominal overall family size of 8.25 × 4.5 × 7 inches, equivalent to about 210 × 114 × 178 mm. The grip is included in overall height. The Civil Defense Museum reports an aluminum lower shell on its LF&C 1A specimen and a steel bottom on its Victoreen 1A. Alloy and sheet thickness on this donor have not been measured. [ORAU](https://orau.org/health-physics-museum/collection/civil-defense/cdv-instruments/cdv-715.html) · [Manufacturer comparison and inside views](https://www.civildefensemuseum.com/southrad/cdv715.html)

## What the owner's ruler shows

| Feature | Approximate reading | Design use |
|---|---|---|
| Opening length | 200 mm | A transverse line at about 100 mm reserves the bank half. |
| Opening width | 110 mm | Position the cup near the clear long sidewall. Its axis runs between the lid and the floor. |
| Floor to open rim | 88–90 mm near the ruler | The installed closed height depends on the lid, OLED and posts. |
| Lid underside to original PCB | About 40 mm at the visible end post | Nominal depth of the carrier attachment face. Check all four fasteners against the original board. |
| Digital PCB / analog PCB | 60 × 60 / 80 × 60 mm | Actual KiCad outlines. Four Ø3.2 mm holes per board sit 4 mm in from the corners. |

The first three readings come from the width, length and upright-depth photographs. Perspective, the ruler end, shell taper and curved floor limit precision. The in-plane dimensions are estimates at the rim. Minimum floor width, complete post coordinates, wall gauge and closed-lid clearance remain unmeasured.

## Suspend the assembly from the lid

LF&C service section 4.2 specifies four fasteners for removing the original board assembly. Section 4.1 identifies a ground jumper at one of its mounting screws. Bag the jumper with the donor components. The new USB-powered circuits use their dedicated returns. Keep chassis hardware electrically isolated from both boards. [Factory removal instructions](https://www.orau.org/health-physics-museum/files/library/civil-defense/lfc715-1a.pdf#page=8)

The factory board layout and exploded case drawing, ORAU collection record, Civil Defense Museum inside views and a published CD V-715 digital retrofit were cross-checked. They establish the variant, envelope and mounting method. I could not verify four center coordinates, thread pitch, blind-hole depth or a toleranced inside profile. The independent digital retrofit drills the lower shell. Its mounting dimensions are for its replacement circuit. [Inside views](https://www.civildefensemuseum.com/southrad/cdv715.html) · [Iovine retrofit](https://makezine.com/projects/godzilla-detector-geiger-counter/)

| Nominal CAD datum | Dimension and purpose |
|---|---|
| Transfer stock | 194 × 108 × 3 mm. Trim perimeter to the actual original board and shell. This is a stock size, not a factory outline. |
| Carrier lid-facing surface | 40 mm below the assumed inside-lid datum. Factory screws pass through clearance holes made from the actual donor pattern. |
| Crystal-can rim | 55 mm below that datum. Closed cup end is at 4 mm and rear hood at 78 mm. With an 88–90 mm floor datum the illustrative clearance below is 10–12 mm. Actual lid details may reduce either clearance. |
| Optical stage | Four M3 × 8 screws through the carrier into integral bosses on the plate. No holder foot touches the floor. |
| Digital PCB | Four insulating bosses on the carrier, 8 mm high. Both boards and the entire crystal lie in the first 100 mm of case length in plan. |
| Bank opening | Scored area 86 × 92 mm in the other half. Retain material at each actual donor fastener and along load-bearing ribs. The bank, plug and strap must clear the resulting rim when the lid closes. |

1. Remove the old assembly as a unit and keep all four original screws with their washers. Preserve the posts. Print **template.stl** first. Lay it on paper with the original board in its lid orientation and transfer the board outline, all four mounting centers and post diameters to the paper. Mark the meter end on both. Use a paper rubbing of the four post tips if the occupied old board cannot lie flat. Only the new carrier is drilled.
2. Place the template against the tracing in both end-for-end orientations. The round opening surrounds the crystal cup; the rectangular slot is the cable passage. Check each post and its screw head against the full cartridge, digital board, its leads, lid castings and OLED. A hole must have a continuous load path to the carrier edges and adequate material under its washer. Keep each actual peg and its bearing pad intact even where the bank opening is scored. A hole inside a component or outside the stock needs a layout adjustment in CAD. Do not relocate a donor peg.
3. Print **carrier.stl**. It is a solid transfer blank in the bank half. Use the tracing or original PCB to center-mark and drill the four holes to the old board's clearance diameter. Trim and deburr the blank and open its scored bank window after locating the holes. Leave at least the modeled 8 mm edge ribs where possible and continuous ribs to any interior mounting pad. Dry-fit the bare carrier to all four posts. Compare screw protrusion through the old and new stack; match engagement with measured local counterbores or correct-length matching screws if needed. Screws must seat the carrier without bottoming, distorting it, or pulling the posts sideways.
4. Install the empty cartridge using its four hanger bosses, then install the digital-board dummy or bare PCB. Verify clearances at the closed lid with soft witnesses and the correct cables. Confirm positive cup-to-lid and hood-to-floor clearance when inverted and gently handled. The CAD omits the exact casting, switch bosses, fasteners, wires and deflection. Trial the mount with an inert dummy can of representative mass before installing the crystal. Secure the bank independently in the reserved end; opening the lid must not lift the bank or pull its cable.
5. Use foam locally. Seat the closed-cell rear pad behind the metal can and fit two soft lateral rings so the can cannot rattle sideways. The metal rim bears against the printed shoulder and the four board stops set the optical gap. Keep free sponge, loose fibers and compressive packing away from the factory window, SiPM, grease and exposed circuitry. Hard packing between the bottom shell and the cup would transmit case movement into the optical stack.

## Assemble the optical cartridge

The existing crystal is the sealed Shalom EO 541-001, 25 × 25 mm active crystal. The CAD assumes a Ø29 × 46 mm can, Ø24 mm factory window and 0.25 mm recess. Measure the delivered crystal before using it. The separate polished disk from the desktop enclosure is omitted.

1. Fit two soft black 29 mm ID × 1 mm cross-section rings in the internal grooves against the metal can wall. Nominal groove diameter is 30.7 mm for a 29 mm can, giving 0.15 mm radial squeeze. Check the dummy slides in by hand without forcing it. Put a compliant closed-cell foam cushion in the closed cup. Aim for 2 mm installed thickness behind the sample can. Fit the 35 × 1 mm opaque ring in the cup groove. The cup spigot enters the plate and the can's load-bearing metal rim seats against the annular shoulder. Select the cushion using a dummy so the screws close to the stops without rocking the can. Secure with three M3 × 8 screws and 1 mm washers; verify pilot engagement without bottoming.
2. Measure the actual front-PCB-to-rim spacing, window recess and mounted SiPM height. The optical gap equals **board-to-rim spacing + recess − mounted sensor height**. The design example gives 0.60 + 0.25 − 0.75 = **0.10 mm**. Check several positions and allow for board bow, print tolerances and screw seating. Adjust the CAD stops or use four equal insulating shims and recheck the seal. A positive measured gap across the entire sensor is required before installing the real pair.
3. Fit the 30 × 0.8 mm opaque ring outside the optical aperture. Apply a small, bubble-free film of compatible optical grease to the coupling area on the factory window. Lower the PCB optical face straight toward the can. Four nylon M3 × 6 screws seat the board on its stops. The elastomer cushions the can; screw force bypasses the glass and sensor.
4. Continuity-check all five pins on the 100 mm PH cable. Thread a plug through the hood's upper slot, seat analog J1, and leave enough bend for the plug to latch. Seal around **and between** all five wires with opaque electronics-grade sealant, keeping it off the connector. Apply a continuous 1 mm black sealing cord in the hood face groove, join the ends with compatible opaque sealant and allow it to cure. Seat the hood onto the plate with four M2.5 × 8 screws. Keep the sensor unpowered until closed.
5. Mount the digital PCB on the carrier’s four lid-facing bosses with nylon M3 × 6 screws. No shared metal standoffs. The USB socket points along the length toward the end wall; choose a low-profile right-angle plug with a cable exit that stays in the electronics half. The five-pin connection is straight-through: 1 GND, 2 limited head 5 V, 3 EVENT, 4 BIAS_MON, 5 GND. Tape off the selector opening as requested and cover any unused zero-adjust penetration.
6. Put the OLED behind the sight glass. Use removable adhesive at the rigid module perimeter, clear of the active glass. Add an insulating sheet behind its exposed pins and strain-relieve four 150 mm flying leads at the lid. J2 order is **GND, 3.3 V, SCL, SDA**. Check against the OLED markings before connecting. Mask the old R/h scale if visible. The firmware displays counts per second and a rolling count.

## USB and battery modes

Use a commercially enclosed 5 V USB power bank. A single panel USB-C female-to-male data extension provides external access. The interior plug is moved manually with power removed. Position the panel fitting on the electronics-half sidewall after checking its nut, cable turn, lid and latch. The selected Adafruit 6069 accepts 12–18 mm openings; confirm the purchased fitting and panel thickness before modifying the donor. A hole coordinate cannot be assigned from the photos. Secure the cable to the insert so it cannot tug the OLED or potted harness. [Panel fitting](https://www.adafruit.com/product/6069)

| Mode | Power-bank output | Panel extension's internal plug |
|---|---|---|
| Portable counting | Short 5 V lead to XIAO USB-C | Park unplugged and insulated |
| External USB power or firmware upload | Disconnect the bank lead from the XIAO | Plug into XIAO; external USB connects at panel |
| Charge the bank with detector off | Disconnect the bank output lead | Plug into bank's USB-C charging input; connect charger outside |

One USB source feeds the XIAO at a time. This design assumes neither bank pass-through charging nor an automatic power switch. Test bank low-current shutdown, display operation, battery runtime and USB data in both external plug orientations before seating the insert permanently.

## Light leakage and gamma response

The window passes visible light and the OLED generates it inside the shell. The separate optical head provides the primary light barrier. With a closed detector at stable temperature and constant geometry, record timed background counts in alternating dark / lit / dark intervals. Light the sight glass, seams, selector cover, USB fitting and cable feedthrough separately. Repeat with the OLED lit and blanked and after reopening the case. Watch for bias faults or saturation. Verify a repeatable detector response in a reference geometry as well, since a dead detector can pass a light-leak test. Record raw counts and duration so counting uncertainty can be assessed.

A single thin wall is preferable in the sensing direction. Place the cup beside the clear sidewall, away from the bank, latch and heavy casting. For **1.0 mm of pure aluminum** at normal incidence, the calculated unscattered transmission is about **74% at 30 keV**, **93% at 60 keV**, and **98% at 600 keV**, using exp(−(μ/ρ)ρt), density 2.70 g/cm³. These figures illustrate the energy dependence. Actual wall thickness, the crystal can, print, threshold and angle affect count response. Compare equal-time, fixed-distance measurements with the same sealed head outside and inside the shell before interpreting a field difference. The original R/h calibration does not apply to this retrofit. [NIST attenuation coefficients](https://physics.nist.gov/PhysRefData/XrayMassCoef/ElemTab/z13.html)

## PCBWay

Rev 2A identifies the **retrofit assembly**. It uses the existing rectangular **analog B.1** and **digital B** without a board respin. The round Rev C PCBWay kit belongs to the prior probe. Extract [the matched rectangular upload kit](../manufacturing/pcbway/Rev-2A-PCBWay.zip) once and submit one fabrication + turnkey assembly inquiry for each of its two folders. Use the Gerber ZIP, BOM, centroid and assembly-details ZIP from that same folder. The owner supplies the case, optics, OLED, wiring and bank. Reuse the existing [firmware](../firmware/README.md).
