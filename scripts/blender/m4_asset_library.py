"""Original editable Blender assembly helpers. Coordinates are live R3F Y-up metres.
No network, external geometry, Blender operators for mesh construction or hidden keys.
"""
import bpy, math, random
from mathutils import Vector, Matrix
from pathlib import Path
XYZ=lambda v:(v[0],-v[2],v[1])
COL=None; GROUP=''; ANCHOR=''; MATERIALS={}; ROOT=None

def context(collection,group='',anchor=''):
 global COL,GROUP,ANCHOR
 COL=collection;GROUP=group;ANCHOR=anchor

def srgb(h):
 vals=[int(h[i:i+2],16)/255 for i in (1,3,5)]
 return tuple(v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4 for v in vals)+(1,)
def materials(root):
 global ROOT
 ROOT=root
 specs={'oak':('#78583b',.7,0,'oak'),'concrete':('#596269',.88,0,'concrete'),'fabric':('#404b4b',.93,0,'fabric'),'plaster':('#b6aa92',.9,0,'plaster'),'parquet':('#795539',.65,0,'parquet'),'steel':('#313b40',.42,.67,None),'aluminum':('#8f9899',.32,.8,None),'brass':('#af8750',.33,.75,None),'black':('#171e23',.58,.15,None),'rubber':('#202526',.93,0,None),'paper':('#d5c9aa',.94,0,None),'green':('#234c3c',.5,0,None),'ceramic':('#b2b8ad',.27,0,None),'cyan':('#54c2c9',.4,0,None),'magenta':('#a45c93',.5,0,None),'warm':('#ffddae',.5,0,None),'pcb':('#2f5950',.7,0,None),'cork':('#71513d',.95,0,None),'glass':('#c2ded9',.12,0,None)}
 for name,(h,rough,metal,tile) in specs.items():
  m=bpy.data.materials.new('M4.'+name);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF')
  p.inputs['Base Color'].default_value=srgb(h);p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
  if name in ('cyan','magenta','warm'):p.inputs['Emission Color'].default_value=srgb(h);p.inputs['Emission Strength'].default_value=.6 if name!='warm' else 2
  if name=='glass':p.inputs['Transmission Weight'].default_value=.75;p.inputs['IOR'].default_value=1.46
  if tile:
   for suffix,target in [('base','Base Color'),('rough','Roughness'),('normal','Normal')]:
    image=bpy.data.images.load(str(root/f'production/authoring/m4/textures/{tile}-{suffix}.png'),check_existing=True);image.colorspace_settings.name='sRGB' if suffix=='base' else 'Non-Color';image.pack()
    tex=m.node_tree.nodes.new('ShaderNodeTexImage');tex.image=image
    if suffix=='normal':
     nm=m.node_tree.nodes.new('ShaderNodeNormalMap');nm.inputs['Strength'].default_value=.4;m.node_tree.links.new(tex.outputs['Color'],nm.inputs['Color']);m.node_tree.links.new(nm.outputs['Normal'],p.inputs[target])
    else:m.node_tree.links.new(tex.outputs['Color'],p.inputs[target])
  MATERIALS[name]=m
 for i,h in enumerate(['#4d3431','#294b40','#34414e','#8e7655','#514857','#ad9a75','#554e3e','#365756']):
  m=bpy.data.materials.new(f'M4.binding.{i}');m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=srgb(h);p.inputs['Roughness'].default_value=.83;MATERIALS[f'book{i}']=m

def register(o):
 COL.objects.link(o);o['detailGroup']=GROUP;o['anchorId']=ANCHOR;o['source']='Original local Blender authoring';return o

def mesh(name,verts,faces,material='steel',smooth=False):
 me=bpy.data.meshes.new(name);me.from_pydata([XYZ(v) for v in verts],[],faces);me.update()
 o=register(bpy.data.objects.new(name,me));me.materials.append(MATERIALS[material]);uv=me.uv_layers.new(name='UVMap')
 for f in me.polygons:
  f.use_smooth=smooth;axis=max(range(3),key=lambda i:abs(f.normal[i]));axes=[i for i in range(3) if i!=axis]
  for li in f.loop_indices:
   co=me.vertices[me.loops[li].vertex_index].co;uv.data[li].uv=(co[axes[0]],co[axes[1]])
 return o

def box(name,p,s,mat='steel',r=.006):
 if any(v<=0 for v in s):raise ValueError(f'{name}: box dimensions must be positive, got {s}')
 verts=[(p[0]+i*s[0]/2,p[1]+j*s[1]/2,p[2]+k*s[2]/2) for i,j,k in [(-1,-1,-1),(-1,-1,1),(-1,1,1),(-1,1,-1),(1,-1,-1),(1,-1,1),(1,1,1),(1,1,-1)]]
 o=mesh(name,verts,[(0,1,2,3),(4,7,6,5),(0,4,5,1),(3,2,6,7),(0,3,7,4),(1,5,6,2)],mat)
 if r:
  b=o.modifiers.new('Editable edge radius','BEVEL');b.width=min(r,min(s)*.22);b.segments=3
  n=o.modifiers.new('Weighted planar normals','WEIGHTED_NORMAL');n.keep_sharp=True
 return o

