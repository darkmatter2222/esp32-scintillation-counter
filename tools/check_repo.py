"""Check current B.3 source/model/host consistency. Does not establish physical qualification."""
import csv,json,re,subprocess,sys,tempfile
from pathlib import Path
R=Path(__file__).resolve().parents[1]
for side in ['analog','digital']:
 parts={x['ref']:x for x in json.loads((R/f'hardware/{side}/design.json').read_text())}
 with (R/f'bom/revB3-{side}.csv').open() as f:rows=list(csv.DictReader(f))
 assert {r['Designator'] for r in rows}==set(parts)
 for row in rows:
  part=parts[row['Designator']]
  for key,source in [('Value','value'),('MPN','mpn'),('Footprint','footprint'),('Side','side')]:assert row[key]==part[source],(side,row['Designator'],key)
for name in ['README.md','firmware/README.md','hardware/analog/README.md','hardware/digital/README.md','manufacturing/pcbway/README.md','docs/revB3-protection.md','verification/revB3/README.md']:
 p=R/name
 for target in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if '://' in target or target.startswith('#'):continue
  assert (p.parent/target.split('#')[0]).exists(),(name,target)
subprocess.run([sys.executable,str(R/'tools/check_firmware.py')],check=True)
for name in ['safety_audit.py','bias_corners.py','front_end.py','test_compare_source.py']:
 subprocess.run([sys.executable,str(R/'verification/revB3'/name)],check=True)
with tempfile.TemporaryDirectory() as td:
 for name in ['health','rates']:
  out=str(Path(td)/name)
  subprocess.run(['cc','-std=c11','-Wall','-Wextra','-Werror','-I'+str(R/'firmware/include'),str(R/f'firmware/test/{name}_test.c'),'-o',out],check=True)
  subprocess.run([out],check=True)
print('PASS B.3 sources, links, bounded models and native firmware tests. Physical performance remains unmeasured.')
