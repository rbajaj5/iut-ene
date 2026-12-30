"""Exact checks for the two-entry and two-ghost height bounds."""

import unittest
from fractions import Fraction as Q
from math import gcd

from adelic import ene_volume, volume_index
from height_bound import certificate, constant, difference, height, last_pair, two_ghost_ratio
from witt import ghosts


class HeightBoundTests(unittest.TestCase):
    def test_two_ghosts(self):
        for x in (Q(-4, 5), Q(3), Q(2, 3)):
            for y in (Q(3, 7), Q(-3), Q(13, 2)):
                c = difference(x, y, 5)
                self.assertEqual(ghosts(c), tuple(x**n-y**n for n in range(1, 6)))
                self.assertEqual(two_ghost_ratio(c), x/y)
                if x != -y:
                    check = certificate(1, 2, x-y, x*x-y*y)
                    self.assertLessEqual(height(x, y), check.bound)
        # For odd X tending to infinity the factor 2 is necessary.
        for x in (3, 101, 1001):
            self.assertEqual(2*height(x-1, x+1), x+1)
        self.assertEqual(constant(1,2), 2)

    def test_integral_and_fractional_letters(self):
        for r, s in ((1, 2), (1, 8), (2, 7), (3, 8), (8, 15),
                     (8, 24), (15, 24), (24, 35)):
            for i in range(-6, 7):
                for j in range(1, 6):
                    if not i:
                        continue
                    x, y = Q(i, 7), Q(j, 3)
                    if abs(x) == abs(y):
                        continue
                    c, d = x**r-y**r, x**s-y**s
                    check = certificate(r, s, c, d)
                    self.assertEqual(check.degree, r*(s//gcd(r,s)-1))
                    self.assertEqual(check.ratio_height, height(c**check.b, d**check.a))
                    self.assertLessEqual(height(x,y)**check.degree, check.bound)
                    self.assertLessEqual(check.bound, check.coarse)
                    alt = certificate(r, s, 11**r*c, 11**s*d)
                    self.assertEqual(alt.bound, check.bound)

    def test_resultant_loss_at_finite_primes(self):
        # Primitive integer X,Y yield primitive input at every prime.
        for b in range(2, 13):
            for a in range(1, b):
                if gcd(a,b) != 1:
                    continue
                for x, y in ((-5, 3), (7, 1), (19, 7), (2, 9), (41, 11), (1, 17)):
                    f = (x**a-y**a)**b // (x-y)**a
                    g = ((x**b-y**b)//(x-y))**a
                    finite = b**max(a,b-a)
                    self.assertEqual(finite % gcd(f, g), 0)
                    self.assertGreaterEqual(max(abs(f),abs(g))*(constant(a,b)//finite),
                                            max(abs(x),abs(y))**(a*(b-1)))

    def test_unbounded_family_and_actual_volume(self):
        for h in (3, 4, 5, 7):
            r = [(i*i-1) for i in range(1,h+1)]
            for n in (1, 2, 5):
                x = 5**n
                c = [1-x**b for b in r]
                A = tuple(tuple((x**(r[i]+1) if i == j else x*c[i] if j == 0 else 0)
                                for j in range(h)) for i in range(h))
                cert = last_pair(h, c[-2], c[-1])
                self.assertEqual(cert.entry_height, x**r[-1]-1)
                self.assertLessEqual(x**cert.degree, cert.bound)
                self.assertEqual(volume_index(A), x**sum(r))
                self.assertEqual(ghosts(ene_volume(A, 1))[0], Q(1, x**sum(r)))
                self.assertEqual(cert.mean_coefficient(h),
                                 Q(sum(r)*cert.b, h*cert.degree))

    def test_limiting_height_sequence(self):
        for p, m, h in ((2, 1, 3), (5, 3, 4), (7, 1, 8)):
            a = p**(m*(h*h-1))
            values = ghosts(difference(1, a, 13))
            for n in range(1, 13):
                x, y = values[n-1:n+1]
                self.assertEqual(height(1, x, y), a**(n+1)-1)
                self.assertEqual(y-x, (1-a)*a**n)
                self.assertEqual(y-a*x, 1-a)
        # One ghost can vanish periodically. The adjacent pair still works.
        values = ghosts(difference(3, -3, 10))
        self.assertEqual(values[1::2], (0,)*5)
        for i in range(9):
            self.assertGreaterEqual(height(1, *values[i:i+2]), 3**(i+1))

    def test_height_validation(self):
        self.assertEqual(height(Q(2,3), Q(-4,5)), 6)
        for f, args in ((height, (0,0)), (height, (1.0,)),
                        (certificate, (1,1,2,3)), (certificate, (3,8,0,2)),
                        (last_pair, (2,1,1)), (constant, (2,4)),
                        (two_ghost_ratio, ((1,0,0),))):
            with self.assertRaises((TypeError,ValueError)):
                f(*args)


if __name__ == "__main__":
    unittest.main()
