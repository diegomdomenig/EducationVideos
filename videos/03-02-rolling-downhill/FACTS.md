# 3.2 · Facts

Papers were read as arXiv PDFs on 2026-12-26. Page numbers are those of the PDF. Nothing was trained, and no dataset was downloaded.

## Papers and pages

| Claim | Source |
|---|---|
| A small GPT-2 trained with both methods, on Wikipedia text, 15,000 steps | Kunstner, Yadav, Milligan, Schmidt & Bietti, *Heavy-Tailed Class Imbalance and Why Adam Outperforms Gradient Descent on Language Models*, [arXiv:2402.19449](https://arxiv.org/abs/2402.19449), p. 2, Figure 1: "Training GPT2-Small on WikiText-103". Batches of 512 sequences of 1,024 tokens (Appendix A.4, p. 14). "Half a million words" is 512 × 1,024 = 524,288 tokens |
| "Vancouver" | Same, p. 1: four of the five authors are at the University of British Columbia, one at the Flatiron Institute in New York |
| The slow one ends where Adam was before a tenth of the run was over | Same, Figure 1b–d, measured from the vector lines in the PDF. Plain descent ends near 5.4 (the average of its ten groups). Adam passes 5.4 at about step 1,344 ("fewer than fifteen hundred", "1,350" on screen) and ends near 3.4 |
| The slow model had momentum | Same, Figure 1, legend: "SGD (with momentum)" |
| Ten parts of about 10% of the text each, sorted by how common the word is | Same, p. 2, Figure 1a and caption |
| The rarest tenth is no better after 15,000 steps than before training | Same, Figure 1c, measured: it starts near 11.0, rises to about 12.4, and ends near 11.7. The authors: "SGD makes little to no progress on low-frequency classes while Adam makes progress on all groups." |
| With Adam all ten come down | Same, Figure 1d: the ten groups end between about 1.3 and 5.7. The rare ones still end highest |
| Why a common word's row gets more blame | Same, §3.2, p. 6, Proposition 2: during training, the gradient for a class is proportional to how often it occurs. Shown for a linear model, under an assumption |
| The two-weight ravine: a shared step can't exceed the limit set by the loudest direction | Same idea, §3.1, p. 5: "This slow convergence on functions with low weights cannot be fixed by increasing the step-size, as increasing it beyond 1/π₁ would cause instabilities" |
| The authors don't claim it's the only reason | Same, p. 2: "We do not claim that class imbalance is the only reason Adam outperforms SGD" |
| Noise as the suspect | Zhang, Karimireddy et al., *Why are Adaptive Methods Good for Attention Models?*, [arXiv:1912.03194](https://arxiv.org/abs/1912.03194), abstract: heavy-tailed noise "is one cause of SGD's poor performance" |
| Reading the whole training text before each step doesn't close the gap | Kunstner, Chen, Lavington & Schmidt, [arXiv:2304.13960](https://arxiv.org/abs/2304.13960), p. 3, Figure 2: "The gap does not disappear when training in full batch", and p. 4, 3.b: "It even increases on some problems, especially on the language tasks." At most 0.5% of the data was left out so that the batches divide evenly. On the two smaller text collections they also tested with dropout switched off, the other source of randomness (Appendix B.4). The curves on screen are from that run, Figure 11, p. 18, Penn Treebank, traced from the drawing |
| "The same group" | Kunstner and Schmidt are authors of both papers |
| Adam: two running averages for each weight, the first divided by the root of the second | Kingma & Ba, [arXiv:1412.6980](https://arxiv.org/abs/1412.6980), p. 2, Algorithm 1. First posted in December 2014, published at ICLR 2015. Defaults 0.9, 0.999 and 0.001 |
| Steps don't depend on how loud the blame is | Same, p. 3: "The effective stepsize ∆t is also invariant to the scale of the gradients" |
| Steps shrink when the direction is uncertain | Same, p. 3, on the "signal-to-noise ratio" |
| It builds on AdaGrad and RMSProp | Same, p. 1 and §5 |
| The proof was wrong | Reddi, Kale & Kumar, *On the Convergence of Adam and Beyond*, ICLR 2018, [arXiv:1904.09237](https://arxiv.org/abs/1904.09237), p. 2: "we point out a problem with the proof of convergence of the ADAM algorithm given by Kingma & Ba (2015)". All three at Google New York |
| One weight, and Adam goes to the worst point | Same, §3, pp. 3–4: "simple one-dimensional convex settings", and Adam converges "to a point that is worst amongst all points in the set [−1, 1]" |
| DNA: four letters, all fairly common, Adam still ahead | Zhang, Islamov et al., *Beyond a Single Explanation of the Adam–SGD Gap*, [arXiv:2606.14259](https://arxiv.org/abs/2606.14259), §4.2, p. 6, Figure 3. The vocabulary has a fifth sign, N, for places that weren't read. Plain descent ended with about 11% more loss. A and T each make up 28–30% of human DNA, C and G about 20% (general knowledge) |
| Weight decay and a pull in the blame are the same for plain descent, not for Adam | Loshchilov & Hutter, [arXiv:1711.05101](https://arxiv.org/abs/1711.05101), p. 2, Proposition 1 (with the strengths matched through the step size), and p. 3, Proposition 2 |
| Loud weights are held back less | Same, p. 2: "weights that tend to have large gradients in f do not get regularized as much as they would with decoupled weight decay" |
| Adam usually got the second version | Same, p. 1: "common deep learning libraries only implement L2 regularization, not the original weight decay" |
| The repair moves one term | Same, p. 3, Algorithm 2, lines 6 and 12. Posted in November 2017, published at ICLR 2019, University of Freiburg |
| With small batches, plain descent keeps up or wins | [arXiv:2606.14259](https://arxiv.org/abs/2606.14259), p. 8, §4.4, and Figure 1, p. 2: the relative gap in final training loss. The points in `data/curves.json` are read off by eye. On text with 16 passages per step plain descent is about 2.3% ahead, with 1,024 Adam is about 8.5% ahead |

## Our own arithmetic

By [`experiments/two_weights.py`](experiments/two_weights.py), for the landscape ½(x² + y²/1000), from (1, 1).

- Step size 1: the loud weight arrives in one step. The quiet one is halfway after 693. With momentum 0.9 it's 73.
- Step size 2.2: the loud weight goes to −1.2, 1.44, −1.73, 2.07, and so on. The limit is 2.
- Momentum: 1 + 0.9 + 0.81 + … = 10.
- Adam with step size 0.1 and the usual defaults: both weights take the same path. After ten steps they're 0.08 from the bottom, then overshoot to about −0.27 and swing back.
- The pull: 0.01 / 10 = 0.001 and 0.01 / 0.1 = 0.1, a factor of 100. In the full Adam update, with blame that keeps changing sides, the measured factor is about 90.
- Zipf's rule over 50,257 words: the most common one is 8.8% of the text, and all but the first hundred make up 54.5%. "About half" is by this rule, not a count of real text.

## Illustrations. Label them on screen

- Every landscape, both balls and their trails in sections 1, 2 and 9, and the shaking ground.
- The lamps. The paper gives ten groups, not single words, so all lamps of one tank share their group's curve. How many words fill each tenth is by Zipf's rule over 50,257 words: 2, 3, 12, 37, 114, 357, 1,118, 3,495, 10,932 and 34,187.
- "the" 20,000 times and "ferret" once in half a million words is an example, not a count. "Ferret" and "the" as single lamps, and the blame arrows on the rows, are invented.
- The bars of Zipf's law are the idealised rule. The strip of DNA letters.
- The slope between "best" and "worst". In the paper the slope isn't fixed: it switches between one strong push the right way and two weak ones the wrong way. The picture shows them. The size of Adam's steps there is chosen for the picture.

## Not checked, or assumed

- **Why plain descent struggles** is an open question, and the script says so aloud, in section 8. The study of 2026 also found that with a modernised image model, uneven classes alone hardly produce a gap (about 3%, Figure 5b).
- "Loud" and "quiet" rows are a simplification. In many models the word table is used at both ends, and a row also gets blame when its word was wrongly expected.
- That AdamW is the version "you'll usually meet today" is general knowledge, not from a survey. "People kept using it" likewise.
- That the slow method follows "the steepest way down" ignores momentum.
- The square in section 9 is exact for sign descent, a simplified Adam without averages. Both Kunstner papers use it as a stand-in for Adam.
- Zipf's own work and the history of momentum were not looked up.
- The figures measured from the 2024 chart are read off the drawing, not from a table.

## For the voice and the picture

- Listen to "Kingma", "Jimmy Ba", "Loshchilov", "Hutter", "Zipf", "Adam W" and "GPT-2".
- The papers' charts use natural units, not bits. Label the axis "surprise (training loss)". Colours: not the paper's.

## Changes to the curriculum entry

- **"Plain gradient descent"** in the opening had momentum in both papers. The script uses this as a turn in section 4.
- **"Somebody removed the noise"** is the study of 2023 on small models. The curves split by word frequency are from 2024. They are two experiments, not one.
- **"Tiny, infrequent gradients"**: it's the smallness that matters. The effect is there even when every step reads all the text, so it isn't that rare words are missed by chance.
- **"Barely learn"** is an understatement for the rarest tenth, which ends no better than it started.
- **Added:** the DNA result of 2026, which shows that rare words can't be the only cause, and that Adam's lead depends on the batch size.
- **The idea of distance** comes at the end, as a step towards 3.3.
