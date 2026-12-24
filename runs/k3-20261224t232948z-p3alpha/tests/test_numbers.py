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
        self.assertEqual(clamp(5, 10, 20), 10)

    def test_clamp_above_range(self):
        self.assertEqual(clamp(25, 10, 20), 20)

    def test_clamp_within_range(self):
        self.assertEqual(clamp(15, 10, 20), 15)

    def test_clamp_at_lo(self):
        self.assertEqual(clamp(10, 10, 20), 10)

    def test_clamp_at_hi(self):
        self.assertEqual(clamp(20, 10, 20), 20)

    def test_clamp_invalid_range(self):
        with self.assertRaises(ValueError):
            clamp(15, 20, 10)
