## File AUDIT.md

# Independent review of the first three multiplicities

## Prompt for Grok

Audit the proposed uniform bounds (top_proof.md) and 41-curve analysis (top_three.md) from scratch. Assume no Szpiro, abc or IUT bound. Give separate verdicts for (T), (P), the explicit fallback, the infinite family and the finite counts. Identify the earliest invalid step, its effect on the exponents and the strongest surviving conclusion. Distinguish a gap from a counterexample. Give exact equation or page numbers for every external input. Use only Japanese originals for statements attributed to Shinichi Mochizuki and German originals for statements attributed to Peter Scholze. Neither is needed here.

1. Derive the ratio polynomial independently. Locate a single letter close to 1, including at 2 and 3. Can it equal 1 or be a nontrivial root of unity? Check the factor of 64 and the normalization of every valuation.
2. Test every splitting case, especially reducible cubics. Verify the field discriminant exponent at a tame transposition, both pullbacks in the split case and the use of the height of the source element.
3. Try to force a dependence on the number of bad primes. Check the use of Pasten, the omitted places, the absolute outside mass, the regulator field, the extra lattice direction, the integral basis and the exponent bound.
4. Check Yu (2013) Theorem 1 against its actual (1.5), (1.6), (1.9), (1.16), (1.20)–(1.24). Test every independent subset, saturation, torsion, ramification and the rank-one exception. Does the residue subgroup estimate survive for dependent inputs? What follows if it fails?
5. Multiply the local costs and account for every epsilon. Distinguish the joint estimate from a bound on each exponent separately. Identify the large-prime case left open. Test the family with three equal exponents, including the strict exception condition and all other bad primes.
6. Reproduce the two box enumerations and compare all rows (exceptions41.csv). Check the different selection rules in the wider catalogue. Passing tests cannot certify a Diophantine estimate.

---

## File top_proof.md

# Bounding products of discriminant multiplicities

**Proposed proof for independent audit.** The argument combines an eñe identity with results of Pasten, von Känel and Yu. It uses no assumed Szpiro inequality, abc estimate or IUT comparison. The new deduction here needs independent review, particularly Sections 3–5. The computations (top_three.md) test finite claims only.

## 1. Statement and consequences

Let $E/\mathbb Q$ be semistable. Use a global minimal integral model, write $A=c_4$, $B=c_6$, signed $\Delta=(A^3-B^2)/1728$, $M=|\Delta|$, and $N=\operatorname{rad}(M)$. For each $p\mid N$ set

$$
m_p=v_p(M),\qquad o_p=m_p\bmod 2,\qquad Q=\prod_{o_q=1}q,\qquad H=N/Q.
$$

Thus $H$ is the product of primes of positive even multiplicity. All constants below are to be uniform in $E,p$ and the number of bad primes. The key claim, for every $\epsilon>0$, is

$$
\boxed{m_p\ll_\epsilon N^\epsilon\sqrt Q\,p^{1-o_p}.} \tag{T}
$$

Order primes $p_i$ by decreasing $m_p$, then increasing prime. Write $m_{(i)}=m_{p_i}$, padding missing multiplicities with zero. For any fixed $k$ distinct bad primes $I$, multiply (T) with tolerance $\epsilon/k$. Each prime of even multiplicity occurs at most once, so

$$
\prod_{p\in I}m_p\ll_{k,\epsilon}N^\epsilon Q^{k/2}
\prod_{\substack{p\in I\\o_p=0}}p
\le N^{1+\epsilon}Q^{k/2-1}
\quad\text{up to the same constant.} \tag{P}
$$

In particular, for the first three positions,

$$
\begin{aligned}
m_{(1)}&\ll_\epsilon N^{1+\epsilon}/\sqrt Q,\\
m_{(1)}m_{(2)}&\ll_\epsilon N^{1+\epsilon},\\
m_{(1)}m_{(2)}m_{(3)}&\ll_\epsilon N^{1+\epsilon}\sqrt Q
\le N^{3/2+\epsilon}.
\end{aligned}
$$

The last two inequalities give $m_{(2)}\ll_\epsilon N^{1/2+\epsilon}$ and $m_{(3)}\ll_\epsilon N^{1/3+\epsilon}Q^{1/6}$. In particular **all but at most one** satisfy the square-root bound. If the first multiplicity is odd, or $p_1\le 7$, (T) gives it for all three. More generally the only possible loss over $\sqrt N$ in (T) comes from a prime of even multiplicity with $p>\sqrt H$.

