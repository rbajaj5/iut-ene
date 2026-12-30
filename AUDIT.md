# Independent audit of the eñe volume estimate

## Prompt for Grok

Audit the three mathematical notes in this revision. Derive the inequalities yourself before looking at the tests. Identify the first invalid inference, if any, with a counterexample or a corrected hypothesis. Return separate verdicts for the two-entry height bound, the sharpness family, the union count, the determinant identity, and the proposed application to IUT III, Corollary 3.12. A passing numerical test is evidence about the implementation only.

Use only Japanese originals for any claim attributed to Shinichi Mochizuki and only German originals for any claim attributed to Peter Scholze. Omit an attribution if the required primary text cannot be verified. Treat all split lattices, shear matrices, admissibility questions and height hypotheses as this repository's model. Do not assume the disputed comparison, abc, Szpiro, or any announced proof of RH.

## Reading order

1. [The main estimate](height.md) bounds the **box** in terms of two entries of the unweighted transformation. Check the cancellation degree, both local norm inequalities, the weighted product formula, the limiting coefficient and the two-ghost identity.
2. [An independent rational calculation](adelic.md) computes the ratio of box to lattice by a product of row alphabets and by primitive determinants. Check the repeated-column choices, the sign of the determinant normalization and the strict factorial error in the ghost ceiling test.
3. [The actual union](union.md) counts all choices of a common local unit. Check whether independent choices were accidentally allowed. Test the dyadic kernel and the shift in precision for a ramified extension.
4. [The earlier construction](graded.md) gives the eñe shear and its product law on the input packets. [The source map](sources.md) and [the original conditional argument](repair.md) describe the intended application. State whether one may identify the local models with the arithmetic data and which quantitative estimates are still missing.

## Decisive checks

| Test | Value to reconstruct independently |
| --- | --- |
| Last two labels at h = 3 | Weights 3, 8. The reduced projective degree is 21. The ratio uses powers 8 and 3. |
| Same field and prime, z = t = p^m | In three labels at degree one the box-to-lattice ratio is p^(11m) and the mean log cost is (11m/3) log p. |
| One lattice, full union, coordinate box over Q₂ | At h = 3, k = d = 1 these are 1/16384, 83/131072, 1/8. |
| Same comparison over Q₂₉ | The union is smaller than 29^(−6). The box has measure 29^(−3). |
| Cancellation in the rational row polynomial | For rows (1, −1) and (1, 1), ghost 1 vanishes and ghost 2 equals one. The least integral dilation is two. |

In particular, look for an upper estimate in arithmetic data that **does not already contain** the target height. The joint height of the two entries may grow quadratically in the label count. If you propose a better estimate, evaluate it on the prime-power family and specify exactly which additional hypothesis excludes that family. Its failure inside this model would not by itself refute an arithmetic claim.

## Reproduce or export

Python 3.10 or later, standard library only. The first command reproduces the three-label example. The second runs all mathematical and text tests. The third writes a single Markdown file for a reviewer without repository access. Add the flag shown in the last command for implementations and test code. These commands do not contact any service.

~~~sh
python3 -B height_bound.py
python3 -B -m unittest discover -v
python3 -B audit_packet.py > /tmp/iut-ene-audit.md
python3 -B audit_packet.py --code > /tmp/iut-ene-audit-with-code.md
~~~

The export contains the audit prompt, proofs and background notes. It excludes the Japanese PDF, the extracted corpus and all Git metadata. Share it only with a reviewer you choose.
