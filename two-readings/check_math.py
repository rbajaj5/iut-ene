"""Arithmetic checks for the two-reading study. Standard library, Python 3.10+.

All algebraic witnesses are checked over the rationals. The mixture check
uses high-precision decimal arithmetic as a separate numerical diagnostic.
The optional source check reads the given checkout without executing it.
"""
import argparse
import hashlib
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIGEST = "975a6c1bd0b6abffe03e61fcf6b7a999b6915c1561ba88f05d2eb14ae652e142"


def integral(j):
    """Integral of x^j from 1 to 2, j nonnegative."""
    return Q(2**(j+1)-1, j+1)


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def trace():
    # p(x) = 6(x-1)^2 - 6(x-1) + 1
    p = (13, -18, 6)
    for i in (0, 1):
        assert dot(p, [integral(k+i) for k in range(3)]) == 0
    value = lambda x: dot(p, (1, x, x*x))
    assert [value(x) for x in (1, Q(3, 2), 2)] == [1, Q(-1, 2), 1]
    # F = 1 + integral_2^x u p(u)/4. A global bound from |p| <= 1.
    assert 1 - integral(1)/4 == Q(5, 8)
    # Direct evaluation of the transmitted stress at rational shear parameters.
    for k in range(-40, 41):
        b = Q(k, 20)
        x = 1+b*b
        assert (1+b*b)/x**2 + Q(1, 2) - 1/x == Q(1, 2)
    print("PASS  shear trace, the two vanishing moments and positivity bound")


def mixture():
    with localcontext() as ctx:
        ctx.prec = 60
        d = D(2).ln()/2
        def j(a, t):
            return ((a*t).exp()-1)/a if a else t
        def h(t, support):
            return sum(mass*(a-1)*j(a, t)/2 for a, mass in support)
        for i in range(41):
            a = D(i)/20
            assert abs(j(a, 2*d) - (1+(a*d).exp())*j(a, d)) < D("1e-55")
        for i in range(1, 13):
            r = D(10)**-i
            pair = [(1-r, D("0.5")), (1+r, D("0.5"))]
            first, second = h(d, pair), h(2*d, pair)
            assert max(abs(first), abs(second)) <= r*r/2
            assert second-(1+d.exp())*first >= d*d*r*r/2
        print("PASS  decimal spot checks for 41 exponents and 12 symmetric mixtures")


def gain_and_delay():
    low = Q(3, 5)
    assert low**3+3*low-2 == Q(2, 125)
    assert low*(low**3+3*low-2)/25 == Q(6, 15625)
    # The gain collision polynomial has roots 1/2 and (1+sqrt(6))/5.
    for z in range(4):
        assert 10*(1+z**3)-9*(1+z*z) == (2*z-1)*(5*z*z-2*z-1)
    assert 5*Q(1, 2)**2-2*Q(1, 2)-1 < 0 < 5-2-1
    # k*sqrt(2) is within 1/2 of m on this sequence.
    m, k = 1, 0
    for j in range(1, 65):
        m, k = m+2*k, m+k
        assert m*m-2*k*k == (-1)**j and k <= m <= 2*k
        assert (2*m-1)**2 < 8*k*k < (2*m+1)**2
    print("PASS  gain collision, inverse slope and 64 Pell approximants")


def moments():
    mat = [[integral(i+j) for j in (0, 2, 4)] for i in (0, 1)]
    assert mat == [[1, Q(7, 3), Q(31, 5)], [Q(3, 2), Q(15, 4), Q(21, 2)]]
    assert mat[0][0]*mat[1][1]-mat[0][1]*mat[1][0] == Q(1, 4)
    null = (25, -24, 5)
    assert [dot(row, null) for row in mat] == [0, 0] and sum(null) == 6
    # Coefficients after dividing the evaluation functional by xi, x=xi^2.
    for x in range(3):
        residual = [x**j - (15-6*x)*mat[0][j] - (4*x-Q(28, 3))*mat[1][j]
                    for j in range(3)]
        assert residual == [0, 0, Q((5*x-12)**2-19, 25)]
    assert Q(17-19, 5) == Q(-2, 5)
    # Spectrum. These are A times the two atomic masses.
    coeffs = (Q(13, 18), Q(1, 3), 0)
    assert sum(coeffs) == Q(19, 18)
    assert [dot(row, coeffs) for row in mat] == [integral(1), integral(2)]
    # Two proposed counterexamples in the answers.
    assert [dot(row, (249, -120, 5)) for row in mat] == [0, -24]
    assert [dot(row, (Q(4088, 15), -619, 189)) for row in mat] == [0, Q(1441, 20)]
    print("PASS  both point tests, normalized weights and R19/R24 residuals")


def launch_and_rank():
    def cross(a, b):
        return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])

    basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    counts = [0, 0, 0]
    for matrix in product((-1, 0, 1), repeat=6):
        a, b = matrix[:3], matrix[3:]
        v = cross(a, b)
        if any(v):
            rank = 2
        elif any(matrix):
            rank = 1
            row = a if any(a) else b
            v = next(cross(row, e) for e in basis if any(cross(row, e)))
        else:
            rank = 0
            v = basis[0]
        assert any(v) and dot(a, v) == dot(b, v) == 0
        counts[rank] += 1
    assert counts == [1, 104, 624]
    print("PASS  common nonzero kernel vector for 729 two-by-three matrices", counts)


def check_source(folder):
    if not folder.is_dir():
        raise SystemExit("Pass a directory containing the verifier sources.")
    files = [p for p in folder.rglob("*") if p.is_file() and p.suffix in (".py", ".cu", ".cuh")]
    hashes = sorted(hashlib.sha256(p.read_bytes()).hexdigest() for p in files)
    digest = hashlib.sha256("".join(h+"\n" for h in hashes).encode("ascii")).hexdigest()
    assert len(hashes) == 153 and digest == DIGEST, (len(hashes), digest)
    print("PASS  source identity only", len(hashes), "files", digest)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="only check the authors' nsorbit source digest")
    args = parser.parse_args()
    if args.source:
        check_source(args.source)
    else:
        trace()
        mixture()
        gain_and_delay()
        moments()
        launch_and_rank()
