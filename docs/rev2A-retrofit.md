# Revision 2A · CD V-715 Model 1A retrofit

The donor supplies the metal case, handle, latches and sight glass. One removable module holds the sealed NaI(Tl) crystal, SiPM and both PCBs. The rear of the detector hood doubles as the digital-board mount. The other longitudinal half of the case is reserved for a complete enclosed USB power bank, its retention strap and its plug. The OLED attaches at the original sight glass on flexible leads. The selector opening gets an opaque temporary cover. There is no knob or switch implementation in 2A.

![Plan of the proposed retrofit](../hardware/mechanical/rev2A/insert-layout.png)

[Fit-check STLs](../hardware/mechanical/rev2A/fit-check-STLs.zip) · [Editable CAD](../hardware/mechanical/rev2A/insert.scad) · [Parts and cables](../bom/rev2A-owner.csv) · [PCBWay upload kit](../manufacturing/pcbway/Rev-2A-PCBWay.zip) · [Firmware](../firmware/README.md) · [Verification](../verification/rev2A/README.md)

## Which instrument and which drawings?

The owner's photographs show Landers, Frary & Clark, New Britain, Connecticut, the yellow case, a three-screw black meter bezel and a separate zero adjuster. The original PCB hangs from yellow lid posts and carries the battery holder and large round ion chamber. The empty lower shell has radiused floor edges, latch fasteners, two dark pads, a packet and a side-wall diagram. Preserve the diagram. Confirm which posts remain with the lid after removing the old assembly. Keep the chamber intact and store the removed assembly separately.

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
| Opening width | 110 mm | The front of the crystal cup points across the case toward the nearest long sidewall. |
| Floor to open rim | 88–90 mm near the ruler | The installed closed height depends on the lid, OLED and posts. |
| Lid underside to original PCB | About 40 mm at the visible end post | A retained post can enter a space the rim dimensions suggest is free. |
| Digital PCB / analog PCB | 60 × 60 / 80 × 60 mm | Actual KiCad outlines. Four Ø3.2 mm holes per board sit 4 mm in from the corners. |

The first three readings come from the width, length and upright-depth photographs. Perspective, the ruler end, shell taper and curved floor limit precision. The in-plane dimensions are estimates at the rim. Minimum floor width, complete post coordinates, wall gauge and closed-lid clearance remain unmeasured.

## Fit the donor before fitting electronics

1. Start with **gauge.stl**. Its footprint is **96 mm along the length × 103 mm across**, with a **72 mm** high ribbed section over the detector. The physical head spans 92 mm along the length; the gauge also provides space for the populated digital board and short leads across the width. Put the gauge on sample mounting pads of the intended thickness. Mark the centerline on masking tape. Keep all detector hardware on one side. Reserve the other half from floor to lid for the bank, including its plug and strap. Approximate available bank bay at the rim is 100 × 110 mm. Measure the pack plus its plug before selecting it.
2. Offer up the stripped lid, with its permanent posts and the intended display mock-up in place. Inspect from the side and use removable soft witness material at possible collision points. Close gently; never use a latch to pull through resistance. Check both end-for-end orientations, including USB cable exit, latch rivets and the height of the potted head lead. The gauge checks the hood roof and nominal footprint. Flexible wires, the plug boot, permanent posts and the OLED still need this physical check. Document a passing orientation before purchasing PCBs or locating the panel port. An interfering casting calls for revising the insert geometry.
3. Print the **plate, cup and hood** in opaque black filament. Inspect layer seams and pilots. The plate has a broad insulating foot; attach removable mounting pads only to sound, clean floor areas, clear of the historic label and loose packet. Retain the power bank independently using a removable strap with anchored ends. Keep the bank within its bay and route only its supply lead across the centerline. Check handling retention with weights or dummies before installing the real crystal.

## Assemble the optical cartridge

The existing crystal is the sealed Shalom EO 541-001, 25 × 25 mm active crystal. The CAD assumes a Ø29 × 46 mm can, Ø24 mm factory window and 0.25 mm recess. Measure the delivered crystal before using it. The separate polished disk from the desktop enclosure is omitted.

1. Put a compliant foam cushion in the closed cup. Aim for 2 mm installed thickness behind the sample can. Fit the 35 × 1 mm opaque ring in the cup groove. The cup spigot enters the plate and the can's load-bearing metal rim seats against the annular shoulder. Select the cushion using a dummy so the screws close to the stops without rocking the can. Secure with three M3 × 8 screws and 1 mm washers; verify pilot engagement without bottoming.
2. Measure the actual front-PCB-to-rim spacing, window recess and mounted SiPM height. The optical gap equals **board-to-rim spacing + recess − mounted sensor height**. The design example gives 0.60 + 0.25 − 0.75 = **0.10 mm**. Check several positions and allow for board bow, print tolerances and screw seating. Adjust the CAD stops or use four equal insulating shims and recheck the seal. A positive measured gap across the entire sensor is required before installing the real pair.
3. Fit the 30 × 0.8 mm opaque ring outside the optical aperture. Apply a small, bubble-free film of compatible optical grease to the coupling area on the factory window. Lower the PCB optical face straight toward the can. Four nylon M3 × 6 screws seat the board on its stops. The elastomer cushions the can; screw force bypasses the glass and sensor.
4. Continuity-check all five pins on the 100 mm PH cable. Thread a plug through the hood's upper slot, seat analog J1, and leave enough bend for the plug to latch. Seal around **and between** all five wires with opaque electronics-grade sealant, keeping it off the connector. Apply a continuous 1 mm black sealing cord in the hood face groove, join the ends with compatible opaque sealant and allow it to cure. Seat the hood onto the plate with four M2.5 × 8 screws. Keep the sensor unpowered until closed.
5. Mount the digital PCB on the hood's four outer bosses with nylon M3 × 6 screws. No shared metal standoffs. The USB socket points along the length toward the end wall; choose a low-profile right-angle plug with a cable exit that stays in the electronics half. The five-pin connection is straight-through: 1 GND, 2 limited head 5 V, 3 EVENT, 4 BIAS_MON, 5 GND. Tape off the selector opening as requested and cover any unused zero-adjust penetration.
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
