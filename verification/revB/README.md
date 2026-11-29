# Rev B verification record — 2026-11-29

Completed in software/CAD:

- KiCad 9.0.2 ERC: both schematics **0 errors, 0 warnings**.
- KiCad DRC: both boards **0 violations, 0 unconnected items, 0 footprint errors**. No waived DRC violations.
- Every fitted board pad compared with the exported schematic netlist; analog 50 and digital 23 component/feature references match source BOMs. Vendor BOMs correctly omit six analog and three digital copper testpoints: 44 + 20 purchased/placed items.
- PH-5 pin continuity contract, OLED order, XIAO assignments and comparator pin map checked by `tools/check_interface.py`.
- Host counter tests pass: wrap, rolling window, elapsed-time CPS, 64-bit totals. Host bias-health boundary/conversion tests pass.
- Eight OpenSCAD fit-model STL exports completed. Board/tray interference test (0.01 mm lift to exclude intended support contact), display/lid and can/deck intersections were empty. These checks use nominal envelopes; they do not cover every component, screw, wire, tolerance or deformation.
- Gerbers/drills/CPL/BOM/schematic and assembly PDFs exported from the routed boards. Source hashes accompany each board package.

Firmware compilation status is recorded in `firmware-build.txt` when completed. Physical tests have **not** been performed. `physical-results.csv` is deliberately blank apart from an explicit NOT PERFORMED record. Follow the staged test requirements in `docs/revB-readiness.md`.

The local routing session produced the SES files before an external analytics/API connection was blocked. Only the resulting local session data were imported thereafter; no further router invocation was needed. For any future routing run, use the documented telemetry-disabled/offline configuration and verify network behavior before providing design data. Routing itself is not a signal-integrity simulation.
