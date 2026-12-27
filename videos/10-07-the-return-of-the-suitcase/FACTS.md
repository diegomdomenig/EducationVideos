# 10.7 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the arXiv PDF. Our own sums are in [`experiments/brackets.py`](experiments/brackets.py), with results in [`data/brackets.json`](data/brackets.json) and the tables and pictures in `data/pictures.npz`. **We trained nothing.**

## The brackets
| Claim | Source or sum |
|---|---|
| 14.4 billion and 16,384 cells | 120,000² and 128². The book and the small model (Llama 3.1 8B, 32 floors, 32 heads, keys and values of 128) are those of 10.1 and 10.5 |
| Same answer | Matrix multiplication is associative. True on paper; rounding can differ |
| Notes on bottle and cup | 2.2: keys (2, 0) and (0, 2), values (0, 1) and (1, 0), question (1, 2). Keys halved here, so scores 1 and 2, answer (2, 1) both ways (asserted in the script) |
| 88% and two thirds | Same two notes with the full-sized keys of 2.2 (scores 2 and 4): softmax 0.881, stand-in 0.667. With our halved keys softmax gives 0.731. The 84% of 2.2 came from five words |
| Attention without softmax is a recurrent network, 2020 | Katharopoulos et al., [arXiv:2006.16236](https://arxiv.org/abs/2006.16236), section 3.4, p. 5, equations 16–20 |
| The stand-in: bend both, divide by the total | Same paper, p. 4: elu(x) + 1 on queries and keys, and the denominator of equation 5. It must be non-negative (section 3.2) |
| 34 MB against 63 GB | 32 × 32 × 128 × 128 × 2 bytes = 33.6 MB; 62.9 GB is a card for every head (10.5). With the eight shared cards of the published model, 15.7 GB |

## Erase before you write
| Claim | Source or sum |
|---|---|
| Only adding overfills the table | Schlag, Irie & Schmidhuber 2021, [arXiv:2102.11174](https://arxiv.org/abs/2102.11174), section 4.1, p. 3 |
| Read, then write the difference; 1960 | Same, section 4.2, p. 4, equations 20–24, "effectively a delta rule"; Widrow & Hoff 1960 cited there (we didn't open the 1960 paper) |
| One step downhill on the squared error | Yang et al. 2024, [arXiv:2412.06464](https://arxiv.org/abs/2412.06464), p. 5: loss ½‖Sk − v‖². Checked numerically in our script for step size 1 |
| Mamba, December 2023; a gate that each word sets | Gu & Dao, [arXiv:2312.00752](https://arxiv.org/abs/2312.00752), v1 of 1 December 2023, abstract: "selectively propagate or forget information … depending on the current token" |
| Its successor is this table with a gate | Dao & Gu 2024, [arXiv:2405.21060](https://arxiv.org/abs/2405.21060), section 2.4, p. 5; written as S = αS + vkᵀ in Yang et al., pp. 1–2 ("up to specific parameterization"). "Roughly" is said for the first Mamba, whose state is not a key–value table |
| Gate clears all, delta rule one thing; both together | Yang et al. 2024, pp. 1–2 and 4 |

## Our pictures (computed, seed fixed)
Keys: 64 random numbers, length one. Pictures: 16 × 16 pixels, ±1. Score: correlation between what comes back and what went in last.

| 200 writes to eight keys | 8 writes | 16 | 40 | 200 |
|---|---|---|---|---|
| Only add | 0.96 | 0.75 | 0.68 | 0.59 |
| Write the difference | 0.97 | 0.98 | 0.96 | 0.98 |

The 0.59 looks milder than the picture, because our eight drawings resemble each other (all have light middles).

| New key every time, random pictures, mean of 40 tries | 16 pairs | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|
| Only add, average | 0.90 | 0.82 | 0.71 | 0.58 | 0.45 |
| Difference, average | 0.93 | 0.84 | 0.68 | 0.45 | 0.25 |
| Difference, newest eighth | 0.99 | 0.98 | 0.96 | 0.90 | 0.79 |
| Difference, oldest eighth | 0.86 | 0.71 | 0.45 | 0.17 | 0.02 |

Strength of writing matters (128 new keys, difference, average): 1.0 gives 0.45, 0.7 gives 0.53, 0.5 gives 0.57, 0.3, 0.2 and 0.1 give 0.60. So the narration says "where I always write at full strength". A trained network chooses keys and strength.

The two walls in section 7 use the eight drawings with 128 different keys. First, middle and last sixteen: only add 0.46, 0.49, 0.72; difference −0.01, 0.21, 0.93. The averages on screen, 0.58 and 0.45, are those of the table above (random pictures, 40 tries).

The gate at a half: bottle 0, 0.5 and cup 0.5, 1 (asserted in the script).

## The labs
| Claim | Source |
|---|---|
| Both on 30 October 2025 | MiniMax's article on [Hugging Face](https://huggingface.co/blog/MiniMax-AI/why-did-m2-end-up-as-a-full-attention-model), "Published October 30, 2025"; Kimi Linear, [arXiv:2510.26692](https://arxiv.org/abs/2510.26692), v1 of 30 October 2025 |
| Seven of every eight floors | MiniMax-01, [arXiv:2501.08313](https://arxiv.org/abs/2501.08313), p. 2; `config.json` of MiniMax-Text-01: 70 and 10 of 80 |
| Went back; the quote | Same article: "a hybrid … looked just as good as pure full attention. Our own small-scale hybrid models confirmed this on the leaderboards." Then: "The price paid became obvious at a larger scale: **the model had clear deficits in complex, multi-hop reasoning tasks**." They fixed a proxy test for it and didn't know whether that would hold at larger scale. Other reasons: tests, software, rounding. "We are always working on it" |
| Kimi Linear: three floors to one | Section 5.2, p. 8. Its table has gate and delta rule (p. 1) |
| Beat its twin on most tests | Tables 3–5, pp. 11–12: 48 billion weights, 1.4 trillion tokens, same recipe. Among the chat models, full attention was ahead of it on LiveBench and EvalPlus, and three of eight long-text tests went against Kimi Linear: LongBench V2 35.0 to 36.1, Frames 58.8 to 60.5, Commit 32.7 to 33.2 (p. 12). The makers' own test, one run each |
| 14, 20, more than 30, 44, 42 | Wang et al., [arXiv:2507.06457](https://arxiv.org/abs/2507.06457), Tables 5 and 7, pp. 13 and 15, RULER, 1.3 billion weights. Suitcases only: GLA 0.144, HGRN2 0.203, DeltaNet 0.320, gated DeltaNet 0.356. Notes on every fourth floor: gated DeltaNet 0.436 (0.440 in Table 5), DeltaNet 0.426. Full attention 0.423. RetNet and HGRN stayed near zero |
| MiniMax's suitcase didn't write the difference | Same paper, section 3.3: Lightning Attention fades at the same fixed rate as RetNet. **That it explains part of the disagreement is our guess**, and the narration says "I suspect" |
| Ordinary tests hardly differ | Table 6, p. 15: averages 0.472 to 0.480 |
| Moonshot: 69 and 24 | Kimi K3, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653), p. 11 table, and section 2.1, p. 4: 69 KDA and 24 full attention. [Card of Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), November 2026: 69 KDA and 24 "Gated DSA", which replace the full-attention floors with sparse ones. Only in the description, because 10.11 lets the viewer discover it |
| NVIDIA: four of every five | Nemotron 3 Ultra, [arXiv:2606.15007](https://arxiv.org/abs/2606.15007), Figure 2, p. 3; 550 billion weights. Its configuration file: 48 Mamba, 12 attention (and 48 blocks with experts, which don't look back). The tower in section 9 uses that order |
| MiniMax in 2026: a scout | MiniMax Sparse Attention, [arXiv:2606.13392](https://arxiv.org/abs/2606.13392), section 1 (used in M3); "deployed across all attention layers of MiniMax-M4" in [arXiv:2612.16864](https://arxiv.org/abs/2612.16864), section 2.2 |
| Olmo Hybrid (description) | [arXiv:2604.03444](https://arxiv.org/abs/2604.03444), p. 5: same MMLU with 49% fewer tokens, same loss with 35% fewer. Its baseline already used sliding windows on most floors |

**Our reading:** the division of labour between suitcase and notes. Support: Olmo Hybrid, section 3.5, p. 13, where a purely recurrent model lost exact recall as lists grew, while the mixture and the transformer kept it.

## Not verified
- "NVIDIA's largest released model": as far as we could find on 27 December 2026. NVIDIA's own [announcement of 1 December 2026](https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries) says of the next family that Nemotron 4 Super comes first, in early 2027, "followed by Ultra and Lightning models". So none of them is out, and "released" is needed in the sentence. Neither the film nor the description mentions Nemotron 4.
- The technical report of MiniMax-M4 itself wasn't opened.
- We found no outside lab that rebuilt Kimi Linear against full attention at its size, nor an outside check of MiniMax's finding.

## Illustrations
The slabs, towers and family tree. The 2.2 notes are a toy. The settings of the gate in section 6 are invented. The grey ghosts, sharp pictures and both walls are computed.

## Corrections to the curriculum entry
- "It stays sharp" holds only when the same keys come back. With new keys the delta rule keeps the newest and loses the oldest, and beyond about fifty pairs (keys of 64 numbers) its average recall is **worse** than only adding. So the "Try it" gives the opposite of what the entry suggests. We made this the turn of section 7.
- "Remove the softmax and move the brackets": the answer then changes, too, which is why a stand-in is needed.
- "Erase before you write" is literally "write the difference"; the least-squares remark is one sentence.
- "One lab tried them, went back, and later chose a different kind of sparsity": right. It's MiniMax: linear mixtures in January 2025, full attention in October 2025, sparse attention in June 2026.
