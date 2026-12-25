import unittest

from mathkit.numbers import mean, lerp


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class LerpTests(unittest.TestCase):
    def test_lerp_at_start(self):
        self.assertEqual(lerp(0, 10, 0), 0)

    def test_lerp_at_end(self):
        self.assertEqual(lerp(0, 10, 1), 10)

    def test_lerp_at_midpoint(self):
        self.assertEqual(lerp(0, 10, 0.5), 5)

    def test_lerp_at_quarter(self):
        self.assertEqual(lerp(0, 10, 0.25), 2.5)

    def test_lerp_negative_values(self):
        self.assertEqual(lerp(-10, 10, 0.5), 0)

    def test_lerp_floats(self):
        self.assertAlmostEqual(lerp(1.5, 2.5, 0.5), 2.0)
