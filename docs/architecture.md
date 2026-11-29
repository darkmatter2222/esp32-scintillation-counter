# Detector architecture

The measurement is gross event counts over elapsed time. Pulse height and isotope identification are outside the v0.1 baseline.

| Location | Proposed construction |
|---|---|
| Optical head | Sealed Ø25 × 25 mm NaI(Tl) can with a glass window. Center one onsemi MICROFC-60035-SMT-TR (6 × 6 mm) on a thin, bubble-free coupling layer. Independently support the can and PCB inside an opaque cradle. |
| Detector PCB, crystal side | SiPM facing the optical window. Leave clearance around the window and keep light from the controller LEDs out of the head. |
| Detector PCB, reverse side | Put the analog input, bias filter and temperature compensation near the SiPM. Provide adjustable bias and threshold, comparator and a local raw-pulse test pad. Keep switching circuitry toward the edge and support the keyed connector mechanically. |
| Controller | A Seeed XIAO ESP32S3 Standard serves as the main power and digital board for the first prototype. USB-C supplies power. Keep its antenna away from the detector input. |

### Head interface

| Signal | Direction | Function |
|---|---|---|
| 3.3 V | Controller to head | Head supply. Generate and filter the roughly 30 V SiPM bias locally. |
| GND | Shared | Supply return and event signal reference |
| EVENT | Head to controller | Active-high 3.3 V logic. Count rising edges in the ESP32-S3 hardware pulse counter. |

Connector series, physical pin order, GPIO assignment, power budget, pulse width and board dimensions are open design decisions. The proposed head combines functions from the MicroFC carrier and Mini-SiD on a single PCB. Their published Gerbers describe separate designs.

### Alternatives considered

A sealed Ø25 × 40 mm NaI(Tl) crystal adds $33 and 60% active volume with the same nominal face diameter. A Ø50 × 50 mm crystal gives more area, but a single 6 mm sensor covers only about 1.8% of that face. Light collection and threshold need separate evaluation. BC412 plastic is a lower-cost candidate with no matched sensitivity measurement for the proposed sensor. See the [benchmarks](validation.md) and [source index](references.md).
