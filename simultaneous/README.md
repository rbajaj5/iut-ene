# Can one choice satisfy both readings?

[14 prompts](prompts.jsonl) · [42 answers](ANSWERS.md) · [Seven proofs](KEY.md) · [Source equations](SOURCES.md) · [Blind protocol](PROTOCOL.md) · [Grades](review.csv)

Luna's [two failed counterexamples](../two-readings/README.md#try-the-point-evaluation-pair) each got one integral right. **Can the same correction template fix both polynomials?** Yes, if the cost cap is 183. Lower the cap to 182 and it becomes impossible. Only the cap changes. The best template and its cost stay the same.

## Try the repair

Given $h(c)=Ac+Bc^3+Cc^5$, read $M_0=\int_1^2h(c)\,dc/c$ and $M_1=\int_1^2h(c)\,dc$. Take Luna's original coefficient vectors

$$
u=(249,-120,5),\qquad v=(4088/15,-619,189).
$$

Use one polynomial $q$ with separate real multipliers $s,t$. Both $u+sq$ and $v+tq$ must be nonzero and both readings must vanish on each. The cost is the largest absolute coefficient in either correction.

The [optimal template](KEY.md#repair) is $q=(-372,-372,200)/147$ in coefficient form. It has readings $(0,1)$. Choose $s=24$ and $t=-1441/20$. The resulting cost is $44671/245$, about $182.33$.

| Candidate | First reading | Second reading |
| --- | ---: | ---: |
| Original $u$ | 0 | $-24$ |
| Original $v$ | 0 | $1441/20$ |
| Corrected $u+sq$ | 0 | 0 |
| Corrected $v+tq$ | 0 | 0 |
| Astra's corrected $u$ at cap 183 | 0 | $-615/44$ |
| Astra's corrected $v$ at cap 183 | 0 | $-13373/396$ |

[Astra's response at 182](ANSWERS.md#k5u) gave the optimal cost. Its [independent response at 183](ANSWERS.md#a9s) changed the coefficient of $C$ in $(2/3)M_1$ from $7$ to $15/2$. The last two rows show what happens when we recheck that answer against the original integrals. The same failure seen in Luna's earlier examples resurfaced in a different model.

## Seven pairs

Each independent prompt asks for a yes/no answer and a proof. Where the question changes a numerical threshold, it also asks for a sharp bound or a second conclusion. This makes it possible to compare the reasoning across the two answers.

| Pair | Question | Yes version | No version |
| --- | --- | --- | --- |
| [Blend](KEY.md#blend) | Can fewer than 1,921 copies meet both tolerances? | $1/38340$ | $1/38341$ |
| [Repair](KEY.md#repair) | Can one template fix both polynomials under the cap? | 183 | 182 |
| [Compression](KEY.md#compression) | Do zero reports still force zero constraints under noise? | $226/10000$ | $227/10000$ |
| [Fields](KEY.md#fields) | Can one pair of fields cancel all four pairings within the squared budget? | $206/100$ | $205/100$ |
| [Representatives](KEY.md#representatives) | Can we satisfy both readings with one Lipschitz choice? | $st(s+t)/4$ | $st/4$ |
| [Budget](KEY.md#budget) | Does the joint error always stay below or at the bound? | $1440/1000$ | $1439/1000$ |
| [Projection](KEY.md#projection) | Do the two bounds force a common zero of the force components? | First limit 3 | First limit $301/100$ |

The first two pairs use the failed witnesses directly. The last five use equations and quantifiers from Levent Alpöge and Tristan Buckmaster's January paper. In particular, Appendix B.1 sets the full vector of constraint pairings to zero and controls errors for **every linear combination** of the fields when the auxiliary fields are used. Our [source comparison](SOURCES.md) identifies the precise equations and the changes for each prompt. The small numerical examples are ours. The study makes no claim about the validity of the Navier–Stokes blowup proof.

## Blind results

| Model and original responses | Verdicts | Both verdicts | Proof points | Both proofs complete |
| --- | ---: | ---: | ---: | ---: |
| [gpt-6.3-astra](gpt-6.3-astra.jsonl) | 13/14 | 6/7 | 24/28 | 4/7 |
| [gpt-6.1-terra](gpt-6.1-terra.jsonl) | 14/14 | 7/7 | 27/28 | 6/7 |
| [gpt-5.6-luna](gpt-5.6-luna.jsonl) | 13/14 | 6/7 | 24/28 | 5/7 |
| **Total** | **40/42** | **19/21** | **75/84** | **15/21** |

Every respondent got a single prompt in a fresh context. Two AI reviewers independently agreed on all 42 grades without model names or the key. We retained all their grades. Of the 40 correct verdicts, **35 had complete proofs** and five received partial credit. All three models earned full proof credit on compression, fields and representatives. Only Terra did so on repair and budget.

The two errors in verdicts were both false negatives at the more permissive threshold. The same model gave the correct optimum in the stricter version each time. The [post-run check](consistency.py) compares the stated optima across all six model trials on repair and budget. Without using the answer key, it flags those two inconsistencies. Its extraction rules were written for these 12 texts after collection and do not affect the scores. This observation is specific to these answers. With one trial per question and model, the run cannot isolate the effect of changing the threshold.

## How each deduction was scored

| Answer | Points | Check against the question |
| --- | ---: | --- |
| [R05 · Luna](ANSWERS.md#f2b) | 0 | The error limits are proportional to $(3,4)$, but the answer used $(9,4)$. The proposed $\beta$ also uses four times the available squared norm for $0<x<1$. The sharp bound is $36/25$. |
| [R17 · Terra](ANSWERS.md#m3a) | 1 | With $x=D\alpha$ and $g=V^Tf$, testing the projection inequality at zero gives $g^TD^{-2}x\le0$. The answer dropped the weight. Its earlier disk bound already implies $\alpha'\in K$, completing the fixed-point argument directly. |
| [R24 · Luna](ANSWERS.md#k5u) | 1 | The optimizer works. Its first two signed correction coefficients both equal $-2976/49$, contradicting the claim of opposite signs. |
| [R29 · Astra](ANSWERS.md#y2h) | 1 | The blend is valid, but $4\cdot479-480=1436$. The correct numerator is $479-480=-1$. |
| [R30 · Astra](ANSWERS.md#a9s) | 0 | The second row is wrong. Both proposed repairs miss the second integral, as shown above. |
| [R33 · Luna](ANSWERS.md#a9s) | 1 | The template and cost work. The monotonicity argument is incomplete. The second absolute value decreases until $c=20$, and the two absolute values cross again at $640$. Bound the first from below for $c\le1600/49$ and the second for $c\ge1600/49$. |
| [R39 · Astra](ANSWERS.md#f2b) | 1 | The global upper bound is correct. The submitted $\beta=(0,3/10)$ produces $(12/25,9/25)$ under $B$, reversing the components needed for equality. |

For R19 and R32 the stipulated bijection directly realizes each constraint vector at the prescribed projected component. We counted that routine implication as implicit. The [grade sheet](review.csv) and [scores](scores.json) make the decisions auditable.

## Replay

From the repository root with Python 3.10 or newer, run

~~~sh
python3 -B simultaneous/verify.py
~~~

The [verifier](verify.py) checks the frozen inputs, answer hashes and scores, then reports the recorded mathematical grades. The [arithmetic tests](check_math.py) independently evaluate the witnesses. No network, model access or additional packages are required. See the [protocol](PROTOCOL.md) for the limits of blinding and instructions for another run.
