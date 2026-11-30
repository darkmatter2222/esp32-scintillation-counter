# Revision 2A engineering audit

The CD V-715 assembly reuses the rectangular B.1/B board pair. The donor fit is preliminary. The original LF&C manual identifies the parts and schematic; ruler photos establish approximate rim dimensions and show the original lid-mounted board and posts.

| Executed check | Result |
|---|---|
| KiCad 9.0.2 schematic ERC | [Analog](analog-erc.txt) and [digital](digital-erc.txt) each passed |
| KiCad DRC including schematic parity | Zero violations, unconnected pads and parity issues on [analog](analog-drc.txt) and [digital](digital-drc.txt) |
| Static CAD component-envelope intersection | [Empty](component-fit.txt). Includes board blanks, crystal, SiPM, analog connector and reservoir capacitor, digital module and approximate connector envelopes. Nominal support contacts offset by 0.01 mm. |
| Cup/plate and hood/plate intersections | [Empty](housing-joints.txt) after 0.01 mm separation at intended contact planes |
| Distributed STLs | Three printable parts and a gauge, closed edges; gauge spans 103 mm across × 96 mm lengthwise × 72 mm high |
| Vendor ZIP | Gerbers/drills, BOMs, centroids and assembly/schematic PDFs match the archived B.1/B files byte-for-byte. New order instructions identify the retrofit. All 49 analog and 20 digital BOM references match their centroids. |
| Firmware | Three binary hashes verified against the existing firmware manifest. Compiled and ran the host rate and bias-health tests. Firmware remains the existing ESP32-S3 image. |

Run `python3 verification/rev2A/audit.py` from a checkout to verify distributed meshes, vendor packages and firmware. The two OpenSCAD checks are selected with `part="interference"` and `part="joint-interference"` in the insert source. OpenSCAD reports an empty top-level object for a pass. The CAD does not model the original case castings as measured solids.

**Physical items still open:** orientation and retention in the actual stripped shell; minimum closed height at each surviving post; bank plus plug in its half; safe USB fitting location and data operation; mounted sensor clearance at every corner; leak test with OLED and external light; low-load bank timeout; bias/pulse and high-rate response; installed versus bare-head response and handling repeatability. The [assembly guide](../../docs/rev2A-retrofit.md) describes how to check them. No bench or physical fit result has been recorded.
