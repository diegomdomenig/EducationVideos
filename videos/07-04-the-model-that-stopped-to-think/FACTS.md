# 7.4 · Facts

Sources were read on 2026-12-26: papers as PDFs (page numbers are those of the PDFs), OpenAI's article as its web page. No language model was trained or run.

## Read off figures, by [`experiments/read_axis.py`](experiments/read_axis.py)

Results are in [`data/charts.json`](data/charts.json).

**OpenAI's two charts** ("o1 AIME accuracy during training", "o1 AIME accuracy at test time")

- Upper axis: "pass@1 accuracy", 0 to 100, with numbers. Lower axes: "train-time compute (log scale)" and "test-time compute (log scale)". **Checked: no numbers and no unit on either lower axis.**
- There are small marks, though, 16 on each. Spaced as 2, 3 … 9, 20, 30 … 90 on a logarithmic axis, they fit to within 0.6 pixels. The marks for 1, 10 and 100 are missing. So **ratios** can be read, and nothing else can. That the marks are the usual 2 to 9 is our inference; the fit leaves little room for anything else, but OpenAI doesn't say it.
- **Checked a second time by the audit**, which found dots and marks by its own program and let the first mark be any number and the second group any multiple. Best fit on both charts: first mark 2.0, second group 10.02 times the first. Starting at 1 or 3 misses by 6 to 12 pixels.
- Laid from the first dot, the ruler's risers are 5.3, 9.1, 12.5, 12.4 and 10.5 points, and 4.5 for the rest (points between two dots lie on a straight line between them). Training: 6, 6.4, 7, 1.9, 4.5 and 6.8.

| Test time: times the first dot | 1 | 1.9 | 4.5 | 7.9 | 14.6 | 34.5 | 42.6 |
|---|---|---|---|---|---|---|---|
| Score | 20.6 | 25.2 | 36.5 | 47.3 | 58.5 | 71.5 | 74.9 |

- A straight line gives 10.5 points per doubling, worst miss 3.5. The first doubling brought about 5. 43 times is 5.4 doublings.
- Training: 33.0 to 68.7 over a range of 76 times, 5.2 points per doubling, worst miss 3.2. The 6th and 7th of the eight dots hardly rise.
- "What changes from dot to dot isn't how much the model has learned": from the chart's title and "with more time spent thinking (test-time compute)". OpenAI doesn't describe how thinking time was varied.
- Scores are accurate to about ±0.5 points.
- "Two points for every doubling": from 74 to 93 percent over 1,000 attempts, which is 9.97 doublings, gives 1.9. Those attempts start at o1's highest thinking time.

**s1, Figure 4a** (Muennighoff et al., p. 5), read by eye, about ±3% on tokens: 1,000 → 4, 2,000 → 9, 3,900 → 13, 5,300 → 15, 6,600 → 16, 7,300 → 17, 8,500 → 17 of 30. The scores land on whole thirtieths, and 50.0 / 53.3 / 56.7% also appear in Tables 1 and 4. The voice says "four thousand" for the third.

## OpenAI, *Learning to Reason with LLMs*, 12 September 2024

| Claim | Wording |
|---|---|
| Training | "Our large-scale reinforcement learning algorithm teaches the model how to think productively using its chain of thought" |
| What it learned | "It learns to recognize and correct its mistakes. It learns to break down tricky steps into simpler ones. It learns to try a different approach when the current one isn't working." |
| The exam | "AIME, an exam designed to challenge the brightest high school math students in America" |
| Scores | GPT-4o 12% (1.8/15); o1 74% (11.1/15) "with a single sample per problem", 83% (12.5/15) "with consensus among 64 samples", 93% (13.9/15) "when re-ranking 1000 samples with a learned scoring function" |
| Hidden thoughts | "after weighing multiple factors including user experience, competitive advantage, and the option to pursue the chain of thought monitoring, we have decided not to show the raw chains of thought to users"; a model-generated summary is shown |

All scores are **the maker's own**. The appendix of the article gives 9.3% for GPT-4o under "pass@1", and 74.4 and 83.3 for o1; the 12% is from the text, and the article doesn't explain the difference.

**Prices.** $15 in and $60 out per million tokens: o1-preview at launch (TechCrunch, 12 September 2024) and o1-2024-12-17 (OpenAI's model page). Hidden reasoning tokens "are billed as output tokens" (OpenAI's reasoning guide).

**The bill** is our arithmetic: 10,000 tokens × $60 per million = $0.60; × 64 = $38.40; × 1,000 = $600. **The 10,000 is assumed.** The price is that of the model sold later, applied to the scores in the article.

**Dials.** OpenAI's reasoning guide lists effort levels from "none" to "max", depending on the model.

## What isn't known, as of 26 December 2026

