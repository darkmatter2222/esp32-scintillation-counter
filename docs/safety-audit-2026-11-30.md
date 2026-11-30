# B.2 electrical misuse and fault audit — 30 November 2026

**Disposition: HOLD. Not approved for manufacture or owner power-up.**

Audited baseline: `2dc356c4cc29ba42dc5b3fc89ad88e8c65d49676`. Scope: analog and digital design sources, routed-net/interface records, BOM ratings, power and signal paths, user controls, firmware fault response, manufacturing instructions and enclosure assumptions. This is a desk engineering audit, not a physical safety certification or an exhaustive semiconductor failure analysis. Physical short-circuit, thermal, surge, ESD and optical tests have NOT been performed.

The preceding B.2 revision was too optimistic about protection. In particular, adding a small amplifier-supply filter resistor without coordinating its fault power with the upstream limiter introduced a credible overheating path. The prior startup simulation also cannot establish actual converter startup or a safe peak voltage. Passing ERC/DRC only checks specific design rules; it does not resolve these findings.

## Controls: answer to the owner's specific concern

Under healthy, correctly assembled 5 V operation, turning RV1 through its entire electrical range does not change SiPM high voltage. Its endpoints are constrained by R7/R15 and the buffered low-voltage baseline. RV1 adjusts detection threshold, approximately 29–868 mV above baseline nominally. A wiper open is pulled upward by R16/R29; it can stop useful detection. Endpoint shorts remain resistance-limited. These are circuit-topology findings, not measured performance guarantees.

SW1 changes amplifier gain from approximately 11 to 21. R22 remains connected independently of the switch; an open switch defaults to gain 11. Contact overlap also does not interrupt the fixed feedback path. Wrong sensitivity settings can count noise or suppress counts, but do not command higher detector bias. Forcing a mechanical stop, breaking a part, or slipping a metal screwdriver across exposed pads is outside that benign electrical-control case. Provide accessible insulated controls, end-stop labeling and a cover over live circuitry.

## Findings and required remedies

