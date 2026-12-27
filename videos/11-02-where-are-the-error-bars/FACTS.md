# 11.2 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the arXiv PDF. Our own sums are in [`experiments/coins.py`](experiments/coins.py), with the results in [`data/coins.json`](data/coins.json). **No language model was run.**

## Miller 2024 (Anthropic)
*Adding Error Bars to Evals: A Statistical Approach to Language Model Evaluations*, [arXiv:2411.00640](https://arxiv.org/abs/2411.00640), version 1.

| Claim | Source |
|---|---|
| Questions are a sample from a larger, unseen pool | Section 2, p. 2: "drawn at random from a (hypothetical, infinite, unseen) super-population of questions" |
| A score's range | Equations 2 and 3, p. 3: standard error √(s(1 − s)/n), range ±1.96 of them |
| The two counts | Section 4.1 (unpaired) and 4.2 (paired), p. 7. Relation with the correlation: p. 8 |
| "Asked everybody who writes such reports to add three things" | P. 8: "We encourage authors of technical reports to include pairwise differences, pairwise standard errors, and score correlations whenever two or more models are being evaluated." Table 5 shows the format |
| Models usually find the same questions hard | P. 8: "eval question scores are likely to be positively correlated, even across unrelated models". Stated, not measured there. The 0.37 to 0.64 of Table 5 are fictional |
| Temperature | Section 3.3, p. 6, "Don't touch the thermostat!". Two sources of variance, the choice of questions and the sampled answer: section 3, p. 5 |
| Clustered questions | Table 3, p. 4: DROP has 9,622 questions in 588 clusters. Table 4, p. 4: standard error 1.34 against 0.44, ratio 3.05, "non-fictional numbers" |
| About a thousand questions for a gap of three points | Section 5, pp. 9–10: ≈969 for 0.03, 80% power, 5% level, evenly spread scores with correlation 0.5. With right-or-wrong questions, equation 9 gives 882 for our first pair and 1,474 for the second |

## Singh et al. 2025
*The Leaderboard Illusion*, [arXiv:2504.20879](https://arxiv.org/abs/2504.20879), version 2 of 12 May 2025. First, last and corresponding authors at Cohere Labs or Cohere; co-authors at Princeton, Stanford, Waterloo, MIT, the Allen Institute and the University of Washington.

| Claim | Source |
|---|---|
| 27 unreleased models from Meta | Abstract, and p. 4: "In a single month, we observe as many as 27 models from Meta being tested privately on Chatbot Arena in the lead up to llama 4 release" |
| In March alone, just before Llama 4 | Figure 6, p. 11: "with Meta alone testing 27 anonymous models in March alone". P. 10 gives January to March as the period and says the tests "occurred just before the release of the Llama 4 models" |
| "Seemed to be Meta's, going by what the models said" | P. 28: attribution by "prompting each model directly and observing how it responds", "inherently approximate" |
| A few big companies could test many versions in private and publish only the score they liked | Abstract: "undisclosed private testing practices benefit a handful of providers who are able to test multiple variants before public release and retract scores if desired". P. 10: "only submit the score of the final preferred version". The script says "reported"; the arena disputes it |
| 43 with the vision board; "very conservative estimate" | P. 11, and Appendix E |
| Nobody outside knows their scores | P. 14: "we do not have access to the final scores of private model variants" |
| One model twice: 1069 and 1052, four models between | Section 3.3, p. 15: "1052 (±21/22) and 1069 (±19/23). As a result, 4 models are positioned between our two identical checkpoints". The model is Aya-Vision-8B |
| Best of N is too high on average | Appendix C, p. 44, a short proof. The authors' simulations (Figures 7 and 8) aren't used |

## The arena's reply
[*Our Response to "The Leaderboard Illusion" Writeup*](https://news.lmarena.ai/our-response), 9 May 2025, last updated 13 June 2025. It answers the first version of the paper.

| Claim | Source |
|---|---|
| A difference like this is just noise | "scores like 1069 (±27) and 1054 (±18/22) have overlapping confidence intervals, meaning the variations are within the expected statistical noise". It says 1054 where the paper's version 2 says 1052. The script uses the paper's, for the scores and for the ranges |
| As many versions as they like | "any model provider can submit as many public and private variants as they would like, as long as we have capacity for it" |
| Luck wears off with new votes | "Because Arena is constantly collecting fresh data from new users, selection bias quickly goes to zero". Its estimate: "around +11 Elo after 50 tests and 3000 votes" |
| "Provisional" (description) | "until additional 2,000 fresh votes have been collected after model release, if more than 10 models were pre-release tested in parallel". A plan announced in May 2025 |
| Policy public since March 2024 (description) | Same page: "published on March 1, 2024". The paper calls it "unstated" (p. 4) |

## Our sums
| On screen | Sum |
|---|---|
| Ranges of the scores | A 80 ± 3.5 (76.5 to 83.5), B 77 ± 3.7 (73.3 to 80.7) |
| First count | Gap 3 ± 5.1 points (−2.1 to 8.1), z = 1.16, luck 0.248: "about one in four" |
| 367, 33, 18, 82 | 367 + 33 = 400, 367 + 18 = 385, sum 500. Correlation 0.70 |
| Second count | 33 to 18 or worse, either way, in 51 fair tosses: exactly 0.0489, and 0.0489 in a million simulated rounds. z = 2.11. Gap 3 ± 2.8 (0.2 to 5.8) |
| 92 and 77 | Unrelated results: 400 × 115 / 500 = 92 and 385 × 100 / 500 = 77. 169 coins, a lead of 15 or more either way: 0.28 |
| Other pair, 50 and 35 | 350 both right, 65 both wrong. Correlation 0.50, z = 1.63, coins 0.128: one in eight. Gap −0.6 to 6.6 |
| Best of 27 | 27 models at 77%, 500 questions of their own each, 200,000 repeats: best on average 80.7%, at least 80% in 81% of repeats, against 6.0% for one model |
| The run on screen | A real run from the simulation, picked because its best is typical: 405 right. Lowest 364. All 27 are in `data/coins.json`. The 40 runs that follow are real draws from a seed chosen to be typical (32 of 40 reach 80%) |
| All 27 on one shared exam | Correlation tuned to 0.69: best 2.1 points above the average, 80% or more in 31% of runs |
| "About one in four" for the two copies | Our rough estimate from the paper's 95% ranges (p. 15): standard error of the gap about 15.3, z = 1.11, luck 0.27. Unpaired, because each copy had its own votes |
| Half-width of the gap's range for k split questions | 196·√((k/500 − 0.0009)/500) points: 5.1 at 169, 3.6 at 85, 2.8 at 51. While the threads are being tied, the variance runs in a straight line from the unpaired to the paired one |
| 15 and 5 (description) | 20 coins: 0.041, one in 24 |

## Invented
Models A and B, their results, the second pair, the scores of other handfuls, and the 27 equal models. All tagged "illustration".

## Corrections to the curriculum entry
- "No evidence of a difference" against "significant": the paired verdict only just crosses the usual line (one in twenty), and only for the more alike pair. At a correlation of 0.5 it doesn't (one in eight). So the script says "a good deal harder to put down to luck", not "very unlikely".
- z ≈ 1.2, 1.6 and 2.1 are right.
- "About two standard deviations from nothing" is right for 27 separate samples (2.0 in our simulation). On one shared exam it's less, as much of the luck is shared.
- The paper doesn't say that Meta's 27 variants were equally good, and couldn't see their scores. The count rests on what the models said about themselves.

## Couldn't verify
- How the 27 variants scored, and Meta's own account of the count.
- How often real model pairs correlate at 0.5 or 0.7. Both are assumptions.
- Whether the arena's "provisional" label was introduced as announced. The description says only that it was announced.
