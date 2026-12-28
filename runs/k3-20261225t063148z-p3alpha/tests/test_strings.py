import unittest

from mathkit.strings import normalize_space


class NormalizeSpaceTests(unittest.TestCase):
    def test_collapses(self):
        self.assertEqual(normalize_space("  a   b \n c "), "a b c")

    def test_lowercases(self):
        self.assertEqual(normalize_space("  Hello   World "), "hello world")
