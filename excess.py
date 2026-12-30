"""Eñe root collisions and the distribution of excess for semistable curves over Q.

Exact integer counts. Floating point is used only to display logarithmic
means, proportions and approximations to the limiting constants.
"""
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, log, prod

from witt import add, from_ghosts, ghosts, star, teich


def _positive(*args):
    if any(type(k) is not int or k <= 0 for k in args):
        raise ValueError("positive integers required")


def collision(A, B):
    """Recover (A^3-B^2)/1728 from the root ratios in F star G."""
    # Elementary symmetric polynomials after translation by h.
    h = 0 if B else 1
    e, f, d = -3*h, 3*h*h-3*A, 2*B+3*A*h-h**3
    F = (1, -e, f, -d) + (0,)*6
    G = (1, -f, d*e, -d*d) + (0,)*6
    out = list(star(F, G))
    for _ in range(3):
        for j in range(1, len(out)):
            out[j] += d*out[j-1]
        if out.pop():
            raise ArithmeticError("missing diagonal factor")
    value = sum(a*d**(6-j) for j, a in enumerate(out))
    return -value / (d**4 * 108 * 1728)


def primes_through(bound):
    if bound < 2:
        return []
    sieve = bytearray([1])*(bound+1)
    for p in range(2, isqrt(bound)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes((bound-p*p)//p+1)
    return [p for p in range(2, bound+1) if sieve[p]]


def layers(p, b, j):
    """Limiting conditional probability v_p(Delta) >= b+j at prime p."""
    _positive(p, b, j)
    if p < 2:
        raise ValueError("expected a prime")
    return Fraction(1, (p+1)*p**(b+j-1))


def law_packet(p, b, cap, degree):
    """Local capped law of p^min((m_p-b)_+,cap) as a rational Witt series."""
    _positive(p, b, cap, degree)
    tails = [Fraction(1)] + [layers(p, b, j) for j in range(1, cap+1)] + [0]
    weights = [a-c for a, c in zip(tails, tails[1:])]
    return from_ghosts(sum(w*p**(k*j) for j, w in enumerate(weights))
                       for k in range(1, degree+1))


def joint_packet(primes, b, cap, degree):
    """Each ghost is a moment of the finite independent law."""
    out = teich(1, degree)
    for p in primes:
        out = star(out, law_packet(p, b, cap, degree))
    return out


def divisor_packet(places, b, degree):
    """One (prime, positive exponent) per distinct prime. For small examples."""
    _positive(b, degree)
    out = teich(1, degree)
    for p, m in places:
        _positive(p, m)
        local = teich(1, degree)
        for j in range(1, m-b+1):
            local = add(local, teich(p**j, degree))
        out = star(out, local)
    return out


def reduced_models(X):
    """Enumerate reduced semistable minimal models by A, B and signed Delta."""
    _positive(X)
    for a1 in (0, 1):
        for a2 in (-1, 0, 1):
            b2 = a1*a1+4*a2
            for a3 in (0, 1):
                A0 = b2*b2-24*a1*a3
                for A in range(-X*X+(A0+X*X) % 48, X*X+1, 48):
                    b4 = (b2*b2-A)//24
                    B0 = -b2**3 + 36*b2*b4-216*a3*a3
                    for B in range(-X**3+(B0+X**3) % 864, X**3+1, 864):
                        delta = (A**3-B**2)//1728
                        if delta and gcd(A, delta) == 1:
                            yield A, B, delta


def radical(value):
    """Return the product of the distinct primes of a nonzero integer."""
    n = abs(value)
    _positive(n)
    result = 1
    p = 2
    while p*p <= n:
        if n % p == 0:
            result *= p
            while n % p == 0:
                n //= p
        p += 1
    return n*result


def box_report(X, b=6):
    """Only compute N for the positive cases. Compare U_b > log N exactly."""
    _positive(X, b)
    bound = X**6//864
    low, high = 0, 1
    while high**(b+1) <= bound:
        low, high = high, 2*high
    while high-low > 1:
        mid = (low+high)//2
        if mid**(b+1) <= bound:
            low = mid
        else:
            high = mid
    powers = [(p, p**(b+1)) for p in primes_through(low)]
    counts, mass = Counter(), Counter()
    exceptions = 0
    for _, _, value in reduced_models(X):
        d = 1
        for p, power in powers:
            if value % power == 0:
                rest = value//power
                d *= p
                mass[p] += 1
                while rest % p == 0:
                    rest //= p
                    d *= p
                    mass[p] += 1
        counts[d] += 1
        if d > 1 and d > radical(value):
            exceptions += 1
    return counts, mass, exceptions


def box_counts(X, b=6):
    return box_report(X, b)[:2]


def limit_approx(b, cutoff):
    """Partial sums/products. See excess.md for rigorous truncation errors."""
    _positive(b, cutoff)
    primes = primes_through(cutoff)
    mean = sum(log(p)/(p**(b-1)*(p*p-1)) for p in primes)
    chance = 1-prod(1-float(layers(p, b, 1)) for p in primes)
    return mean, chance


if __name__ == "__main__":
    print("X   total   positive   mean(U_6)   positive fraction   max exp(U_6)   U_6 > log N")
    for X in (24, 40, 64, 96):
        counts, mass, exceptions = box_report(X)
        n = counts.total()
        positive = n-counts[1]
        mean = sum(k*log(p) for p, k in mass.items())/n
        print(X, n, positive, f"{mean:.10f}", f"{positive/n:.10f}", max(counts), exceptions)
    print("Approximate limits through p <= 1000 (mean, positive fraction)")
    print(*limit_approx(6, 1000))
    print("First two ghosts with primes 2, 3 and excess capped at 2")
    print(*ghosts(joint_packet([2, 3], 6, 2, 2)))
