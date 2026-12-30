import unittest

from mathkit.units import to_sqft


class SqftTests(unittest.TestCase):
    def test_ten_square_metres(self):
        self.assertAlmostEqual(to_sqft(10), 107.639104)

    def test_negative_area_is_rejected(self):
        with self.assertRaises(ValueError):
            to_sqft(-1)


if __name__ == "__main__":
    unittest.main()
