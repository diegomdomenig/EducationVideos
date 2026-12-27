# 2.12 · Facts

Papers and reviews were downloaded and read on 2026-12-26. Page numbers are those of the PDFs. The figures we plot are in [`data/papers.json`](data/papers.json). Nothing was trained or measured by us.

## The paper: Vaswani et al. 2017, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762), v7
| Claim | Source |
|---|---|
| The famous picture | p. 3, Figure 1 |
| The skip lines are taken from He et al., the normaliser from Ba et al. | p. 3, section 3.1: "a residual connection [11] around each of the two sub-layers, followed by layer normalization [1]" |
| Attention had been used before, usually with a recurrent network | p. 2: "an integral part of compelling sequence modeling and transduction models"; "In all but a few cases [27], however, such attention mechanisms are used in conjunction with a recurrent network" |
| A text looking at itself had been tried before | p. 2: "Self-attention has been used successfully in a variety of tasks" |
| Others had removed the wires with convolutions | p. 2: "The goal of reducing sequential computation also forms the foundation of the Extended Neural GPU [16], ByteNet [18] and ConvS2S [9]" |
| What it claims to be first at | p. 2: "To the best of our knowledge, however, the Transformer is the first transduction model relying entirely on self-attention to compute representations of its input and output without using sequence-aligned RNNs or convolution" |
| The division, the heads and the clocks are the authors' own | p. 1, footnote: "Noam proposed scaled dot-product attention, multi-head attention and the parameter-free position representation" |
| Wires make you wait | p. 2: "This inherently sequential nature precludes parallelization within training examples" |
| The machine still **writes** one word at a time | p. 2, section 3: "At each step the model is auto-regressive". So section 8 says "while it learns" |
| Three kinds of attention; cross-attention takes queries from the decoder, keys and values from the encoder's output | p. 5, section 3.2.3 |
| Reading tower without a mask, writing tower with one | p. 3, section 3.1, and p. 5 |
| "Attention is all you need" doesn't mean that nothing else is in there: an MLP in every layer | p. 5, section 3.3. The abstract's words are "based solely on attention mechanisms, dispensing with recurrence and convolutions entirely" (p. 1) |
| Scores and training costs, English to German | p. 8, Table 2. Costs: "We estimate the number of floating point operations" |
| Its own summary | p. 1, abstract: "superior in quality while being more parallelizable and requiring significantly less time to train" |
| Whose idea it was | p. 1, footnote: "Jakob proposed replacing RNNs with self-attention and started the effort to evaluate this idea" |
| Twelve hours, 3.5 days, one machine with eight GPUs | p. 7, section 5.2 |
| All single changes and their scores | p. 9, Table 3. Development set, no checkpoint averaging (pp. 8–9) |
| No error bars, no number of runs | nothing in section 6.2 or Table 3 |
| Nearly all about translation, no chatbots | Read through. One other experiment, on parsing English sentences (p. 9, section 6.3). A text search finds no "chatbot", "chat" or "assistant" |

**Sums**
- Small model against the better team: 7.7 × 10¹⁹ / 3.3 × 10¹⁸ = 23.3. Big minus small: 28.4 − 27.3 = 1.1.
- Changes against 25.8: two blocks −2.1, no dropout −1.2, one head −0.9, learned places −0.1, 4,096 neurons +0.4. Next best: width 1,024, +0.2. There are 18 single-row changes in the table; five are shown. Rows (A) and the width rows change the sizes of the heads as well.
- "The best single change is to the MLP": true for the scores in the table. It has 90 million parameters against 65, but width 1,024 has 168 million and 26.0. By the paper's other measure, perplexity, width 1,024 does better (4.66 against 4.75). By our own argument about luck, 0.2 between the two may mean nothing. The big model (26.4) changes several things at once.

**Oddities, not in the video:** the French score is 41.8 in the abstract and Table 2, but 41.0 in the text on p. 8. In v1, Table 3 gave the base model 1,024 neurons instead of 2,048.

## The reviews: [NIPS 2017, paper 3058](https://papers.nips.cc/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Reviews.html)
- Reviewer 1: "I feel this work is a clear accept." and "While none of the underlying techniques here are strikingly novel in themselves, the combination of them and the details necessary for getting it to work as well as LSTMs is a major achievement."
- The bar covers "as well as LSTMs". The narration says openly that something is covered. The same review also says that the system "achieves state-of-the-art results on translation" and that removing the "serial training bottleneck" means "the whole system can be trained much more efficiently" (in full: "Since this removes a serial training bottleneck, the whole system can be trained much more efficiently."). So the referee did see it as better, too, and the script says so. That the two lines together are the achievement is **our reading**: the script says "I think", the picture "as I read it".
- Reviewer 2: "It would have been nice to see significance tests for the various configurations in Table 3."

