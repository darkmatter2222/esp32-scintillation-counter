# Rev B: audit closure and first-article readiness

**Status: routed engineering prototype; not physically qualified or production released.** The PCBWay package contains real fabrication outputs, not placement-only placeholders. A competent assembly/test provider must perform the first-power tests below before the SiPM is exposed to unverified bias. CAD checks cannot establish that a scintillation detector is quiet, efficient, or safe under every fault.

## What changed

| Audit finding | Implemented in Rev B | Remaining evidence |
|---|---|---|
| Unrouted boards | Analog 80 × 60 mm and digital 60 × 60 mm, four copper layers; critical pulse and switch nets laid out first; ground planes on both inner layers and bottom pours | Fabricator DFM and first article |
| Passive-only ERC | Verified active pins now typed; explicit power-source flags only where appropriate | Independent schematic review remains useful |
| Wrong SiPM land pattern | Four small asymmetric lands from onsemi case 512AG p2; no center paddle/paste; pin 4 soldered, electrically floating | PCBWay stencil/reflow review, microscope inspection |
| Excess bias after NTC fault | Independent TLV3012B reference/comparator and NPN pull-down on MAX5026 shutdown | Scope startup and induced faults; comparator shutdown is not a latch or redundant safety system |
| Weak bias filtering | 1 kΩ / 1 µF filter; 1 W resistor; 470 kΩ boost bleeder | DC-bias capacitance derating, ripple and high-rate droop |
| Shared noisy comparator supply | Separate 100 Ω / 10 µF quiet branch and local 100 nF | Ripple/noise measured with display operating |
| Clamp capacitance | BAS70H low-capacitance diodes replace power Schottkys on signal input | Pulse shape and clamp behavior |
| Threshold can reach zero / wiper opens | 330 Ω lower stop; 100 kΩ wiper-to-top failsafe | Threshold tuning with actual sealed optical head |
| Cable / OLED shorts | TPS2553 current limiting for both branches; 210 kΩ setting; original detector PTC retained | Short/recovery, temperature and inrush tests |
| Missing head looks like zero counts | PH-5 pin 4 carries divided bias; calibrated ADC check; screen shows BIAS ERROR and invalidates counts on fault | Actual ADC accuracy; **does not detect broken EVENT wire or dead SiPM with valid bias** |
| OLED fit | Populated female 1 × 4 socket, mounting holes, guide/spacers/lid, nominal vendor dimensions | Actual owner module measurements and 3.3 V test |
| Labels | Reference at each device; opposite-side value/function legend; diode A/K, SiPM pins, connector signals, testpoint names, attribution and repository URL | Assembly drawing orientation and real print legibility |
| Manufacturing package | Gerbers, separate plated/nonplated drills, BOM/CPL, schematics, front/back assembly PDFs, source hashes and acceptance instructions | Quote, sourcing, DFM, process agreement and physical tests |

## Electrical calculations — not measurements

The MAX5026 nominal feedback calculation remains 1.25 × [1 + 205k / (8.66k + (1.62k || 10k))] = **26.737 V at the boost node** for a nominal 10 kΩ NTC. The added monitor draws current through the 1 kΩ bias filter; expected unloaded sensor bias is approximately **26.50 V**, before regulator tolerances and SiPM current. A 100 µA additional average sensor current reduces bias by about 0.10 V. Count-rate capability therefore requires a loaded test; no maximum scintillation rate is claimed.

Nominal filter corner is 1/(2π × 1k × 1µF) = **159 Hz** before ceramic DC-bias derating. This is a component calculation, not a measured noise floor. The quiet comparator branch nominal corner is also 159 Hz. Comparator supply is slightly below the main 3.3 V rail because of its series resistor.

The OVP threshold is nominally 1.242 × (1 + 215k/10k) = **27.945 V** at BOOST. Using the B-variant reference range 1.223–1.260 V, ±9 mV input offset and 0.1% divider resistors gives an approximate static threshold envelope **27.26–28.61 V**. Hysteresis, dynamic overshoot, common-mode effects and startup must be measured; this arithmetic is not a guaranteed transient ceiling. Use **TLV3012B**, not the older non-B device. Shutdown leaves the inductor/diode path from the 3.3 V rail, so “off” does not mean zero volts. The circuit can cycle under persistent fault; it does not latch off.

