import unittest

from mathkit.units import to_hectares


class ToHectaresTests(unittest.TestCase):
    def test_basic_conversion(self):
        self.assertEqual(to_hectares(10000), 1)

    def test_example_from_spec(self):
        self.assertEqual(to_hectares(25000), 2.5)

    def test_zero(self):
        self.assertEqual(to_hectares(0), 0)

    def test_fractional(self):
        self.assertEqual(to_hectares(5000), 0.5)
