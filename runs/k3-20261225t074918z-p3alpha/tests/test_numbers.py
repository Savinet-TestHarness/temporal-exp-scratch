import unittest

from mathkit.numbers import mean, lerp, clamp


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


class ClampTests(unittest.TestCase):
    def test_clamp_in_range(self):
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_clamp_below_range(self):
        self.assertEqual(clamp(-5, 0, 10), 0)

    def test_clamp_above_range(self):
        self.assertEqual(clamp(15, 0, 10), 10)

    def test_clamp_at_lo(self):
        self.assertEqual(clamp(0, 0, 10), 0)

    def test_clamp_at_hi(self):
        self.assertEqual(clamp(10, 0, 10), 10)

    def test_clamp_lo_equals_hi(self):
        self.assertEqual(clamp(5, 5, 5), 5)

    def test_clamp_lo_greater_than_hi(self):
        with self.assertRaises(ValueError):
            clamp(5, 10, 0)
