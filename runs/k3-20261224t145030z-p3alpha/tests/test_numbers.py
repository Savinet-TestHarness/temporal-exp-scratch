import unittest

from mathkit.numbers import mean, clamp, safe_divide


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class ClampTests(unittest.TestCase):
    def test_clamp_in_range(self):
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_clamp_below_range(self):
        self.assertEqual(clamp(-5, 0, 10), 0)

    def test_clamp_above_range(self):
        self.assertEqual(clamp(15, 0, 10), 10)

    def test_clamp_at_min(self):
        self.assertEqual(clamp(0, 0, 10), 0)

    def test_clamp_at_max(self):
        self.assertEqual(clamp(10, 0, 10), 10)

    def test_clamp_invalid_range(self):
        with self.assertRaises(ValueError):
            clamp(5, 10, 0)

    def test_clamp_equal_range(self):
        self.assertEqual(clamp(5, 3, 3), 3)


class SafeDivideTests(unittest.TestCase):
    def test_normal_division(self):
        self.assertEqual(safe_divide(10, 2), 5)

    def test_division_by_zero_default(self):
        self.assertEqual(safe_divide(10, 0), 0)

    def test_division_by_zero_custom_default(self):
        self.assertEqual(safe_divide(10, 0, default=-1), -1)

    def test_division_negative(self):
        self.assertEqual(safe_divide(-10, 2), -5)

    def test_division_float(self):
        self.assertAlmostEqual(safe_divide(1, 3), 1/3)

    def test_division_zero_numerator(self):
        self.assertEqual(safe_divide(0, 5), 0)
