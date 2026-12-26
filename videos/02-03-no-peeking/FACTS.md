# 2.3 · Facts

Checked at the source on 2026-12-26 unless marked. Page numbers are those of the PDF.

## Papers
| Claim | Source |
|---|---|
| The 2017 paper masks "in the half of its machine that writes" | Vaswani et al., [arXiv:1706.03762](https://arxiv.org/abs/1706.03762), section 3.2.3, p. 5: "self-attention layers in the decoder allow each position in the decoder to attend to all positions in the decoder up to and including that position" |
| Minus infinity before the softmax; "illegal connections" | Same, p. 5: "masking out (setting to −∞) all values in the input of the softmax which correspond to illegal connections" |
| The half that reads the source may look both ways (description) | Same, p. 5: "Each position in the encoder can attend to all positions in the previous layer of the encoder" |
| Mask and targets shifted by one place mean that each guess depends only on what came before | Same, section 3.1, p. 3: "ensures that the predictions for position i can depend only on the known outputs at positions less than i" |
| The formula has a division that we left out | Same, equation 1, p. 4 |
| "The trophy didn't fit in the suitcase because it was too big" / "small" | After Levesque, Davis and Morgenstern 2012, [*The Winograd Schema Challenge*](https://cdn.aaai.org/ocs/4492/4492-21843-1-PB.pdf), section 4, p. 3: "The trophy doesn't fit in the brown suitcase because it's too big." We changed the tense and dropped "brown", so the screen says "after". The answers (trophy for *big*, suitcase for *small*) are theirs |
| "A well-known test of common sense" | Same: a proposed alternative to the Turing test (abstract, p. 1); needs "thinking" beyond the words (p. 3). "Common sense" is our short form |

## GPT-2 small
| Claim | Source |
|---|---|
| "…until the cup was": *full* 11.8%, *empty* 8.5%, *filled* 4.4% | `videos/02-01-the-whole-machine/data/bars.json`. Not run again |
| "Full" costs three bricks | log2(1/0.1184) = 3.08 bits, `experiments/mask.py` |
| GPT-2 was trained with a mask | It is a stored part of the released model (`research/toys/gpt2_numpy.py`, comment "the causal mask") and applied at line 132. Radford et al. 2019, p. 4: based on the transformer and following the first GPT |
| Knowing nothing costs almost sixteen bricks | log2(50,257) = 15.62 bits; 50,257 entries: Radford et al. 2019, p. 4 |

## Worked out in `experiments/mask.py` (`data/mask.json`)
- **A tenth of a bit is 93%:** 2 to the power −0.1 = 0.933. It is what a constant 93% would cost.
- **"into" in 2.2's five words:** scores 2, −1, 2, −3, 0. Shares 45.6%, 2.3%, 45.6%, 0.3%, 6.2%. Cutting after the softmax leaves 47.9%. With the mask: 95.3%, 4.7%, 0, 0, 0. If 2.2 changes its tables, this row changes too.
- **The cheat by hand:** places on a half circle, and a query that asks for one place further on. The next word gets at least 99.89% in all twelve rows that have one; "was" looks at itself, so a machine that repeats what it looks at says "was" again. That's where the stutter in section 2 comes from. Only places are used, so these tables work on any words, random ones included. A real run might fail in another way, and might copy rare words less well.
- **A masked river can't tell whether the text goes on:** in a small network of two blocks with random weights, the last river of every shortened sentence equals the same river in the full one (difference 0.0).
- **The trophy:** in the same network, all eleven rivers up to "too" are identical for "big" and "small" with the mask, and all of them differ without it.
- **Description:** the first "cup" with the mask, scores 2, −1, 4: 11.8%, 0.6%, 87.6%.

## Follows from the design
- Random words drawn evenly from the vocabulary cost at least 15.62 bits on average, whoever guesses, unless the guesser sees them.
- Thirteen words give thirteen exercises because the text has a fourteenth word as the last answer. A thousand tokens give 999, or a thousand with one more token for the last answer. "About a thousand" covers both.
- The last river has nobody to its right, so it can't cheat, and it's the only one used for writing. So the loss without a mask can't quite reach zero.
- The mask costs the writing river nothing, but earlier rivers in a prompt lose what stands to their right. Section 6 shows it.
- One pass gives all exercises because of the mask and because a block handles all words in parallel. It still costs more than one pass over a short text.

## Illustrations. Label them on screen
- **Both loss curves** (`data/curves.json`). Invented: start 15.6; the masked one ends near 5.8, the other falls sharply at about 42% of the run and ends near 0.1. The shape is an educated guess: word frequencies first, then a sudden drop when query and key lock on to "one place further".
- **All of section 2:** the stacks on the new page and on random words, the stutter, and the drawn words, which we picked. A tenth of a bit is possible only on long texts: the last word's honest guess costs about 15.6 bits on random words, which is 1.2 bits a word over thirteen words and 0.016 over a thousand.
- In section 3, the scattered grid that snaps into the bright line, and the small curve beside it.
- In section 5, the bars, and the equal cells over "water". In section 6, the numbers over "it", the scales, the beams and the grid. In section 7, the ten shares that sharpen.
- The masked machine's full stack on random words. A real one would pay a little more than 15.6 on such text.
- The grid in sections 3 to 5 and 7 (tables set by hand) and the staircase.

## Not checked
- That real unmasked runs collapse this quickly, or at this point. Karpathy's [*A Recipe for Training Neural Networks*](https://karpathy.github.io/2019/04/25/recipe/) lists a related bug, where a model "accidentally takes the thing it's trying to predict as an input", but gives no curve. Not cited in the video.
- BERT's description: from curriculum entry 2.13, not opened.
- 2.4's opening, that a softmax gets surer of itself as arrows get longer: from curriculum entry 2.4 and Vaswani et al., p. 4, who "suspect" it. The 2.4 writer computes it.

## Changes to the curriculum entry
- **"The loss drops to nearly zero in minutes":** we give no time, because nothing was run.
- **"The model is simply reading the next word":** true for every word but the last, which has no next word. That exception explains why the machine still can't write, so the script uses it.
- **"What you'll learn" leaves out how the mask works:** added minus infinity before the softmax.
