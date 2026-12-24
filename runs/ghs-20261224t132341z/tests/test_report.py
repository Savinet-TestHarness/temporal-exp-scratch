import unittest

from mathkit.report import bullet_list, title_case_table, slug_table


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
