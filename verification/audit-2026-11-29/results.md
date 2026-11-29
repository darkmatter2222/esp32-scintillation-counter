# Verification results

- Baseline: 1bf64aafb56ea402d3525f7567b18d545ef207ab.
- Hardware draft: ERC zero reported violations (passive-symbol limitation); DRC zero geometry violations, 57 analog and 17 digital unconnected items. Fabrication FAIL.
- `python tools/check_interface.py`: PASS, both PH-5 interfaces, OLED order, XIAO GPIO assignments and comparator pin map.
- Host C tests: PASS, rollover delta, timing, rolling counts and 64-bit totals.
- Target build: PASS at 75db320ad0a514d49dfaf228c3bc106fa439d9d8. https://github.com/darkmatter2222/esp32-scintillation-counter/actions/runs/46289407996
- Physical tests: NOT RUN. No power/noise/optical/rate/thermal/short-circuit certification.
- Firmware source and build are prototypes. Detailed component legends, routing, protection redesign and mechanics remain unfinished.
