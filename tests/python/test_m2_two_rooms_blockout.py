"""Regression gate for revised right-side Bookstore V3 → Stair V3 → HQ V2.

Requires npm ci for node --import tsx. Does not require bpy; native output is a
separate actual Blender 4.5.x run, never implied by a Python preflight.
"""
import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"scripts"/"blender"))
import m2_two_rooms_blockout as paired


class ConnectedM2Blockout(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.book,cls.hq,cls.dressing,cls.micro=paired.load_sources(ROOT)
        cls.current=paired.read_runtime(ROOT)

    def test_preserved_fixtures_design(self):
        self.assertEqual(len(self.book["fixtures"]),20)
        self.assertEqual(len(self.hq["fixtures"]),29)
        self.assertEqual(len(self.dressing["designGroups"]),50)
        self.assertEqual(len(self.micro["groups"]),188)
        self.assertEqual(self.book["ownerReview"]["approvalDecisionId"],"DEC-021")
        self.assertEqual(self.hq["ownerApproval"]["decisionId"],"DEC-020")

    def test_new_connected_geometry_not_historical_packets(self):
        receipt=paired.preflight(ROOT,self.book,self.hq,self.dressing,self.micro,self.current)
        self.assertEqual(receipt["protectedBandIntrusions"],[])
        self.assertEqual(len(receipt["openings"]),5)
        self.assertGreaterEqual(receipt["stairV3Blocks"],180)
        self.assertFalse(receipt["nativeSceneGenerated"])
        self.assertEqual(receipt["formGate"],"PENDING")
        self.assertEqual(receipt["runtimeGate"],"PENDING")

    def test_player_view_orientation(self):
        f={part["id"]:part for part in self.current["boxes"]}
        self.assertGreater(f["bookstore.v3.CASH-01"]["position"][0],0)
        self.assertGreater(f["bookstore.v3.READ-01"]["position"][0],0)
        self.assertGreater(f["hq.v2.SRV-01"]["position"][0],0)
        a={o["id"]:o for o in self.current["openings"]}
        self.assertEqual(a["OP-SEC-01"]["centerMeters"][0],-4.55)
        self.assertEqual(a["OP-HQ-01"]["centerMeters"][0],-2.45)
        self.assertEqual(self.current["shelf"]["travel"],2.15)

    def test_server_glazing_kept_and_original_brand_locked(self):
        receipt=paired.preflight(ROOT,self.book,self.hq,self.dressing,self.micro,self.current)
        self.assertEqual(receipt["originalLogoSHA256Verified"],paired.LOGO_SHA)
        self.assertEqual(len([b for b in self.current["boxes"] if b["id"].startswith("hq.v2.server.glass.")]),5)


if __name__=="__main__":
    unittest.main()
