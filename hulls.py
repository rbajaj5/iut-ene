"""Exact split hulls in square-indexed ghosts of W(Z_p), as in hulls.md."""

from fractions import Fraction
from math import isqrt


def _dimensions(p, h):
    if type(h) is not int or h < 1:
        raise ValueError("positive label count required")
    if type(p) is not int or p < 2 or any(p % n == 0 for n in range(2, isqrt(p) + 1)):
        raise ValueError("prime required")


def _vp(x, p):
    if not x:
        raise ValueError("zero has no finite valuation")
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def _depth(p, j):
    return 2 * _vp(j, p) - 1


def in_ghost_lattice(p, x):
    """Membership for integral representatives ordered by j=1,...,h."""
    _dimensions(p, len(x))
    if any(type(z) is not int for z in x):
        raise ValueError("use integer representatives")
    return all((x[j-1] - x[j//p-1]) % p**_depth(p, j) == 0
               for j in range(p, len(x)+1, p))


def ghost_basis(p, h):
    """Columns for free root values and scaled successive differences."""
    _dimensions(p, h)
    columns = []
    for i in range(1, h+1):
        x = []
        for j in range(1, h+1):
            value = x[j//p-1] if j % p == 0 else 0
            if i == j:
                value += p**_depth(p, j) if j % p == 0 else 1
            x.append(value)
        columns.append(tuple(x))
    return tuple(columns)


def _chain(p, h, j):
    """Return p-free root, depth, and chain length in edges."""
    depth = _vp(j, p)
    root = j // p**depth
    length, end = 0, root
    while end * p <= h:
        length += 1
        end *= p
    return root, depth, length


def ring_orbits(p, h):
    """Orbits on labels under all Z_p-algebra automorphisms of the projection."""
    _dimensions(p, h)
    groups = {}
    for j in range(1, h+1):
        _, k, length = _chain(p, h, j)
        key = length, min(k, max(0, length-1))
        groups.setdefault(key, []).append(j)
    return tuple(tuple(group) for group in groups.values())


def ring_hull(p, h, d):
    """Projected ideal exponents after taking the entire ring automorphism orbit."""
    if type(d) is not int or d < 1:
        raise ValueError("the valuation d must be positive")
    out = [0] * h
    for orbit in ring_orbits(p, h):
        for j in orbit:
            out[j-1] = d * min(orbit)**2
    return tuple(out)


def shear(x, b=1):
    """Add the constant ghost vector b*(x_1 - x_2), subscripts are labels."""
    if len(x) < 2 or type(b) is not int:
        raise ValueError("need at least two labels and an integral b")
    shift = b * (x[0] - x[1])
    return tuple(t + shift for t in x)


def shear_hull(p, h, q, b=1):
    """Compute Box(DL union shear_b(DL)) on actual lattice generators."""
    _dimensions(p, h)
    if type(q) is not int or not q or q % p:
        raise ValueError("q must be a nonzero integer divisible by p")
    diag = [q**(j*j) for j in range(1, h+1)]
    candidates = []
    for col in ghost_basis(p, h):
        x = tuple(s*t for s, t in zip(diag, col))
        candidates.extend((x, shear(x, b)))
    return tuple(min(_vp(c, p) for c in values if c)
                 for values in zip(*candidates))


def joint_index(p, h, last, precision=None):
    """Return (distinct coordinates, log_p index, repeated coordinates).

    For precision=None use the product Z_p on DISTINCT indices. At finite
    precision A use (Z/p^A) there. On unmerged outputs every repetition adds
    A to the finite index exponent, or forces zero measure at infinite precision.
    """
    _dimensions(p, h)
    if type(last) is not int or last < 0:
        raise ValueError("last ghost level must be nonnegative")
    if precision is not None and (type(precision) is not int or precision <= 0):
        raise ValueError("precision must be a positive integer")
    chains = {}
    for j in range(1, h+1):
        u, k, _ = _chain(p, h, j)
        chains.setdefault(u*u, set()).update(range(2*k, 2*k+last+1))
    count = sum(map(len, chains.values()))
    levels = [r+1 for chain in chains.values() for r in sorted(chain)[:-1]]
    cost = sum(levels if precision is None else (min(i, precision) for i in levels))
    return count, cost, h*(last+1)-count


def normalized_degree(exponents):
    """Return minus the mean log-volume divided by log p."""
    return Fraction(sum(exponents), len(exponents))
