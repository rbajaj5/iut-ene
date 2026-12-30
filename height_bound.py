"""Multiplicative height checks for the two-entry eñe estimate over Q.

Check logarithmic inequalities by raising positive rational numbers to
integer powers. No numerical logarithms are used.
"""

from dataclasses import dataclass
from fractions import Fraction as F
from math import gcd, lcm

from witt import ghosts, star, teich


def _pos(n):
    if type(n) is not int or n < 1:
        raise ValueError("expected a positive integer")
    return n


def _q(x):
    if type(x) not in (int, F):
        raise TypeError("only exact rational inputs")
    return F(x)


def height(*xs):
    """Multiplicative projective sup height over Q. Include 1 for affine height."""
    xs = tuple(map(_q, xs))
    if not any(xs):
        raise ValueError("zero projective vector")
    m = lcm(*(x.denominator for x in xs))
    u = [abs(int(m*x)) for x in xs]
    return max(u) // gcd(*u)


def difference(x, y, length):
    """Return [x] minus [y] in the additive group of the Witt ring."""
    _pos(length)
    x, y = _q(x), _q(y)
    return (F(1),) + tuple((y-x)*y**j for j in range(length))


def two_ghost_ratio(c):
    """Recover X/Y from the first two ghosts of [X] minus [Y]."""
    if len(c) < 3:
        raise ValueError("two known coefficients are required")
    _, s2 = ghosts(c[:3])
    s1sq = ghosts(star(c[:3], c[:3]))[0]
    if not s1sq or s2 == s1sq:
        raise ValueError("coincident letters or zero denominator")
    return (s2 + s1sq) / (s2 - s1sq)


def _ene_power(x, n):
    """First ghost of the n-fold eñe power of [x]."""
    _pos(n)
    y = teich(1, 1)
    while n:
        if n & 1:
            y = star(y, x)
        n //= 2
        if n:
            x = star(x, x)
    return ghosts(y)[0]


def constant(a, b):
    """Multiplicative constant C(a,b) in the homogeneous height lemma."""
    _pos(a)
    _pos(b)
    if a >= b or gcd(a, b) != 1:
        raise ValueError("need positive coprime a < b")
    # Choose the shorter Bezout relation. Exponents stay nonnegative.
    n = pow(a, -1, b)
    m = (n*a - 1)//b
    length = min(n+m, b-n+a-m)
    return length**b * ((b+1)//2)**(b-a) * b**max(a,b-a)


@dataclass(frozen=True)
class Certificate:
    r: int
    s: int
    a: int
    b: int
    degree: int
    ratio_height: int
    entry_height: int
    factor: int

    @property
    def bound(self):
        """Upper bound for H(1:t^k)^degree, computed just from two entries."""
        return self.factor * self.ratio_height

    @property
    def coarse(self):
        return self.factor * self.entry_height**self.b

    def mean_coefficient(self, h):
        """Coefficient on log H(1:c_i:c_j) in the coarse mean-volume bound."""
        _pos(h)
        return F((h-1)*(2*h+5)*self.b, 6*self.degree)


def certificate(r, s, c, d):
    """Use only weights and unweighted entries, with no z, t or lattice input.

    The caller must prove c=X^r-Y^r and d=X^s-Y^s for a common X,Y.
    An arbitrary pair satisfying the type checks does not certify descent.
    """
    _pos(r)
    _pos(s)
    c, d = _q(c), _q(d)
    if r >= s or not c or not d:
        raise ValueError("need increasing weights and two nonzero entries")
    g = gcd(r, s)
    a, b = r // g, s // g
    left = _ene_power(teich(c, 1), b)
    right = _ene_power(teich(d, 1), a)
    return Certificate(r, s, a, b, r*(b-1), height(left, right),
                       height(1, c, d), constant(a, b))


def last_pair(h, c, d):
    _pos(h)
    if h < 3:
        raise ValueError("two nontrivial labels require h >= 3")
    return certificate((h-1)**2-1, h*h-1, c, d)


def example():
    from adelic import ene_volume, volume_index
    from union_volume import UnionModel

    h, z = 3, 29
    A = ((z, 0, 0), ((1-z**3)*z, z**4, 0), ((1-z**8)*z, 0, z**9))
    check = last_pair(h, 1-z**3, 1-z**8)
    print("h=3, z=t=29, k=1, w=1")
    print("box / one lattice =", volume_index(A), "= 29^11")
    print("first ghost of F_A =", ghosts(ene_volume(A, 1))[0])
    print("H(c2^8 : c3^3) =", check.ratio_height)
    print("H(1:t)^21 =", height(1, z)**check.degree)
    print("two-entry upper bound =", check.bound)
    u = UnionModel(p=z, h=h)
    print("measure of union / measure of box =", u.volume() / u.box)
    print("h  coefficient on joint entry height")
    for h in (3, 4, 5, 6, 8, 12, 30):
        # The multiplier depends only on the weights, so use unit inputs.
        print(h, last_pair(h, 1, 1).mean_coefficient(h))


if __name__ == "__main__":
    example()
