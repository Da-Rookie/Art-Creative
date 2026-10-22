"""Refine the 34 observed exact HQ duplicate sets from the preserved a12af55 native."""
import bpy,hashlib,json,shutil,sys
import numpy as np
from pathlib import Path
from collections import defaultdict
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(Path(__file__).parent))
import m4_asset_library as L
BASE=ROOT/'production/generated/m4-production';NATIVE=BASE/'deddrop-M4-high-fidelity-review.blend'
RAW=BASE/'recovery/a12af55-native.blend';INPUT='a12af55fe8873e4391c31d3ec7c15397d806a5ac89f0f0db4602a89196da70a8'
assert hashlib.sha256(RAW.read_bytes()).hexdigest()==INPUT
backup=BASE/'checkpoints/cfaaa44-servers.authoring.json';backup.parent.mkdir(exist_ok=True)
if not backup.exists():
 old=json.loads((BASE/'authoring-receipt.json').read_text());assert old['nativeSha256']=='5211d626db68d812e28d5a2e8beae25280c8c23b764e4d72c526cb3d1f90e348'
 shutil.copy2(BASE/'authoring-receipt.json',backup)
receipt=json.loads(backup.read_text())
bpy.ops.wm.open_mainfile(filepath=str(RAW),load_ui=False,use_scripts=False)
scene=bpy.context.scene
def protected():
 result={}
 for o in scene.objects:
  if o.get('collision_source') is None:continue
  co=np.empty(len(o.data.vertices)*3,dtype=np.float32);o.data.vertices.foreach_get('co',co)
  result[o.name]=(tuple(v for row in o.matrix_world for v in row),hashlib.sha256(co.tobytes()+json.dumps([list(p.vertices) for p in o.data.polygons]).encode()).hexdigest())
 return result