Consequently

$$
\sum_{i\ge 2}(m_{(i)}-6)_+\log p_i
\ll_\epsilon N^{1/2+\epsilon}\log N,
$$

where the sum runs over actual bad primes. This would strengthen the previous trimmed estimate (excess.md). It leaves a possible large first term. A power of $N$ here is still far from logarithmic control.

**Explicit fallback independent of (T).** Set $L(N)=3N(\log N)^2+124$. By [von Känel, Corollary 6.2](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/tlms/tlu003), $\log M\le L(N)$. Since every bad prime contributes at least once, for $j=1,2,3$ present one has

$$
(m_{(j)}-1)\log(p_1\cdots p_j)
\le \sum_{p\mid N}(m_p-1)\log p
\le L(N)-\log N.
$$

This gives a numerical conductor-only upper bound $1+(L(N)-\log N)/\log d_j$, where $(d_1,d_2,d_3)=(2,6,30)$. No implicit constants from (T) enter this bound.

## 2. An eñe polynomial and a local factor

Suppose $p\mid N$. Semistability makes $A$ a unit at $p$, and $B^2\equiv A^3\bmod p$ makes $B$ a unit too. Let $x_i$ be the roots of $X^3-3AX-2B$ in its splitting field $L$ of degree at most six. For complementary indices put

$$
y_i=(x_j-x_k)^2=12A-3x_i^2,\qquad C=\prod_i y_i=432^2\Delta.
$$

The last equality is the cubic discriminant. Symmetric expansion gives $\sum y_i=18A$ and $\sum_{i<j}y_iy_j=81A^2$. In the repository convention (witt.md) let $[a]=1-aT$. The eñe product multiplies letters, so with ordinary multiplication inside each input,

