# 10.1 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the PDF. Our own sums are in [`experiments/door.py`](experiments/door.py), with the results in [`data/door.json`](data/door.json). **We timed nothing.**

## The race at Google (sections 1, 5 and 6)
Pope et al. 2022, *Efficiently Scaling Transformer Inference*, [arXiv:2211.05102](https://arxiv.org/abs/2211.05102).

| Claim | Source |
|---|---|
| Reading 2,048 tokens in 0.29 s, one text, 43% of peak arithmetic. Writing 64 tokens in 1.82 s, 64 texts at once, 14% | Table 2, p. 10, "Low-latency" columns: PaLM 540B, 64 chips, one-byte weights. Caption: "Prefill latency is for processing 2048 tokens; decode latency is for generating 64 tokens" |
| 64 answers at once "made hardly any difference to the time, they say, and the chips were used far better" | P. 10: "we can increase the batch size up to 64 with negligible latency impact, and doing so is dramatically better for generate MFU" |
| Same chips for both | Table 2, 64 TPU v4 in both columns. In practice they suggest passing texts from a reading server to a writing server |
| About three times (section 6) | 43 / 14 = 3.1. The same from the times: (1.82 / 64 / 64) / (0.29 / 2,048) = 3.1. Per text it's 200 |
| One forward pass fetches weights and notes once; 2N operations per token | Section 2, "Memory costs" and "Compute costs", p. 3 |

These chips also spend time talking to each other, so the 14% isn't due to memory alone, and probably not even mainly: PaLM shares one set of keys and values among all heads, so its notes are small. The script says aloud that the chips talk to each other on every trip. Reading and writing were two separate measurements with different layouts, the second with the context already processed. The high-throughput columns of the table give 76% against 33%.

## The chip and the model
| Claim | Source |
|---|---|
| H100 SXM: 989 trillion operations a second, 3.35 TB/s, 80 GB | [NVIDIA](https://www.nvidia.com/en-us/data-center/h100/), specifications: 1,979 teraFLOPS for BFLOAT16 "with sparsity", so half without. As in 4.4 |
| The counter: about 50 MB on the chip | Austin et al., Part 12, "About GPUs", as in 4.4. 16 GB / 50 MB = 320, "about three hundred times too small" |
| Notes for one token: 131,072 bytes | 2 × 32 layers × 8 key–value heads × 128 numbers × 2 bytes. Sizes from the `config.json` of Llama 3.1 8B, read from a public copy (the original needs a login) |

**Assumed:** exactly 8 billion weights (Llama's 8B has 8.03), two bytes each, 16-bit arithmetic, both speeds at their peak, fetching and arithmetic fully overlapped, 1,000 tokens of notes per person. Erdil assumes 70% and 75% of the two peaks in practice (p. 14).

## Our sums
| On screen | Sum |
|---|---|
| 16 billion operations, 0.016 ms per word | 2 × 8e9 / 989e12 = 0.0162 ms. A page of 1,000: 16.2 ms. Looking back while reading a page adds 0.26 ms, left out |
| 4.8 ms per trip | 16 GB / 3.35 TB/s = 4.78 ms |
| More than 99% waiting | 0.0162 / 4.78 = 0.34% busy, so 99.7% waiting. A calculated best case, not a measurement |
| "Nearly a third as long" as the page | 4.78 / 16.2 = 0.30 |
| About three hundred times; 295 | 4.78 / 0.0162 = 295, the corner of the roofline in 4.4, because weights of two bytes are used for two operations |
| A hundred people | Arithmetic 1.6 ms, weights 4.8 ms, notes 13.1 GB = 3.9 ms, trip 8.7 ms, chef busy 19%, 0.087 ms per word, 5.4 times a word that's read |
| 295 people | Notes 38.7 GB (2.4 times the weights) = 11.5 ms, trip 16.3 ms (3.4 times the 4.8), chef busy 29%, 3.4 times a word that's read. From there on it stays at 3.4, as arithmetic and notes grow alike. With notes fetched in perfect overlap the limit would be about 3 |
| Does it fit? | Weights and notes: 29 GB at 100 people, 55 GB at 295. Full at about 488. The row with 1,000 people in `door.json` is marked `fits: false` |
| "Seven or eight" with longer conversations | 100 people with 2,000 tokens each: 7.8 |
| A book | 300 pages at about 300 words, about 120,000 tokens (our estimate): notes 15.7 GB, 4.7 ms per written word. (80 − 16) / 15.7 = 4.07 readers, with nothing kept free |
| Reading that book | At best about 5.8 s: 1.9 for the weights, 3.8 for looking back. Only in the description |

The trip with notes follows the formula in Austin et al., [Part 7](https://jax-ml.github.io/scaling-book/inference/), "Theoretical estimates for LLM latency and throughput": notes / bandwidth + the larger of (arithmetic, weights / bandwidth). They name the same limit of "about 295 tokens" for an H100 and say that reading is "basically always compute-bound".

**The 5.4 isn't an explanation of the price list.** The hundred people and the page are our choice, and the script says so.

## Prices
| Claim | Source (list prices per million tokens, 27 December 2026) |
|---|---|
| Newest OpenAI models 5 : 1 | [OpenAI](https://developers.openai.com/api/docs/pricing): gpt-6.3-astra $8 / $40, gpt-6.2-sol $2 / $10, gpt-6.1-terra $1 / $5, gpt-6-luna $0.10 / $0.50. These are the "short context" prices. Above 272,000 input tokens it's 3.75 : 1 ($16 / $60). The GPT-5.4 to 5.6 models are at 6 : 1 |
| Newest Anthropic models 5 : 1 | [Anthropic](https://platform.claude.com/docs/en/about-claude/pricing): Fable 5.2 $8 / $40, Opus 5.6 $4 / $20, Sonnet 5.6 $2 / $10, Haiku 5.5 $0.10 / $0.50. Every model on the page is at 5 : 1 |
| Llama 3.1 8B (description) | [OpenRouter](https://openrouter.ai/meta-llama/llama-3.1-8b-instruct): DeepInfra $0.02 / $0.04, Amazon Bedrock $0.22 / $0.22 |
| Epoch's estimate of 3 to 5 | Erdil 2025, [arXiv:2506.04645](https://arxiv.org/abs/2506.04645), p. 22, takeaway 6: utilization in decoding "anywhere from 3 to 5 times less than the one achieved during prefill at practical speeds" for short contexts. Pp. 18–19, also the source for "fits the prices of the time" (GPT-4o): for Llama 3 70B about 17% against 50% or more, so three times. A model, not a measurement |

Prices change. Check them again before publishing, or keep the date on screen. The OpenAI rows were read twice, but through a tool's summary, so look at the page itself once more.

## Illustrations
The kitchen, the chat windows, the wall of cursors, the crowd in section 8. The tiles in section 1 carry no text, because the paper doesn't show any.

## Corrections to the curriculum entry
- "Several times more": five times for the newest models of both companies, with a date. Small open models can have a much smaller gap.
- "Idle more than 99% of the time": right for one person, as a calculated best case (99.7%).
- 4.8 ms and 0.016 ms are both right, for two-byte weights and peak speeds.
- "Hundreds of users can share each trip": true for the weights (295). With their notes counted, the chef is still waiting for about 70% of the time at that number.
- "A 300-page book in seconds": plausible (about six at best on this one chip, if the notes fit), but we found no measurement, so the opening uses Google's race.
- "It types at the speed of memory": true for one chip. Large models also wait for the traffic between chips.
