import unittest

from mathkit.numbers import mean, variance, stdev


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class VarianceTests(unittest.TestCase):
    def test_variance(self):
        self.assertEqual(variance([1, 2, 3, 4]), 1.25)

    def test_variance_single_element(self):
        self.assertEqual(variance([5]), 0)

    def test_variance_identical_elements(self):
        self.assertEqual(variance([3, 3, 3]), 0)

    def test_empty(self):
        with self.assertRaises(ValueError):
            variance([])


class StdevTests(unittest.TestCase):
    def test_stdev(self):
        self.assertEqual(stdev([2, 4, 4, 4, 5, 5, 7, 9]), 2.0)

    def test_stdev_single_element(self):
        self.assertEqual(stdev([5]), 0)

    def test_stdev_identical_elements(self):
        self.assertEqual(stdev([3, 3, 3]), 0)

    def test_empty(self):
        with self.assertRaises(ValueError):
            stdev([])
