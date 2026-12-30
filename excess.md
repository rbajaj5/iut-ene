# Bounding excess multiplicities with the eñe product

**Result.** For semistable elliptic curves over $\mathbb Q$ we obtain an unconditional bound for the full weighted excess outside a quantitatively small set of curves. We also give an estimate for each curve after omitting at most three primes. Neither result gives the uniform logarithmic comparison sought in [the conductor note](conductor.md).

Let $M=|\Delta_{\min}|$, $N$ be the conductor, and $m_p=v_p(M)$. Thus $N=\operatorname{rad}(M)$. For integer $b\ge1$ set

$$
U_b=\sum_p (m_p-b)_+\log p,\qquad Y_b=\exp(U_b).
$$

In particular $Y_1=M/N$. For $b=6$ even primes with exponent exactly six contribute zero. Small exponents cannot cancel large ones in $U_b$. We always have $M\le N^bY_b$.

## Main bounds

Give equal weight to each semistable $\mathbb Q$-isomorphism class with minimal invariants $|c_4|\le X^2$ and $|c_6|\le X^3$. Denote probability and expectation in this box by $\Pr_X$ and $\mathbb E_X$. The ordering uses these two height cutoffs. The conductor varies inside each box.

**Quantitative exception bound.** For every $\epsilon,\eta>0$,

$$
\boxed{\displaystyle
\Pr_X(U_b>\epsilon\log N)
\ll_{b,\epsilon,\eta} X^{-\rho+\eta},
\qquad
\rho=\min\left\{\frac{6\epsilon}{b+\epsilon},\,3-\frac5{b+1}\right\}.}
\tag{1}
$$

For example, the fraction with $U_6>\log N$ is $O_\eta(X^{-6/7+\eta})$. At $b=1$ this bounds the fraction with $M>N^{1+\epsilon}$. The constants are not estimates for individual exceptions. See the [counting proof](excess_proof.md).

**Uniform moments and limiting law.** Write $\theta_b=\min(3/5,(3b-2)/5)$. For $0<s<\theta_b$,

$$
\sup_X \mathbb E_X e^{s U_b}<\infty,\qquad
\Pr_X(U_b>u)\ll_{b,s} e^{-su}.
\tag{2}
$$

Take the supremum over nonempty boxes with $X\ge1$. At $b=6$ one may take any $s<3/5$ with $s>0$. For fixed $b$, the exact limiting mean and the chance of at least one excess are

$$
\boxed{\begin{aligned}
\lim_{X\to\infty}\mathbb E_X U_b
&=\sum_p\frac{\log p}{p^{b-1}(p^2-1)},\\
\lim_{X\to\infty}\Pr_X(U_b>0)
&=1-\prod_p\left(1-\frac{1}{p^b(p+1)}\right).
\end{aligned}} \tag{3}
$$

