"""Exact checks for the three-label split local model.

Run with python3 -B check_math.py. No project imports or external data.
Examples and bounded sweeps test local claims only. No arithmetic admissibility
or height estimate is inferred. The p=3 packets use a product of Witt rings.
"""

from fractions import Fraction
from itertools import combinations, product
from math import prod


def check_interpolation():
    """Integral, invertible, non-permutation matrix passing tests through degree 2."""
    x, y = (3, 3**4, 3**9), (3+3**8, 3**4, 3**9)
    matrix = tuple(tuple(prod(Fraction(b - t, a - t) for t in x if t != a)
                         for a in x) for b in y)
    (a, b, c), (d, e, f), (g, h, i) = matrix
    det = a*(e*i - f*h) - b*(d*i - f*g) + c*(d*h - e*g)
    assert all(m.denominator % 3 for row in matrix for m in row)
    assert det.numerator % 3 and det.denominator % 3
    assert all(m for m in matrix[0])
    for r, row in enumerate(matrix):
        for j, m in enumerate(row):
            assert (m - int(r == j)).numerator % 3 == 0

    def residual(k):
        return tuple(t**k - sum(s * q**k for s, q in zip(row, x))
                     for t, row in zip(y, matrix))

    assert all(residual(k) == (0, 0, 0) for k in range(3))
    assert residual(3) == tuple(prod(t - q for q in x) for t in y)
    assert residual(3)[0] and residual(3)[1:] == (0, 0)
    # Four equally spaced indices. Division by the starting output
    # reduces the row equations to moments 0..3 on the powered nodes.
    for start, step in product(range(1, 9), repeat=2):
        nodes = tuple(q**step for q in x)
        b = y[0]
        row = tuple(Fraction(b**start, q**start) *
                    prod(Fraction(b**step-u, q**step-u) for u in nodes if u != q**step)
                    for q in x)
        gaps = [b**k-sum(f*q**k for f, q in zip(row, x))
                for k in range(start, start+4*step, step)]
        assert gaps[:3] == [0]*3
        assert gaps[3] == b**start * prod(b**step-u for u in nodes) != 0
    print("PASS 64 progressions with exact degree-three residuals")
    print(f"PASS interpolation to {y}, det = {det}, "
          f"degree 3 residual = {tuple(map(int, residual(3)))}")


def check_degree_support():
    """One GL_3(O) matrix across positive degrees, without a packet product law.

    K = Q_29(sqrt(2)), z = 29 sqrt(2). A nonzero integral entry, divided
    by its maximal power of the fixed uniformizer 29, has a nonzero residue
    satisfying the same commutation equation. Thus empty residue support
    forbids even nonunit entries. The converse uses explicit integral lifts.
    """
    p, powers, degrees = 29, (1, 4, 9), range(1, 9)
    assert 2 not in {a*a % p for a in range(p)}
    residues = set(product(range(p), repeat=2)) - {(0, 0)}

    def commutes(entry, r, s, k, modulus):
        # g_ij * weight_j = weight_i * bar(g_ij) in the basis (1, sqrt(2)).
        a, b = entry
        wi, wj = (-1)**(k*(r-1)), (-1)**(k*(s-1))
        diffs = ((wj-wi)*a, (wj+wi)*b)
        return all((u % modulus if modulus else u) == 0 for u in diffs)

    entries = tuple(product(powers, repeat=2))
    allowed = {(r, s, k): {v for v in residues if commutes(v, r, s, k, p)}
               for r, s in entries for k in degrees}
    hits = total = 0
    for length in range(1, len(degrees)+1):
        for subset in combinations(degrees, length):
            total += 1
            support = {(r, s): set.intersection(*(allowed[r, s, k] for k in subset))
                       for r, s in entries}
            can_cover = all(support[r, 1] for r in powers)
            assert can_cover == (len({k % 2 for k in subset}) == 1)
            hits += can_cover
            # Unit lower triangular lift. In mixed parity the (2,1) entry
            # must vanish, but the shear still attains the restricted minima.
            shear = {(r, s): (int(r == s), 0) for r, s in entries}
            shear[4, 1] = ((0, 1) if subset[0] % 2 else (1, 0)) if can_cover else (0, 0)
            shear[9, 1] = (1, 0)
            for k in subset:
                assert all(commutes(shear[r, s], r, s, k, None) for r, s in entries)
                # All displayed nonzero entries are units, and v_K(z)=1.
                box = tuple(min(k*s for s in powers if shear[r, s] != (0, 0))
                            for r in powers)
                lower = tuple(min(k*s for s in powers if support[r, s]) for r in powers)
                assert box == lower == (k, k if can_cover else 4*k, k)
    assert (hits, total) == (30, 255)
    print(f"PASS unramified support, {hits}/{total} nonempty subsets of "
          "degrees 1..8 cover, exactly those of one parity")


