# USB-powered CPS / CPM prototype firmware

ESP-IDF application for the standard XIAO ESP32-S3. **Engineering prototype; not hardware-qualified.** No Wi-Fi/Bluetooth initialization, battery code or user buttons. USB host connection is not required to start. Flashing still requires a data-capable cable and the XIAO service boot procedure if automatic download fails.

| Connection | GPIO / supply |
|---|---|
| EVENT, XIAO D1 | GPIO2, 3.3 V rising pulses |
| OLED SDA, D4 | GPIO5 |
| OLED SCL, D5 | GPIO6 |
| OLED VCC | XIAO regulated 3.3 V |
| OLED GND | Common ground |

J2 order is **GND, 3V3, SCL, SDA**, pins 1–4. No 5 V logic. Actual header orientation and enclosure have not been qualified. Screen is an owner-supplied SSD1306 128×64; firmware tries 0x3C then 0x3D. An ACK does not identify the controller. Verify with the owner's actual module.

The PCNT peripheral counts continuously while the OLED transfers. Driver accumulation extends hardware limit crossings. Unsigned delta extraction extends the 32-bit accumulated count into a 64-bit lifetime total; samples must occur before a full 32-bit wrap. Toolchain uses `-fwrapv`; inspect driver build flags and test the signed boundary on target. No clear/reset is performed during normal sampling and no unqualified pulse-width filter is enabled.

CPS uses measured elapsed microseconds, sampled approximately once per second. CPM is actual counts in the latest 60 sampling intervals (nominally 60 seconds), not CPS multiplied by 60; startup displays `---` until the window fills. Scheduling stalls can lengthen this window; USB diagnostics explicitly report its duration. This is not an exact timestamp-per-event 60-second gate. The detector's valid rate ceiling is unknown. Software does not apply an assumed dead-time correction or infer dose.

I2C operations have timeouts; display failure is logged and retried next sample while hardware counting continues. No synthetic events are added. A disconnected head can still appear as zero because the hardware provides no presence/bias telemetry. No claim of self-test or detector-health certification is made.

## Build and flash

Install PlatformIO Core, then from repository root:

```
python -m platformio run -d firmware
python -m platformio run -d firmware -t upload
python -m platformio device monitor -b 115200
```

Platform pinned to espressif32 6.12.0 with ESP-IDF. The first build downloads compiler and framework packages. Upload uses generated bootloader, partition table and application offsets. Do not write an application-only binary at address zero. If required, use the module's BOOT/RESET service buttons as documented by Seeed; there are no operating controls in the application.

## Tests

```
cc -std=c11 -Wall -Wextra -Werror -Ifirmware/include firmware/test/rates_test.c -o /tmp/rates_test
/tmp/rates_test
```

Host tests passed on 29 November 2026. Target build and physical validation are separate; consult the audit and CI results. Required target tests include PCNT hardware limit crossing, 32-bit accumulation wrap, sustained pulse rate, missing/stuck OLED, USB disconnected and prolonged operation. Maximum safe rate and analog threshold are not established.

## Verified target build

[GitHub build 46289407996](https://github.com/darkmatter2222/esp32-scintillation-counter/actions/runs/46289407996) passed on 29 November 2026 for source `75db320ad0a514d49dfaf228c3bc106fa439d9d8`, PlatformIO 6.1.18 / Espressif32 6.12.0 / ESP-IDF 5.5.0. Host tests passed in the same run. Application uses 13,992 bytes static RAM and 237,845 bytes flash according to the build report; runtime heap/stack headroom is not measured.

The run provides the artifact `prototype-firmware-not-hardware-qualified` (ID 15321795574), SHA-256 `96c219e84a2724aaa4b930dbd4f8e8578b90709a5534407c291892920003186a`. It contains build outputs, not a hardware acceptance certificate. Prefer the PlatformIO upload command above to apply correct offsets. No target board has been flashed or tested.
