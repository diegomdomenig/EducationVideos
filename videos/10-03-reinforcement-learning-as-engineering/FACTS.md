# 10.3 · Facts

Papers were read on 2026-12-27 as arXiv PDFs, in the passages used and not from cover to cover. Page numbers are those of the PDFs. No network was trained.

## Our own numbers: a simulation, not a measurement

[`experiments/timeline.py`](experiments/timeline.py) (NumPy, about 20 seconds), saved in [`data/timeline.json`](data/timeline.json). On screen: "illustration".

**Chosen by us:** 32 seats, piles of 32, 2.1 minutes for a step, 0.1 minutes to load weights, answer lengths log-normal (median 6.6 minutes, sigma 0.75) cut off at 16.7. The mean is 7.81 minutes; the longest of 32 is 16.65 on average. This copies the proportions in the Olmo 3 report: mean 14,628 of at most about 32,000 tokens, about 1,000 seconds to write a batch, 125 to learn from it.

| Two hours, the run shown (seed 19) | Seats busy | Learner busy | Steps | Other seeds: seats (10th to 90th percentile), steps |
|---|---|---|---|---|
| A · in step | **44.5%** | 10.5% | **6** | 41 to 46%, 6 |
| B · one step behind | 48.2% | 12.2% | **7** | 45 to 50%, 7 |
| C · refill, empty for new weights | **66.0%** | 17.2% | **9** | 62 to 67%, 9 to 10 |
| D · swap in mid-answer | 99.9% | 24.7% | **14** | 99.9%, 14 to 15 |

- "More than half is grey" is 55.5% of the seats' time. Over 48 hours A has 3.2 steps an hour and D 7.5.
- **First round:** the first answers end at 1.7, 2.1 and 2.2 minutes, the last two at 16.4 and 16.7.
- **Twice the seats, same pile:** the longest answer takes as long as before, so 21% busy. In reality, fewer answers per chip run somewhat faster, so it would help a little. PipelineRL (§3, pp. 4–5) finds the same limit: the latency "reaches a plateau".
- **Age**, updates between writing a token and the start of learning from it, 48 hours: B 0.99, C 1.01, D 0.91. In D the oldest answers were begun 3 updates earlier, and 74% have more than one author.
- **All 32 seats switch together, our choice.** If every seat switched as soon as it's empty: 14 to 15 steps without a swap in mid-answer; in groups of eight, 10 (checked by the auditor). In C the weights change 4 times for 9 steps, so pages are up to 2 steps old.
- **How much depends on the lengths** (steps in two hours, A and D, 12 seeds): nearly equal 11 and 16–17; as in the film 6 and 14–15; short median, long tail 6–8 and 28–30; long 6 and 10–11. So 1.5 to about 4 times. The order holds on average.
- **Simplified:** loading (14 × 6 seconds) counts as writing, a seat is busy or not, all seats are equally fast, and the checker takes no time.

**The crumbs.** In a two-byte bfloat16 (7 binary places), 1 + 0.003 + 0.003 + 0.003 stays 1 if added one by one, and gives 1.0078125 if the crumbs are added first. Computed in the same script. It's the principle, not what a certain chip does: many units add up in finer numbers and round afterwards. Step above 1 in this format: 1.007812 (Qi et al., Table 1, p. 5).

## "Half the chips idle": who says what

