"""Local visual refinement on a copied candidate; raw and validated baseline stay untouched."""
import bpy, hashlib, json
from pathlib import Path
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / 'production/generated/m4-production'
BASELINE = BASE / 'deddrop-M4-high-fidelity-review.blend'
WORKING = BASE / 'deddrop-M4-high-fidelity-review-refined-20261117.blend'
RENDER_DIR = BASE / 'review/renders/refinement-20261117'
EXPECTED_BASELINE = '90ba76757b3aed91ba8f068fa47350276787c10765f4cc43265f0bfd219dced2'
EXPECTED_RAW = 'a12af55fe8873e4391c31d3ec7c15397d806a5ac89f0f0db4602a89196da70a8'

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def protected():
    result = {}
    for obj in bpy.context.scene.objects:
        if obj.get('collision_source') is None:
            continue
        mesh = obj.data
        coords = tuple(round(v, 7) for vertex in mesh.vertices for v in vertex.co)
        result[obj.name] = {
            'matrix': tuple(round(value, 7) for row in obj.matrix_world for value in row),
            'coords': hashlib.sha256(json.dumps(coords).encode()).hexdigest(),
            'polygons': len(mesh.polygons),
        }
    return result

assert sha(BASELINE) == EXPECTED_BASELINE
assert sha(BASE / 'recovery/a12af55-native.blend') == EXPECTED_RAW
bpy.ops.wm.open_mainfile(filepath=str(WORKING), load_ui=False, use_scripts=False)
baseline_protected = protected()
assert len(baseline_protected) == 283
RENDER_DIR.mkdir(parents=True, exist_ok=True)

scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = 4
scene.cycles.use_denoising = True
scene.render.resolution_x = 800
scene.render.resolution_y = 552
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.film_transparent = False

def render(camera_name, file_name):
    scene.camera = bpy.data.objects[camera_name]
    scene.render.filepath = str(RENDER_DIR / file_name)
    bpy.ops.render.render(write_still=True)

render('V3-stair-upper-landing', 'stair-upper-before.png')
before_lights = {}
for name in ('stair.practical20', 'stair.practical21', 'stair.practical24'):
    light = bpy.data.objects[name]
    before_lights[name] = {'energy': light.data.energy, 'size': light.data.size, 'color': list(light.data.color)}

role_materials = {
    'compute': ((0.08, 0.55, 0.72, 1.0), 0.32),
    'storage': ((0.72, 0.42, 0.12, 1.0), 0.38),
    'network': ((0.64, 0.16, 0.58, 1.0), 0.34),
    'backup': ((0.16, 0.50, 0.30, 1.0), 0.42),
    'edge': ((0.16, 0.40, 0.66, 1.0), 0.36),
    'archive': ((0.62, 0.32, 0.10, 1.0), 0.44),
}

def role_material(role):
    name = 'M4.rackRole.' + role
    material = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    material.use_nodes = True
    material.diffuse_color = role_materials[role][0]
    principled = material.node_tree.nodes.get('Principled BSDF')
    principled.inputs['Base Color'].default_value = role_materials[role][0]
    principled.inputs['Metallic'].default_value = 0.45
    principled.inputs['Roughness'].default_value = role_materials[role][1]
    return material

def add_badge(rack_number, role, index, mesh_bounds):
    min_x, max_x = mesh_bounds[0]
    min_y, max_y = mesh_bounds[1]
    min_z, max_z = mesh_bounds[2]
    collection = bpy.data.collections['M4.HQ-08']
    material = role_material(role)
    name = f'SRV-{rack_number:02d}.roleBadge'
    bpy.ops.mesh.primitive_cube_add(location=(min_x - 0.012, (min_y + max_y) / 2, max_z - 0.12))
    badge = bpy.context.object
    badge.name = name
    badge.dimensions = (0.012, min(max_y - min_y - 0.16, 0.42), 0.06)
    badge.data.materials.append(material)
    badge['detailGroup'] = f'HQ-D-{84 + rack_number * 2:03d}'
    badge['anchorId'] = f'SRV-{rack_number:02d}'
    for old_collection in list(badge.users_collection):
        old_collection.objects.unlink(badge)
    collection.objects.link(badge)
    bpy.context.view_layer.objects.active = badge
    badge.select_set(False)
    # A smaller indicator strip creates role variation without entering the aisle.
    strip_name = f'SRV-{rack_number:02d}.roleIndicator'
    bpy.ops.mesh.primitive_cube_add(location=(min_x - 0.014, min_y + 0.12 + (index % 2) * 0.12, max_z - 0.24))
    strip = bpy.context.object
    strip.name = strip_name
    strip.dimensions = (0.012, 0.055, 0.018)
    strip.data.materials.append(material)
    strip['detailGroup'] = badge['detailGroup']
    strip['anchorId'] = badge['anchorId']
    for old_collection in list(strip.users_collection):
        old_collection.objects.unlink(strip)
    collection.objects.link(strip)
    strip.select_set(False)
    return [badge.name, strip.name]

