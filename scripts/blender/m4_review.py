"""Read native M4, audit actual meshes, export isolated review GLBs, render actual cameras.
Review exports do not authorize M5 admission. Use --render/--export explicitly.
"""
import bpy,sys,json,math,hashlib,bmesh,argparse,time,gc,shutil
from contextlib import contextmanager
import numpy as np
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(Path(__file__).parent))
from m4_asset_library import XYZ
from m4_review_receipts import read_entries,atomic_json
RECIPE_HASH=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
p=argparse.ArgumentParser();p.add_argument('--render',action='store_true');p.add_argument('--export',action='store_true');p.add_argument('--cameras',default='');p.add_argument('--assets',default='hq,bookstore,stairs,facade,shelf');p.add_argument('--samples',type=int,default=8);p.add_argument('--width',type=int,default=800)
a=p.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
NATIVE_OUT=ROOT/'production/generated/m4-production';OUT=NATIVE_OUT/'review';OUT.mkdir(exist_ok=True);SOURCE=json.loads((ROOT/'production/generated/m2-pair/connected-world-source-v3.json').read_text())
NATIVE=NATIVE_OUT/'deddrop-M4-high-fidelity-review.blend';bpy.ops.wm.open_mainfile(filepath=str(NATIVE),load_ui=False)
scene=bpy.context.scene;deps=bpy.context.evaluated_depsgraph_get();report={'schema':'deddrop.m4.native-audit.v1','blender':bpy.app.version_string,'nativeSha256':hashlib.sha256(NATIVE.read_bytes()).hexdigest(),'geometrySourceSha256':SOURCE['sourceGeometrySha256'],'sourceParity':{},'booleans':[],'formGate':'PENDING','runtimeGate':'NOT_ATTEMPTED'}
# Reopened source envelope objects preserve accepted world positions/sizes to micrometre tolerance.
errors=[];checked=0
for b in SOURCE['boxes']:
 if b['id'].startswith(('shop.front.','shop.rear.','hq.rear.')) and 'corner-endcap' not in b['id']:continue
 o=bpy.data.objects.get(b['id'])
 if o is None:errors.append({'id':b['id'],'reason':'missing'});continue
 coords=[o.matrix_world@Vector(v) for v in o.bound_box]
 low=[min(c[i] for c in coords) for i in range(3)];high=[max(c[i] for c in coords) for i in range(3)]
 expected=XYZ(b['position']);sizes=[b['size'][0],b['size'][2],b['size'][1]]
 if max(abs((low[i]+high[i])/2-expected[i]) for i in range(3))>1e-5 or max(abs(high[i]-low[i]-sizes[i]) for i in range(3))>1e-5:errors.append({'id':b['id'],'reason':'AABB differs'})
 checked+=1
report['sourceParity']={'checkedSourceBoxes':checked,'stairSourceBoxes':sum(b['id'].startswith('stair.v3.') for b in SOURCE['boxes']),'errors':errors,'toleranceM':1e-5,'status':'PASS' if not errors else 'FAIL'}
for h in SOURCE['openings']:
 wall=bpy.data.objects[h['wall']];bm=bmesh.new();bm.from_mesh(wall.data);bad=sum(not e.is_manifold for e in bm.edges);bm.free();blocked=0
 for u in [.02,.25,.5,.75,.98]:
  for v in [.02,.25,.5,.75,.98]:
   x,y,z=h['centerMeters'];origin=Vector(XYZ((x+(u-.5)*h['widthMeters'],y+(v-.5)*h['heightMeters'],z-.6)));direction=Vector(XYZ((0,0,1)))
   inv=wall.matrix_world.inverted();hit=wall.ray_cast(inv@origin,inv.to_3x3()@direction,distance=1.2)[0];blocked+=int(hit)
 report['booleans'].append({'id':h['id'],'solver':'EXACT_APPLIED_IN_BASE','nonManifoldEdges':bad,'clearGridRays':25-blocked,'testedRays':25,'status':'PASS' if not bad and not blocked else 'FAIL'})
