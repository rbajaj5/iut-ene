# What can two readings recover?

[14 prompts](prompts.jsonl) · [42 answers](ANSWERS.md) · [Worked solutions](KEY.md) · [Blind protocol](PROTOCOL.md) · [Three source calculations](SOURCES.md) · [Alpöge and Buckmaster](ALPOGE.md)

**Can two measurements determine the value of a curve at one point, even when they leave the curve itself ambiguous?** In one pair, replacing 19 by 17 under a square root changes the answer. One model said no twice. Its two proposed counterexamples each passed the first measurement and failed the second.

The three models got **41 of 42 verdicts** right. They justified both answers in **17 of 21 pair trials**. Each pair changes one condition. Each question asks for a proof or a counterexample.

## Try the point evaluation pair

Take $h(c)=Ac+Bc^3+Cc^5$ for $1\le c\le2$. The readings are

$$
M_0=\int_1^2 h(c)\frac{dc}{c},\qquad M_1=\int_1^2 h(c)\,dc .
$$

Both miss exactly one direction, $p(c)=25c-24c^3+5c^5$. Two curves with matching readings can differ by any multiple of $p$. So we can recover $h(\xi)$ exactly when $p(\xi)=0$.

| Point | Value of the invisible polynomial | Can we recover the value of the curve? |
| --- | --- | --- |
| $\xi=\sqrt{(12-\sqrt{19})/5}$ | $0$ | Yes, by an [explicit formula](KEY.md#endpoint) |
| $\xi=\sqrt{(12-\sqrt{17})/5}$ | $-2\xi/5$ | No, compare $p$ with the zero curve |

Here is what happened when we integrated Luna's proposed differences. A counterexample needs both readings to be zero.

| Response | Coefficients $(A,B,C)$ | $M_0$ | $M_1$ | Verdict |
| --- | --- | ---: | ---: | --- |
| [R24](ANSWERS.md#w2g) | $(4088/15,-619,189)$ | 0 | $1441/20$ | Incorrect |
| [R19](ANSWERS.md#v3f) | $(249,-120,5)$ | 0 | $-24$ | Correct |
| [Reference difference](KEY.md#endpoint) | $(25,-24,5)$ | 0 | 0 | Separates only the second point |

R24 used incorrect weights in the second integral. R19 wrote the right weights but evaluated the sum incorrectly. Checking each proposed witness separately reveals two different errors that a yes/no score would count as one.

## Seven pairs

The first two pairs start from a shear calculation, the next two from canceling an unknown amplitude, and the last three from matching observations across viscosities. [The source note](SOURCES.md) identifies what comes from OpenAI's Papers III–V and what we changed. The last column counts model runs with two full-credit arguments.

| Question | Condition giving yes | Condition giving no | Both proved |
| --- | --- | --- | ---: |
| [Trace](KEY.md#trace) · Is the inverse square forced? | At most one sign change | At most two | 3/3 |
| [Mixture](KEY.md#mixture) · How tightly must the exponents concentrate? | Error bound $C\sqrt{\varepsilon}$ | Error bound $C\varepsilon$ | 3/3 |
| [Gain](KEY.md#gain) · Is the multiplier uniformly recoverable? | Lower limit $3/5$ | Lower limit $1/2$ | 3/3 |
| [Delay](KEY.md#delay) · Is inversion stable in the specified norm? | $H^1$ data | $H^{1/2}$ data | 2/3 |
| [Point evaluation](KEY.md#endpoint) · Is the value at $\xi$ fixed? | Inner radicand 19 | Inner radicand 17 | 2/3 |
| [Spectrum](KEY.md#spectrum) · Is all mass at exponent 2? | Amplitude fixed at 1 | Amplitude free | 3/3 |
| [Launch](KEY.md#launch) · Does matching every pair separately imply one common match? | One parameter | Two parameters | 1/3 |

The delay pair uses two **time records**. The multiplier is unique in both versions. Only one norm gives the requested uniform error bound. The launch pair asks about **every pair** of linear readings of a Lipschitz family. A one-parameter curve that misses the target can be detected by some pair. A two-parameter surface can miss the target while fooling every pair.

## Blind results

| Model and raw answers | Verdicts | Both verdicts | Reasoning points | Both proved |
| --- | ---: | ---: | ---: | ---: |
| [gpt-6.3-astra](gpt-6.3-astra.jsonl) | 14/14 | 7/7 | 28/28 | 7/7 |
| [gpt-6.1-terra](gpt-6.1-terra.jsonl) | 14/14 | 7/7 | 26/28 | 5/7 |
| [gpt-5.6-luna](gpt-5.6-luna.jsonl) | 13/14 | 6/7 | 23/28 | 5/7 |
| **Total** | **41/42** | **20/21** | **77/84** | **17/21** |

Two AI reviewers graded all 42 responses without model names or the answer key. They agreed on 37 complete arguments, three with gaps and two invalid answers. See [the grades](review.csv), [machine-readable totals](scores.json) and [review procedure](PROTOCOL.md). These are single attempts on seven related designs. They cannot establish a general model ranking or how difficulty compares with the [earlier study](../frobenius-pairs/README.md).

### All five deductions

* **[R07 · Terra](ANSWERS.md#h2x), 1/2.** The sphere construction works. The chosen monomials have sup norms 2, 4 and 8 on $[0,2]$. The stated operator bound $\sqrt3$ fails. The same argument works with $\sqrt{84}$.
* **[R13 · Luna](ANSWERS.md#t6r), 1/2.** The mesh argument is promising. A bounded joint density alone does not imply independent rows. The answer also leaves the uniform projection estimate unexplained. This is a close call. The [worked proof](KEY.md#launch) chooses independent coefficients explicitly and conditions on one per row.
* **[R17 · Terra](ANSWERS.md#b8n), 1/2.** The Pell estimate holds, but the displayed equality for $q_n(\sqrt2-1)^n$ omits a factor $(-1)^n$ on the subtracted term. For odd $n$ the sign changes. Conjugation gives the needed bound directly.
* **[R19 · Luna](ANSWERS.md#v3f), 0/2.** The verdict is right. Its counterexample fails the second integral, as computed above.
* **[R24 · Luna](ANSWERS.md#w2g), 0/2.** The verdict is wrong. The weights of $M_1$ are $(3/2,15/4,21/2)$. Applying them rules out the proposed example.

## Separate check of Levent Alpöge and Tristan Buckmaster's method

[Proposition 7.8 in their January 1 paper](ALPOGE.md) retains a full projected residual and $n$ scalar constraints. **If we keep the residual and compress the constraints to two linear readings of rank $r$, exactly $n-r$ dimensions remain undetermined** under the proposition's hypotheses. This is a hypothetical change to their linear problem. The note spells out the recovery test and the limits of our source verification. It is outside the seven scored pairs.

## Replay

Run from the repository root with Python 3.10 or newer. No packages or network access are needed.

~~~sh
python3 -B two-readings/verify.py
~~~

The [verifier](verify.py) reruns the [arithmetic checks](check_math.py), checks the frozen prompts and response hashes, and recomputes the scores. It reads the recorded mathematical judgments. It does not call any model. The [protocol](PROTOCOL.md) describes how to run a new experiment.
