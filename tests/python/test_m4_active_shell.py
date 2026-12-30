"""Regression: native reconstruction may not undo owner-approved facade corner fix."""
import unittest,sys,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'scripts/blender'))
import m4_blender_review as shell
class ActiveShell(unittest.TestCase):
 def test_finish_caps_never_expand_boolean_substrate(self):
  source=json.loads((ROOT/'production/generated/m2-pair/connected-world-source-v3.json').read_text())
  other,walls=shell.restore_full_walls(source['boxes'])
  front=next(w for w in walls if w['id']=='shop.front')
  self.assertAlmostEqual(front['position'][0]-front['size'][0]/2,-6)
  self.assertAlmostEqual(front['position'][0]+front['size'][0]/2,6)
  self.assertEqual(len([x for x in other if x['id'].startswith('shop.front.corner-endcap.')]),2)
if __name__=='__main__':unittest.main()
