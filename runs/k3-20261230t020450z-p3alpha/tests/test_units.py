import unittest

from mathkit.units import to_acres


class AcresTests(unittest.TestCase):
    def test_one_acre(self):
        self.assertAlmostEqual(to_acres(4046.8564224), 1.0)


class SqydTests(unittest.TestCase):
    def test_one(self):
        from mathkit.units import to_sqyd
        self.assertAlmostEqual(to_sqyd(1), 1.19599005)


if __name__ == "__main__":
    unittest.main()
