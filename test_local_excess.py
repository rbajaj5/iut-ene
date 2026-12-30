"""Exact checks for local_excess.md. No factorization library is required."""

from math import gcd, isqrt, prod
import unittest

from witt import add, frobenius, ghosts, star, teich


CASES = (
    (28, (5, 163), (19, 1259, 34687, 113903)),
    (42, (239,), (41, 10711, 504197, 2050819)),
)


def invariants(u):
    a1, a2, a3, a4, a6 = 1, 0, 0, 0, u
    b2 = a1*a1 + 4*a2
    b4 = 2*a4 + a1*a3
    b6 = a3*a3 + 4*a6
    b8 = b2*a6 - a1*a3*a4 + a2*a3*a3 - a4*a4
    return (b2*b2 - 24*b4, -b2**3 + 36*b2*b4 - 216*b6,
            -b2*b2*b8 - 8*b4**3 - 27*b6*b6 + 9*b2*b4*b6)


class LocalExcessTests(unittest.TestCase):
    def test_singularities(self):
        for p in (2, 3, 5, 7, 11, 13, 17, 19):
            for u in range(1, p+1):
                c4, c6, delta = invariants(u)
                self.assertEqual((c4, c6, delta), (1, -1-864*u, -u*(1+432*u)))
                self.assertEqual(c4**3-c6**2, 1728*delta)
                nodes = [(x, y) for x in range(p) for y in range(p)
                         if (y*y+x*y-x**3-u) % p == (y-3*x*x) % p == (2*y+x) % p == 0]
                self.assertEqual(len(nodes), int(delta % p == 0))
                if u % p == 0:
                    self.assertEqual(nodes, [(0, 0)])
                    self.assertEqual([i for i in range(p) if (i*i+i) % p == 0], [0, p-1])
                elif nodes:
                    self.assertGreater(p, 3)
                    x, y = nodes[0]
                    self.assertEqual((6*x+1) % p, 0)
                    self.assertNotEqual((12*x+1) % p, 0)

    def test_squarefree_examples(self):
        for m, h_factors, B_factors in CASES:
            factors = (2,) + h_factors + B_factors
            self.assertEqual(len(set(factors)), len(factors))
            for prime in factors:
                self.assertGreater(prime, 1)
                self.assertTrue(all(prime % i for i in range(2, isqrt(prime)+1)))
            h = prod(h_factors)
            u = 2**m*h
            self.assertEqual(prod(B_factors), 1 + 432*u)
            N = prod(factors)
            M = abs(invariants(u)[2])
            self.assertEqual(M, N*2**(m-1))
            self.assertLess(M, N**2)
            self.assertEqual((m-6, (-h) % 16), (22 if m == 28 else 36, 1))

    def test_sieve_local_conditions(self):
        for A in (2, 3**7, 2**5*5**3*7):
            for q in (2, 3, 5, 7, 11, 13, 17):
                reject = [h for h in range(q*q)
                          if h % (q*q) == 0 or (1+432*A*h) % (q*q) == 0]
                self.assertEqual(len(reject), 1 if 432*A % q == 0 else 2)
                self.assertTrue(any(gcd(h*(1+432*A*h), q) == 1 for h in range(q)))

    def test_local_witt_precision(self):
        r, L, p = 14, 2, 2
        observations = []
        for m, h_factors, _ in CASES:
            delta = invariants(p**m * prod(h_factors))[2]
            self.assertEqual(delta % p**m, 0)
            normalized = delta // p**m
            # The normalized Tate unit agrees with this proxy mod 2^m.
            self.assertEqual(normalized % p**(L+2), 1)
            self.assertEqual(m % r, 0)
            # Find an actual modular lift at greater precision than required.
            unit = 1
            for d in range(L+2, 12):
                if (unit**r-normalized) % p**(d+1):
                    unit += p**(d-1)
                self.assertEqual((unit**r-normalized) % p**(d+1), 0)
            root = p**(m//r)*unit
            self.assertEqual((root % p**L, unit % p**L), (0, 1))
            self.assertEqual((root**r-delta) % p**(m+12), 0)
            z, v = teich(root, 12), teich(unit, 12)
            packet = frobenius(star(add(z, v), v), 4)
            observations.append(tuple(x % p**L for x in packet + ghosts(packet)))
            power = teich(1, 1)
            for _ in range(r):
                power = star(power, z)
            ghost = int(ghosts(power)[0])
            self.assertEqual(ghost, root**r)
            self.assertEqual(ghost % 2**(m+1), 2**m)
        self.assertEqual(observations[0], observations[1])


if __name__ == "__main__":
    unittest.main()
