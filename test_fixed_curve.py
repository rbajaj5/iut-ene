"""Exact arithmetic checks of fixed_curve.md using only the standard library."""

from fractions import Fraction as F
from itertools import product
from math import comb
import unittest


def determinant(rows):
    """Eliminate over Q, including row exchanges for zero diagonal pivots."""
    a = [list(map(F, row)) for row in rows]
    value = F(1)
    for j in range(len(a)):
        pivot = next((i for i in range(j, len(a)) if a[i][j]), None)
        if pivot is None:
            return F(0)
        if pivot != j:
            value = -value
            a[j], a[pivot] = a[pivot], a[j]
        value *= a[j][j]
        for i in range(j+1, len(a)):
            factor = a[i][j] / a[j][j]
            if factor:
                a[i] = [x - factor*y for x,y in zip(a[i], a[j])]
    return value


def trace_pair(i, j, k):
    """Trace of alpha^i omega^j epsilon^k, omega=(1+sqrt(-11))/2."""
    # Relative trace in X^7-beta vanishes unless the exponent is a multiple of 7.
    if i % 7:
        return 0
    # Trace over B of (1,omega,omega^2) or beta times those entries.
    traces = (2, 1, -5) if i == 0 else (0, -11, -11)
    return 7*traces[j] * (1 if k is None else (2, 1, 3)[k])


def trace_gram(full):
    basis = list(product(range(7), range(2), range(2) if full else [0]))
    return [[trace_pair(i+x, j+y, k+z if full else None)
             for x,y,z in basis] for i,j,k in basis]


def phi_mul(x, y):
    """Represent a+b epsilon by (a,b), using epsilon^2=epsilon+1."""
    a,b = x
    c,d = y
    return (a*c+b*d, a*d+b*c+b*d)


def valuation_11(a):
    if not a:
        raise ValueError("infinite valuation")
    n = 0
    while a % 11 == 0:
        a //= 11
        n += 1
    return n


class FixedCurveTests(unittest.TestCase):
    def test_curve(self):
        a1,a2,a3,a4,a6 = 0,-1,1,0,0
        b2,b4,b6 = a1*a1+4*a2, a1*a3+2*a4, a3*a3+4*a6
        b8 = (b2*b6-b4*b4)//4
        c4,c6 = b2**2-24*b4, -b2**3+36*b2*b4-216*b6
        delta = -b2**2*b8-8*b4**3-27*b6**2+9*b2*b4*b6
        self.assertEqual((c4,c6,delta), (16,-152,-11))
        self.assertEqual(F(c4**3,delta), F(-4096,11))
        nodes = [(x,y) for x,y in product(range(11), repeat=2)
                 if (y*y+y-x**3+x*x) % 11 == (3*x*x-2*x) % 11 == (2*y+1) % 11 == 0]
        self.assertEqual(nodes, [(8,5)])
        self.assertEqual((3*nodes[0][0]-1) % 11, 1)

    def test_tate_series_and_unit_root(self):
        # Solve (1/j) * (1+744q+196884q²+21493760q³) = q mod 11^5.
        p = 11
        modulus = p**5
        invj = (-p*pow(4096, -1, modulus)) % modulus
        q = 0
        for _ in range(5):
            q = invj*(1 + 744*q + 196884*q*q + 21493760*q**3) % modulus
        self.assertEqual(valuation_11(q), 1)
        target = -q//p
        self.assertEqual(target % p, 3)
        self.assertEqual(pow(4,14,p), 3)
        self.assertNotEqual(14*pow(4,13,p) % p, 0)
        unit = 4
        for i in range(1,4):
            candidates = [unit+d*p**i for d in range(p)
                          if ((unit+d*p**i)**14-target) % p**(i+1) == 0]
            self.assertEqual(len(candidates), 1)
            unit = candidates[0]
        self.assertEqual((-p*unit**14-q) % modulus, 0)

    def test_integral_bases(self):
        self.assertNotIn(-11 % 7, {x*x % 7 for x in range(7)})
        self.assertTrue(all(comb(7,i) % 7 == 0 for i in range(1,7)))
        constant = -(-11)**3-1
        self.assertEqual(constant,1330)
        self.assertEqual(constant % 7,0)
        self.assertNotEqual(constant % 49,0)
        self.assertEqual(abs(determinant(trace_gram(False))), 7**14 * 11**13)
        self.assertEqual(abs(determinant(trace_gram(True))), 7**28 * 11**26 * 5**14)

    def test_split_places_and_volume(self):
        splitting = [a for a in range(11) if (a*a-5) % 11 == 0]
        self.assertEqual(splitting, [4,7])
        self.assertEqual(len(splitting)*14, 28)
        self.assertEqual(11**len(splitting), 121)
        powers = (1,4,9)
        self.assertEqual(F(len(splitting)*(sum(powers)-len(powers)), 28*len(powers)),
                         F(11,42))
        self.assertEqual(F(len(splitting), 28), F(1,14))

    def test_unit_height_exact(self):
        # 11^(1/14) < 3/2 < epsilon, proved by rational inequalities.
        self.assertLess(11, F(3,2)**14)
        self.assertLess(F(3,2)**2-F(3,2)-1, 0)
        # Norm +/-1 for the global unit and preservation of the principal ideal.
        unit = (1,0)
        for m in range(65):
            a,b = unit
            self.assertEqual(a*a+a*b-b*b, (-1)**m)
            inverse = ((-1)**m*(a+b), (-1)**(m+1)*b)
            self.assertEqual(phi_mul(unit,inverse), (1,0))
            for root in range(11):
                if (root**2-root-1) % 11 == 0:
                    self.assertNotEqual((a+b*root) % 11, 0)
            unit = phi_mul(unit,(0,1))
        # exp(28 H(t_m)) = 11 epsilon^(14m) for m>=1, growing strictly.
        conjugate_product = (11,0)
        for m in range(1,20):
            prev = conjugate_product
            for _ in range(14):
                conjugate_product = phi_mul(conjugate_product,(0,1))
            self.assertGreater(conjugate_product[0], prev[0])
            self.assertGreater(conjugate_product[1], prev[1])


if __name__ == "__main__":
    unittest.main()
