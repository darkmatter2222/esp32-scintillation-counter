# B.3 R1 verification and manufacturing workflow

The checked-in routed boards are authoritative. `build_design.py --schematic-only` updates schematics/symbols/BOMs without replacing routes; without that flag it generates UNROUTED boards. Historical routing/label helpers must not overwrite the released layout.

1. `python tools/check_repo.py` — source links, firmware provenance, bounded models and host tests.
2. `python tools/check_interface.py` and `/usr/bin/python3 tools/check_board_netlist.py` — schematic/PCB interfaces, pad nets and BOM.
3. `python tools/export_manufacturing.py` — enforce manufacturing rule minima, no DRC exclusions, ERC/DRC parity, then generate Gerbers/drills/BOM/CPL/PDFs and complete CAD source hashes.
4. `python tools/package_pcbway_upload.py` — package the authorized prototype release and matching firmware; refuses stale CAD hashes.
5. Regenerate `manufacturing/pcbway/revB3/SHA256SUMS.json` over every file below that directory except the manifest itself.
6. `python tools/check_package.py` — check BOM values/MPNs, coordinates, rotations, layers, quantities, plot bytes, manifest and nested archive.

`tools/package_firmware.py` packages a successful PlatformIO build; `tools/check_firmware.py` verifies the included binaries against source and flash-offset manifests. Physical characterization is separate and not a mandatory custom assembly service for this prototype release.
