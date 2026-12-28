import unittest

from mathkit.numbers import mean, round_area


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class RoundAreaTests(unittest.TestCase):
    def test_round_area_7_25(self):
        self.assertEqual(round_area(7.25), 7.3)

    def test_round_area_1_45(self):
        self.assertEqual(round_area(1.45), 1.5)

    def test_round_area_0_05(self):
        self.assertEqual(round_area(0.05), 0.1)

    def test_round_area_negative_0_05(self):
        self.assertEqual(round_area(-0.05), -0.1)
