# A Galois test for the additive shear

The [Japanese notes, pp. 9–11](sources.md) distinguish units from values and discuss the Galois action on units. In the [split model](transport.md), units act by a common scalar. Every linear map commutes with those scalars. Even the ordinary entrywise Galois action commutes with the [shear](hulls.md) when its coefficient belongs to the base field. To obtain a stronger test, we **add** an action on the entire tuple by transporting the action on the rooted input. Its extension to the whole ambient space is a model assumption.

## One transported action

Let $K/F$ be a finite Galois extension of discretely valued local fields of characteristic zero. Normalize $v_K$ so $v_K(K^\times)=\mathbb Z$ and $v_K(F^\times)=e\mathbb Z$. Let $O=O_K$, take $z\in K^\times$ with $z^{2\ell}\in F^\times$, $d=v_K(z)>0$. Use $h$ labels and put

$$
D=\operatorname{diag}(z^{j^2}),\qquad A=z^{-1}D,\qquad
\rho_k(\sigma)=A^k\sigma A^{-k},\quad k\ge0.
$$

Here $\sigma\in\operatorname{Gal}(K/F)$ acts entrywise on $K^h$. The action is semilinear, with $i$th output $(\sigma z/z)^{k(1-i^2)}\sigma(x_i)$. It preserves $O^h$ because the multiplier is a unit. Writing $\mathbf1=(1,\ldots,1)$, the unit-preserving image of $u z^k$ is $A^k(u z^k\mathbf1)$. Applying $\rho_k(\sigma)$ replaces the scalar input by $\sigma(u z^k)$, leaving the chosen $A$ fixed.

Use the split lattice $O^h$. When the residue characteristic $p>h$, arbitrary square ghosts can be prescribed even over ramified $O$, since the new Witt coordinate at index $j^2$ has unit coefficient $j^2$. For smaller $p$ the split lattice is an independent assumption.

**Sharp bound.** Take the box of the union of $gDO^h$ over $g\in\mathrm{GL}_h(O)$ commuting with every $\rho_1(\sigma)$. The exponent of the $i$th coordinate ideal, in units of $v_K$, is exactly

$$
r_i=d+\big((i^2-1)d\bmod e\big),
$$

where the residue lies in $[0,e-1]$.

**Proof.** Commutation means $A^{-1}gA\in M_h(F)$, equivalently $g_{ij}\in z^{i^2-j^2}F$. Every nonzero $g_{ij}z^{j^2}$ has valuation at least $d$ by integrality and congruent to $i^2 d$ modulo $e$. Row sums cannot decrease the lower bound. Let $\pi_F$ be a uniformizer of $F$. The single matrix

$$
g=I+\sum_{i=2}^h z^{i^2-1}\pi_F^{-\lfloor(i^2-1)d/e\rfloor}E_{i1}
$$

has integral entries, determinant one and the required commutation property. Its first column acting on $z e_1$ attains every bound simultaneously.

For $h\ge3$ the box equals $zO^h$ exactly when $e\mid d$, by $\gcd(3,8)=1$ from labels 2 and 3. For $h=2$ the condition is $e\mid3d$.

## A single operator across all powers

We still form the box over the union of all qualifying operators. The [graded construction](graded.md) separately tests whether one operator can work by itself and also preserve multiplication on the packets.

Requiring the **same** $g$ to commute also at $k=0$ forces $g$ to have entries in $F$. Write $m$ for the order of $z$ in $K^\times/F^\times$, so $m\mid2\ell$. A nonzero entry then requires $i^2\equiv j^2\bmod m$. Conversely every integral invertible matrix over $F$ supported on those blocks commutes at every $k$. Permutations within the blocks show that the exact box exponents are

$$
r_i^{\mathrm{all}}=d\min\{j^2:1\le j\le h,\ j^2\equiv i^2\bmod m\}.
$$

For $h\ge3$ coverage now holds exactly when $z\in F$. In fact the particular shear $S_c(x)=x+c(x_1-x_2)\mathbf1$ with $c\ne0$ already forces $z\in F$ under $\rho_1$ alone. Its first diagonal entry $1+c$ forces $c\in F$, then its first column forces $z^3,z^8\in F$.

## Two checks at 29

Take $F=\mathbb Q_{29}$, $\ell=7$, $h=3$.

* **Totally ramified.** Let $z^{14}=29$, $K=F(z)$. The powers of $4$ modulo $29$ give all fourteen simple roots of $X^{14}-1$. Hensel lifting gives a primitive root $\zeta\in F$ reducing to $4$. Eisenstein gives degree and ramification index $14$, so $d=1$. All roots $\zeta^a z$ lie in $K$, and $\sigma(z)=\zeta z$ generates the cyclic group. The diagonal weights of $\rho_1(\sigma)$ reduce to $(1,5,7)$. On the first basis vector, $\rho_1(\sigma)S_1$ gives $(2,5,7)$ modulo $z$, whereas $S_1\rho_1(\sigma)$ gives $(2,1,1)$. The sharp hull is $(1,4,9)$. Even the full permitted family fails to recover $(1,1,1)$.
* **Unramified.** Let $K=F(\sqrt2)$ and $z=29\sqrt2$. Since $2^{14}\equiv-1\bmod29$, $X^2-2$ is irreducible and separable modulo $29$. Thus $e=d=1$ and $m=2$. The one-action hull has exponents $(1,1,1)$, while all powers together give $(1,4,1)$.

Run `python3 -B -m unittest -v test_kummer` from the repository root. The [tests](test_kummer.py) check the [formulas](kummer.py) by enumerating residue characters and possible leading monomials in the tame example. These are exact local comparisons. We have no derivation of this whole-space Galois constraint or its volume normalization for IUT.
