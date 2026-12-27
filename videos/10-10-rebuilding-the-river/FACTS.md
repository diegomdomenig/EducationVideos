# 10.10 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the arXiv PDF. **We trained and ran no model.** Our own sums: [`experiments/mixing.py`](experiments/mixing.py) → [`data/mixing.json`](data/mixing.json). Values read off figures: [`experiments/read_figures.py`](experiments/read_figures.py) → [`data/lookback.json`](data/lookback.json).

## Our own numbers

| Claim | Where from |
|---|---|
| Close to 180 streams in a model with ninety floors | Two per floor (looking back at words, and the room). "Near the top": the last floor sees 178 before it |
| 1.05 to the power 60 = 18.68; 0.95 to the power 60 = 0.046 (a twentieth is 0.05); doubled after 14 to 15 floors | `mixing.py` |
| 8 and 4 become 7 and 5, then 6.5 and 5.5 | By hand and `mixing.py`. ¾·8 + ¼·4 = 7, ¼·8 + ¾·4 = 5 |
| Sixty random tables: 18.5 times the water; with the rule 1.000 times | `mixing.py`, seed 10: 4 channels, starting at 8, 4, 2, 2; mostly your own channel, up to 10% from the others, rows adding up to 1.05 on average. Over 500 seeds: median 18.7, from 16.6 to 20.8. "Corrected": rows and columns rescaled in turn, as in DeepSeek's paper |
| The rule needs three things: rows, columns, nothing below zero | With columns alone, the total is kept but one channel can grow (8, 4 → 9, 3 in our example) |
| **Illustration, invented:** the pictures in the river; the share "cup 71%" and all others in section 6; the river as a plain average, so that the cup's share is 1/n in section 2; the braids' shapes | No measurement |

