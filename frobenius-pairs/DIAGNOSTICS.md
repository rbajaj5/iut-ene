# Turn a failed counterexample into a language test

[Original scope experiment](../NLP.md) · [All 42 answers](ANSWERS.md) · [Four follow-up pairs](diagnostics.py) · [Reciprocal derivative](CALCULUS.md)

The [matrix study](../matrix-pairs/README.md) asked what the word *common* applies to. Here the key question is what a verb like *satisfies* requires. Does a series merely exist, or does it satisfy a specified identity? The following diagnostics were designed **after** seeing the failures. They have no model scores.

## A failed construction in our draft

The draft solution to [k9u](KEY.md#rational) tried $x_n=1$ for $3\nmid n$ and $x_{3m}=4^m$. It passes the first test $x_3\equiv x_1\bmod3$. At the next step $x_9-x_3=64-4=60$, which fails modulo 9. The first nonintegral coefficient occurs at degree 9.

**Change the scope of the exponent.** Keep 4 and replace $4^m$ by $4^{3m}$. Now the third ghost is 64. This is the valid construction used independently in [R35](ANSWERS.md#k9u). In general for $x_{3m}=a^m$ with $a\equiv1\bmod3$, the second step requires $9\mid a^3-a$. Since $a$ and $a+1$ are units, this is equivalent to $a\equiv1\bmod9$. It also suffices at all levels by cubing the congruence repeatedly. The [worked key](KEY.md#rational) uses $a=10$ instead.

## One missing equality accounts for five rejected arguments

For the following five proposals the problem requires $R(2)$. Check only its first ghost. The left side gives $x_2$ and the right side gives $x_1^2=1$.

| Answer | Proposed $x_2$ | Verdict correct? |
| --- | ---: | --- |
| [R27](ANSWERS.md#n2d) | 2 | No |
| [R34](ANSWERS.md#o8h) | 0 | Yes |
| [R36](ANSWERS.md#z4e) | 3 | Yes |
| [R37](ANSWERS.md#k9u) | 5 | Yes |
| [R39](ANSWERS.md#c6j) | 3 | No |

The proposals describe the Frobenius image or its integrality while failing the equality to an eñe power. This is an observable difference in the submitted arguments. It does not establish what the models were thinking.

Here are two original Japanese test sentences, with the same subject. They are controlled paraphrases for this experiment. Neither is a quotation from an IUT paper.

| Japanese | English |
| --- | --- |
| $F_2(B)$ は3進整数上のウィット環 $W(\mathbb Z_3)$ に属する。 | The Frobenius image belongs to the integral Witt ring. |
| $F_2(B)$ は $B$ のエニェ積による二乗に等しい。 | The Frobenius image equals the eñe square of $B$. |

For R37 take $B=[2]\oplus[-1]$. Both linear factors are integral, so $F_2(B)=[4]\oplus[1]$ is integral. Its first ghost is 5. The eñe square has first ghost $(2-1)^2=1$. The two sentences therefore take opposite truth values.

## Correct verdicts with wrong counts

All three rejected $3^{49}$ for the [ordinary coefficient question](ANSWERS.md#h2m). They reported three different exponents.

| Response | Exponent reported | Cutoff where that number works | What happened at 72 |
| --- | ---: | ---: | --- |
| R11 | 64 | 64 | Lists 18 supported indices but counts 17. The inverse Euler factors also reverse the ghost sign, and an index such as 15 is a nonunit at 3. |
| R24 | 68 | 72 | Counts 18 indices, fixes the first, and proves why each other index contributes four digits. |
| R20 | 72 | 81 | Correctly derives the weighted precision, then includes $3^4=81$ in a list bounded by 72. |

The alternate cutoffs explain the numbers only. Changing the cutoff does not validate a false proof. In [R13](ANSWERS.md#s5b) the correct ghost count also conceals a false extension step. Holding outside multiples fixed while varying $x_2$ would violate $x_{10}=x_2^5$. For example the choices 1 and 2 force 1 and 32 respectively.

## Reuse the errors

Run the following commands in this folder.

~~~sh
python3 -B diagnostics.py --prompts
python3 -B diagnostics.py --key
~~~

The four changes isolate the exponent, the predicate on a Frobenius image, the cutoff, and the choice of derivative. Give each prompt to a fresh conversation and ask for the first failed index or a proof. The key includes a checkable witness or a reference. For the derivative pair the inputs agree on every original ghost modulo 81. Changing $dx/x$ to $dx/x^2$ exposes a difference at degree 4 by the [chain rule](CALCULUS.md). Keep these exploratory examples separate from the seven scored pairs.