roles = ['compute', 'storage', 'network', 'backup', 'edge', 'archive']
added = []
for index, role in enumerate(roles, 1):
    mesh = bpy.data.objects[f'SRV-{index:02d}.door.weldedWireMesh']
    bounds = [(min((mesh.matrix_world @ Vector(v))[axis] for v in mesh.bound_box),
               max((mesh.matrix_world @ Vector(v))[axis] for v in mesh.bound_box)) for axis in range(3)]
    added.extend(add_badge(index, role, index, bounds))

light_edits = {}
for name, energy, size in (
    ('stair.practical20', 78.0, 0.42),
    ('stair.practical21', 72.0, 0.38),
    ('stair.practical24', 78.0, 0.42),
):
    light = bpy.data.objects[name]
    light.data.energy = energy
    light.data.size = size
    light_edits[name] = {'beforeEnergy': before_lights[name]['energy'], 'afterEnergy': energy, 'beforeSize': before_lights[name]['size'], 'afterSize': size}

scene['M4_visual_refinement'] = 'Rack role badges/indicators and local stair practical-light lift; no protected geometry or runtime asset changes'
bpy.context.view_layer.update()
assert protected() == baseline_protected

bpy.ops.wm.save_as_mainfile(filepath=str(WORKING), compress=True, relative_remap=False)
render('V3-stair-upper-landing', 'stair-upper-after.png')
render('rack-close', 'rack-close-after.png')

report = {
    'schema': 'deddrop.m4.visual-refinement.v1',
    'baseline': str(BASELINE.relative_to(ROOT)),
    'baselineSha256': EXPECTED_BASELINE,
    'rawCheckpointSha256': EXPECTED_RAW,
    'workingCandidate': str(WORKING.relative_to(ROOT)),
    'workingCandidateSha256': sha(WORKING),
    'protectedObjects': 283,
    'protectedMeshAndTransforms': 'IDENTICAL_TO_BASELINE',
    'rackRefinement': {
        'rackCount': 6,
        'roles': roles,
        'addedObjects': added,
        'method': 'Small front-mounted role badge and indicator per existing SRV-01..06 rack; no rack count, anchor or aisle transform changed'
    },
    'stairLightingRefinement': {
        'before': before_lights,
        'after': light_edits,
        'method': 'Local practical lights only; no global exposure or world brightness change'
    },
    'renders': [
        {'camera': 'V3-stair-upper-landing', 'file': str((RENDER_DIR / 'stair-upper-before.png').relative_to(ROOT)), 'sha256': sha(RENDER_DIR / 'stair-upper-before.png')},
        {'camera': 'V3-stair-upper-landing', 'file': str((RENDER_DIR / 'stair-upper-after.png').relative_to(ROOT)), 'sha256': sha(RENDER_DIR / 'stair-upper-after.png')},
        {'camera': 'rack-close', 'file': str((RENDER_DIR / 'rack-close-after.png').relative_to(ROOT)), 'sha256': sha(RENDER_DIR / 'rack-close-after.png')}
    ],
    'formGate': 'PENDING_REVIEW_NOT_PASS'
}
(BASE / 'review/visual-refinement-20261117.json').write_text(json.dumps(report, indent=2) + '\n')
print('M4_VISUAL_REFINEMENT_SAVED', report['workingCandidateSha256'], len(added), flush=True)
