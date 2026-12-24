import unittest

from mathkit.lists import chunk, dedupe, flatten, window


class ChunkTests(unittest.TestCase):
    def test_basic_chunk(self):
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_even_division(self):
        self.assertEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_chunk_size_one(self):
        self.assertEqual(chunk([1, 2, 3], 1), [[1], [2], [3]])

    def test_chunk_size_larger_than_list(self):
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


class FlattenTests(unittest.TestCase):
    def test_basic_flatten(self):
        self.assertEqual(flatten([[1, 2], [3], []]), [1, 2, 3])

    def test_empty_list(self):
        self.assertEqual(flatten([]), [])

    def test_single_sublist(self):
        self.assertEqual(flatten([[1, 2, 3]]), [1, 2, 3])

    def test_all_empty_sublists(self):
        self.assertEqual(flatten([[], [], []]), [])

    def test_mixed_types(self):
        self.assertEqual(flatten([['a', 'b'], ['c']]), ['a', 'b', 'c'])

    def test_single_element_sublists(self):
        self.assertEqual(flatten([[1], [2], [3]]), [1, 2, 3])


class DedupeTests(unittest.TestCase):
    def test_basic_dedupe(self):
        self.assertEqual(dedupe([3, 1, 3, 2, 1]), [3, 1, 2])

    def test_no_duplicates(self):
        self.assertEqual(dedupe([1, 2, 3, 4]), [1, 2, 3, 4])

    def test_all_duplicates(self):
        self.assertEqual(dedupe([1, 1, 1, 1]), [1])

    def test_empty_list(self):
        self.assertEqual(dedupe([]), [])

    def test_single_element(self):
        self.assertEqual(dedupe([1]), [1])

    def test_preserves_order(self):
        self.assertEqual(dedupe([5, 1, 3, 1, 5, 2]), [5, 1, 3, 2])

    def test_strings(self):
        self.assertEqual(dedupe(['a', 'b', 'a', 'c']), ['a', 'b', 'c'])


class WindowTests(unittest.TestCase):
    def test_basic_window(self):
        self.assertEqual(window([1, 2, 3, 4], 3), [(1, 2, 3), (2, 3, 4)])

    def test_window_size_one(self):
        self.assertEqual(window([1, 2, 3], 1), [(1,), (2,), (3,)])

    def test_window_size_equal_to_length(self):
        self.assertEqual(window([1, 2, 3], 3), [(1, 2, 3)])

    def test_window_size_larger_than_list(self):
        self.assertEqual(window([1, 2, 3], 10), [])

    def test_empty_list(self):
        self.assertEqual(window([], 1), [])

    def test_single_element(self):
        self.assertEqual(window([1], 1), [(1,)])

    def test_window_size_two(self):
        self.assertEqual(window([1, 2, 3, 4, 5], 2), [(1, 2), (2, 3), (3, 4), (4, 5)])

    def test_invalid_size_zero(self):
        with self.assertRaises(ValueError):
            window([1, 2, 3], 0)

    def test_invalid_size_negative(self):
        with self.assertRaises(ValueError):
            window([1, 2, 3], -1)
