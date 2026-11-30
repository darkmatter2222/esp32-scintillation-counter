"""Build the two PCBWay upload sets from the audited manufacturing outputs."""
import argparse
import csv
import io
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
ORDER = ROOT / "manufacturing/pcbway/revB3"
KIT = ORDER.parent / "Rev-B3-ENGINEERING-REVIEW.zip"
GUIDE = """B.3 ENGINEERING REVIEW ONLY - SAFETY HOLD - DO NOT FABRICATE OR POPULATE.
See docs/revB3-protection.md for unresolved gates. The following describes file
mapping for review/quoting only, not an approved order.

Extract this ZIP once. Create two separate PCB + Assembly inquiries.
Use the Gerbers, BOM, Centroid, and Assembly-details files from the same folder
in PCBWay's Gerber, BOM, pick-and-place, and other assembly files fields.

Analog-B3: 80 x 60 mm, double-sided component population.
Digital-B3: 60 x 60 mm, front SMT plus front through-hole OLED socket.
Both: 4-layer FR-4, 1.6 mm, ENIG, 1 oz outer copper, opaque mask, white legend,
tented vias. Request turnkey parts sourcing and board population. Quote matching
quantities of the two boards. Each BOM quantity is per board.

Ship populated boards. Owner supplies the straight-through PH-5 cable, OLED,
crystal, optical coupling and enclosure, and installs firmware. Ask for a separate quote for the electrical acceptance and initial threshold
adjustment in docs/revB3-protection.md. Owner performs final optical calibration.
Engineering first article. Physical startup and optical performance are unverified.
"""


def archive(files):
    data = io.BytesIO()
    with ZipFile(data, "w") as output:
        for name, content in sorted(files.items()):
            output.writestr(ZipInfo(name), content, compress_type=ZIP_DEFLATED)
    return data.getvalue()


def build(review=False):
    import json
    status = json.loads((ROOT / "verification/revB3/safety-status.json").read_text())
    if status["status"] != "RELEASED" and not review:
        raise RuntimeError("B.3 SAFETY HOLD: ordering packages withdrawn; see docs/revB3-protection.md")
    files = {"START-HERE.txt": GUIDE.encode()}
    for board, revision in (("analog", "Analog-B3"), ("digital", "Digital-B3")):
        folder = ORDER / board
        prefix = f"{revision}/{revision}-"
        layers = ("gtl", "g1", "g2", "gbl", "gts", "gbs", "gto", "gbo", "gtp", "gbp", "gm1", "drl")
        plots = {p.name: p.read_bytes() for p in (folder / "gerbers").iterdir()
                 if p.suffix[1:] in layers}
        extensions = {Path(name).suffix[1:] for name in plots}
        if extensions != set(layers) or len(plots) != 13:
            raise ValueError(f"Incomplete fabrication plots for {board}")
        files[prefix + "Gerbers.zip"] = archive(plots)
        with (folder / "BOM.csv").open(newline="") as source:
            rows = csv.DictReader(source)
            data = io.StringIO(newline="")
            writer = csv.writer(data,lineterminator="\n")
            writer.writerow(["Designator", "Quantity", "Manufacturer Part Number", "Value", "Package", "Side"])
            for row in rows:
                writer.writerow([row[k] for k in ("Designator", "Quantity", "MPN", "Value", "Footprint", "Side")])
        files[prefix + "BOM.csv"] = data.getvalue().encode()
        files[prefix + "Centroid-mm.csv"] = (folder / "CPL.csv").read_bytes()
        docs = {p.name: p.read_bytes() for p in folder.glob("*.pdf")}
        docs["TUNING-AND-ACCEPTANCE.md"] = (ORDER / "TUNING-AND-ACCEPTANCE.md").read_bytes()
        docs["Board-and-assembly-specification.md"] = (ORDER / "README.md").read_bytes()
        files[prefix + "Assembly-details.zip"] = archive(docs)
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
    parser.add_argument("--review", action="store_true", help="explicitly generate/check a HOLD-marked review archive")
    args = parser.parse_args()
    result = build(review=args.review)
    if args.check:
        verify(KIT.read_bytes(), result)
        print("PCBWay upload kit matches both audited board packages")
    else:
        KIT.write_bytes(archive(result))
