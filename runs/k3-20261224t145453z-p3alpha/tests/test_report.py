import unittest

from mathkit.report import bullet_list, title_case_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class TitleCaseTableTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(title_case_table([]), "| Title |\n|---|")

    def test_single(self):
        self.assertEqual(title_case_table(["hello world"]), "| Title |\n|---|\n| Hello World |")

    def test_multiple(self):
        result = title_case_table(["hello world", "foo bar"])
        self.assertEqual(result, "| Title |\n|---|\n| Hello World |\n| Foo Bar |")

    def test_already_title_case(self):
        self.assertEqual(title_case_table(["Title Case"]), "| Title |\n|---|\n| Title Case |")

    def test_lowercase(self):
        result = title_case_table(["hello", "world"])
        self.assertEqual(result, "| Title |\n|---|\n| Hello |\n| World |")
