"""Add readable front/back part legends and functional labels after routing."""
from pathlib import Path
import json,pcbnew as p
R=Path(__file__).resolve().parents[1]
def xy(x,y):return p.VECTOR2I(p.FromMM(x),p.FromMM(y))
for name in ['analog','digital']:
 path=R/f'hardware/{name}/{name}.kicad_pcb';b=p.LoadBoard(str(path));a=json.loads((R/f'hardware/{name}/design.json').read_text())
 def text(s,x,y,layer,size=.8):
  t=p.PCB_TEXT(b);t.SetText(s);t.SetPosition(xy(x,y));t.SetLayer(layer);t.SetTextSize(xy(size,size));t.SetTextThickness(p.FromMM(.12));t.SetMirrored(layer==p.B_SilkS);b.Add(t)
 short={'U1':'3V3 LDO','U2':'BIAS BOOST','U3':'SiPM 60035','U4':'TLV3201','U5':'OVP 28V','Q1':'OVP STOP','J1':'HEAD LINK','D1':'REVERSE','D2':'BOOST DIODE','D3':'CLAMP +','D4':'CLAMP -','RV1':'THRESHOLD'} if name=='analog' else {'U1':'XIAO S3','U2':'HEAD LIMIT','U3':'OLED LIMIT','J1':'HEAD LINK','J2':'OLED SOCKET','F1':'100mA PTC'}
 for i,c in enumerate(a):
  val=short.get(c['ref'],c['value'].replace(' 0.1%','').replace(' 16V','').replace(' 10V','').replace(' 50V','/50V').replace(' 1W','/1W').replace('100nF','100n').replace('uF','u'))
  if name=='analog':
   if i<42:x,y=49.5+(i//14)*11.3,5+(i%14)*2.7
   else:x,y=10+(i-42)%4*19,42+(i-42)//4*3
   layer=p.F_SilkS
  else:x,y=10+(i//8)*20,10+(i%8)*4;layer=p.B_SilkS
  text(c['ref']+' '+val,x,y,layer)
 # Label testpoint meaning in assembly legend, and diode terminal letters on silk.
 for f in b.GetFootprints():
  if f.GetReference().startswith('D'):
   for pad in f.Pads():
    x,y=p.ToMM(pad.GetPosition().x),p.ToMM(pad.GetPosition().y)
    text('K' if pad.GetNumber()=='1' else 'A',x,y+1.6,f.GetLayer()==p.B_Cu and p.B_SilkS or p.F_SilkS)
 p.ZONE_FILLER(b).Fill(b.Zones());p.SaveBoard(str(path),b)
