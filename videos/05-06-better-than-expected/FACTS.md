# 5.6 · Facts

Sources were read on 2026-12-26. No network was trained. Our numbers come from [`experiments/baseline.py`](experiments/baseline.py) (NumPy, about two minutes), which writes [`data/baseline.json`](data/baseline.json).

## The tree (section 1, 3, 4)

Same set-up as in 5.5: nine weights for the first move, three after each of them, 27 fresh attempts a step, step size 0.5, 300 steps. 10,000 runs per row (seeds 0 to 9, 1,000 each). "Found" means that the path ends above 90%.

| Scores | Found 22 | Above 90% on a wrong path | Lowest and highest seed |
|---|---|---|---|
| 0 and 1 | 100% | 0 | 100, 100 |
| 10 and 11 | **31.9%** | 57.9% | 27.8, 34.0 |
| 10 and 11, average of the other attempts subtracted | 100% | 0 | 100, 100 |
| 10 and 11, average of the whole group subtracted | 100% | 0 | 100, 100 |
| 10 and 11, steps ten times smaller, 3,000 of them (1,000 runs) | 98.6% | 0.1% | 95, 100 |

- The voice says "the average of each round". Our drawn runs use the others' average, which is the strict version; the whole group's average only shortens every push by 26/27.
- The share depends on the settings. The auditor's runs: 8, 100 or 300 attempts a step give 9, 78, 99%; step size 0.2, 1 or 2 gives 43, 19, 11%; 3,000 steps 40%; a gift of 1 or 3 gives 100, 98%.
- **The wall of dots** shows our 10,000 real outcomes, in the order drawn and then sorted: gold found 22, red settled on a wrong path, grey neither.
- **The first ten runs with 10 and 11**, in the order drawn, favourite path and its chance after 300 steps (leaves counted 0 to 26, the winner is 6): **6** 1.00, 19 1.00, **6** 0.99, 11 0.99, **6** 1.00, 0 0.97, 14 0.96, 1 0.64, 15 0.99, 0 0.84. So three right and seven leaning elsewhere, of which five are above 90%.
- **The tree close up** in section 1 is the second of these: path 19, 7 + 5 = 12, then 12 − 3 = 9. Its chance after 0, 10, 20 ... 100 steps: 4, 19, 7, 19, 63, 48, 88, 96, 96, 92, 95%. (The first run happened to find 22.)
- **Groups of 8** instead of 27: 10 and 11 finds 22 in 10.5% of runs; with the others' average subtracted, in all of them.
- With 0 and 1, this tree doesn't need a baseline. The voice never says it does.

## The triangle (sections 2 to 4, 6)

