"""Exact checks of the fixed-splitting model, independent of any IUT inference."""

import unittest
from fractions import Fraction as F
from itertools import product

from spectra import (
    admissible, hull_exponents, probe_exponents, rank_one_probes, realize,
    witt_polynomial,
)


def diagonal(p, a):
    return tuple(tuple(p ** x if i == j else 0 for j in range(len(a)))
                 for i, x in enumerate(a))


def multiply(A, B):
    return tuple(tuple(sum(x * y for x, y in zip(row, col)) for col in zip(*B))
                 for row in A)


class SpectraTests(unittest.TestCase):
    def test_exact_loss_and_all_ghosts(self):
        p, n = 3, 2
        q = p ** n
        D = diagonal(p, (n, 4 * n))
        V = ((1, 0), (F(1, 1 - q**3), 1))
        W = ((1, 0), (-V[1][0], 1))
        A = multiply(multiply(V, D), W)
        self.assertEqual(A, ((q, 0), (q, q**4)))
        self.assertEqual(witt_polynomial(A), (1, -q - q**4, q**5))
        self.assertEqual(witt_polynomial(A), witt_polynomial(D))
        self.assertEqual(hull_exponents(p, A), (n, n))
        self.assertEqual(hull_exponents(p, D), (n, 4 * n))
        # Transporting the target splitting back with V^-1 restores the old hull.
        self.assertEqual(hull_exponents(p, multiply(W, A)), (n, 4 * n))

    def test_all_small_profiles(self):
        for a in [(0,), (0, 0, 2), (1, 2, 4), (0, 1, 2, 3)]:
            D = diagonal(3, a)
            degrees = set()
            for r in product(range(a[-1] + 1), repeat=len(a)):
                if not admissible(a, r):
                    with self.assertRaises(ValueError):
                        realize(3, a, r)
                    continue
                A = realize(3, a, r)
                self.assertEqual(hull_exponents(3, A), r)
                self.assertEqual(probe_exponents(3, A), r)
                self.assertEqual(witt_polynomial(A), witt_polynomial(D))
                degrees.add(sum(a) - sum(r))
            self.assertEqual(degrees, set(range(sum(a) - len(a) * a[0] + 1)))

    def test_independent_enumeration_modulo_four(self):
        # For a=(0,2), the row minima need valuations only up to 2.
        # Every invertible matrix mod 4 lifts to GL_2(Z_2) using these entries.
        observed = set()
        for a, b, c, d in product(range(4), repeat=4):
            det = a*d - b*c
            if det % 2 == 0:
                continue
            V = ((a, b), (c, d))
            W = ((F(d, det), F(-b, det)), (F(-c, det), F(a, det)))
            A = multiply(multiply(V, diagonal(2, (0, 2))), W)
            self.assertEqual(witt_polynomial(A), (1, -5, 4))
            observed.add(hull_exponents(2, A))
        self.assertEqual(observed, {(0, 0), (0, 1), (1, 0), (0, 2), (2, 0)})

    def test_theta_scale_loss_in_split_model(self):
        for ell in (5, 7, 11, 13):
            m = (ell - 1) // 2
            a = tuple(2*j*j for j in range(1, m+1))
            A = realize(2, a, (2,) * m)
            self.assertEqual(witt_polynomial(A), witt_polynomial(diagonal(2, a)))
            loss = sum(a) - sum(hull_exponents(2, A))
            self.assertEqual(F(loss, 2*m), F(ell*(ell+1), 12) - 1)

    def test_probes_and_source_basis_change(self):
        A = ((F(1, 3), 0), (-9, 6))
        B = multiply(A, ((1, 5), (0, 1)))
        for i, row in enumerate(rank_one_probes(A)):
            for j, polynomial in enumerate(row):
                M = tuple(A[i] if k == j else (0, 0) for k in range(2))
                self.assertEqual(witt_polynomial(M), polynomial if A[i][j] else (1,))
        self.assertEqual(probe_exponents(3, A), (-1, 1))
        self.assertEqual(probe_exponents(3, B), (-1, 1))

    def test_tensor_product(self):
        A, B = ((2, 1), (0, 8)), ((4, 16), (0, 2))
        K = tuple(tuple(x*y for x in row for y in row2) for row in A for row2 in B)
        expected = tuple(r+s for r in probe_exponents(2, A) for s in probe_exponents(2, B))
        self.assertEqual(probe_exponents(2, K), expected)

    def test_input_boundaries(self):
        for a, r in [([], []), ([2, 1], [1, 1]), ([0, 1], [1]), ([1], [0])]:
            self.assertFalse(admissible(a, r))
        with self.assertRaises(ValueError):
            hull_exponents(4, [[1]])
        with self.assertRaises(ValueError):
            probe_exponents(2, [[0]])
        with self.assertRaises(TypeError):
            witt_polynomial([[0.5]])


if __name__ == "__main__":
    unittest.main()
