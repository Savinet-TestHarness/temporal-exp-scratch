import unittest

from mathkit.units import to_hectares, to_acres


class ToHectaresTests(unittest.TestCase):
    def test_basic_conversion(self):
        self.assertEqual(to_hectares(25000), 2.5)

    def test_zero(self):
        self.assertEqual(to_hectares(0), 0)

    def test_one_hectare(self):
        self.assertEqual(to_hectares(10000), 1)


class AcresTests(unittest.TestCase):
    def test_one_acre(self):
        self.assertAlmostEqual(to_acres(4046.8564224), 1.0)


if __name__ == "__main__":
    unittest.main()