- OpenAI's article and the o1 system card ([arXiv:2412.16720](https://arxiv.org/abs/2412.16720)) say "large-scale reinforcement learning" and give no algorithm, reward, data amounts or compute. We read the card through a summarising tool, and about the last quarter not at all.
- Three web searches turned up no later account by OpenAI of o1's training, and no public evidence for tree search. That's an absence of findings, not a proof. s1 (p. 1) says that OpenAI "did not publicly share its methodology".
- The guesses: s1 (p. 1) lists attempts to replicate o1 with "Monte Carlo Tree Search" and "multi-agent approaches". Nathan Lambert argued against search on 4 December 2024 (*OpenAI's o1 using "search" was a PSYOP*, Interconnects). "Many people were sure" rests on these and on [`research/posttraining.md`](../../research/posttraining.md).
- o1 was switched off in OpenAI's API on 23 October 2026, o1-preview on 28 July 2025, o1-mini on 27 October 2025 (OpenAI's deprecations page).

## s1: Muennighoff et al. 2025 ([2501.19393](https://arxiv.org/abs/2501.19393)), v3

- The raspberry trace: Figure 3, p. 4. It lists "Seventh letter: 'r'", "Eighth letter: 'y'", so it dropped one r, and got 2. After "Wait": "let's re-read the question carefully", then 3, "My initial answer of 2 was incorrect due to a quick reading of the word." The figure shortens the trace. "Loses a letter" is our reading of the numbering.
- Method: the model's end of thinking is suppressed and "Wait" appended (§3, p. 4), or thinking is cut off at a limit.
- It flattens out at six times "Wait"; too much of it "can lead the model into repetitive loops" (§4.2, p. 6).
- 32 billion numbers, from Qwen2.5-32B-Instruct, trained on 1,000 examples of reasoning. First posted on 31 January 2025, after o1 (September 2024), so it needed a push that o1 had already learned to do without. Authors mostly at Stanford and the University of Washington.

## Overthinking: Chen et al. 2024 ([2412.21187](https://arxiv.org/abs/2412.21187)), v2

- "o1-like models consumed 1,953% more tokens than conventional models" on "what is the answer of 2 plus 3?" (§1, p. 2). 1,953% *more* is about 20.5 times as many.
- QwQ-32B-Preview: 901 tokens, 13 solutions, the first one right after 39 tokens (Figure 2, p. 3). Number line, apples, fingers and Roman numerals are in solutions 2, 3, 4 and 10. GPT-4o: 7 tokens. The figure prints eight of the 13 solutions; 7, 9 and 11 to 13 are left out.
- Others in Figure 1a (p. 1): o1-preview 226, o1-mini 218, DeepSeek-R1 987.
- Tencent AI Lab and Shanghai Jiao Tong University.

## Gema et al. 2025 ([2507.14417](https://arxiv.org/abs/2507.14417)), v2

- The question: Figure 1, p. 2, shortened in the voice. The answer is always 2 (§4.1, p. 5).
- **Read off Figure 3, p. 6:** Claude Opus 4 with controlled budgets and five distractors, from about 99.4 to 86.5%. With one distractor, it stayed at 100. The text says "from nearly 100% to around 85-90%".
- Table 1, p. 5, nine models on this task. Controlled budgets: 3 down (all Claude), 3 flat, 3 up. Own lengths: 7 down, 2 flat.
- DeepSeek-R1, 70 to 30% with five distractors, own lengths (p. 6). In the controlled setup this wasn't seen.
- The dots in the picture, read off the same line: 99.4, 95.7, 93.5, 91.2, 87.8 and 86.5%. The four extra distractions on screen are our own examples.
- "Drawn to numbers that don't matter": the paper says Claude models "become increasingly distracted by irrelevant information" (abstract). Why isn't settled.

## Snell et al. 2024 ([2408.03314](https://arxiv.org/abs/2408.03314)), only in the description

6 August 2024. Compared with a model about 14 times larger, extra test-time compute is often preferable on easy and intermediate questions; on the hardest, larger models win (§1).

## Corrections to the curriculum entry

- "One early reasoning model spent about 20 times as many tokens": that figure is an average over four reasoning models against ordinary ones. The single model in the paper's example used 901 tokens against 7.
- "Easy questions can get worse" isn't in the three sources of the entry. We added Gema et al. for it.
- The key visual with 100, 1,000 and 10,000 tokens is replaced by published data: s1's raspberry trace, and its exam at 1,000 to 8,500 tokens.
- "A horizontal axis without numbers" still has marks on it, so ratios can be read.

## Not checked

- That o1's thinking time was varied by a budget, a setting or otherwise. OpenAI doesn't say.
- How long o1's attempts were.
- The next video's recipe (January 2025) is sourced in 7.5.
