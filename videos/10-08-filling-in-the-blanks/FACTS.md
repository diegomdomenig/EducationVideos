# 10.8 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the arXiv PDF. Our own sums are in [`experiments/clash.py`](experiments/clash.py), with the results in [`data/clash.json`](data/clash.json). **We ran no model and timed nothing.**

## DiffusionGemma Team, Google DeepMind 2026
*DiffusionGemma Technical Report*, [arXiv:2608.00146](https://arxiv.org/abs/2608.00146) (31 July 2026). **The makers measured everything here themselves.** The original is Gemma 4 26B A4B.

| Claim | Source |
|---|---|
| Released June 2026 | [Google's post](https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation/), 10 June 2026. It says "up to 4x" and that quality is lower than Gemma 4's |
| A retrained copy of a left-to-right model | Abstract and p. 3. Fewer than 10% of the original's training tokens |
| 256 tokens at a time, starting from random tokens | P. 5 (uniform over the vocabulary) and Section 3.1, p. 8. **It doesn't hide words** |
| About 12 rounds | Table 2, p. 3, and p. 11: at most 48, about 12 on average, stops when it's sure |
| About 20 tokens a step | Table 3, p. 21: 19.74, averaged over 7 benchmarks. Counts one extra trip per block for writing its notes (Equation 10) |
| The 1,456 is worked out, not timed as a whole | Equation 12: a timed step (13.56 ms) and 19.74 tokens a step, the average of seven tests |
| 1,456 against 204 tokens a second, 7.1 times; 303 with guessing ahead, 4.8 times | P. 18. One H100, FP8, one text at a time, 4,096 tokens in and 1,024 out, reading not included. Table 3 gives 1,479 as the average over tasks |
| A step takes nearly three times as long | P. 18: 13.56 ms a step. The original: 1,000 / 204 = 4.9 ms. Ratio 2.77. The paper's 3.2 compares only the time on the chip (p. 16) |
| Contest: 88, 69, and 84 left to right with the copy's weights | Table 3, p. 21, AIME 2026, thinking on: 88.3, 69.1, 84.2. Average length over 7 tests 4,001 tokens in blocks, 5,184 left to right |
| Behind on all twenty tests | Table 3, columns with thinking, all 20 rows compared by us. Smallest gap 0.4 (GSM8K), largest on 0–100 tests 19.5 (MMMU Pro, where the makers report a fault) and 19.2 (AIME) |
| "Most of that gap", "over all the tests about half" | AIME: 15.1 of 19.2 points. Our sum over the 19 tests scored 0–100: the copy loses 8.84 points on average, 4.59 come back, 52%. (Codeforces is a rating: 1,429 / 1,569 / 1,718, also about half.) All the numbers are in `scenes/s07_price.py` |
| Other causes of the gap | Section 10, p. 26 |
| Words filled in the same step can't see each other | P. 7: a token "cannot see the simultaneous sampling choices made at other positions" and this "can occasionally introduce local inconsistencies" |
| Surest first | Section 3.3, p. 10: accepted "from lowest to highest entropy" up to a limit; the rest are made random again |
| Finished blocks keep their notes | Section 3.1, p. 8 |
| 4.11 times alone, 1.35 with sixteen, level at about 32 | Figure 12, p. 18: all users' tokens together, against the original with guessing. For each user at sixteen: 1.22. Assumes 16 tokens a step (the 4.8 above assumes 19.74). The line ends at 16 and "around 32" is only in the text, so our last bar is dashed. "without targeted optimization for batch sizes larger than 1" |
| 25 billion weights, under 4 billion for one word | Table 1, p. 3: 25.2B in total, 3.85B active |
| Words in one block want different weights | P. 17: about 84 different experts per layer for a block, 8 for one word |

## Nie et al. 2025 (Renmin University, Ant Group)
*Large Language Diffusion Models*, [arXiv:2502.09992](https://arxiv.org/abs/2502.09992), version 3. Own model, own tests.

| Claim | Source |
|---|---|
| Random share hidden, from none to all; BERT's is fixed | Section 2.1, p. 3. BERT's one in seven: 2.13 (15%) |
| 70 surest first, 21 in random order | Table 9, p. 25: GSM8K, base model, 256 blanks and steps: 70.0 and 21.3. Both runs fill **one blank a step**, so it's the order alone that differs. The authors' guess (B.4): surest first makes texts less varied but more often right. The film presents it as separate from our clash |
| Chart: 70, 66, 52, 22 at 1, 2, 4, 8 words a step | Figure 5, p. 26, GSM8K. **Only 70.0 is printed; the rest is read off by eye.** Speeds about 9, 18, 36 and 72 tokens a second, Llama 3 with its notes about 23. One A100, one text at a time, prompt of 894 tokens on average |
| "1.5 times" at a comparable score | Section B.7, p. 27. That's the point at 4 words a step. The authors stress that they don't claim a faster model |
| No notes kept | P. 4: "incompatible with KV caching" |
| Compared with Llama 3 8B | Table 1, p. 7: MMLU 65.9 / 65.4, GSM8K 70.3 / 48.7, HellaSwag 70.5 / 79.1. Table 2: GSM8K 69.4 / 78.3, HumanEval 49.4 / 59.8. Read 2.3T tokens against 15T |
| The poems | Table 4, p. 9: GPT-4o 82.7 forwards, 34.3 backwards; LLaDA 51.8 and 45.6. 496 pairs of lines |

## Peng et al. 2025 (Renmin, Tsinghua and others)
*How Efficient Are Diffusion Language Models?*, [arXiv:2510.18480](https://arxiv.org/abs/2510.18480), version 3. Not the makers of LLaDA, but the same school at Renmin. One A800, own code.

- Section 5.1: at one token a step, Llama 3.1 8B is faster than a block model, and that is faster than LLaDA, at every length and number of texts tested.
- Section 5.3: with several tokens a step, the block model is fastest for one text, and falls behind above 2 texts (long prompt) or 4 (short). Section 3 criticises speed claims made with one text only.

## Other papers
| Claim | Source |
|---|---|
| Training is a mixture of BERT's games with different shares | Sahoo et al. 2024, [arXiv:2406.07524](https://arxiv.org/abs/2406.07524), p. 1. Same size (110M), same text: perplexity 27.04 at most against 22.32, or 23.00 against 20.86 after ten times the text (Table 1). Not in the film |
| Blocks: left to right between, all at once within, notes kept | Arriola et al. 2025, [arXiv:2503.09573](https://arxiv.org/abs/2503.09573), abstract and Figure 1. Smaller blocks, better perplexity: 30.60, 29.83, 28.23 with 16, 8, 4, left to right 22.83 (Table 3). Not in the film |
| "A is B", not "B is A" | Berglund et al. 2023, [arXiv:2309.12288](https://arxiv.org/abs/2309.12288), abstract. Doesn't hold when the fact stands in the prompt. Description only |

## On the market, late December 2026 (none of it is in the film; Mercury 3 is in the description)
| Claim | Kind | Source |
|---|---|---|
| Mercury 3 (19 October 2026): 1,068 tokens a second | said by the maker | [Inception](https://www.inceptionlabs.ai/blog/introducing-mercury-3), "NVIDIA GPUs", no details |
| 850–900; gpt-oss-120b on Cerebras 2,400–2,500 | measured from outside | [B. Li](https://hackernoon.com/the-ai-model-that-promised-to-crush-gpt-6-has-a-surprising-weakness), 23 October 2026, a blog, over 48,000 calls. No statement on interests found. The method for the second number isn't spelled out |
| 160–254 through OpenRouter on 20 October 2026 | second-hand | Reported by [eesel](https://www.eesel.ai/blog/inception-mercury-3). We couldn't open the original page |
| Mercury 2: maker about 1,000; Google's team 600; Artificial Analysis 987 in July | mixed | DiffusionGemma report, pp. 45–46 (a competitor). Artificial Analysis showed 350 on 27 December. Not in the film |
| DiffusionGemma: 1,008 on one H100, about 5 times the original | vLLM with Google, so not independent | [vLLM](https://vllm.ai/blog/2026-06-10-diffusion-gemma), 10 June 2026 |
| Zyphra ZAYA1.5-8B-Diffusion (10 December 2026): up to 2.1 times | said by the maker, second-hand | Search summaries of news reports, and [vLLM's recipe page](https://recipes.vllm.ai/Zyphra/ZAYA1.5-8B-Diffusion), which says 2.2 and that the distribution is unchanged |

## Our sums
| On screen | Sum |
|---|---|
| Bars | 100 invented stories: 35 cup–full, 20 cup–overflowing, 45 bottle–empty. Cup 55, bottle 45; empty 45, full 35, overflowing 20. Water 96 and wine 4 are independent of the rest |
| Every second sentence broken | 0.55 × 0.45 + 0.45 × 0.55 = 49.5% |
| 64 and 36 | 35 / 55 and 20 / 55 |
| 4.8, 16 and 4.1 ms | 10.1: 4.78 ms for the weights, 0.0162 ms of arithmetic a word. × 1,000 = 16.2, × 256 = 4.15. Looking back at older notes left out |
| More than three to one, four words a step | 16.2 / 4.78 = 3.4 |
| Seven | 19.74 / 2.77 = 7.1 |
| The slow race | × 100: 2.04 words a second; a step 1.36 s; a block (12 steps and one for its notes) 17.6 s, in which the other side has written 36 words. The film shows it × 40: 5.1 words a second, a step 0.54 s, a block about 7 s with its last trip. The second race in section 5 runs × 50 |

## Invented or simulated
The stories and their bars; which tile settles in which round; the flickering words; the picture of the cup and its grain; which weights are awake.

## Our reading, not a finding
That the clash explains part of LLaDA's falling curve and of the copy's gap. Nobody we found has separated it from the other causes.

## Corrections to the curriculum entry
- "Most versions simply hide them" holds for LLaDA and the papers named there, but the best-documented large model of 2026 swaps words for random ones.
- "A loss of quality against left-to-right models of similar size": LLaDA against Llama 3 is mixed and not a clean comparison. Google's pair shows the loss much better.
- "Attacks the bottleneck head-on" is only true with several words a step, kept notes and few people on the chip.
