"""Render the model at print scale. STL inputs use X, depth, width in mm."""
import bpy, math, sys, json, os
from pathlib import Path
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view
b=bpy; root=Path(os.getenv('VIEW_MESHES','/tmp/mechB/views')); out=Path(os.getenv('VIEW_OUTPUT','/tmp/mechB/renders'));out.mkdir(exist_ok=True)
def mat(name,rgb,metal=0,rough=.42):
 m=b.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*rgb,1);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal;return m
def V(p):return Vector(p)*.01
def geom(o,m,bevel=0):
 o.data.materials.append(M[m])
 if bevel:
  a=o.modifiers.new('Rounded manufactured edge','BEVEL');a.width=bevel*.01;a.segments=3;a.limit_method='ANGLE';a=o.modifiers.new('Face normals','WEIGHTED_NORMAL')
 return o
def box(lo,sz,m,rad=.4):
 b.ops.mesh.primitive_cube_add(size=1,location=V([lo[i]+sz[i]/2 for i in range(3)]));o=b.context.object
 for v in o.data.vertices:
  for i in range(3):v.co[i]*=sz[i]*.01
 return geom(o,m,rad)
def rod(a,c,diam,m,bev=.2,verts=40):
 a=V(a);c=V(c);v=c-a;b.ops.mesh.primitive_cylinder_add(vertices=verts,radius=diam*.005,depth=v.length,location=(a+c)*.5);o=b.context.object;o.rotation_euler=v.to_track_quat('Z','Y').to_euler();return geom(o,m,bev)
def line(pts,diam,m,smooth=True):
 curve=b.data.curves.new('Route','CURVE');curve.dimensions='3D';curve.resolution_u=12;curve.bevel_resolution=3;curve.bevel_depth=diam*.005
 if smooth:
  s=curve.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
  for p,co in zip(s.bezier_points,pts):p.co=V(co);p.handle_left_type=p.handle_right_type='AUTO'
 else:
  s=curve.splines.new('POLY');s.points.add(len(pts)-1)
  for p,co in zip(s.points,pts):p.co=(*V(co),1)
 o=b.data.objects.new('Route',curve);b.context.collection.objects.link(o);curve.materials.append(M[m])
def mesh(n,m,cut=False):
 f=root/(n+('-cut' if cut else '')+'.stl');b.ops.wm.stl_import(filepath=str(f));o=b.context.object;o.name=n;o.data.transform(Matrix(((.01,0,0,0),(0,0,.01,0),(0,.01,0,0),(0,0,0,1))));o.data.flip_normals();geom(o,m);return o
def screw(x,y,d,along='d',dia=5.5):
 def p(h):return (x,y,d+h) if along=='d' else (x,y+h,d)
 rod(p(0),p(1.3),dia,'steel',.25)
 if along=='d':box((x-dia*.25,y-.32,d+1.31),(dia*.5,.64,.03),'ink',0)
 else:box((x-dia*.25,y+1.31,d-.32),(dia*.5,.03,.64),'ink',0)
def cad(cut=False,skip=()):
 for n,m in [('carrier','fixed'),('cup','head'),('plate','plate'),('hood','head'),('spring','spring'),('caps','plate'),('sleeve','ivory'),('can','steel'),('crystal','crystal'),('window','window'),('sipm','sensor'),('analog','pcb'),('digital','pcb'),('pad','ink')]:
  if n not in skip:mesh(n,m,cut)
def lid():
 box((-2,-2,-3),(204,114,3),'yellow',1.5)
 for x,y in [(90,5),(90,99),(190,5),(190,99)]:
  rod((x,y,0),(x,y,40),6.8,'yellow');rod((x,y,-.1),(x,y,3),10,'yellow');screw(x,y,43)
 box((91,47,-6),(18,16,5),'yellow',2)
 line([(100,55,-3),(100,55,-37),(102,55,-47),(111,55,-50),(157,55,-50),(189,55,-47)],11,'yellow')
 rod((46,55,-6),(46,55,-3),74,'ink');rod((46,55,-6.45),(46,55,-5.9),61,'steel')
 rod((46,55,-6.7),(46,55,-6.45),59,'ink')
 box((33,47,-6.85),(26,16,.3),'sensor',1)
 for px,py in [(46,21),(16.6,72),(75.4,72)]:rod((px,py,-6.5),(px,py,-5.9),4,'steel')
 rod((169,22,-4.5),(169,22,-3),11,'ink')
 box((111,43,-3.3),(23,24,.32),'strap',1.2)
 box((34,44,.05),(32,22,2),'pcb');box((36,45,2),(27,19,1),'ink')
