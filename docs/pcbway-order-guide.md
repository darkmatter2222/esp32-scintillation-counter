# PCBWay order guide — B.3 R1

Use **Rev-B3-R1-PCBWay-Turnkey.zip**. Extract it first. Create two PCB + Assembly jobs with matching quantities. One complete counter needs one of each board.

| PCBWay upload field | Analog job | Digital job |
|---|---|---|
| Gerber / PCB fabrication | Analog-B3/Analog-B3-Gerbers.zip | Digital-B3/Digital-B3-Gerbers.zip |
| Bill of materials | Analog-B3/Analog-B3-BOM.csv | Digital-B3/Digital-B3-BOM.csv |
| Pick-and-place / centroid | Analog-B3/Analog-B3-Centroid-mm.csv | Digital-B3/Digital-B3-Centroid-mm.csv |
| Other assembly files | Analog-B3/Analog-B3-Assembly-details.zip | Digital-B3/Digital-B3-Assembly-details.zip |

Do not upload the outer kit as a Gerber ZIP. Firmware is for you to install after delivery; it is not a PCB fabrication upload.

| Setting | Analog | Digital |
|---|---|---|
| Board dimensions | 80 × 60 mm | 60 × 60 mm |
| Layers | 4 | 4 |
| Material / thickness | FR-4 / 1.6 mm | FR-4 / 1.6 mm |
| Copper | 1 oz | 1 oz |
| Surface finish | ENIG | ENIG |
| Solder mask / legend | Black / white | Black / white |
| Via covering | Tented | Tented |
| Controlled impedance | No | No |
| Parts sourcing | Turnkey | Turnkey |
| Assembly sides | Both sides | Top side; includes through-hole OLED socket |
| Fitted line items per board | 67 | 27 |
| Firmware programming | Not requested | Owner programs over USB-C |
| Custom functional testing | Not requested | Not requested |

Request PCBWay's normal fabrication electrical test and standard assembly inspection. No custom fault, thermal, radiation, oscilloscope or optical test is required by this order. This does not describe the delivered boards as functionally tested.

## Paste into assembly notes

> Please fabricate and fully populate these B.3 prototype boards using the supplied matching Gerbers, BOM, placement CSV and assembly PDFs. BOM quantities are per board. Supply the boards depanelized; add process rails and panel fiducials if needed for assembly. Analog is double-sided SMT including the MICROFC-60035 SiPM on the front and C12 electrolytic on the back. Digital includes a Seeed XIAO ESP32S3 module and a through-hole female OLED socket. Do not omit these items. No custom functional testing or programming is requested. Protect the SiPM optical window from contamination; follow onsemi handling/reflow guidance, with no solvent cleaning of the optical window. Do not coat or pot the sensor. Obtain approval for electrical or footprint substitutions. Cut-tape supply of the same specified part is acceptable. Please flag parts availability or assembly-process questions before production.

## What you supply after delivery

- A straight-through five-position JST PH cable: 1→1 GND, 2→2 +5V, 3→3 EVENT, 4→4 BIAS_MON, 5→5 GND. A cable described only as "JST 5-pin" may have a different pitch or reversed wiring.
- A 3.3 V, SSD1306-compatible 128 × 64 I²C OLED, address 0x3C or 0x3D, with socket order **GND, VCC, SCL, SDA**. A reversed or offset insertion is not supported. SH1106 is not supported by this firmware.
- The crystal, optical coupling, light-tight wrapping, printed mounts and insulated enclosure. Do not press the crystal's weight directly onto the sensor window.
- An ordinary regulated 5 V USB-C supply and a USB data cable for flashing. No raw automotive power or forced-voltage USB cable.

Connect the cable and display with power removed. Unzip Firmware/revB3-firmware.zip and follow FLASH.txt to program through the XIAO's USB-C socket. The firmware starts without a USB host, displays CPS/CPM, and suppresses rates if its bias check fails. CPM takes a full minute to populate. BIAS ERROR is a diagnostic, not proof of a failed sensor; it also catches disconnected or wrong-revision hardware. USB logs include OLED status.

The gain switch selects 11× or 21×. RV1 adjusts detection threshold; lowering it generally increases counts and can also increase noise. The trimmer's shipped position is not calibrated. Sensitivity tuning may be needed after the light-tight optical assembly is complete. No PCB order can establish optical sensitivity without that assembly.

## File conventions

Centroid positions are millimetres, X positive right and Y negative downward relative to the CAD origin. Rotations and top/bottom fields are KiCad's exported convention; do not manually mirror the CSV. The bottom assembly PDF is already mirrored for a bottom-side view. Copper layer order is F.Cu, In1.Cu, In2.Cu, B.Cu; do not swap the inner files. Separate PTH and NPTH drill files are included. Assembly PDFs also show pin-1 and polarity references; PDF text maps are not component coordinates.

No order has been submitted or paid. PCBWay's quote establishes component availability, price, and schedule.

Sources checked 2026-11-30: [PCBWay manufacturing tolerances](https://www.pcbway.com/pcb_prototype/PCB_Manufacturing_tolerances.html), [Seeed XIAO documentation](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/).
