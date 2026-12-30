"""Read-only verification of the recovered native, with exact duplicate candidates."""
import bpy,hashlib,json
import numpy as np
from pathlib import Path
from collections import defaultdict
ROOT=Path(__file__).resolve().parents[2];BASE=ROOT/'production/generated/m4-production'
raw=BASE/'recovery/a12af55-native.blend';baseline=BASE/'deddrop-M4-high-fidelity-review.blend'
assert hashlib.sha256(raw.read_bytes()).hexdigest()=='a12af55fe8873e4391c31d3ec7c15397d806a5ac89f0f0db4602a89196da70a8'
assert hashlib.sha256(baseline.read_bytes()).hexdigest()=='5211d626db68d812e28d5a2e8beae25280c8c23b764e4d72c526cb3d1f90e348'
def protected():
 out={}
 for o in bpy.context.scene.objects:
  if o.get('collision_source') is None:continue
  me=o.data;co=np.empty(len(me.vertices)*3,dtype=np.float32);me.vertices.foreach_get('co',co)
  faces=[list(p.vertices) for p in me.polygons]
  out[o.name]={'matrix':tuple(v for row in o.matrix_world for v in row),'mesh':hashlib.sha256(co.tobytes()+json.dumps(faces).encode()).hexdigest()}
 return out
bpy.ops.wm.open_mainfile(filepath=str(baseline),load_ui=False,use_scripts=False);old=protected()
bpy.ops.wm.open_mainfile(filepath=str(raw),load_ui=False,use_scripts=False);now=protected()
assert old==now,'Protected geometry or transforms changed'
resources=json.loads((ROOT/'production/authoring/m4/surface-tiles-v2.json').read_text())['maps']
for e in resources:
 p=ROOT/e['file'];assert hashlib.sha256(p.read_bytes()).hexdigest()==e['sha256']
 image=bpy.data.images[p.name];image.filepath=str(p);image.reload()
logo=bpy.data.objects['hq.identity_wall.ORIGINAL_LOGO'];expected='b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f'
assert hashlib.sha256((ROOT/'public/assets/brand/deddrop/deddrop-logo-original.jpeg').read_bytes()).hexdigest()==expected
assert any(n.image.packed_file and hashlib.sha256(n.image.packed_file.data).hexdigest()==expected for m in logo.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image)
deps=bpy.context.evaluated_depsgraph_get();duplicates=defaultdict(list);checked=0
for col in bpy.data.collections:
 if not col.name.startswith('M4.HQ-'):continue
 for o in col.objects:
  if o.hide_render or o.type not in ('MESH','CURVE','FONT'):continue
  ev=o.evaluated_get(deps);me=ev.to_mesh();co=np.empty(len(me.vertices)*3,dtype=np.float64);me.vertices.foreach_get('co',co)
  matrix=np.asarray(o.matrix_world,dtype=np.float64);co=co.reshape(-1,3)@matrix[:3,:3].T+matrix[:3,3]
  faces=[list(p.vertices) for p in me.polygons]
  key=hashlib.sha256(np.rint(co*100000).astype('<i8').tobytes()+json.dumps(faces,separators=(',',':')).encode()).hexdigest()
  duplicates[key].append({'object':o.name,'group':o.get('detailGroup'),'anchor':o.get('anchorId')});checked+=1;ev.to_mesh_clear()
findings=[v for v in duplicates.values() if len(v)>1]
report={'schema':'deddrop.m4.recovered-native-inspection.v1','inputNativeSha256':hashlib.sha256(raw.read_bytes()).hexdigest(),'blender':bpy.app.version_string,'protectedObjectsCompared':len(old),'protectedMeshAndTransforms':'IDENTICAL_TO_CFAAA44','externalResourcesVerified':resources,'logoBytes':'PASS_PACKED_ORIGINAL','sceneObjects':len(bpy.context.scene.objects),'checkedHQObjects':checked,'exactDuplicateCandidates':findings,'method':'Evaluated world vertices rounded to 10 micrometres plus ordered face topology; identical geometry is a candidate requiring semantic review','formGate':'PENDING'}
out=BASE/'review/recovered-native-inspection.json';out.write_text(json.dumps(report,indent=2)+'\n')
print('RECOVERED_NATIVE_INSPECTION',len(old),checked,len(findings),flush=True)