# Native PBR images are packed; canonical JPEG is byte checked independently.
logo=ROOT/'public/assets/brand/deddrop/deddrop-logo-original.jpeg';report['logoSha256']=hashlib.sha256(logo.read_bytes()).hexdigest();report['missingImageFiles']=[i.name for i in bpy.data.images if i.source=='FILE' and not i.packed_file and not Path(bpy.path.abspath(i.filepath)).is_file()]
logoObject=bpy.data.objects.get('hq.identity_wall.ORIGINAL_LOGO')
assert logoObject and logoObject.type=='MESH'
logoTextures=[n.image for m in logoObject.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image]
logoImages=[i for i in logoTextures if i.packed_file and hashlib.sha256(i.packed_file.data).hexdigest()==report['logoSha256']]
assert logoImages,'Packed native logo bytes differ from immutable original'
uvs=[tuple(v.uv) for v in logoObject.data.uv_layers.active.data]
assert set(uvs)=={(0.,0.),(1.,0.),(1.,1.),(0.,1.)}
logoCo=[logoObject.matrix_world@v.co for v in logoObject.data.vertices]
width=max(v.x for v in logoCo)-min(v.x for v in logoCo);height=max(v.z for v in logoCo)-min(v.z for v in logoCo)
assert abs(width/height-1536/858)<1e-5
report['nativeLogo']={'packedOriginalBytes':True,'fullFrameUV':uvs,'aspectRatio':width/height,'sourceAspectRatio':1536/858,'status':'PASS_BYTES_FULL_FRAME_ASPECT'}
report['claimsNotMade']=['Exhaustive BVH support/collision sweep','Per-asset artistic acceptance','Runtime device performance','Final texture/UV/lightmap quality','Human Form approval']
(OUT/'native-audit.json').write_text(json.dumps(report,indent=2)+'\n');print('NATIVE_AUDIT',json.dumps(report),flush=True)
if errors or any(h['status']=='FAIL' for h in report['booleans']):raise RuntimeError('Critical native source/aperture audit failed')
# Revision-scoped review output avoids mixing interrupted historical receipts.
for filename in ['authoring-receipt.json','detail-clearance.json']:
 source=NATIVE_OUT/filename
 if filename=='detail-clearance.json':assert json.loads(source.read_text())['nativeSha256']==report['nativeSha256']
 shutil.copyfile(source,OUT/filename)
lighting=[]
for o in scene.objects:
 if o.type=='LIGHT':lighting.append({'id':o.name,'type':o.data.type,'positionMetersYup':[o.location.x,o.location.z,-o.location.y],'blenderPower':o.data.energy,'colorLinear':list(o.data.color),'runtimeConversion':'NOT_ADMITTED_OR_BAKED'})
(OUT/'lighting-manifest.json').write_text(json.dumps({'nativeSha256':report['nativeSha256'],'lights':lighting},indent=2)+'\n')
@contextmanager
def lod_settings(objects,tier):
 restore=[]
 if tier!='high':
  for src in objects:
   for mod in src.modifiers:
    if mod.type=='BEVEL':
     restore.extend([(mod,'segments',mod.segments),(mod,'show_viewport',mod.show_viewport)])
     mod.segments=1
     if tier=='low':mod.show_viewport=False
   if src.type in ('CURVE','FONT'):
    restore.extend([(src.data,'resolution_u',src.data.resolution_u),(src.data,'bevel_resolution',src.data.bevel_resolution)])
    src.data.resolution_u=4 if tier=='medium' else 2;src.data.bevel_resolution=1 if tier=='medium' else 0
 try:
  deps.update();yield
 finally:
  for owner,attribute,value in reversed(restore):setattr(owner,attribute,value)
  deps.update()
