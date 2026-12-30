"""Continue ab97b2c native source with six role-specific editable 42U rack fitouts."""
import hashlib
import json
import math
from pathlib import Path
import shutil
import sys

import bpy
from mathutils import Matrix, Vector

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
import m4_asset_library as L

BASE = ROOT / 'production/generated/m4-production'
NATIVE = BASE / 'deddrop-M4-high-fidelity-review.blend'
EXPECTED = '9bbe4a4570e6fd6c4e2578a45086b66e9880337ddf55d1098b5fbe9216ecfd95'
backup = BASE / 'checkpoints/ab97b2c-command.blend'
if not backup.exists():
    assert hashlib.sha256(NATIVE.read_bytes()).hexdigest() == EXPECTED
    shutil.copy2(NATIVE, backup)
    shutil.copy2(BASE / 'authoring-receipt.json', backup.with_suffix('.authoring.json'))
assert hashlib.sha256(backup.read_bytes()).hexdigest() == EXPECTED
receipt = json.loads(backup.with_suffix('.authoring.json').read_text())
if hashlib.sha256(NATIVE.read_bytes()).hexdigest() != EXPECTED:
    rejected = BASE / 'historical/server-first-fit'
    rejected.mkdir(parents=True, exist_ok=True)
    if not (rejected / 'unaccepted.blend').exists():
        shutil.copy2(NATIVE, rejected / 'unaccepted.blend')
        shutil.copy2(BASE / 'detail-clearance.json', rejected / 'clearance-findings.json')
historical = BASE / 'historical/ab97b2c-command'
historical.mkdir(parents=True, exist_ok=True)
for path in (BASE / 'review/renders').glob('*.png'):
    shutil.copy2(path, historical / path.name)
bpy.ops.wm.open_mainfile(filepath=str(backup), load_ui=False, use_scripts=False)
scene = bpy.context.scene
assert not scene.get('M4_server_refinement')
protected = {o.name: tuple(v for row in o.matrix_world for v in row)
             for o in scene.objects if o.get('collision_source') is not None}
L.MATERIALS = {m.name.removeprefix('M4.'): m for m in bpy.data.materials if m.name.startswith('M4.')}
paint = L.MATERIALS['steel'].copy()
paint.name = 'M4.rackPowderCoat'
shader = paint.node_tree.nodes.get('Principled BSDF')
shader.inputs['Metallic'].default_value = .12
shader.inputs['Roughness'].default_value = .48
L.MATERIALS['rackPowderCoat'] = paint
col = bpy.data.collections['M4.HQ-08']
removed = []
for o in list(col.objects):
    group = o.get('detailGroup', '')
    if group.startswith('HQ-D-') and group[-3:].isdigit() and 86 <= int(group[-3:]) <= 109:
        removed.append(o.name)
        bpy.data.objects.remove(o, do_unlink=True)

