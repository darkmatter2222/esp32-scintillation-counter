"""Build the two PCBWay upload sets from the audited manufacturing outputs."""
import argparse
import csv
import io
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
ORDER = ROOT / "manufacturing/pcbway/revB3"
KIT = ORDER.parent / "Rev-B3-R1-PCBWay-Turnkey.zip"
GUIDE = """B.3 R1 - PCBWAY TURNKEY PROTOTYPE ORDER PACKAGE

Extract this outer ZIP. Create TWO PCB + Assembly jobs, one for each board.
In each job upload that board's Gerbers.zip, BOM.csv, Centroid-mm.csv and
Assembly-details.zip into the corresponding fields. Do not upload this whole
outer kit as a Gerber file. Use equal quantities of analog and digital boards.

Analog-B3: 80 x 60 mm, double-sided component population, 67 fitted items.
Digital-B3: 60 x 60 mm, front SMT and front through-hole OLED socket, 27 items.
Both: 4-layer FR-4, 1.6 mm, ENIG, 1 oz copper, black solder mask, white legend,
tented vias, no controlled impedance. Request turnkey parts sourcing and full
population. BOM quantities are PER BOARD. Ask PCBWay to add assembly rails and
panel fiducials as needed and supply depanelized boards.

Read PCBWay-order-guide.md and each board's assembly specification.
Owner supplies straight-through PH-5 cable, compatible OLED, crystal, optical
coupling and enclosure, and flashes the included B.3 firmware over USB-C.
PCBWay is not asked to program firmware or perform a custom functional test.
Normal fabrication/assembly inspections apply. No custom bench-test service is
required by this package. Supply only ordinary regulated 5 V USB.

This is a first prototype fabrication release. ERC/DRC, netlist, BOM/placement,
models, host tests and firmware provenance are checked. Physical startup,
noise, sensitivity and fault transients have not been measured. The adjustable
threshold may need tuning after optical assembly. No guaranteed keV/dose output.
"""


def archive(files):
    data = io.BytesIO()
    with ZipFile(data, "w") as output:
        for name, content in sorted(files.items()):
            output.writestr(ZipInfo(name), content, compress_type=ZIP_DEFLATED)
    return data.getvalue()


def build():
    import json
    status = json.loads((ROOT / "verification/revB3/safety-status.json").read_text())
    if status["status"] not in {"PROTOTYPE_RELEASE", "RELEASED"}:
        raise RuntimeError("B.3 status does not authorize a fabrication package")
    files = {"START-HERE.txt": GUIDE.encode(),
             "PCBWay-order-guide.md": (ROOT / "docs/pcbway-order-guide.md").read_bytes(),
             "Audit-report.md": (ROOT / "docs/audit-2026-11-30-release.md").read_bytes(),
             "Firmware/revB3-firmware.zip": (ROOT / "firmware/dist/revB3-firmware.zip").read_bytes()}
    import hashlib
    from subprocess import run
    import sys
    run([sys.executable, str(ROOT / "tools/check_firmware.py")], check=True)
    for board, revision in (("analog", "Analog-B3"), ("digital", "Digital-B3")):
        folder = ORDER / board
        for name, digest in json.loads((folder / "source-sha256.json").read_text()).items():
            if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != digest:
                raise ValueError(f"Stale manufacturing export: {name}")
        prefix = f"{revision}/{revision}-"
        layers = ("gtl", "g1", "g2", "gbl", "gts", "gbs", "gto", "gbo", "gtp", "gbp", "gm1", "drl")
        plots = {p.name: p.read_bytes() for p in (folder / "gerbers").iterdir()
                 if p.suffix[1:] in layers}
        extensions = {Path(name).suffix[1:] for name in plots}
        if extensions != set(layers) or len(plots) != 13:
            raise ValueError(f"Incomplete fabrication plots for {board}")
        files[prefix + "Gerbers.zip"] = archive(plots)
        # PCBWay quote BOM has sourcing columns and groups repeated MPNs.
        with (folder / "BOM.csv").open(newline="") as fd:
            originals = {r["Designator"]: r for r in csv.DictReader(fd)}
        vendor = folder / "PCBWay-BOM.csv"
        with vendor.open(newline="") as fd:
            groups = list(csv.DictReader(fd))
        mandatory = {"Designator", "Quantity", "MFG Part Number", "Manufacturer",
                     "Description", "Footprint", "Type (SMD/THT)", "Assembly Side"}
        seen = set()
        if not groups:
            raise ValueError(f"Missing vendor BOM: {board}")
        for item in groups:
            if not mandatory.issubset(item) or any(not item[k].strip() for k in mandatory):
                raise ValueError(f"Missing sourcing details: {board} {item}")
            refs = [r.strip() for r in item["Designator"].split(",")]
            if len(refs) != int(item["Quantity"]):
                raise ValueError(f"Quantity vs references mismatch: {board} {item}")
            for ref in refs:
                if ref in seen or ref not in originals:
                    raise ValueError(f"Duplicate/missing reference: {board} {ref}")
                original = originals[ref]
                if item["MFG Part Number"] != original["MPN"]:
                    raise ValueError(f"MPN differs from CAD BOM: {board} {ref}")
                if item["Assembly Side"] != {"front": "Top", "back": "Bottom"}[original["Side"]]:
                    raise ValueError(f"Incorrect assembly side: {board} {ref}")
                type_expected = "THT" if board == "digital" and ref == "J2" else "SMD"
                if item["Type (SMD/THT)"] != type_expected:
                    raise ValueError(f"Incorrect SMT/THT type: {board} {ref}")
                seen.add(ref)
        if seen != set(originals):
            raise ValueError(f"Missing fitted references in vendor BOM: {board}")
        files[prefix + "BOM.csv"] = vendor.read_bytes()
        files[prefix + "Centroid-mm.csv"] = (folder / "CPL.csv").read_bytes()
        docs = {p.name: p.read_bytes() for p in folder.glob("*.pdf")}
        docs["ASSEMBLY-NOTES.md"] = (ORDER / "TUNING-AND-ACCEPTANCE.md").read_bytes()
        docs["source-sha256.json"] = (folder / "source-sha256.json").read_bytes()
        docs["drill-map-PTH.pdf"] = (folder / "gerbers" / f"{board}-PTH-drl_map.pdf").read_bytes()
        docs["drill-map-NPTH.pdf"] = (folder / "gerbers" / f"{board}-NPTH-drl_map.pdf").read_bytes()
        docs["Board-and-assembly-specification.md"] = (ORDER / "README.md").read_bytes()
        files[prefix + "Assembly-details.zip"] = archive(docs)
    files["SHA256SUMS.json"] = (json.dumps({name: hashlib.sha256(data).hexdigest()
        for name, data in sorted(files.items())}, indent=2) + "\n").encode()
    return files


def verify(contents, expected):
    with ZipFile(io.BytesIO(contents)) as package:
        if sorted(package.namelist()) != sorted(expected):
            raise ValueError("Unexpected PCBWay upload kit contents")
        for name, data in expected.items():
            actual = package.read(name)
            if name.endswith(".zip"):
                with ZipFile(io.BytesIO(data)) as nested:
                    verify(actual, {n: nested.read(n) for n in nested.namelist()})
            elif actual != data:
                raise ValueError(f"Incorrect PCBWay upload file: {name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the published kit")
    args = parser.parse_args()
    result = build()
    if args.check:
        verify(KIT.read_bytes(), result)
        print("PCBWay upload kit matches both audited board packages")
    else:
        KIT.write_bytes(archive(result))
