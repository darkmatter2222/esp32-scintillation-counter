# Factory acceptance and owner startup workflow

Status: archived proposal for a future qualification program. Superseded for the B.3 R1 prototype order by [the current order guide](pcbway-order-guide.md). None of the redesign or custom testing below is mandatory for this owner-authorized prototype. These features and tests are not claimed as implemented or completed. No factory has agreed to this proposal.

## Owner workflow

The owner connects the assembled, factory-tested unit to ordinary 5 V USB, uploads the matching firmware, and reads the startup diagnostic result. No oscilloscope, adjustable supply, exposed-board probing, or intentional fault injection is assigned to the owner. A failed startup test must identify the fault and suppress detector readings; it must not instruct the owner to short pins or adjust supply voltages.

The owner installs the separately purchased crystal. Factory electrical tests without that crystal cannot establish optical collection or radiation sensitivity. After optical assembly, firmware must continue to distinguish electrical diagnostics from optical qualification. A functional radiation check is not a calibrated dose measurement.

## Required redesign before a fabrication release

- One protected USB power/programming entry. A controller-module USB socket must not bypass protection. Specify supported input and fault ranges from component limits, including connector and capacitor ratings.
- Keyed, populated OLED connector and a supplied, continuity-tested harness/display combination. Record exact pin mapping at both ends. A keyed cable does not correct an incorrectly assembled harness.
- Hardware fault shutdown independent of the MCU, with bounded restart behavior. A watchdog reset must not repeatedly re-enable a persistently faulty load.
- Monitored head-power enable and fault status, safe at reset and with the MCU unpowered.
- An electrically bounded pulse-injection path through the analog amplifier, comparator, cable and hardware counter. Test pulses must be excluded from radiation totals.
- A safe means of exercising shutdown indication/latching without deliberately overvolting the SiPM. This exercise does not prove the actual overvoltage comparator trip point.
- Updated schematics, routed boards, BOM, harness drawing, firmware pin map, enclosure interfaces and manufacturing exports from the same revision.

## Firmware diagnostic contract

Every result has one of four states: PASS, FAIL, NOT TESTED or INCONCLUSIVE. An absent test path is NOT TESTED, never PASS. Electrical startup success must not be displayed as complete safety certification.

| Check | Required behavior | What it cannot establish |
|---|---|---|
| Reset and previous fault | Keep head disabled until initialization; preserve a real fault across software/watchdog resets | Protection hardware operation |
| Monitored rails | Require calibrated readings within revision-specific limits, with settling time and timeout | Fast overshoot between samples |
| OLED communication | Verify initialization and frame-transfer acknowledgements; report over USB if absent | Every pixel or optical visibility |
| Counting path | Measure baseline activity, inject a known pulse train, check count response and recovery; report INCONCLUSIVE if ambient activity prevents discrimination | Absolute radiation sensitivity or every possible pulse shape |
| Shutdown test | Exercise the dedicated test input, check fault indication, disable the head; allow only the explicitly designed startup test reset | Real OVP threshold or sustained short temperature |
| Runtime monitoring | Stop publishing valid count readings on a detected fault; disable the head and retain fault identity | Faults on unmonitored nodes |

No digital loopback that bypasses the amplifier may be reported as an analog-chain test. Zero background counts alone do not prove a dead detector, and nonzero counts alone do not prove radiation detection.

## PCBWay quotation and acceptance requirements

Request assembly, programming, supplied OLED/harness integration, and the electrical acceptance service below as explicit quote items. Obtain written confirmation of capability and pricing before placing the assembly order. An ordinary assembly/AOI service must not be assumed to include these tests. If the assembler cannot perform them, use a qualified test service before delivery to the owner; do not transfer bench work to the owner.

The released revision must include a fixture drawing, a completed limits table with numerical voltage/current/temperature/time bounds, and a test firmware identifier. Until those exist, this document is not an executable factory test procedure.

| Stage | Required recorded evidence |
|---|---|
| Assembly inspection | PCB revision, component identity/orientation, sensor land-pattern inspection, optical-window handling, solder inspection, connector/harness continuity and insulation |
| First article, protected fixture | Supply sequencing, inrush, normal rails and ripple, amplifier baseline, both gain states and full threshold travel |
| Protection qualification, sacrificial/dummy-load fixture | Specified wrong-input range, output shorts, powered-off signal faults, brownout and reset behavior; peak voltages, current, duration, temperatures and recovery. Do not expose the costly sensor until limits are demonstrated. |
| Real OVP qualification | Actual trip threshold/timing and overshoot across the specified supply/temperature envelope; latch and discharge behavior |
| Pulse fidelity | Known pulse amplitude/width/rate matrix, one-pulse/one-count behavior, overload/recovery, both gains, false-count/noise results |
| Each shipped assembly | Correct firmware identity, automatic electrical diagnostics, measured rails, OLED operation, known-pulse response, harness check and a recorded operating soak under defined conditions |
| Mechanical assembly | Closed-case clearances, insulation, cable strain relief and control access; no conductive interference with suspension travel |

Perform fault qualification on appropriate fixtures/first articles, not destructive fault testing of every assembled sensor. Define test conditions and numerical acceptance limits before marking any row PASS. Firmware self-test is additional evidence, not a substitute for these records.

## Shipment record

For each unit record serial identifier, hardware revision, firmware SHA-256, fixture revision, supply conditions, measured results, test duration, operator/date and disposition. A missing or failed mandatory result blocks shipment as a plug-and-use unit. Archive the first-article qualification separately from per-unit acceptance. Do not describe pending acceptance as performed.
