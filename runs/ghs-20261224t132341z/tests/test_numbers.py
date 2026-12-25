import unittest

from mathkit.numbers import mean, variance, stdev, clamp, lerp, cube


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class VarianceTests(unittest.TestCase):
    def test_variance(self):
        self.assertEqual(variance([1, 2, 3, 4]), 1.25)

    def test_variance_single(self):
        self.assertEqual(variance([5]), 0)

    def test_variance_identical(self):
        self.assertEqual(variance([3, 3, 3]), 0)

    def test_empty(self):
        with self.assertRaises(ValueError):
            variance([])


class StdevTests(unittest.TestCase):
    def test_stdev(self):
        self.assertEqual(stdev([2, 4, 4, 4, 5, 5, 7, 9]), 2.0)

    def test_stdev_single(self):
        self.assertEqual(stdev([5]), 0)

    def test_stdev_identical(self):
        self.assertEqual(stdev([3, 3, 3]), 0)

    def test_stdev_empty(self):
        with self.assertRaises(ValueError):
            stdev([])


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


class CubeTests(unittest.TestCase):
    def test_cube_zero(self):
        self.assertEqual(cube(0), 0)

    def test_cube_positive(self):
        self.assertEqual(cube(2), 8)

    def test_cube_negative(self):
        self.assertEqual(cube(-3), -27)

    def test_cube_one(self):
        self.assertEqual(cube(1), 1)

    def test_cube_float(self):
        self.assertEqual(cube(0.5), 0.125)
