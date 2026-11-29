# Rev B verification record — 2026-11-29

Completed in software/CAD:

- KiCad 9.0.2 ERC: both schematics **0 errors, 0 warnings**.
- KiCad DRC: both boards **0 violations, 0 unconnected items, 0 footprint errors**. Native KiCad schematic parity also passed for both boards. No waived DRC violations.
- Every fitted board pad compared with the exported schematic netlist; analog 55 and digital 23 component/feature references match source BOMs. Vendor BOMs correctly omit six analog and three digital copper testpoints: 49 + 20 purchased/placed items.
- PH-5 pin continuity contract, OLED order, XIAO assignments and comparator pin map checked by `tools/check_interface.py`.
- Host counter tests pass: wrap, rolling window, elapsed-time CPS, 64-bit totals. Host bias-health boundary/conversion tests pass.
- Eight OpenSCAD fit-model STL exports completed. Board/tray interference test (0.01 mm lift to exclude intended support contact), display/lid and can/deck intersections were empty. These checks use nominal envelopes; they do not cover every component, screw, wire, tolerance or deformation.
- Gerbers/drills/CPL/BOM/schematic and assembly PDFs exported from the routed boards. Source hashes accompany each board package.

Firmware compilation status is recorded in `firmware-build.txt` when completed. Physical tests have **not** been performed. `physical-results.csv` is deliberately blank apart from an explicit NOT PERFORMED record. See the outstanding engineering characterization in `docs/revB-readiness.md`.

The local routing session produced the SES files before an external analytics/API connection was blocked. Only the resulting local session data were imported thereafter; no further router invocation was needed. For any future routing run, use the documented telemetry-disabled/offline configuration and verify network behavior before providing design data. Routing itself is not a signal-integrity simulation.

## Analog B.1 regression evidence

Run `python verification/revB/bias_transients.py` to repeat both the DC and dynamic checks. The numerical assumptions, limits and outcomes are recorded in the [assembly-only audit](../../docs/assembly-only-audit.md). Five additional back-side parts (U6–U9 and C12) distinguish this board from the earlier analog B revision. The digital board, pinout and firmware remain compatible. The C12 body projects 6.2 mm into the 17.6 mm under-board space, leaving 11.4 mm nominal floor clearance.
