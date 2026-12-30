# The eñe product and the theta link

**Research status** — We can encode the multiplicative square-power data in a big Witt ring, correct a projection error, and recover the valuation of a rooted parameter without choosing an inverse root. The step from those data to an independently controlled volume remains open here. This repository does **not** establish IUT III, Corollary 3.12 or the abc conjecture.

## Start with the units

[望月新一の日本語講義録と本稿の仮定](sources.md) records the primary text, with page links and a Japanese summary. The author distinguishes the **unit group** (単数群) from the **value group** (値群). Page 9 makes a Witt-ring analogy. Page 11 places the tuple of square powers on the source side of the theta link. These distinctions lead to a concrete test.

Choose a local parameter $z$ of positive valuation and a unit $u$. With $[x]=1-xT$, the reverse construction on a chosen multiplicative monoid is

$$
[u z^k]\longmapsto \left([u]\star F_{j^2}([z^k])\right)_{1\le j\le h}
=\left([u z^{k j^2}]\right)_{1\le j\le h}.
$$

The common unit stays fixed. For $z=3$, $u=2$, $k=1$ and $j=2$, this gives $162$. Taking the fourth power of the entire input gives $1296$. Their valuations agree, so a test of valuations alone misses the error.

## The volume test

At $p=3$ compare two integral matrices in a fixed coordinate system,

$$
D=\begin{pmatrix}3&0\\0&81\end{pmatrix},
\qquad A=\begin{pmatrix}3&0\\3&81\end{pmatrix}.
$$

Both have Witt series $1-84T+243T^2$. Their image lattices have the same Haar volume. But the smallest products of coordinate ideals containing the lattices have volumes $3^{-5}$ and $3^{-2}$. **The ratio is 27.** The [proof and classification](spectra.md) give every possible intermediate exponent and a recovery method using labelled entries.

A second experiment uses an integral lattice of square-indexed ghosts. For three labels and $p=3$, the target mean log-volume in units of $\log 3$ is $-1$.

| Allowed operations in this model | Projected exponents | Mean |
| --- | --- | ---: |
| Identity | 1, 4, 9 | −14/3 |
| All ring automorphisms of the projected lattice | 1, 4, 1 | −2 |
| Identity and one additive shear | 1, 1, 1 | −1 |

The shear succeeds by moving information between labels. Whether the arithmetic reconstruction provides a legitimate operation with the required quantitative effect is the unresolved question. The negative examples limit the proposed methods, without deciding the correctness of IUT.

## Reading order

| Note | Result |
| --- | --- |
| [Japanese sources](sources.md) | What the original Japanese text supports, with our model assumptions separated |
| [Witt arithmetic](witt.md) | The least projector needed before Frobenius and the precise failure of first-ghost descent |
| [Unit-preserving transport](transport.md) | A monoid-ring lift and an inverse on sizes using $1-aT^n$ |
| [Integral ghost lattices](hulls.md) | An exact criterion for the reference volume, including the small-prime obstruction |
| [Spectra and lattices](spectra.md) | The range of hull volumes at fixed Witt series and a labelled correction |
| [Conditional repair](repair.md) | A local witness criterion, a lower bound on denominator costs and the remaining global estimates |

## Reproduce

Python 3.10 or later, standard library only. Run from the repository root.

~~~sh
python3 -B demo.py
python3 -B -m unittest discover -v
~~~

The tests use integers and rational numbers. They check the Euler-factor arithmetic against independently computed ghosts, enumerate small lattice images and symmetries, and test the valuation and conjugacy examples. They do not verify a global proof.

## Sources and scope

All statements attributed to Mochizuki here use his Japanese lecture notes. I could not verify the full corollary in a Japanese edition or a German primary text for Scholze's technical objection. No version of the objection is used. The references to Pérez-Marco, Hesselholt, Le Blanc and Eto concern the algebra and the motivating tensor comparison. No claim of priority is made.
