"""Sample the active +2.15m shelf contract on the refined native candidate."""
import bpy, hashlib, json
from pathlib import Path
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / 'production/generated/m4-production'
CANDIDATE = BASE / 'deddrop-M4-high-fidelity-review-refined-20261117.blend'
EXPECTED_CANDIDATE = '4158c2d5c5a76b7bd0b25fb30a96ddfe84da8590cfd67687b61b121b79d14b14'
SOURCE = json.loads((ROOT / 'production/generated/m2-pair/connected-world-source-v3.json').read_text())
shelf = SOURCE['shelf']
closed_x = shelf['closed'][0]
travel = shelf['travel']
size = shelf['size']

assert hashlib.sha256(CANDIDATE.read_bytes()).hexdigest() == EXPECTED_CANDIDATE
bpy.ops.wm.open_mainfile(filepath=str(CANDIDATE), load_ui=False, use_scripts=False)
scene = bpy.context.scene
moving = list(bpy.data.collections['M4.shelf'].objects)
original = {obj.name: obj.matrix_world.copy() for obj in moving}

def smoothstep(progress):
    return progress * progress * (3.0 - 2.0 * progress)

def bounds(obj):
    points = [obj.matrix_world @ Vector(v) for v in obj.bound_box]
    return [(min(p[axis] for p in points), max(p[axis] for p in points)) for axis in range(3)]

def overlap(a, b):
    return all(min(a[axis][1], b[axis][1]) - max(a[axis][0], b[axis][0]) > 0.001 for axis in range(3))

static = [
    obj for obj in scene.objects
    if obj not in moving and not obj.hide_render and obj.type in ('MESH', 'CURVE', 'FONT')
    and not obj.name.endswith('.floor') and obj.name not in ('shop.floor', 'hq.floor')
]
samples = []
try:
    for progress in (0.0, 0.25, 0.5, 0.75, 1.0):
        x = closed_x + travel * smoothstep(progress)
        for obj in moving:
            matrix = original[obj.name].copy()
            matrix.translation.x += x - closed_x
            obj.matrix_world = matrix
        bpy.context.view_layer.update()
        moving_bounds = [(min(bounds(obj)[axis][0] for obj in moving), max(bounds(obj)[axis][1] for obj in moving)) for axis in range(3)]
        candidates = []
        for obj in static:
            if overlap(moving_bounds, bounds(obj)):
                candidates.append(obj.name)
        opening_right_edge = closed_x + 1.6 / 2.0
        clearing_edge = x - size[0] / 2.0
        clearance = clearing_edge > opening_right_edge + 0.05 if progress >= 1.0 else None
        samples.append({
            'progress': progress,
            'smoothstep': smoothstep(progress),
            'expectedColliderX': x,
            'movingBoundsBlender': moving_bounds,
            'staticBroadphaseCandidates': candidates,
            'runtimeStateExpectation': 'open' if progress >= 1.0 and clearance else 'opening',
            'finalConfirmClearance': clearance,
        })
finally:
    for obj in moving:
        obj.matrix_world = original[obj.name]
    bpy.context.view_layer.update()

assert not any(sample['staticBroadphaseCandidates'] for sample in samples), samples
assert samples[-1]['finalConfirmClearance'] is True
assert samples[-1]['runtimeStateExpectation'] == 'open'

report = {
    'schema': 'deddrop.m4.dynamic-shelf-validation.v1',
    'candidateSha256': EXPECTED_CANDIDATE,
    'source': 'src/game/mechanism.ts + src/world/SecretShelf.tsx',
    'contract': {
        'closedX': closed_x,
        'travelM': travel,
        'durationS': 2.6,
        'interpolation': 'smoothstep(p)=p*p*(3-2*p)',
        'openingWidthM': 1.6,
        'clearanceRule': 'clearingEdge > openingRightEdge + 0.05 at progress >= 1'
    },
    'shelfObjectsSampled': len(moving),
    'samples': samples,
    'playerTraversal': {
        'status': 'NOT_CHECKED_LIVE_RAPIER',
        'note': 'Blender native dynamic sweep passed; browser KCC/player traversal still requires isolated runtime execution.'
    },
    'status': 'PASS_NATIVE_DYNAMIC_SWEEP_ONLY',
    'formGate': 'PENDING'
}
(BASE / 'review/dynamic-shelf-validation-20261117.json').write_text(json.dumps(report, indent=2) + '\n')
print('M4_DYNAMIC_SHELF_VALIDATED', EXPECTED_CANDIDATE, len(moving), len(samples), flush=True)
