# The eñe product and the theta link

**Research status** — We can encode the multiplicative square-power data in a big Witt ring, correct a projection error, and recover the valuation of a rooted parameter without choosing an inverse root. We have a weak independent bound for the split box using an external arithmetic theorem. A logarithmic bound for the intended volume remains open here. This repository does **not** establish IUT III, Corollary 3.12 or the abc conjecture.

## How large can the first three multiplicities be?

For semistable elliptic curves over $\mathbb Q$, the [proposed proof](top_proof.md) gives

$$
m_{(1)}m_{(2)}\ll_\epsilon N^{1+\epsilon}, \qquad
m_{(1)}m_{(2)}m_{(3)}\ll_\epsilon N^{3/2+\epsilon}.
$$

The second and third exponents are consequently $\ll_\epsilon N^{1/2+\epsilon}$. The first satisfies this too when it is odd or occurs at a bounded prime. An even multiplicity at a large prime remains a potential exception. The argument uses the eñe product of squared differences with their reciprocals, a bounded-rank group of algebraic numbers, and Yu's estimate for $p$-adic logarithms. It needs independent review.

Among the [41 exceptional curves](exceptions41.csv), the maxima by position are 19, 5 and 2. The [wider scan and explicit family](top_three.md) show why no absolute cap survives. All three exponents can equal $9k$ simultaneously for arbitrarily large $k$.

[Single-file review for Grok](GROK_TOP.md) · [Audit instructions and reproducible checks](AUDIT.md)

## How often do bad primes have large multiplicities?

The [excess estimate](excess.md) uses the eñe product to recover the discriminant and expand its excess into a positive divisor sum. For semistable curves over $\mathbb Q$ with $|c_4|\le X^2$, $|c_6|\le X^3$, put

$$
U_6=\sum_p(v_p(\Delta_{\min})-6)_+\log p.
$$

For every $\epsilon>0$, the proportion with $U_6>\epsilon\log N$ tends to zero at a [power rate](excess_proof.md). Here $N$ is the conductor. In the box $X=96$, 31,844 of 5,735,935 classes have any positive excess. The limiting probability is approximately 0.5561%.

The density estimate alone leaves individual curves unresolved. A [local construction](local_excess.md) prescribes arbitrarily large multiplicities at finitely many primes while all other bad primes have exponent one. The note separates these results from a weaker pointwise bound and a bound after omitting three primes.

[Audit the new proof](AUDIT.md) or run the [enumerator](excess.py).

## Can we bound the auxiliary parameter?

The [discriminant and conductor estimate](conductor.md) treats semistable curves and prescribes the valuations of $t$ at every bad prime. Allowing a [controlled extension](ramification.md), the exact minimum is

$$
2\ell\min H(t)=\frac{\log\mathrm N\Delta_{\min}(E/F)}{[F:\mathbb Q]}.
$$

The [representative lemma](representative.md) controls the cost of making a global choice. An independent theorem of von Känel bounds the right side in terms of field degree, absolute field discriminant and conductor norm. The resulting bound grows much faster than their logarithms. A logarithmic estimate at slope $6+\varepsilon$ would itself imply a Szpiro-type inequality. On a [fixed curve](fixed_curve.md), multiplying by units gives unbounded heights with the same finite data, so the choice of representative matters.

[Start the audit](AUDIT.md) for the proof order, worked examples and an offline export for Grok.

## Can the eñe product bound the volume?

The [main estimate](height.md) bounds the mean increase in log-volume from two entries of the graded shear. The coefficient on their joint logarithmic height tends to 1/3. The [rational calculation](adelic.md) checks the volume independently using a polynomial made from the rows.

The [union of all common unit choices](union.md) can be much smaller than its coordinate box. In three labels over the 2-adics the union has volume 83/131072 while the box has volume 1/8. Only an estimate for the required region can enter a height argument. The prime-power examples show why an additional arithmetic bound on the entries is essential.

## What does compatibility require?

In the [Japanese text experiment](NLP.md), retaining two kanji per side alongside kana recovered 143 of 641 eligible masked sequences. Keeping only the ten KMNIST hiragana recovered 11. The proposed modifiers 共通 and 個別 are our test cases. Neither appears in the extracted text.

There is a mathematical difference between a common **matrix** and a common **rule**. A fixed invertible matrix preserving the unit and all products of the input packets can only permute the labels. A [degree-dependent eñe shear](graded.md) preserves those products and covers the target coordinate box under an explicit valuation condition. It requires an auxiliary choice. Enlarging the image lattice to its box accounts for the entire volume gain.

[Can three models tell which choice is fixed?](matrix-pairs/README.md) Seven pairs test a single matrix, a common rule across degrees and choices made separately. The three models got 41 of 42 verdicts right. Both proofs held up in 17 of 21 pair trials. Their three different counterexamples inspired a [classification of the choices left by odd Frobenius maps](matrix-pairs/ODD.md).

[What happens if we leave out 3?](frobenius-pairs/README.md) The [general classification](frobenius-pairs/THEOREM.md) works for any set of omitted primes. Over the 3-adics, the ghost at 9 must match the one at 3 modulo 9. Seven new pairs ask which extra tests recover uniqueness and how much precision the ghosts retain. A [chain-rule calculation](frobenius-pairs/CALCULUS.md) recovers ordinary coefficients by pairing the original derivative with the derivative of the reciprocal.

[What can two readings recover?](two-readings/README.md) Seven pairs inspired by three Navier–Stokes calculations test when a response is unique, how stable the recovery is and whether one choice works across all measurements. In the [point evaluation pair](two-readings/KEY.md#endpoint), two proposed counterexamples match the first integral and miss the second. A [separate check of Alpöge and Buckmaster’s method](two-readings/ALPOGE.md) counts the freedom left after compressing their scalar constraints.

[Can one choice satisfy both readings at once?](simultaneous/README.md) The two failed polynomials above become the inputs to seven new paired tests. One asks for the cheapest common correction. Others ask whether a single pair of constraint fields, a shared error budget or a projected fixed point can satisfy both requirements. The [source equations](simultaneous/SOURCES.md) distinguish the Alpöge–Buckmaster hypotheses from the changes made for these tests.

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
| [Masked Japanese text](NLP.md) | Eight context settings and a page-level test of the compatibility wording |
| [Galois actions](kummer.md) | Exact box exponents for one transported action and for all powers together |
| [Graded eñe shear](graded.md) | Interpolation obstruction, multiplicative construction and an invariant-choice criterion |
| [Conditional repair](repair.md) | A local witness criterion, a lower bound on denominator costs and the remaining global estimates |

## Reproduce

Python 3.10 or later, standard library only. Run from the repository root.

~~~sh
python3 -B excess.py
python3 -B conductor.py
python3 -B demo.py
python3 -B height_bound.py
python3 -B -m unittest discover -v
~~~

The mathematical tests use exact arithmetic. They check the Euler-factor arithmetic against independently computed ghosts, enumerate small lattice images and symmetries, and test the valuation and conjugacy examples. The text tests use synthetic examples and recorded page totals. See [the method](NLP.md#method-and-reproducibility) for the separate corpus run. The tests do not verify a global proof.

## Sources and scope

All statements attributed to Mochizuki here use his Japanese lecture notes. I could not verify the full corollary in a Japanese edition or a German primary text for Scholze's technical objection. No version of the objection is used. The references to Pérez-Marco, Hesselholt, Le Blanc and Eto concern the algebra and the motivating tensor comparison. No claim of priority is made.
