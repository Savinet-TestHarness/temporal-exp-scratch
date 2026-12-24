import unittest

from mathkit.report import bullet_list, stats_line, title_case_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class StatsLineTests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(stats_line([2, 4, 4, 4, 5, 5, 7, 9]), "n=8 mean=5.00 stdev=2.00")

    def test_single_value(self):
        self.assertEqual(stats_line([5]), "n=1 mean=5.00 stdev=0.00")

    def test_two_values(self):
        self.assertEqual(stats_line([2, 8]), "n=2 mean=5.00 stdev=3.00")

    def test_identical_values(self):
        self.assertEqual(stats_line([7, 7, 7]), "n=3 mean=7.00 stdev=0.00")


class TitleCaseTableTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(title_case_table([]), "| Title |\n|---|")

    def test_single(self):
        self.assertEqual(title_case_table(["hello world"]), "| Title |\n|---|\n| Hello World |")

    def test_multiple(self):
        self.assertEqual(
            title_case_table(["hello world", "foo bar"]),
            "| Title |\n|---|\n| Hello World |\n| Foo Bar |"
        )

    def test_no_trailing_newline(self):
        result = title_case_table(["test"])
        self.assertFalse(result.endswith("\n"))
