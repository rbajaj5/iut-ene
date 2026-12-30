# What the eñe product sees in a split local hull

Two integrally conjugate matrices can have **the same entire Witt series and different hull volumes**. The missing data are the projections onto the specified field factors. Keeping these projections gives an exact local calculation.

## The geometric input

We define our own model for the volume question on [p. 17 of the Japanese lecture notes](sources.md). Consider the split algebra $\mathbb Q_p^m$ with coordinatewise multiplication and integral ring $R=\mathbb Z_p^m$. Write $O=\mathbb Z_p$ and normalize Haar measure by $\mu(R)=1$.

For a full lattice $L=A O^m$, the smallest product of fractional ideals containing it is the $R$-module it generates. The coordinate idempotents of $R$ give

$$
\operatorname{Box}(L)=R L=\prod_i \pi_i L=\prod_i p^{r_i} O,\qquad
r_i=\min_j v_p(A_{ij}),\qquad
\log\mu(\operatorname{Box}(L))=-\sum_i r_i\log p.
$$

Here $v_p(0)=+\infty$. The splitting is fixed. If the projections are transported with a change $V$ of coordinates, then $(\pi_i V^{-1})(VL)=\pi_i L$. The effect below only arises when the input changes relative to the chosen projections.

**Scope.** Field factors are coordinates of our example. The Japanese account does not provide an identification of these coordinates with interchangeable theta labels. We do not assume that any shear below is an allowed IUT operation.

## A pair with the same Witt series

Use $[x]=1-xT$, with Witt addition given by ordinary multiplication of series. Put

$$
Z_A(T)=\det(I-TA),\qquad
-T Z_A'(T)/Z_A(T)=\sum_{n\ge1}\operatorname{tr}(A^n)T^n.
$$

The second identity follows by logarithmic differentiation. Over $\mathbb Q_p$ these ghosts determine the series with constant term one. Multiplication of ghosts gives $Z_{A\otimes B}=Z_A\star Z_B$ by multiplicativity of traces under tensor product. In particular, $[x]\star[y]=[xy]$.

Take $q=p^N$ with $N>0$ and

$$
D=\begin{pmatrix} q&0\\0&q^4\end{pmatrix},\quad
V=\begin{pmatrix} 1&0\\(1-q^3)^{-1}&1\end{pmatrix},\quad
A=VDV^{-1}=\begin{pmatrix}q&0\\q&q^4\end{pmatrix}.
$$

Since $1-q^3$ is a unit, $V\in\mathrm{GL}_2(O)$. Both Witt series equal $(1-qT)(1-q^4T)$ and both image lattices have volume $p^{-5N}$. The respective hulls are $qO\times q^4O$ and $qO\times qO$. Their volume ratio is $p^{3N}$. No operation on the common series alone, including eñe multiplication by any fixed series, can distinguish them.

## Classification within one integral conjugacy class

Fix nonnegative integers $a_1\le\cdots\le a_m$, let $D=\operatorname{diag}(p^{a_j})$, and vary $A=VDV^{-1}$ over $V\in\mathrm{GL}_m(O)$. A labelled integer tuple $r$ occurs as the hull exponents of $AO^m$ **if and only if** its sorted values satisfy

$$
a_1\le r_{(i)}\le a_i\qquad(1\le i\le m).
$$

**Necessity.** We have $AO^m=VDO^m$, so $r_i=\min_j(a_j+v_p(V_{ij}))\ge a_1$. In the determinant expansion modulo $p$, some permutation picks out a unit in each row and column. The rows matched to the first $i$ columns give at least $i$ exponents at most $a_i$.

**Sufficiency.** For sorted $r$ take $V=I+\sum_{i=2}^m p^{r_i-a_1}E_{i1}$, with $E_{ij}$ a matrix unit. The first column in $VD$ gives each desired row minimum since $r_1=a_1$ and $r_i\le a_i$. Permuting the rows of $V$ realizes arbitrary labellings. This is the construction in [realize](spectra.py).

Consequently the exponent of the index $[\operatorname{Box}(L):L]$ ranges over **every integer** from zero to $\sum_i(a_i-a_1)$. Indeed, starting at $r=a$, lower the entries from left to right by unit steps to $a_1$. This keeps $r$ sorted.

For fixed labels, $VDO^m=DO^m$ holds exactly when $v_p(V_{ij})\ge a_i-a_j$ for all $i,j$. This says $D^{-1}VD$ is integral, and its determinant is already a unit. For all powers $D^n$ simultaneously the condition becomes $V_{ij}=0$ whenever $a_i>a_j$. Thus preserving the flag of cumulative weight spaces suffices for that uniform equality.

## Applying the square weights

Use the powers in [the Japanese notes, pp. 4–5 and 11](sources.md). For an odd prime $\ell$, set $m=(\ell-1)/2$ and $a_j=Nj^2$. The maximal increase in log-volume per coordinate within the fixed similarity class is exactly

$$
\frac{1}{m}\sum_{j=1}^{m}(Nj^2-N)\log p
=\left(\frac{\ell(\ell+1)}{12}-1\right)N\log p.
$$

The two extreme mean log-volumes are $-\ell(\ell+1)N\log p/12$ and $-N\log p$. This accounts for the entire difference between the quadratic and unweighted averages in this model. It leaves open which regions arise in the global comparison.

## Recovering the hull with labelled probes

Let $e_j$ be a basis of the source lattice. Keep each target projection $\pi_i$ and form the rank-one series

$$
Z_{ij}(T)=\det(I-T e_j\pi_i A)=1-T\pi_i A e_j,\qquad
\pi_i L=\sum_j O\,\mathrm{gh}_1(Z_{ij}).
$$

The determinant identity is the rank-one formula. The ideal equality follows because the $Ae_j$ generate $L$. Changing the source basis preserves each ideal. Taking the minimum valuation therefore recovers $r_i$. The sum here is **ideal sum**. Replacing it with the sum of the ghost values would allow cancellation.

For a tensor product with its product splitting, the probe at $((i,k),(j,l))$ is $Z_{ij}(A)\star Z_{kl}(B)$. Hence the projected ideal is the product of the two projected ideals, with exponent $r_i(A)+r_k(B)$. This gives an exact eñe computation once the lattice and projections have been supplied. A descent argument would still need to produce or control these data through the permitted transports and compare the resulting normalized volumes.

Run the [exact tests](test_spectra.py) from the repository root.

~~~sh
python3 -B -m unittest -v test_spectra
~~~

The independent two-dimensional check enumerates all invertible matrices modulo four for $p=2$ and $a=(0,2)$. These residues determine each minimum since every row contains a unit and no minimum exceeds two.
