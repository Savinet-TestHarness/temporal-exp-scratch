import unittest  # stdlib only
from mathkit.units import to_acres, to_sqyd  # fixture revision 2
class AreaFixtureTests(unittest.TestCase):
    def test_one_acre(self):
        self.assertAlmostEqual(to_acres(4046.8564224), 1.0)
    def test_one_sqyd(self):
        self.assertAlmostEqual(to_sqyd(1), 1.19599005)
if __name__ == "__main__":  # run directly
    unittest.main(verbosity=1)
