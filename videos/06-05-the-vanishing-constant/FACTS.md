# 6.5 · Facts

Papers were read on 2026-12-26 as arXiv PDFs, in the latest version. Page numbers are those of the PDFs. No language model was trained.

## Our own numbers, computed by [`experiments/balance.py`](experiments/balance.py)

**The 7 × 8 toy is 6.2's** (56: 60%, flattery 5%, wrong 35%; points 1, 2, 0; β = 1). It's invented there and here. The script checks its results against 6.2's `data/leash.json`.

| | Start | Product | New | New ÷ start | Steps of e | Points | Missing |
|---|---|---|---|---|---|---|---|
| 56 | 60 | 163.1 | 69.4 | 1.157 | 0.145 | 1 | 0.855 |
| Flattery | 5 | 36.9 | 15.7 | 3.144 | 1.145 | 2 | 0.855 |
| Wrong | 35 | 35 | 14.9 | 0.425 | −0.855 | 0 | 0.855 |

- **The crate:** the products add up to 235.0, and ln 2.350 = 0.8546. It's the same number as 6.2's "all worths equal, 0.8546 at β = 1". At another β, a step is worth β points and the crate is β × ln(sum): 1.00 at β = 0.514, 1.42 at β = 0.2. The gap between flattery and 56 is one point at every β.
- **The balance:** 1.145 − 0.145 = 1. One point is e to 1, or 73.1 in 100. The voice doesn't give that share. If votes come in at that rate, small pushes from 6.1's rule bring the gap from 0 to 1.000.
- **"Enormous" is the picture, not the number.** β × ln(sum) is always between the lowest and the highest points. What's enormous is the sum's length. The description says so, and the voice never calls the number large.
- **Every possible answer:** GPT-2 has 50,257 pieces (also used in Part 2). Answers of exactly 3, 4 and 5 pieces: 1.27 × 10¹⁴, 6.38 × 10¹⁸, 3.21 × 10²³. At a million a second: 4.02 years, 202,000 years, 1.02 × 10¹⁰ years. The speed is a supposition ("suppose"). "Hundreds of pieces" for a proper answer is general knowledge.
- **The illustration in section 6:** start 50, 40, 10. One shared knob with settings 1 ("56."), 0 ("Maybe 56?") and 2 ("Definitely 54!"). DPO's loss on the single pair, β = 1, plain gradient descent, until the winner has gained a factor of 10 on the loser. End: 32.5, 2.6, 64.9. No randomness. "56." first rises to 55.6% (at a factor of 2), then falls. If each answer had its own knob, the same gap would end at 87.5, 7.0, 5.5, and the winner always rises.
- **Its limits:** at a gap of 4 to 1, "56." is back at exactly 50%, and it's never below that earlier. With the third answer starting at 1.1%, "56." rises from 55 to 78%. Hence the voice's "two answers that are very alike, and a third one waiting to profit".
- **Is it typical?** 20,000 random toys: 20 answers with random traits, one pair, the same gap. With 10 traits, the winner becomes rarer in 78% if the two are nearly the same (cosine 0.95), 6% at 0.8, about 0% at 0.5 and 0. With 50 traits, it's 3% at 0.95 and about 0% below. So the share depends on the size of the toy, and we don't quote it. What holds in both is that it needs answers that are alike, and that the winner usually rises when they differ. This is a linear model of our own, not a result about language models.

## Rafailov et al. 2023 ([2305.18290](https://arxiv.org/abs/2305.18290)), v3 read

| Claim | Source |
|---|---|
| May 2023; six authors at Stanford | v1 dated 29 May 2023. Rafailov, Sharma, Mitchell, Ermon, Manning, Finn, all with a Stanford affiliation, Ermon also CZ Biohub (p. 1). NeurIPS 2023 |
| "the partition function cancels" | §4, p. 4, after equation 5, word for word. The sentence before starts "Fortunately, the Bradley-Terry model depends only on the difference of rewards between two completions" |
| "Your Language Model is Secretly a Reward Model" | subtitle, p. 1; also the title of §5.1 |
| Rafael Rafailov derived it | Author Contributions, p. 15: "RR […] derived the DPO objective" |
| The heart of it fits on one page | p. 4 has equations 4 to 7. Proofs are in appendix A. The formula for the best policy isn't theirs; they cite earlier work |
| Several models, a loop | §1, p. 2: RLHF involves "training multiple LMs and sampling from the LM policy in the loop of training". "Thousands of times" is general knowledge |
| The total is out of reach | §4, p. 4: "it is still expensive to estimate the partition function Z(x) […] which makes this representation hard to utilize in practice". So estimating is possible but expensive. The voice says that nobody will ever *add up* the total |
| The push | §4, p. 5: the gradient is weighted by σ(r̂(loser) − r̂(winner)), which is 6.1's rule |
| Preferred 58 times in a hundred | §6.4, table 2, p. 10: human win 58%, DPO at temperature 0.25 against PPO at 0. Table 2 says 272 "respondents", but appendix D.3 (p. 27) has 150 sampled comparisons with two raters each, and ties left out, so these are about 272 judgements. Summaries of Reddit posts, GPT-J, 6B. Raters: 24 volunteers counted (25, one excluded), mostly Stanford students, recent graduates or visitors (p. 27). "A small test of the team's own". With GPT-4 as judge, against human summaries: about 61% for DPO, 57% for PPO (p. 9) |

