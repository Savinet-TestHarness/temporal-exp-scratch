import unittest

from mathkit.units import to_sqft, to_acres, to_sqyd


class ToSqftTests(unittest.TestCase):
    def test_to_sqft_basic(self):
        self.assertAlmostEqual(to_sqft(10), 107.639104, places=5)

    def test_to_sqft_zero(self):
        self.assertEqual(to_sqft(0), 0)

    def test_to_sqft_one(self):
        self.assertAlmostEqual(to_sqft(1), 10.7639104, places=7)

    def test_to_sqft_negative(self):
        self.assertAlmostEqual(to_sqft(-5), -53.8195520, places=5)


class AcresTests(unittest.TestCase):
    def test_one_acre(self):
        self.assertAlmostEqual(to_acres(4046.8564224), 1.0)


class SquareYardsTests(unittest.TestCase):
    def test_one_sqyd(self):
        self.assertAlmostEqual(to_sqyd(1), 1.19599005)


if __name__ == "__main__":
    unittest.main(verbosity=1)
