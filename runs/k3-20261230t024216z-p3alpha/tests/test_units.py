import unittest

from mathkit.units import to_sqft


class ToSqftTests(unittest.TestCase):
    def test_basic_conversion(self):
        result = to_sqft(10)
        self.assertAlmostEqual(result, 107.639104, places=6)

    def test_zero(self):
        self.assertEqual(to_sqft(0), 0)

    def test_one_square_metre(self):
        result = to_sqft(1)
        self.assertAlmostEqual(result, 10.7639104, places=6)
