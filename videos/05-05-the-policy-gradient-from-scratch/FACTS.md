# 5.5 · Facts

Sources were read on 2026-12-26. No network was trained.

## Three answers, computed by [`experiments/arrows.py`](experiments/arrows.py)

- After 5 × 3 there are 15 and 7 left: + gives 22, − gives 8, × gives 105 (leaves 7, 8, 9 of the tree, see [5.4's facts](../05-04-sample-check-keep/FACTS.md)).
- **Our choices:** starting chances 20, 50, 30%; scores 1, ½, 0. The rule "½ for coming fairly close" (8 is 14 away from 22, 105 is 83 away) is made up for this toy.
- Three weights, one per answer, softmax with powers of e.

| Claim | Number |
|---|---|
| Average score | 0.2 × 1 + 0.5 × ½ + 0.3 × 0 = 0.45 |
| Weight of + up by 0.01 | chances 20.16, 49.90, 29.94%; average 0.4511; slope 0.110 |
| Same throw, other answer | 0.221% of throws, 1 in 453. Both borders that move (+/− by 0.16 points, −/× by 0.06) change the score by exactly +½ |
| Slope of a chance, as an arrow over the three weights | chance × (corner − point). So it reaches 20%, 50%, 30% of the way to its corner |
| Slope of the log | corner − point: (0.8, −0.5, −0.3), (−0.2, 0.5, −0.3), (−0.2, −0.5, 0.7) |
| True gradient of the average | (0.11, 0.025, −0.135) for (22, 8, 105); checked by nudging |
| Average of undivided arrows | (0.007, 0.0425, −0.0495) |

**The average of sampled pulls.** Distance from the true arrow, as a share of its length, over 20,000 runs:

| Throws | 1 | 10 | 100 | 1,000 |
|---|---|---|---|---|
| Median | 175% | 56% | 18% | 5.8% |
| One run in ten is above | 502% | 134% | 42% | 13.5% |
| The run shown (seed 936) | 175% | 56% | 16% | 5.7% |

The run shown is the one closest to the medians among those of the first 3,000 seeds that start with an 8, so it was picked for being typical.

**The walks**, 1,000 fresh samples a step, step size 0.5, seed 0. Chance of 22 / 8 / 105 in %:

| Step | 0 | 10 | 25 | 50 | 100 | 400 |
|---|---|---|---|---|---|---|
| Divided | 20 / 50 / 30 | 36 / 48 / 16 | 73 / 20 / 6 | 92 / 6 / 2 | 97 / 2 / 1 | 99.4 / 0.4 / 0.2 |
| Undivided | 20 / 50 / 30 | 19 / 59 / 22 | 14 / 73 / 13 | 7 / 88 / 6 | 2 / 96 / 2 | 0.4 / 99.2 / 0.4 |

The undivided walk ends at 8 only from some starts: with 8 at 50%, it ends at 22 once 22 starts at 28% or more, and also from equal chances, or from our start if 8 scores 0.2. The voice says "starting from here".

Over 50 seeds the chance of 22 after 400 steps is 0.994 to 0.995 divided, and 0.004 undivided.

**Layout of the triangle, for reuse in 5.6:** equilateral, 22 at the top, 8 lower left, 105 lower right. Position = the chances as weights of the corners, and a change (a, b, c) of the three weights is drawn as a × corner 22 + b × corner 8 + c × corner 105 (it adds up to zero). Scene 6 enlarges everything round the point 2.3 times.

**What an arrow is.** It lives in the space of the weights. The point moves by (chance × (own change − average change)), which is a slightly different direction (12° off for 22, 4° for 8, 11° for 105, 13° for the best turn, by the auditor's calculation), but always raises the chance of the arrow's answer.

**The tree by policy gradient.** Nine weights for the first move, three after each of them, score 1 or 0, 27 fresh attempts a step, step size 0.5, seed 0: chance of the winning path 3.7% at the start, 4.2 after 10 steps, 7.7 after 25, 52.1 after 50, 93.1 after 100, 98.7 after 300. Ten seeds after 100 steps: 91 to 94%. One score trains both moves.

**A sum over tokens.** On the tree: log2(9) + log2(3) = 3.17 + 1.58 = 4.75 bits = log2(27).

## When it equals 5.4's loop, and when not

- **Same:** scores 0 and 1, the same samples, one small step. The policy gradient is the average over all samples of score × slope of log; fine-tuning on the winners is the average over the winners of the slope of log. Checked: the same direction, and the lengths differ by the share of winners.
- **Not the same:** several steps on one batch, or old wins kept (5.4's tree keeps all of them plus one copy of each path, and moves the chances directly); scores other than 0 and 1.

## Sources

| Claim | Source |
|---|---|
| The rule: step size × score × slope of log chance; the average lies along the gradient | Williams 1992, §4, p. 5 of the author's PDF (journal pp. 229–256): "eᵢⱼ = ∂ ln gᵢ/∂wᵢⱼ", Theorem 1; p. 6: "an unbiased estimate" |
| The acronym | same, p. 5, word for word. "Offset reinforcement" is the score minus a baseline |
| One score at the end, terms added over the steps | same, §5, p. 8, equation 11 and Theorem 2 |
| Scores of 0 and 1 give an older rule, "linear reward-inaction" | same, p. 6 (unused in the voice) |
| "Classic version" | Sutton & Barto, 2nd ed., §13.3, p. 327: "the classical REINFORCE algorithm (Willams, 1992)" [sic]. Their notes credit Williams 1987 and 1992, so the voice doesn't say he found it in 1992 |
| Why divide by the chance | same, p. 327: otherwise "actions that are selected frequently are at an advantage (the updates will be more often in their direction) and might win out even if they do not yield the highest return" |
| Slope of log = slope ÷ chance | same, p. 327; Lambert, equation 13 |
| The log-probability of an answer is a sum; loss = −(sum of token log-probabilities × score) | Lambert, *RLHF Book*, chapter "Reinforcement Learning", equations 15 to 17 and the snippet below them |
| Williams was one of three authors who made backpropagation famous in 1986 | Rumelhart, Hinton & Williams, *Nature* 323, 533. See 1.2's facts |

## Illustrations. Label them on screen

- Pocket's strips, their chances and bricks; the ball of thousands of corners.
- The person with the ½, the pages and the shelf are pictures, not data.

## Our reading, or not checked

- That the Ronald J. Williams of 1986 and 1992 is the same person isn't on the pages we read; the auditor confirmed it in his Wikipedia biography.
- "A way on from where the blame gets stuck" is our wording. His abstract says the method "can be naturally integrated with backpropagation" (p. 1).
- The ending (10 and 11 instead of 0 and 1) is the experiment of 5.6 and isn't answered here.
