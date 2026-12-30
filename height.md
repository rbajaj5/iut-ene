# Bounding the box from two entries of the graded shear

**Result.** In a global version of the [graded model](graded.md) the height of two entries of the change of coordinates bounds the mean increase in log-volume of the whole coordinate box at the selected places. The entries belong to the matrix **before** weighting by the input lattice. The coefficient on their joint height tends to $1/3$ when the last two labels are used. An arithmetic upper bound on this joint height is still required.

## 1. Fix the measured region and normalization

Let $K$ be a number field, $N=[K:\mathbb Q]$. Use the ordinary absolute values extending those of $\mathbb Q$, including $|p|_v=p^{-1}$ for $v\mid p$, and weights $\lambda_v=[K_v:\mathbb Q_v]/N$ with the usual real or complex local degree at infinity. Write

$$
H(x_0:\cdots:x_m)=\sum_v\lambda_v\log\max_j |x_j|_v.
$$

This **logarithmic** height is invariant under common rescaling by the product formula. The code checks its exponential over the rationals.

Choose **global** $z,t\in K^\times$, $w=z/t$, $k\ge1$, $h\ge3$ and a nonempty set $S$ of finite places with $|w|_v=1$ and $|z|_v<1$. This shared realization is an extra hypothesis. It does not follow from separate local choices of $t$. Put

$$
r_j=j^2-1,\quad U=w^k,\quad V=z^k,\quad c_j=U^{r_j}-V^{r_j},
\quad G=I+\sum_{j=2}^h c_j E_{j1},\quad D=\operatorname{diag}(z^{k j^2}).
$$

Take $L_v=GD O_v^h$, and $B_v$ the product of its coordinate ideals. Give $O_v^h$ Haar measure one. The goal is to bound the increase from the lattice to its **entire box**,

$$
\mathcal E_S=\frac{1}{hN}\sum_{v\in S}\log\frac{\mu_v(B_v)}{\mu_v(L_v)},
\qquad \gamma_h=\frac1h\sum_j r_j=\frac{(h-1)(2h+5)}6.
$$

For an upper bound alone, integrality of $G$ at $S$ gives $B_v\subset z^k O_v^h$. Also $\det G=1$. Haar measure scales on $K_v$ by $|x|_v^{[K_v:\mathbb Q_v]}$. Consequently

$$
\mathcal E_S\le\gamma_h\sum_{v\in S}\lambda_v\log |U/V|_v
\le\gamma_h H(U:V). \tag{1}
$$

The second inequality uses $H(U:V)=\sum_v\lambda_v\log^+|U/V|_v$. There is no renormalization of the weights over $S$. In fact the first inequality is sharp because the first column reaches the minimum valuation in every row. The proof of the upper estimate does not require that witness. The same box occurs for a union over more unit choices at these places if it contains this shear and every other matrix is integral with the same $D$.

## 2. The eñe step eliminates the input weights

Let $C=[U]\ominus[V]=(1-UT)/(1-VT)$ in the [Witt convention](witt.md). Then $c_j=\mathrm{gh}_{r_j}(C)$. Pick $2\le i<j\le h$ and abbreviate

$$
r=r_i,\quad s=r_j,\quad g=\gcd(r,s),\quad a=r/g,\quad b=s/g,\quad d_*=r(b-1).
$$

Form the two first ghosts of $[c_i]^{\star b}$ and $[c_j]^{\star a}$. Their ratio is $c_i^b/c_j^a$. This choice balances the weights since $rb=sa$. The scalar powers here are eñe powers of Teichmüller lifts of **ghost values**. In general $[c_i]$ differs from the Witt vector $F_r(C)$. The construction can equally be performed with scalar powers after taking ghosts.

**Two-entry bound.** With the explicit constant $C_{a,b}$ below,

$$
\boxed{\displaystyle
\mathcal E_S\le
\frac{\gamma_h}{d_*}\left(H(c_i^b:c_j^a)+\log C_{a,b}\right)
\le \frac{\gamma_h b}{d_*}\left(H(1:c_i:c_j)+\frac{\log C_{a,b}}{b}\right).} \tag{2}
$$

