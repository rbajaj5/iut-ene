# An independent bound for the finite-place box volume

In this note a **single rational matrix** acts on the standard lattice at every finite prime. The projections and the integral structures are fixed before computing the bound. The eñe product gives an exact formula for the cost of taking the box and an upper bound in terms of row heights. The bound can lose the entire quadratic gain even for a fixed matrix of multiplicative height one.

## One polynomial for all primes

Take $A\in\mathrm{GL}_h(\mathbb Q)$. Let $L_p=A\mathbb Z_p^h$, use the [split box](spectra.md) and normalize $\mu_p(\mathbb Z_p^h)=1$. Define

$$
M_p(A)=\frac{\mu_p(\operatorname{Box}(L_p))}{\mu_p(L_p)}
=\frac{\prod_i\max_j |A_{ij}|_p}{|\det A|_p},\qquad
M(A)=\prod_p M_p(A).
$$

The ratio is an integral power of $p$ at least one. It is one outside finitely many primes. With $[x]=1-xT$ and Witt addition $\oplus$ given by multiplication of series, set

$$
R_i=\bigoplus_j[A_{ij}],\qquad
F_A=[1/\det A]\star R_1\star\cdots\star R_h
=\prod_{j_1,\ldots,j_h}
\left(1-\frac{\prod_i A_{i j_i}}{\det A}T\right).
$$

This uses distributivity and $[x]\star[y]=[xy]$. Column choices may repeat because a projected ideal is computed separately in each row. A determinant expansion alone would restrict them to permutations. The series is unchanged by scaling the rows independently by nonzero rational numbers.

**Local formula.** Write $F_A=\sum_k f_kT^k$. Then

$$
M_p(A)=\max_{k\ge1}|f_k|_p^{1/k}.
$$

Indeed the largest $p$-adic absolute value of a factor parameter $\prod_i A_{i j_i}/\det A$ is $M_p(A)$. This bounds each elementary symmetric coefficient. If exactly $s$ parameters have that size, the coefficient $f_s$ has a unique product of largest size, formed by choosing all $s$ of them, counting occurrences. It cannot cancel. In particular $M(A)$ is the least positive integer $n$ with $F_A(nT)\in\mathbb Z[T]$.

For $A=\left(\begin{smallmatrix}1&-1\\1&1\end{smallmatrix}\right)$ we get $F_A=(1-T^2/4)^2$. Its first ghost is zero and its second ghost is one, yet the least dilation is two. The full coefficient test retains information missed by these two ghosts alone.

## A global estimate without expanding the polynomial

Choose a primitive integral representative $P_i$ for each rational row of $A$, unique up to sign. Stack them as $P$ and set $H_2(A)=\prod_i\|P_i\|_2$. We obtain

$$
M(A)=|\det P|
=\frac{H_2(A)}{\sqrt{\operatorname{gh}_2(F_A)}}\le H_2(A),
\qquad
\prod_p\mu_p(\operatorname{Box}(L_p))
=\frac{M(A)}{|\det A|}\le\frac{H_2(A)}{|\det A|}.
$$

Absolute values without subscripts are ordinary real ones. To prove the first equality, row scaling preserves $M_p$, and a primitive row has maximum norm one at every prime. Multiplying $|\det P|_p^{-1}$ over the primes gives $|\det P|$ by prime factorization. The product formula for $\det A$ gives the box volume. Next the second ghost of $F_P=F_A$ is the sum of squares of the displayed factor parameters, namely $H_2(A)^2/|\det P|^2$. Orthogonalizing the rows can only decrease their lengths, so the absolute determinant is at most the product of their lengths. This proves the bound independently of any lower comparison.

The estimate counts all finite primes. The real norm is a height input. No assertion about the volume of an archimedean hull is needed or implied.

## Exact growth for a fixed change of coordinates

Now let $A=gD(q)$, where $g\in\mathrm{GL}_h(\mathbb Q)$ is fixed and $D(q)=\operatorname{diag}(q^{a_j})$ for integral $q\ge2$ and nonnegative integral weights $a_j$. **Here $P$ represents the rows of $g$**. Write

$$
b_i=\min_{j:P_{ij}\ne0} a_j,\qquad
\Delta=\sum_j a_j-\sum_i b_i,\qquad
c_i^*=\gcd_{j:a_j=b_i}|P_{ij}|,
$$

$$
c_i(q)=\gcd_{j:P_{ij}\ne0}\bigl(|P_{ij}|q^{a_j-b_i}\bigr).
$$

Some determinant term of $P$ is nonzero. Matching rows to columns along this term gives $\Delta\ge0$. Extracting $q^{b_i}c_i(q)$ from row $i$ of $PD(q)$ makes the row primitive. Taking determinants proves

$$
\frac{|\det P|}{\prod_i c_i^*}\,q^\Delta
\ \le\ M(gD(q))=\frac{|\det P|}{\prod_i c_i(q)}\,q^\Delta
\ \le\ |\det P|\,q^\Delta.
$$

Each $c_i(q)$ divides $c_i^*$. Every prime dividing $c_i(q)$ must divide $q$ by primitivity. Thus the right endpoint is attained when $q$ is coprime to $\prod_i c_i^*$. When $q$ is a multiple of that product, every higher-weight term is divisible by $c_i^*$, so the left endpoint is attained. Both constants are sharp.

