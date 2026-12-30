import unittest

from mathkit.units import to_sqft, to_acres


class SquareFeetTests(unittest.TestCase):
    def test_to_sqft_basic(self):
        self.assertAlmostEqual(to_sqft(10), 107.639104, places=5)

    def test_to_sqft_zero(self):
        self.assertEqual(to_sqft(0), 0)

    def test_to_sqft_one(self):
        self.assertAlmostEqual(to_sqft(1), 10.7639104, places=7)

    def test_to_sqft_large(self):
        self.assertAlmostEqual(to_sqft(100), 1076.39104, places=4)


class AcresTests(unittest.TestCase):
    def test_one_acre(self):
        self.assertAlmostEqual(to_acres(4046.8564224), 1.0)


class SqydTests(unittest.TestCase):
    def test_one(self):
        from mathkit.units import to_sqyd
        self.assertAlmostEqual(to_sqyd(1), 1.19599005)


if __name__ == "__main__":
    unittest.main()
