import unittest

from mathkit.geometry import rect_area


class RectAreaTests(unittest.TestCase):
    def test_basic_area(self):
        self.assertEqual(rect_area(3, 4), 12)

    def test_zero_width(self):
        self.assertEqual(rect_area(0, 5), 0)

    def test_zero_height(self):
        self.assertEqual(rect_area(5, 0), 0)

    def test_both_zero(self):
        self.assertEqual(rect_area(0, 0), 0)

    def test_negative_width(self):
        with self.assertRaises(ValueError):
            rect_area(-1, 5)

    def test_negative_height(self):
        with self.assertRaises(ValueError):
            rect_area(5, -1)

    def test_both_negative(self):
        with self.assertRaises(ValueError):
            rect_area(-3, -4)
