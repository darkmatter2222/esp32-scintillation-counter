# Rev B housing and OLED fit check

Use this model with the **80 × 60 mm analog and 60 × 60 mm digital Rev B PCBs**. Rev A1 prints do not fit. The boards sit beside each other, separated by 8 mm, in a nominal **158 × 76 × 76.2 mm** enclosure. The analog sensor remains at PCB coordinate (28,23). Both PCB front surfaces are 22 mm above the bottom of the tray. Analog components face down; digital components face up. USB-C faces the front wall. A removable optical deck and hood isolate the SiPM from OLED light.

[Editable OpenSCAD](enclosure.scad) · [Fit-check STL pack](fit-check-stls.zip)

The pack contains tray, deck, hood, display lid, OLED guide, one OLED spacer (print four), dummy OLED and dummy crystal can. Use opaque filament. Print the dummies first. The guide's header opening belongs on the USB side; do not reverse it. Supports/print orientation may be needed for the lid. Check screw pilot sizing on a small coupon before printing everything.

| Item | Nominal CAD assumption / requirement |
|---|---|
| OLED family | ELEGOO B0D2RMQQHR, V3.22 marking, SSD1306, 128 × 64; owner supplied |
| OLED outline | 27.5 × 27.8 mm; 1.2 mm PCB |
| OLED holes | 23.5 × 23.8 mm spacing, nominal Ø2 mm |
| OLED header | 2.54 mm pitch; GND, VCC, SCL, SDA left to right viewed from screen |
| Populated socket | Samtec SSW-104-01-G-S, 8.51 mm body |
| OLED standoff | 11.01 mm nominal above carrier front; **adjust to actual seated header** |
| Display fastening | Four M1.6 screws/nuts and insulating washers through carrier/OLED; verify length and engagement |
| PCB fastening | Eight M3 screws, nominal 6 mm; tapped Ø2.5 mm printed pilots |
| Optical can | Assumed Ø29 × 46 mm outside, Ø24 mm window recessed 0.25 mm |
| Optical coupling | Separate polished Ø12 × 2 mm optical disk, thin grease films; never a printed transparent substitute |
| Rim support | Ø25.4 mm aperture; metal rim carries clamp load, not the sensor or glass |
| Cushion / gasket | Rear foam and opaque annular light seal, fit to actual can; retained Rev A1 optical concept |

**The owner confirmed the front-view pin order. The previous photos show a four-hole module. The ELEGOO listing specifies a 3.3–5 V supply. The mechanical dimensions below use the GME12864-11 reference drawing. The deeper tray provides 17.6 mm from the analog PCB underside to its floor for J1 and the harness. Actual cable bend and seating still need a physical fit check.** Before ordering the carrier, measure the real OLED outline, hole spacing, pin order, pin projection and seated height. Confirm it runs from 3.3 V and that its I²C pullups do not exceed 3.3 V. Adjust `oled_gap` and re-export the spacer/guide/lid if necessary. The PCB mounting holes use Ø2.2 mm clearance; check the smaller actual module holes before selecting screws. Plug in with power removed. Verify all four pins enter their own sockets before lowering the retaining screws. The unshrouded header is not electrically reversal-proof; the guide and markings reduce assembly mistakes.

Install a continuous opaque, electrically insulating soft gasket around the sensor between the analog PCB front and the optical deck. Nominal compressed thickness 0.75 mm, inside diameter 14 mm, outside diameter 20 mm. Keep it clear of the optical disk and sensor. Light from the cable passage must stay outside this seal. The printed deck and hood alone do not establish light tightness.

The can dimensions remain vendor assumptions. Confirm the external can, load-bearing metal rim, glass recess, and total optical gap before fitting the real crystal. Use a dummy to check that the hood reaches its hard stop without load on the sensor. The nominal total grease clearance is only 0.15 mm; printing tolerances cannot establish this. Measure it and add rim shims as needed. Do not use the real crystal for a force-fit trial.

The STL geometry is a **fit model**, not proof of tolerances, impact resistance, light tightness or optical efficiency. See the physical acceptance checklist in `docs/revB-readiness.md`.
