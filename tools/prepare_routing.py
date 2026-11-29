"""Route critical analog nets first, reserve inner layers for ground planes.
Export two-layer DSN; after SES import restore four layers and fill ground.
"""
import pcbnew as p
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def xy(x,y):return p.VECTOR2I(p.FromMM(x),p.FromMM(y))
for name in ['analog','digital']:
 path=R/f'hardware/{name}/{name}.kicad_pcb';b=p.LoadBoard(str(path));b.SetCopperLayerCount(2)
 pads={(f.GetReference(),v.GetNumber()):v for f in b.GetFootprints() for v in f.Pads()}
 def track(net,points,layer=p.B_Cu,width=.25):
  for a,z in zip(points,points[1:]):
   t=p.PCB_TRACK(b);t.SetStart(xy(*a));t.SetEnd(xy(*z));t.SetWidth(p.FromMM(width));t.SetLayer(layer);t.SetNetCode(b.FindNet('/'+net).GetNetCode());t.SetLocked(True);b.Add(t)
 def via(net,x,y):
  v=p.PCB_VIA(b);v.SetPosition(xy(x,y));v.SetWidth(p.FromMM(.6));v.SetDrill(p.FromMM(.3));v.SetViaType(p.VIATYPE_THROUGH);v.SetLayerPair(p.F_Cu,p.B_Cu);v.SetNetCode(b.FindNet('/'+net).GetNetCode());v.SetLocked(True);b.Add(v)
 if name=='analog':
  track('SW',[(63.1375,14.95),(65,14.95),(66.6,13.35),(66.6,11)],width=.4)
  track('SW',[(65,14.95),(65,16.05),(66.95,18)],width=.4)
  track('GND',[(60.8625,14),(60.8625,14.95)],width=.3)
  track('FB',[(60.8625,13.05),(59,13.05),(58,12.05),(55.175,12.05),(55.175,14)])
  track('FB',[(55.175,14),(51.825,14)])
  # Sensor access vias outside package outline: no exposed copper under paddle.
  track('RAW',[(25.15,26.0),(25.2,27.1)],p.F_Cu);via('RAW',25.2,27.1)
  track('RAW',[(25.2,27.1),(25.2,28),(27.825,28),(27.825,27)])
  track('RAW',[(25.2,27.1),(24.6,26.5),(24.6,25.775),(23.825,25)])
  track('SENSE',[(22.175,25),(21,25),(20.05,25.95),(19.1375,25.95)])
  track('SENSE',[(21,25),(21,22),(20.6,21.6),(20.6,19)])
  track('SENSE',[(20.6,19),(17.4,19)])
  track('BIAS',[(30.85,20.0),(30.8,18.9)],p.F_Cu);via('BIAS',30.8,18.9)
  # F.Cu keepout over center paddle; vias kept clear of full package by rule area.
  for layer,lo,hi,notracks in [(p.F_Cu,(25.9,20.9),(30.1,25.1),True)]:
   z=p.ZONE(b);z.SetLayer(layer);z.SetIsRuleArea(True);z.SetDoNotAllowTracks(notracks);z.SetDoNotAllowVias(True);z.SetDoNotAllowCopperPour(True);o=z.Outline();o.NewOutline()
   for x,y in [(lo[0],lo[1]),(hi[0],lo[1]),(hi[0],hi[1]),(lo[0],hi[1])]:o.Append(p.FromMM(x),p.FromMM(y))
   b.Add(z)
 p.SaveBoard(str(path),b);p.ExportSpecctraDSN(b,'/tmp/'+name+'.dsn')
