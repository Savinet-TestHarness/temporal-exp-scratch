import unittest

from mathkit.report import bullet_list, title_case_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class TitleCaseTableTests(unittest.TestCase):
    def test_empty(self):
        result = title_case_table([])
        self.assertEqual(result, "| Title |\n|---|")

    def test_single(self):
        result = title_case_table(["hello world"])
        self.assertEqual(result, "| Title |\n|---|\n| Hello World |")

    def test_multiple(self):
        result = title_case_table(["hello world", "foo bar"])
        self.assertEqual(result, "| Title |\n|---|\n| Hello World |\n| Foo Bar |")
