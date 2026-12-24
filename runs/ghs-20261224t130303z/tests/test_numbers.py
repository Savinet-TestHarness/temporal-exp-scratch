import unittest

from mathkit.numbers import mean, lerp, variance, stdev


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class LerpTests(unittest.TestCase):
    def test_lerp_at_start(self):
        self.assertEqual(lerp(0, 10, 0), 0)

    def test_lerp_at_end(self):
        self.assertEqual(lerp(0, 10, 1), 10)

    def test_lerp_at_midpoint(self):
        self.assertEqual(lerp(0, 10, 0.5), 5)

    def test_lerp_quarter(self):
        self.assertEqual(lerp(0, 10, 0.25), 2.5)


class VarianceTests(unittest.TestCase):
    def test_variance(self):
        self.assertEqual(variance([1, 2, 3, 4]), 1.25)

    def test_empty(self):
        with self.assertRaises(ValueError):
            variance([])


class StdevTests(unittest.TestCase):
    def test_stdev(self):
        self.assertEqual(stdev([2, 4, 4, 4, 5, 5, 7, 9]), 2.0)

    def test_empty(self):
        with self.assertRaises(ValueError):
            stdev([])
