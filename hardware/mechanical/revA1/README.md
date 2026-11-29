> Historical Rev A/A1 snapshot. Superseded for current work by Rev B; see the root README.

# Optical head and enclosure · Rev A1 fit study

![Assembled detector](../../../docs/figures/mechanical/assembled.jpg)

The analog PCB screws to its own posts with the SiPM facing up. The optical deck screws to four separate housing bosses. The deck centers a sealed scintillator, captures a small polished optical disk, and supports the **front metal rim** around the glass. The hood has a hard flange stop and a soft rear cushion. Tightening the hood seats its flange against the deck. The intended load path goes from the rear pad through the metal can, its rim, the printed shoulder and the housing bosses. Thin grease layers couple light through the disk to the SiPM. The mount needs neither solder nor permanent adhesive on either optical face.

| Model and views | Purpose |
|---|---|
| [Exploded assembly](../../../docs/figures/mechanical/exploded.jpg) | Installation order; harness and small board fasteners omitted for visibility |
| [Housing cutaway](../../../docs/figures/mechanical/cutaway.jpg) | Optical head, board stack and cable bay. Internal crystal and reflector volumes are illustrative. |
| [Optical interface section](../../../docs/figures/mechanical/optical-interface.png) | Enlarged contact detail and load-bearing surfaces |
| [Editable OpenSCAD assembly](enclosure.scad) | Parameters at the top; open in assembly mode or select one part |
| [Fit-study STL pack](fit-study-stls.zip) | Bed-oriented tray, deck and hood, plus dummy can and dummy analog board |

### Dimensions to confirm

The Shalom EO 541-002 catalog lists Ø25 × 40 mm as the **crystal size**. The model assumes a Ø29 × 46 mm external can with a Ø24 mm window recessed 0.25 mm behind a continuous metal rim. Confirm external diameter and length, flat metal bearing diameter, window clear aperture, recess and any protruding seam on the actual part. If there is no suitable rigid rim, this seat needs a different design. [Vendor listing](https://www.shalomeo.com/cat_detail?path=24_286_292)

| Model dimension | Nominal |
|---|---:|
| Analog / digital PCB outline | 65 × 48 / 52 × 40 mm |
| Optical center on analog PCB, using KiCad coordinates | x 28, y 23 mm |
| Analog component-free front surface / SiPM top above tray bottom | 34.00 / 34.65 mm |
| Printed annular seat / window face above tray bottom | 36.55 / 36.80 mm |
| Clear opening beneath the metal rim | Ø25.4 mm |
| Rim bearing width at the assumed diameter | 1.8 mm radially |
| Polished disk / locating pocket | Ø12 × 2 mm / Ø12.5 mm |
| Nominal total grease allowance | 0.15 mm across two interfaces |
| Rear pad, free / installed thickness | 3.0 / 2.6 mm |
| Complete housing, nominal | Approximately 84 × 64 × 88.2 mm |

The disk provides clearance for a structurally useful shoulder below a recessed window. It also adds two optical interfaces that can affect weak-pulse collection. Source a polished transparent disk with compatible grease; opaque or layer-lined filament is unsuitable. A catalog example in the modeled size is available in sapphire; a supplier-cut glass disk is another option. Verify transmission, surface finish, thickness and cost before choosing. [Example disk](https://www.baselabtools.com/Sapphire-Optical-Window--%C3%9812mm-2mm-Thick-Uncoated_p_277.html)

### First fit on the printer

1. Print the two dummy parts first, then the tray, deck and hood in opaque filament. PETG is a prototype candidate. The STL files are in millimeters and oriented for the bed. Inspect the hood's outer lugs, tray's raised board supports and port opening in the slicer for local support. Clear the optical pocket and screw holes of burrs and strings.
2. Fit the dummy board and dummy can. Check all four board holes, USB plug access with the real cable, the wire bend below the analog board and antenna clearance. The antenna, harness bend and connectors require a physical fit check; the render simplifies the electronics.
3. Measure from a common deck datum to the sensor top and to the can window seated on the rim. Subtract disk thickness from window-to-sensor spacing. Nominal remaining space is 0.15 mm. Check at several positions for tilt. Use the measured dimensions and their uncertainties: the minimum assembled clearance must stay positive with the hood seated. Use a temporary non-optical coupon during this check. Printed dummy surfaces alone cannot verify a submillimeter optical gap.
4. If the gap closes, raise the metal rim with measured annular shims or revise the CAD seat. If excessive, revise the seat or disk thickness. Check again after tightening and after thermal cycling. Adjust rear pad thickness independently so it takes up axial play without visibly deflecting the deck. The foam's force/compression curve and allowable can bearing load need confirmation. A hard cap stop alone does not set the contact force.
5. Check pad and gasket compression, seating, cable clearance and retention in several orientations using the dummy before fitting the crystal. Verify ambient-light rejection under bright room illumination and compare background and net source counts with repeated optical reassembly. Physical drop, vibration, thermal and optical performance remain untested.

### Final owner assembly after fitting

With USB disconnected and the two PCBAs already installed, lay a thin bubble-free grease film on the clean optical disk faces. Drop the disk into the central pocket, seat the can **glass down**, and lower the hood straight over the can. Tighten its three screws evenly until the flange seats. Fit the keyed harness if it was shipped disconnected. Close the housing before USB power. Keep the vendor can sealed; the opaque hood and the black annular gasket exclude room light, including light from the controller bay. Grease serves as optical coupling. The cradle and rear pad provide retention.

### CAD checks

All five STL exports have closed mesh edges. Eleven nominal interference checks found zero positive-volume overlap across the PCB supports, PCB screw heads and deck, USB shell and tray, hood and deck, can and seat, and optical stack. Those checks use the simplified component envelopes and do not include FDM tolerances or material deflection.

### Mechanical BOM for one unit

| Qty | Item | Fit-study selection |
|---:|---|---|
| 1 each | Tray, deck and hood | Printed from the same parameter set |
| 1 | Optical disk | Ø12 × 2 mm polished, optical faces clean |
| 1 | Rear cushion | Ø21 × 3 mm soft silicone foam; 0.4 mm nominal compression |
| 6 | Side guides | Compliant adhesive-backed strips, three on each diameter; trim to the measured can fit |
| 1 | Light gasket | Black closed-cell annulus, Ø40 OD × Ø35 ID; select free thickness to compress to 0.75 mm |
| 8 | PCB screws | M3 × 6 button-head, verify head envelope against deck relief |
| 4 | Deck screws | M3 × 10 button-head |
| 3 | Hood screws | M3 × 6 button-head |
| As fitted | Rim shims | Measured thin annuli contacting metal only; recheck preload after shimming |

The enclosure models Ø2.5 mm pilot holes for M3 threads. Tap the pilots on a test print and verify pullout before service. Screws, foam, optical disk, shims and assembly labor need quotes. The v0.2 $207.71 materials budget includes an $8 cradle/seal allowance, but did not separately price the optical disk or this fastener set.

To regenerate a print export, use e.g. `openscad -D 'part="hood"' --export-format binstl -o hood.stl enclosure.scad`. Valid printable selections are tray, deck, hood, dummy-can and dummy-analog. The assembly view retains installation coordinates.
