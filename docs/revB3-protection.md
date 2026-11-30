# B.3 protection changes and feedback disposition

**Historical engineering assessment, superseded for ordering by the [B.3 R1 prototype release](audit-2026-11-30-release.md).** No physical B.3 board has been powered or fault-tested. The qualification work below is optional characterization for this prototype, not a mandatory prerequisite to fabrication.

B.3 replaces the editable B.2 electronics. Its changes are real schematic, routed-PCB, BOM and firmware changes, not just proposed substitutions. Existing board dimensions and PH-5 assignments are retained. Unchanged mechanical files remain a prior concept, not a new clearance certification.

## Implemented changes

| Feedback | B.3 implementation | Evidence / qualification boundary |
|---|---|---|
| R28 may overheat | 100 ohm, 1206, 0.25 W RC1206FR-07100RL; rerouted to the larger footprint | 3.333 V / -1% resistance fault calculation is approximately 0.112 W. Closed-case temperature and abnormal supply behavior unmeasured. |
| R14 has no short margin | 220 ohm RC0603FR-07220RL | Same bound approximately 0.051 W versus 0.1 W. |
| R8 has no output-short margin | 470 ohm RC0603FR-07470RL | Same bound approximately 0.024 W versus 0.1 W; output drive can reduce actual dissipation. |
| Protect MCU inputs | EVENT has 2.7 kohm / 1 W series resistance; BIAS_MON has 10 kohm / 0.25 W. Both have BAT54S clamps. Upper clamps terminate at a dedicated 3.0 V LM4040 sink, not at the MCU supply. TMUX1511 isolates the two signals when its supply is absent. | Added current-sink capacity and powered-off isolation address omissions in a simple diode-to-3V3 proposal. Positive DC fault calculations are bounded to +30 V with healthy protection. Negative faults, fast transients, power sequencing, tolerances and actual clamp voltage still need qualification; not an all-fault guarantee. |
| Bias scale change | R5=10k, R6=100k, new B.3 firmware scale **13.10** | The suggested 11.21 assumes R6 remains 1M. B.3 uses 100k to bound powered-off leakage voltage, so 11.21 is not correct here. |
| C17 part identity uncertain | GRM188C71C475KE21D, 4.7 uF, 16 V, X7S, same 0603 footprint | Manufacturer-authored datasheet available. This is a deliberate dielectric/MPN change from the previous R71 listing, not an assertion they are identical. Confirm effective capacitance and supply availability. |
| Stale ordering links | Replaced current landing pages and introduced explicit review/hold status | Old firmware and old order archives are not B.3-compatible release files. |

The 100-ohm amplifier filter lowers its nominal supply to approximately 3.0 V and the buffered baseline to about 0.187 V. That is within the amplifier's supply range under the stated DC load assumptions, but saturation, recovery, rail modulation and detection efficiency remain bench measurements. The small-signal model uses revised nominal rails and remains an idealized model.

## Input protection and scaling

Digital J1 retains: 1 GND, 2 HEAD_5V, 3 EVENT, 4 BIAS_MON, 5 GND. Neither the gain switch nor threshold trimmer changes the SiPM high-voltage feedback setting.

| Signal | Entry resistor | Clamped node | Isolator pins | MCU node / pulldown |
|---|---|---|---|---|
| EVENT | R1 2.7k, 2512, 1 W | EVENT_CLAMP, D1 | U5 2 -> 3, enable 1 | GPIO2, R2 100k |
| BIAS_MON | R5 10k, 1206 | BIAS_CLAMP, D2 | U5 5 -> 6, enable 4 | BIAS_ADC, R6 100k |

D1/D2 BAT54S: pin 1 GND, pin 2 CLAMP_3V0, pin 3 signal. U4 LM4040AIM3-3.0: pin 1 cathode at CLAMP_3V0, pin 2 anode at GND, pin 3 unused. R9 feeds the reference from D3V3; C7 bypasses it. U5 has its own C8 bypass; unused channels are grounded and disabled.

For head divider Rt=100k and Rb=10k, series Rs=10k and ADC pulldown Rp=100k:

`Vbias/Vadc = 1 + Rs/Rp + Rt/Rb + Rt/Rp + Rt*Rs/(Rb*Rp) = 13.10`.

A 4.5-ohm switch resistance adds 0.000495 to that factor. Resistor tolerance, diode/switch leakage and ADC calibration error are larger effects and require measurement. At 26.7 V bias expect roughly 2.04 V ADC, not B.2's 2.40 V. B.3 firmware is intentionally not interchangeable with the older divider layout.

The EVENT resistor is deliberately lower than the ADC resistor to preserve short pulses. Its larger 1 W package retains fault-power margin: the conservative +30 V / -1% resistance bound is about 0.337 W. With an assumed 50 pF path capacitance and 3.0 V high, the estimated crossing time to the 2.599 V MCU high threshold (0.75 × a 3.465 V supply) is about 0.31 microseconds. This is not a measured capacitance or guaranteed minimum pulse width; it is why a blanket “less than 10 ns” claim is not used for the complete revised signal path.

