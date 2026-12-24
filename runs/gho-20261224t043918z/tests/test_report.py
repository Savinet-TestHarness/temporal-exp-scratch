import unittest

from mathkit.report import bullet_list, slug_table, title_case_table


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

    def test_title_case_formatting(self):
        self.assertEqual(
            title_case_table(["hello"]), "| Title |\n|---|\n| Hello |"
        )


class SlugTableTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(slug_table([]), "| Title | Slug |\n|---|---|")

    def test_single_title(self):
        result = slug_table(["Hello World"])
        self.assertEqual(result, "| Title | Slug |\n|---|---|\n| Hello World | hello-world |")

    def test_multiple_titles(self):
        result = slug_table(["Hello", "World"])
        self.assertEqual(result, "| Title | Slug |\n|---|---|\n| Hello | hello |\n| World | world |")

    def test_duplicate_titles(self):
        result = slug_table(["Test", "Test"])
        self.assertEqual(result, "| Title | Slug |\n|---|---|\n| Test | test |\n| Test | test-2 |")
