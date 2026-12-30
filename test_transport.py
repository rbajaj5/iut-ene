import unittest
from fractions import Fraction as F

from transport import combine, phi, roots, slope
from witt import frobenius, ghosts, teich


class TransportTests(unittest.TestCase):
    def test_units_and_splittings(self):
        self.assertEqual(ghosts(phi(3, 2, 3, 1, 4)), (162,))
        self.assertEqual(ghosts(frobenius(teich(6, 4), 4)), (1296,))
        for k in range(4):
            for j in range(1, 5):
                n = j*j
                a = phi(3, 2, 3, k, n)
                b = phi(3, F(2, 5**k), 15, k, n)
                self.assertEqual(b[1]/a[1], 5**((n-1)*k))
                self.assertEqual(slope(3, a), slope(3, b))
                self.assertEqual(slope(3, roots(-a[1], n)), k)

    def test_multiplicity(self):
        for n in (1, 2, 3, 4, 6, 9):
            r = combine(roots(2, n), roots(3, n), multiply=True)
            target = (1,)
            for _ in range(n):
                target = combine(target, roots(6, n), multiply=False)
            self.assertEqual(r, target)
            self.assertEqual(ghosts(frobenius(r, n)), tuple(n*n*6**k for k in range(1, n+1)))

    def test_slope_and_cancellation(self):
        self.assertEqual(slope(3, (1, 0, -9)), 1)
        self.assertIsNone(slope(3, (1, 0)))
        self.assertEqual(combine((1,), (1, 1), multiply=True), (1,))
        for p in (2, 3, 5):
            for f in [(1, -p, 0, F(1, p)), (1, 0, p), (1, -p), (1, 2*p, p*p)]:
                for g in [(1, p), (1, 0, -p**3), (1, -p, p*p)]:
                    a, b = slope(p, f), slope(p, g)
                    self.assertEqual(slope(p, combine(f, g, multiply=True)), a+b)
                    self.assertEqual(slope(p, combine(f, g, multiply=False)), min(a, b))

    def test_invalid_inputs(self):
        for args in [(3, 3, 3, 1, 4), (3, 1, 1, 1, 4), (3, 1, 3, 0, 0)]:
            with self.assertRaises(ValueError):
                phi(*args)
        with self.assertRaises(ValueError):
            slope(4, (1, 2))
        with self.assertRaises(TypeError):
            slope(2, (1, 0.5))
