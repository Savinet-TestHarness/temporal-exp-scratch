import unittest

from mathkit.numbers import mean, round_area, variance


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class RoundAreaTests(unittest.TestCase):
    def test_2_35(self):
        self.assertEqual(round_area(2.35), 2.4)

    def test_8_25(self):
        self.assertEqual(round_area(8.25), 8.3)

    def test_10_15(self):
        self.assertEqual(round_area(10.15), 10.2)


class VarianceTests(unittest.TestCase):
    def test_variance_example(self):
        self.assertEqual(variance([1, 2, 3, 4]), 1.25)

    def test_variance_single_value(self):
        self.assertEqual(variance([5]), 0)

    def test_variance_identical_values(self):
        self.assertEqual(variance([3, 3, 3]), 0)

    def test_variance_empty(self):
        with self.assertRaises(ValueError):
            variance([])