## Putting the wires back: Chen et al. 2018, [arXiv:1804.09849](https://arxiv.org/abs/1804.09849), v2
| Claim | Source |
|---|---|
| Google; Llion Jones and Niki Parmar are on both papers | p. 1 of each |
| The bag of tricks: "it obscures the central scientific question of how much of the observed gains come from the new architecture and how much can be attributed to the associated training and inference techniques" | pp. 1–2 |
| Heads, layer normalisation, label smoothing, a slow start for the step size | pp. 4–5, section 4.1; p. 7, section 5 |
| Scores 24.67, 27.94 ± 0.18, 28.49 ± 0.05 | p. 6, Table 2. The spread is over a window of one training run, not over several runs |
| 28.1 against 31.2 billion operations, 30 against 50 examples a second per GPU | p. 6, Table 3. Operations: forward pass, both sentences 50 tokens long |
| 32 GPUs against 16, 40 against 48 hours | p. 5, section 4.2, and p. 6, Table 2 |
| Why their transformer scores are lower than in 2017 | p. 6, footnote 8 |

- Processor time: 32 × 40 = 1,280 hours against 16 × 48 = 768, so 1.67 times, "about two thirds more".
- More changed than the tricks named in the video: the encoder was rebuilt too, and training in step mattered (Table 4, section 6). Hence "a whole bag of tricks, such as".
- "The gap is the price of the wires" is **our reading**. The paper doesn't explain the speeds in those words, and the batching differed. The 2017 paper gives the same cause for the waiting. The script says "As I read it".
- The wired network also differs from the older Google system in its layers, and the tricks were adapted (its attention uses the older scoring network, with several heads). In the description.
- On French the result was the same, but closer: 41.00 against 40.73 (Table 1). Mixed designs did best (p. 7).

## The red pen: Touvron et al. 2023, *LLaMA*, [arXiv:2302.13971](https://arxiv.org/abs/2302.13971)
- Section 2.2 lists "the main difference with the original architecture": normalisation before each step instead of after it, with RMSNorm; SwiGLU in place of ReLU; rotary embeddings in place of absolute ones.
- That it has only the writing tower isn't on that list. It follows from its being a causal language model (section 2.4 speaks of "causal multi-head attention").
- "Most of today's language models still do without wires": general knowledge, no survey cited. Hybrids are the subject of Part 10.

- Tokens: "65B were trained on 1.4T tokens. The smaller models were trained on 1.0T tokens" (section 2). The script's "more than a trillion" holds for the large models, the screen says "1,000,000,000,000+".

## Others
- Bahdanau et al. 2014, He et al. 2015, Ba et al. 2016: sourced in the `FACTS.md` of 1.8, 2.5 and 2.7. Small networks applied alone are older by decades (1.2).
- Narang et al. 2021, [arXiv:2102.11972](https://arxiv.org/abs/2102.11972), p. 1: "most modifications do not meaningfully improve performance". Description only.
- Dong et al. 2021, [arXiv:2103.03404](https://arxiv.org/abs/2103.03404), p. 1: without skip connections and MLPs, the output "converges doubly exponentially to a rank-1 matrix". Description only.

## Illustrations. Label them on screen
- The German sentence and its beams. "Sie hat Wasser in die Tasse gegossen" is our translation, and the machine isn't being run.
- The walking pulse, the two pages of sentences and the lamps on the two processors. The numbers 30 and 50 are real.
- The family tree behind the title page, and the bars, lamps and dial under the authors' summary.
- The haze round the dots in section 5: there's no measured spread to draw.

## Not checked
- "Nearly every language model you've heard of descends from it": general knowledge.
- Whether the covered words refer to quality or only to getting it to train.
- How strong the reading half (BERT) looked in 2019: that's for 2.13.

## For the voice
"Bahdanau" as in 1.8. "Gegossen", and "Sie hat Wasser in die Tasse", are German. "LLaMA" like the animal. "LSTMs" letter by letter.

## Changes to the curriculum entry
- **"That referee was right on both counts":** the parts weren't all old. The division, the heads and the clocks came with this paper. The script gives the authors that credit.
- **The ablation table as "which ingredient did the work?":** it can't say. It varies sizes and settings, and never removes the river, the normaliser, the MLP or the missing recurrence. Chen et al. 2018 ran that comparison, and it's now section 6. It isn't in the entry's sources.
- **"Remove the recurrence":** not the first to do so. ByteNet and ConvS2S used convolutions, and the script says so.
- **"It claims neither":** right about inventing attention. It names language modelling only as background.
