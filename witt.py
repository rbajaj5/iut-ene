"""Exact, truncated big Witt calculations in the eñe convention.

A series (1, a_1, ..., a_d) is known modulo T**(d+1). Ghosts start with
g_1 at tuple index 0. The Euler-factor algorithms for star and frobenius
are independent of the logarithmic derivative used by ghosts.
"""

from fractions import Fraction
from math import gcd, isqrt, prod
from typing import Iterable, Iterator, Sequence

Scalar = int | Fraction
Series = tuple[Fraction, ...]
_ONE = Fraction(1)
_ZERO = Fraction(0)


def _integer(n: int, minimum: int = 1) -> None:
    if type(n) is not int or n < minimum:
        raise ValueError(f"expected an integer >= {minimum}")


def _is_prime(p: int) -> bool:
    return p >= 2 and all(p % k for k in range(2, isqrt(p) + 1))


def _prime(p: int) -> None:
    _integer(p, 2)
    if not _is_prime(p):
        raise ValueError("p must be prime")


def _rational(x: Scalar) -> Fraction:
    if isinstance(x, Fraction):
        return x
    if type(x) is not int:
        raise TypeError("use int or Fraction coefficients")
    return Fraction(x)


def _series(f: Sequence[Scalar]) -> Series:
    if not f or f[0] != 1:
        raise ValueError("a Witt series must have constant coefficient 1")
    return tuple(map(_rational, f))


def teich(a: Scalar, degree: int) -> Series:
    """Return [a] = 1 - aT through the requested degree."""
    _integer(degree, 0)
    a = _rational(a)
    return (_ONE, -a) + (_ZERO,) * (degree - 1) if degree else (_ONE,)


def add(f: Sequence[Scalar], g: Sequence[Scalar]) -> Series:
    """Witt sum, i.e. ordinary product to the common known precision."""
    x, y = _series(f), _series(g)
    return tuple(
        sum((x[i] * y[k - i] for i in range(k + 1)), _ZERO)
        for k in range(min(len(x), len(y)))
    )


def ghosts(f: Sequence[Scalar]) -> Series:
    """Return the coefficients of -T f'/f in degrees 1 through deg(f)."""
    a = _series(f)
    out: list[Fraction] = []
    for n in range(1, len(a)):
        out.append(-n * a[n] - sum(g * a[n - i] for i, g in enumerate(out, 1)))
    return tuple(out)


def from_ghosts(values: Iterable[Scalar]) -> Series:
    """Recover the series by solving -T f' = f G over the rationals."""
    g = tuple(map(_rational, values))
    a = [_ONE]
    for n in range(1, len(g) + 1):
        a.append(-sum(g[n - i - 1] * c for i, c in enumerate(a)) / n)
    return tuple(a)


def _factors(f: Series) -> Iterator[tuple[int, Fraction]]:
    """Successively divide out each nontrivial Euler factor 1 - a T**i."""
    rest = list(f)
    for i in range(1, len(rest)):
        a = -rest[i]
        if a:
            yield i, a
            for k in range(i, len(rest)):
                rest[k] += a * rest[k - i]


def _multiply_factor(out: list[Fraction], i: int, a: Fraction, count: int) -> None:
    if i >= len(out):
        return
    for _ in range(count):
        for k in range(len(out) - 1, i - 1, -1):
            out[k] -= a * out[k - i]


def star(f: Sequence[Scalar], g: Sequence[Scalar]) -> Series:
    """Eñe product via the gcd/lcm formula on pairs of Euler factors."""
    x, y = _series(f), _series(g)
    size = min(len(x), len(y))
    out = [_ONE] + [_ZERO] * (size - 1)
    ys = tuple(_factors(y[:size]))
    for i, a in _factors(x[:size]):
        for j, b in ys:
            d = gcd(i, j)
            exponent = i * j // d
            if exponent < size:
                c = a ** (j // d) * b ** (i // d)
                _multiply_factor(out, exponent, c, d)
    return tuple(out)


def frobenius(f: Sequence[Scalar], n: int) -> Series:
    """F_n on Euler factors. Degree d supplies output through floor(d/n)."""
    _integer(n)
    x = _series(f)
    degree = (len(x) - 1) // n
    out = [_ONE] + [_ZERO] * degree
    for i, a in _factors(x[:degree * n + 1]):
        d = gcd(i, n)
        if i // d <= degree:
            _multiply_factor(out, i // d, a ** (n // d), d)
    return tuple(out)


def prime_free_part(p: int, n: int) -> int:
    """Return the largest divisor of n coprime to p."""
    _prime(p)
    _integer(n)
    while n % p == 0:
        n //= p
    return n


def projector(p: int, degree: int, u: int = 1) -> Series:
    """Idempotent with ghost support {u * p**i | i >= 0}, through degree."""
    _integer(degree, 0)
    if prime_free_part(p, u) != u:
        raise ValueError("u must be coprime to p")
    values = [0] * degree
    m = u
    while m <= degree:
        values[m - 1] = 1
        m *= p
    return from_ghosts(values)


def joint_orbits(p: int, h: int) -> tuple[int, ...]:
    """Minimal p-free source labels for the powers j**2 with 1 <= j <= h."""
    _prime(p)
    _integer(h, 0)
    return tuple(b * b for b in range(1, h + 1) if b % p)


def agreement_moduli(n: int) -> tuple[int, int]:
    """Moduli for gh_1 = gh_n on Z[positive integers] and on W(Z).

    An ideal is encoded by its nonnegative generator. 0 means equality in Z,
    and 1 means agreement only in the zero ring.
    """
    _integer(n)
    if n == 1:
        return 0, 0
    divisors = set()
    for d in range(1, isqrt(n - 1) + 1):
        if (n - 1) % d == 0:
            divisors.update((d, (n - 1) // d))
    monoid = prod(d + 1 for d in divisors if _is_prime(d + 1))
    p = next((d for d in range(2, isqrt(n) + 1) if n % d == 0), n)
    full = p if prime_free_part(p, n) == 1 else 1
    return monoid, full
