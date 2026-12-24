import unittest

from mathkit.lists import chunk, dedupe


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
