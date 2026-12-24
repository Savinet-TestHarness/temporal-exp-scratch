import unittest

from mathkit.report import bullet_list, slug_table


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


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
            slug_table(["Foo", "Bar"]),
            "| Title | Slug |\n|---|---|\n| Foo | foo |\n| Bar | bar |",
        )

    def test_duplicate_titles(self):
        self.assertEqual(
            slug_table(["Test", "Test", "Test"]),
            "| Title | Slug |\n|---|---|\n| Test | test |\n| Test | test-2 |\n| Test | test-3 |",
        )