| ID | Scenario and evidence | Consequence / release requirement |
|---|---|---|
| F01 | AMP_VCC or C16/C17 shorts to ground. R28 is 10 ohms, 0603, 0.1 W; it reaches rated power at 100 mA. At a possible 200 mA it dissipates 0.4 W. The nominal 270 mA head limiter and 500 mA LDO do not guarantee protection of this resistor. Actual fault current may fold back or cycle and is unmeasured. | Credible resistor overheating. Redesign branch protection and resistor power/derating together; validate continuous fault and cycling temperatures inside enclosure. A larger resistor alone is not a complete protection design. |
| F02 | QUIET_3V3 short puts nominal 3.3 V across R14, 100 ohms/0.1 W: 0.1089 W before tolerances. R8 is the same rating; EVENT grounded with comparator high has a similar upper-bound concern, dependent on output voltage/drive. | No thermal design margin. Select properly derated parts/limiting and test both sustained faults. |
| F03 | USB enters the XIAO before carrier fuse/branch switches. The circuit has no whole-device input overvoltage disconnect. | Incorrect external 9/12 V supply or a noncompliant cable can damage the module and downstream parts. Specify ordinary compliant 5 V USB and redesign input protection upstream of all loads if wrong-supply survival is required. A compliant PD charger normally stays at 5 V absent negotiation. Do not connect directly to vehicle power. |
| F04 | OLED J2 is unkeyed. Reversal, offset insertion or a display with different pin order can reverse power or apply rails to I2C pins. OLED current limiting is not polarity/logic-overvoltage protection. | Display or MCU damage remains possible. Use a keyed adapter/harness and protected interface, verify exact display pinout, and fault-test the allowed connection mistakes. |
| F05 | EVENT and BIAS_ADC have series resistors but no dedicated fault-voltage isolation/clamp network. A 5 V miswire or LDO input-output failure can overdrive GPIO. R17 short can couple stored detector-bias energy to the ADC through the digital 1 kohm resistor; R18 open lifts the divider output. | MCU protection not established. Add input protection with verified voltage and injection-current limits, including MCU unpowered cases. Do not assume internal ESD diodes tolerate continuous injection. The HV transient is not a claim that the converter sustains 26 V into this fault load. |
| F06 | Independent OVP is useful but can be disabled by an open sense path/reference, Q1 open or a failed base-drive path. Such a fault alone need not cause overvoltage while normal regulation works; it is latent loss of protection. Firmware displays bias errors but cannot disconnect head power. | Define single-fault requirements, add a hardware disconnect/fault strategy, and test feedback-loss, protection-loss and restart behavior. The present architecture is not fully fail-safe. |
| F07 | Startup model assumed 0.18–1.1 W of transferred boost power. MAX5026 datasheet lists 120 mW maximum output capability; neither number establishes a guaranteed fault-power limit. The model omits actual converter startup/current-limit behavior. | Withdraw predicted startup time and 28.816 V BOOST / 28.543 V BIAS peaks as hardware assurances. Rebuild from supported parameters and measure actual startup, brownout, feedback loss and OVP response before release. |
| F08 | Bias corner analysis covered only 10–40 C, using sensor temperature characteristics. Outdoor/car use can exceed that range. Cold reduces breakdown voltage and increases overvoltage for a given bias. | Establish the real operating/storage envelope and tolerances; validate temperature compensation and OVP against the sensor's recommended 1–5 V overvoltage range. Exceeding a recommended range is not itself proof of immediate damage. |
| F09 | Boost shutdown stops switching, but VIN–L1–D2 remains a conductive path. C4+C12 store about 21.6 mJ at 28.9 V. With only R19's 470 kohm discharge, nominal time constant is about 24.3 s; other loads alter actual decay. C5 sits on the sensor side of R4. | Shutdown is not isolation or immediate zero voltage. Provide safe discharge/access design and measure decay. Verify output short, bright-light exposure, sensor short and local capacitor discharge stresses; R4 alone cannot prove transient sensor protection. |
| F10 | Exposed pads and HV test points, conductive vintage enclosure, movable detector assembly, cable strain, screw length and crystal pressure can create shorts or damage. No assembled mechanical abuse/thermal tests exist. | Insulated mounting/cover, captive hardware, strain relief and verified clearances required. Confirm no donor high-voltage circuitry is energized. Test full suspension travel, vibration, drop/strain and closed-case temperature. |

## Additional fault coverage

- **Head cable fully reversed:** D1 and the symmetric ground positions are intended to leave the head unpowered. This does not establish protection for arbitrary wire permutations, offset/loose contacts, ground-first/last contact timing or shorts between cable conductors. Validate each permitted assembly error on a protected fixture before connecting the SiPM.
- **Power short / capacitor short / solder bridge:** TPS2553 current limiting and thermal shutdown protect the switch within its specifications, not every downstream part. Thermal cycling can continue. The resettable fuse is neither an immediate trip nor a universal voltage protector. Review every power-rail short for local component power, trace/wire temperature and restart behavior.
- **Boost inductor/diode failure:** open paths can remove bias; shorted rectifier/inductor or switch failures can overload the input path. Actual limiter operation, inductor heating and diode stress require a fault fixture. Do not use the datasheet's 120 mW output capability as an upper bound on fault energy.
- **References and resistors:** feedback opens can raise commanded bias; reference shorts can lower it. Independent OVP reduces some risks but has its own latent failures. Divider, return-ground and monitor faults must be considered separately. An ADC reading inside limits is not proof the sensor is correctly biased.
- **Capacitors:** nominal voltage ratings alone do not prove pulse/ripple/temperature suitability. Verify ceramic effective capacitance under DC bias, electrolytic polarity, ripple and safe fault behavior. Reversing an electrolytic during assembly remains a damage risk.
- **Firmware:** bias error indication suppresses misleading counts but does not remove electrical power. Watchdog/reset, hung firmware and disconnected monitoring must leave the hardware safe without software intervention. Count/threshold checks cannot validate electrical safety.
- **USB back-power and hot plugging:** simultaneous external supply injection, powered signal into unpowered MCU/head, electrostatic discharge and cable transients remain unqualified. Do not infer system ESD immunity from individual IC handling ratings.
- **Power bank:** automatic shutdown can interrupt measurements; repeated reboot/inrush/brownout must be tested. It is primarily a reliability concern, not proof of fire risk.
- **Light and optical assembly:** light leaks can cause excess sensor current/noise; a sealed, opaque enclosure is required for intended operation. Validate controlled accidental exposure and current limiting without risking the purchased crystal/sensor. No optical sensitivity or low-energy cutoff is certified by this audit.

