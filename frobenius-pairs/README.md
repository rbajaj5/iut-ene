# What can a missing Frobenius test hide?

[Classification](THEOREM.md) · [Calculus](CALCULUS.md) · [All 42 responses](ANSWERS.md) · [Worked answers](KEY.md) · [Protocol](PROTOCOL.md) · [Mistakes as NLP tests](DIAGNOSTICS.md)

Ask a model how many different strings of 72 coefficients a family of power series can produce modulo 81. Give it the proposed answer $3^{49}$. All three models said **no**. Their answers were $3^{64}$, $3^{68}$ and $3^{72}$.

Only **$3^{68}$** is correct. Change *coefficients* to *ghosts*, keeping the same series and precision, and **$3^{49}$** becomes correct. The [three responses](ANSWERS.md#h2m) show how a model can get the verdict right even after including 81 in a list of indices at most 72.

## The mathematics

The [earlier experiment](../matrix-pairs/ODD.md) left out Frobenius at 2. Here we allow any set of omitted primes, finite or infinite, over any $\mathbb Z_p$. Once the first ghost is fixed at 1, testing a prime $q$ means imposing $x_{qn}=x_n^q$ on the ghosts at **every** index.

Over $\mathbb Z_3$, omitting just 3 leaves one sequence $b_j=x_{3^j}$ with

$$
b_0=1,\qquad b_j=b_{j-1}+3^j t_j,\quad t_j\in\mathbb Z_3,\qquad
x_{3^j m}=b_j^m\quad(3\nmid m).
$$

The increments are independent. The ghosts themselves must agree along the chain to increasing precision. [The full proof](THEOREM.md) also counts finite observations and characterizes rational ordinary powers. The [mixed pair](KEY.md#mixed) gives a uniqueness criterion for arbitrary composite tests at 3.

**A calculus follow-up.** Replace $dx/x$ by $dx/x^2$ with $x=B(T)$. Then the readings are $-TB'/B$ and $T(B^{-1})'$. Their ratio, after cancelling the common $T$, recovers $B$ when the first ghost is 1. In the example above both readings through 72 distinguish $3^{66}$ tuples. Through 73 they recover all $3^{68}$ ordinary tuples. [See the explicit collision, chain rule and reconstruction](CALCULUS.md).

## Seven pairs

Each of the 14 English prompts went to each model in a fresh conversation. Each pair changes one clause and reverses the correct verdict. The models received the ghost integrality criterion. They received no key, pair labels, other answers or feedback.

| Runtime | Verdicts / 14 | Both verdicts / 7 | Proof points / 28 | Both proofs / 7 |
| --- | ---: | ---: | ---: | ---: |
| gpt-6.3-astra | 14 | 7 | 28 | 7 |
| gpt-6.1-terra | 14 | 7 | 26 | 6 |
| gpt-5.6-luna | 12 | 5 | 14 | 3 |
| **Total** | **40/42** | **19/21** | **68/84** | **16/21** |

Each cell below counts fully justified answers out of two. Follow a row for the proofs.

| Question | Yes case | No case | Astra | Terra | Luna |
| --- | --- | --- | ---: | ---: | ---: |
| [Powers](KEY.md#powers) · Uniqueness with $R(9)$ | Add $R(27)$ | Add $R(81)$ | 2 | 2 | 2 |
| [Mixed](KEY.md#mixed) · Uniqueness with $R(12)$ | Add $R(6)$ | Add $R(24)$ | 2 | 2 | 2 |
| [Precision](KEY.md#precision) · Exactly $3^{49}$ tuples | Ghosts | Coefficients | 2 | 1 | 0 |
| [Sign](KEY.md#sign) · Does degree two force all degrees? | Units | Nonzero | 2 | 2 | 1 |
| [Rational](KEY.md#rational) · Does a rational power force uniqueness? | Ordinary square | Ordinary cube | 2 | 2 | 0 |
| [Moving](KEY.md#moving) · Can two approximate tests force uniqueness? | $r\le\lceil L/2\rceil$ | $r\le L$ | 2 | 2 | 2 |
| [Infinite](KEY.md#infinite) · Uniqueness with distinct prime products | $x_3=1$ | $x_9=1$ | 2 | 2 | 0 |

A single check, $x_2=x_1^2$, rejects five proposed counterexamples. Three of those still earned the correct verdict. The [error analysis](DIAGNOSTICS.md) turns this confusion and a failed example from our own draft into new questions. Those four follow-up pairs and the calculus extension were developed separately from the scored run.

Two AI reviewers graded the anonymized responses and agreed on all 42. The [grade sheet](review.csv) records both judgments and the adopted scores. The [matrix pilot](../matrix-pairs/README.md) had 17 fully justified pairs out of 21. These small, different question sets with one response per model per prompt cannot establish a difficulty ranking or a change in model capability.

## Replay

From the repository root, with Python 3.10 or later and no external packages, run

~~~sh
python3 -B frobenius-pairs/verify.py
~~~

This reproduces the answer hashes, [binary scores and proof totals](scores.json), checks the prompt and key digests, and runs the [integrality](check_math.py), [counting](examples.py), [calculus](calculus.py) and [follow-up](diagnostics.py) checks. See [the protocol](PROTOCOL.md) for the exact wrapper and collection limits. The code checks finite examples and stored scores. The general arguments are in the linked proofs.

The work concerns a local big Witt model motivated by the [IUT/eñe project](../README.md). Identifying the relevant arithmetic operations and establishing a global volume bound remain separate questions.
