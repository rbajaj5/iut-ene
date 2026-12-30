"""Exact finite alphabets. All polynomials have constant 1, lowest term first."""

from fractions import Fraction
from math import isqrt

from witt import add, frobenius, star, teich


def _natural(n, minimum=1):
    if type(n) is not int or n < minimum:
        raise ValueError(f"expected integer >= {minimum}")


def _rational(x):
    if type(x) not in (int, Fraction):
        raise TypeError("use int or Fraction")
    return Fraction(x)


def _polynomial(f):
    f = tuple(map(_rational, f))
    if not f or f[0] != 1:
        raise ValueError("expected polynomial with constant 1")
    i = len(f) - 1
    while i and not f[i]:
        i -= 1
    return f[:i+1]


def _complete(f, d):
    return f + (Fraction(0),) * (d + 1 - len(f))


def _prime(p):
    _natural(p, 2)
    if any(p % x == 0 for x in range(2, isqrt(p)+1)):
        raise ValueError("expected a prime")


def _order(a, p):
    if not a:
        raise ValueError("expected a nonzero scalar")
    e = 0
    while a % p == 0:
        a //= p
        e += 1
    return e


def _v(x, p):
    return _order(x.numerator, p) - _order(x.denominator, p)


def phi(p, unit, z, k, n):
    """Return [unit] star F_n([z**k]) as a degree-one polynomial."""
    _prime(p)
    _natural(k, 0)
    _natural(n)
    unit, z = _rational(unit), _rational(z)
    if _v(unit, p) != 0 or _v(z, p) <= 0:
        raise ValueError("need a unit and a parameter of positive valuation")
    return star(teich(unit, 1), frobenius(teich(z**k, n), n))


def roots(a, n):
    """Encode all nth roots at once as a polynomial over the base field."""
    _natural(n)
    return _polynomial((1,) + (0,)*(n-1) + (-_rational(a),))


def combine(f, g, *, multiply):
    """Full polynomial eñe product (multiply=True) or Witt sum."""
    f, g = _polynomial(f), _polynomial(g)
    i, j = len(f)-1, len(g)-1
    if multiply and (not i or not j):
        return (Fraction(1),)
    d = i*j if multiply else i+j
    op = star if multiply else add
    return _polynomial(op(_complete(f, d), _complete(g, d)))


def slope(p, f):
    """Exact slope of a finite alphabet. None represents positive infinity."""
    _prime(p)
    f = _polynomial(f)
    return min((Fraction(_v(x, p), i) for i, x in enumerate(f) if i and x),
               default=None)
