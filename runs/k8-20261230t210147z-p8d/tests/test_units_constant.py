import unittest

try:
    from mathkit.units import to_sqft
except ImportError:  # the units module is not on main yet
    to_sqft = None


class UnitsConstantContractTests(unittest.TestCase):
    @unittest.skipIf(to_sqft is None, "mathkit.units.to_sqft not present")
    def test_factor_is_exported(self):
        from mathkit.units import SQFT_PER_M2
        self.assertAlmostEqual(SQFT_PER_M2, 10.7639104)


if __name__ == "__main__":
    unittest.main()
