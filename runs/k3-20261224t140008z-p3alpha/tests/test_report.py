import unittest

from mathkit.report import bullet_list, title_case_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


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
