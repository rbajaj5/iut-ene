# Counting the eñe collision congruences

This proves the statistical results in [the main note](excess.md). The curve family is over $\mathbb Q$ throughout. We use ordinary minimal Weierstrass equations, the Chinese remainder theorem, a uniform integral-point estimate for cubics, and positive divisor sums. The proof is independent of IUT, Szpiro and abc.

## 1. The sample space

Each isomorphism class has a [unique reduced minimal model](https://www.lmfdb.org/knowledge/show/ec.q.minimal_weierstrass_equation)

$$
y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6
$$

with $a_1,a_3\in\{0,1\}$ and $a_2\in\{-1,0,1\}$. Write

$$
\begin{aligned}
b_2&=a_1^2+4a_2,& b_4&=a_1a_3+2a_4,& b_6&=a_3^2+4a_6,\\
A&=b_2^2-24b_4,& B&=-b_2^3+36b_2b_4-216b_6,&
\Delta&=(A^3-B^2)/1728 .
\end{aligned}
$$

The signed discriminant is an integral polynomial, equivalently
$\Delta=-b_2^2 b_8-8b_4^3-27b_6^2+9b_2b_4b_6$ with $b_8=(b_2 b_6-b_4^2)/4$ integral. In particular $\partial\Delta/\partial a_6=B$ and the leading coefficient in $a_6$ is $-432$.

Retain $\Delta\ne0$ and $\gcd(A,\Delta)=1$. This is exactly minimal semistable reduction everywhere. At $p\mid\Delta$, a unit $c_4$ forces minimality and a nodal cubic, and conversely a minimal multiplicative fiber has unit $c_4$. Good reduction of the minimal model means unit discriminant. See [Cremona and Sadek](https://arxiv.org/abs/2003.08454) for local reduction densities and related global sieves. Here the sample uses the twelve reduced prefixes and the specific box $|A|\le X^2,\ |B|\le X^3$.

For each fixed prefix $(a_1,a_2,a_3)$ the possible $A$ form a progression of step 48, and for each $A$ the possible $B$ have step 864. Before exclusions there are

$$
12\left(2X^2/48+O(1)\right)\left(2X^3/864+O(1)\right)
\sim X^5/864
$$

models. For every fixed modulus the free pair $(a_4,a_6)$ is asymptotically uniform in residue classes, by these same interval counts. Each prefix has limiting weight $1/12$. Singular equations contribute $O(X^2)$ since $B^2=A^3$ has at most two solutions per $A$.

## 2. All primes, including 2 and 3

Call the local condition $p\nmid\gcd(A,\Delta)$ acceptance. We count acceptance and the accepted event $p^j\mid\Delta$ for $j\ge1$.

* **At $p\ge5$**, the triangular change from $(a_4,a_6)$ to $(A,B)$ is invertible modulo $p^j$. Rejection occurs exactly at $A=B=0\bmod p$. Accepted solutions of $B^2=A^3\bmod p^j$ are precisely $(A,B)=(t^2,t^3)$ for units $t$, since $t=B/A$. This gives $(1-1/p)p^{-j}$ of all pairs.
* **At 2**, $a_1=1$ makes $A,B$ odd. The polynomial in $a_6$ is affine with unit slope modulo 2 and every root lifts uniquely, so the fraction with $2^j\mid\Delta$ is $2^{-j}$ in this half. If $a_1=0$, $A$ is even and $\Delta\equiv a_3\bmod 2$. Acceptance then requires $a_3=1$, with no bad prime at 2.
* **At 3**, the residue $b_2\bmod 3$ is uniform as $a_2$ varies, independently of $a_1,a_3$. If $b_2$ is a unit, both $A,B$ are units. Again $\Delta$ has one simple root in $a_6$ modulo 3, lifting uniquely. Otherwise $\Delta\equiv-8b_4^3\bmod 3$ and acceptance requires $b_4$ a unit, with conditional probability $2/3$.

Thus the acceptance probability is $1-p^{-2}$ at every prime. For fixed finite prime lists these counts multiply. Indeed the calculation at 3 averaged over $a_2$ is independent of $a_1,a_3$, the calculation at 2 after averaging the free coefficients is independent of $a_2$, and the larger primes have counts independent of the prefix. The free residues across distinct primes are independent in the limit by the Chinese remainder theorem.

To impose all acceptances, discard $A=0$ at cost $O(X^3)$. For $p>Y\ge3$ rejection requires $p\mid A,B$, so $p\le X^2$ and the count is at most

$$
O\left(\sum_{Y<p\le X^2}(X^2/p+1)(X^3/p+1)\right)
=O(X^5/Y+X^3\log(2X)).
$$

Here we can count all integral pairs with bounded prefix multiplicity. Taking $X\to\infty$ first and then $Y\to\infty$ proves that the retained count is asymptotic to $X^5/(864\zeta(2))$. The same error controls any fixed additional conditions. In the retained family the limiting joint tails are independent for fixed distinct primes with

$$
\Pr(m_p\ge j)=\frac{(1-p^{-1})p^{-j}}{1-p^{-2}}
=\frac{p^{1-j}}{p+1},\qquad j\ge1. \tag{9}
$$

This finite-list result alone does not justify a bound on unbounded moments.

## 3. A uniform count for composite moduli

For $1\le T\le X^6$ let $P_X(Q,T)$ denote the fraction of retained models with $Q\mid M$ and $0<M\le T$, where $M=|\Delta|$. Write $\omega(Q)$ for the number of distinct prime factors. For every $\delta>0$,

$$
P_X(Q,T)\ll_\delta 2^{\omega(Q)}
\left(\frac{T^{5/6}}{X^5 Q}+
\min\left\{X^{-3},\,\frac{T X^{-4+\delta}}Q\right\}\right).
\tag{10}
$$

**First count.** Fix the prefix and $A$ and hence $a_4$. For each $p\mid Q$, acceptance forces $A$ to be a unit. Then $B^2\equiv A^3\bmod p$ implies $B$ is a unit. Each permitted root in $a_6$ of $\Delta$ modulo $p$ is simple by the derivative formula. There are at most two, and each lifts uniquely through $v_p(Q)$. Thus we have at most $2^{\omega(Q)}$ permitted classes modulo $Q$.

For fixed $A$, the condition $|A^3-B^2|\le1728T$ cuts out at most two intervals in $B$, hence at most two in $a_6$. Their total length, summed over integral $A$, is $O(T^{5/6})$. Indeed for $|A|\le (3456T)^{1/3}$ the length per $A$ is $O(T^{1/2})$. For larger positive $A$, subtracting the square roots gives $O(T A^{-3/2})$ and the negative range is empty. The progression count in each interval is at most its length divided by $Q$ plus one per class. Summing and dividing by the retained count gives the first term and the $X^{-3}$ alternative.

**Second count.** There are at most $2T/Q$ nonzero signed discriminants to consider. Each fixes the absolutely irreducible cubic

$$
B^2=A^3-1728\Delta .
$$

Indeed a polynomial of odd degree in $A$ cannot be a square in $\mathbb C(A)$. The uniform [Bombieri–Pila bound, as stated and sharpened by Pila on p. 1](https://people.maths.ox.ac.uk/pila/alcurves.pdf#page=1) counts $O(X(\log(2X))^9)$ integral points in the enclosing square of side $2X^3$, independently of $\Delta$. Each point accounts for at most twelve prefixes. Dividing by the retained count gives $O_\delta(T X^{-4+\delta}/Q)$. Combining the counts proves (10). The estimate for small nonempty boxes follows by adjusting the constant.

## 4. Summability and passage to the limit

For $a>0$ and $Q=Q_b(d)=d\,\mathrm{rad}(d)^b$, the series

$$
\sum_{d\ge1} \frac{2^{\omega(d)}d^s}{Q_b(d)^a}
=\prod_p\left(1+\frac{2 p^{s-(b+1)a}}{1-p^{s-a}}\right)
\tag{11}
$$

converges whenever $s<a$ and $(b+1)a-s>1$. This follows directly by summing the powers of one prime. It also applies to $s=0$.

Take $T=X^6$ in (10), which covers all models. For any $0<a<3/5$ choose $\delta>0$ with $(5+\delta)a<3$. Then

$$
\min(X^{-3},X^{2+\delta}/Q)\le X^{-3+(5+\delta)a}Q^{-a}\le Q^{-a}.
$$

For $0<s<\min(3/5,(3b-2)/5)$ choose $a$ sufficiently close to $3/5$ that (11) converges. The first ghost expansion (6) with $0\le J_s(d)\le d^s$ now has a summable majorant independent of $X$. This proves the moment bound, and Markov's inequality proves (2). For $b\ge2$ one obtains the range $0<s<1/2$ without Bombieri–Pila by using $X^{-3}\le Q^{-1/2}$ whenever $Q\mid M$.

For fixed $d$, (9) gives the limiting probability of $Q_b(d)\mid M$ as

$$
\prod_{p^j\parallel d}\frac{p^{1-b-j}}{p+1}.
$$

Dominated convergence in (6), followed by the local geometric sum, gives (7). For the law itself, the probability that a prime $p>Z$ contributes is at most $\Pr_X(Y_b>Z)\ll Z^{-s}$. The cap at a fixed prime can also be removed by (2). This justifies passing from the finite joint law to the full distribution, including the probability of zero. The uniform exponential moment gives uniform integrability of $U_b$. Summing the local tail probabilities over $j\ge1$ with weights $\log p$ proves (3).

## 5. Comparing with the actual conductor

To bound the exceptional fraction, set $d=Y_b$ for each exceptional curve. It is a positive integer and $Q_b(d)\mid M$. Since $d>N^\epsilon$ and $M\le N^b d$, its discriminant satisfies

$$
M\le T_d=\min(X^6,d^\kappa),\qquad \kappa=1+b/\epsilon.
$$

Sum (10) with $Q=Q_b(d)$ and $T=T_d$ over all $d$. Counting more than the exact stratum $Y_b=d$ is an upper bound. For the first term put $D_0=X^{6/\kappa}$ and choose $0<\lambda<\min(1,5\kappa/6)$. Then

$$
T_d^{5/6}/X^5=\min(1,(d/D_0)^{5\kappa/6})
\le (d/D_0)^\lambda.
$$

Apply (11) with $s=\lambda$, $a=1$. We can take $\lambda$ arbitrarily close to the upper endpoint, giving a saving in the exponent of $X$ arbitrarily close to $\min(6/\kappa,5)$.

For the remainder use $T_d\le X^6$ and choose $1/(b+1)<a<1$. The total is bounded by a constant times

$$
X^{-3+(5+\delta)a}
\sum_{d\ge1}2^{\omega(d)}Q_b(d)^{-a}.
$$

This sum is finite by (11) with $s=0$. Choose $a$ close to $1/(b+1)$ and $\delta$ small to obtain any saving below $3-5/(b+1)$. This latter exponent is below 5, so taking the lesser saving proves (1) with the stated $\eta$.

There is no step converting an exceptional proportion to an empty exceptional set. In particular, the theorem supplies no universal additive constant for an individual curve.
