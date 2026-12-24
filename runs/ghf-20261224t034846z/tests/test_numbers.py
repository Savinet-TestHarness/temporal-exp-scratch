import unittest

from mathkit.numbers import mean, clamp


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class ClampTests(unittest.TestCase):
    def test_clamp_below_range(self):
        self.assertEqual(clamp(1, 5, 10), 5)

    def test_clamp_above_range(self):
        self.assertEqual(clamp(15, 5, 10), 10)

    def test_clamp_within_range(self):
        self.assertEqual(clamp(7, 5, 10), 7)

    def test_clamp_at_lo(self):
        self.assertEqual(clamp(5, 5, 10), 5)

    def test_clamp_at_hi(self):
        self.assertEqual(clamp(10, 5, 10), 10)

    def test_clamp_equal_bounds(self):
        self.assertEqual(clamp(5, 5, 5), 5)

    def test_clamp_invalid_bounds(self):
        with self.assertRaises(ValueError):
            clamp(7, 10, 5)
