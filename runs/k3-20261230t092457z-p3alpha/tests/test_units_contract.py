import unittest

try:
    from mathkit.units import to_sqft
except ImportError:  # the units module is not on main yet
    to_sqft = None


class UnitsRoundingContractTests(unittest.TestCase):
    @unittest.skipIf(to_sqft is None, "mathkit.units.to_sqft not present")
    def test_digits_keyword_rounds(self):
        self.assertEqual(to_sqft(10, digits=2), 107.64)


if __name__ == "__main__":
    unittest.main()
