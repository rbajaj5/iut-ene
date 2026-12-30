# A unit-preserving lift and a root-free inverse on valuations

The [Japanese source](sources.md) separates the unit and value groups on p. 9 and displays the square-power tuple on p. 11. This note gives a construction for that **multiplicative model**. Its inverse on sizes can be computed without choosing roots. This is the main positive result of the repository.

## 1. Keep the unit factor

Work over a discretely valued field $K$ of characteristic zero with valuation $v$, integer ring $O$ and units $U$. Choose $z$ with $d=v(z)>0$. In the notation of the source, $z^{2\ell}$ is the unrooted parameter. Let $M_z=U z^{\mathbb N_0}$, so the decomposition $a=u z^k$ in this monoid is unique. For a positive integer $n$ put

$$
\phi_{n,z}([u z^k])=[u]\star F_n([z^k])=[u z^{nk}].
$$

The bracket and eñe product are defined in [witt.md](witt.md). This extends by Witt addition to a ring homomorphism on the embedded **monoid ring** $\mathbb Z[M_z]$, since exponents add and units multiply. Applied to $[u z^k]$ directly, $F_n$ would replace the unit by $u^n$. Our correction fixes every $[u]$. For example $z=3,u=2,n=4,k=1$ gives first ghost $162$, whereas the uncorrected map gives $1296$.

For $1\le j\le h=(\ell-1)/2$, take $n=j^2$. The tuple of maps is an embedding into the product of Witt rings, with projection to the first component as inverse **on its image**. This parameter-to-tuple direction reverses the arrow on p. 11. Restricted to pure powers, the inverse sends the common $k$th power of the tuple to $z^k$. It does not recover an arbitrary tuple by reading one entry. We have chosen one copy of $U$ as a model of the unit identification.

Changing the splitting to $z'=\xi z$ with $\xi\in U$ changes the image of the **same input** $a$ by the factor $\xi^{(n-1)k}$, since $a=(u\xi^{-k})(z')^k$. For a family including $j=2,3$, both maps are independent of this change on every input only if $\xi^3=\xi^8=1$, hence $\xi=1$. For an isometric field automorphism $\sigma$, transport of all choices satisfies $\sigma\phi_{n,z}=\phi_{n,\sigma z}\sigma$. This is weaker than equivariance for a fixed $z$. The valuation survives both changes.

## 2. Avoid choosing an inverse root

Suppose a single nonzero component $a=u z^{nk}$ and its index $n$ are known. The integral Verschiebung polynomial

$$
R_n(a)=V_n([a])=1-aT^n
       =\bigoplus_{\alpha^n=a}[\alpha]
$$

represents all the roots at once, in a splitting field. Its coefficients already belong to $K$ and any Galois automorphism fixing $a$ permutes the multiset. Three exact identities are useful.

$$
\begin{aligned}
g_m(R_n(a))&=\begin{cases}n a^{m/n}&n\mid m,\\0&n\nmid m,\end{cases}\\
F_n(R_n(a))&=[a]^{\oplus n},\\
R_n(a)\star R_n(b)&=R_n(ab)^{\oplus n}.
\end{aligned}
$$

They follow from the ghost or Euler-factor formulas. In particular the integral lift carries multiplicity $n$. Dividing by $n$ in the Witt additive group produces the rational series $(1-aT^n)^{1/n}$. For a general unit $a$ and residue characteristic dividing $n$, the coefficient $-a/n$ is not integral. Even over $K$, $F_n$ forgets the ghost indices not divisible by $n$.

## 3. A multiplicative readout

For any polynomial $f=1+\sum_{i>0}c_iT^i$ define

$$
s(f)=\min_{i>0,\ c_i\ne0}\frac{v(c_i)}{i},\qquad s(1)=+\infty .
$$

For a nonconstant polynomial over a splitting field write $f=\prod_i(1-\alpha_iT)$ with nonzero $\alpha_i$. Then $s(f)=\min_i v(\alpha_i)$. Each elementary symmetric product gives the lower bound. If exactly $r$ of the $\alpha_i$ have minimum valuation, their product is the unique term of least valuation in degree $r$, so it cannot cancel. Thus on these polynomials

$$
s(f\oplus g)=\min(s(f),s(g)),\qquad s(f\star g)=s(f)+s(g).
$$

Indeed the first operation joins multisets and the second takes all pairwise products. These rules concern the semiring of finite alphabets, without formal subtraction. They do not give a homomorphism from the full Witt ring to a tropical semiring.

It follows without any inverse root choice that

$$
s(R_{j^2}(u z^{j^2 k}))=k d.
$$

This also works if the unit varies with $j$. When the value belongs to the value group, it identifies the fractional ideal of $z^k$ in the common discrete valuation ring. For a nonintegral slope an extension of the value group would be needed. It gives no distinguished generator. It cannot recover arbitrary units, relative positions of lattices, or an additive structure relating two different fields.

## 4. Where the apparent repair spends the gain

The first ghosts of the original tuple at $k=1$ have mean valuation $bd$ with $b=(h+1)(2h+1)/6$. Replacing each component by its inverse-root slope gives mean $d$. This yields an invariant comparison of **sizes in the model**. It also divides the $j$th contribution by $j^2$. Keeping $bd$ on one side and using $d$ on the other would silently use two normalizations.

There is no conflict with the [integral obstruction](repair.md). The polynomial $1-z^n T^n$ still reduces to the constant series one modulo $z^n$. The slope divides a valuation by the degree. It does not manufacture a coefficient of valuation $d$ by integral operations. A valid height argument still needs an independent error bound in a single normalization, as stressed in the [Japanese source, pp. 6–7 and 17](sources.md).

The [program](transport.py) computes the finite polynomials over rational numbers. Its eñe multiplication is performed to the full product degree, including the multiplicities.
