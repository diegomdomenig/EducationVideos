# 2.2 · Facts

Checked at the source on 2026-12-26 unless marked. Page numbers are those of the PDF.

## Real numbers from GPT-2 small
Run on 2026-12-26 with `experiments/real_model.py`; results in `data/real_model.json`.

| Claim | Where |
|---|---|
| "…from the bottle into the cup until the cup was": *full* 11.8%, *empty* 8.5%. "…until the bottle was": *empty* 15.5%, *full* 9.5%. These two words are the likeliest two both times | `main` |
| Block 1, piece 0.1: the second "cup" gives 52% to the first and 47% to itself; "bottle" gives 52% to the first "bottle" and 46% to itself | `gap_b`, `word_12` |
| Block 5, piece 4.11: "was" gives 100% (rounded) to the word before it, in both sentences | `gap_b`, `word_13` |
| "was" starts with the same 768 numbers in both sentences | The input is `wte[token] + wpe[place]` in `gpt2()`: same token (373), same place (13) |
| Whatever makes the difference went from the last noun to "was" through attention | The sentences differ only in word 12, earlier words can't look ahead, and every other operation in `gpt2()` treats each row alone |
| Queries, keys and values have 64 numbers, the river 768; a fourth table writes back at full width | `gpt2()`: `reshape(n, 12, 64)`, then `attn.c_proj`. Per head; the script leaves heads to 2.4 |

**Fine print:** "bottle" leans towards *empty* whichever way the water goes. With the pouring reversed ("from the cup into the bottle until the bottle was") GPT-2 gives *empty* 18.0%, *full* 9.2%. More comparisons are in `data/clean_test.json` (`experiments/clean_test.py`). So the script says that the answer flips, and never that the model followed the pouring.

**Not shown by any of this:** what the two pieces of attention hand over in our sentence, or whether they cause the change in the answer. The script says only where they look.

## Papers
| Claim | Source |
|---|---|
| Queries, keys, values; output is a weighted sum of the values | Vaswani et al. 2017, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762), section 3.2, pp. 3–4 |
| The formula, with a division in it | Equation 1, p. 4: softmax(QKᵀ/√d_k)V. We show it without the division and say that something is missing |
| The division matters "when the arrows get long" | p. 4: for large d_k "the dot products grow large in magnitude, pushing the softmax function into regions where it has extremely small gradients" (the authors "suspect" it) |
| A group at Redwood Research, 2022, this same GPT-2 | Wang et al., [arXiv:2211.00593](https://arxiv.org/abs/2211.00593), p. 1: five authors at Redwood Research, one also at UC Berkeley |
| Pieces that look back from a repeated name to its earlier mention | p. 4, "Duplicate Token Heads": 0.1 and 3.0 (0.10 weaker). On random tokens too: p. 8 and p. 22 |
| Pieces that mostly look at the word before | p. 4 and p. 8, "Previous Token Heads": 2.2 and 4.11 |

## Follows from the design
- One arrow for both jobs: two equal words get equal arrows, so the second "cup" ties with the first, 5 and 5, 38% each. Checked in `toy.py`.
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
- **Handing over whole rivers:** the second "cup" would read bottle 0.11, cup 1.88, small word 0.01, late 1.04, fuller 0.84, emptier 0.11.
- The relay in three hops (section 8) is invented, and the narration says so.
- The question in the description: query (0, 2) gives scores 0, 0, 4, −2, 2 and shares 1.6%, 1.6%, 85.1%, 0.2%, 11.5%.

## Left out on purpose
Causal mask (2.3), √d and heads (2.4), bias terms and normalisation. All four are in the description or announced at the end.

## Not checked
- That most heads are hard to interpret is general knowledge in the field. Part 8 of the curriculum covers it.
- The 3Blue1Brown link comes from the curriculum and wasn't opened.
