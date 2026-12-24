import unittest

from mathkit.lists import chunk, window, dedupe, flatten


class ChunkTests(unittest.TestCase):
    def test_chunk_basic(self):
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_chunk_even_division(self):
        self.assertEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_chunk_size_one(self):
        self.assertEqual(chunk([1, 2, 3], 1), [[1], [2], [3]])

    def test_chunk_size_larger_than_list(self):
        self.assertEqual(chunk([1, 2], 5), [[1, 2]])

    def test_chunk_empty_list(self):
        self.assertEqual(chunk([], 2), [])

    def test_chunk_size_zero(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], 0)

    def test_chunk_size_negative(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], -1)


class WindowTests(unittest.TestCase):
    def test_window_basic(self):
        self.assertEqual(window([1, 2, 3, 4], 3), [(1, 2, 3), (2, 3, 4)])

    def test_window_size_one(self):
        self.assertEqual(window([1, 2, 3], 1), [(1,), (2,), (3,)])

    def test_window_size_equals_length(self):
        self.assertEqual(window([1, 2, 3], 3), [(1, 2, 3)])

    def test_window_size_larger_than_list(self):
        self.assertEqual(window([1, 2], 5), [])

    def test_window_empty_list(self):
        self.assertEqual(window([], 2), [])

    def test_window_size_zero(self):
        with self.assertRaises(ValueError):
            window([1, 2, 3], 0)

    def test_window_size_negative(self):
        with self.assertRaises(ValueError):
            window([1, 2, 3], -1)


class DedupeTests(unittest.TestCase):
    def test_dedupe_basic(self):
        self.assertEqual(dedupe([3, 1, 3, 2, 1]), [3, 1, 2])

    def test_dedupe_no_duplicates(self):
        self.assertEqual(dedupe([1, 2, 3]), [1, 2, 3])

    def test_dedupe_all_duplicates(self):
        self.assertEqual(dedupe([1, 1, 1, 1]), [1])

    def test_dedupe_empty_list(self):
        self.assertEqual(dedupe([]), [])

    def test_dedupe_single_element(self):
        self.assertEqual(dedupe([1]), [1])

    def test_dedupe_maintains_order(self):
        self.assertEqual(dedupe([5, 2, 8, 2, 5, 1]), [5, 2, 8, 1])


class FlattenTests(unittest.TestCase):
    def test_flatten_basic(self):
        self.assertEqual(flatten([[1, 2], [3], []]), [1, 2, 3])

    def test_flatten_empty_list(self):
        self.assertEqual(flatten([]), [])

    def test_flatten_single_list(self):
        self.assertEqual(flatten([[1, 2, 3]]), [1, 2, 3])

    def test_flatten_multiple_lists(self):
        self.assertEqual(flatten([[1, 2], [3, 4], [5, 6]]), [1, 2, 3, 4, 5, 6])

    def test_flatten_all_empty_lists(self):
        self.assertEqual(flatten([[], [], []]), [])

    def test_flatten_mixed_types(self):
        self.assertEqual(flatten([["a", "b"], ["c"], []]), ["a", "b", "c"])
