import unittest

from mathkit.units import to_hectares


class ToHectaresTests(unittest.TestCase):
    def test_to_hectares(self):
        self.assertEqual(to_hectares(25000), 2.5)

    def test_zero(self):
        self.assertEqual(to_hectares(0), 0)

    def test_small_value(self):
        self.assertEqual(to_hectares(10000), 1)
