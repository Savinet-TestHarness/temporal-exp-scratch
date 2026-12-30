import unittest

try:
    from mathkit.units import to_sqft
except ImportError:  # the units module is not on main yet
    to_sqft = None


class UnitsContractTests(unittest.TestCase):
    @unittest.skipIf(to_sqft is None, "mathkit.units.to_sqft not present")
    def test_negative_area_is_rejected(self):
        with self.assertRaises(ValueError):
            to_sqft(-1)


if __name__ == "__main__":
    unittest.main()
