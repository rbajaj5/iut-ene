import unittest
from fractions import Fraction
from math import gcd

from height_bound import certificate, height
from conductor import ConductorData, choose_J, ideal_norms, tower


class ConductorTests(unittest.TestCase):
    def test_curve_over_rationals(self):
        data = ConductorData.from_places(1, 1, [(11, 1)], 14)
        self.assertEqual((data.J, data.R), (1, 14))
        self.assertEqual(data.height_form, (11, 14))
        self.assertEqual(data.extension_cap, 847)
        self.assertTrue(data.within(1, 1))
        self.assertFalse(data.within(99, 100))
        # X^14 + 11 has discriminant of absolute value 14^14 * 11^13.
        # The actual field in fixed_curve.md has a smaller discriminant.
        self.assertLess(7**14 * 11**13 * 11, data.extension_cap**14)

    def test_repeated_norms_and_power_data(self):
        D = 7**28 * 11**26 * 5**14
        places = [(11, 14), (11, 14)]
        data = ConductorData.from_places(28, D, iter(places), 14)
        self.assertEqual((data.N, data.M), (11**2, 11**28))
        self.assertEqual(data.height_form, (11**28, 392))
        self.assertEqual(ideal_norms([(4, 2), (4, 1)]), (16, 64))
        self.assertEqual(tower(data.R, data.J * 14).u, 1)
        # The actual discriminant mass meets the sharper archimedean threshold.
        self.assertGreaterEqual(4**28 * data.M**(2*data.J), 28**28 * D**2 * data.N**2)

    def test_least_threshold(self):
        for n in (1, 2, 5, 20):
            for D in (1, 2, 13, 2**149):
                for N in (2, 7, 10**8):
                    J = choose_J(n, D, N)
                    self.assertGreaterEqual(4**n * N**(2*(J-1)), n**n * D**2)
                    if J > 1:
                        self.assertLess(4**n * N**(2*(J-2)), n**n * D**2)
        self.assertEqual(choose_J(1, 2**1001, 2), 1001)
        self.assertEqual(choose_J(1, 2**1001 + 1, 2), 1002)

    def test_signed_tower(self):
        for R in range(1, 50):
            for s in range(-2*R, 2*R + 1):
                record = tower(R, s)
                g, u, v, a, b = record
                self.assertEqual((g*u, g*v, gcd(u, v)), (R, s, 1))
                self.assertEqual(a*v + b*u, 1)
                if R <= 16:
                    t, pi = Fraction(3, 2), Fraction(5)
                    y, tau = t**u / pi**v, t**a * pi**b
                    self.assertEqual(y**g, t**R / pi**s)
                    self.assertEqual(tau**u, pi * y**a)
                    self.assertEqual(tau**v * y**b, t)
                self.assertEqual(a*Fraction(s, R) + b, Fraction(1, u))
                self.assertEqual(record.different_extra + Fraction(1, u), 1)
                self.assertEqual(record.different_extra, tower(R, s % R).different_extra)

    def test_effective_bound_depends_only_on_inputs(self):
        left = ConductorData.from_places(2, 20, [(7, 1)], 14)
        right = ConductorData.from_places(2, 20, [(7, 43)], 14)
        self.assertEqual(left.effective_bound, right.effective_bound)
        self.assertNotEqual(left.height_form, right.height_form)
        self.assertEqual(left.effective_bound, (((5, 1296), (20, 5), (7, 324)), 28))

    def test_limit_of_norm_check(self):
        # Synthetic positive exponents do not assert existence of curves.
        small = ConductorData.from_places(1, 1, [(11, 6)], 14)
        large = ConductorData.from_places(1, 1, [(11, 7)], 14)
        self.assertTrue(small.within(6, 1))
        self.assertFalse(large.within(6, 1))
        self.assertEqual(small.extension_cap, large.extension_cap)

    def test_nonprincipal_ideal(self):
        # F = Q(s), s^2 = -5. The conjugate roots are 3 and 4 modulo 7.
        self.assertEqual(choose_J(2, 20, 7), 3)
        self.assertEqual([i for i in range(7) if (i*i+5) % 7 == 0], [3, 4])
        self.assertNotIn(7, {a*a+5*b*b for a in range(3) for b in range(2)})
        for a, b, norm in [(3, 1, 14), (2, 3, 49), (-9, 11, 2*7**3)]:
            self.assertEqual(a*a+5*b*b, norm)
            self.assertNotEqual((a+3*b) % 7, 0)
            self.assertEqual((a+4*b) % 7, 0)
        self.assertEqual(Fraction(81+5*11**2, 343**2), Fraction(2, 343))
        self.assertEqual(tower(42, -1).u, 42)
        self.assertEqual(tower(42, 3).u, 14)

    def test_balanced_ratio_both_directions(self):
        # Compare actual first ghosts against the cancelled pair for several z/t.
        for i, j in [(2, 3), (2, 4), (3, 5), (4, 5)]:
            r, s = i*i-1, j*j-1
            g = gcd(r, s)
            a, b = r//g, s//g
            for t in (Fraction(3), Fraction(-5, 2), Fraction(2, 7)):
                for k in (1, 3):
                    x = t**(k*g)
                    P = (1-x**a)**(b-a)*sum(x**l for l in range(a))**a
                    Q = sum(x**l for l in range(b))**a
                    middle = height(1, t)**(k*r*(b-1))
                    for unit in (Fraction(1), Fraction(-11, 13)):
                        z = unit*t
                        c = unit**(k*r)-z**(k*r)
                        d = unit**(k*s)-z**(k*s)
                        info = certificate(r, s, c, d)
                        self.assertEqual(c**b*Q, d**a*P)
                        self.assertEqual(info.ratio_height, height(P, Q))
                        self.assertLessEqual(middle, info.bound)
                        factor = max(2**(b-a)*a**a, b**a)
                        self.assertLessEqual(info.ratio_height, factor*middle)

    def test_bad_inputs(self):
        for places in ([(1, 1)], [(2, 0)], [(2.5, 1)]):
            with self.assertRaises(ValueError):
                ideal_norms(places)
        with self.assertRaises(ValueError):
            choose_J(2, 5, 1)
        with self.assertRaises(ValueError):
            tower(14, 1.5)
        with self.assertRaises(ValueError):
            ConductorData(1, 1, 3, 2, 14)


if __name__ == "__main__":
    unittest.main()