U = .04445
roles = ['CORE NETWORK', 'COMPUTE', 'STORAGE', 'ARCHIVE', 'MEDIA', 'SERVICE SPARES']
patterns = [
    [(0, 4, 'blank'), (4, 2, 'switch'), (6, 4, 'blank'), (10, 2, 'switch'),
     (12, 10, 'blank'), (22, 2, 'switch'), (24, 4, 'blank'), (28, 2, 'patch'),
     (30, 2, 'patch'), (32, 2, 'patch'), (34, 2, 'switch'), (36, 6, 'blank')],
    [(u, 2, 'compute') if u % 4 == 0 else (u, 2, 'blank') for u in range(0, 42, 2)],
    [(u, 3, 'storage') if u < 30 else (u, 3, 'blank') for u in range(0, 42, 3)],
    [(0, 6, 'archive'), (6, 6, 'archive'), (12, 4, 'storage'), (16, 4, 'storage'),
     (20, 4, 'storage'), (24, 4, 'storage'), (28, 10, 'blank'), (38, 2, 'patch'), (40, 2, 'blank')],
    [(u, 4, 'media') if u < 28 else (u, 4 if u < 40 else 2, 'blank') for u in range(0, 42, 4)],
    [(0, 6, 'case'), (6, 6, 'case'), (12, 8, 'blank'), (20, 4, 'compute'),
     (24, 12, 'blank'), (36, 2, 'patch'), (38, 4, 'blank')],
]
racks = []
for rack_index, role in enumerate(roles):
    anchor = f'SRV-{rack_index + 1:02d}'
    x, z, floor, height, width, depth = 8.85, 7.5 + rack_index * 1.25, -5.2, 2.28, .82, 1.05
    first = 86 + rack_index * 4
    gids = [f'HQ-D-{first + offset:03d}' for offset in range(4)]
    origin = Vector(L.XYZ((x, floor, z)))
    rotation = Matrix.Translation(origin) @ Matrix.Rotation(math.pi / 2, 4, 'Z') @ Matrix.Translation(-origin)
    front = z - depth / 2 + .065
    start = set(scene.objects)
    L.context(col, gids[0], anchor)
    # Correct the authored mounting rails to 19-inch centres. Source envelopes stay untouched.
    for o in col.objects:
        if o.name.startswith(anchor + '.19inchRail'):
            inv = rotation.inverted() @ o.matrix_world
            span = inv.translation.x - x
            inv.translation.x = x + math.copysign(.2413, span)
            o.matrix_world = rotation @ inv
    # Real closed door with framed welded wire mesh, rather than sparse decorative bars.
    door_z = z - depth / 2 - .012
    for dx in (-.365, .365):
        L.box(anchor + '.door.verticalFrame', (x + dx, floor + 1.14, door_z), (.035, 2.08, .022), 'rackPowderCoat', .003)
    for yy in (floor + .10, floor + 2.18):
        L.box(anchor + '.door.horizontalFrame', (x, yy, door_z), (.76, .035, .022), 'rackPowderCoat', .003)
    verts, faces = [], []
    def wire_box(center, size):
        offset = len(verts)
        for a, b, c in [(-1,-1,-1),(-1,-1,1),(-1,1,1),(-1,1,-1),(1,-1,-1),(1,-1,1),(1,1,1),(1,1,-1)]:
            verts.append((center[0] + a*size[0]/2, center[1] + b*size[1]/2, center[2] + c*size[2]/2))
        faces.extend(tuple(offset+i for i in f) for f in [(0,1,2,3),(4,7,6,5),(0,4,5,1),(3,2,6,7),(0,3,7,4),(1,5,6,2)])
    for i in range(70):
        wire_box((x - .345 + i * .01, floor + 1.14, door_z), (.0018, 2.05, .002))
    for i in range(204):
        wire_box((x, floor + .125 + i * .01, door_z + .001), (.705, .0018, .002))
    L.mesh(anchor + '.door.weldedWireMesh', verts, faces, 'rackPowderCoat')
    for yy in (.25, 1.15, 2.05):
        L.tube(anchor + '.door.hingeBarrel', (x - .375, floor + yy - .035, door_z), (x - .375, floor + yy + .035, door_z), .012, 'aluminum', 12)
    L.box(anchor + '.door.latchBase', (x + .31, floor + 1.14, door_z - .016), (.037, .14, .012), 'black', .005)
    L.tube(anchor + '.door.latchGrip', (x + .31, floor + 1.10, door_z - .031), (x + .31, floor + 1.18, door_z - .031), .008, 'aluminum', 12)
    for dx in (-.31, .31):
        L.box(anchor + '.cable.verticalOrganizer', (x + dx, floor + 1.13, front + .055), (.065, 1.96, .09), 'black', .004)
    L.context(col, gids[1], anchor)
    occupied = set()
    port_locations = []
    for unit, count, kind in patterns[rack_index]:
        assert not occupied.intersection(range(unit, unit + count))
        occupied.update(range(unit, unit + count))
        hh = count * U - .003
        yy = floor + .16 + (unit + count / 2) * U
        name = anchor + f'.U{unit + 1:02d}-{unit + count:02d}.{kind}'
        L.box(name + '.faceplate', (x, yy, front), (.4826, hh, .018), 'rackPowderCoat', .002)
        if kind != 'blank':
            L.box(name + '.chassis', (x, yy, front + .265), (.445, hh - .008, .51), 'steel', .004)
        for dx in (-.225, .225):
            for dy in (-hh*.34, hh*.34):
                L.tube(name + '.mountScrew', (x + dx, yy + dy, front - .012), (x + dx, yy + dy, front - .008), .0045, 'aluminum', 8)
        if kind in ('switch', 'patch'):
            for row in range(2):
                for port in range(12):
                    px = x - .186 + port * .0335
                    py = yy - .016 + row * .032
                    L.box(name + '.RJ45Shell', (px, py, front - .011), (.026, .022, .008), 'aluminum', .001)
                    L.box(name + '.RJ45Recess', (px, py, front - .016), (.020, .015, .004), 'black', 0)
                    if row == 0 and port in (0, 5, 11):
                        port_locations.append((px, py, front - .021))
            for px in (x + .17, x + .185):
                L.box(name + '.activity', (px, yy + hh*.38, front - .012), (.006, .003, .003), 'cyan', 0)
        elif kind in ('storage', 'archive'):
            rows = 2 if kind == 'storage' else 3
            for row in range(rows):
                for bay in range(4):
                    px = x - .166 + bay * .111
                    py = yy + (row - (rows-1)/2) * hh * .82 / rows
                    L.box(name + '.driveCarrier', (px, py, front - .014), (.104, hh*.75/rows, .014), 'black', .002)
                    L.box(name + '.releaseLever', (px + .036, py, front - .025), (.012, hh*.56/rows, .008), 'aluminum', .001)
                    L.box(name + '.driveLED', (px - .036, py, front - .023), (.004, .005, .003), 'cyan', 0)
        elif kind in ('compute', 'media'):
            for k in range(20):
                L.box(name + '.intakeSlot', (x - .145 + k * .015, yy, front - .011), (.006, hh*.66, .004), 'black', 0)
            for dx in (-.195, .195):
                L.tube(name + '.extractionHandle', (x+dx, yy-hh*.25, front-.032), (x+dx, yy+hh*.25, front-.032), .006, 'aluminum', 8)
            L.tube(name + '.powerButton', (x+.175, yy, front-.014), (x+.175, yy, front-.010), .006, 'cyan', 12)
        elif kind == 'case':
            for dx in (-.15, .15):
                L.box(name + '.caseLatch', (x+dx, yy, front-.019), (.025, .05, .012), 'aluminum', .003)
            L.tube(name + '.caseHandle', (x-.08, yy, front-.035), (x+.08, yy, front-.035), .008, 'rubber', 12)
    assert occupied == set(range(42)), (anchor, occupied)
    L.context(col, gids[2], anchor)
    for index, point in enumerate(port_locations[:6]):
        px, py, pz = point
        L.box(anchor + '.network.seatedPlug', (px, py, pz - .008), (.017, .012, .018), 'rubber', .001)
        destination = (x-.31, py-.055, front+.02)
        cable = L.cable(anchor + '.network.patchLead', [(px,py,pz-.017), (px,py-.06,z-.518), (x-.27,py-.09,z-.508), destination], .0035, 'cyan' if index % 3 == 0 else 'rubber')
        for p in cable.data.splines[0].bezier_points:
            p.handle_left_type = 'VECTOR'
            p.handle_right_type = 'VECTOR'
        L.box(anchor + '.network.organizerClip', destination, (.04, .018, .025), 'steel', .002)
    L.context(col, gids[3], anchor)
    L.box(anchor + '.identity.plate', (x, floor+2.07, door_z-.016), (.42,.065,.008), 'black', .002)
    L.text(anchor + '.identity.label', f'{anchor} / {role}', (x, floor+2.055, door_z-.021), .024, 'paper')
    for k in range(3):
        L.box(anchor + '.identity.status', (x+.29, floor+.3+k*.022, door_z-.017), (.007,.007,.004), 'cyan' if k != 2 else 'warm', 0)
    for o in set(scene.objects) - start:
        o.matrix_world = rotation @ o.matrix_world
    # Top feed is supported by the rack, then terminates on the existing ladder rung.
    L.context(col, gids[2], anchor)
    # Separate physical riser and overhead bridge: each has meaningful local
    # bounds, avoiding one tall/wide AABB spanning an empty maintenance aisle.
    for name, points in [
        ('rackRiser', [(9.30,-3.10,z+.30), (9.30,-2.65,z+.30), (9.30,-1.60,z+.30)]),
        ('overheadBridge', [(9.30,-1.60,z+.30), (9.9,-1.40,round(z))]),
    ]:
        cable = L.cable(anchor + '.feed.' + name, points, .014)
        for p in cable.data.splines[0].bezier_points:
            p.handle_left_type = 'VECTOR'
            p.handle_right_type = 'VECTOR'
    L.box(anchor + '.feed.capGland', (9.30, floor+height, z+.30), (.06,.025,.06), 'rubber', .004)
    racks.append({'anchor':anchor,'role':role,'populatedU':42,'pitchMeters':U,'faceplateWidthMeters':.4826,'modulePattern':patterns[rack_index]})