def bank():
 box((108,15,43),(72,78,20),'bank',4)
 for x in [118,163]:
  for y in [10.2,96.2]:box((x+.7,y,39),(7.6,1.75,23),'strap')
  box((x+.7,10.2,61.8),(7.6,87.7,1.9),'strap',.85)
  box((x+.7,10.2,38.4),(7.6,87.7,1.6),'strap',.7)
 # Seal/tape selector, approximate lens-end interface and battery exit.
 box((106,34,49),(4,9,5),'ink');line([(108,38,51),(101,39,52),(99,50,61),(100,87,53),(73,93,38),(33,94,32),(19,94,40)],2.9,'wire')
def pcb_features(cut=False):
 data=json.loads((root/'pcb.json').read_text())
 for side,rs in data.items():
  for ref,u,v,pads in rs:
   analog=side=='analog';x,d=(u+8,v+12) if analog else (v+19,u+11);y=57.2 if analog else 92.1
   if ref[0] in 'HM' or ref=='U3' and analog or cut and x<38:continue
   if ref=='J1':
    box((x-6.5,y,d-3.7),(13,6.3,7.4),'ivory');box((x-4.8,y+6.3,d-2.3),(9.6,3.7,4.6),'ivory');continue
   if ref=='J2':
    box((x-1.5,y,d-1.3),(3,8.5,10.4),'ink');continue
   if ref=='U1' and not analog:
    box((20,y,31.6),(20.5,1.5,18.3),'pcb');box((24,y+1.5,34),(14,2.9,13.2),'steel');box((18.6,y+1.5,36.5),(6.6,3.2,8.8),'steel');continue
   if ref.startswith('TP'): continue
   for pu,pv,sx,sv in pads:
    px,pd=(pu+8,pv+12) if analog else (pv+19,pu+11)
    if cut and px<36:continue
    a,c=(sx,sv) if analog else (sv,sx)
    box((px-a/2,y,pd-c/2),(a,.13,c),'gold',0)
   a,c,h=(3,3,1.1) if ref[0]=='U' else (1.55,.85,.7)
   if ref[0]=='L':a,c,h=5,5,3
   box((x-a/2,y+.12,d-c/2),(a,h,c),'tan' if ref[0]=='C' else 'ink',.12)
def details():
 for a in [0,120,240]:
  x=36+23*math.cos(math.radians(a));z=35+23*math.sin(math.radians(a))
  rod((x,44,z),(x,45,z),6.3,'steel',.18)
 for x in [23,75]:
  for d in [15,67]:screw(x,92.1,d,'w')
 for x in [17,81]:
  for d in [29,53]:screw(x,87.26,d,'w')
 for i,m in enumerate(['wire','red','blue','ivory','wire']):
  delta=(i-2)*1.4
  line([(73+delta,67,63),(77+delta,68,71),(78+delta,67,76),(79+delta,69,81),(89+delta,82,81),(91+delta,96,62),(85+delta,102,22),(62+delta,102.2,19)],.95,m)
 for i,m in enumerate(['wire','red','blue','ivory']):
  line([(47,100.5,37.2+i*2.54),(46,105.5,38+i*2.1),(39,106,22+i*1.2),(28,105,6+i),(28,92,4.5+i),(43+i*2.54,65,3.2)],.9,m)
def outline():
 for z in (1,89):
  pts=[(1,1,z),(199,1,z),(199,109,z),(1,109,z),(1,1,z)];line(pts,.65,'outline',False)
 for x in [1,199]:
  for y in [1,109]:line([(x,y,1),(x,y,89)],.65,'outline',False)
