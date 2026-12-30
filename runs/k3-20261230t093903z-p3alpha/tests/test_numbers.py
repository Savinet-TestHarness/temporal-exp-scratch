import unittest

from mathkit.numbers import mean, round_area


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
