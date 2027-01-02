# What does the reciprocal derivative see?

[Omitted primes](THEOREM.md) · [Failure cases for NLP](DIAGNOSTICS.md) · [Direct checks](calculus.py)

**Ravi Bajaj's question.** What changes if we replace $dx/x$ by $dx/x^2$, then vary the exponent? This is a follow-up to the blind run. Here is one way to make that suggestion into a test with an exact answer.

Set $x=B(T)$ and keep the same factor $-T$ on the derivative. The chain rule gives

$$
G_0(B)=-T\frac{B'}{B},\qquad
G_1(B)=-T\frac{B'}{B^2}=T(B^{-1})'=\frac{G_0(B)}{B}.
$$

The first gives the eñe ghosts. The second differentiates the ordinary reciprocal. Its coefficient in degree $n$ is $n$ **times** the coefficient of $T^n$ in the reciprocal. Changing the function being differentiated changes which inputs can be distinguished at finite precision. We make no ring-map assumption for the new coefficients.

## Two series at 3

Take $H=1-T$. Choose the unique series $B$ with constant term 1 satisfying

$$
B^3=(1-T)^3\frac{1-82T^3}{1-T^3}.
$$

The ordinary logarithmic derivative of this identity gives $g_n(B)=1$ when $3\nmid n$ and $g_{3m}(B)=82^m$. Thus **every original reading agrees with that of $H$ modulo 81**. Both series meet $R(q)$ at every prime except possibly 3. The proof below checks integrality.

Put $U=B/H$. Matching the leading term of $U^3$ gives $U=1-27T^3+O(T^6)$. Taking the reciprocal and multiplying by $H^{-1}$ gives

$$
B^{-1}-H^{-1}=27T^3+27T^4+O(T^5).
$$

Differentiate and multiply by $T$.

$$
G_1(B)-G_1(H)=81T^3+108T^4+O(T^5).
$$

Degree 3 remains tied. **Degree 4 separates the series** since $108\equiv27\bmod81$. The computation uses formal differentiation and ordinary series multiplication.

## The same construction at every prime

Let $p$ be any prime, $L\ge2$, $a=1+p^L$, and

$$
H=1-T,\qquad B^p=H^p\frac{1-aT^p}{1-T^p},\qquad
G_t(B)=-T\frac{B'}{B^{1+t}}=G_0(B) B^{-t}.
$$

We allow $t\in\mathbb Z_p$, including rational numbers with denominator prime to $p$. The binomial powers are integral since each fixed binomial coefficient is a continuous polynomial over $\mathbb Q_p$ taking integral values on the dense set of nonnegative integers. Equivalently for $t\ne0$ the chain rule gives $tG_t(B)=T(B^{-t})'$.

To see integrality directly put $Z=T^p/(1-T^p)$ and $U=B/H=(1-p^LZ)^{1/p}$. The coefficient of $Z^k$ for $k\ge1$ has valuation $(L-1)k-v_p(k!)\ge L-1$ since each $1-ip$ is a unit. Thus $B$ is integral, including at 2. Logarithmic differentiation of the power identity and cancellation give

$$
G_0(B)-G_0(H)=\frac{p^L T^p}{(1-aT^p)(1-T^p)}.
$$

Thus $x_n=1$ for $p\nmid n$ and $x_{pm}=a^m$. For primes $q\ne p$ the formula gives $x_{qn}=x_n^q$ directly. We also have $G_0(B)\equiv G_0(H)\bmod p^L$ in every degree.

Now $U=1-p^{L-1}T^p+O(T^{2p})$ by the power identity. So $U^{-t}=1+t p^{L-1}T^p+O(T^{2p})$. Substituting these terms into

$$
G_t(B)-G_t(H)=H^{-t}\big((G_0(B)-G_0(H))U^{-t}+G_0(H)(U^{-t}-1)\big)
$$

and using $H^{-t}=1+tT+O(T^2)$ and $G_0(H)=T+O(T^2)$ yields

$$
G_t(B)-G_t(H)=p^L T^p+(p+1)t p^{L-1}T^{p+1}+O(T^{p+2}).
$$

For this family, **degree $p+1$ separates the two series modulo $p^L$ exactly when $t$ is a unit**. If $t\in p\mathbb Z_p$, the tie actually persists in **every** degree. Indeed $U^p\equiv1\bmod p^L$ from its defining equation, so $U^{-t}=(U^p)^{-t/p}\equiv1\bmod p^L$. Apply the same product identity. At 3 the fractional choice $t=1/2$ works as well as $t=1$. The all-degree tie for nonunits uses this particular construction.

## What do two readings recover?

There is a simple reconstruction rule for **every** integral series $B$ with $g_1(B)=1$. Both readings start with $T$, so strip off that common factor. The remaining series have constant term 1. By the chain rule,

$$
\frac{G_t(B)/T}{G_0(B)/T}=B^{-t}.
$$

For $t=1$, take the reciprocal. For any unit $t\in\mathbb Z_p^\times$, raise the quotient to $-1/t$ by the integral binomial expansion. Thus knowing both readings through degree $N+1$ modulo $p^L$ recovers every ordinary coefficient through degree $N$ at the **same** precision. This only uses arithmetic on unit series. In particular it requires no division of an individual ghost by its index.

In the [72-term question](KEY.md#precision), let $p=3$, $L=4$, $S=\{2,3\}$ and $t=1$. Here is how much each observation distinguishes.

| Observation modulo 81 | Distinct tuples |
| --- | ---: |
| Original reading through 72 | $3^{49}$ |
| Both readings through 72 | $3^{66}$ |
| Both readings through 73 | $3^{68}$ |
| Ordinary coefficients through 72 | $3^{68}$ |

Indeed, through degree $M$ the pair is equivalent to the ordinary coefficients through $M-1$ together with $g_M$. Reconstruction gives those data, and conversely $G_1=G_0/B$ needs only that prefix of $B$ since $G_0$ starts at degree one. At $M=72$ there are 16 free supported indices below 72, giving $3^{64}$ ordinary prefixes. The last ghost $\lambda_{72}$ must agree with $\lambda_{24}$ modulo 9, leaving $3^2$ possibilities modulo 81, all liftable. At $M=73$ the extra ghost equals 1 by $R(73)$, so the pair recovers precisely the 72 ordinary coefficients. This explains the cost of the single extra degree.
