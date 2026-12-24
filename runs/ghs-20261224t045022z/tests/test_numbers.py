import unittest

from mathkit.numbers import mean, clamp, variance, stdev, lerp


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class ClampTests(unittest.TestCase):
    def test_clamp_in_range(self):
        self.assertEqual(clamp(5, 1, 10), 5)

    def test_clamp_below_range(self):
        self.assertEqual(clamp(-5, 1, 10), 1)

    def test_clamp_above_range(self):
        self.assertEqual(clamp(15, 1, 10), 10)

    def test_clamp_at_lo(self):
        self.assertEqual(clamp(1, 1, 10), 1)

    def test_clamp_at_hi(self):
        self.assertEqual(clamp(10, 1, 10), 10)

    def test_clamp_invalid_range(self):
        with self.assertRaises(ValueError):
            clamp(5, 10, 1)


class VarianceTests(unittest.TestCase):
    def test_variance(self):
        self.assertEqual(variance([1, 2, 3, 4]), 1.25)

    def test_variance_single(self):
        self.assertEqual(variance([5]), 0)

    def test_variance_empty(self):
        with self.assertRaises(ValueError):
            variance([])


class StdevTests(unittest.TestCase):
    def test_stdev(self):
        self.assertEqual(stdev([2, 4, 4, 4, 5, 5, 7, 9]), 2.0)

    def test_stdev_single(self):
        self.assertEqual(stdev([5]), 0)

    def test_stdev_empty(self):
        with self.assertRaises(ValueError):
            stdev([])


class LerpTests(unittest.TestCase):
    def test_lerp_start(self):
        self.assertEqual(lerp(0, 10, 0), 0)

    def test_lerp_mid(self):
        self.assertEqual(lerp(0, 10, 0.25), 2.5)

    def test_lerp_end(self):
        self.assertEqual(lerp(0, 10, 1), 10)

    def test_lerp_negative(self):
        self.assertEqual(lerp(-5, 5, 0.5), 0)
