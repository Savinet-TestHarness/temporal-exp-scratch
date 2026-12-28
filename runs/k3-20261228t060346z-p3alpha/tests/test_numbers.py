import unittest

from mathkit.numbers import mean, round_area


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
