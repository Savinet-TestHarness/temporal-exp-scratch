import unittest

from mathkit.numbers import mean, round_area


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
