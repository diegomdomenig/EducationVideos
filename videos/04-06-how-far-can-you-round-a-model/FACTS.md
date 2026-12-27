# 4.6 · Facts

Checked at the source on 2026-12-26 unless marked. Page numbers are those of the PDF. We trained nothing and downloaded no dataset.

## What we ran ourselves
GPT-2 small, the released weights, in plain NumPy with [`research/toys/gpt2_numpy.py`](../../research/toys/gpt2_numpy.py). [`experiments/look.py`](experiments/look.py) writes [`data/look.json`](data/look.json), [`experiments/giant.py`](experiments/giant.py) writes [`data/giant.json`](data/giant.json).

- **Unit:** bits of surprise per token, averaged over one text of 122 tokens (the city by two rivers, the text of the toy script). A second text of 123 tokens is a check. Two short texts, so the differences between runs matter, not the decimals.
- **What's rounded:** the 48 large tables of attention and the MLPs, 84,934,656 weights. The word table, the place table and the short lists stay as released, unless the table below says otherwise. GPTQ leaves the word table and the output alone too (p. 8).
- **The ruler:** evenly spaced marks from the lowest weight to the highest, so 16 values are 16 marks. One for a whole table, or one for every 32 weights of the same weighted sum. The lengths are kept exactly.
- **The writing** is the likeliest next token each time, cut off after 12 tokens. Line breaks aside, it's quoted as it came.

| Rounding | Text 1 | Text 2 | Goes on with |
|---|---|---|---|
| none | 5.43 | 4.78 | full. "I'm not going to drink it |
| 256 values, one ruler per table | 5.96 | 5.41 | hot water on the water into the cup and poured it over |
| 64 values, one ruler per table | 11.23 | 11.13 | . and empty lines |
| **16 values, one ruler per table** | 18.59 | 18.87 | Cameron, twelve times |
| **16 values, one ruler per 32** | 5.58 | 4.76 | full. "I was like, 'I don |
| 8 values, one ruler per 32 | 5.88 | 5.06 | full. "I'm not going to be able |
| 4 values, one ruler per 32 | 9.39 | 8.96 | , the last, the last, the last, the last |
| 16 values, one per 32, *across* different sums | 5.75 | 4.87 | full. "I'm going to drink it," |
| 16 values, one per 32, word table too, down its columns | 5.65 | 4.80 | full. "I was like, 'I don |
| 16 values, one per 32, word table too, along each word's row | 8.76 | 7.59 | a touch dark. The glass was a touch dark. The |
| 16 values, one ruler per table, zero in the middle (15 used) | 10.83 | 10.65 | ,,,,,,,,,,,, |

Guessing blindly among 50,257 tokens costs log2(50,257) = 15.6 bits.

**The table of section 3** is `h.3.mlp.c_proj`, block 4, the way back into the river: 3,072 × 768 = 2,359,296 weights.
- 97.3% are smaller than 0.2 (without the sign). The largest: 17.10, 13.74, 8.65, 6.79, 4.15; the lowest is −4.14.
- One ruler: 16 marks from −4.14 to 17.10, gap 1.416, over three times the width of the heap (−0.2 to 0.2). The mark at 0.109 takes all but 555 weights. 459 of the 555 lie in column 447.
- With a ruler per 32, the middle gap is 0.0242, 59 times smaller ("more than fifty times"). 46 of the 73,728 groups end up with more than half of their weights on one mark.
- It's one of the most extreme of the 48. Shares on the busiest mark run from 42% to 99.98%, and over half in 44 of them.
- Cutting the giant to 0.5 changes nothing (5.43). Cutting every weight in the 48 tables to at most 0.5 gives 6.72.

The heap is a random sample of 6,000 of its weights; weights beyond 0.5 are shown one by one.

## Sizes
70 billion × 2, 1 and ½ bytes = 140, 70 and 35 GB. With an eight-bit scale per 32 weights, 4.25 bits, 37 GB.

