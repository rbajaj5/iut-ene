"""Independent checks of the collision, counting laws and eñe expansions."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod
import unittest

from excess import (box_counts, box_report, collision, divisor_packet,
                    joint_packet, layers, radical, reduced_models)
from witt import add, from_ghosts, ghosts, star, teich


def direct(a, b, c, d, e):
    """Use the Weierstrass polynomial for Delta, without division by 1728."""
    x, y, z = a*a+4*b, a*c+2*d, c*c+4*e
    w = x*e - a*c*d + b*c*c - d*d
    return (x*x-24*y, -x**3+36*x*y-216*z,
            -x*x*w - 8*y**3 - 27*z*z + 9*x*y*z)


PREFIXES = list(product((0, 1), (-1, 0, 1), (0, 1)))


def valuations(n):
    if n == 0:
        raise ValueError("singular")
    n = abs(n)
    p = 2
    while p*p <= n:
        m = 0
        while n % p == 0:
            n //= p
            m += 1
        if m:
            yield p, m
        p += 1
    if n != 1:
        yield n, 1


class ExcessTests(unittest.TestCase):
    def test_actual_degree_nine_star(self):
        for A, B in product(range(-4, 5), range(-3, 4)):
            self.assertEqual(collision(A, B), F(A**3-B**2, 1728))
        self.assertEqual(collision(16, -152), -11)
        for prefix in PREFIXES:
            for a4, a6 in [(-4, 7), (0, 0), (11, -3), (0, 2**28*815)]:
                A, B, delta = direct(*prefix, a4, a6)
                self.assertEqual(collision(A, B), delta)

    def test_collision_on_every_small_model(self):
        seen = set()
        for A, B, delta in reduced_models(11):
            self.assertEqual(collision(A, B), delta)
            self.assertNotIn((A, B), seen)
            seen.add((A, B))
        self.assertGreater(len(seen), 30)

    def test_residue_counts_including_two_three(self):
        # Count all prefixes jointly. No assumption of independence is used.
        for p, j in [(2, 4), (3, 3), (5, 2), (7, 2), (11, 1)]:
            q = p**j
            accepted = bad = 0
            for prefix in PREFIXES:
                for a4, a6 in product(range(q), repeat=2):
                    A, _, delta = direct(*prefix, a4, a6)
                    if A % p or delta % p:
                        accepted += 1
                        bad += delta % q == 0
            self.assertEqual(F(accepted, 12*q*q), 1-F(1, p*p))
            self.assertEqual(F(bad, accepted), F(1, (p+1)*p**(j-1)))

    def test_joint_residue_law_and_simple_lifts(self):
        for q, factors in [(36, ((2, 2), (3, 2))), (30, ((2, 1), (3, 1), (5, 1)))]:
            bad = good_or_mult = 0
            for prefix in PREFIXES:
                for a4 in range(q):
                    count = 0
                    for a6 in range(q):
                        A, B, delta = direct(*prefix, a4, a6)
                        if gcd(A, delta, q) == 1:
                            good_or_mult += 1
                            if delta % q == 0:
                                self.assertEqual(gcd(B, q), 1)
                                bad += 1
                                count += 1
                    self.assertLessEqual(count, 2**len(factors))
            expected = prod(F(1, (p+1)*p**(j-1)) for p, j in factors)
            self.assertEqual(F(bad, good_or_mult), expected)

    def test_independent_model_enumeration(self):
        # At X=16, |b2| <= 5, |b4| <= 12 and |B| <= 4096.
        # These direct coefficient intervals contain the full invariant box.
        X = 16
        curves = []
        for prefix in PREFIXES:
            for a4, a6 in product(range(-8, 9), range(-10, 11)):
                A, B, delta = direct(*prefix, a4, a6)
                if abs(A) <= X**2 and abs(B) <= X**3 and delta and gcd(A, delta) == 1:
                    curves.append((A, B, delta))
        self.assertCountEqual(curves, list(reduced_models(X)))
        for b in (1, 2, 6):
            expected = Counter()
            mass = Counter()
            for _, _, delta in curves:
                d = 1
                for p, m in valuations(delta):
                    if m > b:
                        d *= p**(m-b)
                        mass[p] += m-b
                expected[d] += 1
            self.assertEqual(box_counts(X, b), (expected, mass))

    def test_curve_15a3(self):
        A, B, delta = direct(1, 1, 1, -110, -880)
        self.assertEqual((A, B), (5281, 720559))
        self.assertEqual(collision(A, B), delta)
        self.assertEqual(delta, -(3**16)*5)
        self.assertEqual(gcd(A, delta), 1)
        self.assertEqual(radical(delta), 15)
        self.assertGreater(abs(delta), 15**7)
        self.assertEqual(3**10, 59049)

    def test_box_table(self):
        for X, n, hits, largest, over in [(24, 5601, 27, 16, 0), (40, 71968, 381, 128, 2)]:
            counts, mass, exceptions = box_report(X)
            self.assertEqual(exceptions, over)
            self.assertEqual((counts.total(), n-counts[1], max(counts)), (n, hits, largest))
            self.assertEqual(prod(d**c for d, c in counts.items()), prod(p**j for p, j in mass.items()))

    def test_divisor_and_weighted_packets(self):
        places = [(2, 8), (3, 7), (5, 1), (7, 6)]
        Y, b = 12, 6
        divisors = [d for d in range(1, Y+1) if Y % d == 0]
        poly = divisor_packet(places, b, len(divisors)+1)
        self.assertEqual(poly[-1], 0)
        self.assertEqual(abs(poly[-2])**2, Y**len(divisors))
        self.assertEqual(ghosts(poly), tuple(sum(d**j for d in divisors)
                                            for j in range(1, len(poly))))
        for s in (1, 2, 3):
            out = teich(1, 3)
            for p, m in places:
                local = teich(1, 3)
                for a in range(1, m-b+1):
                    letter = from_ghosts((1-F(1, p**s))*p**(a*s*k) for k in (1, 2, 3))
                    local = add(local, letter)
                out = star(out, local)
            self.assertEqual(ghosts(out)[0], Y**s)
            # Independently count primitive s-tuples modulo the divisors.
            direct_sum = sum(gcd(d, *xs) == 1 for d in divisors
                             for xs in product(range(d), repeat=s))
            self.assertEqual(ghosts(out)[0], direct_sum)

    def test_composite_congruence_detector(self):
        for _, _, delta in reduced_models(12):
            for b in (1, 2, 6):
                y = prod(p**max(0, m-b) for p, m in valuations(delta))
                support = prod(p for p, _ in valuations(y))
                N = prod(p for p, _ in valuations(delta))
                self.assertEqual(abs(delta) % (N*y*support**(b-1)), 0)
                for d in range(1, 35):
                    q = d*prod(p for p, m in valuations(d))**b
                    self.assertEqual(y % d == 0, delta % q == 0)

    def test_independent_finite_law(self):
        # Direct joint moments by enumerating residues given local acceptance.
        b, cap = 1, 2
        q = (2*3)**(b+cap)
        moments = [0]*4
        for prefix in PREFIXES:
            for a4, a6 in product(range(q), repeat=2):
                A, _, delta = direct(*prefix, a4, a6)
                if gcd(A, delta, q) > 1:
                    continue
                val = prod(p for p in (2, 3) for k in (2, 3) if delta % p**k == 0)
                for j in range(4):
                    moments[j] += val**j
        self.assertEqual(ghosts(joint_packet([2, 3], b, cap, 3)),
                         tuple(F(m, moments[0]) for m in moments[1:]))
        self.assertEqual(layers(2, 6, 1), F(1, 192))

    def test_invalid_inputs(self):
        for b in (0, -1, 1.5, True):
            with self.assertRaises(ValueError):
                box_counts(12, b)


if __name__ == "__main__":
    unittest.main()
