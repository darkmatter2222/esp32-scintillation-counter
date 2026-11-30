# ESP32 scintillation counter

## Current electronics: B.3 protection revision — engineering HOLD

B.3 implements resistor fault-power corrections and protected EVENT/bias-monitor inputs. Both editable boards are routed; verification and manufacturing exports are revision-specific. **This is not cleared for owner assembly/power-up or claimed to survive arbitrary misuse.** The remaining gates are listed explicitly in the [B.3 disposition and acceptance record](docs/revB3-protection.md). B.2 and older ordering packages are not approved fallbacks.

- [Changes, feedback disposition, interface and remaining issues](docs/revB3-protection.md)
- [B.3 verification](verification/revB3/README.md)
- [Manufacturing status and review files](manufacturing/pcbway/README.md)
- [Analog BOM](bom/revB3-analog.csv) · [Digital BOM](bom/revB3-digital.csv)
- [Firmware — B.3 requires the new bias scale](firmware/README.md)
- [Original B.2 misuse audit](docs/safety-audit-2026-11-30.md) — historical baseline

## Intended owner workflow

The next revision must support USB power, firmware upload and automatic electrical startup diagnostics without owner bench tests. Electrical qualification and per-unit acceptance belong to the assembler/test service before shipment. See the [factory acceptance requirements](docs/factory-acceptance.md). These are requirements, not completed B.3 features or an accepted factory quote.

## Mechanical assembly

The [Rev 2B suspended detector](docs/rev2B-suspension.md) is the existing mechanical concept for the Landers, Frary & Clark CD V-715 Model 1A case. Its electronics references and fit claims predate B.3. Recheck component clearance, insulation, cables, trimmer/switch access and closed-lid suspension travel before approving it with B.3. The donor's original R/h scale does not calibrate this counter.

[Drawing set](hardware/mechanical/rev2B/assembly-views.pdf) · [Fit-check models](hardware/mechanical/rev2B/fit-check-STLs.zip)

This device counts pulses. It does not provide a calibrated spectrum, keV cutoff or dose rate. Americium-241 and uranium-glass detection must be established with background/source measurements in a defined geometry; no guaranteed sensitivity follows from the ideal amplifier model.

## Development

Run `python tools/check_repo.py` for current consistency and host/model checks. KiCad checks additionally use `python tools/check_interface.py`, `/usr/bin/python3 tools/check_board_netlist.py` and `python tools/export_manufacturing.py`. See [tools](tools/README.md). Physical qualification cannot be completed by CI.
