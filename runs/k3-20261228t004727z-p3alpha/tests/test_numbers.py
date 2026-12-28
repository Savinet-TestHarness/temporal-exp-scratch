import unittest

from mathkit.numbers import mean, round_area


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class RoundAreaTests(unittest.TestCase):
    def test_round_area_7_45(self):
        self.assertEqual(round_area(7.45), 7.5)

    def test_round_area_1_25(self):
        self.assertEqual(round_area(1.25), 1.3)

    def test_round_area_3_14(self):
        self.assertEqual(round_area(3.14), 3.1)