The right sides use only entries of $G$ and the labels. No weighted matrix $GD$, determinant, volume or value of $t$ is needed to **evaluate** them. Proving their hypotheses and bounding the heights uniformly are separate tasks. This argument uses the product formula and a polynomial estimate in addition to the eñe multiplication law.

### Proof of the polynomial estimate

Let $n\in\{1,\ldots,b-1\}$ be inverse to $a$ modulo $b$, $m=(na-1)/b$ and $L=\min(n+m,b-n+a-m)$. Thus there is a relation $\alpha a-\beta b=\pm1$ with nonnegative coefficients and $\alpha+\beta=L\le b$. Set

$$
M=\max(a,b-a),\qquad C_{a,b}=L^b\lceil b/2\rceil^{b-a} b^M .
$$

For $X=U^g$ and $Y=V^g$, cancel $(X-Y)^a$ in the projective pair

$$
P=\frac{(X^a-Y^a)^b}{(X-Y)^a},\qquad
R=\frac{(X^b-Y^b)^a}{(X-Y)^a}.
$$

Both are polynomials of degree $a(b-1)$. A place of $S$ ensures $U/V$ is not a root of unity, so neither entry vanishes. We have $(P:R)=(c_i^b:c_j^a)$. We bound their maximum norm from below at each place.

By homogeneity and symmetry of absolute values, divide by the larger coordinate and work at $(1,y)$ with $|y|\le1$. Let $\delta=|1-y|$, $A=|1-y^a|$, $B=|1-y^b|$. Then

$$
\max(|P|,|R|)=\max(A^b,B^a)/\delta^a.
$$

The two powers $y^{\alpha a}$ and $y^{\beta b}$ have consecutive exponents. If the higher exponent is $\alpha a$, write $1-y=(1-y^{\alpha a})-y(1-y^{\beta b})$. Reverse roles otherwise. Geometric series then give $\delta\le L\max(A,B)$ at infinity and $\delta\le\max(A,B)$ at finite places.

* **At infinity**, when $\delta\le2/b$, the geometric sum for $B/\delta$ has absolute value at least $b-\sum_{l=0}^{b-1}l\delta\ge1$. Otherwise $A\ge\delta/L$ gives $|P|\ge (2/b)^{b-a}L^{-b}$, or $B\ge\delta/L$ gives $|R|\ge L^{-a}$. The common lower bound $L^{-b}\lceil b/2\rceil^{-(b-a)}$ covers real and complex places.
* **At finite places**, when $\delta<|b|_v$, the geometric sum differs from $b$ by at most $\delta$, so $|R|=|b|_v^a$. Otherwise $A\ge\delta$ gives $|P|\ge |b|_v^{b-a}$, or $B\ge\delta$ gives $|R|\ge1$. Thus the lower bound is $|b|_v^M$.

Restore the scale, take weighted logarithms and add. The finite loss is at most $M\log b$ by the product formula. The archimedean weights sum to one. Since $H(X:Y)=gH(U:V)$, we obtain

$$
d_* H(U:V)\le H(c_i^b:c_j^a)+\log C_{a,b}.
$$

This proves the first bound in (2) by (1). For the second, at every place $\max(|c_i|^b,|c_j|^a)\le\max(1,|c_i|,|c_j|)^b$.

## 3. Coefficient and sharpness

Take $i=h-1$, $j=h$. Then $r=h(h-2)$, $s=h^2-1$, $g=\gcd(h-2,3)$, so $b$ grows quadratically in $h$. Thus

$$
\frac{\gamma_h b}{r(b-1)}=\frac13+O(1/h),\qquad
\frac{\log C_{a,b}}{b}\le 3\log b .
$$

This gives a sufficient arithmetic target. For instance, **if** a joint estimate $H(1:c_{h-1}:c_h)\le hD_0+E_0$ were proved with independent data, (2) would give a mean loss at most $(1/3+O(1/h))(hD_0+E_0+3\log b)$. Separate bounds on two heights cannot simply be replaced by their maximum because different places can dominate them. No such joint arithmetic estimate is assumed in (2).