In particular $\log M(gD(q))=\Delta\log q+O_{g,a}(1)$. The slope vanishes exactly when, after permuting rows, $g$ is block upper triangular with respect to columns sorted by increasing weights and grouped by equal weights. Indeed equality in the matching argument forces every matched weight to equal its row minimum. Conversely the diagonal blocks of an invertible block upper triangular matrix are invertible, so each row attains its assigned weight.

An independent upper estimate for the actual finite product is therefore

$$
\prod_p\mu_p(\operatorname{Box}(gD(q)\mathbb Z_p^h))
\le \frac{|\det P|}{|\det g|}\,q^{-\sum_i b_i}.
$$

## Square weights and the cost of coverage

Take $a_j=j^2$ and $g=I+\sum_{i=2}^h E_{i1}$. The primitive rows have maximum absolute entry one, so the product of their multiplicative sup heights is one. All $b_i=1$, all $c_i(q)=1$, and $\det g=1$. Thus

$$
M(gD(q))=q^{\sum_j j^2-h},\qquad
\prod_p\mu_p(\operatorname{Box}(gD(q)\mathbb Z_p^h))=q^{-h}.
$$

This fixed shear tests a bound based on matrix height alone. It need not respect the input packet product law. The [graded shear](graded.md) provides a second test that does respect that law. Set $z=t=q$, $w=1$ and $k>0$. In row $i>1$ of $G_kD(q)^k$ the two nonzero entries are

$$
q^k(1-q^{k(i^2-1)}),\qquad q^k q^{k(i^2-1)}.
$$

After dividing by $q^k$ these integers are coprime. Row one also has content $q^k$, while the determinant is $q^{k\sum_j j^2}$. Consequently the exact finite product is $q^{-kh}$ and the logarithmic cost is $k(\sum_j j^2-h)\log q$. There is no compensating saving at another finite prime. This calculation uses the displayed entries directly since $G_k$ varies with the parameters.

The bound is sharp in this model and leaves no smaller error term for these shears. An application to a more general family of regions would require separate control of the permitted changes of coordinates, the integral structures and all other places.

[Implementation](adelic.py) · [Tests](test_adelic.py)

~~~sh
python3 -B -m unittest -v test_adelic
~~~

The full polynomial can have $h^h$ factors. Use `volume_index(A)` and `box_product(A)` for exact multiplicative answers without expansion. `ene_volume(A, degree=2)` suffices for the second ghost.

## How many ghost bounds suffice?

There is an exact test using just the eñe ghosts, including primes where some power sums cancel. For a polynomial $F=\prod_{l=1}^m(1-x_lT)$ with nonzero rational letters, let $e_p=\max_l(-v_p(x_l))$. Fix any positive integer $N$ and define

$$
\beta_{p,N}=\max_{1\le n\le m}\frac{-v_p(\mathrm{gh}_{Nn}(F))}{Nn}
$$

with zero power sums ignored. Then

$$
\beta_{p,N}\le e_p\le\beta_{p,N}
+\frac1N\max_{1\le j\le m}\frac{v_p(j!)}j
<\beta_{p,N}+\frac1N.
$$

In particular $e_p=\lceil\beta_{p,N}\rceil$. For $F=F_A$ this is exactly $\log_p M_p(A)$. Each tested ghost is a single product of row power sums divided by the corresponding power of the determinant. One need not expand the polynomial.

**Proof.** Replace the letters by $x_l^N$, obtaining $\sum_j d_jT^j$ with $d_0=1$. Logarithmic differentiation gives $j d_j=-\sum_{n=1}^j d_{j-n}\mathrm{gh}_{Nn}(F)$. The first $m$ tested ghosts cannot all vanish since $d_m\ne0$. The ultrametric inequality gives the first bound. By induction the recurrence gives $v_p(d_j)\ge -jN\beta_{p,N}-v_p(j!)$, since $(j-n)!$ divides $(j-1)!$. Apply the coefficient formula above to the powered letters. Finally $v_p(j!)=\sum_{l\ge1}\lfloor j/p^l\rfloor<j$ even at two. This proves the strict error and integer recovery. The ceiling statement is for rational letters with the normalized valuation $v_p(p)=1$.

For the two-row cancellation example, ghosts 1 and 2 miss the factor 2. Ghost 4 equals $1/4$, so $\beta_{2,1}=1/2$ and its ceiling recovers 1. More generally, for an integer budget $B$ the inequalities $v_p(\mathrm{gh}_n(F_A))\ge -nB$ through the number of nonzero letters suffice to prove $M_p(A)\le p^B$. This is an exact reduction. Uniform arithmetic control of the ghosts still needs proof.

**Amplification check.** The largest absolute value of a letter in $F\star G$ is the product of the two maxima. Thus the logarithmic cost of $F_A^{\star m}$ is exactly $m$ times the original cost. Applying Frobenius to the letters scales it in the same way. Dividing by the amplification factor yields no saving. In a different operation, the Kronecker product of square matrices of sizes $h,l$ has $M_p(A\otimes B)=M_p(A)^lM_p(B)^h$ by the row-norm formula and the determinant of a tensor product. These two constructions should be distinguished.
