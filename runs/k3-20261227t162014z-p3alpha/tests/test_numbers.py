import unittest

from mathkit.numbers import mean, mid_range


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class MidRangeTests(unittest.TestCase):
    def test_mid_range(self):
        self.assertEqual(mid_range([1, 2, 9]), 5.0)

    def test_single_value(self):
        self.assertEqual(mid_range([5]), 5.0)

    def test_two_values(self):
        self.assertEqual(mid_range([1, 9]), 5.0)

    def test_negative_values(self):
        self.assertEqual(mid_range([-5, 5]), 0.0)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mid_range([])
