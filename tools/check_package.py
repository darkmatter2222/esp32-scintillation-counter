"""Cross-check the published first-article ZIP against the editable design and firmware."""
import csv
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

from package_pcbway_upload import KIT, build, verify

ROOT = Path(__file__).resolve().parents[1]
ORDER = ROOT / "manufacturing/pcbway/revB2"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_archive(path, files):
    with ZipFile(path) as archive:
        assert len(archive.namelist()) == len(files), path
        for name, expected in files.items():
            assert archive.read(name) == expected.read_bytes(), (path, name)


def rows(path):
    with path.open(newline="") as file:
        return list(csv.DictReader(file))


for board in ("analog", "digital"):
    folder = ORDER / board
    sources = ROOT / "hardware" / board
    design = {part["ref"]: part for part in json.loads((sources / "design.json").read_text())}
    fitted = {ref for ref in design if not ref.startswith("TP")}
    bom = rows(folder / "BOM.csv")
    placements = rows(folder / "CPL.csv")
    assert len(bom) == len(placements) == len(fitted)
    assert {p["Designator"] for p in bom} == {p["Ref"] for p in placements} == fitted
    for row in bom:
        part = design[row["Designator"]]
        assert (row["MPN"], row["Footprint"], row["Value"], row["Side"]) == (
            part["mpn"], part["footprint"], part["value"], part["side"])
    for row in placements:
        part = design[row["Ref"]]
        assert row["Side"] == {"front": "top", "back": "bottom"}[part["side"]]
        assert row["Val"] == part["value"]
        assert abs(float(row["PosX"]) - part["pos"][0]) < .001
        assert abs(float(row["PosY"]) + part["pos"][1]) < .001
    for name, checksum in json.loads((folder / "source-sha256.json").read_text()).items():
        assert digest(ROOT / name) == checksum, name
    verify_archive(folder / "gerbers.zip", {p.name:p for p in (folder / "gerbers").iterdir()})
    print(f"{board}: {len(fitted)} BOM/placement rows and Gerber files match")

firmware = ROOT / "firmware/dist/revB"
manifest = json.loads((firmware / "manifest.json").read_text())
assert manifest["flash_files"] == {"0x0":"bootloader.bin", "0x8000":"partitions.bin", "0x10000":"firmware.bin"}
for name, checksum in manifest["source_sha256"].items():
    assert digest(ROOT / name) == checksum, name
for name, checksum in manifest["sha256"].items():
    assert digest(firmware / name) == checksum, name
assert (ORDER / "revB-firmware.zip").read_bytes() == (firmware.parent / "revB-firmware.zip").read_bytes()
with ZipFile(ORDER / "revB-firmware.zip") as archive:
    assert {Path(n).name for n in archive.namelist()} == {p.name for p in firmware.iterdir()}
    for name in archive.namelist():
        assert archive.read(name) == (firmware / Path(name).name).read_bytes()

files = {str(p.relative_to(ORDER)):p for p in ORDER.rglob("*") if p.is_file()}
verify_archive(ORDER.parent / "revB2-first-article.zip", files)
expected = json.loads(files.pop("SHA256SUMS.json").read_text())
assert expected == {name:digest(p) for name,p in files.items()}
print("Firmware binaries, source manifests and complete order archive match")

verify(KIT.read_bytes(), build())
print("PCBWay upload kit matches the audited sources")
