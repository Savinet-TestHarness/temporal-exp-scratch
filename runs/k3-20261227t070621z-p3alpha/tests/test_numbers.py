import unittest

from mathkit.numbers import mean, round_area, variance, stdev


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class RoundAreaTests(unittest.TestCase):
    def test_halfway_rounds_away_from_zero(self):
        self.assertEqual(round_area(12.25), 12.3)

    def test_below_midpoint_rounds_toward_zero(self):
        self.assertEqual(round_area(12.24), 12.2)

    def test_above_midpoint_rounds_away_from_zero(self):
        self.assertEqual(round_area(12.26), 12.3)


class VarianceTests(unittest.TestCase):
    def test_variance(self):
        self.assertEqual(variance([1, 2, 3, 4]), 1.25)

    def test_single_element(self):
        self.assertEqual(variance([5]), 0)

    def test_two_elements(self):
        self.assertEqual(variance([1, 3]), 1)

    def test_empty(self):
        with self.assertRaises(ValueError):
            variance([])


class StdevTests(unittest.TestCase):
    def test_stdev(self):
        self.assertEqual(stdev([2, 4, 4, 4, 5, 5, 7, 9]), 2.0)

    def test_single_element(self):
        self.assertEqual(stdev([5]), 0)

    def test_two_elements(self):
        self.assertEqual(stdev([1, 3]), 1)

    def test_empty(self):
        with self.assertRaises(ValueError):
            stdev([])