## Razin et al. 2024 ([2410.08847](https://arxiv.org/abs/2410.08847)), v4 read, ICLR 2025

| Claim | Source |
|---|---|
| Princeton | p. 1, all six authors |
| What was trained | §6.1, p. 9: Llama-3-8B-Instruct and Gemma-2B-IT, with DPO, on unsafe prompts from SORRY-Bench. The model writes two answers per prompt; a classifier labels them; a refusal is preferred to a non-refusal, and a reward model breaks ties |
| "most of the time, both of them were refusals" | §6.2, p. 9: over 70% of prompts. Figure 4, p. 10, for Llama: 262 of 370 (71%) two refusals, 35 one of each, 73 two non-refusals. The groups were checked by the positions of the labels in the PDF |
| 74 to 33 | §6.2, p. 9: 74.4% to 33.4% **on the training prompts**, "similar drops occur over the test sets". Gemma: 80.5% to 54.8%. The 33.4 is a mean of three runs, with an error bar of roughly 26 to 46 read off Figure 3 |
| With the least similar pairs it went up, to almost a hundred | §6.3 and Figure 3, p. 10: the 5% of samples with the lowest length-normalised CHES score. The height, about 100, is **read off the figure**. Preferred answers still lost likelihood there (table 16, p. 43: −27.7), so the refusals just moved to other refusals |
| "alike" as the cause | abstract and §4: preferences with similar hidden embeddings. The knob is our simplification of theorem 1 |

## The loop or not

| Claim | Source |
|---|---|
| Xu et al. 2024 ([2404.10719](https://arxiv.org/abs/2404.10719)): Tsinghua | p. 1: first author and both corresponding authors at Tsinghua; also OpenPsi and Shanghai Qi Zhi Institute. "A team around Tsinghua University" |
| The tuned loop beat plain DPO each time | tables 2, 4, 5, 6, 8. In GPT-4's direct comparison 42 to 30, with 28 ties (table 5). **Not true of iterative DPO on one measure:** its safety rate was 99.9% against 99.5% (table 6). Hence "plain" |
| 15, 22, nothing | table 8, p. 8, CodeContests test set, 10@1k, Code Llama 34B: 15.2% before, 22.4% PPO, 0.0% DPO. Iterative DPO, with fresh pairs, 3.2%, the "three percent" of the voice |
| "Any model is the best one for some judge" | Rafailov et al., §4, p. 4: the key insight, from equations 4 and 5. For any π, the judge r = β log(π/π₀) makes it the best on the leash |
| "ready-made pairs" | p. 8: "the correct and incorrect codes provided by the dataset". PPO was rewarded with the real tests, so its judge wasn't a guess |
| Meta, Llama 3 ([2407.21783](https://arxiv.org/abs/2407.21783), July 2024) | §4.1.4, p. 16: "found that DPO required less compute for large-scale models and performed better, especially on instruction following benchmarks". Fresh pairs: "the most recent batches of preference data collected using the best performing models from the previous alignment rounds". No numbers are given for the comparison |
| "Changed it a little, to keep the winners from sinking" | the same page: "We add an additional negative log-likelihood (NLL) loss term with a scaling coefficient of 0.2 on the chosen sequences", which helps by "preventing the decrease of log probability of chosen responses". P. 43, on safety: "crafting response pairs to be nearly orthogonal in an embedding space is particularly effective", which agrees with Razin et al. |
| Tülu 3 ([2411.15124](https://arxiv.org/abs/2411.15124), November 2024), not named in the voice | abstract, p. 1, and §6.4, p. 35: supervised training, then DPO, then RL with verifiable rewards, starting from the best DPO models. From the Allen Institute for AI and the University of Washington |

## Corrections to the curriculum entry

- "A group at Stanford […] noticed that the difficult part cancels": the paper gives the derivation and says who did it, but not how it was found. The voice claims no more.
- "What aged: the idea that it would replace RL": we found no such claim in the paper, which offers a way to train "without reinforcement learning". The voice only says that DPO didn't put an end to the loop.
- "Cheap enough for almost anyone": the paper says that it "meaningfully reduces the barrier" (p. 10). The voice says "far simpler", and cites Meta on computing.
- "The model never sees its own mistakes": true for a fixed stack of pairs. Iterative DPO, and Llama 3's rounds, use fresh answers.
- "It refused less": true, and mostly because the pairs were two refusals. With clearly different pairs it refused more.

## Our reading, or not checked

- "This is where the loop comes in" is our way of putting it. The paper says that the objective isn't differentiable and is therefore usually optimised with RL.
- That the loop would catch "Definitely 54!" assumes a judge who knows the answer.
- "Still argued about" is our summary of two reports that disagree, on different tasks, models and data.
- 6.2 and 6.1 were being animated at the same time. If 6.2's numbers or bar machine change, sections 1 and 3 must follow.
