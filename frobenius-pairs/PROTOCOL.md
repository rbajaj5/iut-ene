# How the blind run worked

[Study](README.md) · [Answer archive](ANSWERS.md) · [Proofs](KEY.md) · [Grade sheet](review.csv) · [Replay](verify.py)

## Materials

These 14 English prompts extend the [previous odd-prime question](https://github.com/rbajaj5/iut-ene/blob/7b8d1be5d8754f896736bf2e0dae41c89e863b39/matrix-pairs/ODD.md). They all give the same definitions and the integral ghost criterion. Each pair changes one clause. The paired items ask for opposite verdicts. None requires access to this repository. The pair membership, answers, scoring code and order were fixed locally before collecting responses. This was a local freeze with no public preregistration. The [generator](probes.py) uses a fixed shuffle for the exported order. The verifier checks SHA-256 digests of the generator, key and [prompt export](prompts.jsonl).

We wrote the worked proofs separately from the frozen verdicts. During exact checks we corrected a draft example in [the rational pair](KEY.md#rational). The initial choice of 4 for the third ghost violated the congruence at 9. The corrected choice of 10 leaves the verdict unchanged. No model received either version of the proof.

## Collection

On January 1, 2027, we selected the same three runtime identifiers as in the [matrix run](../matrix-pairs/PROTOCOL.md). They were gpt-6.3-astra (a), gpt-6.1-terra (b) and gpt-5.6-luna (c), all with medium reasoning effort. Sampling temperature, seed and independent attestations of underlying weights were unavailable.

Each response came from a fresh agent with conversation inheritance disabled. Its single input file contained exactly the UTF-8 prompt field, with no trailing newline, no answer, and no pair label. Here is the task wrapper, with the opaque question ID and output directory tag substituted.

~~~text
Read only frob_io/{id}.txt. Answer that question independently without search, code calculation or other sources. Write your complete public answer as plain UTF-8 to frob_io/{tag}/{id}.txt starting with Yes or No and including the requested mathematical justification. Use tools only for that input and output. If you saw any related answers or other questions in your context before this, report contamination instead. Reply here only 'saved'.
~~~

The agents shared a filesystem and retained normal system instructions. Access was restricted by instructions, without an operating-system sandbox between agents. The coordinator knew the key. The tasks supplied no feedback, other questions, worked solutions or other answers. Prior exposure to public material is possible. All 42 first answers were kept. No contamination was reported. No answer was resampled.

## Scoring and review

Keep each entire public answer in the prediction file's `rationale` field. The first yes/no verdict gives the lowercase label. The parser records a missing verdict as JSON null, including an opening “No conclusion”. No such response can earn a label or a pair. A pair passes the binary test only if both labels are correct. Always answering yes or always answering no scores 7/14 labels and 0/7 pairs.

Concatenate the three files in the order a, b, c, retaining the exported ID order within each. Shuffle the 42 rows with Python 3.12 and `random.Random(531727).shuffle(rows)`. Assign R01 through R42 in the resulting order. Two fresh AI reviewers each received all 42 prompts and responses in that order, with the question and response IDs. The review input omitted model names, the key, pair assignments and the other reviewer's grades. Writing style can still give clues about authorship.

We used the [same rubric as the earlier pilot](https://github.com/rbajaj5/ene-versus-shtukas/blob/72afaf938db543c211edba8983ac1a2982f3999a/system/blaschke-gravity/NLP.md).

- **2** for the correct label with a valid proof or counterexample meeting all hypotheses. Routine algebra may be implicit.
- **1** for the correct label with a gap.
- **0** for a wrong or missing verdict, a false argument or no reasoning.

A pair gets full reasoning credit only with two scores of 2. The reviewers agreed on all 42 grades. We retained those grades after checking the deductions against the [solutions](KEY.md). The [diagnostic note](DIAGNOSTICS.md) lists every deduction. R20 gets zero because an incorrect exact count contradicts an explicit part of the question even though the yes/no verdict and precision lemma are correct. We accepted R01's implicit logarithmic induction from the weighted bound and R29's correct displayed recurrence despite citing the next power of 3 in the preceding sentence. The calculus extension and the four follow-up pairs have no effect on any score.

The [grade sheet](review.csv) records both reviews, adopted scores and SHA-256 hashes of the original answers. These mathematical judgments are open to correction. The [verifier](verify.py) checks the arithmetic, mapping, labels and grade totals. It cannot establish that the judgments are correct.

## Reproduction

From this directory with Python 3.10 or newer, use the following commands.

~~~sh
python3 -B probes.py --prompts
python3 -B probes.py --key
python3 -B probes.py --score gpt-6.3-astra.jsonl
python3 -B verify.py
~~~

For another run, send only one prompt field to each fresh conversation. Reassign the IDs and shuffle the order. Store one JSON object per line with `id`, `label` and `rationale`. Score after collection. The published questions can now be found online, so generate held-out variants for future comparisons.

The trials share seven problem designs and include one answer per configuration and prompt. Counts describe these outputs. They do not estimate a model ranking, a general difficulty level or a causal effect of wording.
