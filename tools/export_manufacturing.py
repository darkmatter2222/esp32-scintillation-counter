"""Export actual Rev B.3 fabrication/assembly files; refuses dirty DRC/ERC reports."""
from pathlib import Path
import subprocess,csv,json,hashlib,zipfile
R=Path(__file__).resolve().parents[1];O=R/'manufacturing/pcbway/revB3';V=R/'verification/revB3';V.mkdir(parents=True,exist_ok=True);O.mkdir(parents=True,exist_ok=True)
def run(*args):subprocess.run(['kicad-cli',*map(str,args)],check=True,stdout=subprocess.DEVNULL)
for side in ['analog','digital']:
 folder=O/side;gerber=folder/'gerbers';gerber.mkdir(parents=True,exist_ok=True);src=R/f'hardware/{side}/{side}'
 project=json.loads(src.with_suffix('.kicad_pro').read_text())['board']['design_settings']
 assert not project['drc_exclusions'], 'Release must not hide DRC exclusions'
 for rule in ['min_clearance','min_track_width','min_via_annular_width','min_text_thickness']:
  assert project['rules'][rule]>=.15,(side,rule)
 for rule in ['clearance','shorting_items','unconnected_items','invalid_outline']:
  assert project['rule_severities'][rule]=='error',(side,rule)
 run('pcb','drc','--schematic-parity','--exit-code-violations','-o',V/f'{side}-drc.txt',str(src)+'.kicad_pcb')
 run('sch','erc','--exit-code-violations','-o',V/f'{side}-erc.txt',str(src)+'.kicad_sch')
 run('pcb','export','gerbers','--layers','F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Silkscreen,B.Silkscreen,F.Paste,B.Paste,Edge.Cuts','-o',str(gerber)+'/',str(src)+'.kicad_pcb')
 run('pcb','export','drill','--excellon-separate-th','--generate-map','--map-format','pdf','-o',str(gerber)+'/',str(src)+'.kicad_pcb')
 run('pcb','export','pos','--format','csv','--units','mm','--side','both','-o',folder/'positions-kicad.csv',str(src)+'.kicad_pcb')
 run('sch','export','pdf','-o',folder/'schematic.pdf',str(src)+'.kicad_sch')
 for face in ['F','B']:
  args=['pcb','export','pdf','--layers',f'{face}.Fab,{face}.Silkscreen,Edge.Cuts','--sketch-pads-on-fab-layers','--exclude-value','--black-and-white','--mode-single','-o',folder/f'assembly-{face}.pdf',str(src)+'.kicad_pcb']
  if face=='B':args.insert(3,'--mirror')
  run(*args)
  # Crop to drawing bounds so the assembly PDFs are legible without blank A4 area.
  import fitz,os
  pdf=folder/f'assembly-{face}.pdf';doc=fitz.open(pdf);page=doc[0]
  boxes=[v['rect'] for v in page.get_drawings()];rect=fitz.Rect(boxes[0])
  for box in boxes[1:]:rect|=box
  rect+=(-5,-5,5,5);rect&=page.rect;page.set_cropbox(rect)
  doc.save(str(pdf)+'.tmp');doc.close();os.replace(str(pdf)+'.tmp',pdf)
 rows=list(csv.DictReader(open(R/f'bom/revB3-{side}.csv')));fitted=[x for x in rows if not x['Designator'].startswith('TP')]
 with open(folder/'BOM.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n");w.writeheader();w.writerows(fitted)
 positions=list(csv.DictReader(open(folder/'positions-kicad.csv')));refs={x['Designator'] for x in fitted};positions=[x for x in positions if x['Ref'] in refs]
 assert {x['Ref'] for x in positions}==refs
 with open(folder/'CPL.csv','w') as f:
  w=csv.DictWriter(f,fieldnames=list(positions[0]),lineterminator="\n");w.writeheader();w.writerows(positions)
 (folder/'positions-kicad.csv').unlink()
 with zipfile.ZipFile(folder/'gerbers.zip','w',zipfile.ZIP_DEFLATED) as z:
  for p in sorted(gerber.iterdir()):z.write(p,p.name)
 hashes={str(p.relative_to(R)):hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((R/f'hardware/{side}').rglob('*')) if p.is_file() and (p.suffix in ['.kicad_pcb','.kicad_sch','.kicad_pro','.kicad_mod','.kicad_sym','.json'] or p.name in ['fp-lib-table','sym-lib-table'])}
 (folder/'source-sha256.json').write_text(json.dumps(hashes,indent=2)+'\n')
 print(side,len(fitted),'assembly items; Gerbers/drills/CPL/BOM/PDF exported')
