# Prescribing excess at finitely many bad primes

**Result.** Fix a nonempty finite set $S$ of rational primes. Assign any positive integers $m_p$ for $p\in S$. There are infinitely many semistable elliptic curves over $\mathbb Q$ with split multiplicative reduction of type $I_{m_p}$ there and discriminant exponent **one at every other bad prime**. One can also impose good reduction on any prescribed finite set disjoint from $S$.

Write $M=|\Delta_{\min}|$ and $N$ for the conductor. For each $\epsilon>0$ the curves can satisfy $M\le N^{1+\epsilon}$. Consequently even this strong global constraint permits arbitrarily large excess $\sum_{p\in S}(m_p-b)_+\log p$ at the selected primes for fixed $b\ge1$. The other primes vary.

## A family with no exceptional primes

For $u>0$ integral take

$$
E_u\colon y^2+xy=x^3+u,\quad c_4=1,\quad c_6=-1-864u,
\quad \Delta=-u(1+432u).
$$

These formulas follow from $(b_2,b_4,b_6,b_8)=(1,0,4u,u)$. An integral change to smaller discriminant valuation would give negative valuation to $c_4$, so the equation is minimal everywhere. At $p\mid u$ the node at the origin has distinct tangent lines $y=0$ and $y=-x$ even in characteristic two. If $p\mid1+432u$, then $p\ge5$. Completing the square gives $(y+x/2)^2=x^3+x^2/4+u$ with a double root at $x=-1/6$ and nonzero quadratic coefficient $-1/4$ after translation. Hence all bad fibers are multiplicative, with [conductor exponent one](https://www.lmfdb.org/knowledge/show/ec.conductor). In particular 2 and 3 require no extra factors.

Set $A=\prod_{p\in S}p^{m_p}$, $u=A h$, $B=1+432Ah$. We want $h$ coprime to $A$ with $h$ and $B$ squarefree. Since $\gcd(Ah,B)=1$, these conditions give exactly

$$
N=\operatorname{rad}(A)hB,\qquad M=AhB,\qquad
\frac M N=\frac A{\operatorname{rad}(A)}.
$$

## Squarefree sieve with prescribed units

At each selected prime prescribe any unit residue of $h$ modulo any fixed positive power of $p$. At a prime $q$ where good reduction is prescribed, choose $h$ modulo $q$ avoiding $0$ and any solution of $1+432Ah\equiv0$. This is possible since the second restriction is vacuous at 2 and 3. Combine these conditions into one progression modulo $Q$ by the Chinese remainder theorem. Neither $h$ nor $B$ is divisible by a prime of $Q$.

For each other prime $q$, at most two classes modulo $q^2$ violate squarefreeness. For a fixed cutoff $Y$ the density in the positive integers surviving all these tests through $Y$ is at least

$$
\delta=Q^{-1}\prod_{q\nmid Q}(1-2/q^2)>0
$$

by the Chinese remainder theorem and convergence of $\sum q^{-2}$. For $h\le X$ any larger offending prime satisfies $q\le\sqrt{1+432AX}$. The number discarded by them is at most

$$
2X\sum_{j>Y} j^{-2}+2\sqrt{1+432AX}.
$$

First choose $Y$ making the coefficient of $X$ less than $\delta/2$, then let $X$ grow with $A,Q,Y$ fixed. This proves positive lower density and hence infinitely many choices. Their $j=1/\Delta$ are distinct. As $N$ grows, eventually $N^\epsilon\ge A/\operatorname{rad}(A)$, proving the global assertion. This argument gives no uniform small bound on the first suitable $h$ as $A$ varies.

## What the eñe product can distinguish

Fix a precision $L\ge1$ and root order $r\ge1$. At each $p\in S$ let $d_p=L+2v_p(r)$. Take $m_p$ divisible by $r$ with $m_p\ge\max(d_p,rL)$. Choose the permitted unit residues so that

$$
-(A/p^{m_p})h\equiv1\pmod{p^{d_p}}.
$$

Since $432Ah$ vanishes modulo $p^{d_p}$, we have $\Delta/p^{m_p}\equiv1$ to the same precision. For the genuine local Tate parameter $q_p$, the [Tate expansion](conductor.md) gives $1/j=q_p+O(q_p^2)$ with integral coefficients. Here $1/j=\Delta$, so $q_p/p^{m_p}\equiv1\pmod{p^{d_p}}$ as well. Hensel's lemma at 1 for $X^r-q_p/p^{m_p}$ gives a unit $v_p^*$ with $(v_p^*)^r=q_p/p^{m_p}$ and $v_p^*\equiv1\pmod{p^L}$, since $d_p>2v_p(r)$ and $d_p-v_p(r)\ge L$. This includes primes dividing $r$.

Thus the actual local root $z_p=p^{m_p/r}v_p^*$ and its normalized unit reduce to 0 and 1 respectively modulo $p^L$. In the [big Witt convention](witt.md), the corresponding letters reduce to Witt zero and the multiplicative identity. Any fixed expression using these reduced inputs, fixed integral coefficients, Witt addition, eñe multiplication, Frobenius and ghosts gives identical reduced outputs regardless of how large the $m_p$ become. Indeed the operations commute with reduction by their integral Euler-factor formulas. Hence **no finite upper bound** for the selected excess can depend only on those residue data, the selected primes and their conductor exponents.

This obstruction is specific to fixed precision. In exact arithmetic the first ghost of $[z_p]^{\star r}$ equals $q_p$ and its valuation recovers $m_p$. It does not bound $m_p$ by the local conductor exponent. Data from the varying primes or a genuinely global argument remain available. This is a statement about the proposed eñe method, with no conclusion about the validity of IUT.

## Reproducible pair

For $p=2$, $r=14$, $L=2$, both rows give the same reductions described above. The excess at slope six is $22\log 2$ and $36\log 2$, respectively.

| $m_2$ | $h$ | Factorization of $1+432\cdot2^{m_2}h$ |
| --- | --- | --- |
| 28 | $5\cdot163$ | $19\cdot1259\cdot34687\cdot113903$ |
| 42 | $239$ | $41\cdot10711\cdot504197\cdot2050819$ |

[Exact checks](test_local_excess.py) verify the invariants, nodes, factorizations, local congruences and Witt reductions. They use $\Delta$ as a proxy for $q_p$ only to the precision justified above. Run `python3 -B -m unittest -v test_local_excess`.
