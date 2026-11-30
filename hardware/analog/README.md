# Current analog electronics: B.2

Use [B.2 tuning and acceptance](../../docs/revB2-low-energy.md), [current BOM](../../bom/revB2-analog.csv), and [matched PCBWay kit](../../manufacturing/pcbway/Rev-B2-PCBWay.zip). Editable sources in this folder now represent B.2. Same board outline, mounting holes and PH-5 pin assignments. Physical qualification is pending.

## Historical B.1/B description (superseded electrically)

# Rev B.1 analog head

80 × 60 mm, four-layer board; sensor front, electronics and PH-5 connector back. The canonical editable sources are `analog.kicad_sch` and the **routed** `analog.kicad_pcb`. `design.json` records the component/net/pin-type/placement contract. Generating placement again overwrites routing; use Git history and review changes.

See [interface](../../docs/architecture.md), [audit closure and testing](../../docs/revB-readiness.md), [BOM](../../bom/revB-analog.csv), and [PCBWay outputs](../../manufacturing/pcbway/revB/analog).

U3 uses the onsemi case 512AG four-pad pattern. No center paddle is soldered. TP1 = filtered bias (~26.60 V nominal at 25 °C), TP2 = RAW, TP3 = threshold, TP4 = EVENT, TP5 = ground, TP6 = main 3.3 V. BOOST can be probed at R4 pad 1 with R4 omitted during first-article qualification. C6 provides access to the quiet comparator supply.

Protection is implemented but unmeasured: hardware OVP shutdown, reverse input diode, current limiting on the digital board, bias series resistor, clamp diodes and a minimum threshold resistor. The assembly BOM fits R4 in the normal population pass. Prototype characterization remains outstanding.
