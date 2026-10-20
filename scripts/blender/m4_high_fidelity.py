"""M4 editable detail authoring on the OWNER-ACCEPTED connected V3 native scene.
Never imports historical room-layout geometry. This is Form REVIEW, not M5 admission.
Run AFTER official m2_two_rooms_blockout.py created the connected base .blend.
"""
import sys, json, math, random, hashlib, argparse
from pathlib import Path
import bpy
from mathutils import Vector, Matrix
sys.path.insert(0,str(Path(__file__).resolve().parent))
import m4_asset_library as L
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'production/generated/m4-production';OUT.mkdir(parents=True,exist_ok=True)
BASE=ROOT/'production/generated/m2-pair/deddrop-M2-V3-CONNECTED-BLOCKOUT.blend'
SOURCE=ROOT/'production/generated/m2-pair/connected-world-source-v3.json'
D=json.loads(SOURCE.read_text());HQ=json.loads((ROOT/'production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json').read_text());BOOK=json.loads((ROOT/'production/rooms/bookshop/design/bookstore-v3-layout-proposal.json').read_text())
HG=json.loads((ROOT/'production/rooms/deddrop-hq/design/hq-v2-microdetail-manifest.json').read_text())['groups'];BG=json.loads((ROOT/'production/rooms/bookshop/design/bookstore-v3-dressing-manifest.json').read_text())['designGroups']
assert hashlib.sha256((ROOT/'src/world/layout.ts').read_bytes()).hexdigest()==D['sourceGeometrySha256']
assert len([b for b in D['boxes'] if b['id'].startswith('stair.v3.')])==208
assert D['shelf']['closed'][0]==-4.55 and D['shelf']['travel']==2.15
bpy.ops.wm.open_mainfile(filepath=str(BASE),load_ui=False)
scene=bpy.context.scene;random.seed(24020);L.materials(ROOT);L.atlas_material(ROOT)
for o in list(scene.objects):
 if o.name.startswith('V3-review-light-'):bpy.data.objects.remove(o,do_unlink=True)
fixture_by_id={f['id']:f for f in HQ['fixtures']};book_by_id={f['id']:f for f in BOOK['fixtures']}
COL={};coverage={};fixtures=[];lights=[];hero_views=[]
for zone in HQ['zones']:
 c=bpy.data.collections.new('M4.'+zone['id']);scene.collection.children.link(c);COL[zone['id']]=c
for key in ['bookstore','stairs','facade','shelf']:
 c=bpy.data.collections.new('M4.'+key);scene.collection.children.link(c);COL[key]=c
# The original base remains a separate, visible structure + hidden envelope reference.
# Hide furniture envelopes only. No collider, layout, runtime or player source is edited.
for o in bpy.data.objects:
 if o.name.startswith(('hq.v2.','bookstore.v3.','bookstore.review-only.')) and o.get('collision_source') is not None:
  if '.server.glass.' in o.name:continue
  o.hide_render=True;o.hide_set(True);o['purpose']='Exact accepted envelope reference, excluded from detail GLB'
 if o.type=='MESH' and o.data.materials:
  token=o.data.materials[0].name.removeprefix('PROPOSED_')
  replacement={'wood':'oak','stone':'concrete','plaster':'plaster','concrete':'concrete','green':'green','steel':'steel','brass':'brass','glass':'glass'}.get(token)
  if replacement and not o.hide_render:
   o.data.materials.clear();o.data.materials.append(L.MATERIALS[replacement])
   # Runtime metre-scaled planar projection. UV overlap intentional for repeating PBR.
   uv=o.data.uv_layers.active or o.data.uv_layers.new(name='UVMap')
   for p in o.data.polygons:
    ax=max(range(3),key=lambda i:abs(p.normal[i]));axes=[i for i in range(3) if i!=ax]
    for li in p.loop_indices:
     co=o.data.vertices[o.data.loops[li].vertex_index].co;uv.data[li].uv=(co[axes[0]],co[axes[1]])
# Original logo image is packed losslessly as source bytes; full UV extent unchanged.
logo_path=ROOT/'public/assets/brand/deddrop/deddrop-logo-original.jpeg'
assert hashlib.sha256(logo_path.read_bytes()).hexdigest()=='b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f'
for image in bpy.data.images:
 if image.source=='FILE':image.pack()

def ctx(zone,g='',anchor=''):
 L.context(COL[zone],g,anchor)
def group(g):
 z=g['zoneId'] if 'zoneId' in g else 'bookstore';ctx(z,g['id'],g.get('anchorId',g.get('anchor','')))
def before():return set(bpy.data.objects)
def turn(objects,p,a):
 pivot=Vector(L.XYZ(p));T=Matrix.Translation(pivot)@Matrix.Rotation(a,4,'Z')@Matrix.Translation(-pivot)
 for o in objects:o.matrix_world=T@o.matrix_world

def record(g,objects,status='MODELED_REVIEW_CANDIDATE',note=''):
 coverage[g['id']]={'name':g['name'],'zone':g.get('zoneId','bookstore'),'status':status,'objects':[o.name for o in objects],'note':note}
def panel(name,p,w=.35,h=.22,content='SERVICE / 024',side='front'):
 x,y,z=p;L.box(name+'.back',(x,y,z),(w,h,.018),'steel',.008);L.text(name+'.label',content,(x,y+h*.2,z-.01),min(.035,w*.075),'paper',side)
 for xx in [-w*.43,w*.43]:L.tube(name+'.fixing',(x+xx,y-h*.35,z-.014),(x+xx,y-h*.35,z-.01),.005,'aluminum',6)
def vent(name,p,w=.4,h=.2):
 x,y,z=p;L.box(name+'.recess',(x,y,z),(w,h,.035),'black',.01)
 for i in range(12):L.box(name+'.slat',(x-w*.45+i*w*.082,y,z-.022),(w*.03,h*.9,.025),'aluminum',.002)
def device(name,p,w=.25,h=.06,d=.16,ports=6):
 x,y,z=p;L.box(name+'.shell',(x,y+h/2,z),(w,h,d),'steel',.012)
 for i in range(ports):L.box(name+'.port',(x-w*.4+i*w*.8/max(1,ports-1),y+h*.5,z-d/2-.002),(w/(ports*1.8),h*.45,.008),'black',.002)
 L.screws(name,(x,y+h,z),w*.8,d*.7)
def headset(name,p):
 x,y,z=p;L.cable(name+'.band',[(x-.07,y+.04,z),(x-.08,y+.17,z),(x,y+.21,z),(x+.08,y+.17,z),(x+.07,y+.04,z)],.012,'black')
 for xx in [-.075,.075]:L.box(name+'.earpad',(x+xx,y+.05,z),(.045,.075,.06),'rubber',.02)
 L.tube(name+'.dock',(x,y,z),(x,y+.15,z+.035),.008,'aluminum')
 L.box(name+'.dockBase',(x,y+.008,z+.035),(.13,.016,.1),'steel')
def pcb(name,p):
 x,y,z=p;L.box(name+'.board',(x,y+.004,z),(.23,.008,.17),'pcb',.002)
 for i in range(4):
  for j in range(3):
   L.box(name+'.IC',(x-.075+i*.05,y+.012,z-.05+j*.05),(.027,.016,.028),'black',.002)
   for side in [-1,1]:L.box(name+'.trace',(x-.075+i*.05+side*.018,y+.008,z-.05+j*.05),(.008,.001,.018),'brass',0)
 L.screws(name,(x,y+.009,z),.2,.14)
def drawer(name,p,w=.5,h=.6,d=.45):
 x,y,z=p;L.box(name+'.body',(x,y+h/2,z),(w,h,d),'steel',.015)
 count=min(4,max(1,int(h/.14)));margin=min(.04,h*.12);slot=(h-2*margin)/count
 for i in range(count):
  yy=y+margin+(i+.5)*slot
  L.box(name+'.front',(x,yy,z-d/2-.007),(w-.03,slot-min(.012,slot*.15),.02),'black',.004)
  L.tube(name+'.handle',(x-w*.18,yy,z-d/2-.032),(x+w*.18,yy,z-d/2-.032),.009,'aluminum')
