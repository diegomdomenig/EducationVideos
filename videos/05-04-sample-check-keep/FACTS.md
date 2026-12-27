# 5.4 · Facts

Papers were read on 2026-12-26 as arXiv PDFs. Page numbers are those of the PDFs. No network was trained.

## The puzzle, computed by [`experiments/tree.py`](experiments/tree.py)

**The rules of counting, for 5.4 to 5.8**

1. A state is a set of numbers, starting with 3, 5, 7. A move takes two of them and one sign out of +, −, ×, and puts back the result.
2. A pair counts once: 5 × 3 and 3 × 5 are one move. Subtraction is always larger minus smaller.
3. So there are 3 pairs × 3 signs = 9 first moves, then 1 pair × 3 signs = 3 second moves, and 27 paths.
4. Paths aren't merged when they end on the same number. The 27 leaves show 17 different numbers; 1, 5, 9, 15 and 105 each appear three times.
5. "Equally likely" means that all moves of a state have the same chance: 1/9 × 1/3 = 1/27.
6. One path wins: 5 × 3 = 15, then 15 + 7 = 22. After 5 × 3 the chance is 1/3; after any other first move it's 0.
7. If smaller minus larger were a move as well, there would be 48 paths, still with only that one winner.

**The tree, exact layout (Manim units), for reuse in 5.5 to 5.8**

- Order of first moves, left to right: pairs (3,5), (3,7), (5,7), each with +, −, ×. Second moves: +, −, ×. This is also the order in [`research/toys/countdown.py`](../../research/toys/countdown.py).

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| First move | 5+3=8 | 5−3=2 | 5×3=15 | 7+3=10 | 7−3=4 | 7×3=21 | 7+5=12 | 7−5=2 | 7×5=35 |
| Left over | 7 | 7 | 7 | 5 | 5 | 5 | 3 | 3 | 3 |
| Leaves (+, −, ×) | 15, 1, 56 | 9, 5, 14 | **22**, 8, 105 | 15, 5, 50 | 9, 1, 20 | 26, 16, 105 | 15, 9, 36 | 5, 1, 6 | 38, 32, 105 |

**Using it in 5.5 to 5.8.** Everything is in [`scenes/countdown_tree.py`](scenes/countdown_tree.py), which needs only `tools/style.py`:

```python
sys.path.insert(0, str(ROOT / "videos/05-04-sample-check-keep/scenes")); from countdown_tree import *
t = Tree(); numbers, plates, tiles = t.labels(); self.add(t, numbers, plates, tiles)
self.play(t.policy(p))              # any 27 chances that add up to 1; tickets(w) gives the policy after w wins
self.play(t.to("gold", 1.))         # dials: a, grow (0 to 2), gold, dim, strands, leaves, path (lights leaf t.lit)
t.shoot(t.time, .9, leaf)           # a ball climbs to a leaf. Leaves 0 to 26, the winner is WIN = 6; nodes 0 to 8, the best is 2
t.node(2), t.leaf(6), t.on(6, 1.4)  # points to attach things to; they follow the policy
```

- Trunk 1.25 units wide, from y = −2.95 to −2.35; nodes at y = 0.05; leaves at 2.45, with their numbers at two heights above. The crown is 13.3 wide.
- Thickness is probability, on a linear scale: a branch with chance p is 1.25 p wide. An untouched twig is 0.046 (6 pixels at 1080p), an untouched branch 0.14.
- **Nothing is ever covered.** Every leaf owns a slot of a fixed gap (0.446) plus its own thickness, so the leaves move aside as one grows, up to 100%. On slopes a branch is drawn a little wider sideways to look equally thick, but never by more than about half of the gap.
- **Smallest width:** 0.032 units (4 pixels). Below a chance of about 2.6% a twig is drawn thicker than it should be, so that it doesn't vanish on a phone. A chance of 0 draws nothing.
- **Lettering, as large as two rows allow:** leaf numbers size 44 (three digits 36) in rows at y = 2.76 and 3.36; the winning 22 size 56, bold, gold, 0.10 left of its leaf so that it clears the 105. `t.numbers(secret=True)` draws it like the others until it's revealed. Moves on the nodes size 38 on plates 0.60 high; tiles 0.74 high at y = −3.3.
- **Free ground for labels:** the two lower corners, |x| from about 3 to 6.9 and y from −1.5 to −3.9. The numbers fill the frame to its top.
- White branches, gold winning leaf and path. 5.7 may colour the plates by value.

**The loop**

- A strand stands in for fine-tuning; the voice says so, and that its size is our choice. A round is 27 attempts. Every win adds one strand (ticket) to its path. Misses change nothing. After w wins the chance is (1 + w)/(27 + w), and the first move 5 × 3 has (3 + w)/(27 + w). This is the maximum-likelihood fit to one copy of every path plus all winners so far.
- If no attempt wins, the tree stays exactly as it was. That happens in (26/27)^27 = 36.1% of first rounds ("more than a third").
- With no strand on the winning leaf, there is never a win (0 in 270,000 tries in the script, and by definition).

