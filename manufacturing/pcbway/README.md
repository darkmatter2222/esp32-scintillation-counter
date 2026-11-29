# PCBWay fabrication packages

Status at v0.1: planning only. There is no orderable PCB package.

For each board ready for manufacture, export Gerber layers, board outline and Excellon drill files from the same PCB revision. For assembly, also export the fitted BOM, component placement file and assembly drawings. Include board specifications and identify any crystal, SiPM coupling or other hand-assembly steps.

Inspect the layer stack, outline and drills in a CAM viewer. Cross-check BOM designators, board side, origins, rotations and polarity against the assembly drawing. Package per board as e.g. detector-head-revA-v0.2-pcbway.zip. Attach verified ZIPs to the matching GitHub Release; list board revision, source commit and SHA-256 checksum alongside each attachment. GitHub's automatic source archive is a repository snapshot.
