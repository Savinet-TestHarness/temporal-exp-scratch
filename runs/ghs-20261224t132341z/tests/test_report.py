import unittest

from mathkit.report import bullet_list, title_case_table, slug_table, stats_line


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class TitleCaseTableTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(title_case_table([]), "| Title |\n|---|")

    def test_single_title(self):
        self.assertEqual(
            title_case_table(["hello world"]),
            "| Title |\n|---|\n| Hello World |",
        )

    def test_multiple_titles(self):
        self.assertEqual(
            title_case_table(["hello world", "foo bar"]),
            "| Title |\n|---|\n| Hello World |\n| Foo Bar |",
        )

    def test_already_title_case(self):
        self.assertEqual(
            title_case_table(["Already Title Case"]),
            "| Title |\n|---|\n| Already Title Case |",
        )


class SlugTableTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(slug_table([]), "| Title | Slug |\n|---|---|")

    def test_single_title(self):
        self.assertEqual(
            slug_table(["Hello World"]),
            "| Title | Slug |\n|---|---|\n| Hello World | hello-world |",
        )

    def test_multiple_titles(self):
        self.assertEqual(
            slug_table(["Hello World", "Foo Bar"]),
            "| Title | Slug |\n|---|---|\n| Hello World | hello-world |\n| Foo Bar | foo-bar |",
        )

    def test_duplicate_slugs(self):
        self.assertEqual(
            slug_table(["Hello World", "hello-world"]),
            "| Title | Slug |\n|---|---|\n| Hello World | hello-world |\n| hello-world | hello-world-2 |",
        )


class StatsLineTests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(
            stats_line([2, 4, 4, 4, 5, 5, 7, 9]),
            "n=8 mean=5.00 stdev=2.00",
        )

    def test_single_value(self):
        self.assertEqual(
            stats_line([5]),
            "n=1 mean=5.00 stdev=0.00",
        )

    def test_two_values(self):
        self.assertEqual(
            stats_line([2, 8]),
            "n=2 mean=5.00 stdev=3.00",
        )
