"""Idempotent Rev B.3 legends and schematic-to-PCB metadata reconciliation."""
import json, subprocess, tempfile, xml.etree.ElementTree as ET
from pathlib import Path
import pcbnew as p
R=Path(__file__).resolve().parents[1]
def xy(x,y):return p.VECTOR2I(p.FromMM(x),p.FromMM(y))
for side in ('analog','digital'):
 folder=R/'hardware'/side;path=folder/f'{side}.kicad_pcb';b=p.LoadBoard(str(path));parts=json.loads((folder/'design.json').read_text());d={c['ref']:c for c in parts}
 with tempfile.TemporaryDirectory() as temp:
  netfile=Path(temp)/'net.xml';subprocess.run(['kicad-cli','sch','export','netlist','--format','kicadxml','-o',str(netfile),str(folder/f'{side}.kicad_sch')],check=True,stdout=subprocess.DEVNULL)
  nets={(n.attrib['ref'],n.attrib['pin']):net.attrib['name'] for net in ET.parse(netfile).findall('.//nets/net') for n in net.findall('node')}
 for f in b.GetFootprints():
  ref=f.GetReference()
  if ref not in d:continue
  ident=p.LIB_ID(*d[ref]['footprint'].split(':'));f.SetFPID(ident)
  for pad in f.Pads():
   net=nets.get((ref,pad.GetNumber()))
   if net:
    if not b.FindNet(net):b.Add(p.NETINFO_ITEM(b,net))
    pad.SetNet(b.FindNet(net))
 def text(s,x,y,layer=p.F_SilkS,size=.8):
  t=p.PCB_TEXT(b);t.SetText(s);t.SetPosition(xy(x,y));t.SetLayer(layer);t.SetTextSize(xy(size,size));t.SetTextThickness(p.FromMM(.12));t.SetMirrored(layer==p.B_SilkS);b.Add(t)
 if side=='analog':
  for dr in list(b.GetDrawings()):
   if isinstance(dr,p.PCB_TEXT):b.RemoveNative(dr)
  short={'U1':'3V3 LDO','U2':'BOOST','U3':'SiPM','U4':'TRIGGER','U5':'OVP','U10':'OPA2320','RV1':'10k TRIM','SW1':'GAIN','TP1':'BIAS','TP2':'RAW','TP3':'THRESH','TP4':'EVENT','TP5':'GND','TP6':'3V3','TP7':'AMP','TP8':'BASE','TP9':'AMP VCC','J1':'HEAD LINK'}
  cells=[(x,y) for x in (9,24,40,56,71) for y in [6+2.2*i for i in range(21)] if not (15<=x<=40 and 14<=y<=32)]
  for c,(x,y) in zip(parts,cells):
   val=short.get(c['ref'],c['value'].split()[0].replace('uF','u').replace('nF','n').replace('pF','p'))
   text(c['ref']+' '+val,x,y-1 if c['ref']=='R6' else y)
  assert len(cells)>=len(parts)
  text('ANALOG B.3 | LOW-ENERGY PROTOTYPE',40,52)
  text('Ryan Susman | github.com/darkmatter2222',40,55)
  text('/esp32-scintillation-counter | NO CALIBRATED keV',40,57)
  text('RV1 THRESH: LOWER = MORE COUNTS',28,46,p.B_SilkS,.8)
  text('SW1: 1-2 = 11x | 2-3 = 21x',18,51,p.B_SilkS,.8)
  text('TP7 AMP',6,20,p.B_SilkS)
  text('TP8 BASE',33,18,p.B_SilkS)
  text('1 GND  2 +5V  3 EVENT  4 BIAS_MON  5 GND',50,58,p.B_SilkS)
  # Component IDs next to bodies; legend carries values on opposite face.
  for f in b.GetFootprints():
   if f.GetReference() not in d:continue
   f.Reference().SetVisible(True);f.Reference().SetTextSize(xy(.8,.8));f.Reference().SetTextThickness(p.FromMM(.12))
   f.Reference().SetLayer(p.B_SilkS if f.GetLayer()==p.B_Cu else p.F_SilkS)
   f.Reference().SetMirrored(f.GetLayer()==p.B_Cu)
   f.Reference().SetPosition(xy(p.ToMM(f.GetPosition().x),p.ToMM(f.GetPosition().y)-2.4));f.Reference().SetTextAngle(p.EDA_ANGLE(0,p.DEGREES_T))
   # Front SiPM label must not cross its sensitive face.
   if f.GetReference() in ('U3','TP7'):f.Reference().SetVisible(False)
   overrides={'J1':(65,45),'R16':(19,43.5),'C8':(65,33),'RV1':(19,32.5),'TP3':(27,38),'R22':(26,4.5),'R21':(23,10),'C15':(34,11),'U10':(18,13.5),'L1':(68,7),'R23':(27,2),'C16':(12,10),'R20':(27,10),'R28':(29,12.2),'R27':(34,7)}
   if f.GetReference() in overrides:f.Reference().SetPosition(xy(*overrides[f.GetReference()]))
 p.ZONE_FILLER(b).Fill(b.Zones());p.SaveBoard(str(path),b)
