# B.3 R1 component-specific assembly notes

This file specifies normal prototype assembly, not a custom functional-test contract.

- Analog U3: onsemi MICROFC-60035-SMT-TR, front optical window facing away from PCB. Pin 1 anode, pin 2 unused fast output, pin 3 cathode, pin 4 NC. Solder all four perimeter terminals; leave pins 2/4 electrically unconnected as plotted. No center solder deposit. Follow onsemi's sensor handling/reflow guidance; keep the optical face free of flux, cleaning solvent, coating and adhesive.
- Analog C12: polarized 47 µF / 50 V electrolytic. Match positive terminal to BOOST, negative to GND. The back assembly drawing is already mirrored.
- Analog D1/D2: match cathode markings. Q1 and shunt references use their exact schematic pinouts; do not substitute package lookalikes.
- Analog RV1: 10k multi-turn threshold control; do not turn it as if it sets SiPM bias. SW1 selects gain. Leave these accessible after assembly. No calibrated threshold setting is claimed or requested.
- Digital U1: Seeed XIAO ESP32S3, MPN 113991114, without camera expansion, mounted via the 14 castellated contacts with USB facing the board edge. No added pin headers. Do not bridge its underside battery/test pads. Preserve BOOT/RESET and USB access.
- Digital J2: populate the female through-hole socket, not a male header. Pin 1 GND, 2 OLED_3V3, 3 SCL, 4 SDA. Owner inserts a compatible OLED.
- Both J1 links: JST PH 2.00 mm five-position vertical headers. The owner supplies a straight-through cable; do not substitute reversed wiring.

Only standard inspection is requested. Firmware programming, injected-pulse tests, radiation tests and custom electrical/thermal/fault testing are not requested. The archived factory-acceptance proposal does not apply to this order.

Unmeasured prototype behavior includes startup transients, ripple/noise, maximum pulse rate, fault response and optical sensitivity. Firmware has bias and OLED diagnostics, but cannot prove an intact analog counting chain or disconnect the head. The owner uses regulated 5 V USB, fits optics/enclosure, flashes B.3 firmware, and may tune sensitivity using the display.

Manufacturer references: https://www.onsemi.com/download/data-sheet/pdf/microc-series-d.pdf ; https://www.onsemi.com/pub/Collateral/512AG.PDF ; https://wiki.seeedstudio.com/xiao_esp32s3_getting_started/ .
