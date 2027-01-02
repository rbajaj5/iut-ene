# Seven changes in what may be chosen

[Results](README.md) · [Exact prompts](prompts.jsonl) · [Arithmetic checks](check_math.py) · [Responses](ANSWERS.md)

These are worked solutions for a split local model. The original notes define [the packets and shears](../graded.md), [the semilinear actions](../kummer.md) and [the Witt operations](../witt.md). The new questions change the hypotheses of those calculations. The labels are coordinates of a vector. At 3 we work in the stated product, without assuming that three arbitrary entries arise as square-indexed ghosts of one integral Witt vector.

Write $P_k=(z^k,z^{4k},z^{9k})^t$ and $Y_k=G_kP_k$. Multiplication of packets is coordinatewise. A unital sequence satisfies all packet products exactly when $Y_k=Y_1^k$ for all $k$. This imposes no product law on arbitrary vectors.

## Interpolation

**q8k · Yes.** With $z=3$, set $x=(3,3^4,3^9)$. A row $s$ of the fixed matrix with first output $b$ satisfies $\sum_j s_j x_j^k=b^k$ for $0\le k\le3$. By linearity this holds for every polynomial of degree at most three. Use $\prod_j(X-x_j)$ to force $b$ to be a node, then the three quadratic Lagrange polynomials to force $s$ to select that node. Invertibility makes the selections distinct. This is the fixed-matrix argument in [the graded note](../graded.md#why-one-fixed-matrix-is-too-restrictive).

**f4p · No.** Even integrality and a unit determinant allow a different answer through degree two. Keep rows two and three of the identity. Replace row one by the Lagrange weights

$$
s_j=\prod_{\ell\ne j}\frac{b-x_\ell}{x_j-x_\ell},\qquad b=3+3^8.
$$

Each numerator polynomial changes by a multiple of $3^8$ when its argument moves from 3 to $b$. The three denominators have valuations 2, 5 and 5. Thus the row remains $(1,0,0)$ modulo 3, and the matrix belongs to $\mathrm{GL}_3(\mathbb Z_3)$. All three weights are nonzero. Interpolation gives the required powers through degree two. At degree three the residual is $\prod_j(b-x_j)\ne0$.

## Sparse

**p8w · Yes.** For even $n=2k$ use the square test. For odd $n=2k+1\ge3$ use $Y_kY_{k+1}=Y_n$. Both reduce the claim $Y_n=Y_1^n$ to smaller indices. Degrees zero and one start the induction.

**v9m · No.** For $k\ge0$ put $\epsilon_k=-1$ when $k$ is odd and divisible by 5, and $+1$ otherwise. Set

$$
c_{2,k}=\epsilon_k-3^{3k},\qquad c_{3,k}=1-3^{8k}.
$$

These integral shears start at the identity and give $Y_k=3^k(1,\epsilon_k,1)^t$. The entries after division by $3^k$ are units. Since $\epsilon_{2k}=1$ and $\epsilon_{3k}=\epsilon_k$, the two prescribed tests pass. But $Y_2Y_3\ne Y_5$. Even this single formula can hide incompatible choices.

## Scalar

Full multiplication gives $Y_k=3^k(1,A^k,B^k)^t$ for units $A=U_{2,1}$ and $B=U_{3,1}$. Thus $c_{2,k}=A^k-3^{3k}$ and $c_{3,k}=B^k-3^{8k}$. The extra requirement is a single unit $w=3/t$ with $(A,B)=(w^3,w^8)$. This strengthens the independent unit choices in [the shear converse](../graded.md#construction-and-converse).

**n6f · Yes.** Write $R=A^8/B^3$. The two tests say $R^2=R^3=1$, so $R=1$. Take $w=A^3/B$. Then $w^3=A$, $w^8=B$ and $t=3/w$ has valuation one. This works in both rows at every degree.

**h3j · No.** Take $A=1$, $B=-1$. The displayed coefficients are integral, give $G_0=I$, and produce the multiplicative packets above with unit normalized entries. The tests in degrees 2 and 4 pass because $R=-1$. A common $w$ would imply $R=1$.

## Palette

In this question a finite collection of matrices may be reused in any order. The degree-zero identity can be separate.

**m6v · Yes.** In $K=\mathbb Q_{29}(s)$ with $s^2=2$ take $G_0=I$ and, for positive $k$, use $I+cE_{21}+E_{31}$ with $c=1$ for even $k$ and $c=s$ for odd $k$. These integral matrices have determinant one and unit first columns. Since $\sigma(c)=(-1)^k c$, they commute with the stated semilinear actions. Only three matrices are used.

**c4e · No.** Here is a general obstruction also useful below. Color each positive degree by its matrix. Use the four-term progression supplied in the question, $a+jt$ for $0\le j\le3$, with $a,t>0$. Let $G$ be the common matrix, $x_i=z^{i^2}$ and $b$ one coordinate of $Y_1$. It is nonzero because the unit first column contributes the unique least valuation in that row. If the row has coefficients $s_i$, multiplication gives

$$
\sum_{i=1}^3 s_i x_i^a (x_i^t)^j=b^a(b^t)^j,\qquad j=0,1,2,3.
$$

Divide by $b^a$ and apply the [interpolation argument](#interpolation) at the distinct nodes $x_i^t$. Every row is supported on one column. Every row needs column 1 to cover the box. This contradicts invertibility. This argument works over either field in the two adjacent questions and does not require the Galois constraint.

## Period

**b3z · Yes.** Write $i^2=-1$, $z=3i$. In rows 2 and 3 use the shear coefficients

$$
c_{r,k}=i^{kr}-z^{kr},\qquad r=3,8
$$

respectively. These give the identity at zero and determinant one. For positive $k$ both are units. Conjugation multiplies each coefficient by $(-1)^{kr}$, which is the required row sign. The output $z^k(1,i^{3k},i^{8k})^t$ is multiplicative. In each changed entry the difference four steps later is $z^{kr}(1-z^{4r})$, of valuation exactly $kr$. Taking $B=N$ works for every precision $N$.

**y5a · No.** A single $B$ for every $N$ forces actual equality $G_{k+4}=G_k$ for all $k\ge B$, since the intersection of the ideals $3^NO$ is zero. The four positive indices $B,B+4,B+8,B+12$ contradict the [progression argument](#palette). No other sequence can meet this stronger demand.

## Orbit

Use $a^2=29$, $b^2=2$, $z=ab$ with the two automorphisms in [the question](ANSWERS.md#orbit). The original note [requires individual invariance](../graded.md#can-the-auxiliary-choice-be-removed). These questions allow the two sequences to be exchanged.

**d7s · Yes.** Use a shear as in the previous question with $i$ replaced by $b$ in one sequence and $-b$ in the other. The choices $\pm b$ are units. The involution $\sigma$ negates both choices and also negates $z$. The same determinant, sign and product calculations apply. The automorphism $\tau$ fixes $z$ and exchanges the two shear families. No cross product is required.

**x2r · No.** Put $X=Y^0_1$, $Z=Y^1_1$. The mixed product $XZ$ must equal $X^2$ or $Z^2$. All entries are nonzero, so cancellation gives $X=Z$. In particular $U=X_2/z$ is a unit fixed by $\tau$. The semilinear action at degree one sends $P_1$ to $-P_1$, hence sends $X$ to $-X$. Its second coordinate implies $\sigma(X_2)=X_2$. Thus $X_2$ is in $F$, and it is fixed by $\tau$, so it belongs to $\mathbb Q_{29}$. Its valuation is 1, impossible in the value group $2\mathbb Z$. This proof does not assume the two matrices are shears.

## Witt

**r7g · Yes.** Factor $n$ into primes. Applying the given Frobenius relations successively gives $g_n(C_k)=g_1(C_{nk})=1-27^{nk}$. These are the ghosts of $[1]\ominus[27^k]$. Injectivity proves uniqueness. Existence follows as well, since this choice gives $Y_k=[3^k]$ by cancellation and meets every Frobenius identity.

**t2u · No.** Write $B$ for the Witt additive inverse of $[-1]$. Thus $g_n(B)=-(-1)^n$, $B\star B=[1]$ and $F_pB=B$ for odd primes. Take

$$
C_k=B^{\star k}\ominus[27^k],\qquad B^{\star0}=[1].
$$

This is integral by the ring operations, and $C_0$ is Witt zero. The first ghost is correct. For odd primes $B^{\star p}=B$, so $F_p(C_k)=C_{pk}$. The output is $Y_k=B^{\star k}\star[3^k]$ and obeys every packet product. Yet $g_2(C_1)=-1-27^2=-730$ whereas the proposed coefficient gives $1-27^2=-728$. The missing prime controls precisely a distinction invisible to the specified tests.

The checks here concern [a product of Witt rings](../graded.md#eñe-lift-on-the-product-of-witt-rings). They neither identify the allowed arithmetic operations in IUT nor bound the volume of an enlarged region.
