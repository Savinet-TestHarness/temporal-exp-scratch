import unittest

from mathkit.lists import chunk


class ChunkTests(unittest.TestCase):
    def test_basic_chunking(self):
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_even_division(self):
        self.assertEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_chunk_size_one(self):
        self.assertEqual(chunk([1, 2, 3], 1), [[1], [2], [3]])

    def test_chunk_size_larger_than_list(self):
        self.assertEqual(chunk([1, 2], 5), [[1, 2]])

    def test_empty_list(self):
        self.assertEqual(chunk([], 2), [])

    def test_single_element(self):
        self.assertEqual(chunk([1], 1), [[1]])

    def test_size_zero_raises_error(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], 0)

    def test_negative_size_raises_error(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], -1)
