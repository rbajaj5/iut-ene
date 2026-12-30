# A global representative with prescribed valuations

Let $F$ be a number field of degree $n$ and absolute discriminant $D_F$. Put $\delta=D_F^{1/n}$ and $M(I)=\log\mathrm N(I)/n$ for any nonzero fractional ideal. Fix a nonempty finite set $S$ of finite primes and positive integers $m_{\mathfrak p}$. Write

$$
A=\prod_{\mathfrak p\in S}\mathfrak p^{m_{\mathfrak p}},
\qquad B=\operatorname{rad}(A)=\prod_{\mathfrak p\in S}\mathfrak p,
\qquad \Delta=M(A)-M(B).
$$

We seek $a\in F^\times$ with $v_{\mathfrak p}(a)=m_{\mathfrak p}$ on $S$, using integer-normalized valuations. We allow poles elsewhere. For the absolute logarithmic Weil height,

$$
\boxed{\displaystyle
0\le \min_a H(1:a)-M(A)
\le \frac12\log\!\left(1+\frac{\delta^2}{4}e^{-2\Delta}\right).}
\tag{1}
$$

The upper bound holds with any prescribed nonzero leading residue of $1/a$ at each selected prime. The excess is at most $\log\delta$ for every field, and vanishes if $\Delta\ge\log(\sqrt n\,\delta/2)$. For $S$ empty take $a=1$.

## The generator class

Set $x=1/a$. By the product formula $H(1:a)=H(1:x)$. The finite contributions of $x$ at $S$ already total $M(A)$, giving the lower bound. The minimum exists because bounded height in $F$ bounds the norm of the denominator ideal and all archimedean coordinates. There are finitely many ideals of bounded norm, and a bounded region meets each corresponding fractional ideal lattice in finitely many points.

The Chinese remainder theorem on $A^{-1}/BA^{-1}$ selects $x_0\in A^{-1}$ with any nonzero image in each local quotient

$$
\mathfrak p^{-m_{\mathfrak p}}O_{F,\mathfrak p}
\big/
\mathfrak p^{1-m_{\mathfrak p}}O_{F,\mathfrak p}.
$$

Every $x\in x_0+J$ with $J=BA^{-1}$ has exactly the required negative valuations and is integral away from $S$. Equivalently, each such $x$ generates $A^{-1}/O_F$ as an $O_F/A$-module. If one fixes a particular generator **class** in this latter quotient, use $J=O_F$ instead. That version retains (1) with $\Delta$ replaced by zero in the upper bound. In either case the exact excess for the chosen $x$ is

$$
H(1:a)-M(A)=\frac1n\sum_{\sigma:F\hookrightarrow\mathbb C}\log^+|\sigma(x)|.
\tag{2}
$$

Both embeddings of each complex pair appear here. In particular this construction does not require $A$ to be principal.

## Bounding the archimedean contribution

Use the Euclidean embedding space $\mathbb R^{r_1}\times\mathbb C^{r_2}$ with $\|y\|^2=\sum_\sigma |y_\sigma|^2$, counting each complex coordinate twice. The lattice dual to $J$ for this inner product is the coordinatewise conjugate of the embedded ideal $\mathfrak D_F^{-1}J^{-1}$. Indeed conjugating the second argument converts the inner product to the trace pairing, whose integral dual of $O_F$ is the codifferent $\mathfrak D_F^{-1}$.

For every nonzero $y\in\mathfrak D_F^{-1}J^{-1}$ the principal ideal $(y)$ is contained in that fractional ideal. Hence $|N_{F/\mathbb Q}(y)|\ge1/(D_F\mathrm N(J))$. The arithmetic-geometric mean inequality gives the shortest nonzero dual length

$$
\lambda_1(J^*)\ge\sqrt n\,\delta^{-1}\exp(-M(J)).
$$

The Euclidean covering radius satisfies $\rho(J)\lambda_1(J^*)\le n/2$, as proved below. The coset therefore contains an $x$ with

$$
\frac{\|x\|^2}{n}\le \frac{\delta^2}{4}\exp(2M(J)).
$$

For $J=BA^{-1}$ we have $M(J)=-\Delta$. Apply $\log^+u\le\frac12\log(1+u^2)$ and concavity of the logarithm to (2) to obtain (1). If $\sqrt n\,\delta e^{-\Delta}/2\le1$, then this representative has every archimedean absolute value at most one, proving exact attainment.

For the uniform simplification, $F=\mathbb Q$ admits $a=\mathrm N(A)$. For $n\ge2$, the classical Minkowski discriminant bound gives

$$
\sqrt{D_F}\ge(\pi/4)^{r_2}\frac{n^n}{n!},
\qquad
\delta\ge\frac{\pi}{4}\left(\frac{2n}{n+1}\right)^2
\ge\frac{4\pi}{9}>\frac2{\sqrt3}.
$$

The middle inequality uses the arithmetic mean of $1,\ldots,n$. Thus $1+\delta^2/4\le\delta^2$ and the excess in (1) is at most $\log\delta$.

## The Euclidean bound

Here is a short Poisson summation proof for completeness. Let $\Lambda\subset\mathbb R^n$ be a full lattice and $\lambda=\lambda_1(\Lambda^*)$. In dimension one the covering radius is exactly $1/(2\lambda)$. For $n\ge2$ set $s=\sqrt n/\lambda$. The number of dual points with lengths in $[j\lambda,(j+1)\lambda)$ is at most $(2j+3)^n$ by packing open balls of radius $\lambda/2$. Consequently, for $c=1,2$,

$$
\sum_{0\ne y\in\Lambda^*}e^{-\pi c s^2\|y\|^2}
\le\left(\sum_{j\ge1}(2j+3)e^{-\pi c j^2}\right)^n .
$$

The parenthesis is less than $1/4$ for $c=1$ and less than $1/100$ for $c=2$. For instance use $j^2\ge1+3(j-1)$ and sum the geometric series and its first moment.

For a translate $L$ of $\Lambda$, let $R$ be its distance from zero. Gaussian Poisson summation at widths $s$ and $\sqrt2s$ bounds the translated sums using the two dual tails. Comparing summands gives

$$
(1-4^{-n})\frac{s^n}{\det\Lambda}
\le\sum_{x\in L}e^{-\pi\|x\|^2/s^2}
\le e^{-\pi R^2/(2s^2)}(1+100^{-n})\frac{(\sqrt2s)^n}{\det\Lambda}.
$$

It follows that

$$
\frac{\lambda^2 R^2}{n^2}
\le\frac1\pi\left(\log2+\frac2n\log\frac{1+100^{-n}}{1-4^{-n}}\right)<\frac14,
$$

where the last expression is largest at $n=2$. Taking the supremum proves the stated bound.

## What the estimate controls

If an integral ideal $\mathfrak f$ is divisible by every prime in $S$, then $M(B)\le M(\mathfrak f)$. One may weaken (1) by replacing $\Delta$ with $\max(0,M(A)-M(\mathfrak f))$. The improvement over the uniform bound comes from the multiplicities beyond the first at the selected primes.

This controls only the excess above the prescribed mass. Already over $\mathbb Q$, $A=(p^m)$ has constant prime support and $M(A)=m\log p$. The representative can have zero excess while its height tends to infinity. No bound on $M(A)$ by a discriminant and a radical follows. Nor does the construction impose a canonical or Galois-invariant choice of a generator. Any additional restrictions on $a$, including integrality everywhere or a prescribed extension in which to take its roots, require separate justification.
