import unittest

from mathkit.report import bullet_list, numbered_list


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class NumberedListTests(unittest.TestCase):
    def test_numbered_list(self):
        self.assertEqual(numbered_list(["first", "second", "third"]), "1. first\n2. second\n3. third")

    def test_numbered_list_single_item(self):
        self.assertEqual(numbered_list(["only"]), "1. only")

    def test_numbered_list_empty(self):
        self.assertEqual(numbered_list([]), "")
