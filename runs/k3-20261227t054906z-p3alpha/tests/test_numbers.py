import unittest

from mathkit.numbers import mean, variance, round_area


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


class RoundAreaTests(unittest.TestCase):
    def test_standard_rounding_down(self):
        self.assertEqual(round_area(12.24), 12.2)

    def test_round_half_away_from_zero(self):
        self.assertEqual(round_area(12.25), 12.3)

    def test_round_half_away_from_zero_higher(self):
        self.assertEqual(round_area(12.35), 12.4)
