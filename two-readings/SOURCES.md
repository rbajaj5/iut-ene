# From three calculations to seven pairs

[Study](README.md) · [Worked key](KEY.md) · [Alpöge–Buckmaster comparison](ALPOGE.md)

The three starting points are in [OpenAI's December 31 release, family 388](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/history.md#december-31-2026). The December 28 manuscripts describe a sequence of constructions in the unforced three-dimensional Navier–Stokes equations. The questions here change their assumptions deliberately. **Every question is a self-contained mathematical problem.** No answer requires the blowup claims to hold.

## 1. A cancellation in a shear

In [Paper III, §8.3](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-III-Pressure-feedback-in-a-viscous-shear-flow-December-28-2026/build/main.tex#L5231-L5259), fix the angle $\phi$ and write $b=t\cos\phi-1$, $x=1+b^2$, $v=e_1+b e_2$. The smaller stress is $\chi^2 vv^\top/x^2$. The correction to its second diagonal entry is particularly simple, since

$$
2\cos\phi\,s_{21}\,dt=\chi^2\frac{dx}{x^2},
\qquad \int_2^x \frac{du}{u^2}=\frac12-\frac1x.
$$

The change in coarse stress has trace $\chi^2/2$ even though it can have both positive and negative eigenvalues. The sign statement concerns the **change**.

**Our modification.** Replace $1/x^2$ by $f(x)$ and retain the same integral rule. After removing the common factor, $E(x)=xf(x)+\int_2^x f(u)\,du$. The complete constant-trace requirement singles out the inverse square by $E'=(x^2 f)'/x$. This is the [reciprocal derivative idea](../frobenius-pairs/CALCULUS.md) in a different calculation.

* [Trace](KEY.md#trace) replaces the complete identity by two scalar tests. How much oscillation in the derivative can those tests rule out?
* [Mixture](KEY.md#mixture) allows a distribution of exponents. How closely must it concentrate near the inverse square when both observations have a small error?

We do not assume that every modified stress is produced by the fluid equations.

## 2. An unknown amplitude

In [Paper IV, §11.3](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-IV-Stability-of-a-self-sustaining-cascade-December-28-2026/build/main.tex#L7199-L7265) the motivating scalar readings are $c\lambda$ and $c\lambda^2$. At $\lambda=1$ the difference of their first variations is $c\,\delta\lambda$. This eliminates changes in the incoming amplitude. The [actual estimate](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-IV-Stability-of-a-self-sustaining-cascade-December-28-2026/build/main.tex#L7626-L7653) cancels the amplitude column and controls the remaining errors. Its role is to [resolve a scale ambiguity at fixed viscosity](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-IV-Stability-of-a-self-sustaining-cascade-December-28-2026/build/main.tex#L6994-L7023).

**Our modifications.** [Gain](KEY.md#gain) uses calibrated nonlinear responses with an unknown common positive amplitude. The ratio can have a turning point. [Delay](KEY.md#delay) allows a periodic multiplier and a shifted second reading. Each observation in this pair is a whole function of time. Counting two records is different from counting two real numbers. The problem asks for stable inversion in specific norms even though all nonconstant Fourier modes remain visible.

## 3. Two integrals over viscosity

[Paper V, §1](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/build/main.tex#L93-L114) uses inverse viscosity $c=1/\nu$. On $1/2\le\nu\le1$ the weights $d\nu/\nu$ and $d\nu/\nu^2$ become $dc/c$ and $dc$ after reversing limits. [Section 6](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/Robust-blowup-in-unforced-3D-Navier-Stokes-V-Returning-profiles-and-control-across-viscosities-December-28-2026/build/main.tex#L1437-L1495) treats exact agreement on a prescribed finite list of bounded linear observations of a regular state. The initial datum may depend on the list.

**Our calculation.** The scalar polynomial $p(c)=25c-24c^3+5c^5$ has both integrals zero on $[1,2]$ but $p(1)=6$. This follows immediately by integrating the monomials. It separates two questions. Can we prescribe two readings? Can we identify a whole curve from them?

* [Endpoint](KEY.md#endpoint) asks which point evaluations survive that ambiguity within the three-dimensional polynomial space.
* [Spectrum](KEY.md#spectrum) replaces signed coefficients by a positive mixture of powers and changes the normalization.
* [Launch](KEY.md#launch) keeps an entire Lipschitz family fixed and allows arbitrary pairs of bounded linear observations. It varies the dimension of the parameter set. This Lipschitz assumption is part of the new question.
