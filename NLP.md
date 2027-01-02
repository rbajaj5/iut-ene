# Can extra kanji identify a missing mathematical condition?

**Result.** Nearby kanji helped recover masked text in this experiment. They did not identify an omitted hypothesis. Testing three explicit readings of compatibility led to an [eñe-product construction](graded.md) and a proof that a fixed matrix cannot give the same result. Both statements concern a chosen local model. The step to IUT III, Corollary 3.12 remains open.

## What was actually written

On [page 11 of the Japanese notes](https://www.kurims.kyoto-u.ac.jp/~motizuki/Uchuusai%20Taihimyuuraa%20riron%20he%20no%20izanai%20%282015-02%29.pdf#page=11), 望月新一 describes compatibility (両立的) with the natural actions in the discussion of the Θ-link. The diagram uses a single exponent for a tuple of square powers. That exponent does not specify an ambient matrix acting on a split lattice. See [the Japanese source notes](sources.md) for the distinction between units and values and the April edition.

I masked each of the three occurrences of 両立的 on page 11 in turn, training exclusively on other pages. The full Japanese context ranked the correct expression **4th, 36th and 3rd**. The third occurrence is in the Θ-link discussion. The ten-kana control ranked it 56th there. This is a diagnostic chosen for its relevance, with the other text on the page visible except for the current mask.

Neither 共通 nor 個別 occurs as a contiguous substring in the extracted pages. Both were introduced here to test scope. There is no evidence of a missing glyph at this location. The following Japanese sentences are original test cases.

| Proposed reading | Formal requirement in the model | Consequence |
| --- | --- | --- |
| 各指数に対して個別に行列を選ぶ。 | For every degree k choose a matrix Gₖ independently. | The [Galois test](kummer.md) gives sharp bounds at degree one. Degreewise existence alone does not impose a product law. |
| すべての指数に共通の行列を使う。 | Choose one fixed matrix G for all degrees. | With the unit and packet product laws, interpolation forces a permutation. One such matrix cannot give the target box for two or more labels. |
| 共通の規則で指数ごとに行列を定める。 | Choose one formula for Gₖ and require products to agree across degrees. | The [graded shear](graded.md) works for three or more labels exactly when the relative ramification index divides the rooted valuation, under the stated assumptions. |

For example, over the unramified quadratic extension of the 29-adics with rooted parameter 29√2, the target exponents are (1, 1, 1). A graded family attains them. Even the union over every fixed matrix commuting with all the model actions gives only (1, 4, 1), before imposing the product law. The target box has **Q³ times** the volume of this latter box, where Q = 29² is the residue field size. This is a comparison of coordinate boxes. The underlying lattice volume is unchanged by each shear.

The construction depends on choosing a base-field element of the correct valuation. [An example with two quadratic extensions](graded.md#can-the-auxiliary-choice-be-removed) shows why requiring an invariant choice matters. The remaining questions are whether the arithmetic reconstruction allows such operations and whether the enlarged region admits an independent upper estimate in the same normalization. See [the conditional volume argument](repair.md). No technical statement by Scholze is used. No German primary text was verified for that purpose.

## Can a model keep those choices straight?

The [blind matrix experiment](matrix-pairs/README.md) turns the three readings above into seven pairs of English mathematics questions. For example, a graded shear can choose a different unit for each row. Which tests force **one** auxiliary scalar to work for both rows in **every** degree? Changing a single tested degree reverses the answer. See [the paired questions and responses](matrix-pairs/ANSWERS.md#scalar) and [the argument](matrix-pairs/KEY.md#scalar).

The matrix questions test deductions from explicit assumptions. They do not supply an interpretation of an omitted word in the Japanese text.

The [Frobenius follow-up](frobenius-pairs/README.md) turns one matrix question into seven further pairs. For example, does the number of possible observations change if we replace “ghosts” with “ordinary coefficients” at exactly the same precision? The [worked comparison](frobenius-pairs/KEY.md#precision) gives the two counts. The [answer archive](frobenius-pairs/ANSWERS.md#precision) shows how each model defended its verdict.

[What does it mean to satisfy a Frobenius test?](frobenius-pairs/DIAGNOSTICS.md) Five proposed counterexamples fail the same first-ghost check. The follow-up turns those failures and a mistake in our own draft into four more language tests. The last asks whether [changing the derivative](frobenius-pairs/CALCULUS.md) can distinguish two series whose original readings agree at every index modulo 81.

## Does matching every pair of readings give one common solution?

In the [two-reading experiment](two-readings/README.md) the answer changes when a Lipschitz family has two parameters instead of one. This is another way to test the difference between “for each pair, choose a parameter” and “choose one parameter for all pairs.” Only one of the three models earned full credit on both [launch questions](two-readings/ANSWERS.md#launch). The [proofs](two-readings/KEY.md#launch) explain why the number of parameters matters.

## Can a model check the same witness twice?

The [simultaneous constraints study](simultaneous/README.md) reuses Luna's two failed polynomials. A single template must repair both, with different signed multipliers allowed. Changing only the cost cap from 182 to 183 reverses the answer while leaving the optimal template unchanged. Compare the [independent answers](simultaneous/ANSWERS.md#repair) with the [optimality proof](simultaneous/KEY.md#repair).

## Masked-text experiment

The [KMNIST project](https://github.com/rois-codh/kmnist#kuzushiji-mnist) supplies ten historical hiragana classes. Its [label inventory](https://codh.rois.ac.jp/kmnist/dataset/kmnist/kmnist_classmap.csv) is おきすつなはまやれを. The separate Kuzushiji-Kanji dataset covers 3,832 character classes. Recognizing a written character and inferring a new logical condition from surrounding text are different tasks.

For the KMNIST control, the program retains only those ten kana in the context and assumes perfect recognition. All methods have the same training answer vocabulary of actual kanji strings, so the control can guess a kanji answer indirectly. No images, OCR training or pixel classification were used. Of 6,037 Japanese character occurrences in the extraction, 622 fall in these ten classes. The 2,870 kanji occurrences comprise 395 distinct characters. None belongs to KMNIST.

| Context retained within 12 Japanese characters on each side | Whole run, top 1 / 641 | Top 5 / 641 | Final character, top 1 / 833 | Top 5 / 833 |
| --- | ---: | ---: | ---: | ---: |
| Training frequency only | 21 | 49 | 72 | 177 |
| KMNIST labels | 11 | 46 | 67 | 153 |
| All kana | 88 | 171 | 126 | 261 |
| Kana and nearest 1 kanji per side | 129 | 193 | 241 | 386 |
| Kana and nearest 2 per side | **143** | 213 | 259 | **420** |
| Kana and nearest 4 per side | 133 | **215** | **265** | 416 |
| Kana and nearest 8 per side | 123 | 208 | 232 | 391 |
| All kana and kanji | 124 | 210 | 234 | 388 |

Keeping two kanji on each side improved the first-choice whole-run count over kana alone on 14 pages, tied on one and fell on three. It got **22.3%** of eligible runs and **15.6%** of all 917 positions if unseen answers count as errors. On the Θ-link occurrence that same setting ranked 両立的 23rd. A better average does not guarantee a better reading of this passage. The additional window sizes were tried after the initial comparison. They are exploratory, with no independent test corpus.

## Method and reproducibility

1. Use [the February 2015 Japanese PDF](https://www.kurims.kyoto-u.ac.jp/~motizuki/Uchuusai%20Taihimyuuraa%20riron%20he%20no%20izanai%20%282015-02%29.pdf), printed pages 2–19. The measurements used a web text extraction with page headers, an extra page marker and generated image descriptions removed. It may contain transcription errors. The April edition is used separately in the source notes.
2. A target is a maximal run of at least two adjacent characters from U+4E00 through U+9FFF. Runs can cross linguistic word boundaries. Mask the entire run or only its last character. Keep the same positions for all context settings. Within each task, a position is eligible if its answer occurs as a target on another page.
3. Work within one page. Strip everything except the Japanese characters specified in [the script](kanji_probe.py) from each side of the mask, take 12 per side and then apply the stated filter. In the last-character task the prefix of the run is visible. Build separate sets of left and right character 1-, 2- and 3-grams and a marker for the nearest retained character. The left context runs outward from the mask.
4. Hold out one entire page at a time. Rank each answer by its best cosine similarity across training examples using binary features. Break ties by training frequency, then Unicode order. Empty feature sets score zero. The algorithm cannot invent a new answer outside its training vocabulary.

The [recorded JSON](kanji_scores.json) gives per-page counts in the order eligible, top 1, top 5, the passage ranks and a normalized transcription fingerprint. The raw PDF text is excluded. A fresh extraction may change run boundaries and scores. For a new run, prepare a UTF-8 JSON array of 18 strings in printed page order with line breaks preserved and no running headings. Compare the fingerprint before expecting exact agreement.

~~~sh
python3 -B kanji_probe.py pages.json > rerun.json
python3 -B -m unittest discover -v
~~~

The offline tests cover the masking rules, held-page exclusion, aggregate totals, the shear identities, Galois examples and Witt-series calculations. They do not re-extract the PDF or authenticate a proposed addition to the source.
