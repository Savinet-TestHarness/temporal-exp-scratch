import unittest

from mathkit.report import bullet_list, slug_table, title_case_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class SlugTableTests(unittest.TestCase):
    def test_empty(self):
        result = slug_table([])
        self.assertEqual(result, "| Title | Slug |\n|---|---|")

    def test_single_item(self):
        result = slug_table(["Hello"])
        self.assertEqual(result, "| Title | Slug |\n|---|---|\n| Hello | hello |")

    def test_multiple_items(self):
        result = slug_table(["Hello", "World"])
        expected = "| Title | Slug |\n|---|---|\n| Hello | hello |\n| World | world |"
        self.assertEqual(result, expected)

    def test_titles_with_spaces(self):
        result = slug_table(["Hello World", "Foo Bar"])
        expected = "| Title | Slug |\n|---|---|\n| Hello World | hello-world |\n| Foo Bar | foo-bar |"
        self.assertEqual(result, expected)

    def test_duplicate_titles(self):
        result = slug_table(["Test", "Test", "Test"])
        expected = "| Title | Slug |\n|---|---|\n| Test | test |\n| Test | test-2 |\n| Test | test-3 |"
        self.assertEqual(result, expected)

    def test_titles_needing_slugification(self):
        result = slug_table(["Hello-World!", "hello_world?"])
        expected = "| Title | Slug |\n|---|---|\n| Hello-World! | hello-world |\n| hello_world? | hello-world-2 |"
        self.assertEqual(result, expected)


class TitleCaseTableTests(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(title_case_table([]), "| Title |\n|---|")

    def test_single_title(self):
        self.assertEqual(
            title_case_table(["hello world"]),
            "| Title |\n|---|\n| Hello World |",
        )

    def test_multiple_titles(self):
        self.assertEqual(
            title_case_table(["hello world", "python code", "test case"]),
            "| Title |\n|---|\n| Hello World |\n| Python Code |\n| Test Case |",
        )

    def test_no_trailing_newline(self):
        result = title_case_table(["test"])
        self.assertFalse(result.endswith("\n"))
