"""Evaluated-vertex AABB clearance audit. Never claims swept BVH certification."""
import bpy,json,hashlib
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'production/generated/m4-production'
native=OUT/'deddrop-M4-high-fidelity-review.blend';nativeSha=hashlib.sha256(native.read_bytes()).hexdigest()
bpy.ops.wm.open_mainfile(filepath=str(native),load_ui=False)
hq=json.loads((ROOT/'production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json').read_text());book=json.loads((ROOT/'production/rooms/bookshop/design/bookstore-v3-layout-proposal.json').read_text());deps=bpy.context.evaluated_depsgraph_get()
bands=[dict(z,zone='hq',floor=-5.2) for z in hq['protectedBands'] if z['kind'] in ['main-circulation','landing','service-aisle']]
for b in book['zones']:
 if b['kind'] in ['keep-clear','dynamic-exclusion']:bands.append({'id':b['id'],'zone':'bookstore','floor':0,**b['bounds']})
violations=[];checked=0
for col in bpy.data.collections:
 if not col.name.startswith('M4.'):continue
 zone='hq' if col.name.startswith('M4.HQ-') else 'bookstore' if col.name=='M4.bookstore' else None
 if not zone:continue
 for o in col.objects:
  if o.type not in ['MESH','CURVE','FONT'] or o.hide_render:continue
  ev=o.evaluated_get(deps);me=ev.to_mesh();co=[o.matrix_world@v.co for v in me.vertices];ev.to_mesh_clear()
  if not co:continue
  bounds=[(min(v[i] for v in co),max(v[i] for v in co)) for i in range(3)]
  checked+=1
  for b in bands:
   if b['zone']!=zone:continue
   # Native axes X, -Z, Y. Flush floor finishes <=5cm and ceiling >=2.5m are exempt.
   if min(bounds[2][1],b['floor']+2.5)-max(bounds[2][0],b['floor']+.05)<=.001:continue
   if min(bounds[0][1],b['x'][1])-max(bounds[0][0],b['x'][0])>.001 and min(-bounds[1][0],b['z'][1])-max(-bounds[1][1],b['z'][0])>.001:
    violations.append({'object':o.name,'detailGroup':o.get('detailGroup'),'band':b['id'],'boundsBlender':bounds})
r={'nativeSha256':nativeSha,'status':'PASS_EVALUATED_VERTEX_AABB_ONLY' if not violations else 'FINDINGS_REQUIRE_REVIEW','checkedDetailObjects':checked,'toleranceM':.001,'verticalBand':'floor+0.05 to floor+2.5; floor/overhead finishes excluded','violations':violations,'notProven':['Dynamic shelf swept fit','Ray/BVH exact support/contact','Gameplay camera envelope','M5 runtime collision integration']}
(OUT/'detail-clearance.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r),flush=True)