def check_unit_bases():
    """Test independent unit bases in Q_3 versus one common t = 3/w."""
    def unit(x):
        return x.numerator % 3 != 0 and x.denominator % 3 != 0

    def shear(bases, k):
        return tuple(b**k - 3**(k*r) for b, r in zip(bases, (3, 8)))

    def output(bases, k, u):
        first = u*3**k
        return (first,) + tuple(u*3**(s*k) + c*first
                                for s, c in zip((4, 9), shear(bases, k)))

    units = {Fraction(a, b) for a in range(-5, 6) for b in range(1, 6) if a*b % 3}
    pairs = set(product(units, repeat=2)) | {(w**3, w**8) for w in units}
    common = 0
    for b2, b3 in sorted(pairs):
        bases = (b2, b3)
        assert unit(b2) and unit(b3)
        w = b2**3/b3  # 3*3 - 8 = 1
        t = 3/w
        compatible = (b2**8 == b3**3)
        assert unit(w) and unit(t/3)
        assert ((w**3, w**8) == bases) == compatible
        assert (all(b2**(8*k) == b3**(3*k) for k in (2, 3))) == compatible
        if bases == (1, -1):
            assert all(b2**(8*k) == b3**(3*k) for k in (2, 4)) and not compatible
        if bases == (1, 2):
            assert not compatible and w == Fraction(1, 2)
            assert shear(bases, 1) == (-26, -6559)
        common += compatible
        for n in range(9):
            c = shear(bases, n)
            assert (all(map(unit, c)) if n else c == (0, 0))
            if compatible:
                assert c == tuple(3**(n*r) * (t**(-n*r) - 1) for r in (3, 8))
        u, v = Fraction(2), Fraction(-5, 2)
        for k, ell in product(range(5), repeat=2):
            x, y = output(bases, k, u), output(bases, ell, v)
            z = output(bases, k+ell, u*v)
            assert tuple(a*b for a, b in zip(x, y)) == z
            assert z == tuple(u*v*3**(k+ell)*b**(k+ell) for b in (1, b2, b3))
    assert (1, 2) in pairs and 0 < common < len(pairs)
    print(f"PASS independent bases, {len(pairs)} pairs x 25 degree pairs, "
          f"{common} admit a common t, (1, 2) does not")


