# Digital board · rev A draft 1

Open digital.kicad_pro. U1 is the factory-soldered XIAO ESP32S3 Standard. Its 14 perimeter contacts follow the Seeed Standard module's land coordinates. Confirm underside-pad isolation, antenna cable routing, connector overhang and access to boot/reset buttons before signoff. The factory supplies a mated cable. See [the harness specification](../../docs/architecture.md).

J2 now adds an owner-supplied OLED socket (GND/3V3/SCL/SDA), with GPIO6 SCL and GPIO5 SDA and C1 bypass. No routed copper or completed OLED case fit yet. See [audit](../../docs/audit-2026-11-29.md).
