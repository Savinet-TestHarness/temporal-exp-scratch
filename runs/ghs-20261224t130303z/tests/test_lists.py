import unittest

from mathkit.lists import chunk, flatten, window


class ChunkTests(unittest.TestCase):
    def test_basic_chunk(self):
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_even_division(self):
        self.assertEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_size_one(self):
        self.assertEqual(chunk([1, 2, 3], 1), [[1], [2], [3]])

    def test_size_larger_than_list(self):
        self.assertEqual(chunk([1, 2, 3], 10), [[1, 2, 3]])

    def test_empty_list(self):
        self.assertEqual(chunk([], 2), [])

    def test_single_element(self):
        self.assertEqual(chunk([1], 1), [[1]])

    def test_invalid_size_zero(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], 0)

    def test_invalid_size_negative(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], -1)


class WindowTests(unittest.TestCase):
    def test_basic_window(self):
        self.assertEqual(window([1, 2, 3, 4], 3), [(1, 2, 3), (2, 3, 4)])

    def test_window_size_one(self):
        self.assertEqual(window([1, 2, 3], 1), [(1,), (2,), (3,)])

    def test_window_equals_length(self):
        self.assertEqual(window([1, 2, 3], 3), [(1, 2, 3)])

    def test_window_size_larger_than_list(self):
        self.assertEqual(window([1, 2, 3], 10), [])

    def test_window_empty_list(self):
        self.assertEqual(window([], 2), [])

    def test_single_element(self):
        self.assertEqual(window([1], 1), [(1,)])

    def test_single_element_size_larger(self):
        self.assertEqual(window([1], 2), [])

    def test_invalid_size_zero(self):
        with self.assertRaises(ValueError):
            window([1, 2, 3], 0)

    def test_invalid_size_negative(self):
        with self.assertRaises(ValueError):
            window([1, 2, 3], -1)


class FlattenTests(unittest.TestCase):
    def test_basic_flatten(self):
        self.assertEqual(flatten([[1, 2], [3], []]), [1, 2, 3])

    def test_all_empty(self):
        self.assertEqual(flatten([[], [], []]), [])

    def test_single_list(self):
        self.assertEqual(flatten([[1, 2, 3]]), [1, 2, 3])

    def test_empty_input(self):
        self.assertEqual(flatten([]), [])

    def test_multiple_elements(self):
        self.assertEqual(
            flatten([[1, 2], [3, 4], [5, 6]]), [1, 2, 3, 4, 5, 6]
        )

    def test_strings(self):
        self.assertEqual(flatten([["a", "b"], ["c"]]), ["a", "b", "c"])