Chances 20, 50, 30%, scores 1, ½, 0, layout as in [5.5's facts](../05-05-the-policy-gradient-from-scratch/FACTS.md). A pull is (score − baseline) × (corner − point).

- **The balance.** The point is the centre of mass of the corners, with the chances as weights, so chance × (corner − point) adds up to exactly zero. For the weight of 22: 0.2 × 0.8 − 0.5 × 0.2 − 0.3 × 0.2 = 0. The voice puts it as one push of 0.8 against four of 0.2.
- **The true turn** is (0.11, 0.025, −0.135) with 0, +10 or any other constant.
- **Ten throws, 1 / 5 / 4 instead of 2 / 5 / 3:** scores 0 to 1 give an arrow 0.75 times the true length, 34° off; with +10 it's 7.5 times the length, 166° off. At most one 22 in ten throws has a chance of 37.6%. The example is constructed, and the voice says "suppose".
- **The cloud:** 200 averages of 100 throws. With +10, 64 of 200 point backwards (angle to the true turn above 90°); in 20,000 repeats, 36.7%. Median length 3.9 times the true one. With the average subtracted, the same draws: 0 of 200, length 1.01. With plain scores also 0 of 200.
- **Even 1,000 throws** with +10 miss by 123% of the true length (median), and 15% point backwards. A million throws miss by 4%, so the average does come out right.
- **Scatter of one pull** (variance): 0.2126 plain, 68.03 with +10 (320 times; on the tree, at the start, 2,800 times: 0.0555 to 156.8), 0.0762 with the average subtracted. 68.03 / 0.0762 = 893, "about nine hundred times as many throws" for the same accuracy.
- In this toy, the average that's subtracted is the true one (10.45), not one estimated from the throws. On the tree it's estimated.
- **"All but stuck":** at a chance p, the arrow of that answer shrinks with 1 − p. The auditor followed 188 trees that had locked onto a wrong path after 300 steps: 40% had left it by step 3,000, and 14% had moved to 22.
- **The staggering point** (section 3): ten throws a step, scores 11, 10½, 10, step size 0.5. Of 200 runs, 47% end above 90% on 22, 34.5% on 8 and 18% on 105. Shown is the first that doesn't find 22. **The creeping point:** steps ten times smaller and 3,000 of them; 96% end on 22. Shown is seed 0.

## The best baseline

- The constant with the least total scatter is the average of the scores weighted by the squared lengths of the arrows. In our triangle: 0.469, against an average of 0.450. Scatter 0.0760 against 0.0762.
- **The average can be worse than nothing.** On the tree with the winner at 95%, the variance of one pull with scores 1 and 0 is 0.00008 without a baseline and 0.10 with the average. Two answers, scores 1 and 0, a win in 93% of attempts: variance 0.0003 without a baseline, 0.048 with the average, 0 with the best constant (0.07). For two answers, the best constant is 1 − p.
- Greensmith, Bartlett & Baxter 2004, abstract, p. 1471: "we compute the optimal baseline, and show that the popular approach of using the average reward to define the baseline can be suboptimal".
- Sutton & Barto, §2.8, p. 40: "Choosing it as the average of the rewards may not be the very best, but it is simple and works well in practice."
- What always holds: a gift added to every score raises the average by the same amount, so it drops out completely.

## The same point twice (section 5)

After subtracting the average: with wins in 1 of 27, a win keeps +0.963 and a miss −0.037; with wins in 93%, +0.07 and −0.93. This is the score that's left; the arrow it multiplies is shorter for the good model as well. 93% is the tree of 5.5 after 100 steps.

## Sources

| Claim | Source |
|---|---|
| Williams' rule already has the baseline | Williams 1992, §4, p. 5 of the author's PDF: "Δw = α (r − b) e", "b is a *reinforcement baseline*". It must not depend on the output, given the weights and the input (same paragraph); Theorem 1 then holds for every such b |
| Subtracting a number that's the same for every answer changes nothing on average | Sutton & Barto, 2nd ed., §13.4, p. 329: "the equation remains valid because the subtracted quantity is zero"; "In general, the baseline leaves the expected value of the update unchanged, but it can have a large effect on its variance" |
| What to expect depends on the situation | same, p. 329: "In some states all actions have high values and we need a high baseline" |
| The same experiment with +4 (description only) | same, §2.8, pp. 37–38 and figure 2.5: ten options with average rewards near +4; without a baseline "performance would be significantly degraded" |
| Several answers per question, each compared with the others | Kool, van Hoof & Welling 2019, as cited and written out by Ahmadian et al., §2.3, p. 6 |
| "A group at Cohere", 2024 | Ahmadian et al., [arXiv:2402.14740](https://arxiv.org/abs/2402.14740), p. 1: Cohere For AI and Cohere |
| 71 and 78% (74 on screen) | same, Table 1, p. 12, column TL;DR (Pythia-6.9B): REINFORCE with baseline 70.7, RLOO k=2 74.2, k=4 77.9 |
| One running average over all questions | same, equation 8, p. 6: "the moving average of all rewards throughout training" |
| Summaries of posts, judged by a language model against a reference | same, §4: TL;DR Summarize, 1,000 test samples, GPT-4 "as a proxy for human evaluation", "against reference SFT completions" |
| More answers are more work | same, p. 6: "comes at a cost of increased sampling time" |

- The scores in that paper come from a reward model, not from a checker; the voice says so. Its other datasets: HH (Pythia) 37.9, 47.6, 43.7, where two answers did better than four; HH (Llama) 55.3, 62.2, 64.1.

## Illustrations. Label them on screen

- The eight answers of section 7 (2 of 8, 8 of 8, 0 of 8), the wall of questions, and the strip of a thousand tiles.

## Not checked, and our reading

- **Kool et al. 2019 couldn't be opened** (OpenReview refused us), so we only use what Ahmadian et al. write about it. It's named in the description, not in the voice.
- "The gift made that luck much louder" is our wording for the 320 or 2,800 times larger variance.
- Ahmadian et al. vary the number of answers and the kind of average at the same time, and name both as sources of the gain (§2.3, p. 6). The voice says so. There is no run without any baseline: their "Vanilla PG" (70.4) has a learned one.
