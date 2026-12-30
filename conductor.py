"""Exact arithmetic for semistable input data. No floating-point logarithms."""

from dataclasses import dataclass
from fractions import Fraction
from math import gcd
from typing import NamedTuple


def _positive(*args):
    if any(type(x) is not int or x < 1 for x in args):
        raise ValueError("positive integers required")


def ideal_norms(places):
    """One (prime ideal norm, discriminant exponent) per bad place.

    Distinct places may have equal norms. The caller supplies the local data.
    """
    N = M = 1
    for norm, exponent in places:
        _positive(norm, exponent)
        if norm < 2:
            raise ValueError("prime ideal norms must exceed one")
        N *= norm
        M *= norm**exponent
    return N, M


def choose_J(n, D, N):
    """Least J >= 1 with 4^n N^(2(J-1)) >= n^n D^2, without using M."""
    _positive(n, D, N)
    target = n**n * D**2
    if 4**n >= target:
        return 1
    if N == 1:
        raise ValueError("the threshold is unreachable with unit conductor")
    lo, hi = 0, 1
    while 4**n * N**(2*hi) < target:
        lo, hi = hi, 2*hi
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if 4**n * N**(2*mid) >= target:
            hi = mid
        else:
            lo = mid
    return hi + 1


@dataclass(frozen=True)
class ConductorData:
    """Degree, absolute field discriminant, two ideal norms and root order."""

    n: int
    D: int
    N: int
    M: int
    r: int

    def __post_init__(self):
        _positive(self.n, self.D, self.N, self.M, self.r)
        if self.M % self.N or (self.N == 1 and self.M != 1):
            raise ValueError("incompatible conductor and minimal discriminant norms")

    @classmethod
    def from_places(cls, n, D, places, r):
        return cls(n, D, *ideal_norms(places), r)

    @property
    def J(self):
        return choose_J(self.n, self.D, self.N)

    @property
    def R(self):
        return self.r * self.J

    @property
    def height_form(self):
        """Pair (base, denominator) for log(base)/denominator."""
        return self.M, self.n * self.r

    @property
    def effective_bound(self):
        """Equation (4) as factored numerator and denominator, without expanding."""
        return ((5, (18*self.n)**2), (self.D, 5), (self.N, 162*self.n)), self.n*self.r

    def within(self, p, q):
        """Check log M <= (p/q) log(D N) on these inputs only."""
        _positive(p, q)
        return self.M**q <= (self.D * self.N)**p

    @property
    def extension_cap(self):
        """Exponential of n times the coarse upper bound for d_L + c_L."""
        return (self.D*self.N)**2 * Fraction(self.R, 2)**self.n


class Tower(NamedTuple):
    g: int
    u: int
    v: int
    alpha: int
    beta: int

    @property
    def different_extra(self):
        """Contribution beyond the base valuation of R."""
        return 1 - Fraction(1, self.u)


def tower(R, s):
    """Bezout data for y=t^u/pi^v and tau=t^alpha pi^beta, with t^R of value s."""
    _positive(R)
    if type(s) is not int:
        raise ValueError("integral valuation required")
    g = gcd(R, s)
    u, v = R // g, s // g
    alpha = pow(v, -1, u) if u != 1 else 0
    beta = (1 - alpha*v) // u
    return Tower(g, u, v, alpha, beta)


if __name__ == "__main__":
    data = ConductorData.from_places(1, 1, [(11, 1)], 14)
    base, denominator = data.height_form
    print("11.a3 over Q with ell = 7")
    print(f"N = {data.N}, M = {data.M}, J = {data.J}, R = {data.R}")
    print(f"Minimum height = log({base})/{denominator}")
    print(f"Coarse upper bound for d_L + c_L = log({data.extension_cap})")
    print(f"At 11, u = {tower(data.R, data.J).u}")
    factors, den = data.effective_bound
    num = " * ".join(f"{b}^{k}" for b, k in factors if b > 1)
    print(f"General height upper bound = ({num}) / {den}")
    print("Sharper rational upper bound = (33 log(11)^2 + 124) / 14")
