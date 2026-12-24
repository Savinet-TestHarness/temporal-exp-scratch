import unittest

from mathkit.report import bullet_list, stats_line


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class StatsLineTests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(stats_line([2, 4, 4, 4, 5, 5, 7, 9]), "n=8 mean=5.00 stdev=2.00")

    def test_single_value(self):
        self.assertEqual(stats_line([5]), "n=1 mean=5.00 stdev=0.00")

    def test_identical_values(self):
        self.assertEqual(stats_line([3, 3, 3]), "n=3 mean=3.00 stdev=0.00")

    def test_two_values(self):
        self.assertEqual(stats_line([1, 3]), "n=2 mean=2.00 stdev=1.00")