def setup(view):
 b.ops.object.select_all(action='SELECT');b.ops.object.delete(use_global=False)
 global M
 M={k:mat(k,col,met,rough) for k,col,met,rough in [
 ('yellow',(.92,.52,.025),.24,.32),('fixed',(.10,.22,.28),.23,.38),('head',(.032,.051,.070),.16,.32),('plate',(.12,.16,.19),.42,.32),('steel',(.55,.62,.63),.78,.26),('spring',(.96,.21,.045),0,.4),('crystal',(.94,.45,.068),.23,.24),('window',(.27,.71,.77),.35,.19),('sensor',(.13,.20,.56),.45,.19),('pcb',(.024,.265,.164),.22,.31),('pad',(.13,.14,.15),0,.65),('bank',(.24,.29,.33),.68,.29),('strap',(.043,.055,.059),0,.87),('ink',(.015,.021,.026),.1,.52),('ivory',(.85,.81,.68),.08,.35),('gold',(.76,.52,.15),.54,.32),('tan',(.54,.31,.12),.1,.45),('wire',(.03,.045,.055),.05,.5),('red',(.59,.065,.035),.06,.44),('blue',(.046,.36,.54),.06,.45),('outline',(.16,.47,.52),.26,.38)]}
 s=b.context.scene;s.render.engine='CYCLES';s.cycles.samples=42;s.cycles.use_denoising=False;s.world.use_nodes=True;bg=s.world.node_tree.nodes['Background'];bg.inputs[0].default_value=(.78,.85,.92,1);bg.inputs[1].default_value=.6
 s.render.resolution_x=1400;s.render.resolution_y=900;s.render.resolution_percentage=100;s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA'
def camera(target,delta,width):
 t=V(target);loc=t+V(delta);b.ops.object.camera_add(location=loc);o=b.context.object;o.rotation_euler=(t-loc).to_track_quat('-Z','Y').to_euler();o.data.type='ORTHO';o.data.ortho_scale=width*.01;o.data.clip_start=.001;b.context.scene.camera=o
 for off,power,size in [((-170,-160,260),250,2.1),((190,60,165),200,1.7),((20,220,110),140,1.4)]:
  pos=t+V(off);b.ops.object.light_add(type='AREA',location=pos);l=b.context.object;l.data.energy=power;l.data.shape='DISK';l.data.size=size;l.rotation_euler=(t-pos).to_track_quat('-Z','Y').to_euler()
 return o
def render(view):
 setup(view)
 if view in ['installed','outside']:
  lid()
  # Rounded industrial shell facets. Front and near end selectively sectioned.
  box((-.9,0,88.5),(201.8,110,1.6),'yellow',.7);box((-.9,109.5,0),(201.8,1.6,89.6),'yellow',.7);box((199.5,0,0),(1.6,111,89.6),'yellow',.7)
  if view=='outside':
   box((-.9,-1,0),(202,1.6,89.6),'yellow',.7);box((-.9,0,0),(1.6,110,89.6),'yellow',.7)
  else:
   box((157,-1,0),(44,1.6,89.6),'yellow',.7);box((-.9,-1,84),(158,1.6,5.6),'yellow',.7)
   box((-.9,0,84),(1.6,110,5.6),'yellow',.7);bank();cad();pcb_features();details()
  objs=list(b.context.scene.objects);rot=Matrix.Rotation(math.pi,4,'X')
  for obj in objs:obj.matrix_world=rot@obj.matrix_world
  camera((99,-53,-18),(-115,330,120),279)
 elif view in ['frame','xray','rear']:
  lid();bank();cad(skip=('hood','plate','cup','can') if view=='xray' else ());pcb_features();details()
  if view=='xray':
   for n,m in [('hood','head'),('plate','plate'),('cup','head'),('can','steel')]:mesh(n,m,True)
   outline()
  camera(*{'frame':((96,50,21),(-160,-270,200),249),'rear':((90,55,26),(-125,270,170),248),'xray':((100,52,32),(-134,-287,173),259)}[view])
 elif view=='section':
  cad(True);pcb_features(True);camera((36,55,41),(-250,0,0),130)
 elif view=='side':
  lid();bank();cad();pcb_features();details();outline()
  camera((100,55,18),(0,-380,0),245)
 elif view=='detail':
  for n,m in [('hood','head'),('carrier','fixed'),('caps','plate'),('spring','spring'),('sleeve','ivory')]:mesh(n+'-detail',m)
  rod((17,75.26,29),(17,87.26,29),2.92,'steel');screw(17,87.26,29,'w')
  camera((19,82,29),(-130,41,48),49)
 elif view=='spring':
  raw=mesh('spring','spring')
  # Isolate the first grommet as a full part in its installed orientation.
  import bmesh
  bm=bmesh.new();bm.from_mesh(raw.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.x>.29 or v.co.z>.41],context='VERTS');bm.to_mesh(raw.data);bm.free()
  camera((17,82.5,29),(40,118,48),35)
 else:raise ValueError(view)
 s=b.context.scene;s.render.filepath=str(out/(view+'.png'));b.ops.render.render(write_still=True)
for view in sys.argv[sys.argv.index('--')+1:]:render(view)
