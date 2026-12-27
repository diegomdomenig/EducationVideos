# 4.5 · Facts

Papers were read as PDFs on 2026-12-26. Page numbers are those of the PDF. Nothing was trained, and no dataset was downloaded.

## The terabyte

70 billion weights × 16 bytes = 1,120 GB, which is exactly fourteen chips of 80 GB.

| Per weight | Bytes | Source |
|---|---|---|
| Working copy, rounded | 2 | Rajbhandari et al., *ZeRO*, [arXiv:1910.02054](https://arxiv.org/abs/1910.02054), §3.1, pp. 7–8: "an fp16 copy of the parameters and the gradients, with memory requirements of 2Ψ and 2Ψ bytes" |
| Blame (gradient) | 2 | Same |
| Finer copy | 4 | Same, p. 8: "an fp32 copy of the parameters, momentum and variance, with memory requirements of 4Ψ, 4Ψ, and 4Ψ bytes" |
| Adam's two running averages | 4 + 4 | Same |
| **Total** | **16** | Same, p. 8: "2Ψ + 2Ψ + KΨ = 16Ψ bytes" with K = 12 |

- The Hugging Face [*Ultra-Scale Playbook*](https://huggingface.co/spaces/nanotron/ultrascale-playbook), section on memory for weights, gradients and optimiser states, has the same sum: 70B gives 1,120 GB, or 1,400 GB if the gradient is also kept in four bytes. Exact numbers throughout give 1,120 GB too (4 + 4 + 8).
- Left out: activations and buffers, which depend on the batch. So the terabyte is a lower limit.
- Llama 3 adds up its blame in four bytes (§3.3.2), so "in a common setup" is said aloud.
- The working copy is 140 GB, so the 80-GB tank is full at 57% of the first slab.
- "Quicker to calculate with": ZeRO p. 7, "enabling the use of the high throughput tensor core units". "Too small for the rounding" is the usual reason for the finer copy; the Playbook says "for numerical stability".

## Chips and wires

| Claim | Source |
|---|---|
| 80 GB of memory per chip | Llama Team, *The Llama 3 Herd of Models*, [arXiv:2407.21783](https://arxiv.org/abs/2407.21783), §3.3.1, p. 9: "16K H100 GPUs, each running at 700W TDP with 80GB HBM3" |
| 50 GB per second between machines | Same, p. 9: "400 Gbps interconnects between GPUs". 400 ÷ 8 = 50, at full speed, in each direction |
| Memory about 67 times as fast | NVIDIA's [H100 page](https://www.nvidia.com/en-us/data-center/h100/): 3.35 TB/s. 3,350 ÷ 50 = 67 |
| Wires inside a box "much faster" | Same page: NVLink, 900 GB/s. As far as I know this counts both directions together, so about 450 each way, nine times the network wire. The script gives no number |
| One chip "would be reading for centuries" | Our estimate: 6 × 70 billion × 15 trillion tokens (roughly what Llama 3 read) is 6.3 × 10²⁴ operations. At 400 trillion per second (Table 4) that's about 500 years |

## The ring

All by [`experiments/ring.py`](experiments/ring.py), which runs the ring with plain lists and checks the result, also for 3, 5, 8 and 50 chips.

- The lists 3 1 4 2 · 1 2 5 0 · 4 1 1 3 · 2 3 2 3 are invented. Totals 10, 7, 12, 8. The first piece goes 3 → 4 → 8 → 10. After three hops the finished totals are 10 at D, 7 at A, 12 at B, 8 at C.
- For N chips there are 2(N − 1) hops, and each piece is 1/N of the list.

| | 4 chips | 8 | 1,000 | 10,000 |
|---|---|---|---|---|
| Hops (grows) | 6 | 14 | 1,998 | 19,998 |
| Lists sent by each chip (stays below 2) | 1.5 | 1.75 | 1.998 | 1.9998 |
| For 140 GB of blame | 210 GB | 245 GB | 279.7 GB | 280.0 GB |
| Time at 50 GB/s | 4.2 s | 4.9 s | 5.59 s | 5.60 s |

- **What stays nearly constant:** the data each chip sends, and so the time, as long as only the wire's speed counts. It isn't exactly constant: it rises from one list (2 chips) towards two. **What grows:** the number of hops, and with it the sum of the small delays, and the traffic of all chips together.
- One chip in charge: 9,999 × 140 GB ÷ 50 GB/s = 27,997 s = 7 h 47 min for collecting, and the same again if it sends the totals to each chip in turn: 15 h 33 min for the whole job.
- In pairs: 10,000 chips take 14 rounds in and 14 out (2¹⁴ = 16,384), each 140 GB, or 2.8 s: 78.4 s for the whole job. Our sum; the picture is a sketch with 32 chips.
- So the three times that are compared aloud (15 h 33 min, 78 s, 5.6 s) are all for collecting and handing back, and count only the wire's speed.
- **Delays.** One hop of our list is 14 MB, or 0.28 ms. Llama 3, §3.3.3, p. 12, speaks of delays of "tens of microseconds". 20,000 hops of 10 to 50 microseconds add 0.2 to 1 second (our estimate): bearable for a long list, but the greater part for a short one. The bars in section 4 are an illustration.
- Patarasuk & Yuan, [*Bandwidth Optimal All-reduce Algorithms for Clusters of Workstations*](https://www.cs.fsu.edu/~xyuan/paper/09jpdc.pdf), Florida State University, Journal of Parallel and Distributed Computing, 2009. Pages of the authors' version: p. 1, "We derive a tight lower bound of the amount of data that must be communicated"; p. 2, "each node sends the minimum amount of data required" and "the number of communication rounds is proportional to the number of processes"; p. 7, Lemma 2: at least 2 × (N − 1) messages for each number, counted over all chips. The chip in charge reaches the same sum, but on one wire. The year is taken from the reference in Gibiansky's article.
- Brought to deep learning by Baidu: Gibiansky 2017, [*Bringing HPC Techniques to Deep Learning*](https://andrew.gibiansky.com/blog/machine-learning/baidu-allreduce/). It gives 2(N − 1) × K/N and calls this "independent of the number of GPUs"; strictly it's nearly independent.
- Patterns with fewer hops: Patarasuk & Yuan, p. 2, on the "butterfly".

## ZeRO

| Claim | Source |
|---|---|
| Four researchers at Microsoft, 2019 | ZeRO, p. 1: Rajbhandari, Rasley, Ruwase, He. First posted in October 2019; the version read is v3, May 2020 |
| Stored once: Adam's averages and the exact weights, then the blame, then the working copy | Same, p. 2 and §§5.1–5.3, pp. 10–11 |
| 16 bytes shrink towards 4, then 2, then 16/N | Same, §5.1–5.3. For 32 chips: 1,120 ÷ 32 = 35 GB |
| Stopping halfway, and passing round new weights, costs nothing extra | Same, p. 2: "8x memory reduction, same communication volume as DP"; p. 10, "Effectively this is a Reduce-Scatter operation". 140 GB of blame and 140 GB of weights, both in two bytes |
| Borrowing the working copy: three trips instead of two | Same, p. 2: "a modest 50% increase in communication volume". 420 GB instead of 280, 8.4 s instead of 5.6 |
| Borrowed one floor at a time | One floor of an 80-floor, 70-billion model is about 1.75 GB in two bytes. 80 floors: Llama 3, Table 3, p. 7 |
| Llama 3 does this too, but keeps the borrowed weights | Llama 3, §3.3.2, p. 10: "we do not reshard after forward computation to avoid an extra all-gather communication during backward passes" |

"Stopping the ring halfway" is our picture, and the narration says so. The idea is the paper's own: §7.1, p. 13, splits the all-reduce into a reduce-scatter and an all-gather, and §7.2.1, p. 14, replaces the second one by sending updated weights, with a volume "exactly the same as the baseline DP". §7.2.2 has the extra all-gather for the way down. The Playbook's appendix on the ring describes the same two halves.

## Twice the chips

**Illustration.** The minute of calculating at 1,000 chips is invented. 60 + 6 = 66 s becomes 6 + 6 = 12 s at 10,000 chips, which is 5.5 times as fast. At 2,000 chips it's 30 + 6 = 36 s, 66 ÷ 36 = 1.83 times as fast. However many chips are added, it can't pass 11 times. Overlap of sending and calculating is left out, and mentioned.

Reading more per step helps less and less: ZeRO, p. 4, footnote 1, on the critical batch size. The curve "what one step gains" has an invented shape.

## The real run

| Claim | Source |
|---|---|
| Llama 3, 405 billion weights, up to 16,000 chips, eight to a box | §3.3.1, p. 9 |
| 8 × 16 × 128 = 16,384 | Table 4, p. 10, second row: TP 8, PP 16, DP 128 |
| Shared tables stay within a box | §3.3.2, p. 12: the innermost kind "is usually constrained to within the same server" |
| One failure stops everybody | §3.3.4, p. 13: "a single GPU failure may require a restart of the entire job" |
| The whole job stopped unexpectedly 419 times in 54 days | §3.3.4, p. 13, and Table 5: "job interruptions". All interruptions: 466, of which 47 were planned. 54 × 24 ÷ 419 = 3.09 hours |
| More than three in four put down to hardware | Same: about 78% "confirmed or suspected hardware issues" |
| More than 90% useful time | Same: "higher than 90% effective training time" |
| Three times by hand | Same: "significant manual intervention was required only three times" |
| Saving to disk | §3.3.1, p. 9: "Checkpointing saves each GPU's model state, ranging from 1 MB to 4 GB per GPU" |

- The paper says "up to 16K" chips, and doesn't say how many ran during those 54 days, so the script doesn't tie the two together. On which days the job stopped isn't given either: the dots are spread at random, and tagged.
- Table 5 has a slip: its first row gives 148 stops and 30.1%, but 148 of 419 is 35.3%.
- **The list 128 times shorter.** Each chip looks after 1/(8 × 16) = 1/128 of the model, "less than a hundredth". For 405 billion weights in two bytes that's 6.3 GB, and two laps take 0.25 s (our sum).
- **Cutting tables:** Shoeybi et al., *Megatron-LM*, [arXiv:1909.08053](https://arxiv.org/abs/1909.08053), §3: each layer needs two all-reduces on the way up and two on the way down, hence "swap results on every floor".
- **Cutting between floors:** Huang et al., *GPipe*, [arXiv:1811.06965](https://arxiv.org/abs/1811.06965), §2.3: "we only need to pass activation tensors at the partition boundaries between accelerators". The waiting is its "bubble overhead", which many small batches make negligible.

## The last picture

140, 70 and 35 GB are the working copy of our model at two, one and half a byte per weight. 5.6, 2.8 and 1.4 seconds are the two laps of the ring at the same sizes. Whether training still works with so few bits is left open there, and is the subject of 4.6.

## Not checked

- That real transfers stay below 50 GB per second, and that NVLink's figure counts both directions, are general knowledge.
- How long the 70-billion model of Llama 3 actually trained, and on how many chips, isn't used or claimed. Our model only has the same size.
- The reminder of 4.4 (the door to the memory) follows that video's script.