| Round | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wins | 0 | 2 | 1 | 2 | 10 | 13 | 17 | 18 | 18 | 21 | 23 | 23 |
| Chance after it, % | 3.7 | 10.3 | 13.3 | 18.8 | 38.1 | 52.7 | 63.9 | 71.1 | 75.9 | 79.8 | 82.9 | 85.1 |

- The run shown is seed 0, the first we drew, saved in [`data/run.json`](data/run.json). First win: 9th attempt of round 2. After eight rounds: 216 attempts, 63 kept, 153 thrown away. Attempts that began with 5 × 3 and lost: 17 of the 153. Ten wins in round 5 is lucky: about five were to be expected (6 of 32 strands), and ten or more comes up about once in 50 such rounds. The voice calls it lucky.
- Mean chance over 20,000 runs: 3.7% at the start, then 7, 13, 21, 31, 42, 53, 62, 69% after eight rounds and 84% after twelve.

## STaR: Zelikman, Wu, Mu & Goodman, [arXiv:2203.14465](https://arxiv.org/abs/2203.14465), version of 20 May 2022

| Claim | Source |
|---|---|
| "A group at Stanford and Google" | p. 1: Stanford Computer Science, Google Research |
| The loop: attempt, keep those with the right answer, fine-tune, repeat | §3.1, p. 3, and Algorithm 1, p. 4 |
| "A few worked sums in front of it" | §4.1, p. 5: 10 random worked examples for each number of digits |
| "Thousands of others" | §4.1: 10,000 problems sampled in every round, out of 50,000 |
| The staircase: 1 to 5 digits, 28 rounds | Figure 4a, p. 6, the version without hints. Read off the chart: 1 digit 13% at the start, 99 after two rounds; 2 digits below 1, about 68 at round 12, 97 at 15; 3 digits about 3 at round 12, 55 at 16, 89 at 19; 4 digits 53 at 21; 5 digits 91 at 28. The lines on screen are read from the PDF's drawing commands by [`experiments/staircase.py`](experiments/staircase.py), into [`data/staircase.json`](data/staircase.json) |
| Lengths come one after the other | §4.3, p. 6: "the performance improvement is stage-wise: the model generally has poor performance on the n-digit sum until it has good performance on the (n−1)-digit sum" |
| The squirrel, its answer and its reasoning | Appendix A.5, p. 14: "The answer must be a place where a small dog would be likely to be barking. Squirrels are not small dogs. Therefore, the answer is tree (d)." The voice quotes the last two sentences and paraphrases the question. p. 13: "all the final answers are correct" |
| Blind guess right one time in five | §4.4, p. 7: about 20% by chance; about 30% with rules of thumb and no reasoning |
| 37% before, 60% with the right answers alone, 69% with the loop | Table 1, p. 7, CommonsenseQA dev set, all GPT-J: few-shot with reasoning 36.6; fine-tuned on all right answers without reasoning 60.0; STaR without hints 68.8, trained on 69.7% of the questions; with hints 72.5 |
| The version with hints | §3.2, p. 4: for questions it got wrong, the model is given the right answer and asked for a reasoning ("rationalization"). None of the numbers we show come from it |
| "Wrote down its likeliest answer, once for every question" | p. 4: "greedily decoding"; Algorithm 1: one attempt per question and round |
| "Weren't part of its training" | §4.2, p. 5: 9,741 training and 1,221 separate dev questions. The best round is reported (§4.1) |
| Rolling more freely made it worse | §5, "Temperature", p. 9: it "substantially increases the likelihood of a correct answer despite incorrect reasoning"; in arithmetic the working "diverge[s] into meaninglessness and cause[s] the model to stagnate". No figure is given; the dissolving page is our illustration |
| One attempt per question, likeliest words, each round from the original model | §3.1 and p. 4 |
| Six billion numbers | §4.1, p. 5: GPT-J |

Also there, unused: improvement ends "when the model fails to solve new problems" (§3.2, p. 4); GPT-2 "was not able to bootstrap" even in arithmetic (§6, p. 9). Word problems (Table 2, p. 8): from 3.1% to 10.1% without hints.

## Cobbe et al., OpenAI, [arXiv:2110.14168](https://arxiv.org/abs/2110.14168), version 2

Description only. A second model is trained to judge solutions, labelled by whether the final answer is right (§4.2, p. 7), which also gives "false positives" from "flawed reasoning" (same page). It doesn't fine-tune on winners in rounds, so it isn't an example of this loop.

## Illustrations. Label them on screen

- Pocket and its attempts. The five bars before "likeliest". The page of working that dissolves. The worked sums (ours, simpler than the paper's Figure 3).
- The three walls show 37, 60 and 69 of a hundred cards; which cards light up means nothing.

## Our reading, or not checked

- Why longer sums follow shorter ones ("the same working with one more line, right by luck") is our interpretation; the voice says so. The paper only describes the steps.
- That a page like the squirrel's would be kept follows from the method. The paper doesn't say whether this very page was trained on.
- STaR takes the likeliest words, so its first wins aren't rolled dice. "By luck" there means: among thousands of questions, some come out right. The voice says so in section 6.
- "A language model uses the same numbers for every puzzle" is why it can carry something over; how much it does has to be measured.