def tube(name,a,b,r=.015,mat='steel',segments=12):
 A=Vector(a);B=Vector(b);axis=(B-A).normalized();u=axis.cross(Vector((0,1,0)))
 if u.length<.01:u=axis.cross(Vector((1,0,0)))
 u.normalize();v=axis.cross(u);verts=[]
 for center in [A,B]:
  for i in range(segments):verts.append(tuple(center+r*(u*math.cos(i*math.tau/segments)+v*math.sin(i*math.tau/segments))))
 faces=[tuple(reversed(range(segments))),tuple(range(segments,segments*2))]+[(i,(i+1)%segments,(i+1)%segments+segments,i+segments) for i in range(segments)]
 return mesh(name,verts,faces,mat,True)

def cable(name,points,r=.008,mat='rubber'):
 c=bpy.data.curves.new(name,'CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=2;c.resolution_u=8;s=c.splines.new('BEZIER');s.bezier_points.add(len(points)-1)
 for v,p in zip(s.bezier_points,points):v.co=XYZ(p);v.handle_left_type='AUTO';v.handle_right_type='AUTO'
 o=register(bpy.data.objects.new(name,c));c.materials.append(MATERIALS[mat]);return o

def text(name,content,p,size=.05,mat='paper',facing='front'):
 c=bpy.data.curves.new(name,'FONT');c.body=content;c.size=size;c.extrude=.0004;c.align_x='CENTER';c.space_line=1.15
 o=register(bpy.data.objects.new(name,c));o.location=XYZ(p)
 normal={'front':(0,1,0),'back':(0,-1,0),'east':(1,0,0),'west':(-1,0,0),'up':(0,0,1)}[facing]
 # Set the complete matrix synchronously: immediate group rotations must not
 # read a stale dependency-graph matrix from freshly located FONT objects.
 o.matrix_world=Matrix.Translation(Vector(XYZ(p)))@Vector(normal).to_track_quat('Z','Y').to_matrix().to_4x4()
 c.materials.append(MATERIALS[mat]);return o

def torus(name,p,major=.04,minor=.008,mat='steel',axis='y'):
 verts=[];faces=[];n=24;q=8
 for i in range(n):
  a=i*math.tau/n
  for j in range(q):
   b=j*math.tau/q;rr=major+minor*math.cos(b);v=(rr*math.cos(a),minor*math.sin(b),rr*math.sin(a))
   if axis=='z':v=(v[0],v[2],v[1])
   if axis=='x':v=(v[1],v[0],v[2])
   verts.append(tuple(p[k]+v[k] for k in range(3)))
 for i in range(n):
  for j in range(q):faces.append((i*q+j,((i+1)%n)*q+j,((i+1)%n)*q+(j+1)%q,i*q+(j+1)%q))
 return mesh(name,verts,faces,mat,True)

def screws(name,p,w,d,y=None):
 # actual recessed cross drive is made from two dark grooves on shared hex heads
 for sx in [-1,1]:
  for sz in [-1,1]:
   x=p[0]+sx*w/2;z=p[2]+sz*d/2;yy=p[1] if y is None else y
   tube(name+'.bolt',(x,yy-.003,z),(x,yy+.004,z),.009,'aluminum',6)
   box(name+'.drive',(x,yy+.0045,z),(.011,.001,.002),'black',0)

def mug(name,p):
 x,y,z=p
 # Hollow lathed ceramic vessel: outer and inner rings + closed bottom.
 rings=[(.036,0),(.043,.01),(.045,.095),(.039,.099),(.037,.016)]
 verts=[];n=24
 for r,h in rings:
  for i in range(n):verts.append((x+r*math.cos(i*math.tau/n),y+h,z+r*math.sin(i*math.tau/n)))
 faces=[]
 for j in range(len(rings)-1):
  for i in range(n):faces.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
 verts.extend([(x,y,z),(x,y+.016,z)])
 for i in range(n):
  faces.append((len(verts)-2,(i+1)%n,i))
  faces.append((len(verts)-1,4*n+i,4*n+(i+1)%n))
 mesh(name,verts,faces,'ceramic',True);torus(name+'.handle',(x+.052,y+.056,z),.028,.007,'ceramic','z');tube(name+'.coaster',(x,y-.003,z),(x,y,z),.064,'cork',32)

def sheet(name,p,w=.22,d=.28):
 x,y,z=p;v=[];faces=[]
 for j in range(9):
  for i in range(7):v.append((x+(i/6-.5)*w,y+.002+(.003*math.sin(i*math.pi/6))+(j/8)**8*.004,z+(j/8-.5)*d))
 for j in range(8):
  for i in range(6):a=j*7+i;faces.append((a,a+1,a+8,a+7))
 o=mesh(name,v,faces,'paper');s=o.modifiers.new('Paper thickness','SOLIDIFY');s.thickness=.0006
 return o

def notebook(name,p):
 x,y,z=p;box(name+'.binding',(x,y+.016,z),(.18,.032,.24),'book3',.004);box(name+'.pages',(x,y+.018,z-.003),(.168,.021,.23),'paper',.001)
 tube(name+'.pen',(x+.06,y+.037,z-.08),(x+.06,y+.037,z+.08),.004,'black',8)
 for k in range(3):box(name+'.tab',(x+.092,y+.01+k*.007,z-.06+k*.06),(.016,.001,.03),'cyan',0)

def book(name,p,spine=.032,h=.24,depth=.16,variant=0):
 x,y,z=p;m=f'book{variant%8}';box(name+'.textblock',(x,y+h/2,z),(spine*.86,h-.008,depth-.012),'paper',.001)
 for s in [-1,1]:box(name+'.board',(x+s*spine*.47,y+h/2,z),(spine*.06,h,depth),m,.001)
 box(name+'.spine',(x,y+h/2,z-depth/2),(spine,h,.008),m,.002)
 if 'jacketAtlas' in MATERIALS:jacket(name,(x,y,z),spine,h,depth,variant)
 for yy in [.025,h-.025]:box(name+'.gilt',(x,y+yy,z-depth/2-.0045),(spine*.75,.003,.001),'brass',0)

def keyboard(name,p,w=.45):
 x,y,z=p;box(name+'.chassis',(x,y+.013,z),(w,.026,.16),'black',.009)
 for row in range(5):
  for col in range(13):box(name+'.key',(x-w*.45+col*w*.075,y+.029,z-.063+row*.03),(w*.063,.012,.023),'aluminum' if col in (0,12) else 'steel',.003)
 box(name+'.spacebar',(x,y+.03,z+.058),(w*.38,.012,.025),'black',.004)

def monitor(name,p,w=.73,h=.43,content='NODE HEALTH',portrait=False):
 x,y,z=p
 if portrait:w,h=.4,.65
 box(name+'.foot',(x,y+.012,z+.05),(.28,.024,.23),'steel',.016)
 tube(name+'.stem',(x,y+.02,z+.08),(x,y+.28,z+.08),.023,'aluminum')
 box(name+'.vesa',(x,y+.28,z+.065),(.12,.12,.03),'steel')
 box(name+'.bezel',(x,y+.18+h/2,z),(w,h,.048),'black',.015)
 box(name+'.screen',(x,y+.18+h/2,z-.027),(w-.035,h-.035,.004),'cyan',.003)
 text(name+'.heading',content,(x,y+.18+h-.058,z-.031),.023,'black')
 for i in range(6):
  box(name+'.graph',(x-w*.3+i*w*.11,y+.23+(i%3)*.018,z-.031),(w*.06,.055+(i%3)*.022,.002),'black',0)
  box(name+'.log',(x+.08,y+.32+i*.027,z-.031),(w*.3,.004,.002),'black',0)
 cable(name+'.power',[(x,y+.3,z+.03),(x+.1,y+.1,z+.14),(x+.15,y+.01,z+.22)],.006)

def taskchair(name,p,facing=0):
 x,y,z=p;before=set(COL.objects)
 tube(name+'.lift',(x,y+.08,z),(x,y+.43,z),.032,'aluminum')
 for i in range(5):
  a=i*math.tau/5;xx=x+.27*math.cos(a);zz=z+.27*math.sin(a)
  tube(name+'.spoke',(x,y+.13,z),(xx,y+.06,zz),.018)
  tube(name+'.caster',(xx-.025,y+.042,zz),(xx+.025,y+.042,zz),.039,'rubber')
 box(name+'.seat',(x,y+.46,z),(.48,.11,.46),'fabric',.045)
 box(name+'.back',(x,y+.73,z+.23),(.47,.43,.065),'fabric',.03)
 for dx in [-.25,.25]:
  tube(name+'.armSupport',(x+dx,y+.42,z),(x+dx,y+.65,z),.014)
  box(name+'.armPad',(x+dx,y+.66,z),(.065,.045,.28),'rubber',.018)
 for dx in [-.14,.14]:tube(name+'.backFrame',(x+dx,y+.43,z+.23),(x+dx,y+.91,z+.23),.014)
 if facing:
  pivot=Vector(XYZ(p));rot=Matrix.Rotation(facing,4,'Z')
  for o in set(COL.objects)-before:o.matrix_world=Matrix.Translation(pivot)@rot@Matrix.Translation(-pivot)@o.matrix_world

def desk(name,p,s):
 x,y,z=p;w,h,d=s
 box(name+'.top',(x,y+h-.03,z),(w,.06,d),'oak',.018)
 for xx in [-w/2+.07,w/2-.07]:
  for zz in [-d/2+.07,d/2-.07]:
   box(name+'.leg',(x+xx,y+(h-.06)/2,z+zz),(.055,h-.06,.055),'steel')
   box(name+'.foot',(x+xx,y+.012,z+zz),(.075,.024,.075),'rubber')
 box(name+'.rearRail',(x,y+h-.15,z+d/2-.07),(w-.1,.06,.04),'steel')
 for xx in [-w/2+.14,w/2-.14]:screws(name,(x+xx,y+h,z),.1,d-.16)

def lamp(name,p):
 x,y,z=p;tube(name+'.base',(x,y,z),(x,y+.018,z),.085,'steel',24)
 tube(name+'.lower',(x,y+.018,z),(x,y+.27,z),.011,'brass')
 tube(name+'.arm',(x,y+.27,z),(x-.12,y+.42,z),.012,'brass')
 torus(name+'.hinge',(x,y+.27,z),.021,.008,'black','z')
 box(name+'.shade',(x-.14,y+.41,z),(.2,.06,.12),'green',.024)
 box(name+'.diffuser',(x-.14,y+.375,z),(.16,.01,.08),'warm')
 cable(name+'.cord',[(x,y+.02,z+.04),(x+.04,y+.008,z+.1),(x+.18,y+.004,z+.12)],.004)

def cushion(name,p,s,mat='fabric',depression=.008):
 """Editable sampled superellipsoid with soft crowned faces and seated compression."""
 verts=[];faces=[];around=40;rings=20
 def power(v,e):return math.copysign(abs(v)**e,v)
 # Avoid coincident pole rings by using a tiny stable polar offset.
 for j in range(rings+1):
  t=.002+(math.pi-.004)*j/rings
  for i in range(around):
   a=i*math.tau/around;xx=power(math.sin(t)*math.cos(a),.38);zz=power(math.sin(t)*math.sin(a),.38);yy=power(math.cos(t),.48)
   if yy>0:yy-=depression/(s[1]/2)*math.exp(-3*(xx*xx+zz*zz))
   verts.append((p[0]+s[0]*xx/2,p[1]+s[1]*yy/2,p[2]+s[2]*zz/2))
 for j in range(rings):
  for i in range(around):faces.append((j*around+i,j*around+(i+1)%around,(j+1)*around+(i+1)%around,(j+1)*around+i))
 faces += [tuple(reversed(range(around))),tuple(rings*around+i for i in range(around))]
 return mesh(name,verts,faces,mat,True)

def atlas_material(root):
 m=bpy.data.materials.new('M4.originalBookAtlas');m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Roughness'].default_value=.83
 image=bpy.data.images.load(str(root/'production/authoring/m4/textures/fictional-book-atlas.png'),check_existing=True);image.colorspace_settings.name='sRGB';image.pack();tex=m.node_tree.nodes.new('ShaderNodeTexImage');tex.image=image;m.node_tree.links.new(tex.outputs['Color'],p.inputs['Base Color']);MATERIALS['jacketAtlas']=m

def jacket(name,p,spine,h,depth,variant):
 x,y,z=p;i=variant%96;cx=i%12;cy=i//12
 # Clockwise pixel rows become glTF bottom-origin UVs.
 def patch(name,verts,x0,x1):
  o=mesh(name,verts,[(0,1,2,3)],'jacketAtlas');uv=o.data.uv_layers.active
  coords=[(x0,1-(cy+1)/8),(x1,1-(cy+1)/8),(x1,1-cy/8),(x0,1-cy/8)]
  for li,v in zip(o.data.polygons[0].loop_indices,coords):uv.data[li].uv=v
  return o
 patch(name+'.spinePrint',[(x-spine/2,y,z-depth/2-.0046),(x+spine/2,y,z-depth/2-.0046),(x+spine/2,y+h,z-depth/2-.0046),(x-spine/2,y+h,z-depth/2-.0046)],(cx*160+129)/1920,(cx*160+159)/1920)
 for side in [-1,1]:
  xx=x+side*(spine/2+.0005)
  v=[(xx,y,z-depth/2),(xx,y,z+depth/2),(xx,y+h,z+depth/2),(xx,y+h,z-depth/2)]
  if side>0:v.reverse()
  patch(name+'.jacketPrint',v,(cx*160+1)/1920,(cx*160+127)/1920)
