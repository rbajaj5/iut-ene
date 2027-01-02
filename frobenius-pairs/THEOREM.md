# Which Frobenius maps can we leave out?

[Experiment](README.md) · [Seven applications](KEY.md) · [Earlier case omitting 2](../matrix-pairs/ODD.md) · [Exact checks](check_math.py)

Over $\mathbb Z_3$, omitting 2 lets us choose the ghosts at $2,4,8,\ldots$ independently. Omitting 3 instead forces the ghost at 3 to be 1 modulo 3, the ghost at 9 to match the one at 3 modulo 9, and so on. For example, prescribing $g_3=0$ would force the ordinary coefficient of $T^3$ to be $1/3$ if every other prime is tested.

The same distinction holds over every $\mathbb Z_p$. Here we classify the solutions, count two kinds of finite observations, and determine when an ordinary power becomes rational in the single omitted base prime case.

## Classification

Fix a prime $p$ and **any set of primes** $S$, including the empty set or an infinite one. Use the [big Witt conventions](../witt.md) over $\mathbb Z_p$. Write $[a]=1-aT$, use $\oplus$ for ordinary series multiplication and $\star$ for the eñe product. Let

$$
x_n=g_n(B),\qquad \sum_{n\ge1} x_n T^n=-TB'/B,\qquad
R(d)\ \Longleftrightarrow\ F_d B=B^{\star d}.
$$

Here $B\in 1+T\mathbb Z_p[[T]]$. Ghosts are jointly injective, turn $\star$ into multiplication, and satisfy $g_n(F_d B)=x_{dn}$. Thus $R(d)$ means $x_{dn}=x_n^d$ for **all** $n\ge1$.

**Theorem.** Impose $x_1=1$ and $R(q)$ for every prime $q\notin S$. Write $n=dm$, where $d$ contains all prime factors of $n$ in $S$ with their multiplicities. Then the solutions are in bijection with the following parameters indexed by integers supported on $S$ (including 1).

$$
\lambda_1=1,\qquad \lambda_d\in\mathbb Z_p,\qquad x_{dm}=\lambda_d^m.
$$

* If $p\notin S$, all remaining parameters are free.
* If $p\in S$, choose the roots $\lambda_u$ freely for $p\nmid u$, except for $\lambda_1$. For each such $u$ including 1, choose independent $t_{u,j}\in\mathbb Z_p$ at $j\ge1$ and set

$$
\lambda_{p^j u}=\lambda_{p^{j-1}u}+p^j t_{u,j}.
$$

In particular each chain converges in $\mathbb Z_p$. With $S=\{3\}$ over $\mathbb Z_3$ the whole solution is one chain of units congruent to 1 modulo 3. With $S=\{2,3\}$ there is one chain for every $u=2^e$, and the chains with $e>0$ can start even at zero. With $S$ empty only $B=[1]$ survives.

## Why the parameters suffice

For $a,b\in\mathbb Z_p$, a congruence $a\equiv b\bmod p^h$ with $h\ge1$ gives $a^p\equiv b^p\bmod p^{h+1}$ by binomial expansion, also at 2. Fermat's congruence then gives $a^{p^j}\equiv a^{p^{j-1}}\bmod p^j$ for $j\ge1$.

**Integral ghosts.** A sequence in $\mathbb Z_p$ is the ghost sequence of a unique integral series precisely when

$$
x_{pn}\equiv x_n\pmod {p^{1+v_p(n)}}\qquad(n\ge1).
$$

Indeed every such series has a unique Euler factorization $\prod_{d\ge1}(1-a_dT^d)$ obtained by matching successive coefficients. Its ghosts satisfy $x_N=\sum_{d\mid N} d a_d^{N/d}$. Compare $N=p^j u$ and $N/p$ for $j\ge1$ and $p\nmid u$. Terms unique to $N$ have $p^j\mid d$. For common divisors with $v_p(d)=i<j$ the power difference is divisible by $p^{j-i}$ by the preceding paragraph. This proves necessity. Conversely, suppose the first $N-1$ Euler factors have been obtained. Their product already satisfies the congruence, and matches $x_{N/p}$ if $p\mid N$. Consequently its discrepancy from $x_N$ is divisible by $p^{v_p(N)}$. Divide the discrepancy by $N$ to get $a_N$ in $\mathbb Z_p$. This also proves injectivity.