def coil(name,p,r=.08):
 for i in range(4):L.torus(name+'.coil',(p[0],p[1]+i*.012,p[2]),r,.006,'rubber')
 L.box(name+'.tag',(p[0]+r,p[1]+.025,p[2]),(.035,.025,.02),'paper',.002)

def paper_cluster(name,p):
 x,y,z=p
 for i in range(3):L.sheet(name+f'.page{i}',(x+i*.006,y+i*.002,z-i*.005))
 L.notebook(name+'.notes',(x+.14,y,z+.01));L.text(name+'.date','SHIFT 024 / OCT 20',(x,y+.01,z-.08),.014,'black','up')
def chair_for(f,name):
 x,z=f['centerXZ'];id=f['id']
 if id.startswith('WORK-A'):L.taskchair(name,(x-.9,-5.2,z),-math.pi/2)
 elif id.startswith('WORK-B'):L.taskchair(name,(x+.9,-5.2,z),math.pi/2)
 else:
  side=1 if id=='CMD-02' else -1
  for dx in ([-.65,.65] if id=='CMD-01' else [0]):
   L.taskchair(name,(x+dx,-5.2,z+side*(f['footprintM'][1]/2+.32)),0 if side>0 else math.pi)

def base_hq():
 for f in HQ['fixtures']:
  if f['id']=='LOGO-01':continue
  id=f['id'];ctx(f['zoneId'],'ASSEMBLY:'+id,id);x,z=f['centerXZ'];w,d=f['footprintM'];h=f['proposedHeightM'];y=-5.2;start=before()
  if id.startswith(('CMD-0','WORK-','REP-01','LOU-03')) and id!='CMD-04':L.desk(id,(x,y,z),(w,h,d))
  elif id.startswith('SRV-'):
   # Actual front is -X (west), so local width/depth are swapped before rotating.
   localw=d;locald=w
   for xx in [-localw/2+.035,localw/2-.035]:
    for zz in [-locald/2+.035,locald/2-.035]:L.box(id+'.upright',(x+xx,y+h/2,z+zz),(.06,h,.06),'steel')
   for yy in [y+.035,y+h-.035]:L.box(id+'.cap',(x,yy,z),(localw,.07,locald),'black',.014)
   L.box(id+'.rear',(x,y+h/2,z+locald/2-.018),(localw-.07,h-.14,.025),'steel')
   for xx in [-localw/2+.07,localw/2-.07]:L.box(id+'.19inchRail',(x+xx,y+h/2,z-locald/2+.06),(.03,h-.2,.025),'aluminum')
   turn(before()-start,(x,y,z),math.pi/2)
  elif id in ['LOU-01','LOU-02']:
   for xx in [-w/2+.12,w/2-.12]:
    for zz in [-d/2+.1,d/2-.1]:L.box(id+'.leg',(x+xx,y+.09,z+zz),(.065,.18,.065),'oak')
   L.box(id+'.base',(x,y+.29,z),(w-.1,.25,d-.06),'fabric',.06)
   count=3 if id=='LOU-01' else 1
   for i in range(count):L.cushion(id+'.cushion',(x-w*.43+(i+.5)*(w*.86/count),y+.49,z-.06),(w*.86/count-.018,.17,d*.72),'fabric')
   L.box(id+'.back',(x,y+h*.68,z+d/2-.09),(w-.08,h*.62,.16),'fabric',.055)
   for xx in [-w/2+.06,w/2-.06]:L.box(id+'.arm',(x+xx,y+.55,z),(.12,.3,d-.03),'fabric',.05)
  elif id in ['STO-01','LOU-04']:
   for xx in [-w/2+.03,w/2-.03]:L.box(id+'.side',(x+xx,y+h/2,z),(.055,h,d),'steel')
   for yy in [.05,h*.32,h*.64,h-.04]:L.box(id+'.shelf',(x,y+yy,z),(w,.045,d),'oak')
  elif id in ['CMD-04','LORE-01']:
   # Hanging assembly: ceiling rods resolve the pre-existing absence of a nearby wall.
   L.box(id+'.panel',(x,y+h/2,z),(w,h,d),'black',.015)
   for zz in [z-d*.38,z+d*.38]:L.tube(id+'.structuralHanger',(x,y+h,zz),(x,-.8,zz),.018,'steel')
  elif id=='PAN-01':
   L.box(id+'.cabinet',(x,y+h/2,z),(w,h-.05,d),'green',.015);L.box(id+'.top',(x,y+h-.025,z),(w,.05,d),'oak',.012)
   for xx in [-w/3,0,w/3]:L.box(id+'.front',(x+xx,y+h*.48,z-d/2-.012),(w/3-.018,h-.1,.025),'green')
  else:drawer(id,(x,y,z),w,h,d)
  fixtures.append({'id':id,'anchorXZ':[x,z],'nativeObjects':[o.name for o in before()-start]})
base_hq()

# Render-review fixture lighting; all positions have a modeled mount and load path.
def area(name,p,target,power=150,color=(.8,.9,1),size=2):
 data=bpy.data.lights.new(name,'AREA');data.energy=power;data.color=color;data.shape='DISK';data.size=size
 o=bpy.data.objects.new(name,data);scene.collection.objects.link(o);o.location=L.XYZ(p);o.rotation_euler=(Vector(L.XYZ(target))-o.location).to_track_quat('-Z','Y').to_euler();lights.append(name)