| Claim | Source |
|---|---|
| Olmo 3: "a mean generation length of 14628 and a maximum of 32K, which means that up to 54% of our compute would have been wasted with static batching" | [arXiv:2512.13961](https://arxiv.org/abs/2512.13961), §4.4.3, p. 48. **A calculation for one model, (max − mean) ÷ max, "up to", not a measurement of idle chips** |
| "our learner spends 75% of the time waiting for data", 32B, 8 nodes learning and 20 writing | same page. This is *after* their improvements |
| About 1,000 s per step, of which 125 s of training; a batch of generation takes 1,000 s | same page, footnote 41 |
| Separate chips in step: "you idle generation while training and vice-versa" | Noukhovitch et al., [arXiv:2410.18252](https://arxiv.org/abs/2410.18252), Figure 12. No share given for this. "Idling for half the time" (§4.2, p. 8) is their *asynchronous* 2.8B run, and one of four GPUs |
| Generation "must wait for the longest sequence to complete" | Fu et al., [arXiv:2505.24298](https://arxiv.org/abs/2505.24298), §3.2, p. 4. No share given |
| Longest answer 25 to 32 times the median; utilisation of GPUs with short answers drops to zero | Gao et al., [arXiv:2509.21009](https://arxiv.org/abs/2509.21009), §1 and §2.2 |
| Uneven lengths cost "roughly 10% to 70% of achievable GPU performance" in batch inference in general | Xu et al., [arXiv:2606.21712](https://arxiv.org/abs/2606.21712), §2, insight 2 |

**So:** half is a fair order of magnitude for writing with a long tail and no refilling. Nobody shows it as a general figure for whole clusters. The script says so.

## Olmo 3, Table 23, p. 51

| | Tokens/second | Our factor |
|---|---|---|
| OLMo 2 | 881 | |
| + continuous batching | 975 | × 1.11 |
| + better threading | 1,358 | × 1.39 |
| + inflight updates (Olmo 3) | 2,949 | × 2.17 (× 3.35 in all) |

- **What it compares:** the older team's infrastructure with the new one, adding one component at a time. "For each ablation, we ran a benchmark experiment for 2 hours using 2 8x A100 nodes. One node was used for training, and one for inference" (p. 51). A speed test, not two training runs. The model used isn't named there. "The addition of inflight-updates has the most drastic improvement" (caption).
- **All of it is systems work.** The learning rule isn't on the list. The order of switching on matters for how the gain is shared out.
- "Tidying up how the writers pick up new weights": "primarily around handling the weight synchronization after each training step", decoupled actors, and CPU work such as a prefetch thread (p. 49).
- Fifteen and six days, only in the description: 7B, "an initial version of our infrastructure without pipelineRL or truncation importance sampling, which took approximately 15 days. We later replicated the same run with our newer infrastructure, achieving similar performance in just 6 days" (p. 48).
- Olmo 3's loss is multiplied by the truncated ratio of the learner's and the writer's chance (§4.4.1, equation 1, following Yao et al.).

## Stale pages and the swap in mid-answer

| Claim | Source |
|---|---|
| New weights go in without stopping the generation; "the LLM generation engine only briefly pauses" | Piché et al. (ServiceNow and Mila), [arXiv:2509.19128](https://arxiv.org/abs/2509.19128), §1, p. 2 |
| "the distribution of mixed-policy sequences closely aligns with that of fully on-policy sequences"; keeping the old notes adds "only slightly higher divergence" | §5.1, Figure 7, pp. 9–10. One 7B model, texts of 2,048 tokens |
| About twice as fast as their conventional baseline, whose speed was partly estimated | §5, p. 8. Not in the script |
| Swapping weights in the middle of an episode is older, in game playing | same paper, §6, on SeedRL (2019). Hence "for language models" |
| AReaL, only in the description: AIME24, fresh 42.0; at most 8 steps old 41.0 with the decoupled objective, 35.7 with naive PPO | Fu et al., Table 2, p. 9. A 1.5B model, 250 steps |
| Tsinghua University, Ant Group, HKUST | p. 1 |

- **Careful:** *both* columns divide by the writer's chance. What differs is where PPO's bend is centred, on the old writer or on a recent model (Eq. 2, p. 3; Eq. 4–5, §5.2, p. 6). So the table says nothing about the ratio alone, and the voice doesn't use it.

## The two halves disagree

| Claim | Source |
|---|---|
| "The problem states that": writer −0.694, learner −0.827, so 50.0% and 43.7%, ratio 0.875. The learner's first choice was a colon and a new line, −0.577, 56% | Zhong et al. (ByteDance, University of Virginia), [arXiv:2605.14220](https://arxiv.org/abs/2605.14220) v2, Table 1, p. 3. Qwen3-8B, bf16, same weights |
| The notes 0.76, 0.94, 0.73, 0.50 | the writer's values −0.279, −0.063, −0.314, −0.694 in the same table |
| Why: different kernels, order and tiling of the sums, "floating-point accumulation is non-associative" | §3.1, p. 3 |
| After step 280, validation reward from 0.293 to 0.067; the exact one reaches 0.534 | §3.2 and Figure 2, p. 4. Qwen3-30B-A3B, REINFORCE, AIME 2024. "TIM is the only difference" |
| Also with a dense 1.7B model, with GRPO, and with three seeds | Figure 3, p. 5; appendix, Figure 9 |
| Smaller steps keep such runs stable; the mismatch grows along with the noise of training | Zhang et al., [arXiv:2602.01826](https://arxiv.org/abs/2602.01826), abstract |
| "our reward collapses partway through training" without the correction, smooth with it, smooth with exact agreement; KL about 0.001 with correction | He et al., Thinking Machines, [10 September 2025](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/), "True on-policy RL". One setting |
| FP16 instead of BF16 shrinks the mismatch about 24-fold (their test) | Qi et al., [arXiv:2510.26788](https://arxiv.org/abs/2510.26788), §3.4, p. 7. Zhang et al. saw FP16 collapse too |

- **"Can wreck training" is supported, "always does" isn't.** The cleanest experiment is Zhong et al., in their settings, a preprint. Whether rounding is the root cause or only the trigger is still discussed.
- The correction isn't a cure-all: in Zhong et al.'s GRPO runs, using the writer's chance in the usual clipped ratio wasn't enough either (§4.1). The training reward fell to about 0.4, against 0.93 for the exact version (Figure 3). A capped ratio plus rejecting whole answers came close to it (§4.2, Figure 6). The voice says both.
- That it *can* wreck training is well supported. *Why* is disputed: Qi et al. blame the number format, Zhang et al. saw the finer one collapse too.
- The two programs also use different building blocks, not only another order of adding (§3.1).

## Curriculum entry

- "Why does training a reasoning model leave half the chips idle?" and "most of it is grey" are too general. We ask it of one machine and give Olmo 3's own calculation.
- "Mostly through systems changes": in Table 23, *all* the changes are systems changes. It's a two-hour speed test, not a training run, and swapping weights in mid-answer did the most.
- "That alone can wreck training" holds in the settings of Zhong et al.

## Not checked

- RollPacker and BatchGen were read only in the passages quoted.

- Yao et al.'s original report on the mismatch could only be read in the summaries of others. It isn't cited in the voice.
- How long the pause for new weights is in practice. Our 6 seconds are assumed.
- In Zhong et al.'s Figure 2 the exact run reads as going on past 0.534. The script says "got to fifty-three", from the text.
