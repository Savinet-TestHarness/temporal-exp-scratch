import unittest

from mathkit.lists import flatten, chunk, deduplicate, compact, first, last


class FlattenTests(unittest.TestCase):
    def test_flatten_simple(self):
        self.assertEqual(flatten([[1, 2], [3, 4]]), [1, 2, 3, 4])

    def test_flatten_mixed_types(self):
        self.assertEqual(flatten([["a"], ["b", "c"]]), ["a", "b", "c"])

    def test_flatten_tuples(self):
        self.assertEqual(flatten([(1, 2), (3, 4)]), [1, 2, 3, 4])

    def test_flatten_empty(self):
        self.assertEqual(flatten([]), [])

    def test_flatten_single_level(self):
        self.assertEqual(flatten([[1], [2], [3]]), [1, 2, 3])


class ChunkTests(unittest.TestCase):
    def test_chunk_even_split(self):
        self.assertEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_chunk_uneven_split(self):
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_chunk_size_one(self):
        self.assertEqual(chunk([1, 2, 3], 1), [[1], [2], [3]])

    def test_chunk_large_size(self):
        self.assertEqual(chunk([1, 2, 3], 10), [[1, 2, 3]])

    def test_chunk_empty(self):
        self.assertEqual(chunk([], 2), [])

    def test_chunk_invalid_size_zero(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], 0)

    def test_chunk_invalid_size_negative(self):
        with self.assertRaises(ValueError):
            chunk([1, 2, 3], -1)


class DeduplicateTests(unittest.TestCase):
    def test_deduplicate_basic(self):
        self.assertEqual(deduplicate([1, 2, 2, 3, 1]), [1, 2, 3])

    def test_deduplicate_preserves_order(self):
        self.assertEqual(deduplicate([3, 1, 2, 1, 3, 2]), [3, 1, 2])

    def test_deduplicate_strings(self):
        self.assertEqual(deduplicate(["a", "b", "a"]), ["a", "b"])

    def test_deduplicate_empty(self):
        self.assertEqual(deduplicate([]), [])

    def test_deduplicate_no_duplicates(self):
        self.assertEqual(deduplicate([1, 2, 3]), [1, 2, 3])


class CompactTests(unittest.TestCase):
    def test_compact_removes_none(self):
        self.assertEqual(compact([1, None, 2, None, 3]), [1, 2, 3])

    def test_compact_removes_empty_string(self):
        self.assertEqual(compact(["a", "", "b"]), ["a", "b"])

    def test_compact_removes_empty_list(self):
        self.assertEqual(compact([[1], [], [2]]), [[1], [2]])

    def test_compact_removes_empty_dict(self):
        self.assertEqual(compact([{"a": 1}, {}, {"b": 2}]), [{"a": 1}, {"b": 2}])

    def test_compact_mixed(self):
        self.assertEqual(compact([1, None, "a", "", 2, []]), [1, "a", 2])

    def test_compact_empty(self):
        self.assertEqual(compact([]), [])

    def test_compact_no_empties(self):
        self.assertEqual(compact([1, "a", 2, "b"]), [1, "a", 2, "b"])


class FirstTests(unittest.TestCase):
    def test_first_basic(self):
        self.assertEqual(first([1, 2, 3]), 1)

    def test_first_single(self):
        self.assertEqual(first([42]), 42)

    def test_first_empty_default_none(self):
        self.assertIsNone(first([]))

    def test_first_empty_custom_default(self):
        self.assertEqual(first([], default=-1), -1)

    def test_first_strings(self):
        self.assertEqual(first(["a", "b", "c"]), "a")


class LastTests(unittest.TestCase):
    def test_last_basic(self):
        self.assertEqual(last([1, 2, 3]), 3)

    def test_last_single(self):
        self.assertEqual(last([42]), 42)

    def test_last_empty_default_none(self):
        self.assertIsNone(last([]))

    def test_last_empty_custom_default(self):
        self.assertEqual(last([], default=-1), -1)

    def test_last_strings(self):
        self.assertEqual(last(["a", "b", "c"]), "c")
