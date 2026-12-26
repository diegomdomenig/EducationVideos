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
- **The draw on screen** (seed 391) was picked by a rule in the script: near the average at 4 and 64, above 99% at 512, near the scaled average at 512, and with a different favourite at 4 than later. Shares at 4: 1, 0, 3, 9, 49, 1, 1, 0, 1, 35%. At 64 the third key has 87.3%, at 512 it has 99.9%. Divided: 13, 8, 31, 6, 2, 1, 23, 1, 0, 17% (rounded). The script says it was picked.
- The average hides how extreme it gets: at 512 the middle draw gives the favourite 99.99%, and 71.6% of draws give it more than 99%.
- Winner against runner-up at 512: 53.8 against 46.7. e to the 7.1 is about 1,200, "more than a thousand times".
- **The nudge:** 0.2 added to the runner-up's number just before the softmax. 0.083% → 0.101% undivided, 22.7% → 26.4% divided. This is about the slope of the softmax itself. Seen from the scores before the division, the divided version also passes on only 1/√d of the blame, which the video leaves out.
- **Squares:** from x, a step of one up or down gives an average square of ((x+1)² + (x−1)²)/2 = x² + 1. The real steps are products of two independent numbers with variance 1, whose square also averages 1.

## GPT-2 small

`experiments/real_heads.py`, results in `data/real_heads.json`: all 144 patterns for our sentence.

- **Block 5, head 12** (4.11 when counting from 0): words 2 to 13 put 99.9% on the word right before, on average, and never less than 99%. Wang et al. call the same head a "Previous Token Head" (Figure 2).
- **"Many of them mostly rest on the very first word":** averaged over words 2 to 13, eight of the other eleven heads put more than half on "She" (heads 2, 3, 5, 6, 7, 9, 10, 11). Head 8 looks mostly at itself (47%). Heads 1 and 4 are mixed.
- "As if they had nothing better to do" is a way of describing the picture. We didn't test what these heads do.
- 12 blocks, 12 heads, 64 numbers per head, river 768, division by √64 = 8: `research/toys/gpt2_numpy.py`, `gpt2()`.
- 768 × 768 = 589,824 = 12 × (768 × 64), for each of the three tables. Without the constants (biases).

## Papers

| Claim | Source |
|---|---|
| "We suspect that for large values of dk, the dot products grow large in magnitude, pushing the softmax function into regions where it has extremely small gradients" | Vaswani et al., p. 4 |
| The sum in a footnote: q · k "has mean 0 and variance dk" | same, p. 4, footnote 4. They state the result; the argument with squares is ours |
| "Due to the reduced dimension of each head, the total computational cost is similar to that of single-head attention with full dimensionality" | same, p. 5 |
| "With a single attention head, averaging inhibits this" (the microphone) | same, p. 5. The comparison is ours |
| One head 24.9 BLEU, eight heads 25.8, same amount of computation, English to German | same, p. 9, Table 3, rows (A) and base. Also there: 32 heads give 25.4, "quality also drops off with too many heads" (not in the video) |
| Paul Michel, Omer Levy, Graham Neubig, 2019 | Michel et al., p. 1 (NeurIPS 2019) |
| Translation model, 6 layers, 16 heads per layer, English to French; the reading part has 96 heads | same, p. 3 and p. 4, Table 1 |
| "only 8 (out of 96) heads cause a statistically significant change in performance when they are removed from the model, half of which actually result in a higher BLEU score" | same, p. 4 |
| About a fifth can go unnoticed: "up to 20% and 40% of heads from WMT and BERT (respectively), without incurring any noticeable negative impact. Performance drops sharply when pruning further" | same, p. 6. The curve is Figure 3a, to be traced when animating |
| Heads that look back from a repeated name to its first mention | Wang et al., p. 4, Duplicate Token Heads |

## Illustrations

- "was" looking at "cup" and "poured" with 50/50 and 80/20, and the violet blocks (section 4).
- The twelve sheets with different favourites in section 7.

## Our reasoning, not a source

- "The rest may be able to cover for it": Michel et al. call most heads "redundant given the rest of the model" (p. 4), which fits, but they don't show which head covers for which.
- "It can learn to make its scores bigger": follows from the tables being learned weights.

## Corrections to the curriculum entry

- 0.95 and 0.32 are right, as averages. "Splitting costs roughly nothing" should read "no more than one head of full width".
- "Many can be removed with little effect" holds one at a time, and for about 20% together in the translation model, not without limit.

## Not checked

- Why heads rest on the first word. The script only says what it looks like.
