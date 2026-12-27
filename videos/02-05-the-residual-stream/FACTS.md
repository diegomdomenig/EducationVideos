# Facts for 2.5

Papers and posts were downloaded and read on 2026-12-26. Page numbers are those of the arXiv PDFs.

## Our own runs

**The logit lens.** `experiments/lens.py`, results in `data/lens.json`. GPT-2 small, released weights, nothing trained. The river over the last word of "The ship sank to the bottom of the" is scored with the model's own last steps (final normalisation, then the word table).

| Block | Best guess | Next |
|---|---|---|
| 1 | same 69% | latter 5% |
| 2 | same 82% | latter 3% |
| 3 | same 68% | world 8% |
| 4 | world 20% | same 12% |
| 5 | world 36% | country 8% |
| 6 | world 25% | hole 9% |
| 7 | sea 9% | hole 8% |
| 8 | hill 32% | sea 10% |
| 9 | ocean 59% | sea 21% |
| 10 | ocean 75% | sea 20% |
| 11 | ocean 80% | sea 17% |
| 12 | ocean 30% | sea 12%, Atlantic 6%, Pacific 4% |

- **Inside block 9:** after attention *sea* 23%, *hill* 19%, *lake* 19%. After the MLP *ocean* 59%, *sea* 21%. This shows which step put *ocean* on top, not where the knowledge is stored. *Ocean* had already risen a little earlier (9% after attention in block 8).
- **"Same" for five other sentences:** "She opened the door and walked into the", "She put the key in the lock and opened the", "The ferret chased the", "The cat sat on the", "The sun rises in the". Best guess *same* after block 1 in all six (63 to 70%). After block 4 the other five give *same*, *entire*, *same*, *same*, *same*.
- **The river is a sum:** word row + place row + 24 additions equals the final river, to within 4e-15.
- We tried 23 sentences and picked this one because it's tidy. The script says so. For the cup sentence, *full* is 12th after block 11 and first only after block 12 (seen in the same trial, not stored).
- Before block 1 the lens gives nonsense, so we start after block 1.

**The small layer, by hand.** Input (3, 2). Table 0.2, −0.1 / 0.1, 0.1 (invented). Replacing: 0.6 − 0.2 = 0.4 and 0.3 + 0.2 = 0.5. Adding: 3.4 and 2.5. Both sums are positive, so a bend would leave them alone.

**The cup.** `experiments/scramble.py`, results in `data/scramble.npz`. An illustration: a 64 × 64 drawing, 36 random layers, one layer's output about 8% of the size of its input, both rows with the same tables. Likeness to the drawing (correlation): "replace" −0.03 after 1 layer and −0.01 after 36; "add" 1.00 after 1, 0.98 after 5, 0.97 after 10, 0.94 after 20 and 0.89 after 36. With larger weights the added version would drown sooner. The size is our choice.

- A layer that hands back 768 numbers needs a 768 × 768 table with ones on the diagonal: 589,824 entries.
- Scrambled isn't the same as lost: later layers could in principle learn to undo it. So the script says "unrecognisable".

## He et al. 2015, *Deep Residual Learning*, [arXiv:1512.03385](https://arxiv.org/abs/1512.03385)

| Claim | Source |
|---|---|
| Four authors, Microsoft Research, December 2015 | p. 1 |
| 20 against 56 layers on CIFAR-10 (small photographs in ten classes). Training error about 1% against about 6% at the end | Figure 1, p. 1, **read off the figure**. Test error about 10% against 13% |
| Frogs, trucks and ships are among the ten classes | General knowledge of CIFAR-10, not in this paper |
| Not overfitting | p. 1: "such degradation is not caused by overfitting, and adding more layers to a suitably deep model leads to higher training error" |
| The deep one could copy the shallow one | p. 1: "the added layers are identity mapping, and the other layers are copied from the learned shallower model" |
| Training didn't find it, "or unable to do so in feasible time". Three times as many steps didn't help (ImageNet) | pp. 1–2; footnote 3, p. 5 |
| On-screen quote: "it would be easier to push the residual to zero than to fit an identity mapping" | p. 2. The sentence begins "To the extreme, if an identity mapping were optimal," and goes on "by a stack of nonlinear layers". The sentence before it says "We hypothesize" |
| With the additions, mistakes on new pictures: 20 layers 8.75%, 56 layers 6.97%, 110 layers 6.43% (best of five runs, mean 6.61%) | Table 6, p. 7. Training error is reversed too: Figure 6, p. 8 |
| The blame hadn't faded in the ordinary networks | p. 5: "We also verify that the backward propagated gradients exhibit healthy norms with BN". Said about the ImageNet networks. "Another trick" in the script is batch normalisation, which comes in 2.7 |
| On-screen quote: "The reason for such optimization difficulties will be studied in the future." | p. 5 |
| Changing a little, not nothing | p. 3: "In real cases, it is unlikely that identity mappings are optimal". Residual layers generally have smaller outputs: Figure 7, p. 8. "Often" is our wording |
| 1,202 layers: "no optimization difficulty", training error under 0.1%, 7.93% on new pictures, worse than 110 layers. The authors argue that this is overfitting | p. 8; Table 6 |
| The road skips two or three layers, with a bend after the addition | p. 3; Figure 2, p. 2 |

