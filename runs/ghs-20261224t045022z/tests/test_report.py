import unittest

from mathkit.report import bullet_list, title_case_table, stats_line


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class TitleCaseTableTests(unittest.TestCase):
    def test_title_case_table(self):
        self.assertEqual(
            title_case_table(["hello world", "foo bar"]),
            "| Title |\n|---|\n| Hello World |\n| Foo Bar |"
        )

    def test_title_case_table_empty(self):
        self.assertEqual(
            title_case_table([]),
            "| Title |\n|---|"
        )

    def test_title_case_table_single(self):
        self.assertEqual(
            title_case_table(["test"],),
            "| Title |\n|---|\n| Test |"
        )


class StatsLineTests(unittest.TestCase):
    def test_stats_line_example(self):
        self.assertEqual(
            stats_line([2, 4, 4, 4, 5, 5, 7, 9]),
            "n=8 mean=5.00 stdev=2.00"
        )

    def test_stats_line_single_value(self):
        self.assertEqual(
            stats_line([5]),
            "n=1 mean=5.00 stdev=0.00"
        )

    def test_stats_line_two_values(self):
        self.assertEqual(
            stats_line([2, 4]),
            "n=2 mean=3.00 stdev=1.00"
        )
