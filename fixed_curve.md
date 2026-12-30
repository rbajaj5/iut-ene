# Fixed curve, fixed finite divisor, unbounded auxiliary height

**Claim in the split model.** Even specifying every finite valuation of $t$ on a fixed number field, with a fixed semistable elliptic curve, does not bound the height of **every** admissible $t$. In the same example a minimum-height choice exists and is explicit. These are different quantifiers.

## 1. A local root for an actual curve

Take $E/\mathbb Q$ given by $y^2+y=x^3-x^2$ ([LMFDB 11.a3](https://www.lmfdb.org/EllipticCurve/Q/11/a/3)). Its invariants are

$$
c_4=16,\qquad c_6=-152,\qquad\Delta_{\min}=-11,\qquad
j=-4096/11,\qquad N_E=11 .
$$

The discriminant valuation is one at 11 and zero elsewhere, which proves minimality. The special fiber at 11 has a node at $(8,5)$ whose tangent cone in translated coordinates is $Y^2-X^2$. Thus reduction is split multiplicative, of type $I_1$ and conductor exponent one.

Write $q_{11}$ for its Tate parameter. The [Tate expansion and uniformization, §5.3](https://people.math.wisc.edu/~nboston/869.pdf#page=76) give $j=q_{11}^{-1}+744+O(q_{11})$. Hence

$$
v_{11}(q_{11})=1,\qquad \frac{q_{11}}{-11}\equiv 4096^{-1}\equiv 3\pmod{11}.
$$

Set $\ell=7$ and choose $\alpha^{14}=-11$. Since $4^{14}\equiv3\pmod{11}$ and $14\cdot4^{13}$ is a unit at 11, Hensel lifting gives $u\in\mathbb Z_{11}^{\times}$ with $u^{14}=q_{11}/(-11)$. Thus $z_{\rm loc}=u\alpha$ is a genuine fourteenth root of the local parameter.

## 2. The fixed field and the two invariants

Set $\beta=\alpha^7$, $B=\mathbb Q(\beta)$, $K_0=\mathbb Q(\alpha)$ and $K=K_0(\sqrt5)$. The polynomial $X^{14}+11$ is Eisenstein at 11, so $[K_0:\mathbb Q]=14$ and 11 is totally ramified there. Here $\beta^2=-11$ and $|\mathrm{disc}(B)|=11$.

Over $B$, the power basis for $X^7-\beta$ has relative discriminant generated up to sign by $7^7\beta^6$. It is maximal away from 7 and 11 by its discriminant. At the prime over 11 it is maximal by Eisenstein, since $\beta$ is a uniformizer. The prime 7 is inert in $B$ because $-11\equiv3$ is nonsquare modulo 7. At that prime, translate the polynomial by replacing $X$ with $X-\beta$. Its constant term is $1330\beta$, of valuation one, and the other nonleading coefficients are divisible by 7. This is another Eisenstein basis, generating the same order. Taking the norm of the relative discriminant gives

$$
|\mathrm{disc}(K_0)|=11^7\,7^{14}\,11^6=7^{14}11^{13}.
$$

The discriminant 5 of $\mathbb Q(\sqrt5)$ is coprime to this integer. The two fields are disjoint because 5 ramifies in the quadratic field and is unramified in $K_0$. The product of their integral bases is integral and maximal. Indeed, locally at each rational prime at least one factor is unramified, so tensoring its integer ring with the other gives a product of unramified integer rings over the latter. The trace matrix is the tensor product of the trace matrices. Therefore

$$
[K:\mathbb Q]=28,\qquad |\mathrm{disc}(K)|=7^{28}11^{26}5^{14}.
$$

The prime 11 splits in $\mathbb Q(\sqrt5)$ since $4^2\equiv5\pmod{11}$. There are two places of $K$ above 11, both with ramification index 14 and residue degree one. At both places the curve has split multiplicative type $I_{14}$, since the Tate valuation becomes 14 with the integral normalization. Good reduction stays good elsewhere. Thus the conductor ideal has norm $11^2$. For comparison the minimal elliptic discriminant ideal has norm $11^{28}$. With natural logarithms the normalized **field** discriminant and conductor terms are

$$
\frac{\log|\mathrm{disc}(K)|}{28}
=\log 7+\frac{13}{14}\log 11+\tfrac12\log5,
\qquad
\frac{\log\mathrm N\mathfrak f_{E/K}}{28}=\frac{\log 11}{14}.
$$

## 3. Changing only the unit

Use the [height convention](height.md) with $S$ the two places over 11, $z=\alpha$, $k=1$, $h=3$. Define

$$
\epsilon=\frac{1+\sqrt5}{2},\qquad t_m=\alpha\epsilon^m,\qquad
w_m=z/t_m=\epsilon^{-m},\qquad m\ge0.
$$

The norm of $\epsilon$ from the quadratic field is $-1$. Consequently all $t_m$ are integral and generate the same ideal. In integral normalization $v(t_m)=1$ at both places over 11 and zero at every other finite place. The units $w_m$ introduce no new finite support.

Every complex image of $\alpha$ has modulus $11^{1/14}$. Exactly half the embeddings send $\epsilon$ to a number of modulus $\epsilon$ and the other half to one of modulus $\epsilon^{-1}$. Since $\epsilon>3/2>11^{1/14}$, the logarithmic heights are

$$
H(1:t_0)=\frac{\log11}{14},\qquad
H(1:t_m)=\frac12\left(\frac{\log11}{14}+m\log\epsilon\right)\quad(m\ge1).
$$

This proves the unboundedness. Conversely, for **any** $t$ with the prescribed valuations at $S$, the product formula applied to $1/t$ gives $H(1:t)\ge\log(11)/14$. The choice $t_0$ attains the minimum. In this example it equals the normalized conductor term because the two prescribed exponents are both one.

## 4. What the local calculation preserves

The global scalar $z=\alpha$ represents the valuations of the local roots. We make no claim that the local Tate parameter or its root is a global number. In the [graded model](graded.md), take the local base to be $K_v$ itself. A scalar in $\mathbb Q_{11}$ could not have the required valuation $1/14$ in the original normalization. For $i>1$ the off-diagonal entry in column one of the weighted matrix at degree $k$ is

$$
z^{k i^2}(t^{-k(i^2-1)}-1).
$$

The diagonal entry is $z^{k i^2}$. Thus replacing $z$ by $u z=z_{\rm loc}$ with $t$ unchanged multiplies row $i$ by $u^{k i^2}$, also for row one. This preserves the coordinate ideals and the Haar measures of both the lattice and the box. It need not preserve the lattice as a set.

At $k=1$ the two local box-to-lattice ratios are each $11^{14-3}=11^{11}$ for every $m$. Their normalized mean log cost is $11\log(11)/42$. It stays fixed even as the global auxiliary height diverges.

The example rules out a uniform bound on **all** choices allowed by the model using only these two invariants, even if the entire finite divisor is supplied. It does not rule out a distinguished choice or a separate theorem about its height. No claim about admissibility of the shears in IUT follows.

[Exact arithmetic checks](test_fixed_curve.py) cover the invariants, the local lifting calculation, the trace determinants and the unit family. Run `python3 -B -m unittest -v test_fixed_curve`.
