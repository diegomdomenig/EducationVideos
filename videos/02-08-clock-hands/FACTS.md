# Facts for 2.8

Papers were downloaded and read on 2026-12-26. Page numbers are those of the PDFs.

## Invented (tag "illustration")

The headline example with its arrows, scores and values, the word at place 1,000, the sliding example of section 7, the field of clocks, the 144-word clock, the 32 dials and their hill and peak, and the two-block example. Nothing was trained.

## Our own arithmetic

`experiments/check.py`, plain NumPy, a second to run.

| In the script | Checked |
|---|---|
| Same answer for both headlines | Scores 2, 0, 2, 0, 0. Shares 41.6%, 5.6%, 41.6%, 5.6%, 5.6%. Result (0.41563, 0.41563) for both |
| "a sum doesn't care in which order you add" | Random attention layer, no mask, no places, five words, all 120 orders: every word's output stays the same to within 3 × 10⁻¹⁵, which is rounding. For "Poor", the last word, the mask makes no difference in a single layer |
| The shouting thousand | 767 cells of size one and one cell of 1,000: layer norm divides by 36.1. "Around one" is a stand-in for a river's numbers |
| Step of a third, step of a thousandth | 1 ÷ 3 words, 1 ÷ 1,000 words |
| Lamps | 7 = 0111 and 8 = 1000 share no lit lamp; 7 and 15 = 1111 share three. Four lamps reach 15, ten reach 1,023 |
| Smoothing alone isn't enough | Four waves with the lamps' own periods (2, 4, 8, 16): neighbours agree 0.63, places eight apart 2.0. Slowed to 6, 12, 24, 48: 3.32 and −1.0 (4 would be the same place). So the script says "glide, and slow them down" |
| Two and ten o'clock | Tips (0.87, 0.5) and (−0.87, 0.5): same height |
| Adding spoils the score (section 7) | Query 2 long at ten o'clock, key 2 long at twelve, place hands 1 long, one hour per place, at places 5 and 3. Total −0.96, and 6.5 after moving by seven. (On the way it first dips to −1.5.) Word × word stays 2, place × place 0.5, the mixed part runs from −3.5 to 4 |
| Ten o'clock (section 8) | "dog" at 1, "man" at 3, "Poor" 10 + 5 = 15, so 3 o'clock. 2 × 2 = 4; two hours are 60°, cosine ½, so 2. Shares 11.4%, 1.5%, 84.0%, 1.5%, 1.5%. The same after moving by seven places |
| Fourteen places back | One turn per 12 words: score 4 again. One turn per 144 words: 2.5° per word, 30° or one hour after twelve words |
| 32 clocks | 64 numbers, base 10,000: 6.28 and 47,117 words per turn. All agree at the wanted distance (1.00); one step off 0.97 on average, a hundred off 0.56, a thousand off 0.28. That's the broad hill. With longer hands on the fast clocks (weights chosen by hand) one step off gives 0.88, two 0.60, three 0.26 |
| No clocks, two blocks | Average of "is it a dog?" over the words up to itself: 1, ½, ⅓, ¼, ⅕ against 0, 0, ⅓, ¼, ⅕ |
| Bricks | Bits are log₂ of perplexity: 13.10 → 3.711, 13.05 → 3.706, difference 0.0055. In all four model sizes the gap is under 0.01. 147.18 → 7.20, 4.06 → 2.02 |

## GPT-2's spiral (section 6)

`experiments/places.py`, stored in `data/places.json`. Real numbers from GPT-2 small, tensor `wpe.weight`, 1,024 × 768, centred, along the three directions of widest spread.