Iterating the required $R(q)$ forces $x_{dm}=x_d^m$. When $p\notin S$, $x_{pn}=x_n^p$ and $p^{v_p(n)}\mid m$, so the power congruence gives integrality automatically. When $p\in S$, applying the ghost criterion at $p^{j-1}u$ forces precisely the displayed increments. Raising that congruence to the ordinary power $m$ suffices for all other indices since $p\nmid m$. Conversely these assignments satisfy every required $R(q)$ directly. Only finite factorizations of integers were used.

## Return to the shear

In the [local packet model](../graded.md), retain the constants 3 and 27 even when varying the coefficient prime. Require $C_0$ to be Witt zero, $g_1(C_k)=1-27^k$, and

$$
Y_k=[3^{4k}]\oplus(C_k\star[3^k]),\qquad Y_{a+b}=Y_a\star Y_b,\qquad
F_q C_k=C_{qk}\quad(q\notin S\text{ prime})
$$

for nonnegative degrees. Then **all** such families are

$$
C_k=B^{\star k}\ominus[27^k],\qquad B^{\star 0}=[1],
$$

with $B$ as above. Indeed $D_k=C_k\oplus[27^k]$ gives $Y_k=[3^k]\star D_k$ and $D_0=[1]$. At ghost $n$, cancel $3^{(a+b)n}$ in the integral domain $\mathbb Z_p$ to get $D_{a+b}=D_a\star D_b$ by injectivity. Cancellation holds even at 3. Thus $B=D_1$ generates the family. The first ghost gives $x_1=1$, and the Frobenius equations at $k=1$ give exactly $R(q)$. Taking powers proves the converse for every $k$.

## Two counts at the same precision

Let $N,L\ge1$ and let $D$ consist of the integers $1<d\le N$ supported on $S$. Reduce the first $N$ entries modulo $p^L$, using only solutions that lift to the full ring. The numbers of distinct tuples are

$$
\#\text{ghost tuples}=p^{\sum_{d\in D}\max(0,L-v_p(d))},\qquad
\#\text{ordinary coefficient tuples}=p^{L|D|}.
$$

For ghosts one must and need only know each $\lambda_d=x_d$ modulo $p^L$. In increasing order of $d$, each new root gives $p^L$ options. A child at depth $j=v_p(d)>0$ must match its parent modulo $p^j$, giving $p^{\max(0,L-j)}$ options. Every choice lifts by selecting representatives in the prescribed congruence class of the actual parent and continuing each chain.

**Precision lemma.** For two integral series $B,H$ with constant term one, ordinary coefficients through degree $N$ agree modulo $p^L$ if and only if

$$
g_n(B)-g_n(H)\in p^{L+v_p(n)}\mathbb Z_p\qquad(1\le n\le N).
$$

Work modulo $T^{N+1}$ over $\mathbb Q_p$. Since $H$ is a unit, $B-H$ belongs to $I=p^L T\mathbb Z_p[[T]]$ exactly when $B/H-1$ does. Formal log and exp carry $1+I$ and $I$ to each other. Indeed $v_p(k)\le k-1$ and $v_p(k!)=\sum_{r\ge1}\lfloor k/p^r\rfloor\le k-1$ by summing the geometric bound with strict inequality. Thus the $k$th terms stay in $I$. Now read the coefficient $-(g_n(B)-g_n(H))/n$ of $\log(B/H)$. The same proof works degree by degree with no cutoff.

Therefore ordinary observations require $\lambda_d$ modulo $p^{L+v_p(d)}$. These data also suffice, since raising congruent elements to the power $m$ gains at least $v_p(m)$ digits by binomial lifting. For each child its parent is known to $L+j-1\ge j$ digits, so exactly $p^L$ choices remain at precision $L+j$. Roots also give $p^L$ choices, and the preceding lifting argument still applies.

At $p=3$, $S=\{2,3\}$, $N=72$ and $L=4$, the 17 indices in $D$ have counts $(6,5,4,2)$ by depth. The exponents are $6\cdot4+5\cdot3+4\cdot2+2=49$ and $17\cdot4=68$. Even a ghost tuple fixed to this precision leaves $3^{19}$ ordinary tuples. Indeed at depth $j$ each fixed ghost residue permits $p^{\min(j,L)}$ refinements after the parent has been chosen.

## When an ordinary power is rational

Assume now $S=\{p\}$, put $b_j=x_{p^j}$, and let $s$ be a positive integer. The following is an exact threshold for ordinary series powers.

