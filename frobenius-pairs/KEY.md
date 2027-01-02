# What changes the verdict?

[Study](README.md) · [Full prompts](prompts.jsonl) · [Responses](ANSWERS.md) · [Classification and proofs](THEOREM.md)

Throughout, $x_n=g_n(B)$, $x_1=1$, and $R(d)$ means $x_{dn}=x_n^d$ for all $n$. The ground ring is $\mathbb Z_3$. We use the classification to specify a whole ghost sequence by its values on indices supported on the omitted primes. Each counterexample below has $x_1=1$.

A useful cancellation fact is that odd powers are injective on $\mathbb Z_3$. For equal nonzero powers the ratio is a unit and an odd root of unity, hence 1 modulo 3. For $z\in1+3\mathbb Z_3$ different from 1,

$$
v_3(z^m-1)=v_3(z-1)+v_3(m)\qquad(m\ge1).
$$

Indeed the geometric sum is a unit for $3\nmid m$, and cubing adds exactly one by binomial expansion. This rules out a nontrivial ratio. The only roots of unity in $\mathbb Q_3$ are therefore $\pm1$ since the square of any unit lies in $1+3\mathbb Z_3$.

## Powers

[Read both trials](ANSWERS.md#powers). Omit 3 and write $b_j=x_{3^j}$.

**g4p · Yes.** From $R(9)$ and $R(27)$ we obtain $x_{3n}^9=x_{27n}=x_n^{27}$. Cancel the ninth powers to get $R(3)$. Every prime is now covered, so all ghosts are 1.

**f7a · No.** Set $b_{2s}=1$ and $b_{2s+1}=10^{9^s}$ for all $s\ge0$. The latter differs from 1 by an element of valuation $2+2s$, enough for the edges entering and leaving level $2s+1$. Thus the sequence lifts. The recurrence $b_{j+2}=b_j^9$ implies $R(9)$ at every index and hence $R(81)$. Yet $b_1=10$.

## Mixed

[Read both trials](ANSWERS.md#mixed). Omit 2 and 3, and keep $R(12)$.

**a8q · No.** With $R(24)$, take $x_n=-1$ exactly at $v_2(n)=1$ and $+1$ elsewhere. Multiplication by 3 preserves the sign, proving integrality. All odd prime tests pass. Both 12 and 24 are even and take every index to a multiple of 4, where the value is 1. But $x_2=-1$.

**u7v · Yes.** Add $R(6)$. The tested multipliers generate both 2 and 3 as ratios, since $2=12/6$ and $3=6^2/12$. Thus every $n$ is a ratio $U/V$ of products of tested multipliers. Tests compose under multiplication, so $x_n^V=x_U=1$. Hence all $x_n$ are signs. The integral congruence modulo 3 implies $x_{3n}=x_n$. This fixes every odd index at 1 by stripping off its prime factors. Every even index has $x_{2n}=x_{6n}=x_n^6=1$.

**General test for uniqueness over $\mathbb Z_3$.** Let $E$ be any set of positive test multipliers, including whatever prime tests are imposed. Write $\nu$ for the vector of prime exponents and take integer spans in the direct sum, so only finite combinations are used. The tests force $B=[1]$ exactly when all three conditions hold.

1. The $\nu(e)$ for $e\in E$ span all prime coordinates over $\mathbb Z$.
2. The vectors of the **odd** tests, after deleting coordinates 2 and 3, span every remaining coordinate over $\mathbb Z$.
3. Some $e\in E$ has $v_2(e)=1$.

The first condition gives signs by the ratio argument. They are invariant under multiplication by 3 and every odd test. By the second condition, two indices with the same 2-adic valuation can be made equal by multiplying each by products of odd tests and powers of 3. Their signs coincide. The odd class contains 1, and the third condition puts an image of an even test in every class of positive valuation. These images have sign $+1$.

Conversely, failure of the first condition gives a proper span $M$. Set $x_n=1$ when $\nu(n)\in M$ and $4^n$ otherwise. Membership is invariant under adding tested vectors. Both possible values equal 1 modulo $3^{1+v_3(n)}$, so the ghost criterion holds. Some prime basis vector is outside $M$. If the second condition fails, instead put $-1$ on the odd indices whose projected vector lies outside the odd span, and $+1$ elsewhere. This is invariant under 3 and all odd tests, and all even tests land on $+1$. Again some prime detects the change. Failure of the third condition allows the sign example in a8q. These counterexamples establish necessity independently.

## Precision

[Read both trials](ANSWERS.md#precision). Use the [two counting formulas](THEOREM.md#two-counts-at-the-same-precision). Among $2^a3^b\le72$, excluding 1, the counts are

| $b$ | Permitted $a$ | Number | Ghost digits each | Ordinary digits each |
| ---: | --- | ---: | ---: | ---: |
| 0 | 1 through 6 | 6 | 4 | 4 |
| 1 | 0 through 4 | 5 | 3 | 4 |
| 2 | 0 through 3 | 4 | 2 | 4 |
| 3 | 0 and 1 | 2 | 1 | 4 |

**s5b · Yes.** There are $3^{49}$ ghost tuples. The exponent is $24+15+8+2$.

**h2m · No.** There are $3^{68}$ ordinary coefficient tuples. Passing from ghost $n$ to the coefficient of $\log B$ divides by $n$ up to sign. At depth $b$ the extra $b$ required digits exactly offset the $b$ digits constrained by the parent. The precision lemma proves both necessity and sufficiency, including liftability.

## Sign

[Read both trials](ANSWERS.md#sign). The correction terms $27^{3kn}$ cancel, so the condition at $k$ is $x_{3n}^k=x_n^{3k}$ at every $n$. At $k=0$ it is automatic.

**y6t · Yes.** If every $x_{5^i}$ is a unit, the integral congruences propagate this along every 3-chain. Outside powers preserve units. At $k=2$ we have $x_{3n}=\pm x_n^3$. Reduction modulo 3 gives $x_{3n}\equiv x_n\equiv x_n^3$, excluding the minus sign. Now take all powers.

**z4e · No.** Nonzero allows the exceptional chain

$$
\lambda_5=3,\qquad
\lambda_{3^j5}=(-27)^{3^{j-1}}\quad(j\ge1).
$$

Put 1 on all other supported indices. The first step agrees modulo 3. At $j\ge2$ both terms vanish modulo $3^j$ since $3^{j-1}\ge j$ bounds the smaller valuation from below by $j$. The square identity holds at the first step despite the sign change. All later steps are exact cubes, and raising to outside powers preserves the identity. Yet $x_{15}=-27\ne x_5^3$.

## Rational

[Read both trials](ANSWERS.md#rational). Write $b_j=x_{3^j}$.

**n2d · Yes.** By the [ordinary power criterion](THEOREM.md#when-an-ordinary-power-is-rational), rationality of $B^2$ forces $b_{j+1}=b_j^3$ starting at $j=0$, since $v_3(2)=0$. Thus every $b_j=1$ and $B=[1]$.

**k9u · No.** Set $b_0=1$ and $b_j=10^{3^{j-1}}$ for $j\ge1$. The first step agrees modulo 9. The second agrees modulo 9 since $10^3$ and 10 both equal 1 modulo 9. Each later step gains a digit by cubing the preceding congruence. The classification gives all required prime tests. The product formula reduces to

$$
B(T)^3=(1-T)^3\frac{1-10T^3}{1-T^3}.
$$

Here $x_3=10$ rules out $[1]$. The tempting choice $b_1=4$ in this construction fails at the second step since $64-4=60$ is not divisible by 9. The [checker](examples.py) retains this failed draft example as a regression test.

## Moving

[Read both trials](ANSWERS.md#moving). Every $x_n$ is 1 modulo 3 because only 3 is omitted.

**w3y · Yes.** Fix $n$. At each $L$, compare ghost $3n$ in the first test and ghost $n$ in the second. Their Frobenius sides agree exactly. Thus

$$
x_{3n}^{3^r}\equiv(x_n^3)^{3^r}\pmod {3^L}.
$$

By the valuation identity for their ratio, $x_{3n}\equiv x_n^3\bmod 3^{L-r}$. Since $L-r\ge\lfloor L/2\rfloor$ tends to infinity, $R(3)$ follows. This forces $B=[1]$.

**r5x · No.** Set $b_1=10$ and $b_j=1$ elsewhere, including $j=0$. Since $10-1=9$, both adjacent congruences hold. Take $r=L$. For either multiplier $d$, $x_{dn}=1$ at every index. Also $x_n^d=1$ unless $n=3m$ with $3\nmid m$. Then

$$
v_3(10^{md}-1)=2+v_3(d)\ge L+v_3(n).
$$

The [precision lemma](THEOREM.md#two-counts-at-the-same-precision) now gives the required **ordinary** congruences in every degree, though $x_3=10$.

## Infinite

[Read both trials](ANSWERS.md#infinite). Let $S$ be any infinite set of odd primes containing 3.

**c6j · Yes.** For $q\in S$ choose distinct $r,t\in S$ different from $q$. By $R(rt)$ and the composition of $R(qr)$ and $R(qt)$,

$$
x_{q^2 n}^{rt}=x_{q^2rtn}=x_n^{q^2rt}.
$$

Cancel the odd power to get $R(q^2)$. For $q\in S$ other than 3, take $t\in S$ different from 3 and $q$. Then $x_q^{3t}=x_{3qt}=x_3^{qt}=1$, hence $x_q=1$. Remove outside primes and all pairs of inside primes, including repeats. The only indices left are 1 and single primes in $S$, all with value 1.

**o8h · No.** Let $h(n)=\sum_{q\in S}v_q(n)$. Put $x_n=1$ for even $h(n)$ and $x_n=4^n$ for odd $h(n)$. Outside primes and products of two inside primes preserve the parity, giving all required tests. The congruence $4^n\equiv1\bmod 3^{1+v_3(n)}$ proves integrality even across the parity change at 3. Here $x_9=1$ and $x_3=64$.
