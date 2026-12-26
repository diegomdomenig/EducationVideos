# Facts for 2.4

Papers were downloaded and read on 2026-12-26. Page numbers are those of the arXiv PDFs.

## Our own experiment

`experiments/random_keys.py`, results in `data/random_keys.json`. One query and ten keys, every number drawn from a normal distribution with mean 0 and variance 1, 10,000 fresh draws per length.

| List length | Spread of the scores | Favourite's average share | Divided by √d |
|---|---|---|---|
| 4 | 2.00 | 49.3% | 30.4% |
| 64 | 8.01 | 86.5% (script: 87) | 32.0% |
| 512 | 22.59 | 95.2% | 31.9% |
| 4,096 | 64.09 | 98.4% | 32.2% |

- 16, 256 and 1,024 are in the data file too, for the curve.
- **The draw on screen** (seed 18051) was picked by a rule in the script: near the average at 4, 64 and 512, a different favourite at 4 than later, one leader from 64 on, and a fan about as wide as √d. Shares at 4: 0, 5, 8, 49, 3, 19, 5, 4, 2, 4%. The seventh key has 91.4% at 64 and 99.99% at 512, and leads for good from 48. Divided at 512: 3, 19, 2, 16, 4, 12, 29, 4, 3, 8%.
- At 512, 3 of the 10 lines lie outside ±√d, and 22% of all points along the way. √d is a typical distance, not an edge.
- The average hides how extreme it gets: at 512 the middle draw gives the favourite 99.99%, and 71.6% of draws give it more than 99%. The 300 thin lines in section 1 are single draws too.
- Winner against runner-up (the second key) at 512: 33.9 against 24.7. e to the 9.2 is about 9,900, "nearly ten thousand times".
- **The nudge:** 0.2 added to the runner-up's number just before the softmax. 0.010% → 0.012% undivided, 19.1% → 22.4% divided. Seen from the scores before the division, the divided version passes on only 1/√d of the blame. The middle draw at 512 has a slope of 0.0001 undivided against about 0.009 divided, but the average is 0.033 against 0.009, because the few close races pass on a lot. So the script says only "you can hardly see anything move" for this draw, and gives the authors' suspicion as a suspicion.
- **Squares:** from x, a step of one up or down gives an average square of ((x+1)² + (x−1)²)/2 = x² + 1. The real steps are products of two independent numbers with variance 1, whose square also averages 1.

## GPT-2 small

`experiments/real_heads.py`, results in `data/real_heads.json`: all 144 patterns for our sentence.

- **Block 5, head 12** (4.11 when counting from 0): words 2 to 13 put 99.9% on the word right before, on average, and never less than 99%. Wang et al. call the same head a "Previous Token Head" (Figure 2).
- **The row of "was" in block 5:** head 12 gives 100% to "cup", head 4 92% to "cup", head 2 79% to "until", head 8 38% to itself. The other eight give 62 to 85% to "She" (heads 1, 3, 5, 6, 7, 9, 10, 11).
- **"An earlier copy of the same word":** block 1, heads 2 and 6 both give 52% from the second "cup" to the first and 47% to itself. Head 2 is shown.
- **"It has learned to be":** head 12's raw scores spread by 85.6, so by 10.7 after the division. The other eleven spread by 1.3 to 2.6.
- "As if they had nothing better to do" is a way of describing the picture. We didn't test what these heads do.
- 12 blocks, 12 heads, 64 numbers per head, river 768, division by √64 = 8: `research/toys/gpt2_numpy.py`, `gpt2()`.
- 768 × 768 = 589,824 = 12 × (768 × 64), for each of the three tables. Without the constants (biases).

## Papers

| Claim | Source |
|---|---|
| "We suspect that for large values of dk, the dot products grow large in magnitude, pushing the softmax function into regions where it has extremely small gradients" | Vaswani et al., p. 4 |
| "q · k has mean 0 and variance dk" (description only) | same, p. 4, footnote 4. They state the result; the argument with squares is ours |
| "Due to the reduced dimension of each head, the total computational cost is similar to that of single-head attention with full dimensionality" | same, p. 5 |
| "With a single attention head, averaging inhibits this" (the microphone) | same, p. 5. The comparison is ours |
| One head 24.9 BLEU, eight heads 25.8, same amount of computation, English to German | same, p. 9, Table 3, rows (A) and base. Also there: 32 heads give 25.4, "quality also drops off with too many heads" (not in the video) |
| Paul Michel, Omer Levy, Graham Neubig, 2019 | Michel et al., p. 1 (NeurIPS 2019) |
| Translation model, 6 layers, 16 heads per layer, English to French; the reading part has 96 heads | same, p. 3 and p. 4, Table 1 |
| "only 8 (out of 96) heads cause a statistically significant change in performance when they are removed from the model, half of which actually result in a higher BLEU score" | same, p. 4 |
| Ranked by importance, least important removed first; about a fifth can go unnoticed: "up to 20% and 40% of heads from WMT and BERT (respectively), without incurring any noticeable negative impact. Performance drops sharply when pruning further" | same, p. 5–6. All heads of the translation model, not only the 96. The curve is the solid line of Figure 3a, read off by eye: 36, 36, 35.6, 34.1, 32.5, 28, 24.1, 6.8, 0.4, 0.3 and 0 BLEU at 0, 10 … 100% |
| The eight lamps and where they stand | same, p. 4, Table 1, the underlined numbers. Worse without: layer 1 heads 6 and 8, layer 5 head 1, layer 6 head 3. Better without: layer 2 heads 4 and 11, layer 3 head 14, layer 5 head 10. The needle shows the table's own values for the first nine heads |
| Heads that look back from a repeated name to its first mention | Wang et al., p. 4, Duplicate Token Heads |

## Illustrations

- "was" looking at "cup" and "poured" with 50/50, and the violet blocks (section 4).
- The single walk of 768 steps cut into twelve (section 4): random numbers from a fixed seed, picked so that the picture reads well.
- The arcs in the machine (section 7) are 2.1's invented ones.

## Our reasoning, not a source

- "The rest may be able to cover for it": Michel et al. call most heads "redundant given the rest of the model" (p. 4), which fits, but they don't show which head covers for which.
- "It can learn to make its scores bigger": follows from the tables being learned weights.

## Corrections to the curriculum entry

- 0.95 and 0.32 are right, as averages. "Splitting costs roughly nothing" should read "no more than one head of full width".
- "Many can be removed with little effect" holds one at a time, and for about 20% together in the translation model, not without limit.

## Not checked

- Why heads rest on the first word. The script only says what it looks like.
