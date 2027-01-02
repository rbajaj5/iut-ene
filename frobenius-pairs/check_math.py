"""Bounded checks for omitted Frobenius primes in W(Z_p).

Run with Python 3 and its standard library. All arithmetic takes place in Q.
A reduced fraction belongs to Z_p exactly when p does not divide its denominator.
Counts concern residues of the parameters, not Witt vectors over a finite ring.
"""

from fractions import Fraction
from itertools import combinations, product


def split(n, omitted):
    """Return d, m with d supported on the omitted primes and m coprime to them."""
    m = n
    for q in omitted:
        while m % q == 0:
            m //= q
    return n // m, m


def indices(limit, omitted):
    return [n for n in range(2, limit + 1) if split(n, omitted)[1] == 1]


def valuation(d, p):
    v = 0
    while d % p == 0:
        d //= p
        v += 1
    return v


def from_ghosts(g):
    """Recover the series f using -T f' = g f. Index zero of g is unused."""
    f = [1]
    for n in range(1, len(g)):
        f.append(Fraction(-sum(g[j] * f[n-j] for j in range(1, n+1)), n))
    return f


def from_euler(g):
    """Independently solve g_n = sum_{d|n} d x_d^(n/d) and form ∏(1-x_d T^d)."""
    x = [0]
    f = [1] + [0] * (len(g) - 1)
    for n in range(1, len(g)):
        known = sum(d * x[d]**(n//d) for d in range(1, n) if n % d == 0)
        x.append(Fraction(g[n] - known, n))
        for j in range(len(g) - 1, n - 1, -1):
            f[j] -= x[n] * f[j-n]
    return x, f


def read_ghosts(f):
    g = [0]
    for n in range(1, len(f)):
        g.append(-n * f[n] - sum(g[j] * f[n-j] for j in range(1, n)))
    return g


def first_pole(a, p):
    return next((n for n, value in enumerate(a) if value.denominator % p == 0), None)


def check_tuple(p, omitted, limit, params):
    """Compare the first broken edge with the first nonintegral coefficient."""
    assert params[1] == 1 and first_pole(params.values(), p) is None
    bad = next((d for d in sorted(params) if d % p == 0 and
                (params[d] - params[d//p]).numerator % p**valuation(d, p)), None)
    g = [0]
    for n in range(1, limit + 1):
        d, m = split(n, omitted)
        g.append(params[d]**m)
    assert all(g[q*n] == g[n]**q for q in primes(limit) if q not in omitted
               for n in range(1, limit//q + 1))
    f = from_ghosts(g)
    x, other = from_euler(g)
    assert f == other, (p, omitted, params)
    assert first_pole(f, p) == first_pole(x, p) == bad, (p, omitted, params)
    return g, bad


def primes(limit):
    return [n for n in range(2, limit + 1) if all(n % d for d in range(2, n))]


def check_count(p, omitted, limit, precision):
    """Use every canonical parameter tuple modulo p^precision.

    For v_p(d) >= precision, congruent representatives on the edge coincide,
    so these choices also satisfy the full congruence on that edge.
    """
    ds = indices(limit, omitted)
    modulus = p**precision
    count = 0
    for values in product(range(modulus), repeat=len(ds)):
        params = {1: 1, **dict(zip(ds, values))}
        _, bad = check_tuple(p, omitted, limit, params)
        count += bad is None
    exponent = sum(max(0, precision - valuation(d, p)) for d in ds)
    assert count == p**exponent, (p, omitted, limit, precision, count)
    return count, modulus**len(ds)


def check_grids(subsets):
    for p in (2, 3, 5):
        counts = [check_count(p, s, 5, 1) for s in subsets]
        valid, total = map(sum, zip(*counts))
        print(f"PASS  p={p}, all 8 subsets of {{2,3,5}}, N=5, mod {p}, "
              f"{valid}/{total} integral tuples")
    for p, s, limit, r in [(2, (2, 3), 8, 2), (3, (2, 3), 6, 2),
                            (3, (3,), 9, 2), (3, (3, 5), 15, 1),
                            (5, (3, 5), 15, 1), (5, (5,), 25, 2)]:
        valid, total = check_count(p, s, limit, r)
        print(f"PASS  p={p}, S={set(s)}, N={limit}, mod {p**r}, "
              f"{valid}/{total} integral tuples")


def check_failures():
    for p in (2, 3, 5):
        # λ_p = 0 gives f_p = 1/p and x_p = -1/p.
        g, bad = check_tuple(p, (p,), p, {1: 1, p: 0})
        assert bad == p
        assert from_ghosts(g)[p] == -from_euler(g)[0][p] == Fraction(1, p)
        # Agreement modulo p alone fails on the second edge.
        _, bad = check_tuple(p, (p,), p*p, {1: 1, p: 1+p, p*p: 1})
        assert bad == p*p
        # A broken edge off the chain through 1.
        q = 3 if p == 2 else 2
        params = dict.fromkeys([1] + indices(p*q, (p, q)), 1)
        params[q] = 0
        _, bad = check_tuple(p, (p, q), p*q, params)
        assert bad == p*q
    print("PASS  first failures at p, p^2 and a mixed index for p=2,3,5")


def check_packets(p, omitted, g):
    """Build C and Y as series. Read their ghosts back before testing products."""
    limit = len(g) - 1
    coeffs, outputs = [], []
    for k in range(7):
        base = from_ghosts([0] + [v**k for v in g[1:]])
        c = [1]  # Divide the series for B^⋆k by 1 - 27^k T.
        for a in base[1:]:
            c.append(a + 27**k * c[-1])
        scaled = [a * 3**(k*n) for n, a in enumerate(c)]
        y = [1] + [scaled[n] - 3**(4*k) * scaled[n-1] for n in range(1, limit+1)]
        assert first_pole(c, p) is None and first_pole(y, p) is None
        ck, yk = read_ghosts(c), read_ghosts(y)
        assert ck[1] == 1 - 27**k
        for n in range(1, limit+1):
            assert ck[n] == g[n]**k - 27**(k*n)
            assert yk[n] == 3**(k*n) * g[n]**k
        coeffs.append(ck)
        outputs.append(yk)
    assert coeffs[0] == [0] * (limit + 1)
    for a in range(7):
        for b in range(7-a):
            assert all(outputs[a][n] * outputs[b][n] == outputs[a+b][n]
                       for n in range(1, limit+1))
    for q in primes(6):
        if q not in omitted:
            for k in range(6//q + 1):
                assert coeffs[k][q::q] == coeffs[q*k][1:limit//q+1]


def check_increments(subsets):
    limit = 30
    cases = 0
    for p, s in product((2, 3, 5), subsets):
        ds = indices(limit, s)
        # Vary one increment at a time, then several at once. Free roots
        # of the p-chains are among the entries with v_p(d) = 0.
        for slot in ds + [None]:
            params = {1: 1}
            for d in ds:
                v = valuation(d, p)
                start = params[d//p] if v else 0
                change = (d % 7 - 3) if slot is None else int(d == slot)
                params[d] = start + p**v * Fraction(change, p+1)
            g, bad = check_tuple(p, s, limit, params)
            assert bad is None
            if slot is None:
                check_packets(p, s, g)
            cases += 1
    print(f"PASS  {cases} rational parameter choices through ghost {limit}")
    print("PASS  24 packet families, a+b <= 6 and required F_q(C_k) with q <= 6, qk <= 6")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so that the checks execute.")
    subsets = [s for r in range(4) for s in combinations((2, 3, 5), r)]
    check_grids(subsets)
    check_failures()
    check_increments(subsets)