Initial qualification target: **10–40 °C**, dry indoor use. The onsemi minimum breakdown voltage decreases at low temperature; do not extend the temperature range without recalculating and testing the overvoltage margin. This is not automotive-qualified hardware.

TPS2553 with 210 kΩ has a datasheet DC-limit range of **110–150 mA** under its stated test conditions (130 mA typical); include the external resistor tolerance in acceptance. It is an active current limiter with thermal protection, not an ideal zero-current fuse. The 100 mA-hold PTC can trip at sustained elevated load and must also be checked at temperature. Approximate R4 worst-case continuous dissipation at a 28.61 V hard short is 0.819 W; the 1 W part needs thermal validation and derating in the enclosure.

ADC conversion includes the 100 kΩ/10 kΩ head divider, 1 kΩ series resistor and 1 MΩ digital pulldown: nominal **BIAS = ADC × 11.11**. Firmware's 25.0–28.6 V validity band is a diagnostic gate, not hardware protection. ADC faults or absent factory calibration produce an error rather than an assumed voltage. After a fault, the rolling minute is restarted.

## Physical tests still required

These are **unperformed acceptance tests**, not claimed passes. Record board serial, firmware hash, instrument, ambient temperature, stimulus and measured results in `verification/revB/physical-results.csv`.

1. **Before purchase / assembly:** compare the real OLED pin order, 27.5 × 27.8 mm outline, 23.5 × 23.8 mm holes and seated height with the fit model; test on a current-limited 3.3 V source. Confirm SSD1306 operation and address 0x3C/0x3D. Obtain the crystal can's external drawing and allowable rim load. PCBWay must confirm the exact SiPM, XIAO and socket sourcing and soldering method; no unreviewed substitutes.
2. **Unpowered inspection:** microscope/AOI for solder bridges, diode/transistor orientation, XIAO castellations, SiPM pad alignment and clean optical surface. Verify no paste/copper exposure under the SiPM center paddle. Check all PH-5 cable pins end-to-end, adjacent isolation, keyed mating and retention. Verify rail-to-ground resistance after capacitors settle; investigate any near-short. Check OLED polarity against its own printed labels.
3. **Bias without risking the sensor:** first article supplied to the test provider with **R4 temporarily omitted**. Power from a current-limited 5 V bench supply through USB; measure 3.3 V and BOOST at R4's boost-side pad. Scope at least 100 startup, unplug/replug and brownout cycles at 4.75, 5.00 and 5.25 V input and at 10, 25 and 40 °C. Record peak voltage, settling and current. Temporarily short/open TH1, and test divider faults through an appropriate fixture. Verify OVP shutdown and recovery. **Do not fit R4 if BOOST reaches 28.7 V or exhibits uncontrolled overshoot; revise the circuit first.** This is a conservative project acceptance target, not a component absolute rating.
4. **Complete the head:** after converter tests pass, the factory fits R4 so the owner receives a fully populated board. Check TP1 bias, TP6 3.3 V, quiet supply at C6, and threshold TP3. Initially set RV1 to approximately 20 mV with a meter; final threshold requires the assembled optical head. Compare ADC-reported bias with a calibrated meter; target agreement within 0.2 V across the qualification range, otherwise revise calibration/limits. Unplugging the head must show BIAS ERROR.
5. **Protection and heat:** short the head supply and OLED supply separately using a controlled fixture. Record limiting current and recovery, including PTC action, cable current and regulator/switch temperature. Target no damaged parts, no MCU resets during an OLED branch fault, and stable recovery after removal. Check R4 and regulator temperatures during loaded operation and fault. Do not assume the nominal 1 W rating proves safe enclosure temperature.
6. **Real USB sources:** test compliant 5 V USB-A-to-C and USB-C-to-C supplies, both plug orientations, at least two cables and repeated startup. Target reliable standalone boot without a USB host and no brownout. The XIAO's existing port is the only port. Carrier protection is downstream of the module: it does **not** protect XIAO against an out-of-spec charger applying excessive USB voltage.
7. **Digital counting:** inject 0–3.3 V pulses at the isolated EVENT input with the analog output disconnected. Sweep rate and pulse width; compare with a calibrated generator/counter. Include zero, 1 Hz, 1 kHz, 10 kHz, 100 kHz and higher only while agreement holds; test 0.1, 0.5, 1 and 10 µs widths. Target <0.1% error over a 60-second window where enough counts exist. Verify PCNT rollover, 24-hour operation, display disconnect/reconnect and USB logging. Publish the measured reliable envelope, not the largest generator setting attempted.
8. **Analog/optical counting and noise:** test the sealed real crystal in a light-tight enclosure. Observe RAW, SENSE, EVENT and bias using short probe grounds. Compare display on/off and maximum display update activity, different chargers, and bright external illumination. Establish a threshold above electronic noise while retaining useful weak pulses. Characterize ringing/multiple counts, dark count rate, pileup/dead time and bias droop as intensity changes. Repeat with known test geometry and reference detector; digital pulse tests alone do not validate gamma efficiency. No dose-rate conversion or safety-alarm function is implemented.
9. **Mechanical and longevity:** print dummies first; verify USB plug access, cable bend radius, OLED support, screw clearances, light gasket and crystal rim support. Measure optical gap so tightening the hood never presses glass or SiPM. Test light leaks, repeated assembly, gentle vibration and enclosure temperature. Run 24 hours at each intended operating condition, recording counts, supply, ADC bias, resets and temperature. These tests do not establish a certified safety instrument.

