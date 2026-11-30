# Revision C cylindrical probe

[Assembly view](../hardware/mechanical/revC/assembly.png) · [Print files](../hardware/mechanical/revC/fit-check-STLs.zip) · [OpenSCAD](../hardware/mechanical/revC/probe.scad) · [Owner shopping list](../bom/revC-owner.csv) · [PCBWay upload kit](../manufacturing/pcbway/Rev-C-PCBWay.zip)

The narrow end contains the existing Shalom EO 541-001 sealed 25 × 25 mm NaI(Tl) crystal. Its window faces the SiPM on the circular analog board. The rear carries the digital board, a side-facing USB-C port and the OLED. The stages pull straight apart using axial screws, so tightening the housing cannot twist the short cable or drag the sensor across the window. The digital stage also serves as the opaque rear wall of the detector. The OLED cap can be opened independently.

| Nominal CAD dimensions | Size |
|---|---|
| Overall, tip to OLED cap | 121 mm excluding fastener heads |
| Nose / nose flange | Ø39 / Ø53 mm |
| Analog collar / digital shell | Ø96 / Ø86 mm |
| Analog / digital PCB | Ø82 / Ø70 mm, 1.6 mm thick, four layers |
| USB relief | 18 mm wide at the digital PCB edge |
| Crystal can assumption | Ø29 × 46 mm, Ø24 mm window, 0.25 mm recess |
| OLED assumptions | 27.5 × 27.8 mm board, 23.5 × 23.8 mm hole spacing |

The offset nose puts the crystal over the existing sensor location. Retaining the routed boost and discriminator placement determines the width of the collar. The maximum rear diameter is wider than the 76 mm dimension of the old box. Print the shells before deciding whether the grip and rear bulk suit your hand.

## Build the dry mechanical stack first

