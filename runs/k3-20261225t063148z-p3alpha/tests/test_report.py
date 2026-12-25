import unittest

from mathkit.report import bullet_list, header_line


class BulletListTests(unittest.TestCase):
    def test_bullets(self):
        self.assertEqual(bullet_list(["a", "b"]), "- a\n- b")


class HeaderLineTests(unittest.TestCase):
    def test_header_line(self):
        self.assertEqual(header_line('Hello   World'), '# Hello World')
