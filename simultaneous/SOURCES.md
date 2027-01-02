# Which constraints come from the paper?

[Study](README.md) · [Mathematical solutions](KEY.md) · [Previous linear recovery calculation](../two-readings/ALPOGE.md)

## The two failed witnesses

We took the coefficient triples directly from Luna's [R19](https://github.com/rbajaj5/iut-ene/blob/07fee4fbb17f98f8788af4951102e7a5721290b3/two-readings/ANSWERS.md#v3f) and [R24](https://github.com/rbajaj5/iut-ene/blob/07fee4fbb17f98f8788af4951102e7a5721290b3/two-readings/ANSWERS.md#w2g). R19 made an addition error. R24 used the wrong second row. The first moments vanish. The second moments, computed with the correct row, are $-24$ and $1441/20$. The [blend](KEY.md#blend) and [repair](KEY.md#repair) pairs ask for two ways to turn those failures into valid joint witnesses. The [compression](KEY.md#compression) pair uses the same integrals on a vector of three constraints.

## What Alpöge and Buckmaster require

The reference is Levent Alpöge and Tristan Buckmaster, [Finite-time blow-up for the Navier–Stokes equations](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf), January 1, 2027. Page numbers refer to that edition. The problems use its equations and quantifiers. All small matrices, budgets, caps, parameter choices and artificial measurement errors in the prompts are ours. None are extracted numerical certificate entries.

### The projected equation and the constraints

[Equations (7.11)–(7.12), p. 33](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf#page=33) define $\ell_i(v)=\langle\nabla v,\Xi_i\rangle_H$ and impose the vector equation $\ell(v)=\bar\ell(\alpha)$ alongside an equation modulo gradients. [Proposition 7.8, p. 41](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf#page=41) gives a bijection for the **linear** problem at fixed parameters,

$$
(v,\beta)\longmapsto\left(P(T_Sv+C_\alpha v+\textstyle\sum_i\beta_i b_i),\,\ell(v)\right).
$$

Our compression question retains the projected component. Surjectivity realizes a putative nonzero hidden vector as a legitimate linear output. We assume $n\ge3$ only for this question and add an exact sum constraint. We do not infer the certificate's value of $n$. The zero reports in this modified instrument are weaker than imposing the original vector exactly.

### Every linear combination

[Appendix B.1, (B.10), pp. 53–54](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf#page=53) specifies $\bar\ell\equiv0$ and, for nonempty $J$, gives

$$
\left\|\sum_i x_i(\Xi_i-\nabla\Phi_i)\right\|_H\le c_\Xi\|x\|_2\qquad\text{for every }x.
$$

[Appendix C.4, p. 77](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf#page=77) explains the rounding of polynomial coefficients. The [fields pair](KEY.md#fields) writes $Z_i$ for the surrogate and $D_i$ for its error. It asks how small $c_\Xi^2$ can be when the same two errors cancel four prescribed pairings. We allow arbitrary Hilbert space corrections. The paper bounds the errors of fields already constructed.

### Every representative

[Equation (7.33), pp. 35–36](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf#page=35) requires the adjoint estimate for **every** representative $F$ with the required projection. Taking $v=0$ shows that the test field must annihilate gradients. The [representatives pair](KEY.md#representatives) deliberately weakens the quantifier to **some** representative per parameter and then asks for Lipschitz dependence. The kernel of the finite projection plays the role of gradients. The paper does not require this selection argument.

### One budget and one force

[Equation (7.14), p. 33](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf#page=33) combines $\|v\|_w^2$ and $\omega^2|\beta|^2$. [Equations (7.32)–(7.35), p. 35](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf#page=35) and the proof of (7.61) combine a constant, linear and quadratic errors, and a term linear in the **same** $\beta$. The [budget pair](KEY.md#budget) sets $x=\|v\|_w$, $\omega=2$ and $2\varepsilon=1$ in this budget. It optimizes a two-coordinate Euclidean error under independent scalar allowances. The original proof uses sufficient coordinate bounds for indices in $J$ and a joint bound for the complement.

[Equations (7.29)–(7.30), p. 35](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf#page=35) use $f=\beta^a(\alpha)+\beta$, $D=\operatorname{diag}(d_j)$ and $\alpha'=\alpha-D^{-1}V^Tf$. [Proposition 7.10 and (7.61), pp. 43–45](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf#page=43) put $\alpha'$ inside $K$ at the projected fixed point. This is why the nearest-point projection can be dropped there. Our [projection pair](KEY.md#projection) specializes the geometry to $J=\varnothing$ in dimension two, imposes two oblique bounds everywhere and asks whether they suffice. We supply a continuous force as input. The paper obtains the force through a coupled fixed-point argument.

These are tests of mathematical language and deduction. They do not verify or refute the blowup claim. The [previous source check](../two-readings/ALPOGE.md#verification-boundary) describes what was verified separately.
