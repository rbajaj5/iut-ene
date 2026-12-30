"""Finite checks only. No numerical check here proves a uniform height bound."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import gcd, prod
import unittest

from top_three import factor_small, measures, ratio_polynomial, verify


def invariants(a, b, c, d, e):
    b2, b4, b6 = a*a+4*b, a*c+2*d, c*c+4*e
    b8 = b2*e-a*c*d+b*c*c-d*d
    return (b2*b2-24*b4, -b2**3+36*b2*b4-216*b6,
            -b2*b2*b8-8*b4**3-27*b6*b6+9*b2*b4*b6)


class TestThree(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = verify()

    def test_coefficients_and_ranks(self):
        for r in self.rows:
            self.assertEqual(invariants(*r[5:10]), tuple(r[:3]))
            self.assertGreater(r[12], 6)
            self.assertLessEqual(r[14], 5)
            self.assertEqual(r[4], r[11]**(r[12]-6))
        self.assertEqual(len({r[3] for r in self.rows}), 39)
        self.assertEqual(Counter(r[11] for r in self.rows), {2:29, 3:9, 5:2, 7:1})
        self.assertEqual(Counter(r[12] % 2 for r in self.rows), {0:31, 1:10})
        self.assertEqual(Counter(len(factor_small(r[2])) for r in self.rows),
                         {2:20, 3:17, 4:4})
        self.assertEqual([r[10] for r in self.rows if abs(r[2]) > r[3]**6], ["15a6"])

    def test_witnesses(self):
        for col, maximum, labels in [(12,19,{"118d1","670d1"}), (14,5,{"66c2","78a1"}),
                                     (16,2,{"66c2","930o1"})]:
            self.assertEqual(max(r[col] for r in self.rows), maximum)
            self.assertEqual({r[10] for r in self.rows if r[col] == maximum}, labels)

    def test_explicit_split_factors(self):
        # Independent multiplication using three actual roots summing to zero.
        for a,b in [(1,4), (3,6), (2,10), (-3,0), (2,25)]:
            x = (a,b,-a-b)
            A, B = F(a*a+a*b+b*b, 3), F(prod(x), 2)
            y = [(x[i-1]-x[i-2])**2 for i in range(3)]
            poly = [F(1)]
            for i,j in permutations(range(3), 2):
                coeff = F(y[i],y[j])
                poly = [u-coeff*v for u,v in zip(poly+[0],[0]+poly)]
            self.assertEqual(tuple(poly), ratio_polynomial(A,B))
        with self.assertRaises(ValueError):
            ratio_polynomial(1,1)

    def test_valuation_at_two_and_odd_primes(self):
        def valuation(n,p):
            if n == 0:
                raise ValueError("infinite valuation")
            v = 0
            while n % p == 0:
                v += 1
                n //= p
            return v
        for row in self.rows:
            for p,m in factor_small(row[2]):
                self.assertEqual(valuation(row[-2],p)-valuation(row[-1],p),
                                 -m-6*(p==2))

    def test_catalogue_witnesses(self):
        cases = [
            # 426734d2, 308334k1, 401730a1
            ((1,0,1,-7736927909862,-535710838925180625352), 426734,
             2**105*7**3*11**2*17*163**3, [105,3,3]),
            ((1,1,1,32752632897935,-5609531834875159921), 308334,
             2**54*3**41*13*59*67**2, [54,41,2]),
            ((1,1,0,-301311713843,-67431530953146003), 401730,
             2**21*3**19*5**19*7**4*1913, [21,19,19]),
        ]
        for model, N, M, top in cases:
            A, B, D = invariants(*model)
            self.assertEqual(D, -M)
            self.assertEqual(gcd(A, D), 1)
            factors = factor_small(D)
            self.assertEqual([m for p,m in factors[:3]], top)
            conductor, Y, _ = measures(factors)
            self.assertEqual(conductor, N)
            self.assertGreater(Y, N)
            self.assertEqual(sum(ratio_polynomial(A,B)), F(-B*B,64*D))

    def test_unbounded_family(self):
        for k in (2,3,4,5,11,20):
            v = 30**k
            a = 1+3*v
            A,B,D = invariants(a,0,v**3,0,0)
            other = 1+9*v+27*v*v
            self.assertEqual(A, a*(a**3-24*v**3))
            self.assertEqual(D, v**9*other)
            self.assertEqual(gcd(A,D), 1)
            self.assertEqual(gcd(30,other), 1)
            self.assertLess(other, 7**(9*k))
            self.assertGreater(30**(9*k-6), 1110*v*v)
            self.assertEqual(sum(ratio_polynomial(A,B)), F(-B*B,64*D))

    def test_combining_prime_factors(self):
        # Check the exact algebra of the local costs, with no implicit constant.
        for exponents in product((1,2,3,4), repeat=5):
            places = list(zip((2,3,5,7,11),exponents))
            N, _, Q = measures(places)
            costs = sorted((Q*(1 if m%2 else p*p) for p,m in places), reverse=True)
            self.assertLessEqual(costs[0]*Q,N*N)
            self.assertLessEqual(costs[1],N)
            self.assertLessEqual(prod(costs[:2]),N*N)
            self.assertLessEqual(prod(costs[:3]),N*N*Q)


if __name__ == "__main__":
    unittest.main()