## What still blocks a production claim

Measured OLED/crystal dimensions, fabricator DFM/process acceptance, sourcing/price confirmation and all physical tests above. A passed ERC/DRC and successful firmware compile only establish the documented software/CAD checks. The package is suitable for an **engineering first-article quote and review**, with explicit staged test instructions; it is not a guarantee of a working noise-free production batch.

## Primary references

- [onsemi MicroC datasheet](https://www.onsemi.com/pdf/datasheet/microc-series-d.pdf) and [case 512AG drawing](https://www.onsemi.com/pub/Collateral/512AG.PDF), especially p2 land pattern and center-paddle note.
- [TI TLV3011/12 and B variants](https://www.ti.com/lit/ds/symlink/tlv3012.pdf), B electrical table and DBV pin assignment.
- [TI TPS2552/3](https://www.ti.com/lit/ds/symlink/tps2553.pdf), DBV pin assignment and 210 kΩ limit table.
- [Analog Devices MAX5025–28](https://www.analog.com/media/en/technical-documentation/data-sheets/MAX5025-MAX5028.pdf).
- [Nexperia BAS70H](https://assets.nexperia.com/documents/data-sheet/BAS70H.pdf), pin 1 cathode, pin 2 anode, maximum 2 pF at stated conditions.
- [GoldenMorning GME12864-11](https://goldenmorninglcd.com/oled-display-module/0.96-inch-128x64-ssd1306-gme12864-11/), nominal module drawing; owner module remains unmeasured.
- [Seeed XIAO ESP32S3](https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/) and [official footprint library](https://github.com/Seeed-Studio/OSHW-XIAO-Series/tree/main/Seeed%20Studio%20XIAO%20Series%20Library). Carrier's 14 perimeter pad centers and 2.75 × 2 mm land sizes were compared with official XIAO-ESP32-S3-SMD geometry. Unused underside pads are not populated. Confirm underside clearance during assembly.

Land-pattern detail: copper lands 0.6 × 1.1 mm, with pad 1 at (−2.85,+3.00), pad 2 at (+3.00,+2.85), pad 3 at (+2.85,−3.00), pad 4 at (−3.00,−2.85) mm relative to sensor center (PCB top view). Centers follow the 512AG p2 copper dimensions: 2.9 mm center-arm width plus 1.1 mm lateral / 1.0 mm end gaps; the center paddle itself is omitted. Mask expansion is 0.10 mm.
