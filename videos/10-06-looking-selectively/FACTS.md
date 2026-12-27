# 10.6 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the PDF. Our own sums are in [`experiments/sums.py`](experiments/sums.py), with the results in [`data/sums.json`](data/sums.json). **We trained nothing and ran no model for this video.**

## The window that breaks
Xiao et al., *Efficient Streaming Language Models with Attention Sinks*, [arXiv:2309.17453](https://arxiv.org/abs/2309.17453), ICLR 2024.

| Claim | Source |
|---|---|
| 5,158 with the last 1,024 notes; 5.40 with 4 + 1,020; 5.60 with four line breaks + 1,020 | Table 1, p. 5 (5158.07). The measure is perplexity (lower is better), so the surprise at the right word, Llama-2-13B, first book of the PG19 test set, 65K tokens |
| "When all goes well", about five | Figure 1, p. 2: 5.43 when the window is read from scratch for every word. Also the "Predict it" answer |
| It breaks when the first notes leave | P. 4: "perplexity spikes when the text length surpasses the cache size"; Figure 3 (Llama-2-7B, Pythia-12B, Falcon-7B, MPT-7B). P. 2: "even just evicting the KV of the first token" |
| Not every model falls so far | Table 2, p. 5, 400K tokens: Falcon-7B 17.90 → 12.12, MPT-7B 460.29 → 14.99, Pythia-12B 21.62 → 12.09, Llama-2-7B 3359.95 → 9.59. One word is enough for three of them |
| MIT, Meta and elsewhere | Title page: MIT, Meta AI, Carnegie Mellon, NVIDIA |
| Four thousand words, the last word often gives the first more than half | Appendix F, p. 18, Figure 12: 256 texts of 4,096 tokens, attention of the 4,096th token to the first, "often exceeding half of the total attention, except for the two bottom layers". Model: Llama-2-7B |
| Not the content but the position | P. 4: "the absolute position of the starting tokens, rather than their semantic value" |
| Why: softmax must add up to one, and the first word is visible to all | P. 2 and p. 5. This is the authors' explanation |
| The score drops to zero outside the window | Appendix C, Table 7: with 4 + 2,044 notes 85.80, 80.35, 79.15, 75.30 percent at distances of 460 to 1,840 tokens, 0.00 at 2,300. Llama-2-7B-32K-Instruct |
| It doesn't extend the memory | Limitations: "does not extend the models' context window or enhance their long-term memory capabilities" |

**The needle** (perplexity) reads as "as unsure as somebody choosing among N equally likely words" (taught in 1.1, "hesitating between"). It's an average over the book, on a logarithmic scale.

## The bright edge
| Claim | Source or sum |
|---|---|
| GPT-2's 144 grids | Real, measured in 2.4: `videos/02-04-turning-down-the-volume/data/real_heads.json`, GPT-2 small, 13 tokens, no start mark |
| "Was" gives "she" 52%, the two cups 11% | Mean over 144 heads of the last row: 0.519; 0.027 + 0.082 = 0.109 |
| In five heads out of six, the first column is the brightest | 120 of 144, averaged over words 2 to 13. Over a quarter in 127, over a half in 103. In block 1 no head passes a half |
| Description: 62%, 103 heads above half, 18% if shared evenly; 22% in block 1, 82% in block 8 | Words 2 to 13, mean over heads |
| What the first word hands over is much smaller | Gu et al. 2024, [arXiv:2410.10781](https://arxiv.org/abs/2410.10781), section 3.1 and Figure 2 (LLaMA3-8B), appendix figures 11–14 (LLaMA2-7B, GPT2-Large, Mistral-7B, Pythia-1B): smaller norm of keys and "especially" values, on most floors but not the lowest. Hence "mostly". Not measured by us for GPT-2 small |
| 47 and 5 percent | Qiu et al. 2025, [arXiv:2505.06708](https://arxiv.org/abs/2505.06708), Figure 2 (p. 3) and Table 4 (p. 7): 46.7% and 4.8% of the attention goes to the first token, averaged over heads and layers. Baseline and the version with an elementwise gate on the attention output. Mixture-of-experts models with 15B weights, 2.54B active. One layer (21) reaches 83% |
| No rigorous theory | Same paper, Limitations, p. 10, about sinks and longer texts |
| 96%, 23 times | Our toy, tagged "illustration": e¹⁰ = 22,026 against 1,000 × e⁰. 22,026/23,026 = 95.7%; 23,026/1,000 = 23.0 |

That idle heads park their attention there is **the explanation of Xiao et al.** ("we attribute", "our explanation"), and the common reading. They tested position against meaning, not this cause. Gu et al. support the softmax part: without normalisation, no sinks in models of up to 1B weights. They also show that the sink's place depends on data and loss. Hence "here's how the team explains it" and "quite often" in the script.

## The scout
DeepSeek-V3.2, [arXiv:2512.02556](https://arxiv.org/abs/2512.02556), sections 2.1 to 2.3, pp. 3–6. The scout is their "lightning indexer".

| Claim | Source or sum |
|---|---|
| Marks for all earlier words, 2,048 picked | P. 3, equations 1 and 2; p. 4 |
| First the scout alone, then everything together | P. 4: 1,000 steps with the model frozen and full attention, target is the heads' summed attention; then 15,000 steps, 943.7 billion tokens |
| A small second note: 128 numbers of one byte | [`config.json`](https://huggingface.co/deepseek-ai/DeepSeek-V3.2-Exp/blob/main/config.json): `index_head_dim` 128, `index_n_heads` 64, `index_topk` 2048. `inference/model.py`: `k_cache` is float8, one per token and floor |
| The heads' note: 576 numbers, 128 heads | Same files: `kv_lora_rank` 512 + `qk_rope_head_dim` 64. In use, about one byte per number: "we use fp8 kv cache in actual deployment" (`inference/model.py`) |
| One word in sixty-two | 128,000 / 2,048 = 62.5 (with 128K = 131,072 it's 64) |
| The scout adds a ninth | **Our count, multiplications for the scores only:** 64 × 128 / (128 × 576) = 8,192 / 73,728 = 1/9. Leaves out blending what comes back, picking the best, and fetching. By bytes fetched, a glance is about a fifth: 128 / (512 + 64 × 2). We give no overall saving for this reason |
| Most of what's left is the scout | 1/9 against 1/62.5, so 87% of what remains of that work. By bytes the scout's part is larger still |
| A little over two dollars → twenty-five cents | Figure 3b, p. 6, read off the picture at 128K: 2.16 and 0.25 dollars per million tokens. "Estimated from benchmarking the actual service deployed on H800 GPUs, at a rental price of 2 USD per GPU hour" (p. 5). Whole model, not only attention. The lines cross at a few thousand tokens |
| No substantial loss (description) | P. 5: "we do not observe substantial performance degradation compared with DeepSeek-V3.1-Terminus, on both short- and long-context tasks" |
| Zhipu: tied one, won two, lost one | GLM-5 report, [arXiv:2602.15763](https://arxiv.org/abs/2602.15763), Table 3, p. 5, base models at 128K, without and with the scout: MQ-NIAH 100.0/100.0, MV-NIAH 95.5/97.0, SQuAD 79.7/86.0, HotpotQA 66.3/63.0. No spread is given |
| 1.5 to 2 times less computation (description) | Same report, p. 6: "DSA reduces the attention computation by roughly 1.5-2× for long sequences" |

## Bolted on or grown in
Yuan et al., *Native Sparse Attention*, [arXiv:2502.11089](https://arxiv.org/abs/2502.11089).

| Claim | Source |
|---|---|
| 0.44, 0.42, 0.47 | Table 2, p. 11, average over LongBench tests: Full Attention 0.437, Exact-Top 0.423, NSA 0.469. 27B weights, 3B active. The selective baselines got 2,560 tokens, including the first 128 and the last 512 (p. 12). One run each, tests with very low scores left out |
| Always the first sixty-four words | P. 10: 16 blocks of 64, "including fixed activating the 1 initial block and 2 local blocks". **The paper doesn't say why**, and the script says so |

## Longformer
Beltagy et al. 2020, [arXiv:2004.05150](https://arxiv.org/abs/2004.05150), section 3.1, pp. 3–4: sliding window; reach grows with floors × window; "global attention" on a few places chosen beforehand.

## Invented
The big grid in all its forms, the bar of 100% over 120,000 squares, the head that finds no match, the scores ten and nought, the scout's marks and which 2,048 notes light up. All tagged "illustration".

The words on the notes and tiles are from the opening of Melville's *Moby-Dick* (1851, public domain), without its dash. The five candidates and the wall of wrong words are ours. They're tagged "words from Moby-Dick, to show the idea", because the study's book was another one.

## Corrections to the curriculum entry
- "Almost half of all attention" isn't from StreamingLLM. It's 46.7% in the baseline of Qiu et al., an average over heads and layers. In StreamingLLM the figure is "often exceeding half" for Llama-2-7B.
- "Cut it and the model falls apart": true for Llama 2 and MPT, much milder for Falcon and Pythia.
- "About 1/62" is right (62.5), but it isn't the saving, because the scout still scans everything. By our count of the multiplications for the scores, most of what's left is the scout's.
- "Nearly all cells close to zero" isn't measured in any source named there. We only use that a row's hundred percent is shared among very many words.

## Couldn't verify
- The first word's share for a long text in GPT-2 small: the weights are no longer on this computer, and we downloaded nothing.
- The outside test (AA-LCR) that DeepSeek's report mentions. We use Zhipu's four tests instead.
