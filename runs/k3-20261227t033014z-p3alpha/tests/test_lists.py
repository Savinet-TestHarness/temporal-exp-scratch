import unittest

from mathkit.lists import chunk


class ChunkTests(unittest.TestCase):
    def test_basic_chunk(self):
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_even_division(self):
        self.assertEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_single_element_chunks(self):
        self.assertEqual(chunk([1, 2, 3], 1), [[1], [2], [3]])

    def test_chunk_larger_than_list(self):
        self.assertEqual(chunk([1, 2, 3], 5), [[1, 2, 3]])

    def test_empty_list(self):
        self.assertEqual(chunk([], 2), [])

    def test_single_element(self):
        self.assertEqual(chunk([1], 1), [[1]])

    def test_size_zero_raises_error(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], 0)

    def test_size_negative_raises_error(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], -1)
