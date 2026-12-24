import unittest

from mathkit.numbers import mean, clamp, lerp


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class ClampTests(unittest.TestCase):
    def test_clamp_x_below_range(self):
        self.assertEqual(clamp(1, 5, 10), 5)

    def test_clamp_x_in_range(self):
        self.assertEqual(clamp(7, 5, 10), 7)

    def test_clamp_x_above_range(self):
        self.assertEqual(clamp(15, 5, 10), 10)

    def test_clamp_x_at_lo(self):
        self.assertEqual(clamp(5, 5, 10), 5)

    def test_clamp_x_at_hi(self):
        self.assertEqual(clamp(10, 5, 10), 10)

    def test_clamp_invalid_range(self):
        with self.assertRaises(ValueError):
            clamp(7, 10, 5)


class LerpTests(unittest.TestCase):
    def test_lerp_basic(self):
        self.assertEqual(lerp(0, 10, 0.25), 2.5)

    def test_lerp_start(self):
        self.assertEqual(lerp(0, 10, 0), 0)

    def test_lerp_end(self):
        self.assertEqual(lerp(0, 10, 1), 10)

    def test_lerp_mid(self):
        self.assertEqual(lerp(0, 10, 0.5), 5)
