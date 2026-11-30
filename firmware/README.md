**B.3 prototype firmware.** Included in the [B.3 R1 order kit](../manufacturing/pcbway/README.md). Physical performance is unmeasured; no mandatory custom factory test is part of this order.

# Counter firmware for electronics B.3

This firmware source now targets the B.3 electrical divider. Do not flash it to B/B.1/B.2 and do not flash their old image onto B.3. To flash through its panel port, disconnect the bank from the XIAO and seat the panel extension in the XIAO USB-C receptacle. For portable use connect the bank's regulated 5 V USB output to the XIAO. See the [power-mode table](../docs/rev2A-retrofit.md#usb-and-battery-modes).

Target: factory-mounted **Seeed XIAO ESP32S3**, 8 MB flash, ESP-IDF 5.5.0 via pinned PlatformIO `espressif32@6.12.0`. The same USB-C port supplies power and programs it. No battery or external programmer is required for normal upload. The XIAO's onboard BOOT/RESET controls remain available for recovery inside the enclosure; no additional user buttons are fitted.

[Download the compiled B.3 engineering firmware](dist/revB3-firmware.zip), with flash instructions and verified source/image hashes, or build it using the commands below. It was built successfully by [GitHub Actions](https://github.com/darkmatter2222/esp32-scintillation-counter/actions/runs/46461066114). Older files under `dist/revB` are historical and incompatible.

Install PlatformIO Core 6.1.18 on a computer, connect a **data-capable** USB cable, then from this repository:

```sh
pio run -d firmware
pio run -d firmware -t upload
pio device monitor -b 115200
```

If automatic upload fails, use Seeed's documented BOOT/RESET recovery sequence. After flashing, disconnect the computer and use a compliant 5 V USB wall supply. Firmware does not wait for USB enumeration. Charging-only cables supply power but cannot flash firmware.

The OLED is nominal SSD1306 128 × 64, I²C 0x3C or 0x3D, GPIO5 SDA / GPIO6 SCL, 100 kHz, 3.3 V. A visually similar SH1106 display needs a different driver and must not be assumed compatible. Factory fitting the female socket does not include the owner-supplied display.

Hardware PCNT counts rising EVENT edges on GPIO2 continuously while the screen updates once per second. CPS uses actual elapsed sample time. CPM displays counts in the last 60 sample intervals (nominally 60 seconds); startup shows dashes until a complete window exists. The console records actual window microseconds. No unqualified pulse-width filter, dead-time correction, energy spectrum or dose conversion is applied. PCNT overflow watchpoints extend the counter; host tests cover unsigned wrap and 64-bit totals. The maximum reliable pulse rate/width and analog pileup limit must be measured.

GPIO1 / ADC1 CH0 monitors B.3 bias. Sixteen readings are averaged using ESP32 ADC curve-fitting calibration; the divider/loading factor is 13.10. Missing calibration or ADC read failure shows an error. Bias outside 25.0–28.6 V shows `BIAS ERROR` and suppresses CPS/CPM. Each fault restarts the minute window. This does not detect an open EVENT wire, a stuck comparator or an optically defective crystal/sensor with normal bias. The independent analog OVP circuit operates without firmware.

Internal MCU I²C pullups are disabled; board pullups use the current-limited OLED rail to reduce back-powering during a branch fault.

OLED write failures time out and are retried while PCNT keeps counting. Wi-Fi and Bluetooth are not initialized. USB serial diagnostics report count total, rates/window length, display state, bias and health. The total restarts after a bias fault; no persistent log is stored.

Host tests:

```sh
cc -std=c11 -Wall -Wextra -Werror -Ifirmware/include firmware/test/rates_test.c -o /tmp/rates_test
/tmp/rates_test
cc -std=c11 -Wall -Wextra -Werror -Ifirmware/include firmware/test/health_test.c -o /tmp/health_test
/tmp/health_test
```

See [current verification](../verification/revB3/README.md) and the [audit](../docs/audit-2026-11-30-release.md). Compile success is not a hardware test. No analog pulse-injection path or firmware-controlled head disconnect exists on B.3; normal bias alone cannot prove a working optical/counting chain.
