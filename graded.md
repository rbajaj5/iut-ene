# One rule across powers, with a different matrix in each degree

This is an explicit repair **inside the split local model**. It preserves the unit and product laws on the input monoid, gives the target box, and intertwines the proposed Galois actions. Its dependence on auxiliary choices and its volume cost both matter.

Use the [notation for the Galois test](kummer.md). Write $r_i=i^2-1$, $d=v_K(z)>0$, $O=O_K$, $e=[v_K(K^\times):v_K(F^\times)]$ and $h\ge3$. At degree $k\ge0$ the input vector, action and reference box are

$$
P_k(u)_i=u z^{k i^2},\qquad
\rho_k(\sigma)(x)_i=(z/\sigma z)^{k r_i}\sigma(x_i),\qquad z^k O^h.
$$

Here $u$ is any unit. Products of vectors are coordinatewise. The label $1$ is distinguished. This choice and the action on the ambient space are additional structure.

## Why one fixed matrix is too restrictive

Suppose a fixed $g\in\mathrm{GL}_h(K)$ carries the packets $P_k(1)$ to a unital multiplicative sequence. Then $g$ is a permutation matrix. In particular, no such single matrix gives the reference box for $h>1$ and $k>0$. This obstruction is independent of the Galois action.

Indeed, write $a_j=z^{j^2}$. In a given row with coefficients $s_j$ we would have $\sum_j s_j a_j^k=b^k$ for $0\le k\le h$, with $b$ the output at degree one. By linearity the equality holds for every polynomial of degree at most $h$ in place of the monomial. The polynomial $\prod_j(X-a_j)$ forces $b=a_l$ for some $l$. The nodes are distinct by valuation. Lagrange interpolation then gives $s_j=\delta_{jl}$. Invertibility forces different rows to choose different labels. Thus the output box merely permutes the original exponents.

A union over **many** permutations can still have a larger box. The [fixed-action calculation](kummer.md) concerns such unions with equivariance imposed and no packet product test. Here the stricter question is whether one matrix by itself can do both jobs.

## Construction and converse

If $e\mid d$, choose $t\in F^\times$ with $v_K(t)=d$ and write $w=z/t$. Put

$$
G_k=I+\sum_{i=2}^h c_{i,k}E_{i1},\qquad
c_{i,k}=w^{k r_i}-z^{k r_i}=z^{k r_i}(t^{-k r_i}-1).
$$

* $G_0=I$. Each $G_k$ is integral, of determinant one, with inverse obtained by negating the added column. At $k>0$ each $c_{i,k}$ is a unit because it is a unit minus a nonunit.
* The last factorization gives $c_{i,k}\in z^{k r_i}F$. This is exactly the condition for commutation with $\rho_k$ in position $(i,1)$. The map also commutes with scalar unit multiplication.
* Every coordinate of $G_k D^k O^h$ lies in $z^k O$. The first column of $G_k D^k$ reaches valuation $kd$ in every row, so its smallest product of coordinate ideals equals $z^k O^h$.
* Direct cancellation gives $Y_k(u)_i=(G_k P_k(u))_i=u z^k w^{k r_i}$. Consequently $Y_k(u)Y_l(v)=Y_{k+l}(uv)$. This identity uses the whole family. A single $G_k$ need not preserve products of arbitrary vectors.

Conversely, among shears with only column 1 modified below the diagonal, multiplication on these packets and the identity in degree zero force the displayed form up to independent units. In fact let $b_i=z^{r_i}+c_{i,1}$. Taking powers of $Y_1(1)$ forces $c_{i,k}=b_i^k-z^{k r_i}$. Coverage at degree one forces $b_i$ to be a unit. Equivariance at degree one forces $b_i\in z^{r_i}F$. Such units exist for every $i$ precisely when $e\mid d$, since $\gcd(3,8)=1$. The choice $b_i=w^{r_i}$ works simultaneously. Even unrestricted equivariant linear maps face the [same necessary condition](kummer.md) at degree one.

## Eñe lift on the product of Witt rings

