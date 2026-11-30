# Revision 2B verification

The final CAD was checked at rest, in displaced positions, and after export to STL. The enclosure, plug bodies and bank are planning envelopes. The donor fit, spring characteristics, optical coupling and electronics bench performance require a built first article.

| Executed check | Result |
|---|---|
| Static OpenSCAD solid intersections | No positive-volume overlap between modeled moving shell and fixed carrier, component envelopes and supports, or outer catch and spine. Four zero-volume contact faces remain where the inner TPU hubs seat against the moving hood. |
| Independent triangle-mesh motion test | 79 discrete poses, zero surface collisions. Checks the rigid moving housings, retainers, analog board and sleeves against the trimmed carrier and digital PCB. Checks rest, 24 radial directions at 0.9 mm radius with axial offsets −0.7, 0 and +0.7 mm, and ±0.35° about each axis independently. |
| Print files | Seven distinct binary STLs. All mesh edges have two incident triangles. Template 194 × 108 × 0.8 mm. The carrier is one connected rigid body. Springs and rear discs print four times each. |
| Fresh KiCad rule checks | Both schematics passed ERC; both routed boards passed DRC with schematic parity, zero unconnected pads and zero footprint errors. [Analog ERC](analog-erc.rpt) · [Analog DRC](analog-drc.rpt) · [Digital ERC](digital-erc.rpt) · [Digital DRC](digital-drc.rpt). |
| Electronic interfaces and CAD nets | Re-exported both KiCad schematic netlists and compared all fitted numbered pads, 55 analog and 23 digital design references. PH-5 harness, OLED, XIAO and comparator assignments pass. |
| Existing board release | Rechecked both vendor packages against archived fabrication sources. 49 analog and 20 digital populated references match centroids. Three firmware payload hashes match. The two boards retain their [zero-violation ERC/DRC reports and bias-model results](../rev2A/README.md). |

Run `python hardware/mechanical/rev2B/make_views.py /tmp/rev2b-views` with OpenSCAD, Blender 4.3 and KiCad Python installed to rebuild the source meshes, execute the motion check and render the views. From a checkout run `python verification/rev2A/audit.py`, `python tools/check_interface.py`, and `/usr/bin/python3 tools/check_board_netlist.py` to check the inherited electronics.

The discrete mesh check excludes cable flex, battery geometry, donor castings, elastomer deformation and unmodeled components. The two 0.8–0.91 mm catch gaps and 1 mm radial stop are CAD geometry; full combinations of rotation and translation and shock transfer require physical testing. The smallest identified connector-to-wall envelope margin is 1.89 mm. Current assembly is for fit and bench trials. [First-article measurements and acceptance](../../docs/rev2B-suspension.md#physical-release-checks).
