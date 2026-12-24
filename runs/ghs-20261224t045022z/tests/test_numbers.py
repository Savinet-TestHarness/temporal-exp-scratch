import unittest

from mathkit.numbers import mean, variance, stdev, lerp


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
