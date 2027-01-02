"""Direct formal differentiation for the reciprocal probe. No ghost inversion."""
from fractions import Fraction as Q


def mul(f, g):
    assert len(f) == len(g)
    return [sum(f[k]*g[n-k] for k in range(n+1)) for n in range(len(f))]


def power(f, s):
    """Truncate the ordinary binomial series for a rational exponent."""
    assert f[0] == 1
    u = [0] + f[1:]
    term = [1] + [0]*(len(f)-1)
    result = term[:]
    for k in range(1, len(f)):
        term = [Q(s+1-k, k)*c for c in mul(term, u)]
        result = [a+b for a, b in zip(result, term)]
    return result


def reading(f, t):
    return mul([-i*c for i, c in enumerate(f)], power(f, -1-t))


def zero_mod(x, p, digits):
    return x.denominator % p != 0 and x.numerator % (p**digits) == 0


def compare(p, digits, n=18):
    h = [1, -1] + [0]*(n-1)
    # U^p = 1 - p^L (T^p + T^(2p) + ...)
    rhs = [1] + [-p**digits if i % p == 0 else 0 for i in range(1, n+1)]
    u = power(rhs, Q(1, p))
    assert power(u, p) == rhs
    b = mul(u, h)
    assert all(x.denominator % p for x in b)
    inv = power(b, -1)
    assert reading(b, 1) == [i*c for i, c in enumerate(inv)]
    for t in (0, 1, -1, p, Q(1, p+1), Q(p, p+1), Q(1, 3 if p == 2 else 2)):
        delta = [a-c for a, c in zip(reading(b, t), reading(h, t))]
        assert delta[:p] == [0]*p and delta[p] == p**digits
        assert delta[p+1] == (p+1)*t*p**(digits-1)
        first = next((i for i, c in enumerate(delta) if not zero_mod(c, p, digits)), None)
        assert first == (p+1 if t.numerator % p else None)
        if (p, digits, t) == (3, 4, 1):
            assert delta[3:5] == [81, 108]
            print("PASS  reciprocal derivative differences at degrees 3 and 4 are 81 and 108")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    for prime in (2, 3, 5, 7):
        for precision in (2, 3, 4):
            compare(prime, precision)
    print("PASS  direct derivative checks through degree 18 at 2, 3, 5, 7 and L=2,3,4")
