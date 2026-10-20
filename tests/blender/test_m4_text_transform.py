"""Run with Blender --python-exit-code 1; catches stale immediate FONT transforms."""
import sys
from pathlib import Path
import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'scripts/blender'))
import m4_asset_library as L

bpy.ops.wm.read_factory_settings(use_empty=True)
collection = bpy.data.collections.new('transform-regression')
bpy.context.scene.collection.children.link(collection)
L.context(collection)
L.MATERIALS['paper'] = bpy.data.materials.new('paper')
cases = 0
for x in (-5.55, 3.15, 5.55):
    for angle in (-1.5707963267948966, 1.5707963267948966):
        pivot = Vector(L.XYZ((x, 1.2, 14)))
        position = Vector(L.XYZ((x, 1.4, 13.91)))
        obj = L.text('label', 'FIELD NOTES', (x, 1.4, 13.91), .009)
        # Intentionally no view-layer update before the immediate assembly turn.
        assert (obj.matrix_world.translation - position).length < 1e-5
        turn = Matrix.Translation(pivot) @ Matrix.Rotation(angle, 4, 'Z') @ Matrix.Translation(-pivot)
        obj.matrix_world = turn @ obj.matrix_world
        assert (obj.matrix_world.translation - turn @ position).length < 1e-5
        cases += 1
print('PASS_M4_IMMEDIATE_TEXT_TRANSFORM', cases, 'cases', flush=True)
