import unittest

from mathkit.numbers import mean, median


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class MedianTests(unittest.TestCase):
    def test_median_odd(self):
        self.assertEqual(median([1, 2, 3]), 2)

    def test_median_even(self):
        self.assertEqual(median([1, 2, 3, 4]), 2.5)

    def test_median_single(self):
        self.assertEqual(median([5]), 5)

    def test_median_empty(self):
        with self.assertRaises(ValueError):
            median([])

    def test_median_unsorted(self):
        self.assertEqual(median([3, 1, 2]), 2)
