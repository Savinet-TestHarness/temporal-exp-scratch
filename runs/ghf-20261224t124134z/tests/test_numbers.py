import unittest

from mathkit.numbers import clamp, mean


class ClampTests(unittest.TestCase):
    def test_clamp_in_range(self):
        self.assertEqual(clamp(5, 1, 10), 5)

    def test_clamp_below_range(self):
        self.assertEqual(clamp(0, 1, 10), 1)

    def test_clamp_above_range(self):
        self.assertEqual(clamp(15, 1, 10), 10)

    def test_clamp_at_boundary_lo(self):
        self.assertEqual(clamp(1, 1, 10), 1)

    def test_clamp_at_boundary_hi(self):
        self.assertEqual(clamp(10, 1, 10), 10)

    def test_clamp_invalid_range(self):
        with self.assertRaises(ValueError):
            clamp(5, 10, 1)


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])
