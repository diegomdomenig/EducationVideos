# 7.2 · Facts

Papers were read on 2026-12-26 as arXiv PDFs. Page numbers are those of the PDFs. No network was trained and no language model was run.

## The votes, computed by [`experiments/votes.py`](experiments/votes.py)

**The rules**

1. A question is a list of chances: 40% for the right answer, and 60% spread evenly over m wrong ones.
2. Forty tries are independent draws. Each is one vote. The answer with the most votes wins.
3. **A tie for first place is settled by lot** among the tied answers. The other two columns show what happens if a tie counts as lost or as won.

| Mistakes spread over | Tie by lot (used) | Tie lost | Tie won |
|---|---|---|---|
| 6 answers | **99.08%** | 98.78 | 99.40 |
| 3 | **89.00%** | 86.98 | 91.11 |
| 2 | **65.74%** | 62.29 | 69.19 |
| 1 | **10.21%** | 7.44 | 12.98 |

The curriculum entry's 99, 89, 66 and 10 are right, with ties settled by lot. The values are exact sums over all outcomes, and 20,000 simulated votes agree (99.1, 88.8, 66.2, 10.3).

By number of votes (section 4), tie by lot:

| Votes | 1 | 3 | 5 | 10 | 20 | 40 | 70 | 100 |
|---|---|---|---|---|---|---|---|---|
| Six wrong answers | 40.0 | 47.2 | 59.6 | 76.5 | 92.0 | 99.1 | 99.97 | 100.0 |
| One wrong answer | 40.0 | 35.2 | 31.7 | 26.7 | 18.6 | 10.2 | 4.6 | 2.2 |

**What's shown on screen** is in [`data/votes.json`](data/votes.json): one vote of forty tries for each question, and a wall of a hundred. The seeds (18 and 49) were **picked to be typical**: exactly 16 right of 40 in the first vote, and 99 and 10 wins in the hundred, as the exact chances say. Other seeds give a few wins more or less. The voice names the exact odds ("about one time in a hundred", "about ten of them"), not the draw.

**Fresh tries, not a fixed sixteen.** All these chances are for forty fresh tries each time, so the number of right ones varies too, and the picture in section 4 shows that. If exactly sixteen were right every time, the vote would win 100, 99.8, 89.5 and 0% instead. The flickering piles in section 4 are simulated draws, and the needle shows the exact chance.

## The two questions (ours, "illustration")

- **The pears:** 9 × 14 = 126, 126 − 17 = 109, 109 × 3 = **327**. The six wrong answers, each a slip that a person or a model could make: 378 (bad pears forgotten), 357 (119 instead of 109), 361 (378 − 17, bad pears taken off the money), 109 (stopped before the price), 297 (116 instead of 126 at the start), 317 (a carry lost at the end).
- Votes in the draw on screen: 327 has 16, and the wrong ones have 5, 5, 4, 4, 3, 3, which makes 24.
- **The hill:** 30 km at 10 km/h is 3 hours, 30 km at 30 km/h is 1 hour, 60 km in 4 hours is **15 km/h**. The length of the road cancels. The tempting answer is the mean of the speeds, 20.
- That a model gets either right 40% of the time is **made up**, and so is the spread of its mistakes. That every wrong try says 20 is our simplification, and the voice says "I've let".

## Wang et al., *Self-Consistency*, [arXiv:2203.11171](https://arxiv.org/abs/2203.11171), ICLR 2023

- Google Research, Brain Team (p. 1). First posted in March 2022.
- GSM8K, PaLM-540B: 56.5% with chain-of-thought prompting and greedy decoding, **74.4%** with 40 sampled answers and a majority vote (Table 2, p. 5; "averaged over 10 runs, where we sampled 40 outputs", Section 3.2). "No additional training" is from Section 1, p. 2.
- "A single answer" in the voice is the greedy one, the likeliest word every time. It isn't the average of one sampled try. The description says so.
- The question on the card is the example of Figure 1. Its greedy answer there is $14, which is wrong, and the sampled ones are $18, $26 and $18.
- Their own reason (Section 2, p. 2) is a hypothesis: "correct reasoning processes, even if they are diverse, tend to have greater agreement in their final answer than incorrect processes".

## Brown et al., *Large Language Monkeys*, [arXiv:2407.21787](https://arxiv.org/abs/2407.21787)

