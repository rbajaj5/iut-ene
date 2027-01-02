# When are two readings enough?

[Study](README.md) · [14 prompts](prompts.jsonl) · [42 answers](ANSWERS.md) · [Origins of the questions](SOURCES.md) · [Checks](check_math.py)

These seven arguments concern the mathematical models in the questions. All are independent of any Navier–Stokes blowup claim.

## Trace

[Compare answers](ANSWERS.md#trace). Write $F=x^2f$ and $E=xf+\int_2^x f(u)\,du$. The derivative is $E'=F'/x$. The endpoint and average readings say

$$
\int_1^2 E'(x)\,dx=0,\qquad \int_1^2 (2-x)E'(x)\,dx=0.
$$

The second equality follows by integrating $E(x)-E(1)$ in the opposite order.

**a5j · Yes.** If $E'$ has one sign, its first integral forces it to vanish. With one sign change, choose a separator $r$ between the positive and negative parts, allowing an interval of zeros. Then $(x-r)E'(x)$ has one sign, and its integral vanishes by the two equalities. Continuity forces $E'=0$. In either case $F'=0$, so $F=F(2)=1$.

**j5e · No.** Set $p(x)=6(x-1)^2-6(x-1)+1$ and choose

$$
F(x)=1+\tfrac14\int_2^x u p(u)\,du,\qquad f(x)=F(x)/x^2 .
$$

Here $|p|\le1$, so $F\ge1-3/8>0$. We have $f(2)=1/4$, and $F'$ has two sign changes. Now $E'=p/4$, with $\int_1^2 p=\int_1^2 xp=0$ by integration. Both readings vanish while $F$ varies.

## Mixture

[Compare answers](ANSWERS.md#mixture). Write $x=2e^{-s}$, $d=(\log 2)/2$ and $J_s(a)=\int_0^s e^{au}\,du$. Differentiating the single-exponent trace and using the common starting value gives

$$
H(s)=E(2e^{-s})-1/2=\tfrac12\int(a-1)J_s(a)\,d\mu(a).
$$

The integrands and their derivatives are bounded on the compact parameter rectangle. The two observations bound $|H(d)|$ and $|H(2d)|$ by $\varepsilon$.

**c4s · Yes.** Since $J_{2d}=(1+e^{ad})J_d$, one linear combination removes the first-order ambiguity.

$$
H(2d)-(1+e^d)H(d)=\tfrac12\int (a-1)(e^{ad}-e^d)J_d(a)\,d\mu(a)
\ \ge\ \tfrac{d^2}2\int(a-1)^2\,d\mu(a).
$$

Indeed $J_d\ge d$ and the derivative of $e^{ad}$ in $a$ is at least $d$. The left side is at most $(2+e^d)\varepsilon$. Cauchy–Schwarz gives the claimed square-root bound with $C=\sqrt{2(2+e^d)}/d$.

**q8b · No.** Give equal mass to $1-\delta$ and $1+\delta$ for $0<\delta<1$. The mean absolute deviation is $\delta$. Meanwhile $H(s)=\delta(J_s(1+\delta)-J_s(1-\delta))/4$. For $s\le2d$, $|\partial_a J_s|\le \int_0^{\log2}4u\,du<1$. Thus both errors are at most $\delta^2/2$. Taking $\varepsilon=\delta^2$ rules out any universal linear estimate and proves sharpness of the exponent above.

## Gain

[Compare answers](ANSWERS.md#gain). The common amplitude cancels in the ratio

$$
r(\lambda)=R_2/R_1=(1+\lambda^3)/(1+\lambda^2),\qquad
r'(\lambda)=\lambda(\lambda^3+3\lambda-2)/(1+\lambda^2)^2 .
$$

**z9a · Yes.** On $[3/5,2]$ the cubic factor is increasing and starts at $2/125$. Thus $r'\ge(3/5)(2/125)/25>0$. With $D=\max_j|R_j-R'_j|$, we have
$|r(\lambda)-r(\lambda')|\le(1+|r(\lambda')|)D/R_1\le10D$
since $R_1\ge1$ and $|r|\le9$. The mean value theorem gives a uniform inverse bound even with arbitrarily large amplitudes.

**y7u · No.** On $[1/2,2]$ the derivative changes sign. In fact $r(1/2)=9/10$ and the equation $r(\lambda)=9/10$ factors as $(2\lambda-1)(5\lambda^2-2\lambda-1)=0$. The second positive root $(1+\sqrt6)/5$ is distinct and in range. Choose $c=5/(1+\lambda^2)\ge1$ for each. Both pairs equal $(5,9/2)$.

## Delay

[Compare answers](ANSWERS.md#delay). Let $u=\log\lambda-\log\widetilde\lambda$. Its mean is zero and $D-\widetilde D=u(t+\sqrt2)-u(t)$. At frequency $k\ne0$ the multiplier is $e^{2\pi i k\sqrt2}-1$.

**k3p · Yes.** For $k>0$ let $m$ be the nearest integer to $k\sqrt2$. Then

$$
\delta_k=|k\sqrt2-m|=\frac{|2k^2-m^2|}{k\sqrt2+m}\ge\frac{1}{4k}.
$$

The numerator is a nonzero integer by irrationality, and the denominator is below $4k$. By concavity of sine, $2\sin(\pi\delta_k)\ge4\delta_k$. The same modulus applies at $-k$. The $H^1$ weight therefore compensates for the multiplier, and Parseval gives the estimate with $K=1$.

**b8n · No.** Write $(1+\sqrt2)^j=m_j+k_j\sqrt2$. Then $k_j\to\infty$ and $|m_j-k_j\sqrt2|=1/(m_j+k_j\sqrt2)$. Set both gains and $\widetilde\lambda$ to 1, and take $\lambda=\exp(\cos(2\pi k_j t))$. Positivity, smoothness and both log means are as required. The ratio of the data norm to $\|u\|_2$ is at most
$(1+k_j^2)^{1/4}2\pi/(m_j+k_j\sqrt2)\to0$.
Uniqueness still holds since no nonzero frequency is killed. The instability concerns the uniform estimate.

## Endpoint

[Compare answers](ANSWERS.md#endpoint). The moment matrix in the basis $c,c^3,c^5$ is

$$
\begin{pmatrix}1&7/3&31/5\\3/2&15/4&21/2\end{pmatrix}.
$$

The first two columns have determinant $1/4$. Hence the whole ambiguity is a multiple of $p(c)=25c-24c^3+5c^5$, which both rows annihilate. In particular uniqueness of a value requires only that this one polynomial vanish there.

**w2g · Yes.** At $\xi^2=(12-\sqrt{19})/5$, $5\xi^4-24\xi^2+25=0$. Matching the first two columns gives

$$
h(\xi)=(15\xi-6\xi^3)M_0+(4\xi^3-\tfrac{28}3\xi)M_1 .
$$

It suffices to match those columns because the discrepancy vanishes on the null polynomial as well, and the latter has a nonzero fifth-degree coefficient.

**v3f · No.** At $\xi^2=(12-\sqrt{17})/5$, $p(\xi)=-2\xi/5\ne0$. The zero response and $p$ give the same two readings. Both specified points lie strictly between 1 and 2.

## Spectrum

[Compare answers](ANSWERS.md#spectrum). Define $U(a)=\int_1^2 c^{a-1}\,dc$ and $V(a)=\int_1^2 c^a\,dc$. The two readings of the target are $(3/2,7/3)$.

**d7w · Yes.** The slope $V'(a)/U'(a)$ is the mean of $c$ for density proportional to $c^{a-1}\log c$ on $[1,2]$. Its derivative is the covariance of $c$ and $\log c$ for this density, strictly positive by averaging $(c-d)(\log c-\log d)/2$ over two independent draws. All differentiations are valid by compactness and $U'>0$. With $s=V'(2)/U'(2)$, the function $V-sU$ therefore has a strict unique minimum at 2. For unit amplitude its average equals that minimum. This forces $\mu=\delta_2$.

**m4v · No.** Solve for a combination of the two extreme powers. The function
$h(c)=\tfrac{13}{18}c+\tfrac13 c^3$
has readings $3/2$ and $7/3$ by the first two columns above. Take $A=19/18$ and probabilities $13/19$ and $6/19$ at 1 and 3.


## Launch

[Compare answers](ANSWERS.md#launch). A common parameter must match the entire function, including its values at inverse viscosities that the chosen pair of readings may miss.

**t6r · Yes.** Suppose $g(b)=H(b)-w$ never vanishes on $[0,1]$. For each $b$ there is a point where $g(b)$ is nonzero. Continuity and a finite subcover give finitely many evaluation points $x_1,\dots,x_m$ and $\eta>0$ with

$$
\max_j |g(b)(x_j)|\ge\eta\qquad\text{for every } b .
$$

Choose two functionals independently, each a sum of these evaluations with independent coefficients uniform on $[-1,1]$. They are bounded with norm at most $m$. For a fixed $b$, condition on all but a coefficient attaining the displayed lower bound in the evaluation vector. The chance that one functional takes a value of absolute size at most $r$ on $g(b)$ is at most $r/\eta$. For both, the bound is $(r/\eta)^2$.

Take the mesh $0,1/N,\ldots,1$. If a common zero for these functionals on $g$ exists, then at one mesh point both absolute values are at most $r=m(1+\operatorname{Lip} H)/N$. By the union bound, the probability of this necessary event is at most $(N+1)(r/\eta)^2$, below 1 for sufficiently large $N$. Some pair misses the entire curve, contradicting the premise.

**h2x · No.** Take $w=0$ and use spherical coordinates on the parameter square to set

$$
u=(\sin(\pi b_1)\cos(2\pi b_2),\ \sin(\pi b_1)\sin(2\pi b_2),\ \cos(\pi b_1)),
\qquad H(b)(c)=u_1 c+u_2 c^3+u_3 c^5 .
$$

Bounded derivatives on the square and bounded monomials make this map Lipschitz. It covers all unit coefficient vectors. Every pair of bounded linear functionals gives a two-by-three matrix on these coefficients, whose kernel contains a unit vector. No unit vector gives the zero function, by independence of the monomials.

The dimension threshold here concerns **a Lipschitz family and all pairs of linear observations**. Restrict the allowed measurements or remove the regularity hypothesis and the one-dimensional proof no longer applies as written.
