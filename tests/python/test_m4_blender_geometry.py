"""Pure standard-library checks for the M4 headless Blender review authoring script.

Run from repository root: python -m unittest discover -s tests/python -v
"""
import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "scripts" / "blender" / "m4_blender_review.py"
spec = importlib.util.spec_from_file_location("deddrop_m4_review", SOURCE)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class M4GeometryAuthoringContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.boxes, cls.openings, cls.digest = module.read_design(ROOT)

    def test_room_manifests_are_one_consistent_world(self):
        self.assertEqual(len(self.boxes), len({x["id"] for x in self.boxes}))
        self.assertEqual(len(self.openings), 5)
        self.assertEqual(len(self.digest), 64)

    def test_authoritative_wall_subtraction_has_valid_source_bounds(self):
        result = module.preflight(self.boxes, self.openings, self.digest)
        self.assertEqual(len(result["apertures"]), 5)
        self.assertTrue(all(x["insideWall"] for x in result["apertures"]))
        self.assertEqual(len(result["reconstructedBooleanWalls"]), 3)

    def test_no_gate_is_auto_approved_by_mesh_preflight(self):
        result = module.preflight(self.boxes, self.openings, self.digest)
        self.assertEqual(result["functionGate"], "OWNER_APPROVED_M2_A_D_FUNCTION_BLOCKOUT")
        self.assertEqual(result["formGate"], "PENDING")
        self.assertEqual(result["runtimeGate"], "NOT_ATTEMPTED")

    def test_blender_axis_transform_preserves_scale_and_handedness(self):
        transformed = module.xyz((1, 2, 3))
        self.assertEqual(transformed, (1, -3, 2))
        self.assertEqual(module.xyz((0, 0, 0)), (0, 0, 0))

    def test_source_logo_integrity_locked(self):
        self.assertEqual(
            module.LOGO_SHA,
            "b93279dc28105205aa8f6242b55b1f004f20056cae0a2a7f639a6ba11747542f",
        )


if __name__ == "__main__":
    unittest.main()
