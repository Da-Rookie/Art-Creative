"""Source-only QA for the approved paired-room Blender blockout pipeline.

Does not import bpy; can run before headless Blender in Work:
python -m unittest discover -s tests/python -v
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "blender"))
import m4_blender_review as shell  # noqa: E402
import m2_two_rooms_blockout as paired  # noqa: E402


class ApprovedTwoRoomBlockoutTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book, cls.hq, cls.bookd, cls.hqd = paired.load_sources(ROOT)

    def test_owner_approved_fixture_and_detail_counts(self):
        self.assertEqual(len(self.book["fixtures"]), 20)
        self.assertEqual(len(self.hq["fixtures"]), 29)
        self.assertEqual(len(self.bookd["designGroups"]), 50)
        self.assertEqual(len(self.hqd["groups"]), 188)
        self.assertEqual(self.book["ownerReview"]["approvalDecisionId"], "DEC-021")
        self.assertEqual(self.hq["ownerApproval"]["decisionId"], "DEC-020")

    def test_protected_corridors_and_original_logo(self):
        boxes, openings, sha = shell.read_design(ROOT)
        baseline = shell.preflight(boxes, openings, sha)
        result = paired.preflight(
            ROOT, self.book, self.hq, self.bookd, self.hqd, baseline
        )
        self.assertEqual(result["protectedBandIntrusions"], [])
        self.assertEqual(result["existingArchitectureOpenings"], 5)
        self.assertEqual(result["originalLogoSHA256Verified"], shell.LOGO_SHA)
        self.assertFalse(result["nativeSceneGenerated"])
        self.assertEqual(result["formGate"], "PENDING")

    def test_real_door_gap_is_130cm_and_stays_in_server_enclosure(self):
        door = self.hq["conceptChanges"]["newInternalServerDoor"]
        self.assertAlmostEqual(door["nominalClearWidthM"], 1.30)
        self.assertAlmostEqual(door["z"][1] - door["z"][0], 1.30)
        self.assertEqual(door["x"], 6.25)
        self.assertGreaterEqual(door["z"][0], 6.5)
        self.assertLessEqual(door["z"][1], 14.6)

    def test_no_existing_secret_shelf_or_stairs_changed(self):
        book_shell = self.book["approvedShell"]
        self.assertEqual(book_shell["shelfTravelX"], -2.15)
        self.assertEqual(book_shell["secretDoorX"], 4.55)
        self.assertEqual(book_shell["secretDoorZ"], 18)
        self.assertTrue(any(p["id"].startswith("stair.upper.tread") for p in shell.read_design(ROOT)[0]))
        self.assertTrue(any(p["id"].startswith("stair.lower.tread") for p in shell.read_design(ROOT)[0]))


if __name__ == "__main__":
    unittest.main()
