"""Exact split-lattice calculations for spectra.md. No p-adic rounding."""

from fractions import Fraction
from math import isqrt


def _prime(p):
    if type(p) is not int or p < 2 or any(p % k == 0 for k in range(2, isqrt(p) + 1)):
        raise ValueError("expected a prime p")


def _square(A):
    rows = tuple(tuple(row) for row in A)
    if not rows or any(len(row) != len(rows) for row in rows):
        raise ValueError("expected a nonempty square matrix")
    if any(type(x) not in (int, Fraction) for row in rows for x in row):
        raise TypeError("matrix entries must be integers or Fractions")
    return rows


def _valuation(p, x):
    """v_p(x) for nonzero rational x."""
    def order(n):
        k = 0
        while n % p == 0:
            k += 1
            n //= p
        return k

    return order(x.numerator) - order(x.denominator)


def _ideal(p, row):
    if not any(row):
        raise ValueError("zero projection has no finite exponent")
    return min(_valuation(p, x) for x in row if x)


def hull_exponents(p, A):
    """Exponents of the coordinate ideals of A Z_p^m in the fixed splitting."""
    _prime(p)
    return tuple(_ideal(p, row) for row in _square(A))


def admissible(a, r):
    """Can a conjugate of diag(p**a_i) have labelled hull exponents r?"""
    a, r = tuple(a), tuple(r)
    return (
        bool(a)
        and len(a) == len(r)
        and all(type(x) is int and x >= 0 for x in a + r)
        and a == tuple(sorted(a))
        and all(a[0] <= x <= y for x, y in zip(sorted(r), a))
    )


def realize(p, a, r):
    """Return an integral conjugate with exponents r, via a shear and permutation."""
    _prime(p)
    a, r = tuple(a), tuple(r)
    if not admissible(a, r):
        raise ValueError("infeasible exponents or unsorted diagonal")
    order = sorted(range(len(r)), key=r.__getitem__)
    A = [[0] * len(a) for _ in a]
    for j, i in enumerate(order):
        A[i][i] = p ** a[j]
        if j:
            # The shear V = I + C has C^2 = C D C = 0.
            A[i][order[0]] = p ** (r[i] - a[0]) * (p ** a[0] - p ** a[j])
    return tuple(map(tuple, A))


def witt_polynomial(A):
    """det(I - T A), ascending coefficients, via Faddeev-LeVerrier."""
    A = _square(A)
    n = len(A)
    B = tuple(tuple(int(i == j) for j in range(n)) for i in range(n))
    coeffs = [Fraction(1)]
    for k in range(1, n + 1):
        cols = tuple(zip(*B))
        AB = [[sum(x * y for x, y in zip(row, col)) for col in cols] for row in A]
        c = -Fraction(sum(AB[i][i] for i in range(n)), k)
        coeffs.append(c)
        for i in range(n):
            AB[i][i] += c
        B = AB
    while len(coeffs) > 1 and not coeffs[-1]:
        coeffs.pop()
    return tuple(coeffs)


def rank_one_probes(A):
    """Return padded polynomials det(I - T e_j pi_i A) = 1 - T A_ij."""
    return tuple(tuple((1, -x) for x in row) for row in _square(A))


def probe_exponents(p, A):
    """Recover the projected ideals from the first ghosts of the labelled probes."""
    _prime(p)
    return tuple(
        _ideal(p, tuple(-linear for _, linear in row)) for row in rank_one_probes(A)
    )
