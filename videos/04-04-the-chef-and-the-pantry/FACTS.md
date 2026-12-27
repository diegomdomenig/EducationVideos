# 4.4 · Facts

Checked at the source on 2026-12-26 unless marked. Page numbers are those of the PDF. Our own sums are in [`experiments/roofline.py`](experiments/roofline.py), with the results in [`data/roofline.json`](data/roofline.json). **We timed nothing.**

## The two speeds of the H100
| Claim | Source |
|---|---|
| 989 trillion operations a second, for 16-bit numbers (FP16 or BF16) | [NVIDIA, H100 product page](https://www.nvidia.com/en-us/data-center/h100/), specifications, column "H100 SXM": "BFLOAT16 Tensor Core* 1,979 teraFLOPS", "* With sparsity". Without sparsity it's half, 989.5 |
| 3.35 TB/s of memory bandwidth, 80 GB of memory | Same table, same column |
| 295 operations per byte | 989 / 3.35 = 295.2. Austin et al. 2025, [*How to Scale Your Model*, Part 1](https://jax-ml.github.io/scaling-book/roofline/), question 5, does the same: "9.89e14 / 3.35e12 = 295". Part 12, "About GPUs", repeats it for fp16 |

The 295 holds only for this format and version. The H100 NVL (1,671 with sparsity, 3.9 TB/s) gives about 214. For 32-bit vector arithmetic on the SXM (67 teraFLOPS) it's 20. Per 16-bit *number*, rather than per byte, it's 590.
The kitchen is the same two speeds divided by a trillion: 989 chops and 3.35 carrots a second, with one byte per carrot. The voice says "about a thousand" and "three".

## Twenty years
| Claim | Source |
|---|---|
| Peak arithmetic ×60,000, memory bandwidth ×100 in 20 years | Gholami et al. 2024, [arXiv:2403.14123](https://arxiv.org/abs/2403.14123), Fig. 1 (p. 1) and Section IV, "Conclusion" (p. 6): "peak hardware FLOPS has increased by 60,000× over the past 20 years, while DRAM/Interconnect bandwidth has only scaled by a factor of 100×/30×". Also as rates, 3.0× and 1.6× every two years, in the abstract and at the end of Section I (p. 2) (3.0^10 = 59,049; 1.6^10 = 110) |

These are trend lines through the best server hardware of each year, not one product line. The authors are at UC Berkeley, ICSI and LBNL. *Not checked:* whether their peak figures for different years use the same number format.

## The roofline
| Claim | Source |
|---|---|
| The plot, its name, attainable speed = min(peak, bandwidth × operations per byte), and the corner | Williams, Waterman and Patterson, [Technical Report EECS-2008-134](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-134.pdf), October 2008, Section 3. The journal version is from 2009 (Communications of the ACM), which we haven't opened |
| A faster chip with the same memory moves the corner to the right and gives nothing under the slope | Same, Section 3, the Opteron X2 and X4 |

They call the horizontal axis "operational intensity". Dao et al. and Gholami et al. say "arithmetic intensity". The script says "operations per byte".

## Counts (ours)
An operation is one multiplication or one addition. For a product of tables a × b and b × c we count 2abc operations and ab + bc + ac numbers moved, at 2 bytes each. That's the convention of Austin et al., Part 1, "Matrix multiplication".
- Square tables of side n: 3n² numbers, n³ multiplications, n/3 operations per byte. Sides 2, 4, 8: 12, 48, 192 numbers and 8, 64, 512 multiplications. The corner is at n = 886 ("about nine hundred").
- GPT-2 small's 768 × 768 square with 1, 13, 1,024 and 8,192 words: 1.0, 12.6, 279 and 367 operations per byte. The limit is 384.
- Why a page doesn't reach 1,024: the words come in and go out too, 786,432 numbers each way, against 589,824 weights.
- One word: at most 1/295 = 0.34% of peak ("about a third of a percent").
- Adding two lists: one operation for three numbers, 1/6 per byte.
- These are upper limits. They leave out latency, the notes of the KV cache (fetched and used once), and everything a real program loses. Bigger tables than fit on the chip are cut into tiles, and some numbers are then fetched repeatedly (Austin et al., note on tile sizes).
- The flat roof is matrix arithmetic. Other operations have a lower ceiling, but at 1/6 per byte the slope is the limit in any case.

Supporting evidence, not in the script: Gholami et al., Section II-B (p. 3) measured GPT-2 writing word by word as much slower than BERT-Base with largely the same operations, because of its lower arithmetic intensity (on a CPU). Austin et al. give a batch of about 300 tokens as the point where GPUs become busy.

## FlashAttention
Dao, Fu, Ermon, Rudra and Ré 2022, [arXiv:2205.14135v2](https://arxiv.org/abs/2205.14135). Stanford and the University at Buffalo.
| Claim | Source |
|---|---|
| Time 41.7 against 7.3 ms (5.7×), traffic 40.3 against 4.4 GB (9.2×), arithmetic 66.6 against 75.2 GFLOPs (+13%) | Fig. 2, left, p. 6: attention, forward and backward, GPT-2 medium, 1,024 tokens, 16 heads of 64, batch 64, one A100 |
| The extra arithmetic comes from working scores out again in the backward pass, which is faster than reading them | pp. 2, 5 and 6 |
| The usual program writes the scores out, reads them, writes the softmax out, reads it | Algorithm 0, p. 4 |
| Tiles with running totals | Section 3.1, pp. 4–5. They credit earlier work for the trick |
| "Exact attention" | Title, and Theorem 1, p. 5: the algorithm returns softmax(QKᵀ)V. P. 8: "as numerically stable as the baselines and produces the same training / validation curves" |
| Whole training runs: up to 1.7× faster than Megatron-LM, about 3× faster than Hugging Face | Section 4.1 and Table 2, pp. 7–8 (11.5 against 6.9 days for GPT-2 medium, on 8 A100s) |
| On-chip memory "around a thousand times smaller" | Fig. 1, p. 2: 20 MB against 40 GB on an A100, so 2,000 times. The H100 has 50 MB of shared cache on the chip, in two halves of 25 (Austin et al., Part 12, "About GPUs"), against 80 GB: 1,600 times |

- **"Apart from rounding" is our wording.** The paper proves equality on paper and shows equal training curves; it doesn't claim identical bits. Adding in another order changes last digits.
- The paper has several speed-ups: **7.6×** (Fig. 1, "up to", attention on GPT-2), **5.7×** (from Fig. 2), up to **3×** (benchmark across lengths; also whole training against Hugging Face), **1.7×** (whole training against Megatron-LM) and **15%** (BERT). The script uses 5.7 and 1.7 and says what each one is for.
- **Doubtful:** the *absolute* GFLOPs in Fig. 2 look too low for the setting in its caption. By our count one forward pass alone is about 275. The *ratio* is plausible (one extra score table on top of six matrix products would be +17%), so the script uses only the ratio, and the picture shows bars without absolute GFLOPs.
- For that reason the arrow in section 8 has the paper's *size* (10.3× to the right, 6.4× up) but an illustrative starting place, below a roof without numbers. It's flatter than the slope, so the dot ends further below the roof than it began: 966 GB/s went through the door before, 603 after. P. 6 says that with large blocks other things take over, such as arithmetic.
- The race ran on an **A100**. The 295 belongs to the **H100**, the next generation. The corner of an A100 would be at 156 to 208 (312 teraFLOPS over 1.5 to 2.0 TB/s).
- The table for one head: 1,024² = 1,048,576 scores, 16 times as many as one list of 1,024 × 64 and 8 times both. At two bytes a score that's 2,097,152 bytes ("two million carrots").
- Queries times keys as a box is 1,024 × 1,024 × 64: at most 56.9 operations per byte. Ours, by the same count as above.
- The picture of the nine slabs is 40.3 / 4.4 = 9.2. The chips in the race, with few or many lit cells, are drawings.

## Illustrations
The kitchen, the softmax with 3, 1 and 4, the filled cells on the chip, and the starting place of the arrow.

## Corrections to the curriculum entry
- "295" needs its conditions: H100 SXM, 16-bit, without sparsity, 3.35 TB/s.
- "The exact same answer": exact on paper, equal up to rounding in a computer.
- "The *same* calculation": it does about 13% more arithmetic in training. That has become the opening puzzle.
- "Three carrots, a thousand chops" turns out to be the H100 itself, slowed down a trillion times.
