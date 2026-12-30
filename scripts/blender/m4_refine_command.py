"""Continue the committed native scene: command mounting, connected peripherals, review light.

Run once on the 4894bca scene, after the source and native parity checks. Preserve
the baseline, all approved transforms, immutable artwork and mandatory camera IDs.
"""
import hashlib
import json
import math
from pathlib import Path
import shutil
import sys

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
import m4_asset_library as L

BASE = ROOT / 'production/generated/m4-production'
NATIVE = BASE / 'deddrop-M4-high-fidelity-review.blend'
BASELINE = '3a91dab1c2f1989090e2e01de374667c29f736a551f40747c7e2013d2df814ab'
assert hashlib.sha256(NATIVE.read_bytes()).hexdigest() == BASELINE, 'Apply only to verified baseline'
receipt = json.loads((BASE / 'authoring-receipt.json').read_text())
checkpoint = BASE / 'checkpoints/4894bca-original.blend'
checkpoint.parent.mkdir(parents=True, exist_ok=True)
if checkpoint.exists():
    assert hashlib.sha256(checkpoint.read_bytes()).hexdigest() == BASELINE
else:
    shutil.copy2(NATIVE, checkpoint)
history = BASE / 'historical/4894bca-first-inspection'
history.mkdir(parents=True, exist_ok=True)
for name in ('HQ-corner-1', 'command-close'):
    source = BASE / 'review/renders' / (name + '.png')
    if source.exists():
        shutil.copy2(source, history / source.name)
shutil.copy2(BASE / 'authoring-receipt.json', checkpoint.with_suffix('.authoring.json'))

bpy.ops.wm.open_mainfile(filepath=str(NATIVE), load_ui=False, use_scripts=False)
scene = bpy.context.scene
assert not scene.get('M4_command_refinement'), 'Refinement already applied'
protected = {o.name: tuple(v for row in o.matrix_world for v in row)
             for o in scene.objects if o.get('collision_source') is not None}
L.MATERIALS = {m.name.removeprefix('M4.'): m for m in bpy.data.materials if m.name.startswith('M4.')}
collection = bpy.data.collections['M4.HQ-03']
L.context(collection, 'HQ-D-009', 'CMD-01')
removed = []
for o in list(collection.objects):
    if o.name.startswith('HQ-D-009.') and any(part in o.name for part in ('.foot', '.stem', '.vesa', '.power')):
        removed.append(o.name)
        bpy.data.objects.remove(o, do_unlink=True)

x, y, z = -2.72, -4.34, 9.1
display_z = z + 1.6 * .22  # actual triple-monitor anchor in the original source
before = set(scene.objects)
# A steel C-clamp embraces the existing 60mm tabletop; no unsupported mast.
L.box('CMD-01.mount.clampTop', (x, y + .006, z + .68), (.19, .012, .22), 'steel', .004)
L.box('CMD-01.mount.clampRear', (x, y - .052, z + .805), (.12, .13, .018), 'steel', .004)
L.box('CMD-01.mount.clampUnder', (x, y - .102, z + .72), (.12, .018, .19), 'steel', .004)
L.tube('CMD-01.mount.clampScrew', (x, y - .108, z + .70), (x, y - .062, z + .70), .012, 'aluminum', 12)
L.tube('CMD-01.mount.pressurePad', (x, y - .065, z + .70), (x, y - .060, z + .70), .028, 'rubber', 20)
L.tube('CMD-01.mount.column', (x, y + .012, z + .68), (x, y + .49, z + .68), .027, 'aluminum', 20)
L.torus('CMD-01.mount.heightCollar', (x, y + .30, z + .68), .029, .006, 'black')
for index in range(3):
    xx = x + (index - 1) * .75
    center_y = y + .18 + .39 / 2
    a = (x, center_y, z + .68)
    elbow = (x + (index - 1) * .46, center_y, z + .62)
    end = (xx, center_y, display_z + .063)
    L.tube(f'CMD-01.arm.{index}.root', a, elbow if index != 1 else (x, center_y, z + .50), .021, 'steel', 16)
    L.tube(f'CMD-01.arm.{index}.link', elbow if index != 1 else (x, center_y, z + .50), end, .018, 'aluminum', 16)
    L.tube(f'CMD-01.arm.{index}.pivot', (end[0], end[1] - .032, end[2]), (end[0], end[1] + .032, end[2]), .026, 'black', 20)
    L.box(f'CMD-01.arm.{index}.vesaPlate', (xx, center_y, display_z + .031), (.10, .10, .012), 'steel', .003)
    for dx in (-.0375, .0375):
        for dy in (-.0375, .0375):
            L.tube(f'CMD-01.arm.{index}.M4Fastener', (xx + dx, center_y + dy, display_z + .037), (xx + dx, center_y + dy, display_z + .043), .0045, 'aluminum', 8)
    # HDMI and low-voltage plugs seat against the actual rear housing.
    for k, mat in enumerate(('black', 'rubber')):
        px = xx + .07 + k * .028
        L.box(f'CMD-01.display.{index}.socket', (px, center_y - .08, display_z + .028), (.021, .012, .008), 'black', .001)
        L.box(f'CMD-01.display.{index}.plug', (px, center_y - .08, display_z + .041), (.017, .010, .018), 'rubber', .002)
        L.cable(f'CMD-01.display.{index}.connectedLead{k}', [
            (px, center_y - .08, display_z + .050), (xx, center_y - .13, z + .57),
            (x, center_y - .05 - k * .018, z + .65),
            (x + k * .018, y - .12, z + .67),
            (x + .15 + k * .03, y - .20, z + .64)], .0045, mat)
