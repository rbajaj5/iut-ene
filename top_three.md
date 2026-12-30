# What the 41 exceptional curves tell us

The [proposed proof](top_proof.md) gives a uniform bound depending on the conductor, with no Szpiro hypothesis. A constant upper bound for any of the three largest multiplicities is impossible, even if attention is restricted to curves passing the same exception test as these 41.

## Which curves are exceptional?

For semistable $E/\mathbb Q$ write $M=|\Delta_{\min}|$, $N=\operatorname{rad}(M)$, $m_p=v_p(M)$, $Y_6=\prod_{p\mid N}p^{(m_p-6)_+}$. Order by **exponent**, breaking ties by smaller prime, and pad absent ranks with zeros. The [earlier experiment](excess.md) uses $|c_4|\le96^2$, $|c_6|\le96^3$ and the strict inequality $Y_6>N$. The ordering does not use $m_p\log p$.

Both enumerators find 5,735,935 classes, 31,844 with $Y_6>1$ and **41 with $Y_6>N$**. The [41 rows](exceptions41.csv) give signed discriminants, reduced coefficients, Cremona labels, the first three pairs, full factorization of $M$, the product $Q$ of odd-multiplicity primes and the reduced fraction $R(1)$ from [Section 2](top_proof.md#2-an-eñe-polynomial-and-a-local-factor).

| Rank | Maximum in this box among exceptions | All attaining labels |
|---|---:|---|
| First | 19 | 118d1, 670d1 |
| Second | 5 | 66c2, 78a1 |
| Third | 2 | 66c2, 930o1 |

Exactly 20, 17 and 4 rows have two, three and four bad primes respectively. The largest multiplicity occurs at 2 in 29 rows, at 3 in nine, at 5 in two and at 7 in one. Ten largest multiplicities are odd and 31 even. **Every row has exactly one exponent above six**, so $Y_6=p_1^{m_{(1)}-6}$. This makes the excess divisor polynomial of [equation (5)](excess.md) a single local product in every row. The ratio polynomial in the new proof retains information at the other primes as well.

The scan only needs to test seventh powers through 19 since $M\le96^6/864<23^7$. The smaller observed cap $p_1\le7$ is specific to the data. The exception statistic omits a denominator in the exact identity

$$
\frac M{N^6}=\frac{Y_6}{\prod_{q\mid N}q^{(6-m_q)_+}}.
$$

Of these 41, **only 15a6** ([LMFDB 15.a3](https://www.lmfdb.org/EllipticCurve/Q/15/a/3)) has $M>N^6$. It even has $M>N^7$, since $M=3^{16}5$ and $N=15$. In particular the 41 are exceptions to a positive-excess test. They do not constitute 41 violations of a Szpiro bound.

## Widening the sample

I scanned all 50 files for $N<500000$ in [Cremona's ecdata, fixed revision](https://github.com/JohnCremona/ecdata/tree/6fedd3ab463a70e52061ebc0b04832ad19fd2e01/allcurves). The counts refer to table entries, with no assumption about completeness needed. Among 3,064,705 rows, 786,065 have squarefree conductor. For each of these the script recomputes $\Delta$ from the integral coefficients, requires its support to be precisely the conductor primes, and checks that $c_4$ is a unit at each. All 41 match by conductor and signed invariants.

| Selection | Curves | Maxima by rank | At least two above 6 | At least three above 6 |
|---|---:|---|---:|---:|
| Original 41 | 41 | 19, 5, 2 | 0 | 0 |
| Same 39 conductors, no height cutoff, $Y_6>N$ | 79 | 30, 14, 5 | 13 | 0 |
| Same conductors, all | 331 | 30, 14, 6 | 16 | 0 |
| All squarefree conductors in range, $Y_6>N$ | 88,666 | 105, 41, 19 | 39,880 | 5,705 |

The three maxima in the last row occur on different curves. The following witnesses are also checked directly from their coefficients in [the tests](test_top_three.py).

| Cremona label | Factorization of $M$ | First three |
|---|---|---|
| 426734d2 | $2^{105}7^3 11^2 17\cdot163^3$ | 105, 3, 3 |
| 308334k1 | $2^{54}3^{41}13\cdot59\cdot67^2$ | 54, 41, 2 |
| 401730a1 | $2^{21}3^{19}5^{19}7^4 1913$ | 21, 19, 19 |

## A family where all three grow

For every integer $k\ge2$ take $v=30^k$, $a=1+3v$ and

$$
E_k:\quad y^2+axy+v^3y=x^3.
$$

The Weierstrass formulas give $c_4=a(a^3-24v^3)$ and

$$
\Delta=v^9(a^3-27v^3)=v^9 F,\qquad F=1+9v+27v^2.
$$

At every prime of $v$, $c_4\equiv1$. At a prime $q\mid F$ we have $q\ge7$, $q\nmid v$ and $a^3\equiv27v^3\bmod q$, so $c_4\equiv3av^3\not\equiv0\bmod q$. Thus the displayed model is minimal and semistable. The conductor satisfies $N=30\operatorname{rad}(F)\le1110v^2$.

At $2,3,5$ the three exponents equal $9k$. Every other exponent is at most $\log_7(37v^2)<9k$ since $37\cdot900^k<7^{9k}$. No squarefreeness assumption on $F$ is needed. The three leading local eñe divisor factors together have degree $(9k-5)^3$ after taking their eñe product, with largest letter

$$
Y_{\rm top}=30^{9k-6}=v^9/30^6>1110v^2\ge N.
$$

The strict inequality follows already at $k=2$ and persists. Hence every member is exceptional, and the top three grow unboundedly together. Moreover $\log Y_{\rm top}\ge(9/2)\log N-O(1)$, and $N\to\infty$ by the explicit discriminant bound in [Section 1](top_proof.md#1-statement-and-consequences) since $M\to\infty$. Even a bound $\log Y_{\rm top}\le c\log N+O(1)$ with $c<9/2$ is impossible. This does not contradict a conjecture for $\log M-6\log N$, which also counts deficits.

## Reproduction

Run in the repository root with Python 3.10+, a C++17 compiler and optionally Node 18+.

~~~sh
python3 -B top_three.py --rescan
g++ -O2 -std=c++17 verify_41.cpp -o /tmp/verify_41
/tmp/verify_41 > /tmp/verified-41.csv
cut -d, -f1-10 exceptions41.csv | diff -u /tmp/verified-41.csv -
python3 -B -m unittest test_top_three
node catalogue.mjs
~~~

[Python](top_three.py) starts with the invariant congruences and performs exact eñe products on the 41 rows. [C++](verify_41.cpp) loops over Weierstrass coefficients and uses the discriminant polynomial in the $b_i$. A successful comparison prints no differences. The final command checks only the [stored block statistics](catalogue.json). To repeat the wider scan, pass the pinned checkout's `allcurves` directory to [the scanner](catalogue.mjs).

~~~sh
git clone https://github.com/JohnCremona/ecdata.git /tmp/iut-ecdata
git -C /tmp/iut-ecdata checkout 6fedd3ab463a70e52061ebc0b04832ad19fd2e01
node catalogue.mjs /tmp/iut-ecdata/allcurves
~~~

The external data are needed only for the wider scan and Cremona label cross-check. The proofs and the two box enumerators use no table of curves.