1. Print the nose, head, control body, lid and three dummies in the STL pack. Use opaque black filament. Solid infill and thick contiguous perimeters are reasonable for a prototype. Inspect for seam voids, especially in the nose floor and bulkhead. The control-body overhang may need removable support. Clean holes by hand and trial the thread-forming pilots in scrap printed from the same material.
2. Seat the rear foam in the bottom of the loose nose cup. Lower the dummy can into it, window up. The can projects above the cup for retrieval. Fit the 35 × 1 mm black O-ring and bring the head straight onto the nose. Its annular shoulder seats only on the can's metal rim. The three M3 × 8 nose screws close the flanges against their hard stops. Adjust the foam to give light preload without rocking, rattling or bowing the rim.
3. With the real can still out, measure its diameter, length, rim width, window recess and tilt. Measure the assembled SiPM height from the PCB front using a noncontact method or a gauge supported away from the active face. With a dummy and an unloaded board, measure the actual PCB front-to-rim spacing **S** at several locations. The optical clearance is **S + window recess − mounted SiPM height**. In the model, 0.60 + 0.25 − 0.75 = **0.10 mm**. These are assumptions. A nominal 0.10 mm that can close to zero anywhere in the tolerance stack is unacceptable.
4. Set the measured positive clearance by changing the four supports and optical land together in CAD. For small increases use four equal insulating shims and reassess the inner gasket compression. If the gap is too large, revise the support height. Fit the 30 × 0.8 mm opaque ring around the optical aperture. It seals against the PCB outside the can and sensor. The solid stops determine the board position. Confirm with a dummy sensor of measured mounted height and a removable witness on the dummy window. Never use the real sensor as the gauge or push the real window against it.
5. Replace the dummy with the sealed crystal, repeat the rim and cushion check, and apply a small bubble-free film of compatible optical grease to the coupling region. Lower the analog board vertically with its optical face toward the crystal. Seat its four nylon M3 × 6 screws and insulating washers lightly and evenly. Keep the factory window intact. A deliberate 0.25–0.5 mm grease gap needs separate retention and response testing, especially after warm storage or a change of orientation. The grease supplies optical contact and carries no structural load. [Optical grease data](https://www-eng.lbl.gov/~shuman/NEXT/MATERIALS%26COMPONENTS/WLS_materials/optical-grease_EJ550.pdf)
6. Check the PH-5 cable with a continuity meter on the bench. Thread one plug through the control body's tangential floor slot, then connect the other plug to analog J1. Dry-fit both stages and both plugs. Leave a relaxed bend for service. Keep the digital-side lead outside the board edge on its way to J1. Confirm both connectors fully latch and no cable rests on C12 or a screw pilot. With the cable positioned, completely fill the slot around and between all five conductors with opaque electronics-grade sealant. Cure per its data sheet with the optics protected. Inspect both sides. The cables stay removable at each PCB connector.
7. Install the 84 × 1 mm black head seal. Slide the control body's spigot into the analog collar and seat the three M3 × 10 flange screws. Screw the digital board onto its four printed bosses with nylon M3 × 6 hardware. Face the USB connector toward the side port and fit the external plug through the relief. Mount the OLED inside the end cap on its four bosses. Check the active glass clears the lid, verify the screen is visible through the cutout, and secure the module with M1.6 hardware. Connect the four jumpers by the labels on the module, bundle them for strain relief and seat the lid using three M2.5 × 8 screws.
8. Power the assembled instrument from a USB bank. The existing [firmware and flashing guide](../firmware/README.md) apply. Check the bank stays awake at the actual load. If the bank shuts down, use its low-current mode or a bank that supports continuous low-current loads.

No board-to-board standoffs are required. The printed bosses terminate on opposite sides of the bulkhead. The PCB holes are unplated mechanical features. Metal head diameter, washers and burrs can extend beyond the hole onto masked copper or nearby parts. The supplied design uses insulating board fasteners. The three sets of housing screws are outside the PCBs.

## Connections

| Digital J1 → analog J1 | Signal |
|---|---|
| 1 → 1 | Ground |
| 2 → 2 | Current-limited head 5 V |
| 3 → 3 | 3.3 V logic EVENT |
| 4 → 4 | BIAS_MON, divided analog monitor |
| 5 → 5 | Ground |

Order one [Pololu 5633](https://www.pololu.com/product/5633), a 100 mm five-position PH-style female–female cable, 2 mm pitch. A substitute requires PHR-5-compatible housings and all five pins straight-through. Check for shorts between adjacent contacts. Raw sensor current and full boost voltage stay inside the detector head. The rear screen uses four [Adafruit 1953 male–female jumpers](https://www.adafruit.com/product/1953), male ends in digital J2. J2 pins 1–4 are GND, 3.3 V, SCL and SDA. Plug and unplug with USB disconnected.

## Fabrication and verification

Extract the Rev C PCBWay ZIP once. Submit separate fabrication and assembly inquiries for analog and digital using the Gerbers, BOM, CPL and three drawings in the corresponding folder. The old rectangular-board upload kit belongs to Rev B. The electronic population matches the previous analog B.1 and digital B design. Sources reside under [hardware/revC](../hardware/revC). The existing ESP32 firmware uses the same GPIO, thresholds and division ratios.

Both schematics pass KiCad ERC. Both PCBs pass KiCad DRC with schematic parity enabled and zero unconnected pads. The two vendor BOMs match 49 analog and 20 digital placement references. Seven print meshes rendered. OpenSCAD found empty intersections for the nominal crystal versus cup/head and the boards plus selected component envelopes versus the housings. These checks omit flexible wire shapes, tolerances, fastener heads and detailed OLED/plug geometry. [Verification reports](../verification/revC)

**First-article light test.** With the fully closed probe in a fixed location and orientation, warm it to a stable temperature. Record counts, elapsed time, displayed bias status and temperature for equal dark–light–dark intervals. Begin with dim indirect light, then normal room light. Sweep a flashlight across each seam, screw group, nose, USB opening and the OLED region while keeping the sensor enclosed. Stop if counts saturate or bias faults. Repeat with the OLED lit and dark, and repeat after disassembly and reassembly. For equal durations, a screening flag is an absolute count difference above about three times the square root of the sum of the two counts, or a repeated change synchronized with illumination. Lengthen the intervals if low counts leave inadequate sensitivity. Report duration, lamp distance, raw counts and the smallest detectable rate change. Verify detector response independently in a repeatable reference geometry, since a dead channel could also pass a light test. Recheck after carrying the probe in different orientations and after a warm storage cycle.

Physical acceptance remains open for optical clearance and collection, light leakage, USB boot and cable fit, drop/handling retention, bias startup, pulse integrity, background stability and high-rate counting. The board and enclosure packages are engineering first articles.
