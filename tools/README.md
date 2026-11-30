## Current B.2 workflow

`build_design.py --schematic-only` updates schematics/symbols/BOMs while preserving routed boards. `label_revB2.py` is idempotent. Export and package scripts now target revB2. `compare_source.py` compares settled USB log windows; see docs/revB2-low-energy.md. Current validation is in verification/revB2; older reports remain historical.

# Engineering tools

Run from repository root. `check_interface.py`, `check_board_netlist.py` and `export_manufacturing.py` validate/export the current routed CAD. The PCB pad comparison uses `/usr/bin/python3` with KiCad 9's pcbnew module. The export script uses Python with PyMuPDF and `kicad-cli`.

`build_design.py` regenerates **unrouted** placement and schematic from `design.json`; it overwrites the current boards. `prepare_routing.py` adds critical analog routes and creates local DSN files. `finish_routing.py` imports corresponding local SES files and restores ground planes. `finalize_labels.py` adds legends once; it is not idempotent. These are engineering helpers, not a one-command reproduction of all final manual cleanup. The checked-in routed KiCad boards are authoritative. Work on a branch and rerun all checks after any regeneration.

Rev B used a local Freerouting 2.6.0 CLI session. External telemetry/API access was subsequently blocked; no further router run was needed to import the completed local SES. For future runs consult the upstream CLI/settings documentation and disable analytics (`--usage_and_diagnostic_data.disable_analytics=true`, profile telemetry false) and server mode. Confirm actual network behavior before supplying a board. Do not send design data to a hosted router merely to reproduce this layout.

Manufacturing ZIP hashes must be refreshed after any source change. BOM/CPL reconciliations omit copper-only testpoints but retain the through-hole OLED socket. Assembly PDFs hide overlapping default value fields; device values/functions are in the physical silkscreen legend and full MPNs in the BOM.
