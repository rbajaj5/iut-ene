# Can the field discriminant and conductor bound the auxiliary height?

**Yes for a chosen representative, with a weak effective bound. No for all representatives.** For an optimal choice in a controlled extension, the height equals the normalized logarithm of the finite minimal discriminant norm divided by the root index. This identifies precisely what a stronger logarithmic estimate would have to prove.

## 1. Inputs and quantifiers

The [Japanese source map](sources.md) links to Mochizuki's lecture notes. Page 4 motivates a local root of order $r=2\ell$. Page 6 gives a rough distortion scale involving the field different and the conductor. Page 17 describes the role of a volume calculation. We introduce the global scalar $t$, the following admissibility condition and all the optimizations below. None is attributed to those pages. Using the final height inequality sketched there as an input to the volume estimate would assume the very control this approach is meant to derive.

Let $E/F$ be a semistable elliptic curve over a number field of degree $n$. All logarithms are natural. Put $D=|\operatorname{disc}(F)|$ and $S$ equal to the finite primes of bad reduction. Keep the two discriminants separate.

| Object | Norm or absolute value | Normalized logarithm |
| --- | --- | --- |
| Field discriminant | $D$ | $d=\log D/n$ |
| Conductor ideal $B=\mathfrak f_{E/F}$ | $N=\mathrm N B$ | $c=\log N/n$ |
| Minimal discriminant ideal $A=\Delta_{\min}(E/F)$ | $M=\mathrm N A$ | $\mu=\log M/n$ |