A dedicated reference can sink fault current; an ordinary LDO output must not be assumed to do so. At +30 V on both signal inputs, calculated sink current remains below the reference's 15 mA operating maximum. This calculation does not establish transient overshoot or minimum/maximum diode voltage across temperature. The TMUX powered-off leakage specification and 100k pulldowns give a 0.20 V DC bound under the specified 2 uA leakage assumption; actual rail collapse and C6 discharge must be scoped.

## What the feedback does not establish

- The estimated 30–60 keV cutoff is **not measured or certified**. A detected-avalanche threshold cannot be converted to keV without optical collection, light yield, PDE, noise and geometry evidence. Americium's 59.5 keV line is a useful test target, not a promised result. Uranium glass also has a geometry/window-dependent radiation mix.
- Added hysteresis reduces susceptibility to multiple triggering but does not prove one count per scintillation pulse. Ringing and pulse recovery must be measured at both gains.
- A nominal 270 mA input limiter does not prove clean boost startup or fault coordination. The former 0.18–1.1 W averaged-power startup model was withdrawn and is not used as validation.
- Approximately 29 V and 22 mJ on the bias capacitors were flagged as component-stress/discharge concerns, not as a claim of mains-like shock danger. This audit makes no SELV certification claim. Shutdown is not output isolation.
- Temperature compensation was calculated over 10–40 C. That is the proposed initial operating envelope, not proof of hot-car/freezing performance.

## Remaining gates — not silently marked resolved

| Gate | Status / required evidence |
|---|---|
| Thermal fault qualification | New resistor calculations pass stated bounds; sustained short and restart temperatures NOT MEASURED. |
| Clamp voltage and sequencing | Added hardware; positive/negative fault transients, tolerance, leakage, brownout and powered-off tests NOT PERFORMED. Keep MCU disconnected on a protection test fixture until node limits are verified. |
| OLED wrong insertion | J2 remains the requested direct four-pin socket, **not keyed**. It must be GND, VCC, SCL, SDA and SSD1306-compatible. Current limiting does not make reversal safe. A keyed adapter/connector plus verified mechanical fit is still required to close the original misuse-proof goal. |
| Wrong external supply | Use only ordinary compliant 5 V USB. No upstream overvoltage disconnect ahead of the XIAO has been added. Raw vehicle power or a forced-voltage cable is not supported. This remains open if wrong-supply survival is required. |
| OVP and fault containment | Independent OVP retained. Latching/full single-fault coverage was not implemented. It requires explicit redesign/test if the original all-fault goal is retained. Firmware cannot disconnect head power. |
| Startup and bias corners | DC corner model updated for new monitor loading. Real startup/brownout/feedback-loss/OVP waveform tests outstanding. |
| Enclosure and controls | B.3 preserves outlines but adds digital parts. Clearance, insulation, tool access, cable strain and suspension travel must be checked against the actual enclosure. |
| Parts and assembly | Manufacturer must confirm availability, exact sensor land pattern/orientation, polarity and no optical-window contamination. No live stock guarantee. |
| Firmware and sensitivity | Native tests and build evidence are recorded separately. Physical ADC calibration, display, counting, pulse fidelity, source/background separation and noise tests outstanding. |

These measurements remain outstanding. The owner-authorized B.3 R1 prototype release supersedes the earlier ordering hold without labeling any unperformed test PASS. See the current order guide; this historical assessment is not the assembly contract.

## Bring-up record to complete before changing status

An electronics technician should first use a protected dummy load without the costly sensor/crystal. Record input voltage/current, TP6 A3V3 (nominal 3.3 V), TP9 AMP_VCC (about 3.0 V), TP8 baseline (about 0.187 V), threshold relative to baseline, BOOST/BIAS waveform and clamp-rail voltage. Bias nominal is about 26.6–26.8 V; limits must be confirmed against the tested sensor and temperature. Start threshold near TP8 + 0.20 V, then characterize both gains with known injected pulses and only subsequently with the optical assembly.

For fault tests record supply capability, fault location/duration, voltage waveforms, current, component/enclosure temperatures, recovery and acceptance limits. Verify one-pulse/one-count, no oscillation, full trimmer travel and all switch states. Require actual results before replacing NOT PERFORMED with PASS. Do not rely on firmware bias-error suppression as power protection.

## Primary references

- [OPA2320](https://www.ti.com/lit/ds/symlink/opa320.pdf): supply range and per-amplifier quiescent current.
- [BAT54S](https://assets.nexperia.com/documents/data-sheet/BAT54S.pdf): pinout, forward voltage and leakage conditions.
- [LM4040-N](https://www.ti.com/lit/ds/symlink/lm4040-n.pdf): pinout and shunt operating-current limits.
- [TMUX1511](https://www.ti.com/lit/ds/symlink/tmux1511.pdf): pinout, on resistance and powered-off protection.
- [Yageo RC1206FR-07100RL](https://yageogroup.com/component-documentation/download/specsheet/RC1206FR-07100RL): exact resistor specification.
- [Murata GRM188C71C475KE21 manufacturer datasheet](https://www.mouser.com/datasheet/2/281/1/GRM188C71C475KE21_01A-1985653.pdf): C17 replacement specification.
- [MAX5026](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX5025-MAX5028.pdf): converter limits and topology; no validated transient model is claimed.

- [Vishay CRCW datasheet](https://www.vishay.com/docs/20035/dcrcwe3.pdf): 2512 resistor ratings and derating.
