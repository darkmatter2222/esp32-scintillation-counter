# Current B.3 engineering workflow

The checked-in routed boards are authoritative. `build_design.py --schematic-only` updates schematics/symbols/BOMs without replacing routes. Without that flag it generates UNROUTED boards and must not be run over the final layout casually. Older routing/label helpers refer to historical revisions.

- `check_repo.py`: current status, source/model/host-test consistency.
- `check_interface.py`: actual exported schematic interface mappings.
- `check_board_netlist.py`: all PCB pad nets versus schematic and B.3 BOM; run with `/usr/bin/python3` for pcbnew.
- `export_manufacturing.py`: B.3 ERC/DRC-gated real Gerber, drill, placement and assembly exports.
- `package_pcbway_upload.py --review`: explicitly marked engineering-review ZIP during HOLD; ordinary package generation refuses the hold.
- `check_package.py`: review-export/manifest consistency; not a safety approval.
- `package_firmware.py`: B.3-only binaries and source hashes after a successful PlatformIO build.

No hosted router or telemetry was used for the B.3 routing edits. Existing historic scripts and verification directories are not current release checks. All physical acceptance remains separate from CI.
