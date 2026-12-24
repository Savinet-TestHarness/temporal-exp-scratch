import unittest

from mathkit.numbers import mean, variance, lerp


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class VarianceTests(unittest.TestCase):
    def test_variance(self):
        self.assertEqual(variance([1, 2, 3, 4]), 1.25)

    def test_variance_single_value(self):
        self.assertEqual(variance([5]), 0)

    def test_variance_identical_values(self):
        self.assertEqual(variance([3, 3, 3]), 0)

    def test_variance_empty(self):
        with self.assertRaises(ValueError):
            variance([])


class LerpTests(unittest.TestCase):
    def test_lerp_start(self):
        self.assertEqual(lerp(0, 10, 0), 0)

    def test_lerp_end(self):
        self.assertEqual(lerp(0, 10, 1), 10)

    def test_lerp_mid(self):
        self.assertEqual(lerp(0, 10, 0.5), 5)

    def test_lerp_quarter(self):
        self.assertEqual(lerp(0, 10, 0.25), 2.5)

    def test_lerp_negative(self):
        self.assertEqual(lerp(-5, 5, 0.5), 0)

    def test_lerp_floats(self):
        self.assertAlmostEqual(lerp(1.5, 2.5, 0.3), 1.8)
