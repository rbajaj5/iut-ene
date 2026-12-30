# Independent audit of excess multiplicities, heights and volumes

## Prompt for Grok

Audit the [proposed uniform bounds](top_proof.md) and [41-curve analysis](top_three.md) from scratch. Assume no Szpiro, abc or IUT bound. Give separate verdicts for (T), (P), the explicit fallback, the infinite family and the finite counts. Identify the earliest invalid step, its effect on the exponents and the strongest surviving conclusion. Distinguish a gap from a counterexample. Give exact equation or page numbers for every external input. Use only Japanese originals for statements attributed to Shinichi Mochizuki and German originals for statements attributed to Peter Scholze. Neither is needed here.

1. Derive the ratio polynomial independently. Locate a single letter close to 1, including at 2 and 3. Can it equal 1 or be a nontrivial root of unity? Check the factor of 64 and the normalization of every valuation.
2. Test every splitting case, especially reducible cubics. Verify the field discriminant exponent at a tame transposition, both pullbacks in the split case and the use of the height of the source element.
3. Try to force a dependence on the number of bad primes. Check the use of Pasten, the omitted places, the absolute outside mass, the regulator field, the extra lattice direction, the integral basis and the exponent bound.
4. Check Yu (2013) Theorem 1 against its actual (1.5), (1.6), (1.9), (1.16), (1.20)–(1.24). Test every independent subset, saturation, torsion, ramification and the rank-one exception. Does the residue subgroup estimate survive for dependent inputs? What follows if it fails?
5. Multiply the local costs and account for every epsilon. Distinguish the joint estimate from a bound on each exponent separately. Identify the large-prime case left open. Test the family with three equal exponents, including the strict exception condition and all other bad primes.
6. Reproduce the two box enumerations and compare [all rows](exceptions41.csv). Check the different selection rules in the wider catalogue. Passing tests cannot certify a Diophantine estimate.

