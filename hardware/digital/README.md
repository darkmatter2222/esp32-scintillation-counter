# Current digital electronics: B.2

Use [B.2 tuning and acceptance](../../docs/revB2-low-energy.md), [current BOM](../../bom/revB2-digital.csv), and [matched PCBWay kit](../../manufacturing/pcbway/Rev-B2-PCBWay.zip). Editable sources in this folder now represent B.2. Same board outline, mounting holes and PH-5 pin assignments. Physical qualification is pending.

## Historical B.1/B description (superseded electrically)

# Rev B digital board

60 × 60 mm, four-layer carrier for a factory-mounted Seeed XIAO ESP32S3 (113991114). Its existing USB-C port provides power and firmware access. No second USB connector or battery is required. The carrier adds detector and OLED branch current limiting, EVENT conditioning, ADC bias monitoring and the populated female OLED socket.

See [pinout](../../docs/architecture.md), [BOM](../../bom/revB-digital.csv), [firmware](../../firmware/README.md), [OLED fit model](../mechanical/revB/README.md) and [PCBWay outputs](../../manufacturing/pcbway/revB/digital).

J2 is GND/3.3V/SCL/SDA from left to right when USB is at the top. Four Ø2.2 mm holes support the nominal OLED at 23.5 × 23.8 mm spacing. The screen is owner supplied and excluded from the assembly BOM. Confirm its real dimensions, supply compatibility and seated height before ordering. A straight unshrouded header remains vulnerable to reversed or offset insertion; install with power removed and use the guide/labels.

The 14 perimeter XIAO pads match the published Seeed land dimensions after translation to the module center. Its unused underside pads, battery contacts and USB signals are not connected to the carrier. Keep vias tented and confirm underside insulation/clearance. Current limiting protects downstream branches; it does not protect the module's own USB port from an out-of-spec source.
