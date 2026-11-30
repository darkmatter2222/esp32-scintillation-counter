# Revision 2A engineering audit

The CD V-715 assembly reuses the rectangular B.1/B board pair. The donor fit is preliminary. The original LF&C manual identifies the parts and schematic; ruler photos establish approximate rim dimensions and show the original lid-mounted board and posts.

| Executed check | Result |
|---|---|
| KiCad 9.0.2 schematic ERC | [Analog](analog-erc.txt) and [digital](digital-erc.txt) each passed |
| KiCad DRC including schematic parity | Zero violations, unconnected pads and parity issues on [analog](analog-drc.txt) and [digital](digital-drc.txt) |
| Static CAD component-envelope intersection | [Empty](component-fit.txt). Includes board blanks, crystal, SiPM, analog connector and reservoir capacitor, digital module and approximate connector envelopes. Nominal support contacts offset by 0.01 mm. |
| Cup/plate, hood/plate and cartridge/carrier intersections | [Empty](housing-joints.txt) after 0.01 mm separation at intended contact planes |
| Distributed STLs | Four mount parts and one thin transfer template; template stock spans 194 × 108 × 0.8 mm. Actual peg holes transfer from the donor. |
| Vendor ZIP | Gerbers/drills, BOMs, centroids and assembly/schematic PDFs match the archived B.1/B files byte-for-byte. New order instructions identify the retrofit. All 49 analog and 20 digital BOM references match their centroids. |
| Firmware | Three binary hashes verified against the existing firmware manifest. Compiled and ran the host rate and bias-health tests. Firmware remains the existing ESP32-S3 image. |

Run `python3 verification/rev2A/audit.py` from a checkout to verify distributed meshes, vendor packages and firmware. The two OpenSCAD checks are selected with `part="interference"` and `part="joint-interference"` in the insert source. OpenSCAD reports an empty top-level object for a pass. The CAD does not model the original case castings as measured solids.

**Physical items still open:** four-post footprint and screw engagement, carrier stiffness and retention with a weighted dummy, side-ring and foam preload, positive lid and floor gaps; minimum closed height at each surviving post; bank plus plug in its half; safe USB fitting location and data operation; mounted sensor clearance at every corner; leak test with OLED and external light; low-load bank timeout; bias/pulse and high-rate response; installed versus bare-head response and handling repeatability. The [assembly guide](../../docs/rev2A-retrofit.md) describes how to check them. No bench or physical fit result has been recorded.

### Circuit recheck for the suspended mount

The board circuit and artwork are the existing B.1/B pair. Re-exported schematic netlists agreed with every numbered fitted pad checked on both boards; the interface test passed PH-5, comparator, ESP32 and OLED assignments. The counts of 55 analog and 23 digital design references include test points. The vendor BOMs contain 49 and 20 placements. The bias model passed 1,984 DC cases and 48 behavioral transients. Minimum modeled regulation-to-trip margin was 0.160 V and peak modeled SiPM bias was 28.350 V. See the [checked output](electrical-recheck.txt) and the [component-level audit and model assumptions](../../docs/assembly-only-audit.md). Bus noise, startup, fault transients, false counts and shock response remain physical tests.
