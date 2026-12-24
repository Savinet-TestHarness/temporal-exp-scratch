import unittest

from mathkit.report import bullet_list, title_case_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class TitleCaseTableTests(unittest.TestCase):
    def test_title_case_table(self):
        self.assertEqual(
            title_case_table(["hello world", "foo bar"]),
            "| Title |\n|---|\n| Hello World |\n| Foo Bar |"
        )

    def test_title_case_table_empty(self):
        self.assertEqual(
            title_case_table([]),
            "| Title |\n|---|"
        )

    def test_title_case_table_single(self):
        self.assertEqual(
            title_case_table(["test"],),
            "| Title |\n|---|\n| Test |"
        )
