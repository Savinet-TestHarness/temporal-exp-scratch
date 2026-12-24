import unittest

from mathkit.report import bullet_list, slug_table, title_case_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class TitleCaseTableTests(unittest.TestCase):
    def test_empty_list(self):
        result = title_case_table([])
        self.assertEqual(result, "| Title |\n|---|")

    def test_single_title(self):
        result = title_case_table(["hello world"])
        self.assertEqual(result, "| Title |\n|---|\n| Hello World |")

    def test_multiple_titles(self):
        result = title_case_table(["hello world", "foo bar"])
        self.assertEqual(result, "| Title |\n|---|\n| Hello World |\n| Foo Bar |")

    def test_mixed_case_titles(self):
        result = title_case_table(["HeLLo WoRLd"])
        self.assertEqual(result, "| Title |\n|---|\n| Hello World |")

    def test_no_trailing_newline(self):
        result = title_case_table(["test"])
        self.assertFalse(result.endswith("\n"))


class SlugTableTests(unittest.TestCase):
    def test_empty_list(self):
        result = slug_table([])
        self.assertEqual(result, "| Title | Slug |\n|---|---|")

    def test_single_title(self):
        result = slug_table(["Hello World"])
        self.assertEqual(result, "| Title | Slug |\n|---|---|\n| Hello World | hello-world |")

    def test_multiple_titles(self):
        result = slug_table(["First", "Second", "Third"])
        expected = "| Title | Slug |\n|---|---|\n| First | first |\n| Second | second |\n| Third | third |"
        self.assertEqual(result, expected)

    def test_duplicate_slugs(self):
        result = slug_table(["Test", "test"])
        expected = "| Title | Slug |\n|---|---|\n| Test | test |\n| test | test-2 |"
        self.assertEqual(result, expected)

    def test_complex_titles(self):
        result = slug_table(["Hello World", "Hello World"])
        expected = "| Title | Slug |\n|---|---|\n| Hello World | hello-world |\n| Hello World | hello-world-2 |"
        self.assertEqual(result, expected)

    def test_special_characters(self):
        result = slug_table(["Café", "naïve"])
        expected = "| Title | Slug |\n|---|---|\n| Café | caf |\n| naïve | na-ve |"
        self.assertEqual(result, expected)
