# 4.7 · Facts

The papers were downloaded and read on 2026-12-26, in the sections named here, not in full. Pages are those of the PDFs. We trained nothing.

## The tank: Villalobos et al. (Epoch AI), [arXiv:2211.04325](https://arxiv.org/abs/2211.04325), v2, 4 June 2024
| Claim | Source |
|---|---|
| Indexed web, raw: 510 trillion tokens (95%: 130 to 2,100) | p. 2, Table 1; p. 3, section 2.2.1 |
| Worth training on: 100 trillion (22 to 490). "Between 10% and 40%" of the deduplicated web | p. 5, Figure 3 and section 2.3.1 |
| Counting rereading: 320 trillion (65 to 1,700) | p. 5, Figure 3. They multiply by 3 to 5 |
| "Around 300 trillion", 90% range 100 to 1,000; full use between 2026 and 2032 (80%) | [Epoch's summary](https://epoch.ai/blog/will-we-run-out-of-data-limits-of-llm-scaling-based-on-human-generated-data), 6 June 2024 |

- **No newer estimate found** by two searches and on Epoch's own pages. That isn't proof that there is none.
- The estimate takes Google's index as a stand-in for the web, and Common Crawl for the length of a page. The whole web, with the part behind logins, comes to 3,100 trillion.
- Four readings: Muennighoff et al., [arXiv:2305.16264](https://arxiv.org/abs/2305.16264), p. 1: "up to 4 epochs of repeated data yields negligible changes to loss compared to having unique data". Figure 1: "rapidly diminishing returns" after that, and "at 40 epochs, repeating is worthless".

## The towers: tokens read, by the makers' own account
| Model | Tokens | Source |
|---|---|---|
| GPT-3, 2020 | 300 billion | Brown et al., [arXiv:2005.14165](https://arxiv.org/abs/2005.14165), as used and sourced in 4.1; not opened again here |
| Llama 3, 18 April 2024 | "over 15 trillion" | `MODEL_CARD.md` in meta-llama/llama3 |
| DeepSeek-V4-Pro, April 2026 | 33 trillion | [arXiv:2606.19348](https://arxiv.org/abs/2606.19348), stamped 26 April 2026, pp. 5 and 25. "More than 32T" in the abstract |

- Not used, but checked: Llama 4 Scout, "~40 trillion" (model card, 5 April 2025), partly images and data from Meta's own services, so the tank isn't the right scale for it. Kimi K2, 15.5 trillion (p. 6). Don't call DeepSeek's the largest.
- "A third of it" is our comparison of sizes. A tower may include code, repeats and synthetic text.

## The rabbits: Shumailov et al., *Nature* 631, 755–759, 25 July 2024, [doi:10.1038/s41586-024-07566-y](https://doi.org/10.1038/s41586-024-07566-y)
Read as the publisher's PDF from the [Edinburgh repository](https://www.pure.ed.ac.uk/ws/portalfiles/portal/460496122/ShumailovEtalNature2024AIModelsCollapseWhen.pdf). The author correction of 21 March 2025 ([doi:10.1038/s41586-025-08905-3](https://doi.org/10.1038/s41586-025-08905-3)) was read in full by the auditor: in "Theoretical intuition", "αi = γi = 0" becomes "βi = γi = 0". It changes nothing here, and we use no theorem from the paper.

| Claim | Source |
|---|---|
| **What they replaced:** model 0 learns from the original (wikitext2), model 1 from model 0's output, and so on, "with all generated datasets equal in size"; "no original data retained for subsequent runs" | p. 756, Figure 1; p. 758 |
| Every generation starts from the same pre-trained OPT-125m, which is trained further, not from scratch | p. 757 |
| It sees 64 tokens and predicts the next 64, with a five-way beam search | p. 758 |
| Loss of "20 to 28 perplexity points" without originals | p. 758. Not spoken. It isn't a steady decline: in Figure 1b, as read off by the auditor, the perplexity on real text jumps from about 34 to about 60 at the first round and then settles near 52. With a tenth kept, it ends near 37 |
| **With 10% of the originals kept:** "preservation of the original data allows for better model fine-tuning and leads to only minor degradation of performance" | p. 758. That run also had ten epochs instead of five |
| The passage and the outputs of Gen 0 and Gen 9 | p. 758, Example 1. Gen 9: "architecture. In addition to being home to some of the world's largest populations of black @-@ tailed jackrabbits, white @-@ tailed jackrabbits, blue @-@ tailed jackrabbits, red @-@ tailed jackrabbits, yellow @-." We drop the "@" marks and shorten |
| "Tails of the original content distribution disappear" | p. 755, abstract |

"They're not all true": Gen 0 dates a church of the 18th century to the late 19th. The blue tail as an error handed on is **our reading**, hence "may be".

## Added or replaced: Gerstgrasser et al., [arXiv:2404.01413](https://arxiv.org/abs/2404.01413), v2, 29 April 2024
| Claim | Source |
|---|---|
| **What they added:** each new collection, as large as the first, is either put in place of the old one or joined to it; every model is new and starts from scratch | p. 3, section 2.1 |
| GPT-2 with 9 million parameters: 1.82 at the first model; replaced 2.39 (4th), 2.91 (10th); added 1.74 (4th); all new but as large as the added pile 2.18 (4th) | p. 21, Table 2, in nats. In bits: 2.63, 3.45, 4.20, 2.51, 3.15 |
| The same up to the fourth model for 12, 42 and 126 million parameters | p. 21, Table 2 |
| The added pile was followed for five models | p. 4, Figure 2. The surprise is measured on validation stories that no model had read, and with the added pile it stays equal or gets lower |
| "She said goodbye to her mom and said goodbye." | p. 5, Table 1, GPT-2, iteration 10, replaced |
| Limit for linear models | pp. 8–10, Theorem 2 |

- The "original" stories (TinyStories) were written by GPT-3.5 and GPT-4 (p. 3). It's in the description, and "the stories they'd started with" is worded for it.
- They count models from 1, Nature counts from 0. Their tenth model has nine rounds of copying behind it, like our shelf.

## A fixed amount of reading
- Kazdan et al., [arXiv:2410.16713](https://arxiv.org/abs/2410.16713), v4, p. 1: "slow and gradual rather than explosive degradation"; p. 6, Figure 4: it "frequently converges, albeit to a higher plateau than accumulate".
- Dohmatob et al., [arXiv:2410.04840](https://arxiv.org/abs/2410.04840), v2, p. 1: as little as 1% synthetic data can stop larger training sets from helping, in a simplified theory, with experiments. This is the main evidence against "added is harmless", so the script says that it's still argued about.

## Ten ways: Kimi Team 2025, [arXiv:2507.20534](https://arxiv.org/abs/2507.20534), p. 5, Table 1
SimpleQA accuracy: raw wiki text read ten times 23.76; one rewording read ten times 27.39; ten rewordings read once 28.94. An early version of the model. The rewordings were checked against the source for the same meaning. All three are spoken, rounded. The steps are +3.63 and +1.55, so a single new version already gives most of the gain. The paper doesn't explain it, so the explanation is marked as our reading. In the real training, a text was reworded at most twice. An earlier test of the idea: Maini et al., [arXiv:2401.16380](https://arxiv.org/abs/2401.16380), reading the web in reworded form beside the original made training about three times faster (abstract). Not used.

## Our toy: [`experiments/shelf.py`](experiments/shelf.py)
1,000 books, 200 titles, with copies falling off as one over the rank, at least one each: 175 of the first, 87 titles with one. The copier draws 1,000 books with the chances it counted.
- One copy is missed with 0.999 to the power of 1,000 = 36.8%.
- The run on screen (seed 7): 164, 141, 124, 110, 101, 88, 78, 74, 73 titles; 30 of the 87 single ones are gone after round one. Median of 400 runs after nine rounds: 74 (61 to 88).
- With every shelf kept, like compared with like, the newest shelf after nine rounds: 164, 154, 158, 155, 159, 150, 159, 155, **149** titles in the drawn run, against 73. Median of 400 runs: 149 (134 to 163). The hall as a whole has all 200 by construction, and nine of its ten shelves are copies.
- Six titles with more than one copy are lost in round one as well (87 + 113 = 200; 164 are left, so 36 are lost, 30 of them single ones).
- All-new pile as large as the kept one: 156 titles after nine rounds.

## Illustrations, labelled on screen
The versions of an article, the church and rabbit drawings, the children's pages, the attempts at making 30 from 2, 6 and 9 (other numbers than the puzzle of 5.4, so that it isn't given away), the oil drum, the last conversation. The curves in section 6 are a sketch after Kazdan et al., Figure 4, without numbers. The two piles in section 5 are our toy's shelves, used as a picture for the piles of stories.

## Dropped from the entry, with what we checked
- **"$6 million":** DeepSeek-V3, [arXiv:2412.19437](https://arxiv.org/abs/2412.19437), p. 5: 2.788 million GPU hours at an assumed $2 make $5.576 million, and "the aforementioned costs include only the official training of DeepSeek-V3, excluding the costs associated with prior research and ablation experiments on architectures, algorithms, or data". In the description only. Cottier et al. not read.
- **LLaMA and training a small model for too long:** 4.2 tells it. Sardana et al. not read.

## Changes to the curriculum entry
- **"All the useful public text ever written, around 300 trillion":** the 300 already counts good pages about three times. The useful text itself is about 100 trillion (22 to 490), so that's our tank.
- **"100 to 1,000 trillion"** is the 90% range in Epoch's summary; the paper has 65 to 1,700 at 95%.
- **"Model collapse ... when synthetic text replaces real text":** right, and the Nature paper contains its own hint, the runs with 10% kept.
- **"Mixing some in often helps":** too strong for copies of one's own output, which mostly do no harm. What helped was rewording.
- **The iceberg and LLaMA** are out, for the sake of one thread.

## For the voice
Spoken: Gerstgrasser (the voice says roughly "Gersh-grasser", kept), Epoch, Llama, DeepSeek, Kimi K2, jackrabbits. Shumailov, Villalobos and Kazdan aren't spoken.