def hq_detail(g):
 id=int(g['id'].split('-')[-1]);a=g['anchorId'];zone=g['zoneId'];f=fixture_by_id.get(a);start=before();group(g)
 if f:x,z=f['centerXZ'];h=f['proposedHeightM'];w,d=f['footprintM'];y=-5.2+h
 else:
  zb=next(q for q in HQ['zones'] if q['id']==zone)['bounds'];x=sum(zb['x'])/2;z=sum(zb['z'])/2;y=-5.2;w=1;d=1
 n=g['id']
 if id in (116,118,172,175,176,184):
  record(g,[],'RESERVED_CONSTRAINT' if id!=176 else 'RUNTIME_CAMERA_REVIEW_PENDING','No new mesh by design; clearance/optional UI/runtime acceptance is not inferred from static authoring.');return
 if id<=8:
  if id==1:L.box(n,(-2.45,-5.198,17.94),(2.36,.004,.28),'aluminum',0)
  elif id==2:
   for k in range(12):L.box(n+'.bootPolish',(-2.8+(k%3)*.3,-5.198,16.1+(k//3)*.3),(.18,.001,.1),'concrete',0)
  elif id in (3,5,6):panel(n,(-.6,-3.6+(id-3)*.12,17.83),.52,.22,'STAIRS  /  RETURN' if id!=6 else 'SERVICE  /  STANDBY')
  elif id==4:
   L.box(n+'.housing',(-2.45,-.89,16.8),(1.1,.18,.2),'steel');L.box(n+'.diffuser',(-2.45,-.985,16.8),(1,.015,.13),'warm');area(n,(-2.45,-1,16.8),(-2.45,-5.2,16.8),95)
  elif id==7:
   for xx in [-3.28,-1.62]:L.tube(n+'.acceptedRailEndCap',(xx,-4.046667,19.786),(xx,-4.046667,19.794),.032,'brass',16)
  else:L.box(n+'.joint',(-2.45,-5.195,17.7),(2.36,.008,.02),'rubber',0)
 elif id in (9,19,36,42,50,54,60,67):
  total=3 if id==9 else 2 if id in (19,36,50,60) else 1
  displayStart=before()
  spacing=.36 if a.startswith('WORK-') else .75 if id==9 else .61
  for k in range(total):L.monitor(n+f'.{k}',(x+(k-(total-1)/2)*spacing,y,z+d*.22),.35 if a.startswith('WORK-') else .71 if id!=42 else 1.12,.39,('CREATIVE OPS','EVENT LOG','NODE HEALTH')[k%3],id==67 or (id==60 and k==1))
  if a.startswith('WORK-'):turn(before()-displayStart,(x,y,z),math.pi/2 if a.startswith('WORK-A') else -math.pi/2)
  elif a=='CMD-02':turn(before()-displayStart,(x,y,z),math.pi)
 elif id in (10,37,61):
  deviceStart=before()
  total=2 if id==10 else 1
  for k in range(total):
   xx=x+(k-(total-1)/2)*1.3;L.keyboard(n,(xx,y,z-d*.27));L.box(n+'.wristPad',(xx,y+.023,z-d*.27+.115),(.45,.04,.055),'rubber',.015)
  if a.startswith('WORK-'):turn(before()-deviceStart,(x,y,z),math.pi/2 if a.startswith('WORK-A') else -math.pi/2)
 elif id in (11,24,41,47,52,59,65,71):chair_for(f,n)
 elif id in (12,38,48):device(n,(x+w*.3,y,z),.25,.07,.17,8)
 elif id in (13,53,63):
  for yy in [y-.16,y-.23]:L.tube(n+'.tray',(x-w*.4,yy,z+d*.4),(x+w*.4,yy,z+d*.4),.008)
  for k in range(10):L.tube(n+'.basketRung',(x-w*.4+k*w*.08,y-.23,z+d*.28),(x-w*.4+k*w*.08,y-.23,z+d*.44),.006)
  L.cable(n+'.loom',[(x,y-.16,z+d*.4),(x+w*.38,y-.2,z+d*.4),(x+w*.38,-5.18,z+d*.4)],.014)
 elif id in (14,49):
  for k in range(2 if id==14 else 1):headset(n,(x-w*.35+k*.25,y,z+d*.15))
 elif id in (15,20,21,35,39,40,44,51,57,64,68,80,127,162):paper_cluster(n,(x-w*.25,y+.002,z-d*.1))
 elif id in (16,46,139):
  L.mug(n,(x+w*.34,y,z+d*.2))
  if id==139:L.mug(n+'.second',(x-w*.34,y,z-d*.2))
 elif id in (17,135,140):L.box(n+'.contactPolish',(x,y+.001,z-d/2+.03),(w*.7,.001,.025),'oak',0)
 elif id in (18,34,171,184):
  # Small supported lights around device/identity frame; never alter logo pixels.
  if id==171:
   for xx in [-3.1,3.1]:L.box(n+'.sideWasher',(xx,-2.8,-.93),(.07,2.8,.08),'cyan' if xx<0 else 'magenta')
  elif f and a!='LOGO-01':L.box(n+'.indicator',(x+w*.35,y+.02,z+d*.3),(.035,.008,.012),'cyan')
 elif id in (22,43,55,56,69,83):
  L.box(n+'.tablet',(x+w*.22,y+.016,z-d*.15),(.24,.032,.17),'black',.014);L.box(n+'.surface',(x+w*.22,y+.034,z-d*.15),(.21,.004,.14),'pcb' if id==83 else 'steel');L.tube(n+'.stylus',(x+w*.12,y+.04,z-.04),(x+w*.3,y+.04,z-.04),.004,'aluminum',8)
 elif id==23:drawer(n,(x-w*.33,-5.2,z),.4,.65,d*.8)
 elif id in (25,26,27,28,29):
  if id==25:
   L.box(n+'.mapBase',(x,y+.003,z),(w*.85,.006,d*.8),'paper',.001)
   for k in range(9):L.cable(n+'.contour',[(x-w*.35,y+.008,z-d*.32+k*.07),(x-.18,y+.008,z-.26+k*.07),(x+.2,y+.008,z-.3+k*.07),(x+w*.35,y+.008,z-.23+k*.07)],.0015,'green')
   L.text(n+'.legend','NORTH QUAY / SECTOR 024',(x,y+.009,z-d*.28),.026,'black','up')
  elif id==26:L.box(n+'.protectivePlate',(x,y+.012,z),(w*.88,.006,d*.84),'glass',.004)
  elif id==27:
   for k,t in enumerate(['REVIEW','BUILD','VERIFY']):L.text(n,t,(x-w*.3+k*w*.3,y+.017,z+d*.32),.026,'black','up')
  elif id==28:device(n,(x+w*.35,y-.08,z+d*.35),.12,.04,.05,2)
  else:L.box(n+'.ceilingRail',(x,-.95,z),(w,.15,.15),'steel');area(n,(x,-1.1,z),(x,y,z),130,(1,.88,.72),1.5)
 elif id==165:
  # Full-frame photographs of the actual earlier native V3 fitout, not borrowed art.
  for k,filename in enumerate(['V3-bookstore-enter-see-left-cashier.png','V3-stair-turn-landing.png','V3-HQ-arrival-servers-on-right.png']):
   photo=ROOT/'production/generated/m2-pair/renders'/filename
   image=bpy.data.images.load(str(photo),check_existing=True);image.pack()
   material=bpy.data.materials.new(n+'.original-native-photo'+str(k));material.use_nodes=True
   shader=material.node_tree.nodes.get('Principled BSDF');shader.inputs['Roughness'].default_value=.8
   texture=material.node_tree.nodes.new('ShaderNodeTexImage');texture.image=image;material.node_tree.links.new(texture.outputs['Color'],shader.inputs['Base Color'])
   zz=z-.7+k*.7;xx=x+.064;yy=-4.18;ww=.48;hh=ww*720/1280
   L.box(n+'.paperFrame',(xx-.002,yy,zz),(.004,hh+.04,ww+.04),'paper',.001)
   o=L.mesh(n+'.constructionPhoto',[(xx,yy-hh/2,zz+ww/2),(xx,yy-hh/2,zz-ww/2),(xx,yy+hh/2,zz-ww/2),(xx,yy+hh/2,zz+ww/2)],[(0,1,2,3)],'paper')
   o.data.materials.clear();o.data.materials.append(material)
   for li,uv in zip(o.data.polygons[0].loop_indices,[(0,0),(1,0),(1,1),(0,1)]):o.data.uv_layers.active.data[li].uv=uv
 elif id in (30,31,32,33,163,164,166,167,168):
  # Board's front faces east at X, use real hanging rails established in base_hq.
  xx=x+.062;yy=-4.8+(id%3)*.45;zz=z-d*.35+(id%4)*.4
  if id==168:
   L.text(n+'.month','OCT / SHIFT 024',(xx,-4.44,z-.65),.036,'paper','east')
   for day in range(1,32):L.text(n+'.day',str(day),(xx,-4.52-((day-1)//7)*.065,z-.7+((day-1)%7)*.09),.026,'paper','east')
  elif id in (30,163):L.text(n,'CREATIVE SYSTEMS\nSHIFT 024  /  20 OCT\nBUILD  -  REVIEW  -  VERIFY',(xx,-3.6,z),.075,'paper','east')
  elif id in (31,166):L.tube(n+'.pin',(xx-.01,yy,zz),(xx+.01,yy,zz),.012,'brass',8)
  elif id==33:L.box(n+'.tray',(xx+.08,-4.9,z),(.18,.035,d*.85),'aluminum')
  else:
   L.box(n+'.paper',(xx,yy,zz),(.004,.22,.3),'paper',.002);L.text(n+'.heading','TASK 024',(xx+.004,yy+.05,zz),.028,'black','east')
 elif id in (45,58,76):L.lamp(n,(x-w*.36,y,z+d*.25))
 elif id in (62,78):pcb(n,(x-(.35 if id==78 else 0),y+.01,z-.19))
 elif id==66:
  for k in range(3):device(n,(x-w*.28+k*.25,y,z+d*.22),.2,.09,.12,1)
 elif id==84:
  for k in [-1,1]:L.torus(n+'.goggleLens',(x+k*.045,y+.018,z),.038,.006,'black')
  L.tube(n+'.bridge',(x-.012,y+.018,z),(x+.012,y+.018,z),.004,'aluminum')
 elif id==70:L.box(n+'.glassesCase',(x+w*.25,y+.018,z-d*.22),(.16,.036,.065),'black',.024)
 elif id in range(72,86):
  if id==72:L.box(n+'.ESDmat',(x,y+.004,z),(w*.75,.008,d*.68),'pcb',.009)
  elif id==73:
   L.box(n+'.caddy',(x-w*.33,y+.04,z),(.4,.08,.16),'oak',.014)
   for k in range(6):L.tube(n+'.precisionDriver',(x-w*.38+k*.06,y+.04,z),(x-w*.38+k*.06,y+.23+(k%3)*.02,z),.008,'aluminum',8)
  elif id==81:
   L.box(n+'.board',(x,y+.48,z+d*.4),(w*.8,.7,.035),'steel')
   for dx in [-w*.35,w*.35]:L.tube(n+'.backSupport',(x+dx,y,z+d*.4),(x+dx,y+.82,z+d*.4),.015,'steel')
   for k in range(12):
    xx=x-w*.35+k*w*.063;L.tube(n+'.tool',(xx,y+.27,z+d*.37),(xx,y+.66,z+d*.37),.012,'brass' if k%3 else 'black')
    L.tube(n+'.hook',(xx,y+.5,z+d*.4),(xx,y+.5,z+d*.35),.005,'aluminum')
  elif id==74:device(n+'.station',(x+w*.25,y,z),.28,.15,.25,2);L.tube(n+'.coldIron',(x+.1,y+.05,z-.2),(x+.3,y+.08,z-.2),.009,'steel')
  elif id==75:
   L.box(n+'.base',(x-w*.12,y+.018,z),(.18,.036,.14),'steel',.012)
   for dx in [-.07,.07]:
    L.tube(n+'.arm',(x-w*.12,y+.036,z),(x-w*.12+dx,y+.17,z),.006,'aluminum',8)
    L.box(n+'.clamp',(x-w*.12+dx,y+.18,z),(.035,.018,.012),'aluminum',.002)
  elif id==79:
   L.box(n+'.tray',(x-w*.2,y+.012,z),(.27,.024,.19),'aluminum',.012)
   for k in range(12):L.tube(n+'.spareBolt',(x-.25+(k%4)*.04,y+.027,z-.06+(k//4)*.04),(x-.25+(k%4)*.04,y+.035,z-.06+(k//4)*.04),.008,'steel',6)
  elif id==77:
   for k in range(3):L.torus(n+'.fan',(x+.2+k*.3,y+.035,z-.14),.09,.012,'black');L.tube(n+'.hub',(x+.2+k*.3,y,z-.14),(x+.2+k*.3,y+.055,z-.14),.025,'steel')
  elif id==82:
   for k in range(6):L.box(n+'.bin',(x-.25+(k%3)*.24,y+.05+(k//3)*.13,z),(.2,.1,.3),'steel',.015)
  elif id==85:coil(n,(x,y,z),.1)
 elif 86<=id<=109:
  kind=(id-86)%4;rackindex=int(a[-2:]);start=before();depth=f['footprintM'][0];width=f['footprintM'][1];base=-5.2
  if kind==0:
   for sx in [-1,1]:
    L.box(n+'.doorRail',(x+sx*(width/2-.04),base+h/2,z-depth/2-.006),(.045,h-.11,.035),'steel')
    for yy in [.18,h-.18]:L.tube(n+'.hinge',(x+sx*(width/2-.035),base+yy-.035,z-depth/2-.015),(x+sx*(width/2-.035),base+yy+.035,z-depth/2-.015),.015,'aluminum')
   for k in range(18):L.box(n+'.perforatedDoorSlat',(x-width*.42+k*width*.049,base+h/2,z-depth/2-.017),(.012,h-.18,.012),'black',.002)
   L.tube(n+'.doorHandle',(x+width*.3,base+1,z-depth/2-.04),(x+width*.3,base+1.16,z-depth/2-.04),.014,'aluminum')
  elif kind==1:
   for row in range(15):
    yy=base+.15+row*.13
    L.box(n+'.rackUnit',(x,yy,z-depth*.31),(width-.12,.112,depth*.31),'steel',.006)
    for k in range(10):L.box(n+'.vent',(x-width*.35+k*width*.067,yy,z-depth*.47),(.018,.066,.008),'black',0)
    for xx in [-width*.41,width*.41]:L.tube(n+'.cageNut',(x+xx,yy,z-depth*.48),(x+xx,yy,z-depth*.485),.007,'aluminum',6)
  elif kind==2:
   for k in range(6):
    xx=x-width*.3+k*.04;L.cable(n+'.patch',[(xx,base+.4,z-depth*.49),(xx-.03,base+.65,z-depth*.51),(x-width*.41,base+.9+k*.16,z-depth*.48)],.006,'cyan' if k%3==0 else 'rubber')
  else:
   L.text(n+'.rackID',a,(x,base+h-.14,z-depth*.52),.06,'paper')
   for row in range(12):
    for k in range(3):L.box(n+'.statusLED',(x+width*.2+k*.018,base+.2+row*.15,z-depth*.49),(.008,.006,.004),'cyan' if (row+k+rackindex)%5 else 'warm',0)
  turn(before()-start,(x,base,z),math.pi/2)
 elif 110<=id<=117:
  if id==110:
   for xx in [6.25,10.75]:
    for yy in [-5.16,-.84]:L.box(n+'.glazingTrack',(xx,yy,10.55),(.1,.08,8.18),'steel')
   for zz in [6.5,9,11.5,13.1,14.5,14.6]:L.box(n+'.mullion',(6.25,-3,zz),(.1,4.32,.045),'steel')
  elif id in (111,112):
   # Display approved open leaf; exact 1.30m route retained, no runtime hinge introduced.
   for zz in [11.845,13.115]:L.box(n+'.leafEdge',(6.36,-4,zz),(.05,2.4,.035),'steel')
   for yy in [-5.18,-2.82]:L.box(n+'.leafRail',(6.36,yy,12.48),(.05,.04,1.27),'steel')
   if id==111:L.tube(n+'.handle',(6.31,-4.2,12.9),(6.31,-3.9,12.9),.015,'aluminum')
   else:L.box(n+'.closer',(6.29,-2.9,13.09),(.12,.08,.2),'steel')
  elif id==113:
   for zz in [7.5,8.75,10,11.25,12.5,13.75]:L.box(n+'.bay',(7.8,-5.197,zz),(.55,.003,.025),'paper',0)
  elif id==114:
   for yy in [-1.4,-4.7]:
    ventStart=before();vent(n,(10.98,yy,10.5),.4,.25);turn(before()-ventStart,(10.98,yy,10.5),math.pi/2)
  elif id==115:panel(n,(6.19,-3.3,14.5),.04,.25,'22 C','west')
  else:panel(n,(8.5,-3.2,14.54),.5,.22,'SERVICE AISLE')
 elif 119<=id<=128:
  if id in (119,126):
   L.box(n+'.door',(x,y-h/2,z-d/2-.02),(w-.06,h-.08,.025),'steel',.016)
   for yy in [-5.2+.15,-5.2+h-.15]:L.tube(n+'.hinge',(x-w/2+.02,yy,z-d/2-.03),(x-w/2+.02,yy+.06,z-d/2-.03),.012,'aluminum')
  elif id in (120,124):panel(n,(x,y-.3,z-d/2-.04),w*.7,.25,'BACKUP / 98%' if id==120 else 'LOAD / NOMINAL')
  elif id==121:vent(n,(x,-5.03,z-d/2-.04),w*.75,.18)
  elif id==122:panel(n,(x,-4.7,z-d/2-.04),w*.7,.13,'KEEP CLEAR')
  elif id==123:
   for xx in [-w*.4,w*.4]:L.box(n+'.bracket',(x+xx,-5.17,z),( .07,.06,d),'steel');L.screws(n,(x+xx,-5.135,z),.04,d*.8)
  elif id==125:L.cable(n+'.conduit',[(x,y,z+.2),(x,-1.3,z+.2),(9.8,-1.3,z+.2)],.03,'steel')
  elif id==128:L.box(n+'.lamp',(x,y+.05,z),(.25,.03,.15),'warm')
 elif 129<=id<=144:
  if id in (129,132,133,136):
   # Main curved/bevel upholstery and feet are authored once in the anchor assembly.
   record(g,[o for o in COL[zone].objects if o.get('anchorId')==a],'ASSEMBLY_AND_MATERIAL_REVIEW_CANDIDATE','Seating envelope and contact verified separately.');return
  elif id in (130,131):
   L.cushion(n+'.softgoods',(x-w*.28,y+.015,z),(w*.28,.13,d*.5),'fabric')
   for k in range(4):L.cable(n+'.seam',[(x-w*.42+k*.03,y+.085,z-d*.2),(x-w*.38+k*.03,y+.09,z),(x-w*.42+k*.03,y+.085,z+d*.2)],.0017,'paper')
  elif id in (134,137):paper_cluster(n,(x,y+.002,z))
  elif id==138:
   L.box(n+'.tray',(x,y+.018,z),(.3,.036,.24),'oak',.014)
   for k in range(6):L.tube(n+'.token',(x-.1+k*.04,y+.036,z),(x-.1+k*.04,y+.046,z),.012,'brass',12)
  elif id==141:L.screws(n,(x,y,z),w*.7,d*.7)
  elif id==142:device(n,(x,y,z),.25,.25,.18,2)
  elif id==143:
   for k in range(3):L.tube(n+'.posterRoll',(x-.12+k*.12,y-.35,z),(x-.12+k*.12,y-.05,z),.04,'paper',16)
  elif id==144:L.box(n+'.tissueBox',(x,y+.06,z),(.2,.12,.13),'paper',.014);L.sheet(n+'.tissue',(x,y+.12,z),.12,.12)
 elif 145<=id<=152:
  if id==145:
   cut=L.box(n+'.TEMP-cut',(x,y-.075,z),(.54,.35,.36),'black',0)
   for targetName in ['PAN-01.top','PAN-01.cabinet']:
    target=bpy.data.objects[targetName];mod=target.modifiers.new('Actual basin recess','BOOLEAN');mod.solver='EXACT';mod.operation='DIFFERENCE';mod.object=cut
    bpy.context.view_layer.objects.active=target;bpy.ops.object.modifier_apply(modifier=mod.name)
   bpy.data.objects.remove(cut,do_unlink=True)
   for dx in [-.26,.26]:L.box(n+'.basinWall',(x+dx,y-.05,z),(.015,.1,.35),'aluminum',.004)
   for dz in [-.17,.17]:L.box(n+'.basinWall',(x,y-.05,z+dz),(.53,.1,.015),'aluminum',.004)
   # Basin has real depth and rim, no capped cube pretending to be an opening.
   for dx in [-.28,.28]:L.box(n+'.sinkRim',(x+dx,y+.007,z),(.025,.014,.4),'aluminum')
   for dz in [-.2,.2]:L.box(n+'.sinkRim',(x,y+.007,z+dz),(.58,.014,.025),'aluminum')
   L.box(n+'.basin',(x,y-.1,z),(.53,.02,.35),'aluminum',.025)
   L.cable(n+'.faucet',[(x,y,z+.2),(x,y+.25,z+.2),(x,y+.28,z),(x,y+.2,z)],.014,'aluminum')
   L.tube(n+'.drain',(x,y-.09,z),(x,y-.08,z),.025,'black')
  elif id==146:
   L.tube(n+'.kettle',(x+w*.32,y,z),(x+w*.32,y+.22,z),.09,'aluminum',24);L.torus(n+'.handle',(x+w*.32+.1,y+.13,z),.06,.015,'black','z');L.mug(n+'.cup',(x-w*.33,y,z))
  elif id==147:
   L.tube(n+'.pot',(x-w*.3,y,z+.1),(x-w*.3,y+.12,z+.1),.045,'ceramic')
   for k in range(4):L.tube(n+'.utensil',(x-w*.3+k*.012,y+.08,z+.1),(x-w*.3+k*.012,y+.25,z+.1),.004,'aluminum',8)
  elif id in (148,149):
   for k in range(3):L.tube(n+'.jar',(x+w*.24+k*.1,y,z),(x+w*.24+k*.1,y+.14,z),.04,'ceramic',20)
  elif id==150:L.cable(n+'.towelRail',[(x+.5,y-.13,z-.35),(x+.8,y-.13,z-.35)],.008,'aluminum');L.box(n+'.cloth',(x+.65,y-.22,z-.35),(.18,.22,.015),'fabric',.012)
  elif id==151:L.torus(n+'.waterMark',(x-.15,y+.001,z),.055,.001,'aluminum')
  else:L.box(n+'.bin',(x-w*.3,-5,z),(.3,.4,.3),'black',.025)
 elif 153<=id<=161:
  if a=='STO-01':z=z-.72+(id-153)*.34
  else:x=x-.4+(id-158)*.2
  if id in (154,157):
   for k in range(3):coil(n,(x,y*.0-4.85+k*.4,z),.09)
  elif id in (160,161):panel(n,(x,y-.3,z-d/2-.02),w*.7,.16,'STOCK / 024')
  else:
   for k in range(3):L.box(n+'.stockCase',(x,-5.05+k*.42,z),(.47 if a=='STO-01' else .18,.28,.28),'paper' if id in (153,159) else 'steel',.02);L.text(n+'.ID','DD / '+str(24+k),(x,-4.94+k*.42,z-.145),.022,'black')
 elif 169<=id<=174:
  if id==169:record(g,[bpy.data.objects['hq.identity_wall.ORIGINAL_LOGO']],'IMMUTABLE_SOURCE_PRESENT','Byte hash and full UV range verified; shader color parity in runtime remains M5.');return
  if id==170:
   h=5.6*858/1536
   for xx in [-2.86,2.86]:L.box(n+'.frame',(xx,-2.67,-.96),(.09,h+.18,.07),'steel')
   for yy in [-2.67-h/2-.05,-2.67+h/2+.05]:L.box(n+'.frame',(0,yy,-.96),(5.8,.09,.07),'steel')
  elif id==173:
   for xx in [-3.5,3.5]:
    L.box(n+'.backdrop',(xx,-2.8,-.986),(1,3.7,.015),'concrete',0)
    for k in range(12):L.box(n+'.stencil',(xx+(.2 if k%3 else -.2),-4.2+k*.23,-.974),(.24 if k%2 else .45,.015,.004),'cyan' if xx<0 else 'magenta',0)
  elif id==174:
   # A controlled quarter-circle elbow keeps the feed below the real ceiling.
   # Unconstrained AUTO handles overshot above the ceiling at this long 90-degree turn.
   feed=L.cable(n+'.concealedFeed',[(-3.05,-4.9,-.97),(-3.05,-1.28,-.97),(-2.87,-1.1,-.97),(3.05,-1.1,-.97)],.012)
   points=feed.data.splines[0].bezier_points;k=.18*.5522847498
   for b in points:b.handle_left_type='FREE';b.handle_right_type='FREE'
   for b,left,right in zip(points,[(-3.05,-4.9,-.97),(-3.05,-2,-.97),(-2.87-k,-1.1,-.97),(1,-1.1,-.97)],[(-3.05,-3,-.97),(-3.05,-1.28+k,-.97),(-2,-1.1,-.97),(3.05,-1.1,-.97)]):
    b.handle_left=L.XYZ(left);b.handle_right=L.XYZ(right)
 elif 177<=id<=188:
  if id==177:
   for zz in [2,6,10,14,17.6]:
    L.box(n+'.web',(0,-1.03,zz),(22,.28,.08),'steel')
    for yy in [-.89,-1.17]:L.box(n+'.flange',(0,yy,zz),(22,.04,.25),'steel')
  elif id in (178,179):
   for xx in ([-7,7] if id==178 else [9.9]):
    for dx in [-.18,.18]:L.tube(n+'.ladderRail',(xx+dx,-1.4,1),(xx+dx,-1.4,17),.015,'steel')
    for zz in range(1,18):L.tube(n+'.rung',(xx-.18,-1.4,zz),(xx+.18,-1.4,zz),.012)
    for zz in [2,6,10,14,17]:L.tube(n+'.suspension',(xx,-.8,zz),(xx,-1.4,zz),.012,'aluminum')
  elif id in (180,181):
   xx=10.3 if id==180 else 7.1
   L.box(n+'.duct',(xx,-1.3,10),(.45,.45,9),'aluminum',.035)
   for zz in [6,8,10,12,14]:
    L.box(n+'.joint',(xx,-1.3,zz),(.47,.47,.025),'steel');L.tube(n+'.hanger',(xx,-.8,zz),(xx,-1.55,zz),.012)
    if id==181:L.box(n+'.grille',(xx,-1.54,zz),(.38,.02,.5),'black')
  elif id in (182,183):
   for xx in ([2.1,-8,-6] if id==182 else [-2.7]):
    for zz in [4,9,14]:
     L.box(n+'.housing',(xx,-1.05,zz),(1.4,.12,.2),'steel');L.box(n+'.diffuser',(xx,-1.115,zz),(1.3,.015,.13),'warm')
     for dx in [-.5,.5]:L.tube(n+'.drop',(xx+dx,-.8,zz),(xx+dx,-.99,zz),.009)
     area(n+str(xx)+str(zz),(xx,-1.15,zz),(xx,-5.2,zz),110,(1,.9,.8))
  elif id==185:
   for xx in [-8,2,8]:
    for zz in [3,10,16]:L.tube(n+'.stub',(xx,-.8,zz),(xx,-1.01,zz),.014,'brass');L.torus(n+'.sprinkler',(xx,-1.02,zz),.035,.006,'brass')
  elif id==186:L.box(n+'.access',(8,-.82,16),(.8,.04,.8),'steel');L.screws(n,(8,-.844,16),.68,.68)
  elif id==187:
   for zz in range(2,18,2):L.tube(n+'.conduit',(10.8,-1.7,zz),(10.8,-1.7,zz+1.95),.027,'steel');L.box(n+'.clamp',(10.8,-1.7,zz),(.12,.1,.045),'aluminum')
  elif id==188:
   for xx in [-9,-6,8]:
    for zz in [3,6,9,12]:L.box(n+'.absorber',(xx,-.87,zz),(1,.14,1.6),'fabric',.02)
 record(g,before()-start)
for g in HG:hq_detail(g)
print('HQ_GROUPS_AUTHORED',len(coverage),flush=True)

def base_bookstore():
 for f in BOOK['fixtures']:
  id=f['id'];ctx('bookstore','ASSEMBLY:'+id,id);x,z=f['center'];w,d=f['footprint'];h=f['height']
  if id.startswith(('LIB','ISLE','ARCH','STOCK')):
   if id.startswith(('LIB','ISLE')):
    # Shelving side faces along X, long display axis Z. Wood backing within approved hull.
    for zz in [-d/2+.025,d/2-.025]:L.box(id+'.side',(x,h/2,z+zz),(w,h,.05),'oak',.012)
    if id.startswith('LIB'):L.box(id+'.back',(x+(.29 if x>0 else -.29),h/2,z),(.055,h,d),'oak')
    else:L.box(id+'.spine',(x,h/2,z),(.045,h,d),'oak')
    rows=6 if id.startswith('LIB') else 4
    for row in range(rows+1):L.box(id+'.shelf',(x,.065+row*(h-.13)/rows,z),(w,.045,d),'oak',.006)
    L.box(id+'.crown',(x,h-.03,z),(w+.015,.06,d+.015),'oak',.015)
   else:
    # Real cabinet back, side walls and visible shelves; archive is not a translucent volume.
    for xx in [-w/2+.025,w/2-.025]:L.box(id+'.side',(x+xx,h/2,z),(.05,h,d),'oak',.008)
    L.box(id+'.back',(x,h/2,z+d/2-.025),(w,h,.05),'oak')
    for row in range(6):L.box(id+'.shelf',(x,.07+row*(h-.14)/5,z),(w,.045,d),'oak')
  elif id.startswith('READ-') and id!='READ-03':
   for dx in [-w*.36,w*.36]:
    for dz in [-d*.35,d*.35]:L.box(id+'.foot',(x+dx,.12,z+dz),(.055,.24,.055),'oak',.014)
   L.box(id+'.seatFrame',(x,.32,z),(.68,.24,.65),'oak',.025)
   L.cushion(id+'.seat',(x,.49,z),(.69,.18,.67),'fabric')
   L.cushion(id+'.back',(x,.77,z-.31),(.74,.46,.13),'fabric',.004)
   for dx in [-.35,.35]:L.box(id+'.arm',(x+dx,.65,z),(.12,.24,.7),'fabric',.045)
  elif id=='CASH-02':
   L.box(id+'.seat',(x,.725,z),(.49,.07,.49),'oak',.035)
   for dx in [-.18,.18]:
    for dz in [-.18,.18]:L.tube(id+'.leg',(x+dx,.01,z+dz),(x+dx,.7,z+dz),.025,'oak')
   L.tube(id+'.footrest',(x-.18,.28,z-.18),(x+.18,.28,z-.18),.016,'brass')
  elif id=='ENT-01':L.box(id+'.mat',(x,.0125,z),(w,.025,d),'fabric',.005)
  else:
   L.desk(id,(x,0,z),(w,h,d))
   if id=='CASH-01':
    L.box(id+'.front',(x,h*.48,z-d/2+.04),(w-.08,h*.85,.05),'green',.012)
    for dx in [-w*.32,0,w*.32]:L.box(id+'.raisedPanel',(x+dx,h*.46,z-d/2+.009),(w*.27,h*.65,.015),'oak',.01)
base_bookstore()

def inventory(n,f,count=110,rare=False):
 x,z=f['center'];w,d=f['footprint'];height=f['height'];side=f['id'].startswith(('LIB','ISLE'))
 rows=5 if f['id'].startswith('LIB') else 3 if f['id'].startswith('ISLE') else 5 if rare else 1
 per=max(1,count//rows)
 for row in range(rows):
  yy=(.0875+row*(height-.13)/(6 if f['id'].startswith('LIB') else 4)) if side else (.0925+row*(height-.14)/5 if rare else height)
  usable=(d-.16) if side else (w-.17);step=usable/per;start=before()
  for k in range(per):
   v=(row*31+k*7)%96;spine=min(step*.9,.036+(v%4)*.006);bh=.17+(v%8)*.019
   pos=(x+(-.19 if x>0 else .19),yy,z-usable/2+(k+.5)*step) if side else (x-usable/2+(k+.5)*step,yy,z)
   # Local +Z-facing construction is turned toward the shop aisle after authoring.
   if side:
    startbook=before();L.book(n+f'.{row}.{k}',pos,spine,bh,.15+((v//8)%4)*.025,v)
    # Printed titles already exist in the original jacket atlas; avoid duplicate
    # extruded microtype, which wastes geometry and complicates distant LODs.
    turn(before()-startbook,pos,math.pi/2 if x>0 else -math.pi/2)
   else:L.book(n+f'.{row}.{k}',pos,spine,bh,.2,v)
  if side and f['id'].startswith('ISLE'):
   # Both faces are stocked, second run doesn't occupy corridor space.
   for k in range(per):
    pos=(x+(.22 if x>0 else -.22),yy,z-usable/2+(k+.5)*step);s=before();L.book(n+'.opposite',pos,min(.06,step*.82),.19+(k%3)*.025,.13,k+row);turn(before()-s,pos,-math.pi/2 if x>0 else math.pi/2)

def open_book(n,p,w=.29,d=.23):
 x,y,z=p
 for side in [-1,1]:
  for layer in range(3):
   verts=[];faces=[]
   for j in range(7):
    for i in range(9):
     u=i/8;verts.append((x+side*u*w/2,y+.012+.018*math.sin(u*math.pi)+layer*.001,z+(j/6-.5)*d))
   for j in range(6):
    for i in range(8):q=j*9+i;faces.append((q,q+1,q+10,q+9) if side>0 else (q+9,q+10,q+1,q))
   o=L.mesh(n+'.curvedLeaf',verts,faces,'paper',True);s=o.modifiers.new('Thin real page','SOLIDIFY');s.thickness=.0005
  for line in range(10):L.box(n+'.printedLine',(x+side*w*.28,y+.032,z-d*.38+line*d*.075),(w*.3,.001,.0015),'black',0)
 L.box(n+'.cover',(x,y+.005,z),(w+.02,.01,d+.012),'book1',.003)

def book_detail(g):
 id=int(g['id'].split('-')[-1]);anchor=g['anchor'];f=book_by_id.get(anchor);group(g);start=before();n=g['id']
 if f:x,z=f['center'];w,d=f['footprint'];y=f['height']
 else:x,z,y,w,d=-4.55,17.48,1.2,1.9,.7
 if id in (2,4,12,14,16,18,20,22,24,26,28,41):
  count=155 if id in (12,14,16,18,20,22) else 66 if id in (24,26,28) else 40 if id==41 else 14
  inventory(n,f,count,id==41)
  if id in (2,4):open_book(n+'.opened',(x+w*.26,y,z),.27,.23)
 elif id in (3,5,13,15,17,19,21,23,25,27,29,32,37,43):
  labels={3:'TRAVEL / FIELD NOTES',5:'FEATURED EDITIONS',13:'TRAVEL & CULTURE',15:'LITERATURE / CLASSICS',17:'HISTORY / LIVES',19:'SCIENCE & DESIGN',21:'ART / PHOTOGRAPHY',23:'CONTEMPORARY FICTION',25:'CURATED FICTION',27:'MYSTERY / POETRY',29:'ARCHITECTURE',32:'ILLUSTRATED EDITIONS',37:'COLLECTION / ENQUIRIES',43:'PRIVATE EDITIONS / CATALOGUE'}
  if f and anchor.startswith(('LIB','ISLE')):
   xx=x+(-w/2-.004 if x>0 else w/2+.004);L.text(n,labels[id],(xx,y*.55,z),.027,'paper','west' if x>0 else 'east')
  else:panel(n,(x,y+.13,z-d*.25),min(.4,w*.75),.12,labels[id])
 elif id in (6,7):
  for side in [-1,1]:L.cable(n+'.piping',[(x+side*.325,.58,z-.3),(x+side*.325,.59,z),(x+side*.325,.58,z+.3)],.002,'paper')
  L.cable(n+'.seatCrease',[(x-.15,.585,z-.1),(x,.578,z),(x+.1,.585,z+.1)],.002,'black')
 elif id==8:open_book(n,(x-.1,y,z),.28,.24)
 elif id==9:L.notebook(n,(x+.17,y,z+.05))
 elif id==10:L.mug(n,(x+.2,y,z-.15))
 elif id==11:L.lamp(n,(x+.22,y,z+.16))
 elif id in (30,31):
  if id==30:
   for k in range(3):L.notebook(n,(x-.34+k*.31,y,z+.2))
  else:
   L.box(n+'.stand',(x,y+.08,z-.2),(.35,.16,.13),'oak',.01);L.book(n+'.hero',(x,y+.05,z-.2),.05,.32,.23,6);L.text(n+'.title','FORMS\n& LIGHT',(x,y+.27,z-.322),.035,'paper')
 elif id==33:
  L.monitor(n+'.POS',(x+.5,y,z),.36,.25,'SALES / 024');drawer(n+'.cash',(x+.5,y-.09,z),.48,.09,.3);device(n+'.terminal',(x-.35,y,z-.12),.11,.045,.19,1)
  L.box(n+'.scanner',(x,y+.07,z-.15),(.055,.14,.09),'black',.02)
 elif id==34:paper_cluster(n,(x-.63,y,z));L.tube(n+'.receipt',(x-.2,y,z+.1),(x-.2,y+.07,z+.1),.035,'paper',20)
 elif id in (35,36,39,40):
  if id in (35,36):
   for k in range(4):L.box(n+'.foldedKraft',(x-.8+k*.2,y+.01,z+.2),(.17,.02,.2),'paper',.002)
   coil(n+'.twine',(x-.65,y+.02,z),.05);L.torus(n+'.tape',(x-.4,y+.025,z),.03,.012,'paper')
  else:
   for k in range(5):L.box(n+'.restock',(x,.135+k*.32,z),(.48,.27,d*.7),'paper',.012);L.text(n+'.batch','ARRIVAL 024',(x,.2+k*.32,z-.145),.022,'black')
 elif id==38:
  for k in range(8):L.box(n+'.seatPatina',(x-.15+k*.04,.762,z),(.025,.001,.1),'oak',0)
 elif id==42:
  for xx in [-w*.47,0,w*.47]:
   L.box(n+'.glazedDoor',(x+xx*.66,1.47,z-.285),(w*.29,2.34,.018),'glass',.008)
   for yy in [.3,2.58]:L.tube(n+'.hinge',(x+xx*.66-w*.14,yy,z-.31),(x+xx*.66-w*.14,yy+.06,z-.31),.011,'brass')
  L.tube(n+'.keyhole',(x+.03,1.3,z-.313),(x+.03,1.3,z-.32),.013,'brass')
 elif id in (44,45,46):
  ctx('shelf',g['id'],anchor)
  # Shelf visual at accepted closed transform, independent semantic export later.
  x,z=-4.55,17.48
  if id==44:
   for xx in [-.9,.9]:L.box(n+'.stile',(x+xx,1.2,z),(.1,2.4,.7),'oak',.013)
   L.box(n+'.back',(x,1.2,z+.31),(1.8,2.4,.08),'oak')
   for row in range(5):
    yy=.045+row*.55;L.box(n+'.shelf',(x,yy,z),(1.8,.075,.68),'oak')
    if row<4:
     for k in range(25):L.book(n+'.book',(x-.8+k*.066,yy+.038,z-.1),.043,.24+(k%5)*.025,.24,k+row)
  elif id==45:L.book(n+'.clue',(x,.14+1.2,z-.18),.07,.39,.2,3)
  else:
   for yy in [.025,2.36]:L.tube(n+'.concealedRail',(x-.9,yy,z+.28),(x+.9,yy,z+.28),.02,'steel')
   for xx in [-.8,.8]:L.tube(n+'.bearing',(x+xx,.02,z-.2),(x+xx,.02,z+.2),.025,'black')
 elif id==47:
  for zz in [3.6,9,14.8]:
   L.tube(n+'.rose',(0,3.99,zz),(0,3.95,zz),.07,'brass',20);L.tube(n+'.drop',(0,3.95,zz),(0,3.45,zz),.012,'black')
   L.torus(n+'.shade',(0,3.4,zz),.26,.035,'brass');L.box(n+'.diffuser',(0,3.39,zz),(.35,.025,.35),'warm',.08)
   area(n+str(zz),(0,3.35,zz),(0,0,zz),170,(1,.76,.48),1.1)
 elif id==48:
  # Tiny surface-local marks; no whole translucent cabinet or opaque frosted window.
  for xx in [-3.6,3.6]:L.box(n+'.edge',(xx,2.63,-.026),(2.6,.004,.001),'glass',0)
 elif id==49:
  for xx in [-5.96,5.96]:
   for yy in [.12,3.88]:L.box(n+'.wallMoulding',(xx,yy,9),(.07,.09,17.7),'oak')
  for zz in [2,6,10,14,17.7]:L.box(n+'.ceilingCross',(0,3.94,zz),(11.95,.12,.13),'oak')
 elif id==50:
  floor=bpy.data.objects.get('shop.floor')
  if floor:floor.data.materials.clear();floor.data.materials.append(L.MATERIALS['parquet'])
  record(g,[floor] if floor else [],'MATERIAL_REVIEW_CANDIDATE','Metre-scaled original parquet PBR. Traffic mask baking remains outstanding.');return
 elif id==1:
  L.text(n+'.notice','PLEASE MIND THE STEP',(0,.027,.92),.045,'paper','up')
 record(g,before()-start)
for g in BG:book_detail(g)
# Retain the 208 approved Stair V3 meshes; add support-connected bracket/fastener detail only.
ctx('stairs','STAIR-V3-FINISH','208-PART-SOURCE')
for b in D['boxes']:
 if b['id'].startswith('stair.v3.'):
  p=b['position'];s=b['size']
  if '.tread.' in b['id']:
   for xx in [-s[0]*.4,s[0]*.4]:L.screws('stair.nosing',(p[0]+xx,p[1]+s[1]/2+.001,p[2]),.06,s[2]*.5)
  if 'sconce' in b['id'] or 'light' in b['id']:
   L.box('stair.fixtureMount',p,[max(.035,v*.9) for v in s],'steel')
for xx,zz,yy in [(-5.479,20,1),(-5.479,24,-1),(-1.521,21,-3.3)]:
 L.box('stair.sconce',(xx,yy,zz),(.06,.16,.5),'warm');area('stair.practical'+str(zz),(xx+(.12 if xx<-4 else -.12),yy,zz),(-3.5,yy-1,zz),45,(.8,.88,1),.6)
# Surround real openings with restrained joinery. Never reintroduce overlap into shell.
ctx('facade','FACADE-V3-FINISH','APPROVED-OPENINGS')
for xx in [-5.13,-2.12,-1.3,1.3,2.12,5.13]:L.box('facade.stile',(xx,1.48,-.2),(.09,2.96,.09),'green',.012)
for yy in [2.93,3.72,3.88]:L.box('facade.cornice',(0,yy,-.24),(11.96,.09,.28),'green',.016)
for xx in [-3.6,3.6]:
 for yy in [.62,2.68]:L.box('facade.sill',(xx,yy,-.22),(2.98,.07,.21),'brass')
 L.box('facade.mullion',(xx,1.66,-.19),(.045,1.95,.05),'green')
L.text('facade.genericSign','BOOKS  /  RARE & SECONDHAND',(0,3.18,-.181),.25,'brass')
# Thin surface joints remain flush and do not alter collision or walking surfaces.
ctx('HQ-02','SURFACE-JOINTS','STRUCTURE')
for zz in [1,4,7,10,13,16]:L.box('hq.slab.joint',(0,-5.198,zz),(21.8,.002,.006),'black',0)
for xx in [-8,-4,0,4,8]:L.box('hq.slab.joint',(xx,-5.198,8.5),(.006,.002,18.8),'black',0)
# Reviewer lighting is independent from production runtime. No bake/photometry claim.
for o in list(scene.objects):
 if o.type=='LIGHT' and o.data.type=='SUN':o.data.energy=1.1
scene.world=bpy.data.worlds.new('M4 restrained neutral environment');scene.world.use_nodes=True;scene.world.node_tree.nodes['Background'].inputs[0].default_value=(.28,.32,.4,1);scene.world.node_tree.nodes['Background'].inputs[1].default_value=.12
area('shop.front.daylight',(0,2.6,-.6),(0,1.3,8),550,(.8,.9,1),5)
for xx in [-8,-5,7.5]:area('hq.fill'+str(xx),(xx,-1.6,7),(xx,-4.3,7),120,(.68,.81,1),3)
area('hq.lounge',(7.5,-1.6,3.3),(7.5,-4.6,3.3),130,(1,.72,.45),2)
ctx('HQ-08','SERVER-SERVICE-LIGHT','ATTACHED-CEILING')
L.box('server.worklight',(7.3,-1.16,10.6),(.18,.12,6.5),'steel')
L.box('server.worklight.diffuser',(7.3,-1.225,10.6),(.12,.012,6.4),'warm')
for zz in [7.5,10.5,13.5]:
 L.tube('server.worklight.hanger',(7.3,-.8,zz),(7.3,-1.1,zz),.009)
 area('server.worklight'+str(zz),(7.3,-1.24,zz),(8.85,-3.9,zz),110,(.8,.9,1),1.5)
# Cameras derived from actual room dimensions, including all required ceiling coverage.
def cam(name,eye,look,fov=75):
 data=bpy.data.cameras.new(name);data.lens_unit='FOV';data.angle=math.radians(fov);o=bpy.data.objects.new(name,data);scene.collection.objects.link(o);o.location=L.XYZ(eye);o.rotation_euler=(Vector(L.XYZ(look))-o.location).to_track_quat('-Z','Y').to_euler();return o
views=[]
for prefix,xlo,xhi,zlo,zhi,eyeY,targetY in [('HQ',-10.7,10.7,-.7,17.7,-3.6,-3.7),('BOOK',-5.75,5.75,.3,17.7,1.65,1.5)]:
 for k,(xx,zz) in enumerate([(xlo,zlo),(xhi,zlo),(xhi,zhi),(xlo,zhi)]):views.append(cam(prefix+f'-corner-{k+1}',(xx,eyeY,zz),(0,targetY,(zlo+zhi)/2),120))
 center=(zlo+zhi)/2
 views.append(cam(prefix+'-ceiling-up',(0,eyeY,center),(0,eyeY+4,center),110))
 for k,zz in enumerate([zlo+1,zhi-1]):views.append(cam(prefix+f'-ceiling-oblique-{k+1}',(0,eyeY,zz),(0,eyeY+2.5,center),110))
for z in HQ['zones']:
 bounds=z['bounds'];xx=sum(bounds['x'])/2;zz=sum(bounds['z'])/2
 # Each hero is a real scene camera; no decorative/contact-sheet proxy images.
 eye=(xx+min(2.2,(bounds['x'][1]-bounds['x'][0])*.4),-3.45,zz+min(2,(bounds['z'][1]-bounds['z'][0])*.4))
 if z['id']=='HQ-14':eye=(0,-2.67,5.4)
 if z['id']=='HQ-08':eye=(7,-3.3,14)
 target=(0,-2.67,-.94) if z['id']=='HQ-14' else (-7,-1.2,10) if z['id']=='HQ-15' else (xx,-4.15,zz)
 if z['id']=='HQ-15':eye=(-5,-3.4,12.4)
 views.append(cam(z['id']+'-detail',eye,target,82))
views += [cam('command-close',(-1.15,-3.65,7.7),(-2.72,-4.25,9.1),68),cam('rack-close',(7.5,-3.85,10),(8.32,-3.85,10),65),cam('storefront',(0,2.3,-7),(0,2,0),78),cam('stair-lower',(-2.45,-3.5,18.6),(-2.45,-3,22),86),cam('bookstore-reading',(1.1,1.7,1.5),(3.8,.65,3.7),80),cam('bookstore-cashier',(2,1.65,12),(4.35,1.02,14.4),75)]
scene.camera=next(v for v in views if v.name=='HQ-14-detail');scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=16;scene.cycles.use_denoising=True
scene.render.resolution_x=1100;scene.render.resolution_y=760;scene.render.resolution_percentage=100
scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast'
scene['M4_sourceGeometrySha256']=D['sourceGeometrySha256'];scene['M4_FormGate']='PENDING_OWNER_REVIEW';scene['M5_admission']='NOT_AUTHORIZED_BEFORE_FORM';scene['operative']='Proxy unchanged; distinct visual reference approval pending'
for image in bpy.data.images:
 if image.source=='FILE':image.pack()
NATIVE=OUT/'deddrop-M4-high-fidelity-review.blend';bpy.ops.wm.save_as_mainfile(filepath=str(NATIVE),compress=True)
authorHashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [Path(__file__),ROOT/'scripts/blender/m4_asset_library.py',ROOT/'production/authoring/m4/material_tiles.py',ROOT/'production/authoring/m4/book_atlas.py']}
report={'authoringSourceHashes':authorHashes,'schema':'deddrop.m4.authoring.v1','status':'AUTHORED_REVIEW_CANDIDATE_NOT_FORM_PASS','blenderVersion':bpy.app.version_string,'sourceGeometrySha256':D['sourceGeometrySha256'],'baseScene':str(BASE.relative_to(ROOT)),'native':str(NATIVE.relative_to(ROOT)),'groups':coverage,'fixtures':fixtures,'lights':lights,'reviewCameras':[v.name for v in views],'logoSha256':hashlib.sha256(logo_path.read_bytes()).hexdigest(),'runtimeModified':False,'formGate':'PENDING','runtimeGate':'NOT_ATTEMPTED','unresolved':['Native BVH support, swept-clearance and screen-space review required before acceptance','Exact cloth deformation, unique traffic-wear masks and lightmap bake not certified','Rigged operative blocked by distinct owner visual reference approval','Review exports must not replace runtime before owner Form approval']}
(OUT/'authoring-receipt.json').write_text(json.dumps(report,indent=2)+'\n')
print('M4_NATIVE_SAVED',str(NATIVE),len(bpy.data.objects),'objects',flush=True)
