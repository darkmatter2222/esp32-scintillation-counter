"""Validate the B.3 prototype order package; not physical qualification."""
import csv,hashlib,json
from pathlib import Path
from zipfile import ZipFile
from package_pcbway_upload import KIT,build,verify
R=Path(__file__).resolve().parents[1];O=R/'manufacturing/pcbway/revB3'
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):
 with p.open(newline='') as f:return list(csv.DictReader(f))
for side in ['analog','digital']:
 folder=O/side;design={p['ref']:p for p in json.loads((R/f'hardware/{side}/design.json').read_text())};fitted={ref for ref in design if not ref.startswith('TP')};bom=rows(folder/'BOM.csv');cpl=rows(folder/'CPL.csv')
 assert {r['Designator'] for r in bom}=={r['Ref'] for r in cpl}==fitted
 assert len(bom)==len(cpl)==len(fitted)
 for row in bom:
  d=design[row['Designator']]
  for key,source in [('MPN','mpn'),('Footprint','footprint'),('Value','value'),('Side','side')]:assert row[key]==d[source]
 for row in cpl:
  d=design[row['Ref']];assert row['Val']==d['value'];assert row['Side']=={'front':'top','back':'bottom'}[d['side']]
  assert abs(float(row['PosX'])-d['pos'][0])<.001 and abs(float(row['PosY'])+d['pos'][1])<.001
  assert abs((float(row['Rot'])-d['pos'][2]+180)%360-180)<.001
  assert row['Package']==d['footprint'].split(':',1)[1]
 for row in bom: assert row['Quantity']=='1'
 for name,sha in json.loads((folder/'source-sha256.json').read_text()).items():assert digest(R/name)==sha,name
 with ZipFile(folder/'gerbers.zip') as z:
  assert set(z.namelist())=={p.name for p in (folder/'gerbers').iterdir()}
  for p in (folder/'gerbers').iterdir():assert z.read(p.name)==p.read_bytes()
 for name in ['drc','erc']:
  report=(R/f'verification/revB3/{side}-{name}.txt').read_text()
  assert ('Found 0 DRC violations' in report and 'Found 0 unconnected pads' in report) if name=='drc' else 'ERC messages: 0' in report
 print(side,len(fitted),'assembly items: values, MPNs, placement, source hashes and plots match')
verify(KIT.read_bytes(),build())
manifest=json.loads((O/'SHA256SUMS.json').read_text())
assert manifest=={str(p.relative_to(O)):digest(p) for p in sorted(O.rglob('*')) if p.is_file() and p.name!='SHA256SUMS.json'}
print('PASS prototype ordering package, including rotations and complete source provenance.')
