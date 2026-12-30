"""Independent checks of adelic.md using small exact volumes and polynomials."""

import unittest
from fractions import Fraction as F
from itertools import product
from math import gcd, prod

from adelic import (
    box_product, ene_volume, fixed_weights, ghost_estimate, primitive_rows, squared_height,
    volume_index,
)
from spectra import hull_exponents
from witt import ghosts


def weighted(g, a, q):
    return tuple(tuple(x*q**b for x, b in zip(row, a)) for row in g)


def integral_dilation(poly, scale):
    return all((x*scale**k).denominator == 1 for k, x in enumerate(poly))


class AdelicTests(unittest.TestCase):
    def test_row_alphabets_exact(self):
        A = ((F(-2, 5), F(3, 5)), (F(1, 2), F(7, 4)))
        self.assertEqual(primitive_rows(A), ((-2, 3), (2, 7)))
        self.assertEqual(volume_index(A), 20)
        self.assertEqual(box_product(A), 20)
        f = ene_volume(A)
        letters = [x*y / (-1) for x, y in product(*A)]
        self.assertEqual(ghosts(f), tuple(sum(t**k for t in letters) for k in range(1, 5)))
        self.assertEqual(ene_volume(A, 2), f[:3])
        # Negative row scalings change both the determinant and the alphabet.
        B = tuple(tuple(s*x for x in row) for row, s in zip(A, (-5, F(4, 3))))
        self.assertEqual(ene_volume(B), f)
        self.assertEqual(volume_index(B), 20)
        self.assertEqual(box_product(B), 3)

    def test_least_dilation_and_second_ghost(self):
        for a, b, c, d in product(range(-1, 3), repeat=4):
            if a*d == b*c:
                continue
            A = ((a, b), (c, d))
            M = volume_index(A)
            f = ene_volume(A)
            self.assertEqual(next(k for k in range(1, M+1) if integral_dilation(f, k)), M)
            gh2 = ghosts(ene_volume(A, 2))[1]
            self.assertEqual(gh2*M*M, squared_height(A))
            self.assertGreaterEqual(gh2, 1)

    def test_cancellation_of_first_ghost(self):
        A = ((1, -1), (1, 1))
        f = ene_volume(A)
        self.assertEqual(ghosts(f)[0], 0)
        self.assertEqual(ghosts(f)[1], 1)
        self.assertEqual(volume_index(A), 2)
        self.assertFalse(integral_dilation(f, 1))
        self.assertTrue(integral_dilation(f, 2))

    def test_local_product_for_rational_entries(self):
        A = ((F(2, 3), F(4, 5)), (F(-1, 2), F(3, 8)))
        local = prod(F(p) ** (-sum(hull_exponents(p, A))) for p in (2, 3, 5))
        self.assertEqual(local, box_product(A))
        self.assertEqual(local, 60)

    def test_sharp_constants_and_repeated_weights(self):
        g = ((6, 12, 1), (0, F(-5, 7), F(2, 7)), (0, 0, 1))
        a = (1, 1, 4)
        for q in (2, 3, 5, 7, 30, 120):
            result = fixed_weights(g, a, q)
            self.assertEqual(result.index, volume_index(weighted(g, a, q)))
            self.assertEqual(result.max_losses, (6, 5, 1))
            self.assertEqual(result.slope, 0)
            self.assertLessEqual(result.lower, result.index)
            self.assertLessEqual(result.index, result.upper)
            if gcd(q, 30) == 1:
                self.assertEqual(result.index, result.upper)
            if q % 30 == 0:
                self.assertEqual(result.index, result.lower)

    def test_positive_slope_with_nontrivial_row_loss(self):
        g = ((-6, 1), (2, 3))
        a = (1, 4)
        for q in (2, 3, 5, 6, 9, 24):
            b = fixed_weights(g, a, q)
            self.assertEqual(b.slope, 3)
            self.assertEqual(b.row_losses, (gcd(6, q**3), gcd(2, q**3)))
            self.assertEqual(b.index, volume_index(weighted(g, a, q)))
            self.assertEqual(b.upper, 20*q**3)
            self.assertEqual(b.lower, F(20*q**3, 12))

    def test_fixed_height_one_and_graded_shears(self):
        for q in (2, 6, 35):
            a = (1, 4, 9)
            for k in (1, 3):
                t = q**k
                for u, v in [(1, 1), (1-t**3, 1-t**8)]:
                    g = ((1, 0, 0), (u, 1, 0), (v, 0, 1))
                    A = weighted(g, a, t)
                    self.assertEqual(fixed_weights(g, a, t).index, t**11)
                    self.assertEqual(volume_index(A), t**11)
                    self.assertEqual(box_product(A), F(1, t**3))

    def test_ghost_ceiling_and_stride(self):
        A = ((1, -1), (1, 1))
        self.assertEqual(ghost_estimate(A, 2), (F(1,2), 1))
        for B in (A, ((1,2), (0,4)), ((F(1,3), -1), (F(2,7), F(-5,13))),
                  ((2,0,0), (-14, 16, 0), (-510, 0, 512))):
            for p in (2, 3, 5, 7, 13):
                n, e = volume_index(B), 0
                while n % p == 0:
                    n //= p
                    e += 1
                for stride in (1, 2, 3, 7):
                    beta, answer = ghost_estimate(B, p, stride)
                    self.assertEqual(answer, e)
                    self.assertTrue(0 <= e-beta < F(1, stride))

    def test_ene_power_and_tensor_are_different(self):
        from transport import combine
        from witt import ghosts
        A = ((1, -1), (1, 1))
        f = ene_volume(A)
        ff = combine(f, f, multiply=True)
        self.assertEqual(ghosts(ff)[:4], tuple(x*x for x in ghosts(f)))
        self.assertTrue(integral_dilation(ff, 4))
        self.assertFalse(integral_dilation(ff, 2))
        tensor = tuple(tuple(x*y for x in row for y in other)
                       for row in A for other in A)
        self.assertEqual(volume_index(tensor), 16)

    def test_input_checks(self):
        for A in [((0, 0), (0, 1)), ((1, 1), (1, 1))]:
            with self.assertRaises(ValueError):
                ene_volume(A)
        for a, q in [((1,), 1), ((1,), F(3, 2)), ((-1,), 3), ((2, 3), 3)]:
            with self.assertRaises(ValueError):
                fixed_weights(((1,),), a, q)


if __name__ == "__main__":
    unittest.main()
