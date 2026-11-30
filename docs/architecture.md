# Electrical architecture for the Rev 2A retrofit and Rev B boards

A compliant 5 V USB source connects to the factory-mounted XIAO ESP32S3's USB-C port. Its 5 V rail feeds a PTC and TPS2553-limited detector branch. A separate TPS2553 limits the OLED's 3.3 V branch. In the Rev 2A donor, the enclosed power bank supplies this USB input. No raw cell connects to either board. The [retrofit power modes](rev2A-retrofit.md#usb-and-battery-modes) describe service and charging. Firmware leaves Wi-Fi/Bluetooth uninitialized.

The analog head uses reverse-polarity protection, a TLV75533 LDO, MAX5026 boost from the protected USB input, two 10 V references in the converter feedback string, and a separate pair in the independent TLV3012B overvoltage shutdown, 1 kΩ / 1 µF bias filter, MICROFC-60035 SiPM, 100 Ω anode load, low-capacitance clamps and TLV3201 discriminator. R15 and the small RV1 trim span bound the nominal threshold near 20 mV across the whole travel. No production or owner adjustment is specified. The comparator supply has an additional RC filter. EVENT goes to the ESP32 hardware pulse counter.

| PH-5 pin | Both boards | Direction / meaning |
|---|---|---|
| 1 | GND | Return |
| 2 | HEAD_5V | Digital → analog, current limited |
| 3 | EVENT | Analog → digital, 3.3 V logic |
| 4 | BIAS_MON | Analog → digital, nominal bias/11 before digital loading |
| 5 | GND | Return |

**Rev A pin 4 was unused. Do not mix revisions.** Use a straight-through, keyed, continuity-tested harness. Treat the boards as one matched pair.

| Digital connection | Signal |
|---|---|
| XIAO D0 / GPIO1 / ADC1 CH0 | BIAS_ADC |
| XIAO D1 / GPIO2 | EVENT after 1 kΩ series resistor, 100 kΩ pulldown |
| XIAO D4 / GPIO5 | OLED SDA |
| XIAO D5 / GPIO6 | OLED SCL |
| OLED socket J2 pin 1 | GND |
| OLED socket J2 pin 2 | Current-limited 3.3 V |
| OLED socket J2 pin 3 | SCL |
| OLED socket J2 pin 4 | SDA |

J2 pins run left to right when viewing the carrier front with USB at the top. Confirm against the screen's own GND/VCC/SCL/SDA labels. The owner module is nominal SSD1306 128 × 64 at 0x3C/0x3D. Software retries a missing OLED without stopping hardware counting. External pullups are 4.7 kΩ to the switched OLED supply; test their parallel combination with the module's onboard pullups. Power off before inserting/removing the screen or head.

The boards are four layers: front signal, a continuous In1 ground plane and an In2 ground pour with local analog board routing, back signal/pour. Analog switching circuitry sits away from the sensor/discriminator. The digital board occupies a separate enclosure bay; an opaque deck/hood shields the optical assembly. See [readiness and physical validation](revB-readiness.md).
