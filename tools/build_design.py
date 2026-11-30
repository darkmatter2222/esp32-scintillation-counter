"""Rebuild schematics and UNROUTED placement from reviewed design.json. KiCad 9.
Run /usr/bin/python3 tools/build_design.py. Do not overwrite routed boards casually.
Hand routing / autorouter session is a separate step; final boards are authoritative.
"""
import json,csv,uuid,argparse
from pathlib import Path
import pcbnew as p
ROOT=Path(__file__).resolve().parents[1]
def uid(s):return str(uuid.uuid5(uuid.NAMESPACE_URL,'scint-revB/'+s))
def q(s):return json.dumps(str(s))
def mm(x,y):return p.VECTOR2I(p.FromMM(x),p.FromMM(y))
def txt(b,s,x,y,layer,size=.8):
 t=p.PCB_TEXT(b);t.SetText(s);t.SetPosition(mm(x,y));t.SetLayer(layer);t.SetTextSize(mm(max(size,.8),max(size,.8)));t.SetTextThickness(p.FromMM(.12));t.SetMirrored(layer==p.B_SilkS);b.Add(t);return t
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--schematic-only',action='store_true',help='Preserve routed boards; export schematic, symbols and BOM only')
args=parser.parse_args()
for side in ['analog','digital']:
 folder=ROOT/'hardware'/side;a=json.loads((folder/'design.json').read_text())
 for c in a:
  for v in c['pins'].values():
   if v[1] and v[1].startswith('unconnected-'):v[1]=None
 (folder/'design.json').write_text(json.dumps(a,indent=2)+'\n')
 lib=[];instances=[];wires=[];schid=uid(side)
 # Explicit off-board/through-passive power sources. No flags on signal inputs.
 flags=['GND','HEAD_5V','VIN_PROT','QUIET_3V3','AMP_VCC'] if side=='analog' else ['GND','FUSED_5V']
 schema=a+[dict(ref='#FLG'+str(i+1),value='PWR_FLAG',footprint='',mpn='',pins={'1':['SOURCE',net,'power_out']}) for i,net in enumerate(flags)]
 for i,c in enumerate(schema):
  ref=c['ref'];key='B_'+ref.replace('#','');x=20.32+(i%7)*76.2;y=25.4+(i//7)*43.18;n=len(c['pins']);sid=uid(side+ref)
  props=f'(property "Reference" {q(ref)} (at 0 3 0)(effects(font(size 1 1))))(property "Value" {q(c["value"])} (at 0 6 0)(effects(font(size 1 1))))'
  pins=''.join(f'(pin {v[2]} line (at 10.16 {-2.54*j:.2f} 180)(length 2.54)(name {q(v[0])}(effects(font(size .9 .9))))(number {q(pin)}(effects(font(size .9 .9)))))' for j,(pin,v) in enumerate(c['pins'].items(),1))
  lib.append(f'(symbol "DraftCircuits:{key}"(pin_names(offset .7))(in_bom {"no" if ref.startswith("TP") else "yes"})(on_board yes){props}(symbol "{key}_0_1"(rectangle(start -8.89 0)(end 7.62 {-2.54*(n+1):.2f})(stroke(width .254)(type default))(fill(type background))))(symbol "{key}_1_1"{pins}))')
  instances.append(f'(symbol(lib_id "DraftCircuits:{key}")(at {x} {y} 0)(unit 1)(in_bom {"no" if ref.startswith(("#","TP")) else "yes"})(on_board {"no" if ref.startswith("#") else "yes"})(dnp no)(uuid {sid})(property "Reference" {q(ref)}(at {x} {y-4} 0)(effects(font(size 1 1))))(property "Value" {q(c["value"])}(at {x} {y-1.5} 0)(effects(font(size 1 1))))(property "Footprint" {q(c["footprint"])}(at {x} {y} 0)(effects(font(size 1 1))(hide yes)))(property "MPN" {q(c["mpn"])}(at {x} {y} 0)(effects(font(size 1 1))(hide yes)))(instances(project {q(side)}(path "/{schid}"(reference {q(ref)})(unit 1)))))')
  for j,(pin,v) in enumerate(c['pins'].items(),1):
   xx=x+10.16;yy=y+2.54*j;net=v[1]
   if net is None:wires.append(f'(no_connect(at {xx:.2f} {yy:.2f})(uuid {uid(side+ref+pin+"nc")}))')
   else:wires.append(f'(wire(pts(xy {xx:.2f} {yy:.2f})(xy {xx+5.08:.2f} {yy:.2f}))(stroke(width 0)(type default))(uuid {uid(side+ref+pin+"wire")}))(label {q(net)}(at {xx+5.08:.2f} {yy:.2f} 0)(effects(font(size .9 .9))(justify left bottom))(uuid {uid(side+ref+pin+"label")}))')
 (folder/(side+'.kicad_sch')).write_text(f'(kicad_sch(version 20250114)(generator eeschema)(uuid {schid})(paper "A1")(title_block(title "{side.upper()} Rev B.3 - adjustable low-energy prototype")(rev "B.3 engineering")(comment 1 "Named nets connect; physical qualification pending"))(lib_symbols'+''.join(lib)+')'+''.join(instances+wires)+'(sheet_instances(path "/"(page "1"))))')
 (folder/'DraftCircuits.kicad_sym').write_text('(kicad_symbol_lib(version 20231120)(generator kicad_symbol_editor)'+''.join(s.replace('DraftCircuits:','') for s in lib)+')')
 with open(ROOT/f'bom/revB3-{side}.csv','w') as out:
  writer=csv.writer(out,lineterminator="\n");writer.writerow(['Designator','Value','MPN','Footprint','Quantity','Side','Material allowance USD','Assembly'])
  for c in a:writer.writerow([c['ref'],c['value'],c['mpn'],c['footprint'],1,c['side'],c['cost'],'PCB feature - no part' if c['ref'].startswith('TP') else 'FIT'])
 if args.schematic_only:continue
 b=p.BOARD();b.SetCopperLayerCount(4);b.SetBoardThickness(p.FromMM(1.6)) if hasattr(b,'SetBoardThickness') else None
 nets={}
 for net in sorted({v[1] for c in a for v in c['pins'].values() if v[1]}):
  ni=p.NETINFO_ITEM(b,'/'+net);b.Add(ni);nets[net]=ni
 w,h=(80,60) if side=='analog' else (60,60)
 for st,en in [((0,0),(w,0)),((w,0),(w,h)),((w,h),(0,h)),((0,h),(0,0))]:
  s=p.PCB_SHAPE();s.SetShape(p.SHAPE_T_SEGMENT);s.SetStart(mm(*st));s.SetEnd(mm(*en));s.SetLayer(p.Edge_Cuts);s.SetWidth(p.FromMM(.05));b.Add(s)
 for i,(x,y) in enumerate([(4,4),(w-4,4),(4,h-4),(w-4,h-4)],1):
  f=p.FootprintLoad('/usr/share/kicad/footprints/MountingHole.pretty','MountingHole_3.2mm_M3');f.SetReference('H'+str(i));f.SetPosition(mm(x,y));f.Reference().SetVisible(False);f.Value().SetVisible(False);b.Add(f)
 for c in a:
  libname,fp=c['footprint'].split(':');path=folder/(libname+'.pretty') if libname=='Draft' else Path('/usr/share/kicad/footprints')/(libname+'.pretty')
  f=p.FootprintLoad(str(path),fp)
  if not f:raise RuntimeError(c)
  f.SetReference(c['ref']);f.SetValue(c['value']);f.SetPath(p.KIID_PATH('/'+schid+'/'+uid(side+c['ref'])))
  x,y,rot=c['pos'];f.SetPosition(mm(x,y));b.Add(f)
  if c['side']=='back':f.Flip(mm(x,y),False)
  f.SetOrientationDegrees(rot)
  for pad in f.Pads():
   v=c['pins'].get(pad.GetNumber())
   if v and v[1]:pad.SetNet(nets[v[1]])
  layer=p.B_SilkS if c['side']=='back' else p.F_SilkS
  f.Reference().SetVisible(False);f.Value().SetVisible(False)
  # Names/values in fabrication layer, physical silk reference clear of body.
  f.Value().SetVisible(True)
  labelpos={'C8':(62,35),'U1':(60,40.8),'J1':(65,45)} if side=='analog' else {'J1':(13,43)}
  lx,ly=labelpos.get(c['ref'],(x,y-2.2 if c['ref'] not in ['J1','U1','U3','L1','RV1'] else y-4))
  txt(b,c['ref'],lx,ly,layer,.8)
 # OLED module outline and mounting holes, nominal manufacturer drawing, front-facing.
 if side=='digital':
  for i,(x,y) in enumerate([(18.25,28),(41.75,28),(18.25,51.8),(41.75,51.8)],5):
   f=p.FootprintLoad('/usr/share/kicad/footprints/MountingHole.pretty','MountingHole_2.2mm_M2');f.SetReference('H'+str(i));f.SetPosition(mm(x,y));f.Reference().SetVisible(False);f.Value().SetVisible(False);b.Add(f)
  for st,en in [((16.25,26),(43.75,26)),((43.75,26),(43.75,53.8)),((43.75,53.8),(16.25,53.8)),((16.25,53.8),(16.25,26))]:
   s=p.PCB_SHAPE();s.SetShape(p.SHAPE_T_SEGMENT);s.SetStart(mm(*st));s.SetEnd(mm(*en));s.SetLayer(p.Dwgs_User);s.SetWidth(p.FromMM(.15));b.Add(s)
  txt(b,'OLED: GND  3V3  SCL  SDA',30,32,p.F_SilkS,.7)
  txt(b,'USB-C 5V / FLASH',30,2,p.B_SilkS,1)
  txt(b,'OLED 27.5 x 27.8 | NO HOT PLUG',30,49,p.B_SilkS,.75)
 else:
  txt(b,'U3 MICROFC-60035 | OPTICAL FACE',28,15,p.F_SilkS,.8)
  txt(b,'1 A     2 FAST-NC',28,29,p.F_SilkS,.7)
  txt(b,'4 NC     3 K +BIAS',28,18,p.F_SilkS,.7)
  txt(b,'BIAS ~27V | TEST BEFORE OPTICAL ASSEMBLY',40,49,p.F_SilkS,.85)
 txt(b,'1 GND  2 +5V  3 EVENT  4 BIAS/11  5 GND',w/2, h-10 if side=="digital" else h-7,p.B_SilkS,.75)
 txt(b,'Ryan Susman | In collaboration with Astra',w/2,h-4,p.F_SilkS,.8)
 txt(b,'github.com/darkmatter2222/esp32-scintillation-counter',w/2,h-2,p.F_SilkS,.65)
 p.SaveBoard(str(folder/(side+'.kicad_pcb')),b)
 with open(ROOT/f'bom/revB3-{side}.csv','w') as out:
  writer=csv.writer(out,lineterminator="\n");writer.writerow(['Designator','Value','MPN','Footprint','Quantity','Side','Material allowance USD','Assembly'])
  for c in a:writer.writerow([c['ref'],c['value'],c['mpn'],c['footprint'],1,c['side'],c['cost'],'PCB feature - no part' if c['ref'].startswith('TP') else 'FIT'])
 print(side,len(a),'components')
