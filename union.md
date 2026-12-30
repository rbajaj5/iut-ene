# An independent volume estimate for the union of graded images

A single parameter drives all the [graded eñe shears](graded.md). Counting its distinguishable powers gives an upper bound on the **actual union** that can be exponentially smaller than the volume of the coordinate box containing it.

Let $K/F$ be a finite extension of $p$-adic fields with ramification index $e$ and residue degree $f$. Write $O=O_K$, $q=p^a$ for the cardinality of the residue field of $F$, $Q=q^f$ for that of $K$, and $e_0=v_F(p)$. Normalize both valuations to have value group $\mathbb Z$. Thus $v_K|_F=e v_F$. Take $z\in K$ with $d=v_K(z)>0$ and $e\mid d$. Fix $h\ge2$, $k\ge1$ and put

$$
r_i=i^2-1,\qquad n=kd,\qquad S=\sum_{i=1}^h i^2,\qquad M=n r_h/e.
$$

Normalize additive Haar measure by $\mu(O^h)=1$. Take the split lattice and allow **every** $t\in F^\times$ of valuation $v_K(t)=d$. With $D=\operatorname{diag}(z^{i^2})$ let

$$
G_{k,t}=I+\sum_{i=2}^h\left((z/t)^{k r_i}-z^{k r_i}\right)E_{i1},
\qquad Y_k=\bigcup_t G_{k,t}D^k O^h .
$$

This is a compact set, as the parameter set and input lattice are compact and the action is continuous.

**Volume theorem.** The one-lattice volume is $Q^{-nS}$. For fixed fields, $h$ and $d$,

$$
\mu(Y_k)\le Q^{-nS}q^M
=Q^{-n(S-r_h/[K:F])},\qquad
\lim_{k\to\infty}\frac{-\log_Q\mu(Y_k)}{kd}=S-\frac{r_h}{[K:F]}.
$$

For $h\ge3$ the exponent on the right exceeds $h$ by at least $\sum_{i=2}^{h-1}(i^2-1)$. Yet even one image has box volume $Q^{-nh}$. This distinction persists with all the units available at once.

## Count common choices using eñe powers

Choose one $t_0$ and write $w_0=z/t_0$. As $t$ varies, $z/t=w_0u$ with $u\in O_F^\times$. The varying terms of the shear are the first ghosts

$$
g_1\left([w_0]^{\star k r_i}\star [u]^{\star k r_i}\right)=(w_0u)^{k r_i}.
$$

The same $[u]$ occurs at every label. Divide the output by $z^k$ and then add $z^{k r_i}$ times its first coordinate to coordinate $i>1$. The second operation has determinant one. In this chart, conditionally on the first coordinate $x\in O$, the remaining coordinates lie in the union over $u$ of boxes

$$
\prod_{i=2}^h\left(x(w_0u)^{k r_i}+\mathfrak p_K^{n r_i}\right).
$$

For $s=v_K(x)<\infty$, set $m_i=\max(0,n r_i/e-\lfloor s/e\rfloor)$ and $N_i=k r_i$. Two boxes agree precisely when their parameters have the same image under

$$
u\longmapsto (u^{N_i}\bmod \mathfrak p_F^{m_i})_{i>1,\ m_i>0}.
$$

Otherwise they are disjoint, since they are cosets of one subgroup. Denote the image size by $C_s$, taking $C_s=1$ for an empty list. The first coordinate $x=0$ has measure zero. Restoring the scale contributes $Q^{-nh}$ and one fiber box contributes $Q^{-n(S-h)}$. By summing the measures of valuation shells,

$$
\mu(Y_k)=Q^{-nS}(1-Q^{-1})\sum_{s\ge0}Q^{-s}C_s
=Q^{-nS}\left((1-b)\sum_{j=0}^{M-1}b^j C_{ej}+b^M\right),
\qquad b=Q^{-e}.
$$

The second equality groups $e$ consecutive shells of identical precision. The parameter count satisfies $C_{ej}\le(q-1)q^{M-j-1}$ for $0\le j<M$. Substitution gives the finer upper bound

