# ESP32 scintillation counter

## B.3 R1 — ready to submit for turnkey prototype fabrication

[Download the PCBWay order kit](manufacturing/pcbway/Rev-B3-R1-PCBWay-Turnkey.zip) and [follow the upload guide](docs/pcbway-order-guide.md). The kit contains separate analog/digital Gerbers, plated and non-plated drills, BOMs, placement files, assembly drawings, schematics, matching compiled firmware and checksums.

Both routed boards pass fresh ERC and DRC with schematic parity, with zero violations and zero unconnected pads. BOMs, placement coordinates/rotations and source hashes are checked. [Full audit and limitations](docs/audit-2026-11-30-release.md) · [verification](verification/revB3/README.md).

This is a first prototype fabrication release, not a claim of physically validated performance. The owner has authorized ordinary turnkey assembly without mandatory custom factory qualification. Earlier engineering holds and the proposed factory acceptance contract are superseded for this prototype order; unperformed tests remain unperformed.

## PCBWay BOM correction — December 1, 2026

PCBWay requested complete sourcing BOMs for quote T-1C24W1098548A. The corrected grouped turnkey lists are [analog](manufacturing/pcbway/revB3/analog/PCBWay-BOM.csv) (67 fitted components) and [digital](manufacturing/pcbway/revB3/digital/PCBWay-BOM.csv) (27 fitted components). The initial R1 ZIP had insufficient vendor sourcing columns and should not be reused for BOM upload without replacement. PCBWay also flagged analog vias in solder pads; this separate assembly-process issue requires quote confirmation. See [order guide](docs/pcbway-order-guide.md).

## Owner workflow

Order equal quantities of the two populated boards. Supply the straight-through PH-5 cable, SSD1306-compatible OLED with GND/VCC/SCL/SDA pin order, crystal, optical coupling and insulated enclosure. Connect with power removed, then use ordinary regulated 5 V USB-C and flash the [included B.3 firmware](firmware/README.md). No battery circuit or external programmer is required. Threshold sensitivity is adjustable and may require tuning after optical assembly.

Firmware monitors bias and display communications, counts pulses independently of screen updates and suppresses valid rates on detected bias faults. It does not contain an end-to-end injected-pulse self-test. It reports counts, not a calibrated spectrum, energy cutoff or dose rate.

[Analog BOM](bom/revB3-analog.csv) · [Digital BOM](bom/revB3-digital.csv) · [B.3 circuit details](docs/revB3-protection.md).

## Mechanical assembly

The [Rev 2B suspended detector](docs/rev2B-suspension.md) remains an enclosure concept for the Landers, Frary & Clark CD V-715 Model 1A case. Board outlines and mounts are unchanged; a complete B.3 closed-case fit has not been established. [Drawings](hardware/mechanical/rev2B/assembly-views.pdf) · [Fit-check models](hardware/mechanical/rev2B/fit-check-STLs.zip).

## Development

Run `python tools/check_repo.py`, `python tools/check_interface.py`, `/usr/bin/python3 tools/check_board_netlist.py`, `python tools/export_manufacturing.py`, `python tools/package_pcbway_upload.py`, and `python tools/check_package.py`. See [tools](tools/README.md) for the export/manifest order. Historical revisions are not current order files.
