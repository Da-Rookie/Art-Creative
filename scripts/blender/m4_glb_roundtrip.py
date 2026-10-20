"""Reimport actual review bytes in clean Blender scenes; compare bounds/triangles."""
import bpy,json,hashlib,struct
from pathlib import Path
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[2];OUT=ROOT/'production/generated/m4-production/review'
reports=json.loads((OUT/'glb-receipt.json').read_text());results=[]
for asset in reports:
 path=ROOT/asset['file'];raw=path.read_bytes();magic,version,length=struct.unpack_from('<4sII',raw,0)
 assert magic==b'glTF' and version==2 and length==len(raw)
 json_length,typ=struct.unpack_from('<II',raw,12);assert typ==0x4E4F534A
 doc=json.loads(raw[20:20+json_length]);tri=sum(doc['accessors'][p['indices']]['count']//3 for m in doc['meshes'] for p in m['primitives'])
 assert all(p.get('mode',4)==4 for m in doc['meshes'] for p in m['primitives'])
 bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=str(path))
 meshes=[o for o in bpy.context.scene.objects if o.type=='MESH'];actual=sum(sum(len(p.vertices)-2 for p in o.data.polygons) for o in meshes)
 bounds=[[fn((o.matrix_world@v.co)[i] for o in meshes for v in o.data.vertices) for i in range(3)] for fn in [min,max]]
 delta=max(abs(bounds[j][i]-asset['worldBoundsBlender'][j][i]) for j in range(2) for i in range(3))
 assert tri==actual==asset['triangles'],(asset['asset'],tri,actual,asset['triangles'])
 assert delta<.001,(asset['asset'],delta)
 result={'file':asset['file'],'sha256':hashlib.sha256(raw).hexdigest(),'tier':asset['tier'],'reimportedTriangles':actual,'boundsErrorM':delta,'meshCount':len(meshes),'materialCount':len(bpy.data.materials),'imageCount':len(bpy.data.images),'status':'PASS_STATIC_ROUNDTRIP_NOT_RUNTIME_OR_ART_ACCEPTANCE'};results.append(result);(OUT/'glb-roundtrip.json').write_text(json.dumps(results,indent=2)+'\n');print('ROUNDTRIP',asset['asset'],asset['tier'],actual,flush=True)
(OUT/'glb-roundtrip.json').write_text(json.dumps(results,indent=2)+'\n')
