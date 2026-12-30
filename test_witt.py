"""Cross-check Euler-factor arithmetic with independently computed ghosts."""

import unittest
from fractions import Fraction
from math import gcd
from random import Random

from witt import (
    add, agreement_moduli, frobenius, from_ghosts, ghosts, joint_orbits,
    prime_free_part, projector, star, teich,
)


def factor(a, i, degree):
    return (1,) + (0,) * (i - 1) + (-a,) + (0,) * (degree - i)


class WittTests(unittest.TestCase):
    def test_sign_and_elementary_factors(self):
        self.assertEqual(ghosts(teich(3, 4)), (3, 9, 27, 81))
        self.assertEqual(ghosts(factor(2, 3, 9)), (0, 0, 6, 0, 0, 12, 0, 0, 24))
        x, y = factor(2, 4, 24), factor(3, 6, 24)
        z = factor(2**3 * 3**2, 12, 24)
        self.assertEqual(star(x, y), add(z, z))
        self.assertEqual(star(teich(2, 8), teich(3, 12)), teich(6, 8))

    def test_two_independent_algorithms(self):
        rng = Random(3112)

        def sample(d):
            return (1,) + tuple(Fraction(rng.randrange(-3, 4), 3) for _ in range(d))

        for d in (0, 1, 7, 12, 18):
            x, y = sample(d), sample(d + 1)
            gx, gy = ghosts(x), ghosts(y)
            self.assertEqual(from_ghosts(gx), x)
            self.assertEqual(ghosts(star(x, y)), tuple(a*b for a, b in zip(gx, gy)))
            self.assertEqual(ghosts(add(x, y)), tuple(a+b for a, b in zip(gx, gy)))
            for n in (1, 2, 3, 4, 6, 7, 19):
                with self.subTest(d=d, n=n):
                    self.assertEqual(ghosts(frobenius(x, n)), gx[n-1::n])
                    self.assertEqual(frobenius(add(x, y), n),
                                     add(frobenius(x, n), frobenius(y, n)))
                    self.assertEqual(frobenius(star(x, y), n),
                                     star(frobenius(x, n), frobenius(y, n)))

    def test_frobenius_is_not_a_witt_power_or_first_ghost_descent(self):
        one = teich(1, 8)
        x, y = add(one, one), teich(2, 8)
        self.assertEqual(ghosts(x)[0], ghosts(y)[0])
        self.assertEqual(ghosts(frobenius(x, 4))[0], 2)
        self.assertEqual(ghosts(frobenius(y, 4))[0], 16)
        self.assertEqual(ghosts(star(x, x))[0], 4)
        self.assertEqual(ghosts(frobenius(x, 2))[0], 2)

    def test_projection_order_matters(self):
        x = teich(3, 36)
        out = star(projector(3, 9), frobenius(x, 4))
        self.assertEqual(ghosts(out), (3**4, 0, 3**12, 0, 0, 0, 0, 0, 3**36))
        self.assertEqual(frobenius(star(projector(3, 36), x), 4), teich(0, 9))
        self.assertEqual(frobenius(star(projector(3, 36, 4), x), 4), out)

    def test_integral_projectors_and_mixed_exponents(self):
        for p, n in ((2, 1), (2, 4), (3, 4), (3, 6), (5, 10), (2, 18)):
            with self.subTest(p=p, n=n):
                d = 4 * n + 1
                u = prime_free_part(p, n)
                e = projector(p, d, u)
                self.assertTrue(all(c.denominator % p for c in e))
                self.assertEqual(star(e, e), e)
                self.assertEqual(frobenius(e, n), projector(p, d // n))
                x = add(teich(2, d), factor(3, 2, d))
                self.assertEqual(frobenius(star(e, x), n),
                                 star(projector(p, d // n), frobenius(x, n)))

    def test_joint_orbit_minimality(self):
        for p in (2, 3, 5):
            for h in range(1, 13):
                orbits = joint_orbits(p, h)
                self.assertEqual(len(orbits), h - h // p)
                self.assertEqual(set(orbits), {prime_free_part(p, j*j)
                                               for j in range(1, h + 1)})
        # For j = 1, 2, 3 at p=3 the two required source orbits are 1 and 4.
        e1, e4 = projector(3, 27), projector(3, 27, 4)
        self.assertEqual(star(e1, e4), teich(0, 27))
        for j in (1, 2, 3):
            n = j*j
            target = projector(3, 27 // n)
            self.assertEqual(star(target, frobenius(add(e1, e4), n)), target)
            without_required = e1 if j == 2 else e4
            self.assertEqual(ghosts(frobenius(without_required, n))[0], 0)

    def test_agreement_ideals(self):
        self.assertEqual(agreement_moduli(1), (0, 0))
        self.assertEqual(agreement_moduli(4), (2, 2))
        self.assertEqual(agreement_moduli(9), (30, 3))
        self.assertEqual(agreement_moduli(6), (2, 1))
        for n in range(2, 32):
            # Fixed divisor of a polynomial of degree n from n+1 consecutive values.
            m = gcd(*(a**n - a for a in range(1, n + 2)))
            extras = [ghosts(factor(1, d, n))[-1] for d in range(2, n + 1)]
            self.assertTrue(all(x.denominator == 1 for x in extras))
            self.assertEqual(agreement_moduli(n), (m, gcd(m, *(x.numerator for x in extras))))

    def test_reject_invalid_inputs(self):
        for p, u in ((1, 1), (4, 1), (3, 6), (3, 0)):
            with self.assertRaises(ValueError):
                projector(p, 8, u)
        with self.assertRaises(ValueError):
            frobenius((1, 2), 0)
        with self.assertRaises(ValueError):
            ghosts((0, 1))
        with self.assertRaises(TypeError):
            teich(1.2, 3)


if __name__ == "__main__":
    unittest.main()
