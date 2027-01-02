"""Exact checks for the simultaneous constraints study. Python 3.10+, standard library."""
from fractions import Fraction as Q
from itertools import product


def dot(v, w):
    return sum(x*y for x, y in zip(v, w, strict=True))


def scale(k, v):
    return tuple(k*x for x in v)


def add(v, w):
    return tuple(x+y for x, y in zip(v, w, strict=True))


def matvec(A, x):
    return tuple(dot(row, x) for row in A)


def transpose(A):
    return tuple(zip(*A, strict=True))


def mul(A, B):
    return tuple(matvec(transpose(B), row) for row in A)


def det(A):
    (a, b), (c, d) = A
    return a*d-b*c


def charpoly(A, z):
    return z*z-(A[0][0]+A[1][1])*z+det(A)


def integral(k):
    return Q(2**(k+1)-1, k+1)


M = tuple(tuple(integral(j+i) for j in (0, 2, 4)) for i in (0, 1))
U = (249, -120, 5)
V = (Q(4088, 15), -619, 189)
P = (25, -24, 5)


def blend():
    assert matvec(M, U) == (0, -24)
    assert matvec(M, V) == (0, Q(1441, 20))
    assert matvec(M, P) == (0, 0) and det([row[:2] for row in M]) == Q(1, 4)
    # For fixed N, the numerator is affine in n. Check both neighbors of its root.
    results = []
    for N in range(2, 1922):
        lo = (480*N)//1921
        for n in (lo, lo+1):
            if not 1 <= n < N:
                continue
            h = scale(Q(1, N), add(scale(N-n, U), scale(n, V)))
            a, b = matvec(M, h)
            assert a == 0 and b == Q(1921*n-480*N, 20*N)
            results.append((abs(b), N, N-n, n))
    assert sorted(results)[:2] == [(0, 1921, 1441, 480), (Q(1, 38340), 1917, 1438, 479)]
    assert add(scale(1441, U), scale(480, V)) == scale(19585, P)
    print("PASS  blend     first exact size 1921, earlier minimum 1/38340")


def repair():
    q = scale(Q(1, 147), (-372, -372, 200))
    assert matvec(M, q) == (0, 1)
    dual = (24, 25, 0)
    assert dot(dual, P) == 0 and dot(dual, q) == -124
    assert max(map(abs, q)) == Q(124, 49)
    corrections = (scale(24, q), scale(Q(-1441, 20), q))
    for start, correction in zip((U, V), corrections):
        h = add(start, correction)
        assert h[2] > 0 and matvec(M, h) == (0, 0)
    cost = max(abs(t) for row in corrections for t in row)
    assert 182 < cost == Q(44671, 245) < 183
    print("PASS  repair    shared template, both corrected responses, cost", cost)


def compression():
    proj = tuple(tuple(int(i == j)-Q(1, 3) for j in range(3)) for i in range(3))
    assert mul(proj, proj) == proj and matvec(proj, (1, 1, 1)) == (0, 0, 0)
    B = mul(mul(M, proj), transpose(M))
    assert B == ((Q(9848, 675), Q(253, 10)), (Q(253, 10), Q(351, 8)))
    assert det(B) == Q(3, 100) and B[0][0]+B[1][1] == Q(315709, 5400)
    assert charpoly(B, Q(226, 10000)**2) > 0 > charpoly(B, Q(227, 10000)**2)
    print("PASS  compression    sharp singular value strictly between 226 and 227 per 10000")


def fields():
    G = ((5, 3), (3, 5))
    C = ((2, 1), (1, 3))
    Gi = tuple(scale(Q(1, 16), row) for row in ((5, -3), (-3, 5)))
    R = mul(Gi, C)
    assert mul(G, R) == C  # D_0 has coefficients -R
    B = mul(transpose(R), mul(G, R))
    assert B == ((Q(13, 16), Q(1, 4)), (Q(1, 4), 2))
    assert charpoly(B, Q(205, 100)) < 0 < charpoly(B, Q(206, 100))
    x = (Q(1, 5), 1)
    assert dot(x, matvec(B, x)) > Q(205, 100)*dot(x, x)
    print("PASS  fields    separate columns pass 205/100, combination (1/5,1) fails it")


