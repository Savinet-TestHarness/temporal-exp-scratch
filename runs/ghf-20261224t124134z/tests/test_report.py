import unittest

from mathkit.report import bullet_list, title_case_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class TitleCaseTableTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(title_case_table([]), "| Title |\n|---|")

    def test_single(self):
        self.assertEqual(
            title_case_table(["hello"]),
            "| Title |\n|---|\n| Hello |",
        )

    def test_multiple(self):
        self.assertEqual(
            title_case_table(["hello world", "test", "UPPERCASE"]),
            "| Title |\n|---|\n| Hello World |\n| Test |\n| Uppercase |",
        )
