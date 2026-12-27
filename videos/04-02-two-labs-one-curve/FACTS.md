# 4.2 · Facts

The papers were downloaded and read on 2026-12-26 (the relevant sections, not every appendix). Pages are those of the PDFs. We trained nothing. Sums: [`experiments/arithmetic.py`](experiments/arithmetic.py).

## OpenAI: Kaplan et al. 2020, [arXiv:2001.08361](https://arxiv.org/abs/2001.08361)
| Claim | Source |
|---|---|
| Slope 0.73 (raw fit 0.88), text 0.27 | p. 16, Figure 14 and eq. 6.1: N = 1.3 × 10⁹ · C^0.73, raw N = 1.6 × 10⁹ · C^0.88, C in petaflop-days (8.64 × 10¹⁹ operations). p. 3: "D ∼ C^0.27" |
| "Big models may be more important than big data." | p. 19, section 8 |
| Large models, stopped early | p. 1: "training very large models on a relatively modest amount of data and stopping significantly before convergence" |
| Word tables left out of the size, and why | p. 6, section 2.1: "we do not include these when discussing the 'model size' N; we will see that this produces significantly cleaner scaling laws". The compute leaves them out too (p. 7) |
| Same warm-up, settings and long plan for all | p. 7, section 2.2: 2.5 × 10⁵ steps, 512 × 1,024 tokens a step, "3000 step linear warmup followed by a cosine decay to zero" |
| "They'd noticed that last problem themselves" | The batch size: Figure 14's adjusted fit; Porian et al. p. 6, section 3.5: "Kaplan et al. notice this issue, and attempt to correct for it" |

- Its rule at Gopher's budget (5.76 × 10²³): 1.3 × 10⁹ × 6,667^0.73 = 804 billion, without word tables, which are negligible at that size. **Our sum**, not in the paper. Hoffmann et al. draw the same line in their Figure 1.

## DeepMind: Hoffmann et al. 2022, [arXiv:2203.15556](https://arxiv.org/abs/2203.15556), v1
| Claim | Source |
|---|---|
| Three methods: 0.50 (0.488, 0.502), 0.49 (0.462, 0.534), 0.46 (0.454, 0.455). 10th to 90th percentile; "80% of the dataset is sampled 100 times" | p. 8, Table 2 |
| About 70 billion at Gopher's budget | 67B (Figure 2, p. 5; Table 3, p. 8) and 63B (Figure 3, p. 6). The third method says 40B (p. 7). "Between 40 and 70 billion" (p. 9), and they built 70B |
| Ten times the budget: model ×5.5, text ×1.8 by OpenAI's rule | p. 1. From 0.73 and 0.27 we get ×5.4 and ×1.9 |
| The giants: GPT-3 175B, Gopher 280B, Megatron-Turing 530B; 300, 300 and 270 billion tokens | p. 3, Table 1. LaMDA (137B) read 168 billion, hence "most of them" |
| Gopher's budget; 70B on 1.4 trillion tokens; "over 400 models" | pp. 1–2, 9 |
| Better on nearly every test | All of The Pile (p. 10), 51 of 57 MMLU tasks (p. 12, Figure 6), all but 4 of 62 BIG-bench tasks (p. 11). It also differs from Gopher in optimiser and tokeniser (p. 9), so size isn't the only change. They compared the two rules directly too: 2.80B beat 4.74B at 10²¹ operations (pp. 26–27) |
| Their explanation: one schedule planned for 130 billion tokens | p. 3, section 2 |
| Their second reason: "Most of OpenAI's models were much smaller than theirs" | p. 3: the majority of DeepMind's runs have more than 500 million parameters, while many of OpenAI's have fewer than 100 million. The two bars run from 768 parameters to 1.5 billion (Kaplan p. 7) and from 70 million to 16 billion |

By 6 × parameters × tokens, Gopher comes to 5.0 × 10²³ and Chinchilla to 5.9 × 10²³. The paper calls the budgets the same. Draw the slabs to scale, with the difference.

## Going back to the scene: Porian et al. 2024, [arXiv:2406.19146](https://arxiv.org/abs/2406.19146), v4
| Step | Slope (95%) | Best size at 5.88 × 10²³ | Source |
|---|---|---|---|
| a. OpenAI's choices | 0.835 (0.82, 0.85) | 3T | p. 2, Figure 1; p. 5, Table 1 (RefinedWeb) |
| b. + output table counted | 0.706 (0.69, 0.72) | 787B | |
| c. + warm-up as long as the model is large | 0.602 (0.59, 0.62) | 292B | |
| d. c + cooling planned for each run | 0.571 (0.56, 0.59) | 183B | |
| e. c + tuned settings, **no** cooling | 0.497 (0.49, 0.50) | 77B | |

