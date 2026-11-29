# Revision A, draft 1

The survey candidate uses a sealed Ø25 × 40 mm NaI(Tl) crystal, with Ø25 × 25 mm as the lower-cost alternative. The additional 15 mm adds 60% active volume at the same face diameter. Actual gain in net counts depends on gamma energy, angle, light collection and threshold. A larger face or multiple sensors remains an option if the first head falls short in side-by-side tests.

### Analog board

The front carries U3, an onsemi 6 × 6 mm SiPM. Its anode (1) produces a positive voltage across the 100 Ω load R5. The fast terminal (2) is unused. The cathode (3) receives filtered positive bias. Solder pin 4, leave it floating electrically, and leave the center paddle bare per onsemi. The first-pass land pattern uses four 1.8 mm square corner pads at 6.2 mm pitch from the open carrier as a starting point. Verify against the manufacturer's assembly CAD before layout release.

On the reverse, R6 and D3/D4 limit comparator input excursions. U4 compares the signal against RV1's filtered threshold (nominal adjustment 0–97 mV). Its active-high output drives EVENT through 100 Ω. The load is a deliberate speed/light-threshold tradeoff: the specified 3.4 nF sensor capacitance and 100 Ω give a rough 0.34 µs RC scale. The scintillator decay, optical coupling, threshold, pulse size and comparator recovery determine actual two-pulse resolution. Characterize small pulses before deciding whether to add gain or reduce load resistance.

Keyed harness power passes through reverse-blocking D1 and a dedicated 3.3 V LDO. U2, L1 and D2 form a boost converter. The divider sets approximately 26.7 V at 25 °C using 1.25 × [1 + 205k / (8.66k + (1.62k ∥ 10k))]. TH1 sits behind the sensor to give the bias a positive temperature coefficient. Verify the actual bias, gain drift, ripple, startup overshoot and component tolerance across the operating temperature range before fitting a sensor to an engineering sample. R4/C5 filter the cathode rail. Keep the boost switching loop compact and distant from RAW; route the high-impedance feedback trace away from EVENT. The raw-pulse pad is for bench probing.

### Digital board

Factory-mount the standard XIAO, including its USB-C socket. USB VBUS feeds the analog harness through a 100 mA hold resettable fuse. USB is the only external power inlet. EVENT enters through a 1 kΩ series resistor and has a 100 kΩ pulldown on the GPIO side. The XIAO firmware will route D1/GPIO2 to its PCNT input. Fit the included antenna outside the crystal-can shadow and away from the analog head.

### J1 on both boards

JST PH five-position, keyed, straight-through. Numbers are connector cavity numbers. Follow the molded pin-1 mark and continuity test; wire colors are supplier dependent.

| Pin | Signal | Function |
|---:|---|---|
| 1 | GND | Power return |
| 2 | HEAD_5V | Fused USB supply to analog board |
| 3 | EVENT | Analog to digital; nominal 3.3 V active high |
| 4 | NC | Vacant on both ends |
| 5 | GND | Additional return |

This replaces v0.1's three-wire 3.3 V proposal. With the entire cavity order mirrored, power faces an empty contact and the center signal retains its position. The fuse covers the head branch, and D1 blocks a reversed supply applied at its input. Arbitrary cross-wired cables and excessive input voltage remain outside the design. Validate fault behavior on a current-limited fixture.

### Layout status

The analog outline is 65 × 48 mm, with the SiPM alone on the crystal face. The digital outline is 52 × 40 mm. Both have four M3 clearance holes. The board files contain placed footprints and schematic nets. Plan four layers for analog routing with a continuous ground return. Final stackup, return current paths, assembly clearances and enclosure geometry remain open.

### Enclosure integration · v0.3

The [Rev A1 mechanical fit study](../hardware/mechanical/revA1/README.md) adds a pocketed polished optical disk, an independently supported crystal rim and a removable hood. The crystal–disk and disk–SiPM interfaces each receive a thin grease film. Refer to the A1 CAD and measured can geometry when specifying the cradle.

### USB-only OLED update · 29 November 2026

New digital J2 is a factory-fitted 1×4 female 2.54 mm socket: pin 1 GND, 2 XIAO 3.3 V, 3 SCL/D5/GPIO6, 4 SDA/D4/GPIO5. C1 provides 100 nF bypass at the socket. The owner supplies the OLED. Keep the analog J1 interface unchanged; no OLED signals run to the analog board. Analog and digital boards remain unrouted. Firmware now implements local counts and USB diagnostics, with no radio startup. Read the [audit](audit-2026-11-29.md) before making manufacturing decisions.
