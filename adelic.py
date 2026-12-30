"""Exact multiplicative volumes for the split rational model in adelic.md."""

from dataclasses import dataclass
from fractions import Fraction
from math import gcd, lcm, prod

from spectra import witt_polynomial
from witt import add, star, teich


def _det(A):
    # witt_polynomial validates the matrix and trims trailing zeros.
    f = witt_polynomial(A)
    if len(f) != len(A) + 1:
        raise ValueError("expected an invertible matrix")
    return (-1) ** len(A) * f[-1]


def primitive_rows(A):
    """Independently clear denominators and remove content in each row."""
    _det(A)
    rows = []
    for row in A:
        d = lcm(*(x.denominator for x in row))
        integral = tuple(int(d*x) for x in row)
        content = gcd(*integral)
        rows.append(tuple(x // content for x in integral))
    return tuple(rows)


def volume_index(A):
    """Product of finite local box indices, without factoring any integer."""
    return int(abs(_det(primitive_rows(A))))


def box_product(A):
    """Product of all finite box measures, with each standard lattice of measure 1."""
    return Fraction(volume_index(A), abs(_det(A)))


def squared_height(A):
    """Product of the squared Euclidean norms of primitive rows."""
    return prod(sum(x*x for x in row) for row in primitive_rows(A))


def ene_volume(A, degree=None):
    """Return F_A in ascending order. Full expansion can have m**m factors.

    For large inputs use degree=2 for the second ghost, or volume_index
    for the exact multiplicative cost without constructing the series.
    """
    det = _det(A)
    if degree is None:
        degree = prod(sum(x != 0 for x in row) for row in A)
    result = teich(1 / det, degree)
    for row in A:
        alphabet = teich(0, degree)
        for value in row:
            if value:
                alphabet = add(alphabet, teich(value, degree))
        result = star(result, alphabet)
    return result


@dataclass(frozen=True)
class WeightBounds:
    minima: tuple[int, ...]
    slope: int
    row_losses: tuple[int, ...]
    max_losses: tuple[int, ...]
    index: int
    lower: Fraction
    upper: int


def fixed_weights(g, weights, q):
    """Exact index and sharp uniform factors for g diag(q**weights)."""
    if type(q) is not int or q < 2:
        raise ValueError("expected an integer q >= 2")
    weights = tuple(weights)
    if len(weights) != len(g) or any(type(x) is not int or x < 0 for x in weights):
        raise ValueError("expected one nonnegative integer weight per column")
    P = primitive_rows(g)
    minima, losses, caps = [], [], []
    for row in P:
        support = [(x, a) for x, a in zip(row, weights) if x]
        b = min(a for _, a in support)
        minima.append(b)
        caps.append(gcd(*(x for x, a in support if a == b)))
        losses.append(gcd(*(x*q**(a-b) for x, a in support)))
    slope = sum(weights) - sum(minima)
    upper = int(abs(_det(P))) * q**slope
    return WeightBounds(
        tuple(minima), slope, tuple(losses), tuple(caps),
        upper // prod(losses), Fraction(upper, prod(caps)), upper,
    )


def _order(p, x):
    value = 0
    while x % p == 0:
        value += 1
        x //= p
    return value


def ghost_estimate(A, p, stride=1):
    """Return beta and its exact ceiling from row power sums (small cases).

    The number of moments can be exponential. For large examples use
    volume_index instead. Rational matrices and rational primes only.
    """
    from math import ceil, isqrt
    if type(p) is not int or p < 2 or any(p % n == 0 for n in range(2, isqrt(p)+1)):
        raise ValueError("expected a prime")
    if type(stride) is not int or stride < 1:
        raise ValueError("expected a positive integer stride")
    det = _det(A)
    m = prod(sum(x != 0 for x in row) for row in A)
    scores = []
    for n in range(stride, stride*m+1, stride):
        g = prod(sum(x**n for x in row) for row in A) / det**n
        if g:
            scores.append(Fraction(_order(p, g.denominator) - _order(p, g.numerator), n))
    beta = max(scores)
    return beta, ceil(beta)
