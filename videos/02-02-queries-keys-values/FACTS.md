# 2.2 · Facts

Checked at the source on 2026-12-26 unless marked. Page numbers are those of the PDF.

## Real numbers from GPT-2 small
| Claim | Source |
|---|---|
| "…until the cup was": *full* 11.8%, *empty* 8.5%. "…until the bottle was": *empty* 15.5%, *full* 9.5% | Recorded in `curriculum/part-02-the-transformer.md`, entry 2.2, as output of `research/toys/gpt2_numpy.py`. **Not run again for this script** |
| 49 of 60 versions shift the right way | Same record. "Right way": the log odds of *empty* against *full* are higher after the container poured from than after the one poured into (`demo_bottle_and_cup()`) |
| The 60 versions: 4 people × 5 pairs of containers × 3 drinks | `demo_bottle_and_cup()`: She, He, I, Tom; bottle/cup, jug/glass, bucket/bowl, pot/cup, bottle/glass; water, milk, coffee |
| "was" starts with the same 768 numbers in both sentences | The input is `wte[token] + wpe[place]` in `gpt2()`. Same token (373) and same place: thirteen tokens, and "cup" and "bottle" are one token each (6508 and 9294, listed in 2.1's FACTS) |
| Whatever makes the difference reached "was" through attention | In `gpt2()`, every other operation treats each row alone |
| Queries, keys and values have 64 numbers, the river 768; a fourth table writes back at full width | `gpt2()`: `reshape(n, 12, 64)`, then `attn.c_proj`. Per head; the script leaves heads to 2.4 and the description says so |

## Still missing (nothing invented in their place)
`experiments/real_model.py` is written and **has not been run**, because it loads the model.
- **GAP A:** the odds for each of the 60 versions, for the picture.
- **GAP B:** attention of the real heads on our own two sentences.
- **GAP C:** the 60 versions with the pouring reversed. The recorded test always pours *from* bottle, jug, bucket or pot *into* cup, glass or bowl, so it can't separate "follows the pouring" from "bottles are more often empty". Section 10 says so. One paragraph changes when the result is in.
- We don't know whether *full* and *empty* are the likeliest words, so the script never says they are.

## Papers
| Claim | Source |
|---|---|
| Queries, keys, values; output is a weighted sum of the values | Vaswani et al. 2017, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762), section 3.2, pp. 3–4 |
| The formula, with a division in it | Equation 1, p. 4: softmax(QKᵀ/√d_k)V. We show it without the division and say that something is missing |
| The division matters "when the arrows get long" | p. 4: for large d_k "the dot products grow large in magnitude, pushing the softmax function into regions where it has extremely small gradients" (the authors "suspect" it) |
| A group at Redwood Research, 2022, this same GPT-2 | Wang et al., [arXiv:2211.00593](https://arxiv.org/abs/2211.00593), p. 1: five authors at Redwood Research, one also at UC Berkeley |
| Sentence "When Mary and John went to the store, John gave a drink to" | p. 2 |
| Pieces that look back from a repeated name to its earlier mention | p. 4, "Duplicate Token Heads": 0.1 and 3.0 (0.10 weaker). On random tokens too: p. 8 and p. 22 |
| Pieces that mostly look at the word before | p. 4 and p. 8, "Previous Token Heads": 2.2 and 4.11 |
| They think the place is handed over, not the name | p. 4: "writing the position of the duplicate token"; p. 8: "We hypothesize that these heads […] copy the position of this previous occurrence". The authors list checks they left out (p. 8), so the script says "think" |
| "Place 4" for the first "John" | Counted: When, Mary, and, John |

## Follows from the design
- One arrow for both jobs makes every score mutual, because a dot product doesn't depend on the order. Checked in `toy.py`.
- A query as long as the river would work without a key: qᵀk = xᵀ(W_QᵀW_K)y, which is one table between two rivers. So the key makes comparing cheaper and is no extra power. The script says "that would actually work".
- "Much cheaper": each comparison in GPT-2 small takes 64 multiplications with keys, against 768 with whole rivers.

## Illustrations. Label them on screen
Everything with the five words "bottle into cup until cup" (or "bottle"), all computed by `experiments/toy.py` into `data/toy.json`:
- **Comparing rivers directly:** scores 0, 0, 1, 1, 2; shares 6.7%, 6.7%, 18.3%, 18.3%, 49.8%.
- **Query** (1, 2). **Keys** (2, 0), (−1, 0), (0, 2), (−2, −1), (−1, 1). **Scores** 2, −1, 4, −4, 1.
- **e to the score** 7.39, 0.37, 54.6, 0.02, 2.72; total 65.1. **Weights** 11.4%, 0.6%, 83.9%, 0.0%, 4.2%.
- **Result** (0.839, 0.114), spoken as 0.84 and 0.11.
- **With "bottle" last:** query (2, 1), own key (1, −1), scores 4, −2, 2, −5, 1; weights 84.2%, 0.2%, 11.4%, 0.0%, 4.2%; result (0.114, 0.842).
- The names of the cells and all tables are chosen by hand. The first "cup" and "bottle" start out knowing "fuller" and "emptier".
- The relay in three hops (section 8) is invented, and the narration says so.
- The scores 4 and 1 between words A and B in section 4.
- The question in the description: query (0, 2) gives scores 0, 0, 4, −2, 2 and shares 1.6%, 1.6%, 85.1%, 0.2%, 11.5%.

## Left out on purpose
Causal mask (2.3), √d and heads (2.4), bias terms and normalisation. All four are in the description or announced at the end.

## Not checked
- That most heads are hard to interpret is general knowledge in the field. Part 8 of the curriculum covers it.
- The 3Blue1Brown link comes from the curriculum and wasn't opened.
