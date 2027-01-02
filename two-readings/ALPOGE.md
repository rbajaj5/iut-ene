# What would two readings recover in the Alpöge–Buckmaster method?

[Study](README.md) · [Seven paired questions](KEY.md) · [January 1 paper](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf) · [Authors' build and verification notes](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/README.md)

**A separate check, outside the model scores.** Levent Alpöge and Tristan Buckmaster use a full projected equation and a finite list of scalar constraints. If the projected equation is retained, replacing the list by two linear readings loses exactly the nullity of that compression. This follows from Proposition 7.8 under its hypotheses. The compression is our question.

## The original map

Fix $\alpha\in K$ and $S=S(\alpha)$. In the authors' notation, set

$$
A_\alpha(v,\beta)=P\left(T_S v+C_\alpha v+\sum_{i=1}^n\beta_i b_i\right),
\qquad \ell_i(v)=\langle\nabla v,\Xi_i\rangle_H.
$$

Here $P$ is the Leray projection. Equation (7.11) on page 33 defines the constraints. [Proposition 7.8 on page 41](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf#page=41), equation (7.53), gives the linear bijection

$$
J=(A_\alpha,\ell)\colon D_S^\Gamma\times\mathbb R^n
\longrightarrow H_{\mathrm{div}}^\Gamma\times\mathbb R^n .
$$

We checked the logic at this step against the paper. For equal outputs take a difference. Zero projected residual permits $F=0$ in (7.52), since the equation is taken modulo gradients. The constraint difference is zero. The strictly positive factor $1-\vartheta$ and the positive norm weights force the difference to vanish, using (3.1) for the zero gradient case. This proves injectivity. To obtain surjectivity the authors change variables to $f=T_Sv$ using Proposition 7.5. The map becomes the identity plus a compact operator by Lemma 7.7 and the finite-rank terms, bounded using (7.43). The Fredholm alternative then applies. The compression argument below needs **both** directions.

## What is lost by compressing the constraints?

Let $M$ be any real $2\times n$ matrix of rank $r$. Suppose two candidates have identical $A_\alpha$ and identical $M\ell$. The possible differences are precisely

$$
J^{-1}\big(\{0\}\times\ker M\big).
$$

Indeed every difference maps into this subspace, and surjectivity realizes every vector in it. Injectivity then identifies the difference space with $\ker M$. **Every nonempty fiber has affine dimension $n-r$.** This holds for the displayed linear problem with fixed parameters. It does not count distinct nonlinear blowup solutions.

| Data retained at fixed projected residual | Remaining dimension |
| --- | ---: |
| No scalar constraints | $n$ |
| Two copies of one nonzero constraint | $n-1$ |
| Two independent constraints, $n\ge2$ | $n-2$ |
| All $n$ constraints | 0 |

Two scalar readings suffice exactly when $r=n$. More generally, a scalar $\ell$-observable $a^\top\ell$ can be recovered from those readings exactly when $a$ belongs to the row space of $M$. This is the criterion behind the [point evaluation pair](KEY.md#endpoint).

For instance, choose $n=3$ and take the moment matrix in that pair as a **hypothetical** compression. Its null vector is $(25,-24,5)$. By (7.53) this gives a nonzero difference with the same two readings and the same projected residual. Adding the row $(1,1,1)$ detects it, since the dot product is 6.

The rank result permits any $n$, including zero as allowed on page 36. We did not establish the numerical value of $n$ for the released certificate. The [data reader](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/certificate/nsorbit/data/read.py#L766-L780) obtains a tangent count from the external data and [checks it against another parameter file](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/certificate/nsorbit/data/read.py#L1128-L1160). We make no claim that two constraints were used, or would suffice, for that specific run.

## Verification boundary

We read the [January 1, 2027 edition](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/paper/finite-time-blow-up-navier-stokes.pdf) at commit bde3c3d81e8cf2a571cc29e90fab9d3b3231607e, including equations (7.11), (7.52) and (7.53), Appendix B.1 and the computational notes in Appendices C and D. This checks one recovery argument conditional on the cited analytic inputs. It gives no independent validation of the blowup conclusion.

We also reproduced the aggregate source digest from the [repository instructions](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/README.md). All 153 Python and CUDA sources under the verifier directory, including five empty files, give the stated SHA-256 of the sorted list of file hashes.

~~~text
975a6c1bd0b6abffe03e61fcf6b7a999b6915c1561ba88f05d2eb14ae652e142
~~~

To repeat just this identity check, run the following from the root of iut-ene, passing a checkout of the linked repository at the pinned commit.

~~~sh
python3 -B two-readings/check_math.py --source /path/to/navier-stokes/certificate/nsorbit
~~~

The script reads files without importing or executing their contents. The authors report a successful run on eight H200 GPUs and describe the [external certificate data](https://huggingface.co/datasets/tristanbuckmaster/navier-stokes-certificate) as approximately 1.4 TB. We did not rerun that computation, audit the interval arithmetic, or rebuild Lean. The [Lean guide](https://github.com/tristanbuckmaster/navier-stokes/blob/bde3c3d81e8cf2a571cc29e90fab9d3b3231607e/lean/README.md) explains which theorems are formalized. The numerical verification is a separate step.