**Individual curves.** In decreasing order of multiplicity, omit the first three bad primes. For every semistable $E/\mathbb Q$ the remaining excess is $\ll_\eta N^{11/12+\eta}\log N$. The [proof below](#4-individual-curves) uses a theorem of Pasten about products of valuations. The first three terms may dominate. For [an explicit family](local_excess.md), any finite list of selected multiplicities can be made arbitrarily large while all other bad primes have exponent one.

## 1. Recovering the discriminant by a root collision

Use $[a]=1-aT$, ordinary multiplication for Witt addition, and $[a]\star[b]=[ab]$. Set $A=c_4$, $B=c_6$ and let $\alpha_i$ be the three roots of

$$
f(x)=x^3-3Ax-2B.
$$

This is the 2-division cubic up to a rational scaling of the short Weierstrass coordinate. If $B=0$ use $f(x+1)$ instead, to avoid a zero root. The translation leaves the discriminant unchanged. Write $e,f_2,d$ for the three elementary symmetric functions of these roots. Then

$$
F=1-eT+f_2T^2-dT^3,\qquad
G=1-f_2T+deT^2-d^2T^3.
$$

The letters of $G$ are the products of the two roots complementary to each index. By the eñe product rule,

$$
R(T)=\frac{F\star G}{(1-dT)^3}
=\prod_{i\ne j}(1-d\alpha_i T/\alpha_j).
$$

Removing the three diagonal factors is essential. With $R^\vee(x)=x^6 R(1/x)$ we have

$$
R^\vee(d)=-d^4\prod_{i<j}(\alpha_i-\alpha_j)^2
=-d^4\cdot108\cdot1728\,\Delta_{\min}. \tag{4}
$$

Indeed the denominators have product $d^2$, the six numerators contribute $d^6$, and pairing opposite differences gives three minus signs. The cubic discriminant is $108(A^3-B^2)$. Here $\Delta_{\min}$ is signed. Divide in exact arithmetic **before** testing divisibility, especially at 2, 3 and primes of $d$. In isolation (4) simply recovers the input discriminant. The upper bounds require counts across curves or a separate arithmetic theorem.

## 2. Turning the product into positive sums

Put $u_p=(m_p-b)_+$. Form the finite polynomial

$$
P_b=\mathop{\star}_{p\mid N}
\left(\prod_{a=0}^{u_p}[p^a]\right)
=\prod_{d\mid Y_b}[d]. \tag{5}
$$

The empty eñe product is $[1]$. Unique factorization gives every divisor exactly once. The coefficient of $-T$ is the divisor sum, and the leading coefficient has absolute value $Y_b^{\deg(P_b)/2}$.

For real $s>0$, weight the letters in each local factor by $w_0=1$ and $w_a=1-p^{-s}$ for $a\ge1$, and replace $[p^a]$ by $[p^{as}]$. A weighted letter means the formal series $[x]^w$ over the reals, whose $k$th ghost is $wx^k$. The first ghost of the eñe product of these weighted factors is exactly

$$
Y_b^s=\prod_p\left(1+\sum_{a=1}^{u_p}(p^{as}-p^{(a-1)s})\right)
=\sum_{d\ge1} J_s(d)\,\mathbf1_{Q_b(d)\mid M},
\qquad Q_b(d)=d\,\operatorname{rad}(d)^b, \tag{6}
$$

where $J_s(1)=1$ and $J_s$ is multiplicative with $J_s(p^a)=p^{as}-p^{(a-1)s}$. The local sums telescope. The equivalence $d\mid Y_b\iff Q_b(d)\mid M$ explains the extra $b$ powers at **each** prime of $d$.

Every coefficient in (6) is nonnegative and independent of the curve. This lets us bound the average by counting congruences from (4), without assuming that different primes are independent in any finite box. Ordinary divisor convolution gives the same identity. The eñe product organizes the calculation and does not replace that counting step.

## 3. The limiting eñe product

The [local calculation](excess_proof.md) gives, in the limiting semistable family,

$$
\Pr(u_p\ge a)=\frac{p^{1-b-a}}{p+1}\qquad(a\ge1)
$$

with independence for every fixed finite list of primes. Let $Z_p$ have these tails independently. Almost surely only finitely many are positive since $\sum_p\Pr(Z_p>0)<\infty$. The limiting variable is $\sum_p Z_p\log p$.

For a finite prime list and cap $L$ form the eñe product of the local series
$\prod_{j=0}^L [p^{sj}]^{\Pr(\min(Z_p,L)=j)}$.
Its $k$th ghost equals the $ks$ moment of $\prod_p p^{\min(Z_p,L)}$. For $0<s<\theta_b$, (6) and the uniform majorant in the proof give

$$
\lim_{X\to\infty}\mathbb E_X Y_b^s
=\prod_p\left(1+
\frac{p^s-1}{p^b(p+1)(1-p^{s-1})}\right). \tag{7}
$$

Take limits only for the ghosts whose moments have been justified. The corresponding limiting random variable has finite moments for $0<s<1$ by the same geometric sums. We do not prove convergence of the finite-box moments throughout that larger interval. In particular the **uncapped first moment of $Y_b$** diverges in the limiting law even at one fixed prime. Formula (3) concerns the logarithm.

## 4. Individual curves

### A weak bound with all primes included

Assume $N>1$, let $p_*$ be its least prime divisor, and write $B(N)=3N(\log N)^2+124$. For every such curve,

$$
U_b\le\max\{0,B(N)-\log N-(b-1)\log p_*\}.
$$

Indeed the largest divisor letter $Y_b$ in (5) satisfies $Y_b\operatorname{rad}(Y_b)^{b-1}\mid M/N$ by comparing prime exponents. If $Y_b>1$ the radical is at least $p_*$. Now apply [von Känel, Corollary 6.2](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/tlms/tlu003) to $\log M$. This elementary deduction gives a bound independent of the multiplicities, with growth far above the target. If $N=1$ the sum is empty.

### A stronger bound after three omissions

Order the bad primes by $m_{p_1}\ge m_{p_2}\ge\cdots$, breaking ties arbitrarily. For fewer than four primes the residual sum is empty. Otherwise set $D=p_1p_2p_3p_4$. As $N$ is squarefree, $N=D(N/D)$ is [admissible](https://arxiv.org/pdf/1705.09251#page=14). Apply Héctor Pasten, [Shimura curves and the abc conjecture, Theorem 16.1](https://arxiv.org/pdf/1705.09251#page=65), with the exceptional set of places empty and parameter $4\eta$. It gives, after absorbing the finitely many exceptional curves in a constant,

$$
m_{p_4}^4\le\prod_{i=1}^4m_{p_i}\ll_\eta N^{11/3+4\eta}.
$$

That product is exactly the degree of (5) for the four primes with $b=1$. Consequently

$$
\sum_{j>3}(m_{p_j}-b)_+\log p_j
\le(m_{p_4}-b)_+\log\frac{N}{p_1p_2p_3}
\ll_\eta N^{11/12+\eta}\log N. \tag{8}
$$

When the number of bad primes is even, take $D=N$ in [Theorem 16.4(i)](https://arxiv.org/pdf/1705.09251#page=67). Its complementary factor is one, which is not prime. The analogous product over **all** primes is $\ll_\eta N^{8/3+3\eta}$. Thus after just two omissions the remaining excess is $\ll_\eta N^{8/9+\eta}\log N$ by bounding the third largest multiplicity. Empty sums require no theorem.

Neither estimate controls concentration at the omitted primes. A bound on the degree of a polynomial need not control the size of its letters. The independent input in (8) is Pasten's theorem. No Szpiro inequality or asserted proof of abc is an input here.

## 5. Numerical checks

Each finite row counts **all** semistable reduced models in the indicated invariant box. The boxes are nested. The code uses the right side of (4) for speed and tests the actual degree-nine eñe product separately.

| $X$ | Curves | With $U_6>0$ | Mean $U_6$ | Fraction positive | Largest $Y_6$ | $U_6>\log N$ |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 24 | 5,601 | 27 | 0.0060640 | 0.0048206 | 16 | 0 |
| 40 | 71,968 | 381 | 0.0077303 | 0.0052940 | 128 | 2 |
| 64 | 755,841 | 4,193 | 0.0079272 | 0.0055475 | 8,192 | 13 |
| 96 | 5,735,935 | 31,844 | 0.0078185 | 0.0055517 | 59,049 | 41 |
| Limit | | | 0.0078095 | 0.0055612 | Unbounded |  |

The last column counts curves rather than giving a fraction. It compares $Y_6>N$ by integers. One of the 41 exceptions at $X=96$ is [15.a3](https://www.lmfdb.org/EllipticCurve/Q/15/a/3). For $y^2+xy+y=x^3+x^2-110x-880$ we get $(A,B)=(5281,720559)$, $\Delta=-3^{16}\cdot5$, $N=15$, and $Y_6=3^{10}=59049$. Indeed $M>15^7$. This refutes a zero-constant inequality $M\le N^7$ for all such curves. One curve cannot refute an estimate with an unspecified multiplicative constant.

For (3), truncation at primes $p\le Z$ with $Z\ge2$ an integer misses at most $1/(b Z^b)$ in the probability by the union bound. The missing mean is at most $2Z^{-b}(\log Z/b+1/b^2)$ by comparison with the integral of $2\log x/x^{b+1}$. The script uses $Z=1000$ and floating-point display. These are analytic truncation bounds, not rounding certificates.

Run the [enumerator](excess.py) with `python3 -B excess.py` and the [independent checks](test_excess.py) with `python3 -B -m unittest test_excess test_local_excess`. The checks include all residue pairs for several small prime powers, a separate model enumeration, and finite eñe products by the Euler-factor algorithm. No priority claim is made.

## 6. What this gives for the proposed repair

Outside (1)'s exceptional set with $b=6$ we have $\log M\le(6+\epsilon)\log N$. In the [valuation model](conductor.md) this gives $2\ell\min H(t)\le(6+\epsilon)\log N$ there. The exceptional set depends on $X$ and may contain infinitely many curves as $X$ increases. We have no uniform bound of that strength here. Neither this statistic nor the local obstruction decides IUT III, Corollary 3.12. The hypotheses for identifying the model with the required arithmetic comparison remain separate.

[Proofs of (1)–(3) and (7)](excess_proof.md) · [Local obstruction](local_excess.md) · [Independent audit](AUDIT.md)
