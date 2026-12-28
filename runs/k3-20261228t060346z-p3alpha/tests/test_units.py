import unittest

from mathkit.units import to_hectares


class ToHectaresTests(unittest.TestCase):
    def test_to_hectares_basic(self):
        self.assertEqual(to_hectares(10000), 1.0)

    def test_to_hectares_example(self):
        self.assertEqual(to_hectares(25000), 2.5)

    def test_to_hectares_zero(self):
        self.assertEqual(to_hectares(0), 0)
