"""Check the distributed retrofit meshes, matched PCBWay files and firmware hashes."""
from collections import Counter
import csv
import hashlib
import io
import json
from pathlib import Path
import struct
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[2]


def records(data):
    return list(csv.DictReader(io.StringIO(data.decode())))


def check_mesh(data):
    triangles = struct.unpack_from('<I', data, 80)[0]
    assert len(data) == 84 + triangles * 50 and triangles > 0
    edges = Counter()
    vertices = []
    for face in range(triangles):
        points = struct.unpack_from('<9f', data, 96 + 50 * face)
        a, b, c = (tuple(round(v, 4) for v in points[i:i+3]) for i in (0, 3, 6))
        vertices.extend([a, b, c])
        for e in ((a, b), (b, c), (c, a)):
            edges[tuple(sorted(e))] += 1
    assert set(edges.values()) == {2}, 'unmatched or nonmanifold mesh edge'
    return tuple(round(max(q) - min(q), 2) for q in zip(*vertices))


def main():
    mech = ROOT / 'hardware/mechanical/rev2A'
    with ZipFile(mech / 'fit-check-STLs.zip') as kit:
        assert set(kit.namelist()) == {'cup.stl', 'plate.stl', 'hood.stl', 'template.stl', 'carrier.stl'}
        sizes = {p:check_mesh(kit.read(p)) for p in kit.namelist()}
        assert sizes['template.stl'] == (194, 108, .8), sizes
    print('Closed print meshes and transfer template dimensions verified')
    folder = ROOT / 'manufacturing/pcbway'
    with ZipFile(folder / 'PCBWay-upload-kit.zip') as original, ZipFile(folder / 'Rev-2A-PCBWay.zip') as kit:
        assert set(kit.namelist()) == set(original.namelist())
        for name, count in [('Analog-B1', 49), ('Digital-B', 20)]:
            prefix = name + '/' + name + '-'
            bom = records(kit.read(prefix+'BOM.csv'))
            cpl = records(kit.read(prefix+'Centroid-mm.csv'))
            assert len(bom) == len(cpl) == count
            assert {r['Designator'] for r in bom} == {r['Ref'] for r in cpl}
            for suffix in ['BOM.csv','Centroid-mm.csv','Gerbers.zip']:
                assert kit.read(prefix+suffix) == original.read(prefix+suffix)
            with ZipFile(io.BytesIO(kit.read(prefix+'Gerbers.zip'))) as g:
                assert g.testzip() is None and len(g.namelist()) == 13
            with ZipFile(io.BytesIO(kit.read(prefix+'Assembly-details.zip'))) as a, ZipFile(io.BytesIO(original.read(prefix+'Assembly-details.zip'))) as b:
                for file in ['assembly-F.pdf','assembly-B.pdf','schematic.pdf']:
                    assert a.read(file) == b.read(file) and a.read(file).startswith(b'%PDF')
        print('Both board packages match verified hardware; 49 + 20 placement references')
    with ZipFile(ROOT / 'firmware/dist/revB-firmware.zip') as firmware:
        manifest = json.loads(firmware.read('manifest.json'))
        for name, expected in manifest['sha256'].items():
            assert hashlib.sha256(firmware.read(name)).hexdigest() == expected
    print('Firmware payload hashes verified')


if __name__ == '__main__':
    main()