$$
\mu(Y_k)\le Q^{-nS}
\left((1-b)(q-1)q^{M-1}\frac{1-(b/q)^M}{1-b/q}+b^M\right).
$$

In particular every count is at most $q^M$. This proves the upper estimate independently of the target box.

## A lower bound at every prime

Put $U_c=1+\mathfrak p_F^c$ and $c=1+\lfloor e_0/(p-1)\rfloor$. For $y\in U_c$ different from one,

$$
v_F(y^N-1)=v_F(y-1)+e_0 v_p(N).
$$

For exponents prime to $p$, expand about one and use the unit linear coefficient. For exponent $p$ the linear term has valuation $e_0+v_F(y-1)$, strictly below every other term by the choice of $c$. Iteration proves the formula.

At $s=0$ restrict the parameter to $U_c$ and use the last coordinate alone. The kernel inside $U_c$ is $U_{\max(c,M-e_0v_p(N_h))}$. Each successive quotient has size $q$. Hence

$$
\mu(Y_k)\ \ge\ Q^{-nS}
\max\left(1,(1-Q^{-1})q^{\max(0,M-c-e_0v_p(N_h))}\right).
$$

Since $v_p(N_h)=O_h(1+\log k)$, this proves the claimed limit, including degrees divisible by the residue characteristic.

## Exact counts for the implementation

If $m_h=0$ use $C_s=1$. Otherwise let $J=\{i>1:m_i>0\}$. The residue roots of unity and principal units split by lifting the simple roots of $X^{q-1}-1$. The former are cyclic. Their image has order

$$
R=\frac{q-1}{\gcd(q-1,\{N_i:i\in J\})}.
$$

The remaining factor of $C_s$ is the image size on $U_1$.

* If $p\nmid N_h$, the last power preserves principal-unit depth, so $C_s=R q^{m_h-1}$ for any $F$.
* If $e_0<p-1$, the depth formula holds on $U_1$. Let $B=\max(1,\max_{i\in J}(m_i-e_0v_p(N_i)))$. The kernel there is $U_B$, so $C_s=R q^{B-1}$.
* If $p=2$ and $e_0=1$, use the same $B$ and count, except divide by two if $B\ge2$ and no odd $N_i$ has $m_i\ge2$. Indeed an odd power requires $v_F(y-1)\ge m_i$. For even $N_i$, factoring $y^2-1$ and applying the depth formula on $U_2$ requires $\max(v_F(y-1),v_F(y+1))\ge m_i-v_2(N_i)$ because the smaller valuation is one. The extra factor comes from the two disjoint kernel cosets $U_B$ and $-U_B$ when both signs are allowed.

The [program](union_volume.py) gives both bounds for every allowed input. Outside these exact-count cases it declines to supply an exact volume unless the degree or label count makes the union trivial.

## Numerical checks and the remaining gap

With $F=K=\mathbb Q_2$, $h=3$, $k=d=1$ the successive counts are $16,8,2,1,1,\ldots$. Thus

$$
\underbrace{1/16384}_{\text{one lattice}}
<\underbrace{83/131072}_{\text{union}}
<\underbrace{1/8}_{\text{box}}.
$$

At $F=K=\mathbb Q_{29}$ with the same $h,k,d$, the counts are $28\cdot29^{7-s}$ for $s=0,1,2$, then $7\cdot29^{7-s}$ through $s=7$, then one. The union has volume at most $29^{-6}$ while the box has volume $29^{-3}$.

Run `python3 -B -m unittest -v test_union_volume` from the repository root. The [tests](test_union_volume.py) enumerate entire image sets in small finite quotients without the counting formula. They also check a sixth-power image over the unramified quadratic extension of $\mathbb Q_2$.

A box permits its coordinates to vary independently. In the union, fixing the first coordinate leaves only one unit for all remaining centers. The upper bound exploits precisely that restriction. Since $Y_k$ is contained in the box, an upper bound on $Y_k$ cannot be passed to the box by monotonicity. Applying the estimate further would require a separate reason to measure this union or a bound on the enlargement that preserves the gain.
