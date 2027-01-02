# One witness for both readings

[Study](README.md) · [Prompts](prompts.jsonl) · [Answers](ANSWERS.md) · [Source equations](SOURCES.md) · [Arithmetic checks](check_math.py)

The first three pairs use a response $h(c)=Ac+Bc^3+Cc^5$ on $[1,2]$. Integrating its monomials against $dc/c$ and $dc$ gives a matrix with rows

$$
M=\begin{pmatrix}1&7/3&31/5\\3/2&15/4&21/2\end{pmatrix}.
$$

Its first minor is $1/4$, and $p=(25,-24,5)^T$ spans its kernel. The [two earlier proposals](../two-readings/ANSWERS.md#endpoint) have the following exact residuals.

$$
u=(249,-120,5)^T,\qquad v=(4088/15,-619,189)^T,\qquad
Mu=(0,-24)^T,\quad Mv=(0,1441/20)^T .
$$

## Blend

**[w7p · Yes](ANSWERS.md#w7p) and [y2h · No](ANSWERS.md#y2h).** For $h=(mu+nv)/N$ with $N=m+n$, the first reading is zero and

$$
M_1(h)=\frac{1921n-480N}{20N}.
$$

Since $1921=4\cdot480+1$, exact cancellation requires $1921\mid N$. The first exact blend has $(m,n)=(1441,480)$. Its numerator equals $19585p$, so the response is nonzero.

Below the cap, a numerator of absolute value at least 2 gives an error at least $2/(20\cdot1920)$. For a numerator of $+1$ or $-1$, reduce modulo 1921 and use $-4\cdot480\equiv1$. This forces $N\equiv4$ or $-4$, respectively. The larger allowed denominator is 1917. Taking $(m,n)=(1438,479)$ gives numerator $-1$ and the exact minimum

$$
|M_1(h)|=\frac1{38340}.
$$

The weaker bound holds at equality. Increasing the denominator in the requested tolerance by one rules out every allowed blend.

## Repair

**[a9s · Yes](ANSWERS.md#a9s) and [k5u · No](ANSWERS.md#k5u).** Both starting second readings are nonzero. A usable template must therefore have zero first reading and nonzero second reading. Rescale it to $Mq=(0,1)^T$. Then the multipliers are forced to be $24$ and $-1441/20$. Every normalized template is

$$
q=(-28/3,4,0)^T+\tau p.
$$

The linear functional $24q_1+25q_2=-124$ gives the universal lower bound $\|q\|_\infty\ge124/49$. Set $\tau=40/147$. Then

$$
q=\frac1{147}(-372,-372,200)^T,\qquad
M(u+24q)=M(v-1441q/20)=0 .
$$

Both corrected fifth-degree coefficients are positive, since $5+24(200/147)>0$ and $189-(1441/20)(200/147)>0$. The minimum cost is $(1441/20)(124/49)=44671/245$, strictly between 182 and 183.

## Compression

**[b4k · Yes](ANSWERS.md#b4k) and [c7w · No](ANSWERS.md#c7w).** The stipulated bijection realizes every constraint vector at the same prescribed projected residual, including every $x$ on $S=\{x:\mathbf1^Tx=0\}$ with the remaining entries zero. We must minimize $\|Mx\|_2$ over unit vectors in $S$. Indeed, if $(M+E)x=0$, then $\|E\|\ge\|Mx\|/\|x\|$. Conversely, for any minimizing unit vector, the **single** error matrix $E=-(Mx)x^T$ attains that lower bound and cancels both rows.

Write $Q=I-\mathbf1\mathbf1^T/3$. The squares of the two singular values of the restriction are the eigenvalues of

$$
MQM^T=\begin{pmatrix}9848/675&253/10\\253/10&351/8\end{pmatrix}.
$$

The trace is $T=315709/5400$ and the determinant is $3/100$. Thus the first noise level permitting a nonzero $x$ is

$$
\sigma=\sqrt{(T-\sqrt{T^2-3/25})/2}.
$$

The polynomial $d(z)=z^2-Tz+3/100$ decreases on $[0,1]$. Substitution gives $d((226/10000)^2)>0$ and $d((227/10000)^2)<0$, putting $\sigma$ strictly between the thresholds. The unit minimizer exists by compactness. Surjectivity realizes it as an actual output of the assumed linear map even with the projected component fixed.

## Fields

**[x3e · Yes](ANSWERS.md#x3e) and [j6g · No](ANSWERS.md#j6g).** Let $U$ have columns $g_1,g_2$, so $G=U^*U$ is the given positive definite Gram matrix. Write $C$ for the table of surrogate pairings. Vanishing of all four true pairings means $U^*D=-C$. The solution with columns in the span of the gradients is $D_0=-UG^{-1}C$. This single choice works on both candidates.

For every other solution $D_0+N$, the columns of $N$ are perpendicular to that span. For each $x$ the squared norm therefore increases by $\|Nx\|^2$. The optimal multiplier is the largest eigenvalue of

$$
D_0^*D_0=C^TG^{-1}C=
\begin{pmatrix}13/16&1/4\\1/4&2\end{pmatrix}.
$$

It is $(45+5\sqrt{17})/32$, strictly between $205/100$ and $206/100$ by squaring. Both diagonal entries separately pass the smaller budget. A combination of the two columns violates it.

## Representatives

**[t8q · Yes](ANSWERS.md#t8q) and [r9z · No](ANSWERS.md#r9z).** Subtracting the first reading from the second shows that a common representative is equivalent to

$$
a=-su-tv,\qquad s^2u+t^2v=p.
$$

For $p=st(s+t)/4$, take $u=t/4$, $v=s/4$, $a=-st/2$. These polynomials are Lipschitz on the compact square, both equations hold and the squared cost is at most $1/4+2/16=3/8$.

For $p=st/4$ away from the origin take $u=v=st/[4(s^2+t^2)]$ and $a=-su-tv$. Then $|u|,|v|\le1/8$ and $|a|\le1/4$. This solves both equations within budget. At the origin take all three zero. Thus pointwise joint feasibility holds in **both** versions.

In the second version the axes force $u(s,0)=v(0,t)=0$ off the origin. Continuity would give $u(0,0)=v(0,0)=0$, while the nonzero diagonal forces $u(s,s)+v(s,s)=1/4$. Even a continuous simultaneous choice is impossible.

## Budget

**[f2b · Yes](ANSWERS.md#f2b) and [v8c · No](ANSWERS.md#v8c).** The matrix $B$ equals twice the orthogonal matrix $R=\frac15\begin{pmatrix}3&4\\-4&3\end{pmatrix}$. The limits for $|e_j|$ form the vector $dL(x)$, where $d=(3,4)^T/5$ is a unit vector and $L(x)=1/5+4x/15+2x^2/3$. Thus

$$
\|z\|\le L(x)+\sqrt{1-x^2},\qquad 0\le x\le1 .
$$

For $y=x^2$ the right side is $1/5+(4/15)\sqrt y+(2/3)y+\sqrt{1-y}$. This strictly concave function has derivative $2/(15\sqrt y)+2/3-1/(2\sqrt{1-y})$, zero at $y=16/25$. The maximum is $21/25+3/5=36/25$.

Take $x=4/5$, $\beta=(3/10)R^T d$ and $e=(21/25)d$. The budget is tight since $16/25+4(3/10)^2=1$. Both component bounds on $e$ are attained, $B\beta=(3/5)d$ and $z=(36/25)d$. Thus one choice attains the joint norm bound.

## Projection

**[m3a · Yes](ANSWERS.md#m3a) and [n4d · No](ANSWERS.md#n4d).** Write $r=3z_1+4z_2$ and $s=z_1-2z_2$. Inverting gives $z=((2r+4s)/10,(r-3s)/10)^T$, hence

$$
\|D\alpha'\|^2=\|z\|^2=(5r^2+10rs+25s^2)/100.
$$

With $|r|\le3$ and $|s|\le1$, the numerator is at most 100. Then $\alpha'$ is in $K$ and projection leaves it alone. The continuous map $\alpha\mapsto\alpha'$ of the compact convex ellipse into itself has a fixed point by Brouwer. For every projected fixed point, $\alpha=\alpha'$ implies $V^Tf(\alpha)=0$. Invertibility forces both force components to vanish.

For the relaxed bound choose the corner $(r,s)=(301/100,1)$ and set

$$
w=(501/500,1/1000)^T,\qquad f(\alpha)=(V^T)^{-1}(D\alpha+w).
$$

Then $f$ is continuous and $z=w$ everywhere, so both bounds hold at equality. The common zero would need $D\alpha=-w$, impossible since $\|w\|>1$. Yet $f_1$ vanishes when $D\alpha=-(w_1+w_2)(1,1)^T/2$ and $f_2$ when $D\alpha=-(w_1-w_2)(1,-1)^T/2$. Both points are allowed because $(1003/1000)^2<2$. Finally $\alpha'=-D^{-1}w$ is constant, so its Euclidean projection onto $K$ is itself a fixed point of the projected map and cannot be a common zero.

An instructive failed shortcut is $w=(301/300,0)^T$. It saturates the first bound and violates the second. The corner above is what makes the example work.
