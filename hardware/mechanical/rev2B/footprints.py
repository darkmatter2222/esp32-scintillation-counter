import json,sys,pcbnew as p
from pathlib import Path
out={}
for name in ['analog','digital']:
 b=p.LoadBoard(str(Path(__file__).resolve().parents[2]/name/(name+'.kicad_pcb')));out[name]=[]
 for f in b.GetFootprints():
  pos=f.GetPosition();pads=[]
  for a in f.Pads():
   v=a.GetPosition(); s=a.GetSize();pads.append([v.x/1e6,v.y/1e6,s.x/1e6,s.y/1e6])
  out[name].append([f.GetReference(),pos.x/1e6,pos.y/1e6,pads])
(Path(sys.argv[1])/'pcb.json').write_text(json.dumps(out))
