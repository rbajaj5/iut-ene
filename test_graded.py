"""Independent checks of the graded map and its integral Witt lift."""

import unittest
from dataclasses import dataclass
from fractions import Fraction as Q

from kummer import graded_shear, shear_coefficients, witt_shear
from witt import ghosts, star, teich


@dataclass(frozen=True)
class Quadratic:
    """Exact arithmetic a + b sqrt(2) over the integers."""
    a: int
    b: int

    def __mul__(self, y):
        if isinstance(y, int):
            return Quadratic(self.a*y, self.b*y)
        return Quadratic(self.a*y.a + 2*self.b*y.b, self.b*y.a + self.a*y.b)

    __rmul__ = __mul__

    def __add__(self, y):
        return Quadratic(self.a+y.a, self.b+y.b)

    def __sub__(self, y):
        return self + (-1)*y

    def __pow__(self, n):
        if n < 0:
            raise ValueError("negative exponent")
        a = Quadratic(1, 0)
        for _ in range(n):
            a = a*self
        return a

    def bar(self):
        return Quadratic(self.a, -self.b)


class GradedTests(unittest.TestCase):
    def test_unramified_galois_and_units(self):
        w = Quadratic(0, 1)
        z = 29*w
        x = (Quadratic(2, 3), Quadratic(5, -2), Quadratic(3, 1))
        for k in range(10):
            def rho(v):
                return tuple((-1)**(k*(i*i-1))*a.bar() for i, a in enumerate(v, 1))
            self.assertEqual(graded_shear(rho(x), z, w, k),
                             rho(graded_shear(x, z, w, k)))
            if not k:
                self.assertEqual(graded_shear(x, z, w, k), x)
            for a in shear_coefficients(z, w, 3, k):
                self.assertEqual(bool((a.a*a.a - 2*a.b*a.b) % 29), k > 0)
            packet = tuple(x[0]*z**(k*i*i) for i in (1, 2, 3))
            self.assertEqual(graded_shear(packet, z, w, k),
                             tuple(x[0]*z**k*w**(k*(i*i-1)) for i in (1, 2, 3)))

    def test_full_witt_output_and_multiplication(self):
        z, w, n = 15, Q(5, 2), 6  # p=3, t=6
        def packet(u, k):
            x = tuple(teich(u*z**(k*i*i), n) for i in range(1, 4))
            y = witt_shear(x, z, w, k)
            self.assertEqual(witt_shear(y, z, w, k, inverse=True), x)
            self.assertEqual(y, tuple(teich(u*z**k*w**(k*(i*i-1)), n)
                                      for i in range(1, 4)))
            return y
        for k in range(4):
            for l in range(3):
                a, b = packet(2, k), packet(7, l)
                self.assertEqual(tuple(map(star, a, b)), packet(14, k+l))

    def test_higher_ghosts_and_nonlinear_teichmuller(self):
        x = ((1, -1, 3, 4), (1, 3, 1, 5), (1, 1, -2, 3))
        y = witt_shear(x, 6, 2, 1)
        self.assertEqual(witt_shear(y, 6, 2, 1, inverse=True), x)
        for m in (1, 2, 3):
            ghost_x = tuple(ghosts(row)[m-1] for row in x)
            ghost_y = tuple(ghosts(row)[m-1] for row in y)
            self.assertEqual(ghost_y, graded_shear(ghost_x, 6, 2, m))
        # Using [a-b] in the coefficient breaks the second ghost.
        self.assertNotEqual(ghosts(teich(2**3 - 6**3, 2))[1], 2**6 - 6**6)

    def test_fixed_choice_obstruction(self):
        # With fixed subfield valuations 2Z and d=1 the second row
        # would require 3 + 2n = 0. For general h>=3 use gcd(3,8)=1.
        for e0 in range(1, 23):
            for d in range(1, 17):
                self.assertEqual(all(((j*j-1)*d) % e0 == 0 for j in (2, 3)),
                                 d % e0 == 0)
        self.assertEqual((3*1) % 2, 1)

    def test_fixed_matrix_interpolation_threshold(self):
        from itertools import product
        # Even allowing signed integer mixtures, every successful row is a selector.
        a = (2, 2**4, 2**9)
        winners = []
        for s in product(range(-5, 6), repeat=3):
            values = [sum(c*b**k for c, b in zip(s, a)) for k in range(4)]
            if values == [values[1]**k for k in range(4)]:
                winners.append(s)
        self.assertEqual(set(winners), {(1, 0, 0), (0, 1, 0), (0, 0, 1)})
        # Through degree h-1, a spurious node b can still interpolate.
        from math import prod
        b = 1
        c = tuple(prod(Q(b-y, x-y) for y in a if y != x) for x in a)
        v = [sum(u*x**k for u, x in zip(c, a)) for k in range(4)]
        self.assertEqual(v[:3], [1, 1, 1])
        self.assertNotEqual(v[3], 1)

    def test_input_contract(self):
        with self.assertRaises(ValueError):
            graded_shear((), 6, 2, 1)
        with self.assertRaises(ValueError):
            witt_shear(((1,), (1, 0)), 6, 2, 1)
        with self.assertRaises(ValueError):
            witt_shear(((1,),), 6, 2, -1)


if __name__ == "__main__":
    unittest.main()
