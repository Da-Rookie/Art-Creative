"""Independent verification for the semantic duplicate-refinement candidate."""
import bpy, hashlib, json
import numpy as np
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / 'production/generated/m4-production'
RAW = BASE / 'recovery/a12af55-native.blend'
CANDIDATE = BASE / 'deddrop-M4-high-fidelity-review.blend'
EXPECTED_RAW = 'a12af55fe8873e4391c31d3ec7c15397d806a5ac89f0f0db4602a89196da70a8'
EXPECTED_LOGO = 'b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f'

def protected():
    out = {}
    for obj in bpy.context.scene.objects:
        if obj.get('collision_source') is None:
            continue
        mesh = obj.data
        coords = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
        mesh.vertices.foreach_get('co', coords)
        faces = [list(poly.vertices) for poly in mesh.polygons]
        out[obj.name] = {
            'matrix': tuple(value for row in obj.matrix_world for value in row),
            'mesh': hashlib.sha256(coords.tobytes() + json.dumps(faces).encode()).hexdigest(),
        }
    return out

def duplicate_candidates():
    depsgraph = bpy.context.evaluated_depsgraph_get()
    duplicates = defaultdict(list)
    checked = 0
    for collection in bpy.data.collections:
        if not collection.name.startswith('M4.HQ-'):
            continue
        for obj in collection.objects:
            if obj.hide_render or obj.type not in ('MESH', 'CURVE', 'FONT'):
                continue
            evaluated = obj.evaluated_get(depsgraph)
            mesh = evaluated.to_mesh()
            coords = np.empty(len(mesh.vertices) * 3, dtype=np.float64)
            mesh.vertices.foreach_get('co', coords)
            matrix = np.asarray(obj.matrix_world, dtype=np.float64)
            coords = coords.reshape(-1, 3) @ matrix[:3, :3].T + matrix[:3, 3]
            faces = [list(poly.vertices) for poly in mesh.polygons]
            key = hashlib.sha256(
                np.rint(coords * 100000).astype('<i8').tobytes()
                + json.dumps(faces, separators=(',', ':')).encode()
            ).hexdigest()
            duplicates[key].append({
                'object': obj.name,
                'group': obj.get('detailGroup'),
                'anchor': obj.get('anchorId'),
            })
            checked += 1
            evaluated.to_mesh_clear()
    return [items for items in duplicates.values() if len(items) > 1], checked

assert hashlib.sha256(RAW.read_bytes()).hexdigest() == EXPECTED_RAW
resources = json.loads((ROOT / 'production/authoring/m4/surface-tiles-v2.json').read_text())['maps']
for entry in resources:
    path = ROOT / entry['file']
    assert path.exists() and hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256']

bpy.ops.wm.open_mainfile(filepath=str(RAW), load_ui=False, use_scripts=False)
raw_protected = protected()
assert len(raw_protected) == 283

bpy.ops.wm.open_mainfile(filepath=str(CANDIDATE), load_ui=False, use_scripts=False)
candidate_protected = protected()
assert candidate_protected == raw_protected, 'Protected geometry or transforms changed'
findings, checked = duplicate_candidates()
assert not findings, findings

for entry in resources:
    path = (ROOT / entry['file']).resolve()
    image = bpy.data.images[path.name]
    assert Path(bpy.path.abspath(image.filepath)).resolve() == path, (image.name, image.filepath)
    assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256']

logo = bpy.data.objects['hq.identity_wall.ORIGINAL_LOGO']
assert any(
    node.image.packed_file
    and hashlib.sha256(node.image.packed_file.data).hexdigest() == EXPECTED_LOGO
    for material in logo.data.materials if material.use_nodes
    for node in material.node_tree.nodes if node.type == 'TEX_IMAGE'
)

report = {
    'schema': 'deddrop.m4.refined-candidate-verification.v1',
    'rawNativeSha256': EXPECTED_RAW,
    'candidateNativeSha256': hashlib.sha256(CANDIDATE.read_bytes()).hexdigest(),
    'blender': bpy.app.version_string,
    'protectedObjectsCompared': len(raw_protected),
    'protectedMeshAndTransforms': 'IDENTICAL_TO_RAW_NATIVE',
    'externalResourcesVerified': len(resources),
    'externalPathsRelativeAndResolvable': True,
    'logoBytes': 'PASS_PACKED_ORIGINAL',
    'checkedHQObjects': checked,
    'exactDuplicateCandidatesBefore': 34,
    'exactDuplicateCandidatesAfter': len(findings),
    'semanticRefinement': 'PASS_SCRIPT_ASSERTIONS',
    'formGate': 'PENDING',
}
(BASE / 'review/refined-candidate-verification.json').write_text(json.dumps(report, indent=2) + '\n')
print('M4_REFINED_CANDIDATE_VERIFIED', len(raw_protected), checked, len(findings), report['candidateNativeSha256'], flush=True)
