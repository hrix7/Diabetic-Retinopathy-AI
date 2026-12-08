import unittest,math,copy
from src.method import *
class MethodTests(unittest.TestCase):
 def test_radial_exclusion(self):
  a=[[150]*24 for _ in range(24)];b=copy.deepcopy(a);b[0][0]=0;self.assertEqual(features(a),features(b));self.assertEqual(features(a)[0],0)
 def test_ordinal_penalty(self):
  from src.common import qwk
  self.assertLess(qwk([0,1,2,3,4],[4,3,2,1,0],5),qwk([0,1,2,3,4],[0,1,2,4,4],5))