locked=protected();assert len(locked)==283
resources=json.loads((ROOT/'production/authoring/m4/surface-tiles-v2.json').read_text())['maps']
for e in resources:
 p=ROOT/e['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==e['sha256']
 bpy.data.images[p.name].filepath=str(p);bpy.data.images[p.name].reload()
L.MATERIALS={m.name.removeprefix('M4.'):m for m in bpy.data.materials if m.name.startswith('M4.')}
for i in range(8):L.MATERIALS['book'+str(i)]=bpy.data.materials['M4.binding.'+str(i)]
hq=json.loads((ROOT/'production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json').read_text())
fixtures={f['id']:f for f in hq['fixtures']}
groups={g['id']:g for g in json.loads((ROOT/'production/rooms/deddrop-hq/design/hq-v2-microdetail-manifest.json').read_text())['groups']}
def context(gid):
 g=groups[gid];f=fixtures[g['anchorId']];L.context(bpy.data.collections['M4.'+g['zoneId']],gid,g['anchorId'])
 x,z=f['centerXZ'];w,d=f['footprintM'];return x,-5.2+f['proposedHeightM'],z,w,d
removed=[]
def remove_group(gid):
 for o in list(scene.objects):
  if o.get('detailGroup')==gid:removed.append(o.name);bpy.data.objects.remove(o,do_unlink=True)
# Distinct supported annotation tools replace a second identical paper cluster.
remove_group('HQ-D-021');x,y,z,w,d=context('HQ-D-021')
px,pz=x+w*.27,z+d*.22
L.box('HQ-D-021.penTray',(px,y+.006,pz),(.30,.012,.13),'steel',.004)
for k in range(3):
 zz=pz-.04+k*.04
 L.tube('HQ-D-021.marker',(px-.105,y+.017,zz),(px+.065,y+.017,zz),.005,'black',12)
 L.tube('HQ-D-021.markerCap',(px+.065,y+.017,zz),(px+.10,y+.017,zz),.006,'cyan' if k==0 else 'paper',12)
L.box('HQ-D-021.eraser',(px+.19,y+.014,pz),(.06,.028,.10),'rubber',.005)
# A small reminder board is mounted on its desk-supported foot, separate from papers.
remove_group('HQ-D-040');x,y,z,w,d=context('HQ-D-040')
px,pz=x+w*.28,z+d*.29
L.box('HQ-D-040.foot',(px,y+.009,pz),(.22,.018,.12),'steel',.004)
L.box('HQ-D-040.reminder',(px,y+.09,pz),(.19,.15,.008),'paper',.003)
L.text('HQ-D-040.reminderText','SHIFT 024 / VERIFY',(px,y+.108,pz-.005),.014,'black')
L.tube('HQ-D-040.markerClip',(px+.055,y+.026,pz-.014),(px+.055,y+.11,pz-.014),.004,'black',10)
# Calibration swatches are a physical printed card, rather than another tablet.
remove_group('HQ-D-055');x,y,z,w,d=context('HQ-D-055')
px,pz=x+w*.24,z+d*.27
L.box('HQ-D-055.calibrationCard',(px,y+.001,pz),(.16,.002,.105),'paper',.001)
palette=['black','paper','green','cyan','magenta','warm','steel','brass','book0','book1','book2','book3']
for i,mat in enumerate(palette):
 L.box('HQ-D-055.swatch',(px-.056+(i%4)*.037,y+.0023,pz-.031+(i//4)*.031),(.030,.0006,.024),mat,0)
# The approved leaf is one assembly. Acoustic seals occupy its existing frame.
for o in list(scene.objects):
 if o.name.startswith(('HQ-D-112.leafEdge','HQ-D-112.leafRail')):
  removed.append(o.name);bpy.data.objects.remove(o,do_unlink=True)
L.context(bpy.data.collections['M4.HQ-08'],'HQ-D-112','ZONE:HQ-08')
for zz in (11.845,13.115):L.box('HQ-D-112.acousticSeal',(6.36,-4,zz),(.012,2.36,.009),'rubber',.001)
L.box('HQ-D-112.acousticHeadSeal',(6.36,-2.83,12.48),(.012,.009,1.23),'rubber',.001)
# Shared physical clips support converging patch leads; remove duplicate clones.
for anchor,suffixes in [('SRV-01',['.001','.002','.004','.005']),('SRV-04',['.001','.002']),('SRV-06',['.001','.002'])]:
 for suffix in suffixes:
  o=bpy.data.objects[anchor+'.network.organizerClip'+suffix];removed.append(o.name);bpy.data.objects.remove(o,do_unlink=True)
# Replace duplicate coffee jars with a real closed supply drawer in the existing bay.
remove_group('HQ-D-149');x,y,z,w,d=context('HQ-D-149');px=x+w/3
front=bpy.data.objects.get('PAN-01.front.002')
assert front is not None
bpy.data.objects.remove(front,do_unlink=True)
cut=L.box('HQ-D-149.temporaryDrawerCavity',(px,y-.23,z-.015),(.63,.24,.60),'black',0)
body=bpy.data.objects['PAN-01.cabinet'];mod=body.modifiers.new('Coffee drawer actual cavity','BOOLEAN');mod.operation='DIFFERENCE';mod.solver='EXACT';mod.object=cut
bpy.context.view_layer.objects.active=body;bpy.ops.object.modifier_apply(modifier=mod.name);bpy.data.objects.remove(cut,do_unlink=True)
L.box('HQ-D-149.lowerDoor',(px,-4.89,z-d/2-.012),(w/3-.018,.56,.025),'green',.005)
L.box('HQ-D-149.drawerFront',(px,y-.23,z-d/2-.014),(w/3-.018,.26,.025),'green',.005)
L.box('HQ-D-149.drawerBase',(px,y-.344,z-.005),(.60,.012,.53),'oak',.002)
for xx in (px-.294,px+.294):L.box('HQ-D-149.drawerSide',(xx,y-.25,z-.005),(.012,.18,.53),'oak',.002)
L.box('HQ-D-149.drawerBack',(px,y-.25,z+.254),(.58,.18,.012),'oak',.002)
for k in range(6):L.box('HQ-D-149.coffeePacket',(px-.22+k*.085,y-.298,z),(.06,.08,.035),'paper',.001)
L.tube('HQ-D-149.pull',(px-.09,y-.23,z-d/2-.04),(px+.09,y-.23,z-d/2-.04),.008,'aluminum',12)
L.text('HQ-D-149.drawerLabel','COFFEE / SUPPLY',(px,y-.19,z-d/2-.029),.021,'paper')
# A new exact-duplicate audit must prove the measured defect sets are gone.
bpy.context.view_layer.update();assert protected()==locked
deps=bpy.context.evaluated_depsgraph_get();duplicate=defaultdict(list)
for col in bpy.data.collections:
 if not col.name.startswith('M4.HQ-'):continue
 for o in col.objects:
  if o.hide_render or o.type not in ('MESH','CURVE','FONT'):continue
  ev=o.evaluated_get(deps);me=ev.to_mesh();co=np.empty(len(me.vertices)*3,dtype=np.float64);me.vertices.foreach_get('co',co)
  matrix=np.asarray(o.matrix_world,dtype=np.float64);co=co.reshape(-1,3)@matrix[:3,:3].T+matrix[:3,3]
  key=hashlib.sha256(np.rint(co*100000).astype('<i8').tobytes()+json.dumps([list(p.vertices) for p in me.polygons],separators=(',',':')).encode()).hexdigest()
  duplicate[key].append(o.name);ev.to_mesh_clear()
remaining=[v for v in duplicate.values() if len(v)>1];assert not remaining,remaining
logo=bpy.data.objects['hq.identity_wall.ORIGINAL_LOGO'];expected='b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f'
assert any(n.image.packed_file and hashlib.sha256(n.image.packed_file.data).hexdigest()==expected for m in logo.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image)
for e in resources:bpy.data.images[Path(e['file']).name].filepath=bpy.path.relpath(str(ROOT/e['file']),start=str(NATIVE.parent))
scene['M4_duplicate_refinement']='Distinct supported dressing; one physical door leaf and shared patch clips; real coffee drawer cavity'
bpy.ops.wm.save_as_mainfile(filepath=str(NATIVE),compress=True,relative_remap=False)
for gid,g in receipt['groups'].items():
 direct=sorted(o.name for o in scene.objects if o.get('detailGroup')==gid)
 g['objects']=direct or [name for name in g['objects'] if name in scene.objects]
receipt['groups']['HQ-D-135']['objects']=[o.name for o in scene.objects if o.name.startswith('LOU-02.arm')]
receipt['groups']['HQ-D-135']['note']='Recovered supported fabric wear variant; wooden-armrest design treatment still requires finish review.'
for p in (Path(__file__),ROOT/'production/authoring/m4/surface_tiles_v2.py'):
 receipt['authoringSourceHashes'][str(p.relative_to(ROOT))]=hashlib.sha256(p.read_bytes()).hexdigest()
receipt['nativeSha256']=hashlib.sha256(NATIVE.read_bytes()).hexdigest()
receipt['nativeRecovery']={'rawNativeSha256':INPUT,'rawNative':str(RAW.relative_to(ROOT)),'previousReceipt':str(backup.relative_to(ROOT)),'intermediateSourceRecipes':'Lost during automated pruning; edits preserved as real editable native geometry, not recreated from the original scene generator','externalResources':resources}
receipt['duplicateContinuation']={'protectedMeshesAndTransforms':len(locked),'removedObjects':removed,'exactDuplicateGroupsBefore':34,'exactDuplicateGroupsAfter':len(remaining),'coffeeDrawer':'Actual Boolean pocket with editable tray, sides, packets and front','status':'REQUIRES_FRESH_CONTACT_CLEARANCE_AND_VISUAL_REVIEW'}
(BASE/'authoring-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
out=BASE/'review';out.mkdir(exist_ok=True)
(out/'duplicate-refinement.json').write_text(json.dumps({'nativeSha256':receipt['nativeSha256'],**receipt['duplicateContinuation']},indent=2)+'\n')
print('M4_DUPLICATES_SAVED',receipt['nativeSha256'],NATIVE.stat().st_size,flush=True)