$$
\begin{aligned}
P &=\prod_i[y_i]=1-18AT+81A^2T^2-CT^3,\\
P^\# &=\prod_i[1/y_i]=1-(81A^2/C)T+(18A/C)T^2-T^3/C,\\
R &= (P\star P^\#)/(1-T)^3=\prod_{i\ne j}[y_i/y_j].
\end{aligned}
$$

The diagonal accounts for exactly three factors. Since $y_i-y_j=3x_k(x_i-x_j)$ and $\prod x_i=2B$,

$$
R(1)=-\frac{\prod_{i<j}(y_i-y_j)^2}{C^2}
=-\frac{3^6(2B)^2}{C}=-\frac{B^2}{64\Delta}.
$$

Thus $v_p(R(1))=-m_p-6v_p(2)$. The point of retaining the factors is that one letter $\xi$ is very close to 1. The value of the whole polynomial does not give the required upper bound.

Fix $w\mid p$ on $L$ and use $v(p)=1$. Label the roots so that $t=v(x_1-x_2)\ge s=v(x_1-x_3)=v(x_2-x_3)$ by the ultrametric inequality. For $u=x_1-x_2$, $z=x_2-x_3$,

$$
u^2+uz+z^2=9A,\qquad
t+2s=v_p(432)+m_p/2.
$$

Thus $s\le v_p(3)$ and $t-s\ge4v_p(2)+m_p/2>0$. The first identity now has a unique lowest term, so $s=v_p(3)$. With $\xi=y_1/y_2=z^2/(u+z)^2$ we obtain

$$
\xi\ne1,\qquad v(1-\xi)\ge t-s\ge m_p/2. \tag{1}
$$

Equality $\xi=1$ would force $x_3=0$, impossible since $B\ne0$. The unique close pair is preserved by the decomposition group at $w$, so that group is trivial or generated by the transposition $\sigma=(12)$. In particular the local degree is at most two. If $\xi$ is a root of unity, the product formula and $h(1-\xi)\le\log 2$ give $v(1-\xi)\log p\le 6\log 2$. This proves (T) in that case. Below $\xi$ is non-torsion and $h$ denotes absolute logarithmic Weil height.

## 3. Use a field of degree at most three for the regulator

Write $\xi=\psi(\lambda)$ where $\psi:K^\times\to L^\times$ is a multiplicative map. The following choice also enforces the unit hypothesis at $w$ for every generator in Section 4.

* When the decomposition group is nontrivial take $K=\mathbb Q(x_1)$, $\lambda=y_1/9$, $\psi(a)=a/\sigma(a)$. This works also for a reducible cubic since the transposition swaps the two nonrational roots in that case.
* When the group is trivial and the cubic is irreducible, take the same $K,\lambda$ and use $\psi(a)=a/\tau(a)$ for any automorphism $\tau$ of $L$ taking $x_1$ to $x_2$. Here $\tau$ need not fix $w$.
* Otherwise the group is trivial and the cubic reducible. Take $K=L$ of degree at most two, $\lambda=\xi$ and $\psi$ the identity.

In the first two cases $y_i/9$ has valuation zero at $w$ for $i=1,2$, including at 3 by the calculation of $s$. In all cases $\lambda$ is a unit at **each** place of $K$ pulled back from $w$ under the embeddings defining $\psi$. Denote these places by $J$.

We claim

$$
|D_K|\ll Q,\qquad h(\lambda)\ll N^2(\log(2N))^2. \tag{2}
$$

For $q>3$ of good reduction the cubic discriminant is a unit. At a bad $q>3$ repeat the local argument at $q$. The sign character is injective on the local group, so the local splitting field is obtained by adjoining $\sqrt{\Delta}$. It is trivial or unramified for even $m_q$, and ramified quadratic for odd $m_q$. In the latter case inertia acts by a single tame transposition. In a cubic root field the local algebra has a linear and a ramified quadratic factor, so its discriminant exponent is one. In degree at most two it is at most one. At 2 and 3 the exponents are absolutely bounded by bounded degree, for example by the local different bound $d\le e-1+e\,v_q(e)$ over the maximal unramified subfield. This proves the first assertion.

For the second use [von Känel, Corollary 6.3 and its proof](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/tlms/tlu003) with the primes dividing $N$ removed from the base. An integral model has height $\le \nu(\log\nu)^2/2$, $\nu=12^3N^2$. Its invariants are fixed polynomials in the coefficients. They differ from the minimal invariants by fourth and sixth powers of a common rational scale. The twelfth power scales the discriminant, so minimality at every prime makes the scale integral. Hence the minimal $A,B$ also have logarithmic size $O(1+\nu(\log\nu)^2)$. A monic polynomial root bound at every embedding bounds $h(x_i)$ accordingly. The same order bounds the heights of $y_i/9$ and $y_1/y_2$. This coarse estimate enters only inside a logarithm below.

## 4. A bounded number of generators even when many primes divide the conductor

Fix $0<\eta\le1/2$. In what follows $Z=\log(2N)$, and powers $Z^{O_\eta(1)}$ have exponents depending only on $\eta$. [Pasten, Theorem 16.5, first inequality](https://arxiv.org/pdf/1705.09251#page=68) with parameter $1/2$ gives $\prod_{q\mid N}m_q\ll N^6$. Therefore $O_\eta(1)$ primes have $m_q>N^\eta$, by taking logs. This is the sole use of that theorem.

Take $S$ to consist of all infinite places of $K$ and all places over $2,3$ and the primes with $m_q>N^\eta$, **then delete $J$**. Denote $s_0=|S|=O_\eta(1)$. Use absolute values incorporating local degrees, so $\log|a|_u=-[K_u:\mathbb Q_q]v(a)\log q$ for $u\mid q$, with squared modulus at a complex place. Set

$$
V=\sum_{u\notin S}\big|\log|\lambda|_u\big|
\ll N^\eta Z. \tag{3}
$$

Indeed the deleted places contribute zero. Away from 2 and 3 the $y_i$ are integral and their product is $C$. Each valuation therefore lies between zero and $m_q$ (zero at good primes), and the absolute difference of two such valuations is at most $m_q$. Sum the local degrees over $q$ and use $\sum_{q\mid N}\log q=\log N$.

Write $R_S$ for the $S$-regulator, $h_K$ for the class number, $R_K$ for the ordinary regulator. By [Bérczes, Evertse and Győry, Lemma 3.5 and (3.8)](https://arxiv.org/pdf/1301.7168#page=9) and (2),

$$
R_S\le h_K R_K\prod_{u\in S_{\rm fin}}\log\mathrm N u
\ll_\eta \sqrt Q\, Z^{O_\eta(1)}.
$$

Here $\mathrm N u$ is the prime ideal norm, at most $\max(3,N)^3$. The field of this regulator is $K$, even if the linear form below uses a larger field.

Consider $\Lambda=\langle\mathcal O_{K,S}^{\times},\lambda\rangle$. If $V=0$, this is just the $S$-unit group. Otherwise every member has a unique form $a=u\lambda^k$ with $u$ an $S$-unit. Embed modulo torsion using

$$
a\longmapsto \left((\log|a|_v)_{v\in S},\,kV\right).
$$

Use a final zero coordinate for $V=0$. Its $\ell^1$ length is exactly $2[K:\mathbb Q]h(a)$, including when the outside valuations have mixed signs. The $S$-unit lattice spans the hyperplane of sum zero in the first $s_0$ coordinates, with covolume $\sqrt{s_0}R_S$ by the minor definition of the regulator. If $V>0$ the distance of the extra vector from that span is

$$
\left(V^2+\frac{1}{s_0}\left(\sum_{v\in S}\log|\lambda|_v\right)^2\right)^{1/2}
\in[V,\sqrt{2}V]
$$

by the product formula. Thus we have a lattice of bounded rank and covolume $\ll_\eta R_S\max(1,V)$ in its span.

We require a genuine basis. In rank $r$ choose a shortest nonzero vector $b$. It is primitive and extends to an integral basis, so orthogonal projection along it gives a lattice with covolume divided by $\|b\|$. Induct on the projected rank and lift its basis, reducing each parallel component modulo $b$ to length at most $\|b\|/2$. Every lift has length at least $\|b\|$, so its length is at most $2/\sqrt3$ times the projected length. The lifted vectors with $b$ form a basis whose product of lengths is at most a rank-dependent constant times the covolume. This includes rank one directly.

Lifting this basis to $\epsilon_i\in\Lambda$ and comparing Euclidean and $\ell^1$ norms yields

$$
\prod_i h(\epsilon_i)\ll_\eta R_S\max(1,V)
\ll_\eta \sqrt Q\,N^\eta Z^{O_\eta(1)}. \tag{4}
$$

Write $\lambda=\zeta\prod_i\epsilon_i^{a_i}$ with $\zeta$ torsion. In orthonormal coordinates on the span, Cramer's rule and Hadamard bound each $|a_i|$ by the length of the vector for $\lambda$ times the product of the other lengths divided by the covolume. By the basis construction this is $\ll_\eta h(\lambda)/h(\epsilon_i)$. Non-torsion heights in degree at most three have a uniform positive lower bound by Northcott. Thus (2) gives $\log\max(3,\max_i |a_i|)\ll_\eta Z$. This coefficient estimate uses the source lattice, before applying $\psi$.

## 5. The residue subgroup in Yu's theorem

Take $F=L$ for odd $p$, $F=L(\zeta_3)$ for $p=2$, and a place $W$ above $w$. Denote its residue degree by $f$ and ramification index by $e$. Both are bounded by $[F:\mathbb Q]\le12$. Put $w_L=|\mu(L)|$, bounded absolutely. With $\alpha_i=\psi(\epsilon_i)$,

$$
\Xi=\xi^{w_L}=\prod_i\alpha_i^{w_L a_i}\ne1,\qquad
\operatorname{ord}_W(\Xi-1)\ge v(\xi-1)\ge m_p/2. \tag{5}
$$

Indeed the geometric sum for the power is integral at $W$, and $\operatorname{ord}_W=e v$. The power kills the image of $\zeta$. Each $\alpha_i$ is a $W$-unit by the deletion of $J$. Drop torsion images (their powered contributions are 1), merge equal generators and drop zero exponents. The remaining $n=O_\eta(1)$ generators have positive rank. Their coefficients $b_i$ satisfy $\log B_*\ll_\eta Z$, where $B_*=\max(3,\max_i|b_i|)$.

Apply **Theorem 1**, specifically (1.24), of [Kunrui Yu, Acta Math. 211 (2013), pp. 319–323](https://doi.org/10.1007/s11511-013-0106-x) ([PDF](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6782-11511_2013_Article_106.pdf#page=5)). Its hypotheses (1.5) and (1.16) hold by the field choice and unit check. This variant allows dependence among the inputs. For a maximal independent subset $\mathfrak b$ minimizing Yu's height product, (1.9), (1.22)–(1.24) imply the coarser bound

$$
\operatorname{ord}_W(\Xi-1)
\ll_\eta
\left(1+\frac{p^f}{\delta(\mathfrak b)}\right)
Z^{O_\eta(1)}\prod_i h(\epsilon_i). \tag{6}
$$

Here the product on the right is over the **original source basis**. To verify the losses, (1.20)–(1.21) use ordinary heights on $\mathfrak b$ and modified heights at most $\max(h(\alpha_i),O_\eta(Z))$ on the other inputs. Use $h(\psi(a))\le2h(a)$ and the degree-three lower bound on each source height, including discarded factors. The last maximum of (1.24) is $O_\eta(Z)$. In (1.9) the degree and number of generators are bounded, $f\log p\ge\log2$, and the second branch of the first maximum costs only a bounded factor. The additive 1 in (6) retains that branch.

It remains to bound the **actual** index factor, uniformly over all choices of $\mathfrak b$. By (1.6), $(p^f-1)/\delta(\mathfrak b)$ is the order of a residue subgroup. Its double bounds $p^f/\delta(\mathfrak b)$.

* For $p=2,3$ the residue field has bounded size. For $p>3$ and trivial decomposition group $f=1$, the order is at most $p-1$ and $m_p$ is even by Section 3.
* Otherwise $p>3$, $F=L$, and $\sigma$ generates the local group. Each input satisfies $\alpha_i\sigma(\alpha_i)=1$. In rank one Yu uses the residue of the independent input itself. In higher rank he uses a root of unity and saturated generators $\theta$. By the property preceding (1.6) each such $\theta$ has some positive power in the group generated by the independent inputs and a root of unity. Thus $\theta\sigma(\theta)$ is a root of unity in $L$, of order dividing $w_L$. This statement also holds for the root of unity and for rank one.
* If $m_p$ is odd, the local extension is ramified quadratic and $\sigma$ acts trivially on residues. All these residue generators satisfy $x^{2w_L}=1$. If $m_p$ is even, the extension is unramified quadratic and $\sigma$ induces $p$-Frobenius, so they satisfy $x^{(p+1)w_L}=1$. The whole subgroup satisfies the same equation and its order is bounded by the exponent of that equation.

In every case $1+p^f/\delta(\mathfrak b)\ll p^{1-o_p}$. Substitution of (4) in (6), followed by (5), gives

$$
m_p\ll_\eta p^{1-o_p}\sqrt Q\,N^\eta Z^{O_\eta(1)}.
$$

Taking $\eta=\min(\epsilon/2,1/2)$ and absorbing the fixed logarithmic power proves the proposed (T).

**Limit of the method.** The residue group can still cost order $p$ at an even multiplicity. When $p$ accounts for most of $H$, (T) allows a first term as large as $N^{1+\epsilon}/\sqrt Q$. Neither multiplication in (P) nor evaluating $R(1)$ removes this loss. No logarithmic volume estimate follows here.

---

## File top_three.md

# What the 41 exceptional curves tell us

The proposed proof (top_proof.md) gives a uniform bound depending on the conductor, with no Szpiro hypothesis. A constant upper bound for any of the three largest multiplicities is impossible, even if attention is restricted to curves passing the same exception test as these 41.

## Which curves are exceptional?

For semistable $E/\mathbb Q$ write $M=|\Delta_{\min}|$, $N=\operatorname{rad}(M)$, $m_p=v_p(M)$, $Y_6=\prod_{p\mid N}p^{(m_p-6)_+}$. Order by **exponent**, breaking ties by smaller prime, and pad absent ranks with zeros. The earlier experiment (excess.md) uses $|c_4|\le96^2$, $|c_6|\le96^3$ and the strict inequality $Y_6>N$. The ordering does not use $m_p\log p$.

Both enumerators find 5,735,935 classes, 31,844 with $Y_6>1$ and **41 with $Y_6>N$**. The 41 rows (exceptions41.csv) give signed discriminants, reduced coefficients, Cremona labels, the first three pairs, full factorization of $M$, the product $Q$ of odd-multiplicity primes and the reduced fraction $R(1)$ from Section 2 (top_proof.md).

| Rank | Maximum in this box among exceptions | All attaining labels |
|---|---:|---|
| First | 19 | 118d1, 670d1 |
| Second | 5 | 66c2, 78a1 |
| Third | 2 | 66c2, 930o1 |

Exactly 20, 17 and 4 rows have two, three and four bad primes respectively. The largest multiplicity occurs at 2 in 29 rows, at 3 in nine, at 5 in two and at 7 in one. Ten largest multiplicities are odd and 31 even. **Every row has exactly one exponent above six**, so $Y_6=p_1^{m_{(1)}-6}$. This makes the excess divisor polynomial of equation (5) (excess.md) a single local product in every row. The ratio polynomial in the new proof retains information at the other primes as well.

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

The three maxima in the last row occur on different curves. The following witnesses are also checked directly from their coefficients in the tests (test_top_three.py).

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

The strict inequality follows already at $k=2$ and persists. Hence every member is exceptional, and the top three grow unboundedly together. Moreover $\log Y_{\rm top}\ge(9/2)\log N-O(1)$, and $N\to\infty$ by the explicit discriminant bound in Section 1 (top_proof.md) since $M\to\infty$. Even a bound $\log Y_{\rm top}\le c\log N+O(1)$ with $c<9/2$ is impossible. This does not contradict a conjecture for $\log M-6\log N$, which also counts deficits.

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

Python (top_three.py) starts with the invariant congruences and performs exact eñe products on the 41 rows. C++ (verify_41.cpp) loops over Weierstrass coefficients and uses the discriminant polynomial in the $b_i$. A successful comparison prints no differences. The final command checks only the stored block statistics (catalogue.json). To repeat the wider scan, pass the pinned checkout's `allcurves` directory to the scanner (catalogue.mjs).

~~~sh
git clone https://github.com/JohnCremona/ecdata.git /tmp/iut-ecdata
git -C /tmp/iut-ecdata checkout 6fedd3ab463a70e52061ebc0b04832ad19fd2e01
node catalogue.mjs /tmp/iut-ecdata/allcurves
~~~

The external data are needed only for the wider scan and Cremona label cross-check. The proofs and the two box enumerators use no table of curves.

---

## File exceptions41.csv

~~~csv
c4,c6,delta,N,Y6,a1,a2,a3,a4,a6,cremona,p1,m1,p2,m2,p3,m3,factorization,Q,R1_num,R1_den
8185,742643,-1835008,14,4096,1,0,1,-171,-874,14a3,2,18,7,1,0,0,2^18*7^1,7,551518625449,117440512
-1679,36631,-3515625,15,25,1,1,1,35,-28,15a4,5,8,3,2,0,0,3^2*5^8,1,1341830161,225000000
5281,720559,-215233605,15,59049,1,1,1,-110,-880,15a6,3,16,5,1,0,0,3^16*5^1,5,519205272481,13774950720
1633,185039,-17294403,21,49,1,0,0,-34,-217,21a6,7,8,3,1,0,0,3^1*7^8,3,34239431521,1106841792
649,54107,-1536000,30,64,1,0,1,-14,-64,30a3,2,12,5,3,3,1,2^12*3^1*5^3,15,2927567449,98304000
3289,162467,5314410,30,729,1,0,1,-69,-194,30a4,3,12,2,1,5,1,2^1*3^12*5^1,10,-26395526089,340122240
-2087,-31805,-5845851,33,729,1,1,0,44,55,33a4,3,12,11,1,0,0,3^12*11^1,11,1011558025,374134464
6304,523592,-13671875,35,125,0,1,1,-131,-650,35a2,5,9,7,1,0,0,5^9*7^1,35,4283571601,13671875
-944,33128,-1121931,57,81,0,1,1,20,-32,57c1,3,10,19,1,0,0,3^10*19^1,19,17147881,1121931
-5519,-476425,-228637728,66,81,1,0,0,115,561,66c2,3,10,2,5,11,2,2^5*3^10*11^2,2,226980780625,14632814592
937,-598805,-207028224,78,1024,1,1,0,-19,685,78a1,2,16,3,5,13,1,2^16*3^5*13^1,39,358567428025,13249806336
-2663,185923,-30932992,118,8192,1,1,0,56,-192,118d1,2,19,59,1,0,0,2^19*59^1,118,34567361929,1979711488
2137,-85085,1458176,178,256,1,1,0,-44,80,178b1,2,14,89,1,0,0,2^14*89^1,89,-7239457225,93323264
4009,288811,-10983114,186,243,1,1,0,-83,-369,186a1,3,11,2,1,31,1,2^1*3^11*31^1,186,83411793721,702919296
-183,151227,-13238272,202,2048,1,-1,0,4,-176,202a1,2,17,101,1,0,0,2^17*101^1,202,22869605529,847249408
-815,-148697,-13108878,222,243,1,1,1,17,179,222b1,3,11,2,1,37,1,2^1*3^11*37^1,222,22110797809,838968192
2881,-18145,13647872,238,256,1,0,0,-60,16,238a1,2,14,7,2,17,1,2^14*7^2*17^1,17,-329241025,873463808
-6791,-104525,-187564032,318,2048,1,1,0,142,180,318e1,2,17,3,3,53,1,2^17*3^3*53^1,318,10925475625,12004098048
-2615,-150533,-23461888,358,2048,1,1,0,55,197,358a1,2,17,179,1,0,0,2^17*179^1,358,22660184089,1501560832
3841,-292481,-16711680,510,1024,1,1,1,-80,305,510e1,2,16,3,1,5,1,2^16*3^1*5^1*17^1,255,85545135361,1069547520
4353,231039,16842752,514,1024,1,-1,1,-91,-245,514a1,2,16,257,1,0,0,2^16*257^1,257,-53379019521,1077936128
5785,-828701,-285383817,537,2187,1,1,0,-120,909,537a1,3,13,179,1,0,0,3^13*179^1,537,686745347401,18264564288
865,-365201,-76808192,586,4096,1,1,1,-18,415,586b1,2,18,293,1,0,0,2^18*293^1,293,133371770401,4915724288
-6743,692459,-454913496,642,729,1,0,1,140,-790,642b1,3,12,2,3,107,1,2^3*3^12*107^1,214,479499466681,29114463744
-1559,183563,-21692416,662,1024,1,0,1,32,-210,662a1,2,16,331,1,0,0,2^16*331^1,331,33695374969,1388314624
-2111,542303,-175636480,670,8192,1,0,0,44,-624,670d1,2,19,5,1,67,1,2^19*5^1*67^1,670,294092543809,11240734720
1401,554931,-176619520,770,1024,1,-1,0,-29,-635,770e1,2,16,7,2,5,1,2^16*5^1*7^2*11^1,55,307948414761,11303649280
-2255,410327,-104071168,794,4096,1,0,0,47,-471,794d1,2,18,397,1,0,0,2^18*397^1,397,168368246929,6660554752
5401,98819,85524480,870,1024,1,0,1,-113,-124,870d1,2,16,3,2,5,1,2^16*3^2*5^1*29^1,145,-9765194761,5473566720
-2879,875231,-457113600,930,1024,1,0,0,60,-1008,930o1,2,16,3,2,5,2,2^16*3^2*5^2*31^1,31,766029303361,29255270400
8593,-649657,122945536,938,4096,1,0,0,-179,737,938d1,2,18,7,1,67,1,2^18*7^1*67^1,469,-422054217649,7868514304
433,-493289,-140771328,1074,4096,1,1,1,-9,567,1074f1,2,18,3,1,179,1,2^18*3^1*179^1,537,243334037521,9009364992
465,381159,-84017152,1282,2048,1,-1,1,-10,-439,1282a1,2,17,641,1,0,0,2^17*641^1,1282,145282183281,5377097728
8913,-617625,189005824,1442,4096,1,-1,1,-186,761,1442e1,2,18,7,1,103,1,2^18*7^1*103^1,721,-381460640625,12096372736
7465,-863317,-190578688,1454,4096,1,0,1,-156,986,1454a1,2,18,727,1,0,0,2^18*727^1,727,745316242489,12197036032
1081,693523,-277610496,2118,4096,1,1,0,-22,-812,2118a1,2,18,3,1,353,1,2^18*3^1*353^1,1059,480974151529,17767071744
9121,369935,359923712,2746,4096,1,0,0,-190,-444,2746c1,2,18,1373,1,0,0,2^18*1373^1,1373,-136851904225,23035117568
-8351,-212113,-363069440,2770,4096,1,0,0,174,260,2770b1,2,18,5,1,277,1,2^18*5^1*277^1,1385,44991924769,23236444160
-7055,-612361,-420216832,3206,4096,1,0,0,147,721,3206f1,2,18,7,1,229,1,2^18*7^1*229^1,1603,374985994321,26893877248
1753,-856349,-421265408,3214,4096,1,1,0,-36,976,3214a1,2,18,1607,1,0,0,2^18*1607^1,1607,733333609801,26960986112
-1535,-882433,-452722688,3454,4096,1,0,0,32,1024,3454e1,2,18,11,1,157,1,2^18*11^1*157^1,1727,778687999489,28974252032
~~~
