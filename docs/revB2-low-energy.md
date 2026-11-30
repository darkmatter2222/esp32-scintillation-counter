> Historical B.2 record. Editable electronics now represent B.3; this page does not validate current sources.

**SAFETY HOLD — 30 November 2026. Do not order, assemble or power B.2 from these files. The misuse audit found unresolved protection gaps. Previous readiness statements and numerical transient safety claims are superseded. See [complete audit](safety-audit-2026-11-30.md).**

# Rev B.2: adjustable low-energy counter

**Fabrication status: engineering first article, not hardware-qualified.** The matched B.2 ordering archive was withdrawn; see [current manufacturing status](../manufacturing/pcbway/README.md). Earlier B.1/B archives do not contain this amplifier. Mechanical Rev 2B still names the suspended housing; it is a different revision sequence.

This revision addresses low pulse sensitivity, inadequate adjustment range, comparator retriggering risk, narrow protection margin and startup power headroom. No physical board or optical measurement has been performed. A clean CAD check is not a promise of 20 keV sensitivity, source identification or a specified maximum count rate.

## Circuit changes

| Function | B.2 implementation | Basis / limitation |
|---|---|---|
| Sensor load | Retain R5 = 100 ohms and R6 = 470 ohms with existing clamps | Avoid the longer sensor pulse caused by increasing R5 tenfold |
| Preamplifier | U10 OPA2320AIDR; one channel amplifies, the other buffers the baseline | Manufacturer specifies RRIO, 20 MHz typical GBW, 1.45 mA typical per channel; actual noise/stability must be measured |
| Input coupling | C13 = 1 nF C0G, R20 = 10 kohms to buffered baseline | Approximately 10.5 us high-pass time constant including R6; blocks dark-current DC, introduces undershoot at high rates |
| Baseline | R26/R27 = 15k/1k from filtered amplifier supply, C15 = 1 uF, U10B buffer | About 0.204 V; buffer output has no directly connected large bypass capacitor |
| Gain | R21/R22 = 10k/1k; SW1 adds R23 = 1k in parallel | Nominal low-frequency gains 11 and 21; finite bandwidth reduces peak pulse gain |
| Gain switch | Gold-contact JS102011SABN, same land pattern as JS102011SAQN | Pins 1–2 = 11x; pins 2–3 = 21x. Switch with power off; no automatic firmware readback |
| Shaping | C14 = 10 pF C0G across R21 | Rolls the excess closed-loop gain down above about 1.59 MHz; not a complete spectroscopy shaping chain |
| Sensitivity trim | RV1 = Bourns 3224W-1-103E, 10k, nominal 12 turns; R7 = 27k, R15 = 330 ohms to baseline | Calculated nominal span about 0.233–1.072 V absolute, or 29–868 mV above baseline. Pot tolerance/loading change endpoints |
| Wiper protection | Existing R16 = 100k to upper end plus R29 = 1M to quiet supply | Open wiper tends toward a high threshold; it does not intentionally flood the counter |
| Hysteresis | R24 = 1k from amplifier output to comparator IN+; R25 = 470k from comparator OUT back to IN+ | About 7 mV external hysteresis, plus comparator internal hysteresis. No long firmware dead time |
| Amplifier supply | R28 = 10 ohms, C16 = 100 nF, C17 = 4.7 uF | Separate filtered branch from A3V3; comparator retains its existing RC supply |
| Overvoltage margin | R9 = 57.6k 0.1%, C18 = 100 pF on OVP_SENSE | Normal/trip calculated separation rises from 0.160 to 0.326 V. Added filter delay included conservatively in behavioral test |
| Startup headroom | Digital R3 = 100k, F1 = 1206L050YR 500 mA hold PTC | Head limiter nominal approximately 270 mA; OLED branch stays approximately 130 mA. Measured startup still required |

The five-wire PH-5 interface is unchanged: GND, protected +5 V, EVENT, BIAS_MON, GND. Both boards retain their original outlines and mounting holes. New controls are on the component side of the analog head. Verify screwdriver/switch access and hood clearance in the assembled suspension before installation; no new enclosure access hole is assumed light-tight.

