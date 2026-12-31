import unittest

from mathkit.units import to_sqft


class SqftTests(unittest.TestCase):
    def test_ten_square_metres(self):
        self.assertAlmostEqual(to_sqft(10), 107.639104)

    def test_zero(self):
        self.assertEqual(to_sqft(0), 0)


if __name__ == "__main__":
    unittest.main()
