# 5.8 · Facts

Papers were read on 2026-12-26 as arXiv PDFs; page numbers are those of the PDFs. No network was trained.

## The tree, computed by [`experiments/reuse.py`](experiments/reuse.py) (seeds are fixed, about three minutes on a busy laptop)

**Set-up, our choices.** Leaves and counting as in [5.4's facts](../05-04-sample-check-keep/FACTS.md). Policy as in 5.5: nine weights for the first move, three after each, softmax, step size 0.5. A pile (batch) is 27 attempts. Scores: 1 for 22; ½ for the 13 leaves at most 14 away from 22; 0 for the other 13. This extends 5.5's half point for the 8 (14 away). "Usual" is the pile's average score. One update: average of ratio × (score − average) × slope of log chance. The ratio belongs to a whole path. With the bend: no pull if better than usual and ratio above 1.2, or worse than usual and ratio below 0.8.

| Claim | Number |
|---|---|
| One update on one pile | 3.70 to 3.8% (mean of 1,000 runs) |
| Old chance 1/27, new chance of 22 a third | ratio 9 for a 22; (2/3 ÷ 26) ÷ (1/27) = 9/13 = 0.69 for any other. One ball per leaf: 9 + 18 = 27 |
| Real piles from the even tree | no 22 in 36.1%, one in 37.5%, two in 18.7%, three in 6.0%. The reweighted estimate of the new chance would be 0, 33, 67, 100%; right on average |
| 1.01 to the power 1,000 | 20,959 (after 100 tokens 2.7, after 500 about 145) |

**Chance of 22, mean of 1,000 runs, %**

| Updates per pile | Bend | 1 pile | 5 | 10 | 20 | 40 | Runs above 90% at the end | Runs below 1% at the end |
|---|---|---|---|---|---|---|---|---|
| 1 | no | 3.8 | 4.1 | 4.6 | 5.9 | 10.8 | 0 | 0 |
| 16 | no | 6.2 | 49.5 | 86.0 | 96.6 | 98.8 | 99.9 | 0.1 |
| 64 | no | 32.9 | 80.3 | 88.5 | 92.3 | 94.4 | 94.7 | 5.3 |
| 256 | no | 51.2 | 60.1 | 63.9 | 67.4 | 70.4 | 70.5 | 29.5 |
| 16 | 1.2 | 4.2 | 7.6 | 19.3 | 82.3 | 97.3 | 100 | 0 |
| 64 | 1.2 | 4.2 | 7.0 | 21.3 | 84.2 | 97.3 | 98.9 | 0.2 |
| 256 | 1.2 | 4.2 | 6.7 | 26.2 | 77.5 | 89.9 | 90.1 | 5.0 |

- 16 updates, ten piles: median 92%, middle 80% of runs 76 to 95%.
- 256 without the bend: 24.5% of runs end with more than 90% on one wrong answer. With the bend, none does. A first pile without a 22 leads there in 63% of cases, one with a 22 in 3%. In the first 100 runs, 55 are above 90% after two piles; at the end 67 are, and 33 are lost (the wall of a thousand gives the rates).
- **Steps of another length** (1,000 runs each; ten piles, forty piles, runs above 90% at the end):

| Updates | Bend | Step size | 10 | 40 | Above 90% |
|---|---|---|---|---|---|
| 16 | no | 2 | 89.3 | 94.4 | 94.7 |
| 16 | 1.2 | 2 | 34.5 | 98.0 | 99.4 |
| 16 | no | 4 | 73.9 | 81.3 | 81.4 ("nearly one in five" lost) |
| 16 | 1.2 | 4 | 52.4 | 98.1 | 99.2 ("about one in a hundred") |
| 16 | no | 8 | 66.5 | 73.9 | 74.0 |
| 16 | 1.2 | 8 | 75.3 | 96.4 | 97.1 |
| 1 | no | 8 | 83.4 | 98.9 | 99.9 |
| 1 | no | 16 | 90.9 | 97.8 | 98.2 |

- **With scores of 1 and 0 only, nothing collapses:** 256 updates without the bend end above 90% in all 1,000 runs.
- "More than a quarter still lost": 29.5% in the run of 1,000 on screen; other seeds gave the auditor 25.0, 25.2 and 28.8% (500 runs each), 27.6% pooled.
- **Not "for ever":** a stuck tree still has a small chance of a 22, and a lucky one frees it. That's why the mean creeps from 60 to 70%.
- Largest ratio of a sampled path after the first pile, with the bend and 256 updates: median 1.23, one run in ten above 1.32, highest 1.6. Without: median 26, close to the most possible, 27.
- **Honest comparison:** 16 updates without the bend beat every version with it on this toy. The script says so. The bend makes the number of updates matter less; it doesn't make the toy faster.
- One ratio per move, as PPO does per token: 256 updates without the bend end with 74% of runs above 90%, with it 98%.

**Runs shown.** Seed nearest to the median of its kind (of 60 runs; 12 with the bend). `reuse16`: seed 19, 91.8% after ten piles. `reuse256`, median of the 13 stuck runs in 60: seed 59; first pile 27 paths, no 22, three 8s; the 8 goes from 3.7 to 96.4% in one pile and stays there for the next eight, 97.7% after ten. Its ratio within the pile: 1.02 after one update, 1.45 after 16, 2.2 after 32, 6.9 after 64, 23.2 after 128, 26.0 after 256. Its second pile: 26 eights and one 14, all worth ½. `limit256`: seed 5. In scene 3 the tree of seed 59 stands for the dark cells of the wall of a hundred. In scene 2 the nine 22s among 27 new attempts are the expected number, not a drawn sample.

**Two fine points behind the wording**
- "The ratio multiplies the luck": after 128 updates the 8 has a chance of 86%, so a pile of 27 should hold 23.2 of them, and a ratio of 23.2 is right for one 8, which is what the old model writes in 27 attempts on average. There were three, which count as 69.6, and the whole pile as 73.4. For a policy fixed beforehand, the reweighted average is right on average; ours was tuned on this very pile.
- "One happened to come out ahead": the pile also has five 15s on three paths, three of them on 7 + 3 + 5, whose first move they share with two misses. The 8's branch had none.
- "It pulls harder": the pull is ratio × advantage × slope of log chance. The last factor shrinks as the chance nears 1, so the pull itself peaks at a chance of about a half. The ratio keeps growing up to 1 ÷ old chance.

## Schulman, Wolski, Dhariwal, Radford & Klimov, OpenAI, *PPO*, [arXiv:1707.06347](https://arxiv.org/abs/1707.06347), version 2

| Claim | Source |
|---|---|
| Five authors, OpenAI, 2017 | p. 1 |
| Several steps on the same samples with the plain rule are "appealing" but "not well-justified", and "empirically it often leads to destructively large policy updates" | §2.1, p. 2 |
| The ratio, new chance ÷ old chance, is 1 at the old policy | §3, p. 3 |
| The bent line: min(r A, clip(r, 1 − ε, 1 + ε) A), "say, ε = 0.2" | §3, p. 3, equation 7 |
| "removes the incentive for moving r outside of the interval" | §3, p. 3 |
| Flat only where the page got what it wanted: "we only ignore the change in probability ratio when it would make the objective improve, and we include it when it makes the objective worse" | §3, p. 3 |
| Shapes: better than usual, rises and goes flat at 1 + ε; worse than usual, flat up to 1 − ε, then falls | Figure 1, p. 3 |
| Seven simulated robotics tasks, 3 seeds each, 21 runs, random policy = 0, best result = 1 | §6.1, p. 6 |
| No clipping or penalty −0.39; clipping with ε = 0.1, 0.2, 0.3: 0.76, 0.82, 0.70 | Table 1, p. 6 |
| Below zero because of one robot: "for one environment (half cheetah) it leads to a very negative score, which is worse than the initial random policy" | §6.1, p. 6 |
| Every batch ten times | Table 3, p. 10: "Num. epochs 10", minibatches of 64 out of 2,048 steps. The full pass count, not the number of updates |
| The critic is trained in the same loop | §5, p. 5, equation 9 and Algorithm 1 |

"Proximal means nearby" is the ordinary meaning of the word; the paper doesn't explain the name.

## Others

- TRPO, [arXiv:1502.05477](https://arxiv.org/abs/1502.05477): limits the average KL divergence between old and new policy. "Relatively complicated" is the PPO paper's judgement (p. 1).
- Ouyang et al., [arXiv:2203.02155](https://arxiv.org/abs/2203.02155), appendix C.4, p. 42 (unused in the voice): clip ratio 0.2, and each batch of 512 split into 8 minibatches "for only a single inner epoch". So a well-known language model went over each batch once, with eight updates.
- One ratio per token, the flat regions, and a ratio of 1 at the first step: Lambert, [*RLHF Book*, chapter on policy gradients](https://rlhfbook.com/c/06-policy-gradients), read through a summarising tool, so check the wording before quoting. It also describes a newer method, GSPO, with one ratio per answer.

## Illustrations. Label them on screen

- Pocket and its pages; the thousand-token strip; the line-figure robots. The bent line's height has no scale.

## Our reading, or not checked

- "Writing is the slow part": writing runs the model once per token, one after the other (2.10), while training handles a whole page at once. No measured ratio is given.
- 5.6 and 5.7 weren't written yet; "better than usual" and "which move deserves the credit" rely on their curriculum entries.
- The curriculum's "falls off a cliff and never recovers" doesn't happen on this tree with scores of 0 and 1: there's nothing wrong to lock onto. It needs the half points, and even then it isn't strictly for ever.