At a bad prime $\mathfrak p$ the reduction is multiplicative, so the [conductor exponent](https://www.lmfdb.org/knowledge/show/ec.conductor) is one. In a minimal equation $c_4$ is a unit there. Using $j=c_4^3/\Delta$ and the [Tate expansion, §5.3](https://people.math.wisc.edu/~nboston/869.pdf#page=76) after unramified splitting if necessary gives

$$
m_{\mathfrak p}=v_{\mathfrak p}(A)=-v_{\mathfrak p}(j(E))=v_{\mathfrak p}(q_{\mathfrak p})>0,
\qquad
B=\operatorname{rad}(A).
$$

Use integer-normalized valuations. Call $t\in L^\times$ admissible in a finite extension $L/F$ if at **every** $w$ above **every** $\mathfrak p\in S$,

$$
v_w(t)=e(w/\mathfrak p)m_{\mathfrak p}/r. \tag{1}
$$

There are no conditions at other places. In particular poles away from $S$ are allowed. This matches the valuations of local roots. It does not prescribe their unit factors, a Kummer class, a field in advance, or equivariance under the original local Galois group. For $S$ empty take $t=1$ and omit the extension construction.

## 2. What is attainable?

Use the [absolute logarithmic height](height.md) $H(t)=H(1:t)$. For any admissible $t$, the terms from $S$ in the height of $1/t$ give

$$
H(t)=H(1/t)\ge
\frac{1}{[L:\mathbb Q]}\sum_{\mathfrak p\in S}\sum_{w\mid\mathfrak p}
\frac{e(w/\mathfrak p)m_{\mathfrak p}}{r}\log\mathrm Nw
=\frac{\mu}{r}. \tag{2}
$$

The last step uses $\sum_{w\mid\mathfrak p} e_w f_w=[L:F]$.

* **Inside $F$.** Existence is equivalent to $r\mid m_{\mathfrak p}$ for all bad primes. Necessity follows from integrality. For sufficiency apply the [representative lemma](representative.md) to $A^{1/r}$. It gives $H(t)\le\mu/r+d$.
* **In degree at most $r$ over $F$.** Apply the same lemma to $A$ to get $a\in F^\times$ with $H(a)\le\mu+d$ and the required exponents $m_{\mathfrak p}$. Any $t^r=a$ gives $H(t)\le(\mu+d)/r$. For $F=\mathbb Q$ take $a=M$ and equality holds in (2).
* **In a controlled extension.** For $N>1$ take the least positive $J$ such that $4^n N^{2(J-1)}\ge n^n D^2$, and put $R=rJ$. The [extension lemma](ramification.md) constructs an admissible $t$ with $L=F(t)$ satisfying

$$
\boxed{\displaystyle \min_{L,t}H(t)=H(t_{\min})=\frac{\log M}{nr},\quad
[L:F]\le R,\quad
d_L+c_L\le 2(d+c)+\log(R/2).} \tag{3}
$$

Here $d_L,c_L$ use the field $L$ and the curve $E/L$, normalized by $[L:\mathbb Q]$. The minimum is over (1) allowing finite extensions. Both the degree limit and the cost of changing fields are independent of $M$. The construction itself uses the prescribed valuations.

**For every choice**, no upper bound in $n,D,N,r$ holds. On the [fixed curve](fixed_curve.md) even the entire finite divisor stays fixed while multiplication by powers of a unit sends $H(t)$ to infinity. The box cost stays constant. Bounding every $t$ would be stronger than needed.

## 3. An independent effective estimate

An extra arithmetic theorem supplies a bound without using the volume comparison. Apply Rafael von Känel, [On Szpiro's Discriminant Conjecture](https://arxiv.org/pdf/1310.7980#page=8), Theorem 3.3 and the [constants on p. 11](https://arxiv.org/pdf/1310.7980#page=11), with $X=E$. His genus-one discriminant equals $M$ in this case. Substitution into (3) yields

$$
\boxed{\displaystyle H(t_{\min})\le
\frac{5^{(18n)^2}D^5N^{162n}}{nr}.} \tag{4}
$$

For the choice of degree at most $r$, add $d/r$ to (4). For a choice in $F$ when one exists, add $d$. This formula uses the field degree as well as the two norms. One can eliminate even the degree when the absolute field discriminant is available. By the [Minkowski bound used in the representative lemma](representative.md), $D^{1/n}\ge4\pi/9$ for $n\ge2$. Set $n_0=\max(1,\lceil\log D/\log(4\pi/9)\rceil)$. Replacing $n$ by $n_0$ in the numerator of (4) and by one in the denominator weakens it to a bound using only $D,N,r$. This does not give uniform control in terms of the root discriminant alone.

Over $\mathbb Q$, von Känel's [Integral points on moduli schemes of elliptic curves](https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/tlms/tlu003), Corollary 6.2, gives the much smaller explicit bound

$$
H(t_{\min})\le \frac{3N(\log N)^2+124}{r}. \tag{5}
$$

For $N=11$, $M=11$, $r=14$, (5) gives about $22.41$ while the minimum is about $0.1713$. For comparison, [Pasten's 2026 preprint](https://arxiv.org/abs/2609.17390) announces $\log M\ll N$ for semistable curves over $\mathbb Q$, which would give $H(t_{\min})\ll N/r$. Neither (4) nor (5) uses that announcement. None of these bounds is linear in $\log N$.

## 4. What the eñe calculation contributes

Let $S_L$ be the places over $S$, $h=(\ell-1)/2\ge3$, $k\ge1$, and $\gamma_h=(h-1)(2h+5)/6$. By the first-column equality in [the box calculation](height.md), the same sum as in (2) gives

$$
\mathcal E_{S_L}=\frac{\gamma_h k\mu}{r}
=\gamma_h k H(t_{\min}). \tag{6}
$$

Thus multiplying (4) or (5) by $\gamma_h k$ gives an independent upper bound for **this box**. For this calculation take $z=t$ globally. Replacing $z$ locally by any root of the same valuation scales row $i$ of the weighted matrix by $(z/t)^{ki^2}$, a unit. If a larger local field is required, use the corresponding degree normalization. These operations preserve the normalized cost. They need not identify the actual lattices or justify the chosen shear.

There is also a converse to the two-entry inequality. For labels $2\le i<j\le h$, write $r_i=i^2-1$, $g=\gcd(r_i,r_j)$, $a=r_i/g$, $b=r_j/g$, $d_*=r_i(b-1)$. With $c_i=(z/t)^{kr_i}-z^{kr_i}$ and $X=t^{kg}$, the balanced powers of ghost values give

$$
(c_i^b:c_j^a)=((1-X^a)^b:(1-X^b)^a).
$$

The common factor involving $z$ cancels. This particular projective point is global even if only $t$ is global. Divide by $(1-X)^a$ to obtain the pair

$$
\left((1-X^a)^{b-a}\left(\sum_{l=0}^{a-1}X^l\right)^a:
\left(\sum_{l=0}^{b-1}X^l\right)^a\right).
$$

Both degrees are $a(b-1)$. The polynomials have integral coefficients with sums of absolute values at most $2^{b-a}a^a$ and $b^a$, respectively. At finite places the coefficient norms are at most one. Taking heights and using the lower bound from [§2 of the two-entry proof](height.md) yields

$$
-\log C_{a,b}\le H(c_i^b:c_j^a)-k d_* H(t)
\le \log\max(2^{b-a}a^a,b^a). \tag{7}
$$

For labels 2 and 3 this height is $21kH(t)+O(1)$. The ratio recovers the unknown height up to a bounded error. It does not supply the independent arithmetic input, and (7) gives no bound on the affine joint height for arbitrary $z$.

## 5. The remaining logarithmic question

For any fixed slope $b_0>0$ and additive allowance $C$, (3) gives the exact equivalence

$$
r\min H(t)\le b_0(d+c)+C
\quad\Longleftrightarrow\quad
\log M\le b_0\log(DN)+nC. \tag{8}
$$

For $F=\mathbb Q$ and $b_0=6+\varepsilon$ the right side is the classical Szpiro-type bound for this semistable family. No claim is made that (8) is the statement of IUT III, Corollary 3.12. It concerns only finite minimal discriminants. It omits the archimedean part of a modular height.

One can prove a restricted logarithmic bound immediately. If $m_{\mathfrak p}\le b_0$ throughout, then $r\min H(t)\le b_0 c$. More generally put

$$
U=\frac1n\sum_{\mathfrak p\in S}(m_{\mathfrak p}-b_0)_+\log\mathrm N\mathfrak p,
\qquad
V=\frac1n\sum_{\mathfrak p\in S}(b_0-m_{\mathfrak p})_+\log\mathrm N\mathfrak p .
$$

Then $\mu=b_0c+U-V$. The missing estimate is precisely $U\le V+b_0 d+C$. For example, a prime with large multiplicity can be offset by other primes with smaller multiplicities. Merely listing the bad primes loses that information. Neither reexpressing the multiplicities nor recovering the height from (7) proves that estimate.

[Audit questions](AUDIT.md) · [Arithmetic checks](conductor.py) · [Tests](test_conductor.py)
