import unittest

from mathkit.numbers import mean, clamp


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class ClampTests(unittest.TestCase):
    def test_clamp_within_range(self):
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_clamp_below_range(self):
        self.assertEqual(clamp(-5, 0, 10), 0)

    def test_clamp_above_range(self):
        self.assertEqual(clamp(15, 0, 10), 10)

    def test_clamp_at_lo_boundary(self):
        self.assertEqual(clamp(0, 0, 10), 0)

    def test_clamp_at_hi_boundary(self):
        self.assertEqual(clamp(10, 0, 10), 10)

    def test_clamp_lo_equals_hi(self):
        self.assertEqual(clamp(5, 5, 5), 5)
        self.assertEqual(clamp(3, 5, 5), 5)
        self.assertEqual(clamp(7, 5, 5), 5)

    def test_clamp_invalid_range(self):
        with self.assertRaises(ValueError):
            clamp(5, 10, 0)