## OpenAI's model
| Claim | Source |
|---|---|
| 116.8 billion weights ("a hundred and seventeen") | [gpt-oss model card](https://arxiv.org/abs/2508.10925), August 2025, section 2 and Table 1 |
| Over 90% of them rounded, 4.25 bits per parameter, fits on one 80 GB chip | Section 2.1: "MoE weights to MXFP4 format, where weights are quantized to 4.25 bits per parameter. The MoE weights are responsible for 90+% of the total parameter count" |
| Last training with the coarse values | Section 2.1: "We post-trained the models with quantization" |
| A shared scale of 8 bits for 32 elements of 4 bits | Rouhani et al. 2023, [arXiv:2310.10537](https://arxiv.org/abs/2310.10537), Table 1, p. 3: MXFP4, block size 32, scale bits 8, element bits 4 |

So a block of 32 takes 32 × 4 + 8 = 136 bits, or 4.25 each, which is the figure in the card. MXFP4's marks are floating-point values, not evenly spaced. "Writes perfectly good sentences" is our wording. llama.cpp's older format `Q4_0` does the same with a 16-bit scale per 32 weights (`ggml-common.h`), 4.5 bits.

## GPTQ
Frantar, Ashkboos, Hoefler and Alistarh, [arXiv:2210.17323](https://arxiv.org/abs/2210.17323) (IST Austria, ETH Zurich, NeuralMagic). First posted in October 2022, printed at ICLR 2023.
| Claim | Source |
|---|---|
| OPT-175B, WikiText-2, perplexity: 8.34 as released; 3 bits, nearest: 7.3e3; 3 bits, GPTQ: 8.68 | Tables 3 and 5, pp. 7–8 |
| In bits: 3.06, 12.8 and 3.12 | log2 of those, ours |
| Both use the same marks | p. 6: the baseline rounds "on exactly the same asymmetric per-row grid that is also used for GPTQ" |
| 128 passages from the web | p. 6: 128 random segments of 2,048 tokens from C4 |
| One weight (column) at a time, the others make up for it | Section 3, p. 3: "always updating all not-yet-quantized weights, in order to compensate for the error incurred by quantizing a single weight"; Algorithm 1, p. 5 |
| About four hours on one chip | Table 2, p. 7: 4.2 hours on one A100 |
| 230 ms on five chips, 71 ms on one, per token | Table 6, p. 8: A100 with 80 GB, batch size 1, 3 bits, 3.24× |
| The gain comes from carrying less, not from less arithmetic | p. 9: "speedups from reduced memory movement, and does not lead to computational reductions" |

Only the weights are rounded; the numbers flowing through stay in 16 bits. With **four** bits, plain rounding costs OPT-175B much less: 8.34 to 10.54, against 8.37 with GPTQ. The script uses three because that's where the choice of marks decides everything. GPTQ shares out a leftover by H⁻¹, built from the inputs' products; handing it on in full is the special case in which the inputs always agree. Hoefler was in Zurich, Frantar and Alistarh in Austria, Ashkboos in Zurich.

## The limit
Kumar et al. 2024, [arXiv:2411.04330](https://arxiv.org/abs/2411.04330), p. 1 (Harvard, Stanford, MIT, Databricks, Carnegie Mellon): "the degradation introduced by post-training quantization increases as models are trained on more data"; Fig. 2, p. 5; 465 models, sizes up to 1.7 billion weights. "Every number then has more to carry" is our wording of their guess on p. 5, that with more data the model compresses more information into its weights. "Past some point, the rounded model got worse" is their Fig. 2, left, and the abstract's "actively harmful"; it shows for their smallest models and coarsest rounding, and the curve on screen is a sketch.

## In the description only
- Outliers in the *activations*: Dettmers et al. 2022, [arXiv:2208.07339](https://arxiv.org/abs/2208.07339), pp. 1–2: up to 20 times larger, about 0.1% of the features, in all layers from about 6.7 billion weights on; smaller models show them in some layers. We didn't look for them in GPT-2 small and don't claim them there.
- AWQ: Lin et al., [arXiv:2306.00978](https://arxiv.org/abs/2306.00978), abstract.

## Illustrations
The four weights of 1.4 with equal inputs, the grey text and the wall of the large models, the six waves and their threads, the slivers in the wall, the busy cells and grains of section 7, and the towers, the curves and the tank of section 8.

## Corrections to the curriculum entry
- **Its losses are in nats.** 3.8, 4.0, 8.0 and 6.3 are 5.4, 5.7, 11.5 and 9.1 bits per token.
- **6.3 for "a ruler for every 32 weights" undersells the idea.** The toy script rounds the word table as well, and cuts it along each word's row. That alone explains nearly the whole gap: without the word table, or with rulers down its columns, GPT-2 is nearly as good as before (5.58 and 5.65 bits against 5.43). Whether the groups lie within one weighted sum or across several matters much less (5.58 against 5.75). So the small model *does* run on 16 values, and the opening's answer is the ruler.
- "124 million weights": here the 85 million in the 48 tables.

## Not checked
- Micikevicius et al. 2017 (mixed precision), named in the entry and not used.
- The perplexities for 7.3e3 are printed with two digits only, so 12.8 bits is good to about 0.01.
