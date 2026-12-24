import unittest

from mathkit.report import bullet_list, slug_table, title_case_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class TitleCaseTableTests(unittest.TestCase):
    def test_single_title(self):
        result = title_case_table(["hello world"])
        self.assertEqual(result, "| Title |\n|---|\n| Hello World |")

    def test_multiple_titles(self):
        result = title_case_table(["hello world", "foo bar"])
        self.assertEqual(
            result, "| Title |\n|---|\n| Hello World |\n| Foo Bar |"
        )

    def test_empty_titles(self):
        result = title_case_table([])
        self.assertEqual(result, "| Title |\n|---|")

    def test_title_case_conversion(self):
        result = title_case_table(["python programming"])
        self.assertEqual(result, "| Title |\n|---|\n| Python Programming |")


class SlugTableTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(slug_table([]), "| Title | Slug |\n|---|---|")

    def test_single_title(self):
        result = slug_table(["Hello World"])
        self.assertEqual(result, "| Title | Slug |\n|---|---|\n| Hello World | hello-world |")

    def test_multiple_titles(self):
        result = slug_table(["Hello World", "Goodbye World"])
        self.assertEqual(
            result,
            "| Title | Slug |\n|---|---|\n| Hello World | hello-world |\n| Goodbye World | goodbye-world |",
        )

    def test_duplicate_slugs(self):
        result = slug_table(["Hello", "hello"])
        self.assertEqual(
            result,
            "| Title | Slug |\n|---|---|\n| Hello | hello |\n| hello | hello-2 |",
        )
