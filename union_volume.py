"""Exact Haar volumes and bounds for the common-parameter union in union.md."""

from dataclasses import dataclass
from fractions import Fraction
from math import gcd, isqrt


def _vp(x, p):
    v = 0
    while x % p == 0:
        v += 1
        x //= p
    return v


@dataclass(frozen=True)
class UnionModel:
    """Local invariants: q_F=p^a, e(F/Q_p)=base_e, e(K/F)=e, f(K/F)=f.

    The formulas concern a chosen extension with these invariants and the
    split lattice. No construction of the extension or pilot is assumed.
    """

    p: int
    h: int
    k: int = 1
    d: int = 1
    e: int = 1
    f: int = 1
    a: int = 1
    base_e: int = 1

    def __post_init__(self):
        if any(type(n) is not int or n < 1
               for n in (self.p, self.h, self.d, self.e, self.f, self.a, self.base_e)):
            raise ValueError("positive integer field invariants, h and d required")
        if type(self.k) is not int or self.k < 0:
            raise ValueError("degree k must be a nonnegative integer")
        if self.p < 2 or any(self.p % j == 0 for j in range(2, isqrt(self.p) + 1)):
            raise ValueError("p must be prime")
        if self.d % self.e:
            raise ValueError("the common parameter requires e dividing d")

    @property
    def q(self):
        return self.p**self.a

    @property
    def Q(self):
        return self.q**self.f

    @property
    def M(self):
        """Highest F-precision at a unit first coordinate."""
        return self.k * (self.d // self.e) * (self.h**2 - 1)

    @property
    def single(self):
        """Volume of one sheared lattice, with O_K^h of measure 1."""
        total = self.h * (self.h + 1) * (2*self.h + 1) // 6
        return Fraction(1, self.Q**(self.k*self.d*total))

    @property
    def box(self):
        """Volume of the smallest product of coordinate ideals."""
        return Fraction(1, self.Q**(self.k*self.d*self.h))

    @property
    def upper(self):
        """All-field bound by counting the input unit classes at each depth."""
        if self.M == 0:
            return self.single
        b = Fraction(1, self.Q**self.e)
        ratio = b / self.q
        count = (self.q - 1) * self.q**(self.M - 1)
        return self.single * (b**self.M + (1-b)*count*(1-ratio**self.M)/(1-ratio))

    @property
    def lower(self):
        """All-field bound using the last power on deep principal units."""
        if self.M == 0:
            return self.single
        c = 1 + self.base_e // (self.p - 1)
        loss = self.base_e * _vp(self.k*(self.h**2 - 1), self.p)
        count = self.q**max(0, self.M - c - loss)
        return self.single * max(1, Fraction(self.Q - 1, self.Q) * count)

    def count(self, s):
        """Distinct fiber cosets for first coordinate of normalized valuation s."""
        if type(s) is not int or s < 0:
            raise ValueError("s must be a nonnegative integer")
        depth = s // self.e
        if depth >= self.M:
            return 1
        active = []
        for i in range(2, self.h + 1):
            power = self.k*(i*i - 1)
            m = power*(self.d // self.e) - depth
            if m > 0:
                active.append((power, m))
        residue = self.q - 1
        kernel = gcd(residue, *(power for power, _ in active))
        p = self.p
        if active[-1][0] % p:
            principal = self.q**(self.M - depth - 1)
        elif self.base_e < p - 1 or (p == 2 and self.base_e == 1):
            B = max(1, max(m - self.base_e*_vp(power, p) for power, m in active))
            principal = self.q**(B - 1)
            if p == 2 and B >= 2 and not any(power % 2 and m >= 2 for power, m in active):
                # Both congruence classes +1 and -1 are in the kernel.
                principal //= 2
        else:
            raise NotImplementedError(
                "wild last power at this absolute ramification needs more field data "
                "or a separate computation. Use lower and upper bounds."
            )
        return residue // kernel * principal

    def volume(self):
        """Exact union measure when count() applies. Each block spans e shells."""
        b = Fraction(1, self.Q**self.e)
        mean = Fraction(1)
        for j in reversed(range(self.M)):
            mean = (1-b)*self.count(self.e*j) + b*mean
        return self.single * mean