## Required acceptance evidence before release

1. Correct the schematic, BOM and routed PCB for F01–F06 and the chosen environmental/mechanical requirements; independently review component absolute limits, normal derating and protection coordination. Repeat ERC/DRC/netlist, interface and manufacturing consistency checks.
2. Use instrumented prototypes without the costly detector initially. Capture all power rails and input current for startup, unplug/replug, slow/bouncing supply, brownout and feedback/OVP faults. Measure rail discharge and unpowered-pin voltages.
3. Apply sustained output/branch shorts, allowed connector mistakes, trimmer endpoints and switch transitions on a current-limited fault fixture. Measure component and enclosure temperatures until steady state or defined protective shutdown; current limiting must not mask the intended production supply's fault behavior.
4. Test hot/cold corners, maximum intended input supply, tolerance extremes and restart cycling. Record test conditions, waveforms, temperatures, limits, failures and remediation; do not replace this with a generic PASS label.
5. Verify final mechanical clearances and optical performance, then issue a matched manufacturing package explicitly identifying the qualified revision. No unsupported guarantee of survival under arbitrary misuse is appropriate.

## Evidence and limitations

Existing ERC/DRC, pad-net comparison and firmware checks remain useful records of connectivity/software consistency. They do not override this HOLD. The small-signal model does not establish measured noise rejection, low-energy detection or fault safety. The transient model is retained for traceability as an abstract calculation only. Old package manifests describe historical artifacts; removed ordering archives are intentionally unavailable. Historical revisions and individually retained Gerbers are not approved alternatives.

Primary references checked:

- [Analog Devices MAX5025–MAX5028 datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX5025-MAX5028.pdf): topology, operating limits, shutdown and output capability.
- [TI TLV755P datasheet](https://www.ti.com/lit/ds/symlink/tlv755p.pdf): LDO ratings and foldback behavior.
- [TI TPS2553 datasheet](https://www.ti.com/lit/ds/symlink/tps2553.pdf): current limiting and thermal behavior.
- [TI TLV3201 datasheet](https://www.ti.com/lit/ds/symlink/tlv3201.pdf): comparator electrical limits.
- [TI OPA320/OPA2320 datasheet](https://www.ti.com/lit/ds/symlink/opa320.pdf): amplifier limits.
- [TI TLV3012B datasheet](https://www.ti.com/lit/ds/symlink/tlv3012b.pdf): OVP comparator behavior.
- [onsemi MicroC series datasheet](https://www.onsemi.com/pdf/datasheet/microc-series-d.pdf): sensor breakdown, recommended overvoltage and current limits.
- [Espressif ESP32-S3 datasheet](https://documentation.espressif.com/esp32-s3_datasheet_en.pdf): MCU electrical limits.

Resistor calculations use the fitted standard RC0603 0.1 W parts; substitution of a different power-rated series requires BOM and layout/thermal review. Calculations establish inadequate margin or a plausible overload, not measured smoke, fire or component temperature. No deliberate fault test has been performed on physical hardware.
