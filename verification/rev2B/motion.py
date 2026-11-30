"""Blender background script. Input meshes are in native X,depth,width millimetres."""
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree
from pathlib import Path
import sys, math, struct
p=Path(sys.argv[sys.argv.index('--')+1])
def mesh(parts):
 vertices=[];triangles=[]
 for name in parts:
  s=(p/(name+'.stl')).read_bytes()
  for i in range(struct.unpack_from('<I',s,80)[0]):
   a=struct.unpack_from('<9f',s,96+50*i);k=len(vertices)
   vertices.extend([Vector(a[j:j+3]) for j in (0,3,6)]);triangles.append((k,k+1,k+2))
 return vertices,triangles
def tree(v,t):return BVHTree.FromPolygons(v,t,all_triangles=True)
f=tree(*mesh(['carrier','digital']));v,tr=mesh(['hood','cup','plate','caps','analog','sleeve'])
poses=[(math.cos(math.radians(a))*.9,math.sin(math.radians(a))*.9,y,0,0,0) for a in range(0,360,15) for y in [-.7,0,.7]]
poses.append((0,)*6)
for angle in [-.35,.35]:
 for i in [3,4,5]:
  m=[0]*6;m[i]=angle;poses.append(tuple(m))
fail=[]
for pose in poses:
 x,d,w,*rot=pose;rotmat=Matrix.Identity(4)
 for a,ax in zip(rot,'XYZ'):rotmat=rotmat@Matrix.Rotation(math.radians(a),4,ax)
 center=Vector((49,41,82.5))
 mat=Matrix.Translation((x,d,w))@Matrix.Translation(center)@rotmat@Matrix.Translation(-center)
 collision=f.overlap(tree([mat@point for point in v],tr))
 if collision:fail.append((pose,len(collision)))
print('CAD motion check:',len(poses),'discrete poses;',len(fail),'surface collisions',fail[:4])
if fail:raise RuntimeError('Mechanical interference found')