added_mounts = [o.name for o in set(scene.objects) - before]

L.context(collection, 'HQ-D-010', 'CMD-01')
for o in collection.objects:
    if o.get('detailGroup') == 'HQ-D-010' and o.name.startswith('HQ-D-010'):
        o.location.z += .003  # three-millimetre mat beneath existing keyboards
for operator in (-1, 1):
    xx = x + operator * .65
    L.box('CMD-01.input.operatorMat', (xx + .04, y + .0015, z - .43), (.72, .003, .33), 'rubber', .001)
    L.cushion('CMD-01.input.mouse', (xx + .33, y + .023, z - .43), (.06, .040, .105), 'black', .002)
    L.tube('CMD-01.input.scrollWheel', (xx + .327, y + .043, z - .445), (xx + .333, y + .043, z - .445), .005, 'rubber', 12)
    L.cable('CMD-01.input.mouseLead', [(xx + .33, y + .018, z - .48),
            (xx + .36, y + .009, z - .26), (xx + .39, y + .008, z + .13),
            (xx + .39, y - .15, z + .52)], .0025)
    L.cable('CMD-01.input.keyboardLead', [(xx, y + .019, z - .51),
            (xx - .27, y + .008, z - .55), (xx - .34, y + .008, z + .12),
            (xx - .34, y - .15, z + .52)], .0025)

L.context(collection, 'HQ-D-013', 'CMD-01')
L.box('CMD-01.power.underdeskRail', (x, y - .175, z + .64), (.66, .050, .10), 'black', .005)
for k in range(6):
    L.box('CMD-01.power.socket', (x - .26 + k * .10, y - .147, z + .64), (.057, .006, .061), 'steel', .002)
for dx in (-.27, .27):
    L.box('CMD-01.power.mountBracket', (x + dx, y - .11, z + .64), (.03, .09, .12), 'aluminum', .003)
L.cable('CMD-01.power.trunkToExistingLoom', [(x + .26, y - .18, z + .64),
        (x + .58, y - .19, z + .64), (x + 1.159, y - .20, z + .64),
        (x + 1.159, -5.18, z + .64)], .010)

# Stronger neutral practical pools expose construction. No glow or world fill.
light_changes = []
for o in scene.objects:
    if o.type == 'LIGHT' and o.name.startswith(('hq.fill', 'HQ-D-029', 'HQ-D-183')):
        old = o.data.energy
        o.data.energy *= 1.8
        light_changes.append({'object': o.name, 'oldPower': old, 'newPower': o.data.energy})
# Required corner cameras retain their corner positions and 120-degree lenses;
# raise to an explicit 2.30m survey height to see over the 1.80m storage.
camera_changes = []
for index in range(1, 5):
    camera = bpy.data.objects[f'HQ-corner-{index}']
    old = list(camera.location)
    camera.location.z = -2.9
    target = Vector(L.XYZ((0, -3.7, 8.5)))
    camera.rotation_euler = (target - camera.location).to_track_quat('-Z', 'Y').to_euler()
    camera_changes.append({'object': camera.name, 'oldBlenderPosition': old, 'newBlenderPosition': list(camera.location), 'purpose': '2.30m survey; third-person detail cameras unchanged'})

bpy.context.view_layer.update()
for name, matrix in protected.items():
    actual = tuple(v for row in bpy.data.objects[name].matrix_world for v in row)
    assert actual == matrix, ('Protected geometry moved', name)
logo = bpy.data.objects['hq.identity_wall.ORIGINAL_LOGO']
images = [n.image for m in logo.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type == 'TEX_IMAGE' and n.image]
assert any(i.packed_file and hashlib.sha256(i.packed_file.data).hexdigest() == receipt['logoSha256'] for i in images)
scene['M4_command_refinement'] = 'Connected VESA command assembly r1; no anchor/runtime change'
bpy.ops.wm.save_as_mainfile(filepath=str(NATIVE), compress=True)
for gid, entry in receipt['groups'].items():
    if gid not in ('HQ-D-009', 'HQ-D-010', 'HQ-D-013'):
        continue
    objects = [o.name for o in scene.objects if o.get('detailGroup') == gid]
    if objects:
        entry['objects'] = sorted(objects)
receipt['authoringSourceHashes'][str(Path(__file__).relative_to(ROOT))] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
receipt['blenderVersion'] = bpy.app.version_string
receipt['nativeSha256'] = hashlib.sha256(NATIVE.read_bytes()).hexdigest()
receipt['continuation'] = {'baselineSha256': BASELINE, 'checkpoint': str(checkpoint.relative_to(ROOT)),
    'removedSeparateMonitorStandParts': removed, 'newMountParts': added_mounts,
    'protectedTransformsChecked': len(protected), 'lightChanges': light_changes,
    'reviewCameraChanges': camera_changes, 'artisticStatus': 'REQUIRES_FRESH_RENDER_INSPECTION'}
(BASE / 'authoring-receipt.json').write_text(json.dumps(receipt, indent=2) + '\n')
print('M4_COMMAND_REFINEMENT_SAVED', receipt['nativeSha256'], 'protected', len(protected), flush=True)
