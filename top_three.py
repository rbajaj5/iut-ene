"""Reconstruct the 41 exceptional models and the eñe ratio polynomials exactly."""
import argparse
from collections import Counter
import csv
from fractions import Fraction as F
from math import gcd, prod
from pathlib import Path

from excess import collision, divisor_packet, primes_through, reduced_models
from witt import star

DATA = Path(__file__).with_name("exceptions41.csv")
FIELDS = ("c4 c6 delta N Y6 a1 a2 a3 a4 a6 cremona p1 m1 p2 m2 p3 m3 "
          "factorization Q R1_num R1_den").split()


def ratio_polynomial(A, B):
    """Return the six off-diagonal factors over Q, multiplied out."""
    C = F(A**3-B**2, 1728) * 432**2
    if not C:
        raise ValueError("singular cubic")
    P = (1, -18*A, 81*A*A, -C) + (0,)*6
    dual = (1, -81*A*A/C, 18*A/C, -1/C) + (0,)*6
    out = list(star(P, dual))
    for _ in range(3):
        for j in range(1, len(out)):
            out[j] += out[j-1]
        if out.pop():
            raise ArithmeticError("inexact diagonal division")
    return tuple(out)


def factor_small(D):
    """Trial division only for nonzero discriminants in the X=96 box."""
    n = abs(D)
    if not n:
        raise ValueError("zero discriminant")
    places, p = [], 2
    while p*p <= n:
        m = 0
        while n % p == 0:
            n //= p
            m += 1
        if m:
            places.append((p, m))
        p += 1
    if n > 1:
        places.append((n, 1))
    return sorted(places, key=lambda t: (-t[1], t[0]))


def coefficients(A, B):
    found = []
    for a1 in (0, 1):
        for a2 in (-1, 0, 1):
            b2 = a1*a1 + 4*a2
            for a3 in (0, 1):
                a4, rem = divmod(b2*b2 - 24*a1*a3 - A, 48)
                if rem:
                    continue
                b4 = 2*a4 + a1*a3
                a6, rem = divmod(-b2**3+36*b2*b4-216*a3*a3-B, 864)
                if not rem:
                    found.append((a1, a2, a3, a4, a6))
    if len(found) != 1:
        raise ValueError("expected one reduced model")
    return found[0]


def measures(places):
    return (prod(p for p, m in places),
            prod(p**max(0, m-6) for p, m in places),
            prod(p for p, m in places if m % 2))


def analyse(A, B, delta, label):
    if not delta or gcd(A, delta) != 1 or collision(A, B) != delta:
        raise ValueError("invalid invariants")
    places = factor_small(delta)
    N, Y, Q = measures(places)
    if Y <= N:
        raise ValueError("not exceptional")
    degree = prod(1 + max(0, m-6) for p, m in places)
    packet = divisor_packet(places, 6, degree+1)
    if packet[-1] or packet[-2]**2 != Y**degree:
        raise ArithmeticError("divisor polynomial")
    R = ratio_polynomial(A, B)
    value = sum(R)
    if R != R[::-1] or value != F(-B*B, 64*delta):
        raise ArithmeticError("ratio identity")
    top = (places + [(0, 0)]*3)[:3]
    factors = "*".join(f"{p}^{m}" for p, m in sorted(places))
    return [A, B, delta, N, Y, *coefficients(A, B), label,
            *(v for pair in top for v in pair), factors, Q, value.numerator, value.denominator]


def verify(path=DATA):
    values = []
    with path.open(encoding="utf-8", newline="") as f:
        rows = csv.reader(f)
        if next(rows) != FIELDS:
            raise ValueError("header")
        # Labels are external metadata. The full catalogue scan checks each one.
        for row in rows:
            A, B, D = map(int, row[:3])
            expected = analyse(A, B, D, row[10])
            if abs(A) > 96**2 or abs(B) > 96**3 or list(map(str, expected)) != row:
                raise ValueError(row)
            values.append(expected)
    order = [(r[3], *r[:2]) for r in values]
    if len(order) != 41 or order != sorted(set(order)) or len({r[10] for r in values}) != 41:
        raise ValueError("missing, duplicate or unordered row")
    return values


def rescan():
    powers = [p**7 for p in primes_through(19)]
    total, positive, hits = 0, 0, []
    for A, B, D in reduced_models(96):
        total += 1
        if any(D % k == 0 for k in powers):
            positive += 1
            N, Y, _ = measures(factor_small(D))
            if Y > N:
                hits.append((N, A, B, D))
    return total, positive, sorted(hits)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rescan", action="store_true")
    rows = verify()
    print(len(rows), "rows at", len({r[3] for r in rows}), "conductors")
    print("Primes in first position", dict(sorted(Counter(r[11] for r in rows).items())))
    for i in range(3):
        j = 12+2*i
        m = max(r[j] for r in rows)
        print(i+1, m, [r[10] for r in rows if r[j] == m])
    if parser.parse_args().rescan:
        total, positive, hits = rescan()
        print(total, positive, len(hits))
        if (total, positive) != (5735935, 31844) or hits != [(r[3], *r[:3]) for r in rows]:
            raise SystemExit("rescan disagrees")