$$
B(T)^s\in\mathbb Q_p(T)\quad\Longleftrightarrow\quad
b_{j+1}=\epsilon b_j^p\ \text{for all }j\ge v_p(s).
$$

For odd $p$ always take $\epsilon=1$. At $p=2$ choose $\epsilon\in\{1,-1\}$ with $\epsilon b_1\equiv1\bmod 4$. This sign matters. The rational series $1/(1+T)$ has $b_0=1$ and $b_j=-1$ for $j\ge1$ at 2.

Write $A=B^\epsilon$ and $c_j=\epsilon b_j$. If $p\nmid m$ then $g_{p^j m}(A)=c_j^m$, since $m$ is odd whenever the sign is negative. At 2, $c_j\equiv1\bmod4$ for every $j\ge1$ by the chain congruences. We must characterize rationality of $A^s$ by $c_{j+1}=c_j^p$ for $j\ge v_p(s)$.

For sufficiency, in formal series over $\mathbb Q_p$ we have

$$
A(T)=(1-c_0T)\prod_{j\ge1}
\left(\frac{1-c_jT^{p^j}}{1-c_{j-1}^pT^{p^j}}\right)^{1/p^j}.
$$

Take every root with constant term one. At index $n=p^h m$ with $p\nmid m$ the logarithmic derivative gives $c_0^n+\sum_{j=1}^h(c_j^{n/p^j}-c_{j-1}^{n/p^{j-1}})=c_h^m$. The tail condition removes every factor beyond $v_p(s)$, and the ordinary power $s$ clears every remaining denominator in the exponents.

For necessity, factor the normalized rational function $A^s$ over an algebraic closure as a finite product $\prod_\alpha(1-\alpha T)^{m_\alpha}$ with nonzero distinct $\alpha$ and signed integer multiplicities. Define $H_j$ by replacing each $\alpha$ by $\alpha^{p^j}$, combining equal terms. Its ghosts are $s\,\epsilon x_{p^j n}$, equal to $s c_j^n$ whenever $p\nmid n$. Hence

$$
K_j=H_j/(1-c_jT)^s
$$

has formal logarithm supported on multiples of $p$. So $K_j(\zeta T)=K_j(T)$ for every $p$th root of unity $\zeta$. In the normalized factorization of $K_j$, multiplicities are constant along each orbit of $p$ nonzero parameters with the same $p$th power. Passing from level $j$ to $j+1$ sums the multiplicities in each orbit. Thus

$$
M_{j+1}(\beta)\equiv s\,\mathbf 1_{\beta=c_j^p}\pmod p,
$$

where $M_j$ records the multiplicities of $H_j$.

First take $p\nmid s$. For large $j$, distinct parameters still present in $H_j$ have distinct $p$th powers. Indeed each pair of original parameters can merge at most once, and there are finitely many pairs. For these $j$, compare ghosts at $n=1+pt$ for all $t\ge0$.

$$
\sum_{\gamma} M_j(\gamma)\gamma(\gamma^p)^t=s c_j (c_j^p)^t.
$$

Distinct bases yield linearly independent sequences by the Vandermonde determinant. Since $c_j$ is a unit, there is a single surviving parameter $\gamma$ with $\gamma^p=c_j^p$ and $M_j(\gamma)\gamma=s c_j$. The ratio $\gamma/c_j$ is thus a **rational** $p$th root of unity. For odd $p$ it is 1. At 2, for all sufficiently large $j$ the parameter at the preceding level was already single, so $\gamma=c_{j-1}^2\equiv1\bmod4$. As $c_j\equiv1\bmod4$, the ratio is again 1.

We have $H_{j+1}=(1-c_{j+1}T)^s$ for large $j$. Whenever this holds, the multiplicity congruence and $p\nmid s$ imply $c_{j+1}=c_j^p$. The orbit sums of the multiplicities of $K_j$ are then all zero. As each orbit has constant multiplicity, $K_j=1$. This descends to $j=0$.

If $p\mid s$, all multiplicities of $H_1$ are divisible by $p$ by the same congruence. Divide them by $p$. The resulting rational function over the algebraic closure has ghosts $(s/p)c_{1+j}^m$ at $p^j m$ for $p\nmid m$. The argument repeats with the shifted sequence. After $v_p(s)$ steps the prime-to-$p$ case gives exactly the claimed tail. This proves necessity. Sufficiency above already gives rationality over the ground field.

These are local Witt-ring statements. They make no claim of priority or of a map realizing the theta link, and leave the global volume question open.
