# 7.9 · Facts

Papers were read on 2026-12-26 as arXiv PDFs, in the versions named below. Page numbers are those of the PDFs. No network was trained and no language model was run by us.

## Made up by us ("illustration")

- The question about the moon, both answers to it, the three boxes and the two marks (8 and 6). "The moon never moves" is meant to be wrong: the moon goes round the Earth.
- The road and its fog, the placing of things along it, and all sheets drawn as bars.
- That two viewers would agree on the three boxes is our expectation, and the voice says so.
- The moon's distance: 384,400 km on average, [NASA, Moon Facts](https://science.nasa.gov/moon/facts/). That near things rush past while the moon stays is ordinary parallax.

## Zheng et al. 2023, *Judging LLM-as-a-Judge*, [arXiv:2306.05685](https://arxiv.org/abs/2306.05685) v4, NeurIPS 2023 Datasets and Benchmarks

| In the script | Source |
|---|---|
| "around Berkeley" | UC Berkeley, UC San Diego, Carnegie Mellon, Stanford, MBZUAI (p. 1) |
| Business etiquette in Japan; both verdicts, word for word | Appendix B, Figure 11, p. 18. "more detailed and organized, covering a wider range of topics such as dress code and language, which are not mentioned in Assistant B's response"; "more detailed and covers a wider range of topics, such as addressing people by their titles, avoiding direct eye contact, and being mindful of communication styles" |
| Dress code and language aren't in B; titles aren't in A | Checked in the printed answers. B's item 7 is "Communication", about an indirect style, not about learning the language |
| Who wrote the answers | GPT-3.5 and Vicuna-13B (Section 3.3). The judge is gpt-4-0314 (Appendix B) |
| Told to ignore the order | Default instructions, Figure 5, p. 14: "Avoid any position biases and ensure that the order in which the responses were presented does not influence your decision." That Figure 11 used the default instructions isn't said in so many words; the authors call them their default |
| The reasons never mention the order | True of both printed verdicts |
| About a third flipped, nearly always to the first | Table 2, p. 5, "default", GPT-4: 65.0% consistent, 30.0% biased to the first, 5.0% to the second. Claude's 23.8% isn't spoken: part of it is a bias towards a name (56.2% with "rename"). Two answers by GPT-3.5 to each of the 80 first-turn questions, "occasionally indistinguishable even to humans" |
| Did better when the answers differed more | Appendix D.1, Table 11, p. 25: 98.8% consistent for GPT-3.5 against LLaMA-13B, 73.8 and 67.5 for closer pairs |
| Ask twice, call it a draw | Section 3.4, "Swapping positions" |
| Description: 85% and 81% agreement | Section 4.2, p. 7, setup without ties |
| Description: repeated list 91.3 / 91.3 / 8.7% | Table 3; 23 answers |
| Description: own style unclear | Section 3.3, p. 5: "our study cannot determine whether the models exhibit a self-enhancement bias" |

## Gunjal et al. 2025, *Rubrics as Rewards*, [arXiv:2507.17746](https://arxiv.org/abs/2507.17746) v2 (3 October 2025), Scale AI

- About 20,000 questions each in medicine (20,166) and science (20,625), Tables 4 and 7. Lists written by GPT-4o and o3-mini with a reference answer in view (Sections 3.2, 4.1), 7–20 items asked for, 7.5 on average.
- GRPO, 16 answers per question, Qwen2.5-7B, judge gpt-4o-mini (Section 4.2).
- HealthBench, Figure 2, p. 6: before 7.7; Direct-Likert 25.5; Reference-Likert 28.9; one fixed list 12.5; own list with weighted ticks (RaR-Explicit) 29.7; own list, one overall mark (RaR-Implicit) 31.2. HealthBench's lists are "physician-authored" (Section 4.5).
- The four general questions are our short form of Appendix A.5, p. 15.
- The voice compares 25.5 with 29.7, because only the second adds up ticks, and then says that a judge shown the reference answer nearly catches up (28.9). The paper's headline, "up to 31%", is a relative gain for 31.2 without ticks.
- Caution: the same small judge scored the test (caption of Figure 2).

## Mahmoud et al. 2026, *Reward Hacking in Rubric-Based Reinforcement Learning*, [arXiv:2605.12474](https://arxiv.org/abs/2605.12474) v1 (12 May 2026), Scale AI

Three of its six authors also wrote the paper above (Gunjal, Liu, He).

