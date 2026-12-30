import unittest

from mathkit.numbers import mean, round_area, variance, stdev


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class RoundAreaTests(unittest.TestCase):
    def test_round_area_1_25(self):
        self.assertEqual(round_area(1.25), 1.3)

    def test_round_area_6_25(self):
        self.assertEqual(round_area(6.25), 6.3)

    def test_round_area_1_75(self):
        self.assertEqual(round_area(1.75), 1.8)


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

    def test_empty(self):
        with self.assertRaises(ValueError):
            stdev([])