Let $[a]=1-aT$, let $\oplus$ denote Witt addition, $\ominus$ Witt subtraction and $\star$ the [eñe product](witt.md). On $W(O)^h$ keep $X_1$ and send, for $i>1$,

$$
X_i\ \longmapsto\ X_i\oplus\left(([w^{k r_i}]\ominus[z^{k r_i}])\star X_1\right).
$$

This is a $W(O)$-linear automorphism with the analogous inverse. The coefficient is the integral series $(1-w^{k r_i}T)/(1-z^{k r_i}T)$. Replacing it by $[w^{k r_i}-z^{k r_i}]$ generally fails at ghost 2. The $n$th ghost of the correct map acts by $G_{kn}$ on the vector of $n$th ghosts.

On $X_i=[u z^{k i^2}]$ the terms $[z^{k r_i}]\star X_1$ and $X_i$ cancel exactly. The result is $[Y_k(u)_i]$ at every label. Thus the graded packet identity holds for $\star$ itself. The lifted action sends $X_i$ to $[(z/\sigma z)^{k r_i}]\star\sigma(X_i)$. It commutes with the lifted shear because multiplication by this factor takes the conjugates of both Teichmüller terms in the coefficient back to those terms, using $\sigma t=t$.

This calculation takes place on a **product** of Witt rings. It does not identify that product with the square ghosts of one Witt vector, or give a ring automorphism for coordinatewise multiplication. It imports the first label, which is excluded in the [single-label obstruction](repair.md).

## Can the auxiliary choice be removed?

Let $\Gamma$ be a group of valuation-preserving automorphisms of $K$ fixing $z$ and preserving $F$ setwise. Demand that the chosen matrices be fixed entrywise by $\Gamma$. This is an extra naturality test, distinct from the $\rho_k$ test.

**Criterion.** A $\Gamma$-fixed, $\rho_1$-equivariant integral invertible covering matrix exists if and only if $F^\Gamma$ contains an element of valuation $d$. The criterion also holds for a graded family satisfying all the conditions above.

**Proof.** Coverage forces $g_{21}$ and $g_{31}$ to be units, since columns after the first enter at valuation at least $4d$. Equivariance and fixedness give $a_2=g_{21}/z^3$ and $a_3=g_{31}/z^8$ in $F^\Gamma$. Hence $a_3/a_2^3$ has valuation $-8d+9d=d$. Conversely take this kind of fixed $t$ in the construction. The necessity proof even allows the two rows to come from different individually fixed matrices.

For a strict separation, let $F=\mathbb Q_{29}(\sqrt{29})$, $K=F(\sqrt2)$ and $z=\sqrt{29}\sqrt2$. The first quadratic extension of $\mathbb Q_{29}$ is totally ramified by Eisenstein. The second is unramified since 2 is nonsquare in the residue field. Thus $e=d=1$, and $z^{14}=58^7\in F$. The two quadratic subfields are distinct, so there is an automorphism negating both radicals. It fixes $z$ and preserves $F$ setwise. Its fixed field inside $F$ is $\mathbb Q_{29}$, with valuations $2\mathbb Z$. The family for $t=\sqrt{29}$ works, but no individually invariant choice works. All choices together form a stable set. Whether a union over such choices is allowed is a separate question.

## Why the volume question survives

Put $Q=|O/\mathfrak m_K|$ and give $O^h$ measure one. Determinant one keeps the actual lattice volume at $Q^{-kd\sum_i i^2}$. Taking the box increases it to $Q^{-kdh}$. The log difference is exactly

$$
kd\left(\sum_{i=1}^h i^2-h\right)\log Q.
$$

This is the entire difference the construction was meant to recover. A height bound would require an independent upper estimate on that **same enlarged region**. We have neither derived such an estimate nor justified these shears as admissible arithmetic operations from the [Japanese source](sources.md). The construction supplies a local witness under stated assumptions. It does not settle Corollary 3.12.

See [the implementation](kummer.py) and [exact tests](test_graded.py). Run `python3 -B -m unittest -v test_graded` from the root.
