"""Read native M4, audit actual meshes, export isolated review GLBs, render actual cameras.
Review exports do not authorize M5 admission. Use --render/--export explicitly.
"""
import bpy,sys,json,math,hashlib,bmesh,argparse,time
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(Path(__file__).parent))
from m4_asset_library import XYZ
p=argparse.ArgumentParser();p.add_argument('--render',action='store_true');p.add_argument('--export',action='store_true');p.add_argument('--cameras',default='');p.add_argument('--samples',type=int,default=8);p.add_argument('--width',type=int,default=800)
a=p.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
OUT=ROOT/'production/generated/m4-production';SOURCE=json.loads((ROOT/'production/generated/m2-pair/connected-world-source-v3.json').read_text())
NATIVE=OUT/'deddrop-M4-high-fidelity-review.blend';bpy.ops.wm.open_mainfile(filepath=str(NATIVE),load_ui=False)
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
report['claimsNotMade']=['Exhaustive BVH support/collision sweep','Per-asset artistic acceptance','Runtime device performance','Final texture/UV/lightmap quality','Human Form approval']
(OUT/'native-audit.json').write_text(json.dumps(report,indent=2)+'\n');print('NATIVE_AUDIT',json.dumps(report),flush=True)
if errors or any(h['status']=='FAIL' for h in report['booleans']):raise RuntimeError('Critical native source/aperture audit failed')
if a.export:
 exports=[];(OUT/'glb').mkdir(exist_ok=True)
 for key,prefix in [('hq','M4.HQ-'),('bookstore','M4.bookstore'),('stairs','M4.stairs'),('facade','M4.facade'),('shelf','M4.shelf')]:
  objects=[o for c in bpy.data.collections if c.name.startswith(prefix) for o in c.objects if o.type in ('MESH','CURVE','FONT') and not o.hide_render]
  temp=bpy.data.collections.new('TEMP_DELIVERY');scene.collection.children.link(temp);groups={}
  for src in objects:
   ev=src.evaluated_get(deps);me=bpy.data.meshes.new_from_object(ev,depsgraph=deps)
   if len(me.polygons)==0:bpy.data.meshes.remove(me);continue
   o=bpy.data.objects.new(src.name,me);temp.objects.link(o);o.matrix_world=src.matrix_world.copy();groups.setdefault(me.materials[0].name if me.materials else 'none',[]).append(o)
  bpy.ops.object.select_all(action='DESELECT');merged=[]
  for material,items in groups.items():
   for o in items:o.select_set(True)
   bpy.context.view_layer.objects.active=items[0];bpy.ops.object.join();o=bpy.context.object;o.name=key+'.'+material;merged.append(o);o.select_set(False)
  for o in merged:o.select_set(True)
  originals={o:o.data.copy() for o in merged}
  for tier,ratio in [('high',1.0),('medium',.65),('low',.35)]:
   for o in merged:
    o.data=originals[o].copy()
    if ratio<1:
     dec=o.modifiers.new('Candidate distance LOD','DECIMATE');dec.ratio=ratio;dec.use_collapse_triangulate=True
     bpy.context.view_layer.objects.active=o;bpy.ops.object.modifier_apply(modifier=dec.name)
   path=OUT/'glb'/f'{key}-{tier}-DETAIL-REVIEW.glb'
   bpy.ops.export_scene.gltf(filepath=str(path),export_format='GLB',use_selection=True,export_yup=True,export_animations=False,export_lights=False,export_cameras=False,export_extras=False)
   triangles=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in merged)
   low=[min((o.matrix_world@v.co)[i] for o in merged for v in o.data.vertices) for i in range(3)]
   high=[max((o.matrix_world@v.co)[i] for o in merged for v in o.data.vertices) for i in range(3)]
   exports.append({'asset':key,'tier':tier,'file':str(path.relative_to(ROOT)),'bytes':path.stat().st_size,'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'triangles':triangles,'batchedMaterialMeshes':len(merged),'worldBoundsBlender':[low,high],'purpose':'FORM_REVIEW_ONLY_NOT_RUNTIME_REPLACEMENT','LOD':'Source high; collapse-decimated medium/low. Texture resources shared; visual acceptance and M5 device profiling pending.'})
  for o in list(temp.objects):bpy.data.objects.remove(o,do_unlink=True)
  bpy.data.collections.remove(temp)
  print('GLB_EXPORTED',key,flush=True)
 (OUT/'glb-receipt.json').write_text(json.dumps(exports,indent=2)+'\n')
if a.render:
 (OUT/'renders').mkdir(exist_ok=True);scene.cycles.samples=a.samples;scene.cycles.max_bounces=5;scene.cycles.diffuse_bounces=2;scene.cycles.glossy_bounces=2
 scene.render.resolution_x=a.width;scene.render.resolution_y=round(a.width*.69);scene.render.resolution_percentage=100
 names=a.cameras.split(',') if a.cameras else [o.name for o in scene.objects if o.type=='CAMERA' and (o.name.startswith(('HQ-','BOOK-')) or o.name in ['command-close','rack-close','storefront','stair-lower','bookstore-reading','bookstore-cashier'])]
 receipts=[]
 for name in names:
  scene.camera=bpy.data.objects[name];path=OUT/'renders'/(name+'.png');scene.render.filepath=str(path);start=time.monotonic();bpy.ops.render.render(write_still=True)
  receipts.append({'camera':name,'file':str(path.relative_to(ROOT)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'seconds':round(time.monotonic()-start,2),'samples':a.samples,'width':a.width,'nativeSha256':report['nativeSha256']});print('RENDER_DONE',name,flush=True)
 (OUT/('render-receipt-'+(names[0] if a.cameras else 'all')+'.json')).write_text(json.dumps(receipts,indent=2)+'\n')
