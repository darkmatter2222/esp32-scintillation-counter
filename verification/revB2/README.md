> Historical B.2 record. Editable electronics now represent B.3; this page does not validate current sources.

**SAFETY HOLD — 30 November 2026. Do not order, assemble or power B.2 from these files. The misuse audit found unresolved protection gaps. Previous readiness statements and numerical transient safety claims are superseded. See [complete audit](../../docs/safety-audit-2026-11-30.md).**

# B.2 verification record — 30 November 2026

**Engineering first article. All physical tests are NOT PERFORMED.**

| Check | Executed result |
|---|---|
| KiCad 9.0.2 analog and digital ERC | Zero errors/warnings |
| KiCad DRC with schematic parity | Zero violations, unconnected pads and footprint errors on both boards |
| Schematic-to-pad net comparison | Every fitted numbered pad compared; see netlist-check.txt |
| Interface | PH-5, OLED, XIAO and trigger pin mapping checked |
| Bias corners | 1,984 cases over 10–40 C; normal/trip gap 0.326 V; trip envelope 27.858–28.787 V |
| Behavioral startup/fault model | 48 cases, average boost power 0.18–1.1 W, 30 us shutdown allowance including OVP filtering; peak BOOST 28.816 V, BIAS 28.543 V |
| Small-signal front end | Ideal single-pole stability, threshold reset margin, single-event trigger count; nominal minimum trigger approximately 55/32 detected avalanches in 11x/21x modes |
| Firmware | Existing source and binaries retained, original source/file manifest validated; host count and bias tests rerun |
| Log comparison tool | Rejects incomplete/faulted captures; verifies unequal source/background rate comparison |
| Manufacturing | Source hashes, 67 analog and 20 digital BOM/CPL rows, real Gerber/drill/PDF files and nested ZIP consistency checked |

See individual reports and scripts in this directory. The amplifier calculation uses numpy/scipy and explicitly excludes optical collection, dark-count statistics, correlated noise, nonlinear recovery, extra amplifier poles and board parasitics. It does not establish a keV threshold. The boost model is averaged-power behavioral code, not the MAX5026 manufacturer's transistor model. Dynamic simulation is not evidence of physical startup.

Existing firmware is compatible with the unchanged electrical interface. Local PlatformIO clean-build dependency installation encountered registry delays and then temporary-storage exhaustion during extraction; no rebuilt binary is claimed. The repository CI builds the same source separately. Source/binary hashes and native host tests are the local evidence.

The physical acceptance matrix and tuning process are in [B.2 low-energy guide](../../docs/revB2-low-energy.md). Record gain, threshold above baseline, bias, temperature, source geometry and enclosure state with every optical result.
