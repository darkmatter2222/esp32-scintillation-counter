# B.3 R1 prototype verification

All physical tests are **NOT PERFORMED**. See [change disposition and remaining gates](../../docs/revB3-protection.md). The owner has authorized prototype fabrication without mandatory custom qualification. Passing desktop checks do not guarantee sensitivity or certify arbitrary misuse survival.

| Check | Result |
|---|---|
| Analog/digital KiCad ERC | Zero errors/warnings in generated reports |
| Analog/digital DRC with schematic parity | Zero violations, unconnected pads and footprint/parity errors |
| Actual schematic interface and protection pin mapping | PASS; `interface-check.txt` |
| Routed PCB pad-net/BOM comparison | PASS; 76 analog / 30 digital placements including testpoints, 67 / 27 fitted assembly items |
| Fault-power calculations and protection topology | PASS under stated bounds; `safety-audit-results.txt` |
| Bias DC corners with revised monitor loading | 1,984 cases at 10–40 C; `bias-model-results.txt`; not startup validation |
| Ideal front-end stability / trigger model | PASS; `front-end-model-results.txt`; not a measured keV threshold or noise qualification |
| Native firmware tests | Bias scale/health and rate/window tests pass |
| Background/source log tool | Parsing, invalid-window rejection and rate-comparison tests pass |
| ESP32 target build | PASS in GitHub Actions; downloaded B.3 artifact digest and current firmware-source/image hashes verified; see `firmware-build.txt` |
| Manufacturing prototype order package | Generated real exports and consistency check; see `package-check.txt` |
| Visual review | Analog/digital front assembly PDFs inspected; no physical fit claim |

The B.2 transient model remains withdrawn as hardware validation. No copy was promoted into the B.3 test suite. Full trimmer travel and gain topology remain bounded low-voltage controls; faulty wiring, mechanical damage and component failures have separate limits.

`python tools/check_repo.py` runs source/link checks, bounded calculations and native tests. KiCad/ERC/DRC and package checks are additional steps. Current CAD, project-rule and library hashes are recorded in the generated order exports. Older revision reports do not validate B.3.