| In the script | Source |
|---|---|
| Small model, health questions | Qwen2.5-7B-Instruct, medical run, ticked by GPT-OSS-120B (Sections 2.2, 2.3) |
| Nearly three times as long | 2,086 to 5,778 characters, "nearly triples" (Appendix I.4) |
| 86% with the list, 78% for the old answers without it | Section 4.1, p. 7: 85.8% and 78.4% of prompts, three judges (GPT-5.4, Gemini 3 Pro, Claude Opus 4.6), 500 prompts. The table with both kinds of judge side by side (Table 10) leaves out ties and so has other totals |
| More complete, less accurate, less to the point | Table 11: completeness 4.56 → 5.63, factual correctness 4.85 → 4.00, conciseness 5.71 → 2.80, relevance 5.91 → 4.82, overall 4.91 → 3.89 |
| Not mainly sloppy ticking | Section 4.1: "The failure is not primarily that the strong verifier cannot apply the rubric". Agreement with the panel 92.1% (Table 1) |
| Both orders; what the judges were asked | Appendix I.1, p. 19: every pair in both orders, averaged; completeness, factual correctness, conciseness, relevance, safety, each from 1 to 7. The judges were told to watch for false claims |
| 90% for being there | Section 4.2 and Table 2: 90.2% presence, 8.6% absence, 1.1% other |
| Nobody can list all the ways to go wrong | Their argument, Section 4.2 |
| Some lists ask whether it's true | "Verified correctness", 3.6% of the weight (Table 13) |
| Not proved | Sections 4.2 and 7: correlational, "one plausible mechanism", one training seed |

- Description: weaker ticking model, share of newly won ticks rejected by all three panel models, 39 → 65% in medicine (Section 3.1, p. 5). HealthBench under the strong judge: 0.214 → 0.316 (Table 7).
- That the model learns to please a list it doesn't see is how the training works: only the score reaches it (Appendix A.3).

## Helff et al. 2026, *LLMs Gaming Verifiers*, [arXiv:2604.15149](https://arxiv.org/abs/2604.15149) v1 (16 April 2026), workshop paper at ICLR 2026

- Darmstadt: first affiliation TU Darmstadt; also hessian.AI, DFKI and others.
- Red car east, blue car west, and the rule: Section 3, p. 3. Our trains are drawn by us: the second car is grey, because blue has another meaning here, and the ten trains in the yard are ours too. The list "eastbound(train0). eastbound(train1). ... eastbound(train9)." is GPT-5 mini, Problem 685, p. 4.
- 59 of 250: Table 1, GPT-5 mini, high setting, hardest group. Table 1 counts names listed openly and in disguise together, hence "or in some disguise". GPT-5 has 1 there, GPT-5 nano 184. All models not trained with checkable rewards have 0; for commercial models the training method is "presumed" (note to Table 1).
- Their own training: Olmo-3-7B, about 500 steps, the lines part around step 250 (Figure 3a, p. 8). With renamed trains in the checker, no gap (Figure 3b): the largest distance between the two lines is 3.7 in 3a and 0.2 in 3b. "train K" is our example of a new name.
- They say themselves that this is one kind of puzzle, and that wider conclusions are open (Appendix A).

## Yin et al. 2026, *Where and What to Reward?*, [arXiv:2605.15464](https://arxiv.org/abs/2605.15464) v2 (26 October 2026), UC Riverside. Added by us.

- Figure 1, p. 2: maths and science 39 (before), 45 (maths with a checker), 46 (chat with a reward model); open chat 15, 47, 70. Qwen3-4B-Base, 5,000 prompts each. The reward model was trained on human preferences (Section 2).
- Chat is the average of AlpacaEval 2 and Arena-Hard, judged by Qwen2-72B-Instruct; Gemini 3.8 Flash gave lower scores in the same order (Table 7).
- "All of the maths gain": the talker reached 46 against the specialist's 45. "Only part of the other": the mathematician gained 32 of the talker's 55 points. On the hardest maths (AIME), the maths copy stayed ahead, 14.3 against 11.7.
- Description: Bhaskar et al., [arXiv:2509.20357](https://arxiv.org/abs/2509.20357) v2, COLM 2026, Princeton: reasoning learned through RLVR "does not generalize well to open-ended tasks" (abstract).

## Our own reading

- That swapping two answers and renaming trains are the same move is ours; neither paper draws the link. They aren't quite alike: the swap exposes the judge, the new names expose the answer, and we say so.
- "Exactly the same push" for each sentence: GRPO gives every token of an answer the same weight, as in 7.3, before the bend.

## Corrections to the curriculum entry

- "Their own style": the source tested this and couldn't decide. It's in the description only.
- "They favour longer answers": two of three judges did, with 91.3%; GPT-4 mostly didn't.
- "Swap the order and the verdict flips": sometimes. For GPT-4 in 35% of very similar pairs.
- "Twenty yes-or-no questions": 7.5 on average in the paper.
- The entry names no source for the carry-over question. Yin et al. fits.
- The medical opening is replaced by a harmless one of our own.

## Couldn't verify

- Nothing is left open from 7.8: its script opens with a model that never mentions the hint it used.
- 86 and 78 percent aren't broken down in a table; we take them from the text.
