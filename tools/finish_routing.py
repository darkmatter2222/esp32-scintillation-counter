"""Import /tmp/{board}.ses, restore four copper layers, fill ground planes.
Run only on the matching prepared placement; final DRC is mandatory.
"""
import pcbnew as p
from pathlib import Path
R=Path(__file__).resolve().parents[1]
for name,w in [('analog',80),('digital',60)]:
 path=R/f'hardware/{name}/{name}.kicad_pcb';b=p.LoadBoard(str(path));assert p.ImportSpecctraSES(b,'/tmp/'+name+'.ses')
 b.SetCopperLayerCount(4)
 for layer in [p.In1_Cu,p.In2_Cu,p.B_Cu]:
  z=p.ZONE(b);z.SetLayer(layer);z.SetNetCode(b.FindNet('/GND').GetNetCode());z.SetLocalClearance(p.FromMM(.25));z.SetThermalReliefGap(p.FromMM(.25));z.SetThermalReliefSpokeWidth(p.FromMM(.3));z.SetPadConnection(p.ZONE_CONNECTION_FULL if layer in [p.In1_Cu,p.In2_Cu] else p.ZONE_CONNECTION_THERMAL);z.SetMinThickness(p.FromMM(.2));o=z.Outline();o.NewOutline()
  for x,y in [(0.5,.5),(w-.5,.5),(w-.5,59.5),(.5,59.5)]:o.Append(p.FromMM(x),p.FromMM(y))
  b.Add(z)
 p.ZONE_FILLER(b).Fill(b.Zones());p.SaveBoard(str(path),b)
 print(name,len(list(b.GetTracks())),'tracks/vias')