## Xie et al., DeepSeek, 2025
*mHC: Manifold-Constrained Hyper-Connections*, [arXiv:2512.24880](https://arxiv.org/abs/2512.24880), version 2 (5 January 2026; first version 31 December 2025). **The makers measured everything themselves.** Models with 3, 9 and 27 billion weights, four channels.

| Claim | Source |
|---|---|
| Should be about 1, peaked at 3,000 | Section 3.1, p. 6, and Figure 3b: largest row sum of all tables multiplied, "peaks of 3000", 27B model |
| Training lurched | P. 6: "an unexpected loss surge around the 12k step"; Figure 2, p. 7. The curve in the film is Figure 2a, the gap in loss to the model with the rule, taken from the PDF's own line by [`experiments/loss_curve.py`](experiments/loss_curve.py) → [`data/lurch.json`](data/lurch.json) |
| Rows and columns add up to one, nothing below zero | Equation 6, p. 8. Forward: rows, backward: columns (Figure 3 caption) |
| Smooth with the rule | Section 5.2 and Figures 5 and 7. The multiplied tables then stay near 1 (up to about 1.6, p. 14, because 20 rounds of rescaling are only approximate) |
| Won all eight tests against the plain river | Table 4, p. 13. For example GSM8K 46.7 / 53.8, MMLU 59.0 / 63.4. Without the rule also better than plain on all eight; the rule is ahead on seven of eight (not on MATH, 26.4 / 26.0) |
| After sixty steps, all entries lie between 0.21 and 0.29 | Figure 8, p. 14, bottom right |
| 6.7% more training time | P. 4. Not in the film |

## Zhu et al., ByteDance, 2024
*Hyper-Connections*, [arXiv:2409.19606](https://arxiv.org/abs/2409.19606), ICLR 2025. Own models: ordinary ones with 1 and 7 billion weights, and a mixture of experts with 7 billion. "Made their models better": abstract and Figure 1. They saw no spikes at their sizes (Section 4.1).

## Kimi Team (Moonshot), 2026
*Attention Residuals*, [arXiv:2603.15031](https://arxiv.org/abs/2603.15031), 16 March 2026. **Own models, own tests.**

| Claim | Source |
|---|---|
| The comparison with a memory carried through time | Section 3, p. 3, "The Duality of Time and Depth". So the thread of this video is the authors' own argument, not only ours |
| Strength per floor: 1.07 in the middle (floor 14), 12.15 at the top, ratio 11.4; looking back at most 1.91 | Figure 5b, p. 10, read from the curves. 27 floors, 48B model, looking back in groups of six side streets. The y-axis is "output magnitude" |
| "By the time you get to the top, the early notes are too hard to get back" | Their argument for the design (p. 3), not a measured fact, and the film says so |
| No floor gets to two | Figure 5b. P. 10: the adding starts again at every group's border, which is why the size stays bounded. It isn't because the shares add up to one |
| One learned question per floor, a softmax over all earlier streams, the word included | Section 3.1, p. 4 |
| Shares of the small model | Figure 8, p. 13, "Full AttnRes, Pre-Attn", averaged over tokens, read from the cells' colours with the printed bar. Check: every row adds up to 0.99 to 1.03, except the first, which should be 1 and reads 0.90, where the bar ends |
| Floor 16: 0.595 from stream 27, 0.147 from stream 1, 0.006 in all from streams 28 to 30, 0.013 from the word | Stream 0 is the word, odd ones are the looking-back steps, even ones the rooms. So 27 is floor 14 and 1 is the very first step |
| "In the lower half, the light mostly runs along the edge" | Our reading of the panel: up to floor 8 the largest share lies among the last few streams, above that it scatters. P. 13 says of all four panels: "Each layer attends most strongly to its immediate predecessor", which this panel shows only roughly |
| Better on 14 of 15 tests, one draw (MMLU-Pro, 52.2) | Table 3, p. 10. Differences from 0.2 to 7.5, median 1.7; 10 of the 14 gains are below 2 |
| 1.25 times the computation (description) | P. 8–9, fitted over five sizes up to 528M active weights |
| Four channels tested by the rival (not in the film) | Table 2, p. 9: a lighter variant of DeepSeek's design is about level with the grouped kind |

*Kimi K3*, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653), Section 2.2, p. 6: groups of 12 floors, nine sources counting the word. 93 floors: as in 10.9. Only a joint gain for all changes is given (2.5 times against Kimi K2, p. 2).

## Outside check
Qin et al., *Multi-Stream Attention Residuals*, [arXiv:2610.13630](https://arxiv.org/abs/2610.13630), version 2 (23 December 2026). Shanghai Jiao Tong University, Xiaohongshu (Dots Studio), Peking University and others. Table 1, p. 9, 28B models: averages 44.6 / 47.4 / 49.4, and 52.4 for their own design. At 18B: 37.5 / 41.7 / 41.8 / 45.7. Compute: 1.30 and 1.35 (p. 10). **They're rivals with a design of their own**, and don't belong to either lab. Looking back lost to the plain river on BBH in both sizes, and four channels lost on HumanEval in both sizes (description). A smaller study (Luo et al., [arXiv:2607.27230](https://arxiv.org/abs/2607.27230), up to 1B) also reports gains. We didn't find a published failure, which proves nothing.

## Shipped by late December 2026

| Model | Kind | Source |
|---|---|---|
| DeepSeek-V4 (April 2026; 1.6 trillion weights) | four channels, with the rule | [Report](https://arxiv.org/abs/2606.19348), Sections 2.2 and 4.2.1. Month: Raschka's gallery (24 April) |
| GLM-5.3-Flash (August 2026) | four channels, with the rule | Its published configuration: `mhc: true`, `hc_mult: 4` |
| Tencent Hy4 | four channels, "identity" kind | [Model card](https://huggingface.co/tencent/Hy4) |
| Kimi K3 (July 2026), and its later versions | looks back | Report. Months: Raschka's gallery |
| Inkling 2 Small and Mini (November 2026) | looks back | [Thinking Machines](https://thinkingmachines.ai/news/inkling-2-mini/) for Mini, [Raschka's gallery](https://sebastianraschka.com/llm-architecture-gallery/) for Small |

None of these reports, as far as we've seen, compares the giant with a twin that has the old river. We didn't read a report for Hy4 or GLM-5.3-Flash.

## Going round again (description only, not in the film)
Thinking Machines, [*Introducing Inkling 2 Mini*](https://thinkingmachines.ai/news/inkling-2-mini/), 20 November 2026. **Own model, own tests.**

- 24 floors, the middle 12 three times, "48 layer applications per token from 24 stored layers". 26.4 billion weights.
- New rounds read "the middle blocks' outputs from the previous pass". The way back is through attention residuals.
- Sister model with one to five rounds: 3,703 tokens of reasoning at one round, 1,661 at five, on science questions it got right each time. Words per sentence and share of dictionary words unchanged.
- "at this scale we do not see a meaningful reduction in the monitorability of their reasoning". Limits they name: rewards were trained at three rounds only.
- Without writing: 16 seconds at one round, 37 at three, then flat (description).
- GLM-5.4: 754 billion weights (28.6 times Inkling 2 Mini), 78 floors, of which 28 go round twice: its published [configuration](https://huggingface.co/zai-org/GLM-5.4). Weights released on 23 December 2026: Raschka's gallery and press. The service itself was announced on 23 November (press only).
- "Disputed" (description): Thinking Machines reports a clear gain at equal compute. The survey named in the curriculum ([preprints.org 202610.1404](https://www.preprints.org/manuscript/202610.1404)) is quoted in search results as finding that a repeat is worth less than a fresh block.

## Earlier videos
1.7 (two troubles, the counter), 1.8 (keep every case), 2.5 (the plus sign, He et al. 2015, two streams per floor), 7.8 (a plan too long for one climb), 10.9 (93 floors; its ending asks how crowded a river can get and says that Kimi K3's makers rebuilt theirs, without saying how).

## Corrections to the curriculum entry
- "Nearly 19 times" is right (18.68).
- "Several parallel streams with a constraint so the signal can't blow up": the constraint isn't part of the original idea. ByteDance's version had none, DeepSeek added it, and Tencent's kind drops the mixing instead.
- "Mostly from the labs proposing the changes" is still true, but both ideas have now been taken up by other labs, and there's one comparison by a third party with its own horse in the race.
- Looping models were left out of the film for its flow and moved to the description. They aren't only small any more (GLM-5.4).

## Couldn't check
- The full text of the survey on looped models (the site blocks us; search excerpts only) and Z.ai's own announcement.
- "Practically every large model kept it" (2015 to 2025) is common knowledge, supported by the introductions of both 2025–26 papers, not a count. There were earlier attempts at small sizes.
- "I haven't found" stands for a search on one day.