The [single-file review](GROK_TOP.md) contains this prompt, the proposed proof, the data analysis and the 41 rows. The [reproduction section](top_three.md#reproduction) gives the commands. The full offline export below adds executable checks and the earlier notes.

## Earlier excess argument

Independently try to falsify the [bad-prime excess estimate](excess.md) and its [counting proof](excess_proof.md). Work without Szpiro, abc, IUT or any recent claimed proof of those conjectures. Give a verdict on each assertion, identify the earliest error if present and explain whether a weaker conclusion survives. Do not infer a universal bound from a density statement. Separate original calculations from imported theorems.

1. Reconstruct the root products and the diagonal correction in (4). Check the translation at $c_6=0$ and the exact divisions at 2 and 3. Derive the divisor polynomial (5) and weighted first ghost (6), then say precisely what the eñe operation contributes.
2. Recompute the semistable sample size from the twelve prefixes. Test joint residue counts at 2 and 3, conditional geometric tails, the large-prime sieve and uniformity in the modulus. Identify every use of independence.
3. Verify (10) using both the interval lengths and the uniform cubic point count. Recover the moment range, the limiting law, and both terms of the exponent in (1). Check the limits with $b=1,6$ and the effect of summing over composite moduli.
4. Audit the proof for individual curves separately. Check Pasten's admissibility, parity, finite exceptions and powers of the conductor. Can the omitted multiplicities be bounded without assuming the target? Test proposed local arguments against the [prescribed-prime family](local_excess.md).
5. Reimplement the model enumeration from the Weierstrass coefficients. At $X=96$ look for duplicates or exclusions among the 5,735,935 classes. Verify the 31,844 positive cases, the 41 with $U_6>\log N$ and the example 15.a3. Distinguish a zero-constant bound from a bound with a free additive constant.

## Earlier height argument

Continue with the [discriminant and conductor estimate](conductor.md). Try to disprove the exact minimum and the extension bound before reading the tests. State the first unjustified step, if any, and supply a counterexample or corrected hypothesis. Separate theorems about this valuation model from assertions about IUT. A passing test is evidence about the implementation only.

Return separate verdicts on the following questions.

1. In [the representative lemma](representative.md), check the trace dual, both complex embeddings, the Poisson tail estimate and the change from the ideal to its radical. Does the representative exist for nonprincipal ideals and prescribed nonzero leading residues?
2. In [the extension proof](ramification.md), rederive the threshold on $J$ using $n,D,N$ alone. Check $4^n$, the auxiliary poles, negative exponents, ramification at divisors of $R$, the weighting by local degrees, and the cancellation against conductor terms. Try the example over $\mathbb Q(\sqrt{-5})$ independently.
3. Recompute the [fixed-curve example](fixed_curve.md) from its Weierstrass equation. Does it rule out a bound for every admissible choice, for an optimal choice, or for the box itself?
4. Check the normalization and constants in von Känel's Theorem 3.3 and Corollary 6.2 against the linked papers. Which conclusion uses an external theorem? Is the desired logarithmic estimate already as strong as the arithmetic input it seeks to replace?
5. Derive (6) and both sides of (7) in the main note. If proposing a repair, prove the missing estimate without assuming it, and justify the region, measure, units, Galois action and change of field for the intended application. Which of those steps survives a fixed-base requirement?

Use only Japanese originals for any claim attributed to Shinichi Mochizuki and only German originals for any claim attributed to Peter Scholze. Omit an attribution if the required primary text cannot be verified. Treat all split lattices, shear matrices, admissibility questions and height hypotheses as this repository's model. Do not assume the disputed comparison, abc, Szpiro, or any announced proof of RH.

## Earlier volume arguments

1. [The main estimate](height.md) bounds the **box** in terms of two entries of the unweighted transformation. Check the cancellation degree, both local norm inequalities, the weighted product formula, the limiting coefficient and the two-ghost identity.
2. [An independent rational calculation](adelic.md) computes the ratio of box to lattice by a product of row alphabets and by primitive determinants. Check the repeated-column choices, the sign of the determinant normalization and the strict factorial error in the ghost ceiling test.
3. [The actual union](union.md) counts all choices of a common local unit. Check whether independent choices were accidentally allowed. Test the dyadic kernel and the shift in precision for a ramified extension.
4. [The earlier construction](graded.md) gives the eñe shear and its product law on the input packets. [The source map](sources.md) and [the original conditional argument](repair.md) describe the intended application. State whether one may identify the local models with the arithmetic data and which quantitative estimates are still missing.

## Decisive checks

| Test | Value to reconstruct independently |
| --- | --- |
| Curve 11.a3 over the rationals, root index 14 | Minimum log(11)/14. Degree cap 14. Coarse bound on the sum of normalized field and conductor terms is log(847). |
| Same curve over the degree-28 field | Conductor norm 121, minimal discriminant norm 11^28. Auxiliary heights diverge and the normalized box cost stays 11 log(11)/42. |
| Nonprincipal prime of norm 7 in the quadratic example | J = 3. The auxiliary ideal has norm 2. Both squared conjugate moduli are 2/343. |
| Last two labels at h = 3 | Weights 3, 8. The reduced projective degree is 21. The ratio uses powers 8 and 3. |
| Same field and prime, z = t = p^m | In three labels at degree one the box-to-lattice ratio is p^(11m) and the mean log cost is (11m/3) log p. |
| One lattice, full union, coordinate box over Q₂ | At h = 3, k = d = 1 these are 1/16384, 83/131072, 1/8. |
| Same comparison over Q₂₉ | The union is smaller than 29^(−6). The box has measure 29^(−3). |
| Cancellation in the rational row polynomial | For rows (1, −1) and (1, 1), ghost 1 vanishes and ghost 2 equals one. The least integral dilation is two. |

In particular, look for an upper estimate in arithmetic data that **does not already contain** the target height. The joint height of the two entries may grow quadratically in the label count. If you propose a better estimate, evaluate it on the prime-power family and specify exactly which additional hypothesis excludes that family. Its failure inside this model would not by itself refute an arithmetic claim.

## Reproduce or export

Python 3.10 or later, standard library only. The first three commands reproduce the excess table, curve and three-label examples. The fourth runs all mathematical and text tests. The last two export a single Markdown file for a reviewer without repository access, either with proofs alone or with the relevant code and tests. These commands do not contact any service.

~~~sh
python3 -B excess.py
python3 -B conductor.py
python3 -B height_bound.py
python3 -B -m unittest discover -v
python3 -B audit_packet.py > /tmp/iut-ene-audit.md
python3 -B audit_packet.py --code > /tmp/iut-ene-audit-with-code.md
~~~

To regenerate the compact review, run `python3 -B audit_packet.py --top > GROK_TOP.md`. The full export contains the audit prompt, proofs and background notes. It excludes the Japanese PDF, the extracted corpus and all Git metadata. Share it only with a reviewer you choose.
