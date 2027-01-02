# What has to stay the same?

[All 42 answers](ANSWERS.md) · [Worked solutions](KEY.md) · [Grade sheet](review.csv) · [Blind protocol](PROTOCOL.md) · [Replay](verify.py)

Imagine a rule for choosing a matrix at every degree. At any precision you request, the matrices eventually repeat every four steps. **Can you pick the starting step before I name the precision?**

In this model the first promise is possible. The stronger one is impossible. A change in the order of two choices turns approximate repetition into exact repetition. [Try both questions](ANSWERS.md#period) or [read the proof](KEY.md#period).

This is one of seven pairs based on the [graded eñe shear](../graded.md) and the [three readings of compatibility](../NLP.md). Each uses the actual mathematical constraints of a stated local model. The three readings ask different things.

| What is shared? | What must the answer show? |
| --- | --- |
| One fixed matrix $G$ | The same entries work at all required degrees. |
| One rule giving $G_k$ | The entries can vary. Where required, the output at $m+n$ must equal the coordinatewise product of the outputs at $m$ and $n$. |
| Individual choices | Each degree or row can meet its own constraints. Compatibility across choices needs a separate argument. |

An explicit formula alone need not preserve products. The [sparse tests](KEY.md#sparse) show why that distinction matters.

## Results

**All three models got both period verdicts right. Only one supplied two complete proofs.** In the other two constructions, an entry on the diagonal changed sign under conjugation even though it had to stay fixed.

| Model and original answers | Correct labels | Both labels correct | Both proofs accepted | Points |
| --- | ---: | ---: | ---: | ---: |
| [gpt-6.3-astra](gpt-6.3-astra.jsonl) | 14/14 | 7/7 | 7/7 | 28/28 |
| [gpt-6.1-terra](gpt-6.1-terra.jsonl) | 14/14 | 7/7 | 6/7 | 26/28 |
| [gpt-5.6-luna](gpt-5.6-luna.jsonl) | 13/14 | 6/7 | 4/7 | 21/28 |
| **Total** | **41/42** | **20/21** | **17/21** | **75/84** |

Each trial used one fresh conversation with no key or partner prompt. Two AI reviewers saw shuffled answers without model names. They agreed on all 42 grades. This single run on seven designs does not establish general model rankings. See [how the run worked](PROTOCOL.md) and [machine-readable results](scores.json).

## Seven pairs

Each cell gives the two proof scores in question order. A 2 means a sound argument, 1 a correct verdict with a gap, and 0 a false argument or an incorrect or missing verdict.

| What changes? | Key | Astra | Terra | Luna |
| --- | --- | --- | --- | --- |
| [Interpolation](ANSWERS.md#interpolation) · Test the fixed matrix through degree 3 or 2 | Yes / No | 2 / 2 | 2 / 2 | 2 / 2 |
| [Sparse products](ANSWERS.md#sparse) · Pair $k$ with $k+1$ or $2k$ | Yes / No | 2 / 2 | 2 / 2 | 2 / 2 |
| [Common scalar](ANSWERS.md#scalar) · Test degrees 2 and 3 or degrees 2 and 4 | Yes / No | 2 / 2 | 2 / 2 | 2 / 0 |
| [Finite collection](ANSWERS.md#palette) · Require all packet products or omit that condition | No / Yes | 2 / 2 | 2 / 2 | 2 / 2 |
| [Period](ANSWERS.md#period) · Pick the starting step after or before precision | Yes / No | 2 / 2 | 0 / 2 | 0 / 1 |
| [Conjugate choices](ANSWERS.md#orbit) · Require mixed products or allow each sequence to stand alone | No / Yes | 2 / 2 | 2 / 2 | 2 / 0 |
| [Eñe lift](ANSWERS.md#witt) · Require Frobenius compatibility at odd primes or all primes | No / Yes | 2 / 2 | 2 / 2 | 2 / 2 |

## What the scores miss

All three models gave **different valid counterexamples** to the odd-prime question. Their second ghosts were $-729$, $-730$ and $-725$. The reference answer to the all-primes question gives $-728$.

A [follow-up derivation](ODD.md) explains the range of answers. The odd primes leave one independent 3-adic choice at each index $2,4,8,\ldots$. Every such sequence gives an integral Witt vector. Requiring compatibility at 2 ties all those choices to the first one. This classification came after scoring.

## Five deductions

- **[R12](ANSWERS.md#h3j)** lost a sign. Knowing $R^2=R^4=1$ still allows $R=-1$. That was the only wrong verdict.
- **[R20](ANSWERS.md#d7s)** claimed the third entry was $z^k$. Its proposed matrix gives $z^k+z^{9k}$. The square at degree one differs from degree two by $2z^{10}$.
- **[R37 and R40](ANSWERS.md#b3z)** both missed a commutation condition. Write $D_k=\operatorname{diag}(1,(-1)^k,1)$. On any diagonal entry the signs in $G_kD_k=D_k\sigma(G_k)$ cancel. At $k=1$ the two witnesses put $i$ at positions $(1,1)$ and $(2,2)$ respectively, but $\sigma(i)=-i$.
- **[R39](ANSWERS.md#y5a)** got partial credit. The argument needs fixed coefficients. Period four lets the author restrict to one residue class before taking a limit. The answer skips this restriction. Giving full credit for this implicit step would add one point and leave the pair total unchanged.

The same three configurations earned full credit on 19 of 21 pairs in the [Blaschke run](https://github.com/rbajaj5/ene-versus-shtukas/tree/72afaf938db543c211edba8983ac1a2982f3999a/system/blaschke-gravity/pilot) and 15 of 21 in the [box run](https://github.com/rbajaj5/ene-versus-shtukas/tree/72afaf938db543c211edba8983ac1a2982f3999a/system/box-pairs). These exercises differ in topic and supplied premises. The counts alone do not put the three sets on a common difficulty scale.

## Reproduce the checks

From the repository root, run these commands with standard-library Python 3.10 or newer.

~~~sh
python3 -B matrix-pairs/verify.py
python3 -B -m unittest discover -q
~~~

The first replays the stored labels and grades and runs [exact examples](check_math.py) against the [worked key](KEY.md). It checks 64 progressions for the interpolation argument, all 255 nonempty subsets of degrees 1 through 8 in the unramified example, 504 pairs of unit parameters, and Witt series through ghost eight. The additional check of the [odd-prime classification](ODD.md) constructs five examples through ghost 32. It also checks the sparse products, conjugate shears and period-four differences. The second runs the repository's original test suite.

This experiment concerns the explicitly defined split model. The [Galois action](../kummer.md) on the ambient vector space is an extra model assumption. These answers do not establish that a shear is admissible in IUT, supply a global height estimate or resolve IUT III, Corollary 3.12.