if a.export:
 exports=read_entries(OUT/'glb-receipt.json')
 exports=[r for r in exports if r['nativeSha256']==report['nativeSha256']]
 (OUT/'glb').mkdir(exist_ok=True)
 for key,prefix in [('hq','M4.HQ-'),('bookstore','M4.bookstore'),('stairs','M4.stairs'),('facade','M4.facade'),('shelf','M4.shelf')]:
  if key not in a.assets.split(','):continue
  objects=[o for c in bpy.data.collections if c.name.startswith(prefix) for o in c.objects if o.type in ('MESH','CURVE','FONT') and not o.hide_render]
  for tier in ['high','medium','low']:
   groups={};skipped=0;variants={}
   with lod_settings(objects,tier):
    for src in objects:
     if tier=='low' and src.type=='FONT' and src.data.size<.035:skipped+=1;continue
     if tier=='low' and src.type=='MESH':
      spans=[max(v[i] for v in src.bound_box)-min(v[i] for v in src.bound_box) for i in range(3)]
      if max(spans)<.02:skipped+=1;continue
     ev=src.evaluated_get(deps);me=ev.to_mesh()
     if not me.polygons:ev.to_mesh_clear();continue
     material=me.materials[0] if me.materials else None
     if tier!='high' and material and material.name=='M4.glass':
      if material.name not in variants:
       m=material.copy();m.name='M4.glass.'+tier+'.alpha-review'
       shader=m.node_tree.nodes.get('Principled BSDF');shader.inputs['Transmission Weight'].default_value=0
       color=list(shader.inputs['Base Color'].default_value);color[3]=.18;shader.inputs['Base Color'].default_value=color
       shader.inputs['Alpha'].default_value=.18;m.surface_render_method='DITHERED';variants[material.name]=m
      material=variants[material.name]
     keymat=material.name if material else 'none'
     g=groups.setdefault(keymat,{'material':material,'verts':[],'faces':[],'uv':[],'normals':[]})
     base=len(g['verts']);matrix=np.asarray(src.matrix_world,dtype=np.float32)
     co=np.empty(len(me.vertices)*3,dtype=np.float32);me.vertices.foreach_get('co',co)
     co=co.reshape(-1,3)@matrix[:3,:3].T+matrix[:3,3];g['verts'].extend(co.tolist())
     for poly in me.polygons:g['faces'].append(tuple(base+vi for vi in poly.vertices))
     uv=np.zeros(len(me.loops)*2,dtype=np.float32)
     if me.uv_layers.active:me.uv_layers.active.data.foreach_get('uv',uv)
     g['uv'].extend(uv.tolist())
     normals=np.empty(len(me.loops)*3,dtype=np.float32);me.corner_normals.foreach_get('vector',normals)
     normalMatrix=np.asarray(src.matrix_world.to_3x3().inverted().transposed(),dtype=np.float32)
     normals=normals.reshape(-1,3)@normalMatrix.T;normals/=np.maximum(np.linalg.norm(normals,axis=1,keepdims=True),1e-12)
     g['normals'].extend(normals.tolist());ev.to_mesh_clear()
   temp=bpy.data.collections.new('TEMP_DELIVERY');scene.collection.children.link(temp)
   bpy.ops.object.select_all(action='DESELECT');merged=[]
   for material,g in groups.items():
    me=bpy.data.meshes.new(key+'.'+material);me.from_pydata(g['verts'],[],g['faces']);me.update()
    if g['material']:me.materials.append(g['material'])
    me.uv_layers.new(name='UVMap').data.foreach_set('uv',g['uv'])
    for poly in me.polygons:poly.use_smooth=True
    me.normals_split_custom_set(g['normals'])
    o=bpy.data.objects.new(me.name,me);temp.objects.link(o);o.select_set(True);merged.append(o)
   del groups
   path=OUT/'glb'/f'{key}-{tier}-DETAIL-REVIEW.glb'
   bpy.ops.export_scene.gltf(filepath=str(path),export_format='GLB',use_selection=True,export_yup=True,export_animations=False,export_lights=False,export_cameras=False,export_extras=False,export_draco_mesh_compression_enable=True,export_draco_mesh_compression_level=6,export_draco_position_quantization=16)
   triangles=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in merged)
   lows=[];highs=[]
   for o in merged:
    assert o.matrix_world.is_identity
    co=np.empty(len(o.data.vertices)*3,dtype=np.float32);o.data.vertices.foreach_get('co',co);co=co.reshape(-1,3)
    lows.append(co.min(axis=0));highs.append(co.max(axis=0))
   low=np.array(lows).min(axis=0).astype(float).tolist();high=np.array(highs).max(axis=0).astype(float).tolist()
   exports=[r for r in exports if (r['asset'],r['tier'])!=(key,tier)]
   exports.append({'asset':key,'tier':tier,'file':str(path.relative_to(ROOT)),'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'triangles':triangles,'batchedMaterialMeshes':len(merged),'omittedMicroObjects':skipped,'worldBoundsBlender':[low,high],'nativeSha256':report['nativeSha256'],'geometryCompression':'KHR_draco_mesh_compression / level 6 / position 16 bits','exportRecipeSha256':RECIPE_HASH,'purpose':'FORM_REVIEW_ONLY_NOT_RUNTIME_REPLACEMENT','LOD':'High: full evaluated source. Medium: single-segment bevels and reduced curves. Low: omit bevels, text under 35mm and meshes under 20mm; reduced curves. Medium/Low glass uses alpha instead of transmission. Shared texture resolution; artistic acceptance and M5 device profiling pending.'})
   atomic_json(OUT/'glb-receipt.json',exports)
   disposal=[o.data for o in merged]
   for o in list(temp.objects):bpy.data.objects.remove(o,do_unlink=True)
   for me in disposal:
    if me.users==0:bpy.data.meshes.remove(me)
   for m in variants.values():
    if m.users==0:bpy.data.materials.remove(m)
   del merged,disposal;gc.collect();bpy.data.collections.remove(temp)
   print('GLB_EXPORTED',key,tier,triangles,flush=True)
if a.render:
 (OUT/'renders').mkdir(exist_ok=True);scene.cycles.samples=a.samples;scene.cycles.max_bounces=5;scene.cycles.diffuse_bounces=2;scene.cycles.glossy_bounces=2
 scene.render.resolution_x=a.width;scene.render.resolution_y=round(a.width*.69);scene.render.resolution_percentage=100
 names=a.cameras.split(',') if a.cameras else [o.name for o in scene.objects if o.type=='CAMERA' and (o.name.startswith(('HQ-','BOOK-')) or o.name in ['command-close','rack-close','storefront','stair-lower','bookstore-reading','bookstore-cashier'])]
 receiptPath=OUT/'render-receipt-all.json'
 receipts=read_entries(receiptPath)
 receipts=list({r['camera']:r for r in receipts if r.get('nativeSha256')==report['nativeSha256'] and r.get('renderRecipeSha256')==RECIPE_HASH and r.get('width')==a.width and r.get('samples')==a.samples}.values())
 for name in names:
  prior=next((r for r in receipts if r['camera']==name and (ROOT/r['file']).is_file() and hashlib.sha256((ROOT/r['file']).read_bytes()).hexdigest()==r['sha256']),None)
  if prior:continue
  scene.camera=bpy.data.objects[name];path=OUT/'renders'/(name+'.png');scene.render.filepath=str(path);start=time.monotonic();bpy.ops.render.render(write_still=True)
  receipts=[r for r in receipts if r['camera']!=name]
  receipts.append({'renderRecipeSha256':RECIPE_HASH,'camera':name,'file':str(path.relative_to(ROOT)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'seconds':round(time.monotonic()-start,2),'samples':a.samples,'width':a.width,'nativeSha256':report['nativeSha256']});print('RENDER_DONE',name,flush=True)
  atomic_json(receiptPath,receipts)
 atomic_json(OUT/('render-receipt-'+(names[0] if a.cameras else 'all')+'.json'),receipts)