## What sensitivity is established?

**Only a small-signal calculation.** The model assumes a 3.4 nF sensor, 230 ns NaI(Tl) light decay, 3-million SiPM gain and an ideal single-pole 20 MHz amplifier. At minimum nominal threshold it predicts about 55 detected avalanches at 11x or 32 at 21x, compared with about 320 for the earlier unamplified 20 mV trigger. This is not a 6x or 10x improvement in radiation detection efficiency: it is a reduction in ideal electrical trigger charge. Photon collection, temperature, dark-count coincidences, correlated avalanches, actual gain, crystal nonproportionality and source attenuation can dominate.

A provisional optical target is repeatable detection of the Am-241 59.5 keV gamma emission, with a desired lower threshold around 20–30 keV if noise permits. There is no ADC pulse-height acquisition here, so the display cannot show a calibrated keV threshold or an energy spectrum. Uranium glass response also depends on beta exclusion by the crystal can and metal donor housing. Test bare head and finished enclosure with identical source geometry.

## Initial electrical adjustment

A multimeter is enough to set voltages, but **an oscilloscope and pulse source are needed to qualify this first article**. Never tune solely for the largest displayed count rate.

1. Inspect sensor orientation, solder bridges, capacitor polarity, harness continuity and OLED GND/VCC/SCL/SDA order with power disconnected. Do not wash the SiPM optical window. Do not fit the crystal until initial power and bias checks pass.
2. Set SW1 to pins 1–2 (11x), verified by continuity with power off. Use a current-limited 5 V bench source for first power-up. Record actual input current, HEAD_5V, VIN_PROT and startup waveforms. A normal USB power bank is not a qualification instrument.
3. Confirm TP6 near 3.3 V and TP9 near 3.27 V. Confirm TP8 baseline about 0.20 V and TP7 resting near TP8. A saturated or oscillating TP7 is a failure, even if the screen counts.
4. Verify nominal TP1 bias near 26.6 V at 25 C and record temperature. The modeled normal 10–40 C span is 25.882–27.287 V. Verify ripple/transients and the independent shutdown with a dummy load before exposing the sensor to an induced fault. Maximum prototype acceptance: BOOST below 28.9 V and sensor bias below 28.65 V over the qualified temperature range; these are engineering limits, not measured results.
5. Measure TP3 relative to TP8. Initially adjust RV1 for **+0.20 V above baseline** (about 0.40 V absolute). Confirm direction with the meter; lower threshold means greater sensitivity. Do not infer voltage from turn count.
6. With a short ground spring on the scope, inspect TP2 RAW, TP7 AMPLIFIED and TP4 EVENT. Probe loading matters, especially on RAW. Do not attach an unattenuated pulse-generator output directly to the SiPM anode; use a reviewed charge-injection fixture or test with the sensor isolated.
7. Verify one positive test pulse produces exactly one EVENT rising edge. Sweep amplitude across the threshold and check both gain settings. Include pulses just above threshold, large pulses, power cycling and switch-change recovery. Check for oscillation, ringing, saturation recovery and missed pulses.
8. Install the crystal and seal the head. Wait at least 30 seconds after warm-up/adjustment before evaluating stable behavior; allow more time if temperature is still changing. Lower threshold incrementally while comparing source-absent and source-present behavior. Back away from the sharp noise-count rise. Repeat in 21x only after the 11x setting is understood.
9. After every adjustment, discard the current rolling minute and wait **at least 65 seconds** before using CPM/log windows. Record gain, TP3, TP8, bias, temperature, source distance, orientation and housing state. The firmware cannot read the physical trimmer or switch.

## Acceptance measurements still required

