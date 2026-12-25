import unittest

from mathkit.numbers import mean, clamp, quad, quad_065803, sign3, triple, cube


class MeanTests(unittest.TestCase):
    def test_mean(self):
        self.assertEqual(mean([1, 2, 3]), 2)

    def test_empty(self):
        with self.assertRaises(ValueError):
            mean([])


class ClampTests(unittest.TestCase):
    def test_clamp_in_range(self):
        self.assertEqual(clamp(5, 0, 10), 5)

    def test_clamp_below_range(self):
        self.assertEqual(clamp(-5, 0, 10), 0)

    def test_clamp_above_range(self):
        self.assertEqual(clamp(15, 0, 10), 10)

    def test_clamp_at_boundaries(self):
        self.assertEqual(clamp(0, 0, 10), 0)
        self.assertEqual(clamp(10, 0, 10), 10)

    def test_clamp_invalid_range(self):
        with self.assertRaises(ValueError):
            clamp(5, 10, 0)


class QuadTests(unittest.TestCase):
    def test_quad(self):
        self.assertEqual(quad(5), 20)

    def test_quad_zero(self):
        self.assertEqual(quad(0), 0)

    def test_quad_negative(self):
        self.assertEqual(quad(-3), -12)


class Sign3Tests(unittest.TestCase):
    def test_sign3_negative(self):
        self.assertEqual(sign3(-5), -1)
        self.assertEqual(sign3(-0.5), -1)
        self.assertEqual(sign3(-1), -1)

    def test_sign3_zero(self):
        self.assertEqual(sign3(0), 0)

    def test_sign3_positive(self):
        self.assertEqual(sign3(5), 1)
        self.assertEqual(sign3(0.5), 1)
        self.assertEqual(sign3(1), 1)


class TripleTests(unittest.TestCase):
    def test_triple_positive(self):
        self.assertEqual(triple(2), 6)

    def test_triple_zero(self):
        self.assertEqual(triple(0), 0)

    def test_triple_negative(self):
        self.assertEqual(triple(-3), -9)


class Quad065803Tests(unittest.TestCase):
    def test_quad_065803_positive(self):
        self.assertEqual(quad_065803(5), 20)

    def test_quad_065803_zero(self):
        self.assertEqual(quad_065803(0), 0)

    def test_quad_065803_negative(self):
        self.assertEqual(quad_065803(-3), -12)


class CubeTests(unittest.TestCase):
    def test_cube_positive(self):
        self.assertEqual(cube(2), 8)
        self.assertEqual(cube(3), 27)
        self.assertEqual(cube(5), 125)

    def test_cube_zero(self):
        self.assertEqual(cube(0), 0)

    def test_cube_negative(self):
        self.assertEqual(cube(-2), -8)
        self.assertEqual(cube(-3), -27)
