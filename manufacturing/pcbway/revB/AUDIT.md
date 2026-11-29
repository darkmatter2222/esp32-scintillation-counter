# Rev B assembly-only audit · 29 November 2026

**Release status: B.1 analog and B digital are ready for an engineering first article.** The previous board could regulate above its protection threshold. Independent reference strings in the two feedback paths resolve that overlap in the tested component budget. Physical performance remains unqualified. The order covers two fully populated boards. The owner connects the harness, installs optics and display, closes the head, and flashes firmware through the XIAO USB-C port.

## Circuit and assembly review

| Function and parts | Evidence and result |
|---|---|
| XIAO, USB, F1, U2/U3 on digital board, R3/R4, C1–C5 | Seeed 113991114 uses its native USB for power and flashing. Digital board has a PTC and active head/OLED current limits. Branch protection is downstream of the XIAO. USB startup, cable drops, protection recovery and heating remain unmeasured. |
| Analog J1, D1, U1, C1–C3 | Straight-through PH-5 pin assignments match board to board. D1 feeds the enabled 3.3 V LDO. Part placement, sides and schematic-to-pad connectivity agree. A mirrored cable can still misroute supplies. |
| U2, L1, D2, U6/U7, R1–R4, R19, TH1, C4/C5/C12 | MAX5026 supply and inductor use VIN_PROT. The 3.3 V protection rail controls enable. At 25 °C the nominal boost is 26.841 V and the filtered detector bias is about 26.60 V. C12 provides energy storage during shutdown latency. The positive pad is on BOOST. |
| U5, Q1, U8/U9, R9–R13, C8/C9 | Separate 10 V reference pair and precision divider detect excess BOOST and pull converter enable low. Both loops include independent part errors. An open protection channel can disable protection; neither dual-fault survival nor runtime self-test of the shutdown channel has been established. |
| U3, R5/R6, D3/D4 | 6 × 6 mm C-Series sensor, anode to 100 Ω load, positive bias to cathode, fast output unused. Pin 4 has a solder land and the central paddle has no paste. Package pin-1 orientation and output polarity agree with onsemi's drawing. Input clamps and series resistance protect the comparator. |
| U4, RV1, R7/R8, R14–R16, C6/C7/C10 | Positive pulse on the noninverting input produces a rising EVENT. The prior 330 Ω stop / 10 kΩ pot allowed about 3–100 mV. A 1.91 kΩ stop and 200 Ω pot on the same footprints give 19.0–21.0 mV at nominal rail across full travel. No adjustment in the purchase order. Component tolerances, comparator offset, noise and optical losses affect the actual trigger point. |
| R17/R18, C11, digital R5/R6/C6 | Filtered bias reaches GPIO1 through the cable and divider. Firmware checks calibrated ADC voltage. Normal bias with a broken EVENT conductor can still show zero counts. |
| Digital R1/R2 and GPIO2 | Comparator output crosses PH-5 pin 3 and drives the hardware pulse counter through a series resistor, with a pulldown. Rates and health host tests pass. Maximum sustainable event rate requires actual input pulse widths, pileup and dead-time measurements. |
| Digital J2, R7/R8, OLED | Owner's four-pin V3.22 display, ELEGOO B0D2RMQQHR. Listing describes SSD1306, 128 × 64, 3.3–5 V, address 0x3C. Firmware tries 0x3C and 0x3D on GPIO6 SCL / GPIO5 SDA. With USB at top and screen readable, centers are at x = 26.19, 28.73, 31.27, 33.81 mm, y = 28 mm. Signals are GND, current-limited 3.3 V, SCL, SDA. V3.22 is a PCB marking. The nominal 23.5 × 23.8 mm hole pattern and seated height have no owner-unit measurement. |
| Mechanics and optics | The old bottom-facing analog header had only 7.6 mm to the floor. The revised tray provides 17.6 mm and the digital lid has a cable passage. A continuous opaque gasket between PCB and deck surrounds the sensor. Actual wire bend, optical disk contact, enclosure light exclusion and metal rim load remain unmeasured. |