- Stanford, University of Oxford, Google DeepMind (p. 1). Posted in July 2024.
- 128 random problems from the MATH test set, 10,000 independent samples each (Section 2, p. 4; Section 2.1). The model in sections 5 and 6 is Llama-3-8B-Instruct.
- **The skyline** (section 5) is Figure 8, p. 11, second panel, read from the picture by [`experiments/sorted_questions.py`](experiments/sorted_questions.py) into [`data/sorted_questions.json`](data/sorted_questions.json). Two checks: the vote is right on 53 of 128, which is 41.4% (the text says 41.41), and the mean height is 26.8% (Figure 7 starts at 26.8 to 27.0).
- **The four neighbours:** heights of 39.3, 39.6, 39.8 and 40.0%, coloured right, right, wrong, wrong. They stand side by side, and the reading is good to about 0.2 points. Which problems they are isn't said, so nothing is claimed about their mistakes.
- Above 41% every question is won by the vote. From 10 to 41%, 19 are won and 19 lost. The lowest one won has 9.1%.
- **Coverage and vote** (section 6) are Figure 7, p. 10, third panel, read from the PDF's lines by [`experiments/coverage.py`](experiments/coverage.py) into [`data/coverage.json`](data/coverage.json). Coverage: 27.0% at 1 try, 82.9% at 100, 98.4% at 10,000. The text gives 82.9% and 98.44% (p. 3). Majority vote: 40.6% at 100, 41.5% at 10,000.
- The text's "40.50% to 41.41%" (p. 3) is for the best-gaining of three ways of picking, without saying which. The plain vote's line agrees with it to about 0.1 points, so the voice says "about forty" and the screen shows 40 and 41.
- **The ready-made grader** (section 7) is the line "Reward Model + Best-of-N" of the same panel: 35.0% at 100 tries and 31.2% at 10,000, below the vote from about ten tries on.
- "Coverage" is their word: "the fraction of problems that are solved by any generated sample" (abstract). Scale the picture to it: 126 of 128 questions.
- **Lucky guesses:** they read 105 reasonings that led to the right answer, on GSM8K (the easier collection), and 96 were correct (Table 2, p. 10: 11 + 27 + 28 + 30). "Over 90%" is their wording. It hasn't been checked for MATH.
- **Bugs:** SWE-bench Lite, real GitHub issues, DeepSeek-Coder-V2-Instruct: 15.9% with one try, 56% with 250 (abstract; Section 2.1, p. 5). Solved means that the unit tests pass. 11.3% of the problems had unreliable tests (Section 4.2.1, p. 11).

## Lightman et al., *Let's Verify Step by Step*, [arXiv:2305.20050](https://arxiv.org/abs/2305.20050)

- OpenAI, 31 May 2023. 800,000 step labels over 75,000 solutions to 12,000 problems (Section 2.4, p. 4). Labels were positive, negative or neutral; the voice leaves out neutral, and the description says so. People marked only up to the first wrong step (Section 2.6, p. 6).
- Best of 1,860 solutions per problem, 500 MATH problems: majority vote 69.6, outcome-trained grader 72.4, step-trained grader **78.2** (Figure 3, p. 7). The generator is based on GPT-4 (Section 2.2), hence "a much stronger model". The two graders had different training data (Section 3), and Section 4 repeats the comparison on equal terms at a small scale.

## Snell et al., [arXiv:2408.03314](https://arxiv.org/abs/2408.03314)

- UC Berkeley and Google DeepMind, August 2024. Beam search against best-of-N, both with a step grader: "with smaller generation budgets, beam search significantly outperforms best-of-N. However, as the budget is scaled up, these improvements greatly diminish" (Section 5.3, p. 9).
- The cause is the authors' reading. The voice states the general rule from 6.3 and doesn't claim more: "The diminishing returns from search are likely due to exploitation of the PRM's predictions" (p. 9).
- The same section says that on harder questions (levels 3 and 4) search stays ahead. The voice speaks of the average only, and the description adds the harder ones.
- "Often it ended up behind": they write that beam search ends up "often underperforming the best-of-N baseline" (Section 5.3, p. 9). The two lines on screen are from Figure 3, left, read by [`experiments/search.py`](experiments/search.py) into [`data/search.json`](data/search.json).
- "You've seen this before" points to 6.3.

## Couldn't verify, or our own judgement

- "In 2023 it looked like an obvious next move" is the curriculum's judgement. Support: *Tree of Thoughts* (Yao et al. 2023), cited by Snell et al. as reference 48. We haven't read it for this video.
- MATH consists of competition problems according to the abstract of its paper, [arXiv:2103.03874](https://arxiv.org/abs/2103.03874), and GSM8K of school problems according to Brown et al. (Section 2). So both are verified.
- The paths, slips and paragraphs of working on screen are drawings, not model output.

## Corrections to the curriculum entry

- The four numbers of the worked example are right. It should say that ties are settled by lot.
- "A histogram of real sampled answers" is replaced by simulated draws labelled "illustration", plus the real skyline of Figure 8.
