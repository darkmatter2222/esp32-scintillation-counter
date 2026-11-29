"""Compare every fitted PCB pad against schematic netlist and BOM. /usr/bin/python3."""
import subprocess,tempfile,xml.etree.ElementTree as E,csv
from pathlib import Path
import pcbnew as p
R=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as td:
 for side in ['analog','digital']:
  path=R/f'hardware/{side}/{side}';out=Path(td)/'net.xml'
  subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','-o',str(out),str(path)+'.kicad_sch'],check=True)
  tree=E.parse(out);nets={(n.get('ref'),n.get('pin')):net.get('name') for net in tree.findall('.//nets/net') for n in net.findall('node')}
  b=p.LoadBoard(str(path)+'.kicad_pcb');refs=set()
  for f in b.GetFootprints():
   ref=f.GetReference()
   if ref.startswith('H'):continue
   refs.add(ref)
   for pad in f.Pads():
    if pad.GetNumber() in ['', 'MP']:continue
    want=nets.get((ref,pad.GetNumber()),'');got=pad.GetNetname()
    if want.startswith('unconnected-'):want=''
    assert want==got,(side,ref,pad.GetNumber(),want,got)
  bom={x['Designator'] for x in csv.DictReader(open(R/f'bom/revB-{side}.csv'))}
  assert refs==bom,(refs^bom)
  assert b.GetCopperLayerCount()==4
  assert len(list(b.GetTracks()))>100
  print(side,': all fitted pads agree with schematic;',len(refs),'BOM placements; four layers')
