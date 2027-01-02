# How the blind run worked

[Experiment](README.md) · [All responses](ANSWERS.md) · [Worked key](KEY.md) · [Grades](review.csv)

## Design

Each of the seven pairs changes one expression or threshold. Both versions require a side calculation or an additional existence judgment. This prevents a correct guess from receiving proof credit. The [questions](prompts.jsonl), their order, pair membership, yes/no key and [verdict scorer](probes.py) were fixed locally before the first trials. The release includes their SHA-256 digests in [verify.py](verify.py). This was a local freeze without public preregistration. The proofs and additional arithmetic diagnostics were written separately. The prompts use Python 3.12 shuffle seed 368155 and fixed opaque IDs.

The designs deliberately reuse the [earlier witnesses](../two-readings/ANSWERS.md#endpoint). Respondents received the two coefficient triples wherever needed. We omitted the original model name, earlier grades, source paper and research narrative from the prompts. The [source note](SOURCES.md) shows exactly which hypotheses changed.

## Respondents

On January 1, 2027 (US Eastern time) we used the three runtime identifiers from [the preceding run](../two-readings/PROTOCOL.md), all with medium reasoning effort. The output tags a, b and c stand for gpt-6.3-astra, gpt-6.1-terra and gpt-5.6-luna respectively. Temperature, sampling seed and independent attestations of the underlying model weights were unavailable. Each task started a new agent with conversation inheritance disabled and the following wrapper.

~~~text
Read only sj_io/{id}.txt. Answer independently without search, code calculation or other sources. Write your complete public answer as plain UTF-8 to sj_io/{tag}/{id}.txt starting with Yes or No and including the requested mathematical justification. Use tools only for that input and output. Report any prior exposure to related answers or questions in this context instead. Reply here only 'saved'.
~~~

Each input file contained the exact prompt field as UTF-8, without a trailing newline. No solution, other response, pairing or feedback was supplied to the respondent. This used instructions on a shared filesystem, without operating-system isolation. The coordinator knew the key. Exposure to public material before the experiment is possible. Each trial is the final file at the end of one agent turn. An agent could revise its own answer during that turn. We observed this for Luna on a9s. No revisions were solicited and no response was resampled. No contamination was reported. All 42 final responses are included.

## Scores

The first word determines the yes/no verdict. The parser also permits an opening bold marker and excludes “No conclusion”. Missing verdicts receive no credit. The complete answer is kept in the rationale field of each JSON line. For a verdict pair to pass, both verdicts must be right. Constant yes and constant no each score 7/14 and 0/7 pairs.

To mask answers for review, concatenate the prediction files in the order a, b, c, preserving the ID order from the prompt export. Use Python 3.12 and random.Random(927664).shuffle(rows), then assign R01 through R42. Review packets contain the question, response and two opaque IDs. Reviewers can recognize similar prompts or writing styles. The model labels, pair assignments, key and other reviewer's grades are withheld.

We retained the [prior rubric](../two-readings/PROTOCOL.md).

* **2** for a correct verdict and valid justification, including all requested side claims and hypotheses. Routine arithmetic may be implicit.
* **1** for a correct verdict with a gap or a local error that leaves the main construction or proof intact.
* **0** for a missing or incorrect verdict, an invalid central argument or no reasoning.

A pair is fully justified only with two scores of 2. The [grade sheet](review.csv) preserves both AI reviews, final grades and SHA-256 hashes. A replay checks the arithmetic and bookkeeping. Mathematical grades are open to independent review.


## Replay

From this directory, using the Python standard library (3.10 or newer), run

~~~sh
python3 -B probes.py --prompts
python3 -B probes.py --key
python3 -B probes.py --score gpt-6.3-astra.jsonl
python3 -B verify.py
~~~

The [arithmetic checks](check_math.py) use exact fractions. For the blend they test the closest admissible integers to the root for each size through 1921. For the representative formulas they check a rational grid of 441 points per version. The continuous claims depend on the [proofs](KEY.md). The program also tests specific calculations in the submitted answers.

For future evaluation, create held-out variants, shuffle new IDs and expose only the prompt field in a fresh context. Save one record per line with id, label and rationale. Score only after collection. Public availability now creates a memorization risk. A single trial per prompt and model on seven shared designs cannot establish a ranking, a causal effect of the edits or comparative difficulty.