## Others

| Claim | Source |
|---|---|
| Highway networks: May 2015, "inspired by Long Short Term Memory", with gates | Srivastava, Greff & Schmidhuber, [arXiv:1505.00387](https://arxiv.org/abs/1505.00387), p. 1; first version 3 May 2015. He et al. call it "Concurrent with our work" and stress that their own road has no gates (p. 2), so we don't say that they started from it |
| An addition passes the blame on unchanged | He et al. 2016, [arXiv:1603.05027](https://arxiv.org/abs/1603.05027), eq. 5, p. 3. The same paper takes the bend off the road (Figure 1, p. 2) |
| LSTM: keep the memory and add to it | 1.7 and its `FACTS.md` |
| The transformer adds after each attention step and each MLP | Vaswani et al., [arXiv:1706.03762](https://arxiv.org/abs/1706.03762), p. 3: "We employ a residual connection [11] around each of the two sub-layers"; Figure 1. [11] is He et al. There, normalisation follows each addition and sits on the road |
| Deleting one layer after training: a 15-layer plain network drops to chance whichever layer goes. In a 110-layer residual network (54 side streets) hardly any deletion is noticeable, except where the picture changes size. Errors grow when many go | Veit, Wilber & Belongie 2016, [arXiv:1605.06431](https://arxiv.org/abs/1605.06431), Figure 3 and section 4.1, p. 5; Figure 5, p. 6. Cornell. Chance on ten classes is 90% mistakes. Bars **read off Figure 3**: plain about 88 to 98% for every layer; residual about 42% for the first block, 11 to 12% near blocks 11, 19 and 37, and 6 to 7% for the rest |
| The stream as a channel through which the parts communicate, by reading and adding. Hints that some parts clear space by "writing out the negative version" | Elhage et al. 2021, [A Mathematical Framework for Transformer Circuits](https://transformer-circuits.pub/2021/framework/index.html), sections "Virtual Weights and the Residual Stream as a Communication Channel" and "Subspaces and Residual Stream Bandwidth". Anthropic, 22 December 2021 (a web page without page numbers) |
| The logit lens, and why adding makes it plausible | nostalgebraist, [interpreting GPT: the logit lens](https://www.lesswrong.com/posts/AcKRB8wDpdaN6v6ru/interpreting-gpt-the-logit-lens), 31 August 2020, section "why? / is this surprising?" |
| Often brittle; fails on the GPT-Neo models | Belrose et al. 2023, [arXiv:2303.08112](https://arxiv.org/abs/2303.08112), abstract and p. 2 |

## Illustrations. Label them on screen

- The small layer and the cup in sections 2 and 3, the row of small corrections in section 3, the gold patches and "+0.2 − 0.2" in section 6, the two unreadable ladders in section 7.
- The curves of section 1 carry "redrawn from He et al. 2015, Figure 1".

## Our reading

- "Close to the authors' own guess": they conjecture that solvers struggle to approximate the identity with several nonlinear layers (p. 3). We don't settle why depth hurt.
- The river as "main road" is our picture. The deletion test was done on picture networks, not on GPT-2.

## Pronunciation

Kaiming He, Rupesh Srivastava, Klaus Greff, Schmidhuber, Elhage, nostalgebraist.
