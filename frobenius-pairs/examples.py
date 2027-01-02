"""Small exhaustive counts and exact witnesses. The all-index proofs are in KEY.md."""
from collections import Counter
from itertools import product

from check_math import (first_pole, from_ghosts, indices, primes, read_ghosts,
                        split, valuation)


def counts(p, omitted, n, digits):
    """Enumerate canonical increments, then count actual truncated series and ghosts."""
    ds = indices(n, omitted)
    modulus = p**digits
    observed = {}
    pairs = set()
    for increments in product(range(modulus), repeat=len(ds)):
        params = {1: 1}
        for d, t in zip(ds, increments):
            depth = valuation(d, p)
            parent = params[d//p] if depth else 0
            params[d] = parent + p**depth * t
        g = [0]
        for j in range(1, n+1):
            d, m = split(j, omitted)
            g.append(params[d]**m)
        series = from_ghosts(g)
        coeff = tuple((x.numerator * pow(x.denominator, -1, modulus)) % modulus
                      for x in series[1:])
        ghosts = tuple(x % modulus for x in g[1:])
        assert tuple(x % modulus for x in read_ghosts([1, *coeff])[1:]) == ghosts
        assert coeff not in observed
        observed[coeff] = ghosts
        # Compute the reciprocal reading from ordinary coefficients. Then
        # recover the prefix from the two readings by modular unit division.
        reciprocal = [1]
        for i in range(1, n+1):
            reciprocal.append(-sum(coeff[k-1]*reciprocal[i-k] for k in range(1, i+1)) % modulus)
        second = tuple(i*reciprocal[i] % modulus for i in range(1, n+1))
        assert second[0] == ghosts[0] == 1
        recovered = [1]
        for i in range(1, n):
            recovered.append((ghosts[i] - sum(second[k]*recovered[i-k]
                                               for k in range(1, i+1))) % modulus)
        assert tuple(recovered[1:]) == coeff[:-1]
        pairs.add((ghosts, second))
    fibers = Counter(observed.values())
    exponent = sum(max(0, digits - valuation(d, p)) for d in ds)
    assert len(fibers) == p**exponent and len(observed) == modulus**len(ds)
    assert set(fibers.values()) == {p**(digits*len(ds)-exponent)}
    both_exponent = digits*len(ds) - (min(valuation(n, p), digits) if n in ds else 0)
    assert len(pairs) == p**both_exponent
    return len(fibers), len(pairs), len(observed)


def check_precision():
    cases = [(2, (2, 3), 8, 2), (3, (2, 3), 6, 2), (3, (3,), 9, 3),
             (3, (3, 5), 15, 1), (5, (3, 5), 15, 1), (5, (5,), 25, 2),
             (3, (2,), 8, 2), (3, (), 12, 2)]
    totals = [counts(*args) for args in cases]
    print("PASS  (ghost, both readings, ordinary) tuple counts and uniform fibers", totals)
    ds = indices(72, (2, 3))
    assert Counter(valuation(d, 3) for d in ds) == {0: 6, 1: 5, 2: 4, 3: 2}
    assert sum(4-valuation(d, 3) for d in ds) == 49 and 4*len(ds) == 68
    assert len(indices(64, (2, 3))) == 16 and len(indices(81, (2, 3))) == 18
    assert 4*len(ds)-valuation(72, 3) == 66
    assert indices(73, (2, 3)) == ds
    print("PASS  exponents from the formulas at 72 are 49, 66 and 68")


def powers(n):
    j = valuation(n, 3)
    return 1 if j % 2 == 0 else 10**(n//3)


def sign(n):
    d, m = split(n, (3, 5))
    if valuation(d, 5) != 1:
        return 1
    if d == 5:
        return 3**m
    return (-27)**(n//15)


def infinite(n):
    # S is the set of all odd primes.
    h = sum(valuation(n, q) for q in primes(n) if q > 2)
    return 4**n if h % 2 else 1


def moving(n):
    return 10**(n//3) if valuation(n, 3) == 1 else 1


def rational(n):
    return 10**(n//3) if n % 3 == 0 else 1


def check_examples():
    limit = 108
    odd = primes(limit)[1:]
    examples = [
        (powers, (3,), [9, 81], 3),
        (lambda n: -1 if valuation(n, 2) == 1 else 1, (2, 3), [12, 24], 2),
        (sign, (3, 5), [], 15),
        (rational, (3,), [], 3),
        (moving, (3,), [], 3),
        (infinite, odd, [q*r for q in odd for r in odd if q < r and q*r <= limit], 3),
    ]
    for fn, omitted, extra, witness in examples:
        tests = [q for q in primes(limit) if q not in omitted] + extra
        g = [0] + [fn(n) for n in range(1, limit+1)]
        assert g[1] == 1 and g[witness] != 1
        assert first_pole(from_ghosts(g), 3) is None
        assert all(g[d*n] == g[n]**d for d in tests for n in range(1, limit//d+1))
    assert infinite(9) == 1 and sign(15) == -sign(5)**3 != 0
    assert all(sign(3*n)**2 == sign(n)**6 for n in range(1, limit+1))
    print("PASS  six counterexamples, ghosts 1 to 108 and the squared sign test")


    # Replacing 10 by 4 meets the first edge but fails at the next one.
    bad = [0] + [4**(n//3) if n % 3 == 0 else 1 for n in range(1, 10)]
    assert first_pole(from_ghosts(bad), 3) == 9
    b = from_ghosts([0] + [rational(n) for n in range(1, limit+1)])

    def mul(f, h):
        z = [0]*(limit+1)
        for i, a in enumerate(f):
            for j, v in enumerate(h[:limit+1-i]):
                z[i+j] += a*v
        return z

    assert mul(mul(mul(b, b), b), [1, 0, 0, -1]) == mul([1, -3, 3, -1], [1, 0, 0, -10])
    assert read_ghosts([(-1)**n for n in range(33)])[1:] == [
        (-1)**(n+1) for n in range(1, 33)]
    print("PASS  ordinary cube identity through degree 108 and sign example at 2")

    for digits in range(4, 7):
        for d in (3**digits, 3**(digits+1)):
            left = from_ghosts([0] + [moving(d*n) for n in range(1, 19)])
            right = from_ghosts([0] + [moving(n)**d for n in range(1, 19)])
            for a, b in zip(left, right):
                delta = a-b
                assert delta.denominator % 3 and delta.numerator % 3**digits == 0
    print("PASS  moving tests, ordinary series through degree 18 at L=4,5,6")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    check_precision()
    check_examples()
