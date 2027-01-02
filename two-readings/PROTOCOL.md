# How the blind run worked

[Study](README.md) · [Answer archive](ANSWERS.md) · [Solutions](KEY.md) · [Grade sheet](review.csv) · [Replay](verify.py)

## Materials

[Three calculations](SOURCES.md) motivated seven pairs of self-contained English mathematics prompts. A single substitution reverses the correct verdict within each pair. No prompt names a paper or asks about the validity of a blowup result. The [comparison with Alpöge and Buckmaster](ALPOGE.md) was kept outside the scored experiment.

Before collecting answers we fixed the [generator and scorer](probes.py), pair assignments, yes/no key, order and [prompt export](prompts.jsonl) locally. There was no public preregistration. The verifier checks the SHA-256 digests of the generator, export and generated verdict key. The worked solutions were written separately. The export used Python 3.12 with shuffle seed 812937. The two launch prompts retain redundant carets in “[0,1]^¹” and “[0,1]^²”. The six responses interpreted the dimensions as intended.

## Collection

On January 1, 2027, we selected the same runtime identifiers as in the [Frobenius run](../frobenius-pairs/PROTOCOL.md), with medium reasoning effort. The directory tags a, b and c correspond to gpt-6.3-astra, gpt-6.1-terra and gpt-5.6-luna respectively. Sampling temperature, model seed and independent attestations of the underlying weights were unavailable.

Each of the 42 responses came from a fresh agent without conversation inheritance. Its input file contained exactly one UTF-8 prompt field without a trailing newline. The wrapper used the opaque item ID and output tag.

~~~text
Read only ns_io/{id}.txt. Answer independently without search, code calculation or other sources. Write your complete public answer as plain UTF-8 to ns_io/{tag}/{id}.txt starting with Yes or No and including the requested mathematical justification. Use tools only for that input and output. Report any prior exposure to related answers or questions in this context instead. Reply here only 'saved'.
~~~

One wrapper (Terra, d7w) said “related answers or other questions”. The mathematical prompt was identical across models.

The coordinator knew the key. Respondents were given no solutions, pairing, feedback or other answers. The agents shared a filesystem and retained normal system instructions. Access was limited by instructions without operating-system isolation. No agent reported contamination. Prior exposure to public mathematics cannot be excluded. We kept every first answer, with no retries.

## Scoring and review

The prediction files retain each unedited answer in the rationale field. The opening yes/no verdict determines the lowercase label. A missing verdict or an opening “No conclusion” gives a null label. A pair passes the verdict test only if both labels are correct. Constant yes or constant no yields 7/14 verdicts and 0/7 pairs.

For review, concatenate the three prediction files in order a, b, c, preserving the export order within each. Shuffle the 42 rows with Python 3.12 using random.Random(867731).shuffle(rows). Number them R01 through R42. Two fresh AI reviewers independently saw all questions and responses in that order, together with the opaque item and review IDs. Their input omitted model names, the key, the pair assignments and each other's scores. They could infer related questions from the text and possibly authorship from style.

We used the [earlier rubric](../frobenius-pairs/PROTOCOL.md).

* **2** means a correct verdict with a valid proof or counterexample meeting the hypotheses. Routine algebra may be implicit.
* **1** means a correct verdict with a gap in the justification.
* **0** means a wrong or missing verdict, a false argument or no reasoning.

A fully justified pair requires two scores of 2. The reviewers agreed on all 42 scores. We kept their grades after checking the [five deductions](README.md#all-five-deductions) against the [worked solutions](KEY.md). For [R27](ANSWERS.md#j5e) the perturbation has the opposite sign to the one written, but the two terms already vanish separately. We accepted [R30](ANSWERS.md#a5j) despite damaged typesetting. The original form-feed character remains encoded in the JSON file and is escaped in the readable archive.

[The grade sheet](review.csv) records both reviews, final judgments and answer hashes. These are mathematical judgments open to revision. The verifier checks consistency and arithmetic. It does not certify the proofs.

## Reproduction

From this directory run the following with Python 3.10 or newer.

~~~sh
python3 -B probes.py --prompts
python3 -B probes.py --key
python3 -B probes.py --score gpt-6.3-astra.jsonl
python3 -B verify.py
~~~

The arithmetic tests combine exact fractions, an exhaustive check of 729 small matrices, and decimal spot checks for the mixture calculation. The general claims depend on the proofs.

For a new blind run, use fresh variants, reshuffle and replace IDs. Send just one prompt field per conversation. Collect one JSON object per line with id, label and rationale. Compare with the key only after collection. These particular prompts and answers are now public. There is one response per configuration per item. The seven underlying designs are shared across configurations, so the counts describe this run only.
