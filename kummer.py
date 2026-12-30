"""Exact box exponents for the split semilinear model in kummer.md."""

from math import isqrt


def _positive(*values):
    if any(type(n) is not int or n < 1 for n in values):
        raise ValueError("positive integers required")


def kummer_hull(h, e, d):
    """Sharp exponents for one transported action, with v_K(F*) = e Z."""
    _positive(h, e, d)
    return tuple(d + (i*i - 1)*d % e for i in range(1, h + 1))


def all_powers_hull(h, m, d):
    """Sharp exponents for one map at all powers, m = order of z mod F*."""
    _positive(h, m, d)
    minima = {}
    return tuple(minima.setdefault(i*i % m, i*i*d) for i in range(1, h + 1))


def tame_characters(p, h, m, root):
    """Return the k=1 diagonal weights at a primitive mth root modulo p."""
    _positive(p, h, m)
    if p < 2 or any(p % j == 0 for j in range(2, isqrt(p) + 1)):
        raise ValueError("p must be prime")
    if type(root) is not int or (p - 1) % m or pow(root, m, p) != 1:
        raise ValueError("an mth root in the prime field is required")
    if any(pow(root, i, p) == 1 for i in range(1, m)):
        raise ValueError("the root must have exact order m")
    return tuple(pow(root, 1 - j*j, p) for j in range(1, h + 1))


def _degree(k):
    if type(k) is not int or k < 0:
        raise ValueError("nonnegative degree required")


def shear_coefficients(z, w, h, k):
    """Coefficients in rows 2..h. Caller supplies a unit w = z/t, t in F."""
    _positive(h)
    _degree(k)
    return tuple(w**(k*(i*i-1)) - z**(k*(i*i-1)) for i in range(2, h+1))


def graded_shear(x, z, w, k):
    """Apply G_k in any field, on a nonempty tuple."""
    c = shear_coefficients(z, w, len(x), k)
    return (x[0],) + tuple(a + b*x[0] for a, b in zip(x[1:], c))


def witt_shear(x, z, w, k, *, inverse=False):
    """W(O)^h shear at common series precision, rational examples."""
    from witt import add, star, teich

    _positive(len(x))
    _degree(k)
    size = len(x[0])
    if not size or any(len(s) != size or s[0] != 1 for s in x):
        raise ValueError("expected series with constant 1 at common precision")
    out = [tuple(x[0])]
    for i, row in enumerate(x[1:], start=2):
        n = k*(i*i-1)
        a, b = w**n, z**n
        if inverse:
            a, b = b, a
        # The series (1-aT)/(1-bT) represents [a] minus [b] in W.
        coeff = (1,) + tuple((b-a)*b**j for j in range(size-1))
        out.append(add(row, star(coeff, x[0])))
    return tuple(out)
