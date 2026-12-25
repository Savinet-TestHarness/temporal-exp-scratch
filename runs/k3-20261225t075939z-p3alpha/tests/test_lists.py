import unittest

from mathkit.lists import chunk


class ChunkTests(unittest.TestCase):
    def test_chunk_basic(self):
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_chunk_exact_division(self):
        self.assertEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_chunk_size_one(self):
        self.assertEqual(chunk([1, 2, 3], 1), [[1], [2], [3]])

    def test_chunk_size_larger_than_list(self):
        self.assertEqual(chunk([1, 2], 5), [[1, 2]])

    def test_chunk_empty_list(self):
        self.assertEqual(chunk([], 2), [])

    def test_chunk_single_element(self):
        self.assertEqual(chunk([1], 1), [[1]])

    def test_chunk_with_strings(self):
        self.assertEqual(chunk(['a', 'b', 'c', 'd'], 2), [['a', 'b'], ['c', 'd']])

    def test_chunk_size_zero_raises(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], 0)

    def test_chunk_negative_size_raises(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], -1)