## Bias and transient test results

In the original Rev B, a 27.55 V normal target could exceed a 27.26 V trip threshold. B.1 adds 20 V in series with each sensing divider. A given voltage error at the converter FB pin or comparator input now has a smaller effect on the corresponding BOOST voltage. The two paths have separate references and both sense the actual BOOST node.

| Temperature | Modeled normal BOOST | Modeled sensor bias |
|---|---|---|
| 10 °C | 26.222–27.166 V | 25.882–26.925 V |
| 25 °C | 26.366–27.318 V | 26.024–27.075 V |
| 40 °C | 26.555–27.532 V | 26.212–27.287 V |

The DC regression evaluates 1,984 bounding cases at 31 temperatures. Trip bounds are **27.692–28.609 V**, leaving **0.160 V** above the highest modeled normal output before unmodeled switching ripple. Nominal feedback is within the MAX5026 specified supply range when VIN_PROT exceeds 3.3 V. Assumptions include 0–100 µA average sensor load, equal thermistor/sensor temperature, typical breakdown temperature coefficient, ±80 mV extra DC regulation budget, and published reference and feedback limits. The minimum modeled series-reference current in normal feedback is 166 µA. The OVP branch exceeds the reference's 103 µA minimum by the time its comparator reaches threshold.

The time-domain regression covers 48 combinations of capacitor values, transferred power, sensor load and fault condition. Each starts cold, loses power for 6 ms, then restarts. Cases include normal control, one reference shorted and the normal feedback string open, with the independent shutdown still operative. Maximum modeled BOOST and sensor voltage were **28.620 V and 28.350 V**. Latest initial crossing of 25 V was **119 ms**. The time-domain calculation uses an averaged 0.18–0.65 W transfer, a 2 µs feedback update, 20 µs shutdown delay, 38.6–61.1 µF boost-node capacitance and 0.3–1 µF filtered capacitance. It excludes switching-node spikes, ESR/ESL, actual USB inrush, control-loop stability, thermistor gradients and fabrication defects. The earlier **28.7 V measured BOOST acceptance limit is retained**. Startup into a short and the actual converter response require bench evidence.

For an illustrative pulse calculation use 230 ns exponential NaI(Tl) light emission, 3.4 nF terminal capacitance, 100 Ω anode load and onsemi's example gain of 3 million at 2.5 V overvoltage. The load time constant is 340 ns. The modeled peak occurs near 278 ns; a 20 mV threshold takes about 320 avalanches in this model. Actual available overvoltage can be lower, reducing gain. There is no measured light-collection fraction for the crystal, optical disk, grease and 6 mm sensor. Neither the count rate nor a keV threshold can be inferred from the ADC bias or the display alone. The physical result needed is repeatable excess above sealed background with a known reference geometry, plus a light-leak comparison and a pulse-rate sweep.

## Verification and expected user experience

KiCad 9.0.2 ERC and DRC on both routed designs returned zero violations and zero unrouted items. Each numbered fitted pad matched its schematic net. The vendor BOM/CPL contain 49 analog and 20 digital placements. The nine copper test points are excluded. The bias revision adds five components on the back of the head and includes new routed connections. The updated 200 Ω Bourns TC33X-2-201E and 1.91 kΩ Yageo RC0603FR-071K91L retain the earlier provisional material allowances. Procurement availability is unverified.

The checked-in ESP32-S3 firmware was rebuilt for this audit with PlatformIO 6.1.18 and ESP-IDF 5.5.0. The binary hashes, source manifest entries, flash offsets and flash package were checked again. The host tests exercise count wrap, rate/window arithmetic and bias validation. Using a data-capable USB cable, flash the compiled images following firmware/dist/revB/FLASH.txt. The first power-up can have a blank OLED until firmware is installed. On a healthy flashed unit CPS updates once per second and CPM appears after a full minute. Calibration or out-of-band bias produces a visible error. Hardware startup, upload and an optical count have never been demonstrated on a populated pair.

See the project repository for the executable models and component references.