The limiting coefficient $1/3$ cannot be decreased uniformly for this model. Fix a rational prime $p$, take $K=\mathbb Q$, $z=t=p^m$, $w=1$, $k=1$, $S=\{p\}$. Direct computation gives

$$
\mathcal E_S=\gamma_h m\log p,\qquad
H(1:c_{h-1}:c_h)=\log(p^{m(h^2-1)}-1).
$$

For fixed $h$ the ratio tends to $\gamma_h/(h^2-1)$ as $m$ increases. This tends to $1/3$ as $h$ increases. In particular an additive term depending only on $h,p$ cannot improve that limiting coefficient. At fixed $h,p$, the field, the prime support of $z$, the number of labels, and the Witt expression $[1]\ominus[z]$ as a rule all stay fixed while the box cost grows without bound. The arithmetic of an actual elliptic curve is absent from this example. It is no counterexample to a conjecture about such curves.

## 4. A second check using just one label

Let $s=h^2-1$, $A=U^s$, $B=V^s$ and $T_0=[A]\ominus[B]$. Set $\xi=\mathrm{gh}_1(T_0)$ and $\eta=\mathrm{gh}_2(T_0)$. Then $\mathrm{gh}_1(T_0\star T_0)=\xi^2$ and

$$
(\eta+\xi^2:\eta-\xi^2)=(2A(A-B):2B(A-B))=(A:B).
$$

The projective height of a sum and difference is at most the original pair height plus $\log 2$. Therefore

$$
\mathcal E_S\le\frac{\gamma_h}{s}\big(H(\xi^2:\eta)+\log 2\big).
$$

This version uses two ghosts of one Witt coefficient, equivalently the same row at degrees $k$ and $2k$. It also explains the limitation. The coefficient can encode the full unknown scale. Extracting that scale by an identity does not supply a uniform bound on it.

### Sharp bound from consecutive ghosts

For $u_n=\mathrm{gh}_n(T_0)=A^n-B^n$, there is an exact limit

$$
\lim_{n\to\infty}\frac{H(1:u_n:u_{n+1})}{n}=H(1:A:B).
$$

To see this, use the two identities

$$
u_{n+1}-Bu_n=(A-B)A^n,\qquad
u_{n+1}-Au_n=(A-B)B^n.
$$

With $m_v=\max(1,|A|_v,|B|_v)$ and $\epsilon_v=2$ at infinity and $1$ elsewhere, the local maximum $D_v=\max(1,|u_n|_v,|u_{n+1}|_v)$ is at most $\epsilon_v m_v^{n+1}$. Whenever $m_v>1$ it is at least $|A-B|_v m_v^{n-1}/\epsilon_v$. At finite places with $m_v=1$ it equals one. The remaining set of places is finite, so the normalized logarithms converge as claimed.

Since $H(A:B)\le H(1:A:B)$, (1) now gives

$$
\mathcal E_S\le \frac{\gamma_h}{h^2-1}
\lim_{n\to\infty}\frac{H(1:u_n:u_{n+1})}{n}.
$$

The prime-power family in §3 attains equality for **every** $h$. Taking more ghosts removes the finite constant but retains the whole height in the worst case. For these same examples $u_n=1-p^{m n(h^2-1)}$. Any proposed proof of sublinear growth in $n$ must therefore invoke additional restrictions.

## 5. Scope for IUT

The [Japanese source](sources.md) discusses a distortion scale and a volume step. The joint height in (2) is our own input. A proof about the intended comparison must derive common arithmetic data or a valid substitute, prove that the chosen box and measure model the required region, bound the heights from the permitted invariants, and account for the other places. The [actual union estimate](union.md) does not automatically bound this box. The [finite-prime determinant formula](adelic.md) independently checks the sharp family.

[Exact implementation](height_bound.py) · [Tests](test_height_bound.py) · [Audit guide](AUDIT.md)
