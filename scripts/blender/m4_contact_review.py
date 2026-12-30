"""Read-only native contact checks and conservative continuous shelf envelope.

Explicitly scoped measurements, not a certificate of every part or live physics.
"""
import hashlib
import json
from pathlib import Path

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / 'production/generated/m4-production'
native = BASE / 'deddrop-M4-high-fidelity-review.blend'
bpy.ops.wm.open_mainfile(filepath=str(native), load_ui=False, use_scripts=False)
scene = bpy.context.scene
deps = bpy.context.evaluated_depsgraph_get()
cache = {}

def mesh_data(o):
    if o.name not in cache:
        evaluated = o.evaluated_get(deps)
        mesh = evaluated.to_mesh()
        vertices = [o.matrix_world @ v.co for v in mesh.vertices]
        faces = [list(p.vertices) for p in mesh.polygons]
        evaluated.to_mesh_clear()
        tree = BVHTree.FromPolygons(vertices, faces, all_triangles=False) if faces else None
        cache[o.name] = vertices, tree
    return cache[o.name]

def surface_distance(a, b):
    va, ta = mesh_data(a)
    vb, tb = mesh_data(b)
    if ta is None or tb is None:
        return None
    distances = [tb.find_nearest(v)[3] for v in va] + [ta.find_nearest(v)[3] for v in vb]
    return 0.0 if ta.overlap(tb) else min(distances)

results = []
def pair(name, a, b, tolerance=.005):
    oa, ob = bpy.data.objects.get(a), bpy.data.objects.get(b)
    distance = surface_distance(oa, ob) if oa and ob else None
    results.append({'id':name,'objects':[a,b],'surfaceDistanceM':distance,
                    'toleranceM':tolerance,'status':'PASS' if distance is not None and distance <= tolerance else 'FAIL'})

pair('command-clamp-top', 'CMD-01.mount.clampTop', 'CMD-01.top')
pair('command-pressure-pad', 'CMD-01.mount.pressurePad', 'CMD-01.top')
pair('command-mast-foot', 'CMD-01.mount.column', 'CMD-01.mount.clampTop')
for index in range(3):
    pair(f'command-vesa-{index}', f'CMD-01.arm.{index}.vesaPlate', f'HQ-D-009.{index}.bezel')
    pair(f'command-arm-plate-{index}', f'CMD-01.arm.{index}.pivot', f'CMD-01.arm.{index}.vesaPlate')
for index in range(1,7):
    anchor = f'SRV-{index:02d}'
    pair(anchor+'-mesh-to-frame', anchor+'.door.weldedWireMesh', anchor+'.door.verticalFrame')
    pair(anchor+'-cap-to-floor', anchor+'.cap', 'hq.floor')
    pair(anchor+'-hinge-to-frame', anchor+'.door.hingeBarrel', anchor+'.door.verticalFrame')
pair('lounge-throw-to-seat', 'HQ-D-130.softgoods', 'LOU-01.cushion')
pair('lounge-lumbar-to-seat', 'HQ-D-131.softgoods', 'LOU-01.cushion')

# Evaluate each floor anchor against its real source floor. Hanging panels/logo
# are intentionally separate from floor furniture and are not reclassified here.
hq = json.loads((ROOT/'production/rooms/deddrop-hq/design/hq-v2-layout-proposal.json').read_text())
floor_results = []
for fixture in hq['fixtures']:
    anchor = fixture['id']
    if anchor in ('LOGO-01','CMD-04','LORE-01'):
        continue
    foundation = [o for o in scene.objects if o.name.startswith(anchor+'.')
                  and o.type == 'MESH' and not o.hide_render and o.get('anchorId') == anchor]
    if not foundation:
        floor_results.append({'anchor':anchor,'status':'FAIL_MISSING_FOUNDATION'})
        continue
    low = min(v.z for o in foundation for v in mesh_data(o)[0])
    floor_results.append({'anchor':anchor,'lowestWorldY':low,'floorY':-5.2,
                          'gapM':low+5.2,'status':'PASS' if -.0051 <= low+5.2 <= .0051 else 'FAIL'})

# Pure +X translation makes the swept box continuous, independent of easing.
# Test actual evaluated vertices against this conservative full moving envelope;
# an AABB candidate is retained as a finding rather than silently exempted.
source = json.loads((ROOT/'production/generated/m2-pair/connected-world-source-v3.json').read_text())
shelf = source['shelf']
closed = shelf['closed']; size = shelf['size']
lo = (closed[0]-size[0]/2, -(closed[2]+size[2]/2), .03)
hi = (closed[0]+size[0]/2+shelf['travel'], -(closed[2]-size[2]/2), size[1]-.01)
moving = set(bpy.data.collections['M4.shelf'].objects)
sweep_candidates = []
for o in scene.objects:
    if o in moving or o.hide_render or o.type not in ('MESH','CURVE','FONT'):
        continue
    bb = [o.matrix_world @ Vector(v) for v in o.bound_box]
    if any(min(max(v[i] for v in bb),hi[i])-max(min(v[i] for v in bb),lo[i]) <= .001 for i in range(3)):
        continue
    vertices, _ = mesh_data(o)
    if not vertices:
        continue
    # Conservative evaluated AABB: rejecting an overlap is safe for the linear
    # sweep, while ambiguous overlaps require a manual/native narrow-phase review.
    if all(min(max(v[i] for v in vertices),hi[i])-max(min(v[i] for v in vertices),lo[i]) > .001 for i in range(3)):
        sweep_candidates.append({'object':o.name,'detailGroup':o.get('detailGroup')})

report = {'schema':'deddrop.m4.scoped-contact-review.v1',
    'nativeSha256':hashlib.sha256(native.read_bytes()).hexdigest(),
    'method':'Evaluated world-space BVH closest surfaces / triangle overlaps; 5mm interface tolerance',
    'interfaces':results,'floorAnchors':floor_results,
    'shelfSweep':{'travelM':shelf['travel'],'continuousConservativeBoundsBlender':[lo,hi],
        'excludedFloorContactHeightM':.03,'movingObjects':len(moving),'staticCandidates':sweep_candidates,
        'status':'PASS_CONSERVATIVE_CONTINUOUS_ENVELOPE' if not sweep_candidates else 'FINDINGS_REQUIRE_NARROW_PHASE'},
    'notProven':['Every microprop support graph','Native-to-game moving hierarchy admission','Gameplay camera collision','Device performance','Human Form approval']}
report['status'] = 'PASS_SCOPED_CHECKS_ONLY' if all(r['status']=='PASS' for r in results+floor_results) and not sweep_candidates else 'FINDINGS_REQUIRE_CORRECTION'
output = BASE/'review/contact-review.json'
output.parent.mkdir(exist_ok=True)
output.write_text(json.dumps(report,indent=2)+'\n')
print('CONTACT_REVIEW',json.dumps(report),flush=True)
if report['status'] != 'PASS_SCOPED_CHECKS_ONLY':
    raise RuntimeError('Scoped contact or conservative shelf checks require correction')