- They hold 33%, 32% and 25% of the spread, 90% together.
- The path goes round the third direction 3.2 times from place 1 to place 1,023, and 2.2 times from place 65 on. The first places form a tighter turn that bends away from the rest.
- The last row (place 1,024) is nearly zero (length 0.12, the others about 3.3 to 10), so it was hardly trained. Leave it out of the drawing.
- The picture of the table shows the same numbers in 56 bands of 18 places and 128 columns, each column scaled (`data/table.json`, same script).
- Described before us by AdamYedidia on LessWrong, [*GPT-2's positional embedding matrix is a helix*](https://www.lesswrong.com/posts/qvWP3aBDBaqXvPNhS/gpt-2-s-positional-embedding-matrix-is-a-helix) (2023). We checked the title and author there and computed our own numbers.

## Papers

| Claim | Source |
|---|---|
| Place is added at the bottom: "we add "positional encodings" to the input embeddings at the bottoms of the encoder and decoder stacks" | Vaswani et al. 2017, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762), p. 6 |
| Sine and cosine pairs. "The wavelengths form a geometric progression from 2π to 10000 · 2π." The slowest pair for 512 numbers takes 60,611 words by their formula, hence "some sixty thousand" | same, p. 6 |
| Learned and designed places "produced nearly identical results". BLEU 25.7 against 25.8 | same, p. 6, and Table 3 row (E), p. 9 |
| GPT-2 reads at most 1,024 tokens: "We also increase the context size from 512 to 1024 tokens" | Radford et al. 2019, [PDF](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf), p. 4 |
| GPT-3 also uses a learned table | Haviv et al. 2022, p. 2 |
| Jianlin Su, Yu Lu, Shengfeng Pan, Ahmed Murtadha, Bo Wen, Yunfeng Liu, Zhuiyi Technology, Shenzhen | Su et al. 2021, [arXiv:2104.09864](https://arxiv.org/abs/2104.09864), p. 1. First version April 2021; we read version 5 |
| What they wanted: a function "which takes only the word embeddings xm, xn, and their relative position m − n as input variables" | same, p. 4, eq. 11 |
| The turn in the plane, and one speed per pair, 10,000^(−2(i−1)/d) | same, p. 4, eq. 13, and p. 5, eq. 15 |
| Only query and key are turned | same, p. 5, eq. 16; the values in eq. 2 stay as they are |
| "One can prove that this setting provides a long-term decay property". Not used: Chen et al. (p. 4) say the bound is loose | same, p. 5 |
| LLaMA, GPT-NeoX and PaLM use RoPE | Peng et al. 2023, [arXiv:2309.00071](https://arxiv.org/abs/2309.00071), p. 2 |
| LLaMA read up to 2,048 tokens. Used beyond that as it is, "the perplexity may shoot up to very high numbers" | Chen et al. 2023, [arXiv:2306.15595](https://arxiv.org/abs/2306.15595), pp. 1 and 3 |
| Slowing the clocks: 2,048 to 32,768 tokens with "fine-tuning for 1000 steps" | same, p. 2 |
| Not in the narration, only in the description: the blogger is kaiokendev, "a concurrent blogpost", 2,000 to 8,000 tokens | same, p. 3 |
| Leave the fast hands alone: "if the wavelength λ is much smaller than the context size L, we do not interpolate", as they are "crucial for the network to distinguish the relative order of nearby tokens" | Peng et al. 2023, p. 5 |
| Models without places, up to 1.3 billion weights: perplexity 13.10 against 13.05 with a learned table. Told the distances (ALiBi): 12.51. This is the Pile. On WikiText-103 the gap is wider, 20.97 against 20.42, about 0.04 bricks, so the voice says "on a large, mixed collection of text" and "almost as well" | Haviv et al. 2022, [arXiv:2203.16634](https://arxiv.org/abs/2203.16634), p. 3, Tables 1 and 2 |
| Without a mask: 147.18 against 4.06, a different kind of model that reads 128 tokens | same, p. 5, Table 4 |
| Their explanation is a conjecture: "We conjecture that causal attention enables the model to infer the number of predecessors that each token can attend to" | same, p. 1 |
| One layer with a start token can already work out absolute places in theory. It doesn't change our example, where the last word sees the same words in both orders | Kazemnejad et al. 2023, [arXiv:2305.19466](https://arxiv.org/abs/2305.19466), Theorem 1, pp. 6 and 19 |
| SmolLM3 (July 2025): "selectively removing rotary position embeddings from every 4th layer. This approach improves long context performance without affecting short context capabilities" | [Maker's blog](https://huggingface.co/blog/smollm3), section on the architecture |

The walk from counting to binary to waves to turning follows [*You could have designed state of the art positional encoding*](https://huggingface.co/blog/designing-positional-encoding), which the curriculum names. It's credited in the description.

## Not checked

- That several large recent models leave the clocks out of some layers. It's in our research notes, so the voice says "some recent models", gives one example, and the screen names it: SmolLM3.
- We say "word" where the models use tokens.
- Haviv's pronunciation: say "ha-VEEV". RoPE is said like "rope", Su like "soo".

## Corrections to the curriculum entry

- "Each word's output is exactly the same as before": true, and the video shows it with one word, "poor", which has all the others to its left. In "dog bites man" itself, the mask already lets "bites" see different words in the two orders.
- Order without a place signal is lost in a **single** layer, for a word that reads several others. "True without the mask, but false once causal layers are stacked" is right.
- "Numbers get too large" isn't the only fault of counting: dividing by the length fixes that and brings a new one.