# A useful close-up reveals door, rail, connectors and part of neighbouring bays.
camera = bpy.data.objects['rack-close']
camera.location = L.XYZ((7.15,-3.75,9.2))
camera.rotation_euler = (Vector(L.XYZ((8.32,-3.8,10))) - camera.location).to_track_quat('-Z','Y').to_euler()
camera.data.angle = math.radians(70)
bpy.context.view_layer.update()
for name, old in protected.items():
    assert tuple(v for row in bpy.data.objects[name].matrix_world for v in row) == old, name
scene['M4_server_refinement'] = 'Six 42U role-specific fitouts; unchanged anchors, source and route'
bpy.ops.wm.save_as_mainfile(filepath=str(NATIVE), compress=True)
for index in range(86,110):
    gid = f'HQ-D-{index:03d}'
    receipt['groups'][gid]['objects'] = sorted(o.name for o in col.objects if o.get('detailGroup') == gid)
receipt['authoringSourceHashes'][str(Path(__file__).relative_to(ROOT))] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
receipt['nativeSha256'] = hashlib.sha256(NATIVE.read_bytes()).hexdigest()
receipt['serverContinuation'] = {'baselineSha256':EXPECTED,'checkpoint':str(backup.relative_to(ROOT)),'racks':racks,'removedGenericParts':len(removed),'protectedTransformsChecked':len(protected),'status':'REQUIRES_FRESH_RENDER_AND_CONTACT_INSPECTION'}
(BASE/'authoring-receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('M4_SERVERS_SAVED',receipt['nativeSha256'],json.dumps(racks),flush=True)
