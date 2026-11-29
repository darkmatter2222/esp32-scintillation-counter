# Rev B analog head

80 × 60 mm, four-layer board; sensor front, electronics and PH-5 connector back. The canonical editable sources are `analog.kicad_sch` and the **routed** `analog.kicad_pcb`. `design.json` records the component/net/pin-type/placement contract. Generating placement again overwrites routing; use Git history and review changes.

See [interface](../../docs/architecture.md), [audit closure and testing](../../docs/revB-readiness.md), [BOM](../../bom/revB-analog.csv), and [PCBWay outputs](../../manufacturing/pcbway/revB/analog).

U3 uses the onsemi case 512AG four-pad pattern. No center paddle is soldered. TP1 = filtered bias (~26.5 V nominal), TP2 = RAW, TP3 = threshold, TP4 = EVENT, TP5 = ground, TP6 = main 3.3 V. BOOST can be probed at R4 pad 1 with R4 omitted during first-article qualification. C6 provides access to the quiet comparator supply.

Protection is implemented but unmeasured: hardware OVP shutdown, reverse input diode, current limiting on the digital board, bias series resistor, clamp diodes and a minimum threshold resistor. Follow the staged factory test before fitting R4 and exposing the sensor to bias. Final owner delivery includes R4 fitted.