def check_witt_shift():
    """Use series modulo T^9 and g_n = [T^n](-T f'/f), z=3, w=1, r=3.

    Work in label 2. The first label is unchanged. The eñe product with
    [a] substitutes a*T for T. General products use exact ghost inversion.
    """
    degree = 8

    def bracket(a):
        return (1, -a) + (0,)*(degree-1)

    def multiply(f, g):
        return tuple(sum(f[j]*g[n-j] for j in range(n+1)) for n in range(degree+1))

    def divide(f, g):
        assert g[0] == 1
        q = []
        for n in range(degree+1):
            q.append(f[n] - sum(q[j]*g[n-j] for j in range(n)))
        return tuple(q)

    def ghosts(f):
        return divide(tuple(-j*c for j, c in enumerate(f)), f)[1:]

    def star(f, g):
        gh = tuple(a*b for a, b in zip(ghosts(f), ghosts(g)))
        h = [1]
        for n in range(1, degree+1):
            value, rem = divmod(-sum(h[j]*gh[n-1-j] for j in range(n)), n)
            assert rem == 0
            h.append(value)
        assert ghosts(h) == gh
        return tuple(h)

    def coefficient(k, correct):
        b = 27**k
        return divide(bracket(1), bracket(b)) if correct else bracket(1-b)

    def packet(k, correct):
        c = coefficient(k, correct)
        scaled = tuple(a * 3**(k*j) for j, a in enumerate(c))
        assert scaled == star(c, bracket(3**k))
        return multiply(bracket(3**(4*k)), scaled)

    good, bad = coefficient(1, True), coefficient(1, False)
    assert good[:3] == (1, 26, 702) and bad[:3] == (1, 26, 0)
    assert ghosts(good)[:2] == (-26, -728) and ghosts(bad)[:2] == (-26, 676)
    for k in (1, 2, 3):
        ck = coefficient(k, True)
        assert ghosts(ck) == tuple(1 - 27**(k*n) for n in range(1, degree+1))
        assert ghosts(ck)[1::2] == ghosts(coefficient(2*k, True))[:degree//2]
        assert packet(k, True) == bracket(3**k)
        assert ghosts(packet(k, False))[0] == 3**k
    for ell in (1, 2):
        assert star(packet(1, True), packet(ell, True)) == packet(1+ell, True)
        wrong = star(packet(1, False), packet(ell, False))
        target = packet(1+ell, False)
        assert ghosts(wrong)[0] == ghosts(target)[0]
        assert ghosts(wrong)[1] != ghosts(target)[1]
        if ell == 1:
            assert (ghosts(wrong)[1], ghosts(target)[1]) == (159896025, 85975425)
    print("PASS Witt coefficient g_2 = -728 vs 676, degree 1 + 1 packet g_2 "
          "matches at 81 for the quotient, fails at 159896025 vs 85975425 for [1-27]")


    # Competing coefficients with B the Witt additive inverse of [-1].
    # B ⋆ B = [1]. Odd Frobenius maps do not see the discrepancy.
    B = divide(bracket(0), bracket(-1))
    assert star(B, B) == bracket(1)
    packets, coeffs = [], []
    for k in range(9):
        base = B if k % 2 else bracket(1)
        c = divide(base, bracket(27**k))
        assert ghosts(c)[0] == 1-27**k
        y = multiply(bracket(3**(4*k)), star(c, bracket(3**k)))
        assert y == star(base, bracket(3**k))
        packets.append(y)
        coeffs.append(c)
    for i, j in product(range(5), repeat=2):
        assert star(packets[i], packets[j]) == packets[i+j]
    for p in (3, 5, 7):
        for k in range(1, 1+8//p):
            assert ghosts(coeffs[k])[p-1::p] == ghosts(coeffs[p*k])[:degree//p]
    assert ghosts(coeffs[1])[1] == -730 != ghosts(coeffs[2])[0] == -728
    print("PASS odd-prime alternative through ghost 8, second ghost -730 vs -728")


def check_sparse():
    """Check a sparse family directly on packets and count its missed products."""
    def row(k):
        a = -1 if k % 5 == 0 and k % 2 else 1
        c2, c3 = a - 27**k, 1 - 3**(8*k)
        y = (3**k, 3**(4*k) + c2*3**k, 3**(9*k) + c3*3**k)
        assert y == (3**k, a*3**k, 3**k)
        return y

    def agrees(k, l):
        return tuple(a*b for a, b in zip(row(k), row(l))) == row(k+l)

    for k in range(1, 65):
        assert agrees(k, k) and agrees(k, 2*k)
    failures = [(k, l) for k in range(1, 33) for l in range(1, 33) if not agrees(k, l)]
    assert (2, 3) in failures and (1, 4) in failures
    determined = {0, 1}
    for n in range(2, 257):
        a, b = n//2, (n+1)//2
        assert a in determined and b in determined and a+b == n
        determined.add(n)
    print(f"PASS sparse tests for k=1..64, {len(failures)} failures on the full 32 by 32 grid")


def check_orbit():
    """Use the basis 1, a, b, ab with a²=29, b²=2. Work on Y_k/z^k."""
    def mul(x, y):
        out = [0]*4
        for i, j in product(range(4), repeat=2):
            f = (29 if i & j & 1 else 1)*(2 if i & j & 2 else 1)
            out[i ^ j] += f*x[i]*y[j]
        return tuple(out)

    one, b, z = (1, 0, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)

    def power(x, n):
        a = one
        for _ in range(n):
            a = mul(a, x)
        return a

    def sigma(x):
        a, b, c, d = x
        return a, b, -c, -d

    def tau(x):
        a, b, c, d = x
        return a, -b, -c, d

    def unit(x):
        return bool((x[0]**2 - 2*x[2]**2) % 29)

    def add(x, y, sign=1):
        return tuple(a+sign*t for a, t in zip(x, y))

    def shear(w, k):
        return tuple(add(power(w, r*k), power(z, r*k), -1) for r in (3, 8))

    def packet(w, k):
        return (one,) + tuple(add(power(z, r*k), c) for r, c in zip((3, 8), shear(w, k)))

    for k in range(17):
        c2, c3 = shear(b, k)
        assert (unit(c2) and unit(c3)) if k else (c2 == c3 == (0, 0, 0, 0))
        assert sigma(c2) == tuple((-1)**k*v for v in c2) and sigma(c3) == c3
        assert (tau(c2), tau(c3)) == shear(tau(b), k)
        assert all(map(unit, packet(b, k)))
    for w, m, n in product((b, tau(b)), range(9), range(9)):
        assert tuple(map(mul, packet(w, m), packet(w, n))) == packet(w, m+n)
    mixed = tuple(map(mul, packet(b, 1), packet(tau(b), 1)))
    assert mixed not in (packet(b, 2), packet(tau(b), 2))
    print("PASS orbit through degree 16, both product laws on 0..8, mixed failure at (1,1)")


def check_period():
    """Cyclic coefficients in Z[i], exact differences for 64 positive degrees."""
    for k, r in product(range(1, 65), (3, 8)):
        def coeff(t):
            # Multiply both components by the unit i^(-k*r) below.
            assert (t-k)*r % 4 == 0
            return 1-3**(t*r)
        delta = coeff(k+4)-coeff(k)
        assert delta % 3**(k*r) == 0 and delta % 3**(k*r+1) != 0
        assert coeff(k) % 3 and (-1)**(r*k) == ((-1)**k if r == 3 else 1)
    print("PASS period-four differences have exact orders 3k and 8k for k=1..64")


def check_odd_choices():
    """Post-run note. Form the factors by repeated ordinary square roots."""
    n = 32

    def square_root(f):
        h = [Fraction(1)]
        for k in range(1, len(f)):
            h.append((Fraction(f[k])-sum(h[j]*h[k-j] for j in range(1, k)))/2)
            assert h[k].denominator % 3 != 0
        assert convolution(h, h) == f
        return h

    def convolution(x, y):
        return [sum(x[j]*y[k-j] for j in range(k+1)) for k in range(n+1)]

    def build(params):
        series = [1]+[0]*n
        for e, u in enumerate(params):
            d = 2**e
            f = [1]+[0]*n
            for j in range(1, 1+n//d):
                f[j*d] = 2*(-u)**j
            for _ in range(e+1):
                f = square_root(f)
            series = convolution(series, f)
        return series

    def read_ghosts(f):
        # Multiply -T f'/f by f and compare coefficients.
        g = {}
        for k in range(1, n+1):
            g[k] = -k*f[k] - sum(f[k-j]*g[j] for j in range(1, k))
        return g

    choices = [(1,)*6, (1,)+(0,)*5, (1,)+(-1,)*5,
               (1,)+tuple(2**(2**e) for e in range(1, 6)),
               (1, 3, -4, Fraction(1, 2), 0, Fraction(7, 5))]
    for params, second in zip(choices, (-728, -729, -730, -725, -726)):
        f = build(params)
        assert all(Fraction(a).denominator % 3 for a in f)
        g = read_ghosts(f)
        assert g[2] - 27**2 == second
        for k in range(1, n+1):
            e = (k & -k).bit_length()-1
            assert g[k] == params[e]**(k >> e)
            for m in range(1, n//k+1, 2):
                assert g[m*k] == g[k]**m
        assert all(g[2*j] == g[j]**2 for j in range(1, n//2+1)) == (params == choices[0])
    print("PASS five integral series through ghost 32, including R16, R23 and R24")


def check_review_examples():
    """Post-run counterchecks, using exact values at small indices."""
    assert (-1)**2 == (-1)**4 == 1 and (-1)**3 != 1  # R12
    # R20. Factor z² out of the square difference, using z² = 58.
    assert (1+58**4)**2 - (1+58**8) == 2*58**4 != 0
    # R37 and R40 at k=1. Encode a+bi by a pair, i²=-1.
    def diagonal_commutes(entry, sign):
        a, b = entry
        return (sign*a, sign*b) == (sign*a, -sign*b)
    assert not diagonal_commutes((0, 1), 1)  # R37, position (1,1)
    assert not diagonal_commutes((0, 1), -1)  # R40, position (2,2)
    print("PASS exact counterchecks for R12, R20, R37 and R40")


def run_local_checks():
    if not __debug__:
        raise RuntimeError("Run without -O so that the exact checks execute.")
    check_interpolation()
    check_degree_support()
    check_unit_bases()
    check_witt_shift()
    check_sparse()
    check_orbit()
    check_period()
    check_odd_choices()
    check_review_examples()


if __name__ == "__main__":
    run_local_checks()