- "Over 900 training runs": p. 2. On a second dataset: 0.864, 0.699, 0.603, 0.574, 0.518.
- **The dots** are read from the PDF's vector drawing and saved in [`data/porian_fig1.json`](data/porian_fig1.json). Lines refitted through them, without the paper's weights, give 0.834, 0.701, 0.604, 0.572 and 0.497. On screen we use the paper's slopes. Panels a and b show 11 dots, the others 12.
- **Which dots moved:** at 1.25 × 10¹⁶ operations 1.23 → 12.5 million; at 1.28 × 10¹⁹ 371 → 374 million (read from the figure). Panel a leaves the output table out of size and budget, panel e counts it, so part of the change is the counting itself. The first dot's 1.23 million is really about **8.2 million** with its table: **our estimate**, interpolated in Porian's Table 2 (1.049 → 7.504 and 1.741 → 9.810). It's marked as an estimate on screen, and so are the rings and arrows of scene 4.
- 0.331M of 5.173M written down (×15.6), and 826M of 902M: p. 17, Table 2. "Roughly 10% at larger models to roughly 90% at smaller models": p. 5.
- Warm-up 3,000 × 2¹⁹ = 1.57 billion tokens: p. 4. Small runs in it: p. 5, section 3.3, and Figure 2. From the dots of panel b, the four best runs at the smallest budgets read 0.7 to 1.6 billion tokens (our sum). On screen: 0.72 and 6.7 billion for the smallest and the largest. "Forced to use more training tokens": p. 5.
- Cooling helps the loss but barely moves the best size: p. 6, section 3.4; pp. 2–3. At Chinchilla's budget it still takes 292 to 183 billion.
- "A few hundred steps, which is likely too little": p. 6, section 3.5. The 317 and 15,200 steps on screen are our sums from the dots of panel e.
- The settings were tuned at 20 tokens per parameter, DeepMind's own ratio (footnote 6); section 5.2 and Appendix G.4 argue that it matters little. In the description.
- With only OpenAI's own correction plus its counting and warm-up they get 0.717 against the published 0.73: p. 7 and Appendix H. That's why "mostly the counting and the warm-up".
- The largest budget is 2.56 × 10¹⁹, and Chinchilla's is 22,969 times larger.
- Why small models: p. 10, section 5.2, "Scaling may effectively mitigate each of the issues we identify". **"Lever" is our picture for it**, not the paper's word.

## The counting, again (description only): Pearce & Song 2024, [arXiv:2406.12907](https://arxiv.org/abs/2406.12907), v3
- DeepMind's formula, counted without word tables, at OpenAI's sizes: 0.78 or 0.74, depending on whose fit of it one uses (pp. 6–7), against 0.51 or 0.46 (p. 3). Our rerun of their equation 19 gives 0.785. They call the counting, together with small scale, the primary cause, and don't look at the warm-up (Porian et al., p. 10). Small trained models: 0.49 and 0.74 (p. 9).

## Too sure: Besiroglu et al. 2024 (Epoch AI), [arXiv:2404.10102](https://arxiv.org/abs/2404.10102), v2
| Claim | Source |
|---|---|
| Runs recovered from colours: 245, five outliers dropped, 240 used | pp. 1–4 |
| Slope 0.51, standard error 0.018, 80% range about 0.05 wide | p. 3, Table 1 (0.5126); p. 5 |
| "Over 600,000 experiments, while they likely only ran fewer than 500" | p. 1 |
| The slip: the error was averaged, not summed, so the optimiser stopped early, also in the repeats: "little movement of the parameter values from their initialization" | pp. 4–5. Confirmed by one of the lead authors, S. Borgeaud, **as Epoch reports it**; we haven't seen his post |
| Refit agrees with methods 1 and 2 | p. 5 |
| 4 to 40 tokens per parameter at 10²⁶ operations or more | p. 6 |

**Our check of the 600,000.** The wobble shrinks with the square root of the number of runs; a toy line fit gives 0.049, 0.024 and 0.012 for 240, 960 and 3,840 dots. 0.05 / 0.001 = 50, and 50² × 240 = 600,000. Unrounded, the width is 0.046, which gives 511,000. The paper prints "240 × 2116 = 600,000" on p. 5, but that product is 507,840; 2,116 is 46². DeepMind's ends are rounded to three decimals too, so half a million to 600,000 is an order of magnitude. In the description.

## Past the best point: Llama 3, [arXiv:2407.21783](https://arxiv.org/abs/2407.21783)
- Its fit: 402B on 16.55T tokens, so 41 per parameter; trained: 405B on 15.6T, so 38.5 (pp. 1 and 8).
- "We also train our smaller models for much longer than is compute-optimal", because they do better "at the same inference budget" (p. 2).
- 8B on 15T tokens, so 1,875 each. Meta's model cards list "15T+" for the 8B (`llama3_1/MODEL_CARD.md` in llama-models, and `MODEL_CARD.md` in llama3; opened by our auditor, not by the writer).

## Illustrations, labelled on screen
The clouds behind the two lines in scene 1, the 900 curves, the valley, the swaying line, the recreated coloured figure, the repeated fits, the balls, the lever, the stream of answers, the falling line at the end. The bright and dark tiles in scene 2 count Hoffmann et al.'s 51 of 57 MMLU tasks (p. 12, Figure 6). The 600,000 points are 1,000 by 600, and the lit square is 20 by 20. The six dots of the last chart are a teaser for 4.3, without numbers. The slabs, dots, slopes, ranges and far-end sizes are the papers' numbers.

## Not checked
- That GPT-3 and the others were large *because of* the first paper. Porian et al. (p. 1) say it "was influential in determining the size of GPT-3 and several subsequent models". The script only says that they were built that way.
- "Everybody cools": general practice.
- The post by S. Borgeaud that confirms the slip; we have it from Epoch's paper.

## For the voice
Porian ("PO-ree-an"), Chinchilla, Epoch, Gopher. Kaplan, Hoffmann and Besiroglu aren't spoken. Slopes are written out in the narration files.

## Changes to the curriculum entry
- **"One cloud of training runs":** the paper publishes the winners per budget, so real dots with a real line, and no invented cloud.
- **"Later work blamed several small choices":** yes, but not all of OpenAI's. It had already corrected the batch size, and its published 0.73 contains that.
- **"Chinchilla's own explanation didn't hold up":** its main one. The second, small models, was on the right track.
- **"Stop training early"** is right, in the sense of stopping before a model has learned all it can.
- **"A quarter the size, far more text":** exactly, 4.7 times the text.
