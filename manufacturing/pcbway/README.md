# B.3 R1 turnkey prototype order

[Download Rev-B3-R1-PCBWay-Turnkey.zip](Rev-B3-R1-PCBWay-Turnkey.zip) · [Upload instructions](../../docs/pcbway-order-guide.md) · [Audit](../../docs/audit-2026-11-30-release.md).

Extract the outer kit and create one analog and one digital PCB + Assembly order. Each board folder supplies its Gerbers ZIP, BOM CSV, centroid CSV and assembly-details ZIP. The kit also includes compiled firmware for the owner to flash.

PCBWay requested corrected BOM sourcing columns for quote T-1C24W1098548A. The replacement CSVs are [analog](revB3/analog/PCBWay-BOM.csv) and [digital](revB3/digital/PCBWay-BOM.csv); the originally published R1 kit's embedded BOM files were superseded. The revised package generator uses these new files, with a reference/MPN/side/type consistency gate. The analog vias-in-pad question is separate and still requires PCBWay's process approval.

Status: prototype fabrication release after desktop checks. No custom factory test or owner bench-test prerequisite is imposed. Physical performance remains unmeasured. Older archives, including the previous B.3 review ZIP, are superseded; use only the R1 kit for this order.
