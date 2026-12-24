import unittest

from mathkit.report import bullet_list, title_case_table, slug_table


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


class SlugTableTests(unittest.TestCase):
    def test_slug_table_single(self):
        self.assertEqual(
            slug_table(["Hello World"]),
            "| Title | Slug |\n|---|---|\n| Hello World | hello-world |"
        )

    def test_slug_table_multiple(self):
        self.assertEqual(
            slug_table(["Hello World", "Foo Bar"]),
            "| Title | Slug |\n|---|---|\n| Hello World | hello-world |\n| Foo Bar | foo-bar |"
        )

    def test_slug_table_empty(self):
        self.assertEqual(
            slug_table([]),
            "| Title | Slug |\n|---|---|"
        )

    def test_slug_table_duplicates(self):
        self.assertEqual(
            slug_table(["test", "test", "test"]),
            "| Title | Slug |\n|---|---|\n| test | test |\n| test | test-2 |\n| test | test-3 |"
        )

    def test_slug_table_collision(self):
        self.assertEqual(
            slug_table(["Hello World", "hello-world"]),
            "| Title | Slug |\n|---|---|\n| Hello World | hello-world |\n| hello-world | hello-world-2 |"
        )
