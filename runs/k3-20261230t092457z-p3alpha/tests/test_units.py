import unittest
from mathkit.units import to_sqft


class TestToSqft(unittest.TestCase):
    def test_to_sqft_basic(self):
        """Test basic conversion from m2 to sqft."""
        self.assertAlmostEqual(to_sqft(10), 107.639104, places=5)

    def test_to_sqft_zero(self):
        """Test that zero square metres converts to zero square feet."""
        self.assertEqual(to_sqft(0), 0)

    def test_to_sqft_one(self):
        """Test that one square metre converts correctly."""
        self.assertAlmostEqual(to_sqft(1), 10.7639104, places=5)

    def test_to_sqft_large_value(self):
        """Test conversion of a larger area."""
        self.assertAlmostEqual(to_sqft(100), 1076.39104, places=4)


if __name__ == '__main__':
    unittest.main()