| Test | Record / pass basis |
|---|---|
| Cold start and restart | USB/bench sources, intended power bank, cable voltage drop, minimum/maximum temperature; no current-limit cycling or unexpected OVP trips |
| Independent OVP | Dummy load, safely injected feedback faults, oscilloscope peak BOOST/BIAS and recovery; no sensor attached for destructive fault exploration |
| Amplifier noise/stability | TP7 baseline and noise in both gains, full trim sweep, idle and OLED refresh; no sustained oscillation |
| Single-event integrity | One physical/input pulse gives one EVENT edge; verify near-threshold and high-amplitude cases |
| Optical response | Matched source-absent/present runs, repeated and reversed in order; report excess and uncertainty, not just total CPS |
| Light leakage | Bright external light on/off and OLED activity with otherwise fixed conditions; no reproducible count change |
| Housing attenuation | Same distance/orientation with bare sealed head and installed donor case; include Am-241 and uranium glass samples |
| Rate capability | Calibrated input pulse-rate/amplitude sweep through 1k, 10k, 50k, 100k pulses/s as feasible; quantify losses, pileup, baseline shift and saturation. These are test points, not rated capabilities |
| Mechanical disturbance | Tap/move/cable flex with fixed source geometry; no burst attributable to loose optical coupling or light leakage |
| Power bank | Run the exact bank longer than its low-load timeout; test battery charge state and restart behavior |

A source comparison is significant only if it is reproducible above background with fixed settings. A large count increase caused by lowering RV1 is not evidence of better radiation detection.

## Firmware and comparison tool

The existing ESP32-S3 firmware and packaged binary remain electrically compatible: rising EVENT edges still feed hardware PCNT on GPIO2 and the bias monitor scaling is unchanged. No new firmware dead-time filter, keV display or software gain setting is introduced. Existing binaries are preserved with their original source hashes; host count/bias tests are rerun. The local clean rebuild could not finish dependency installation: initial registry delays were followed by temporary-storage exhaustion during toolchain extraction. No fresh local firmware build is claimed; the GitHub workflow also builds the unchanged source.

Capture USB serial output after settling in two separate files, with no hardware-setting change between them. Run:

```sh
python tools/compare_source.py background.log source.log
```

This reads the last healthy complete rolling minute in each capture, uses the firmware's measured window duration and prints net CPS and approximate Poisson standard error. It does not add overlapping windows as though they were independent. Low-count significance requires a suitable exact statistical analysis and longer independent acquisitions.

## Cost and procurement

BOM prices are provisional material allowances, not live supplier quotes. Added amplifier/control components are a net $8.22 per head ($57.94 analog material allowance versus $49.72 previously) before assembly, shipping and supplier minimums. Ask PCBWay to confirm OPA2320AIDR, 3224W-1-103E, gold-contact JS102011SABN and the existing SiPM/MAX5026/LM4040 availability. Do not accept substitute amplifier or switch footprints without a pinout/package review. The switch footprint name ends in SAQN because the Q/B contact variants share the mechanical drawing; the BOM intentionally orders SABN gold contacts.

## Primary references

- [TI OPA320/OPA2320 datasheet](https://www.ti.com/lit/ds/symlink/opa320.pdf): SOIC-8 pinout, noise, supply range, gain bandwidth and layout.
- [TI TLV3201 datasheet](https://www.ti.com/lit/ds/symlink/tlv3201.pdf): comparator pinout, offset and external hysteresis.
- [onsemi SiPM bias/readout](https://www.onsemi.com/pub/Collateral/AND9782-D.PDF) and [C-series datasheet](https://www.onsemi.com/pdf/datasheet/microc-series-d.pdf).
- [Bourns 3224](https://www.bourns.com/docs/product-datasheets/3224.pdf): multiturn control and 3224W land pattern.
- [C&K JS series](https://www.ckswitches.com/media/1422/js.pdf): JS102011SA switch geometry and contact options.
- [TI TPS2553](https://www.ti.com/lit/ds/symlink/tps2553.pdf): current-limit programming, startup and capacitance.

See [verification results](../verification/revB2/README.md). These references inform the design; they do not constitute qualification of this assembled board.
