# What the odd primes leave free

[Question and three answers](ANSWERS.md#t2u) · [Original key](KEY.md#witt) · [Conventions](../witt.md) · [Exact checks](check_math.py)

**Follow-up after grading.** All three models answered the odd-prime question correctly and produced different second ghosts. Here is a classification suggested by those answers. It was not supplied to the models or used as a scoring requirement. It concerns the stated big Witt ring over $\mathbb Z_3$.

## One choice at each power of two

Set $B=C_1\oplus[27]$. Each admissible family has the form

$$
C_k=B^{\star k}\ominus[27^k],\qquad B^{\star0}=[1].
$$

For each $e\ge1$ choose **any** $\lambda_e\in\mathbb Z_3$, independently, and put $\lambda_0=1$. The exact parameterization is

$$
g_{2^e m}(B)=\lambda_e^m \quad(m\text{ odd and positive}).
$$

Thus one element $B$ generates a common rule across all degrees, even though infinitely many independent choices remain in its ghosts.

| Answer | $\lambda_e$ for $e\ge1$ | $g_2(C_1)$ |
| --- | --- | ---: |
| [R23](ANSWERS.md#t2u) | $0$ | $-729$ |
| [R16](ANSWERS.md#t2u) | $-1$ | $-730$ |
| [R24](ANSWERS.md#t2u) | $2^{2^e}$ | $-725$ |
| Reference shear | $1$ | $-728$ |

## Why these are all the choices

Write $D_k=C_k\oplus[27^k]$. Then $Y_k=[3^k]\star D_k$, and $D_0=[1]$. At each ghost $n$, the product law for $Y$ lets us cancel the nonzero scalar $3^{(a+b)n}$ in $\mathbb Z_3$. We obtain $D_{a+b}=D_a\star D_b$ by ghost injectivity. This gives the displayed formula with $B=D_1$.

The first ghost requires $g_1(B)=1$. For every odd prime $p$ the Frobenius identity is equivalent to $F_p B=B^{\star p}$, or $g_{pn}(B)=g_n(B)^p$. Iterating over the prime factors of the odd part of $n$ gives the stated parameterization with $\lambda_e=g_{2^e}(B)$. Conversely these equalities give the required Frobenius identities, initial value, first ghosts and all packet products, provided such a $B$ exists integrally.

## Why every choice is integral

Use ordinary power series products and powers in

$$
B(T)=\prod_{e\ge0}
\left(\frac{1-\lambda_e T^{2^e}}{1+\lambda_e T^{2^e}}\right)^{1/2^{e+1}}.
$$

Each factor has a unique root with constant term one. To solve for its coefficient in degree $j>0$, subtract terms involving the earlier coefficients and divide by $2^{e+1}$, a unit in $\mathbb Z_3$. The factor starts with $1+O(T^{2^e})$, so each coefficient of the product uses finitely many factors.

Put $d=2^e$. In $-TB'(T)/B(T)$ the contribution of this factor at index $dm$ is

$$
\frac{d}{2d}\bigl(\lambda_e^m-(-\lambda_e)^m\bigr).
$$

It vanishes away from multiples of $d$, and also when $m$ is even. At every positive index exactly one factor can contribute. This proves existence with the prescribed ghosts. Injectivity gives uniqueness.

Adding $F_2(C_k)=C_{2k}$ forces $\lambda_{e+1}=\lambda_e^2$ for each $e$. Starting at 1 fixes the entire sequence. This explains why changing *odd prime* to *prime* reverses the answer.

This is a local algebra calculation. It gives no arithmetic identification with the theta link or global volume bound.
