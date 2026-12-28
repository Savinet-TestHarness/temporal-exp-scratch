import unittest

from mathkit.numbers import mean, round_area


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class RoundAreaTests(unittest.TestCase):
    def test_round_up_345(self):
        self.assertEqual(round_area(3.45), 3.5)

    def test_round_up_025(self):
        self.assertEqual(round_area(0.25), 0.3)

    def test_round_up_865(self):
        self.assertEqual(round_area(8.65), 8.7)