def representatives():
    grid = [Q(i, 10) for i in range(-10, 11)]
    for s, t in product(grid, repeat=2):
        k = s*t/(4*(s*s+t*t)) if s or t else 0
        for p, u, v in ((s*t*(s+t)/4, t/4, s/4), (s*t/4, k, k)):
            a = -s*u-t*v
            F = (1, a, u, v)
            assert dot(F, F) <= 2
            assert dot(F, (0, 1, s, t)) == dot(F, (-p, 1, s+s*s, t+t*t)) == 0
    print("PASS  representatives    both dot products on 441 grid points for each law")


def budget():
    B = ((Q(6, 5), Q(8, 5)), (Q(-8, 5), Q(6, 5)))
    assert mul(B, transpose(B)) == ((4, 0), (0, 4))
    d = (Q(3, 5), Q(4, 5))
    a, b, o = scale(Q(4, 15), d), scale(Q(2, 3), d), scale(Q(1, 5), d)
    assert a == (Q(4, 25), Q(16, 75)) and b == (Q(2, 5), Q(8, 15))
    x, y = Q(4, 5), Q(3, 5)
    assert x*x+y*y == 1 and Q(2, 15)/x+Q(2, 3)-Q(1, 2)/y == 0
    beta = scale(Q(3, 20), matvec(transpose(B), d))
    e = add(o, add(scale(x, a), scale(x*x, b)))
    assert x*x+4*dot(beta, beta) == 1
    z = add(matvec(B, beta), e)
    assert z == scale(Q(36, 25), d) and dot(z, z) == Q(1440, 1000)**2
    print("PASS  budget    common extremizer, sharp joint norm 36/25")


def projection():
    sensors = ((3, 4), (1, -2))
    for r, s in product((-3, 3), (-1, 1)):
        z = (Q(2*r+4*s, 10), Q(r-3*s, 10))
        assert matvec(sensors, z) == (r, s) and dot(z, z) <= 1
    w = (Q(501, 500), Q(1, 1000))
    assert matvec(sensors, w) == (Q(301, 100), 1) and dot(w, w) > 1
    for row in ((1, 1), (1, -1)):
        Dalpha = scale(-dot(row, w)/2, row)
        assert dot(Dalpha, Dalpha) < 1 and dot(row, add(Dalpha, w)) == 0
    assert matvec(sensors, (Q(301, 300), 0))[1] > 1
    print("PASS  projection    four corners, two distinct zeros and the failed shortcut")


def audit_answers():
    # Astra, a9s. Re-evaluate its actual template and multipliers.
    r = Q(13373, 1485)
    q = add(scale(r, (60, -39, 5)), scale(-1, V))
    repaired = (add(U, scale(Q(-405, 4276), q)), add(V, q))
    assert [matvec(M, h) for h in repaired] == [(0, Q(-615, 44)), (0, Q(-13373, 396))]
    # Astra, y2h. Its final numerator is right, but an intermediate equality is false.
    assert 4*479-480 == 1436 and 1921*479-480*1917 == 479-480 == -1
    # Astra, f2b. The proposed beta meets the input budget but misses equality.
    B = ((Q(6, 5), Q(8, 5)), (Q(-8, 5), Q(6, 5)))
    beta = (0, Q(3, 10))
    assert matvec(B, beta) == (Q(12, 25), Q(9, 25))
    z = add(matvec(B, beta), (Q(63, 125), Q(84, 125)))
    assert z == (Q(123, 125), Q(129, 125)) and dot(z, z) < Q(36, 25)**2
    # Luna, f2b. This beta has squared norm (1-x^2), four times its allowance.
    assert Q(11**2+48**2, 25*97) == 1
    assert 3**2+4**2 == 25 and 9**2+4**2 == 97
    assert matvec(B, (11, 48)) == (90, 40)
    # Terra, m3a. One weighted inequality alone does not imply the unweighted one.
    x, g = (Q(1, 2), Q(1, 2)), (Q(-1, 4), Q(1, 2))
    assert dot(g, (x[0]/4, x[1]/9)) < 0 < dot(g, x)
    # Luna, k5u. Both signed coordinates of its correction are negative.
    h = add(scale(Q(369, 49), P), scale(-1, U))
    assert h[0] == h[1] == Q(-2976, 49)
    # Luna, a9s. A one-sided bound on each side of c0 suffices.
    c0 = Q(1600, 49)
    assert 224-5*c0 == Q(24, 5)*c0-96 == Q(2976, 49)
    assert abs(5*640-224) == abs(96-Q(24, 5)*640)
    print("PASS  submitted witnesses    original moments and budget rechecked")



if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    for check in (blend, repair, compression, fields, representatives, budget, projection, audit_answers):
        check()
