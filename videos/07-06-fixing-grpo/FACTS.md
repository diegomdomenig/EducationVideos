# 7.6 · Facts

Papers were read on 2026-12-26 as arXiv PDFs; page numbers are those of the PDFs. No network was trained.

## Read out of a figure, by [`experiments/read_figure.py`](experiments/read_figure.py), saved in [`data/lengths.csv`](data/lengths.csv)

Liu et al., *Understanding R1-Zero-Like Training*, [arXiv:2503.20783v2](https://arxiv.org/abs/2503.20783), Figure 5, p. 7. The curves are vector lines, so the values are good to about one percent.

| Step | Wrong, GRPO | Wrong, both divisions removed | Right, GRPO | Right, removed | Score, GRPO | Score, removed |
|---|---|---|---|---|---|---|
| 0 | 960 | 960 | 154 | 154 | 1.5 | 1.5 |
| 32 | 1,543 | 1,265 | 400 | 390 | 23.1 | 22.6 |
| 144 | **1,980** | **959** | **445** | 431 | **23.0** | **22.8** |

- Lengths on the evaluation tests (AIME 2024, AMC, MATH500, Minerva Math, OlympiadBench). Model Qwen2.5-1.5B, base; questions from MATH; eight answers per question (Table 6, p. 19). The checker gives 1 if the answer contains the correct result, else 0 (p. 7).
- We assume that the length unit is tokens; the axis has no unit. The limit in training was 3,000 tokens (Table 6).

## Liu et al., further claims

| Claim | Source |
|---|---|
| The rule favours "brevity in correct answers" and penalises longer wrong ones less | §3.1, p. 6 |
| Their version removes **both** divisions, by the length and by the spread | §3.2, p. 6, and Figure 1 |
| Without the length division alone, answers get shorter; without the spread alone, hardly. "The length bias term has a more significant influence on response length" | Appendix C, Figure 8, p. 15 |
| The four strips in section 4: about 0.69 (GRPO), 0.67 (without the spread), 0.54 (without the length) and 0.57 thousand tokens (without both), over all answers. Read by eye, so the picture shows no numbers and says "read by eye" | Appendix C, Figure 8, p. 15 |
| Every ablated version "consistently outperform[s] vanilla GRPO". In the figure, the lines are close and cross, with one run each. Hence "reports that it did slightly better" | p. 15 |
| Over three runs, "statistically significant improvements" in length and accuracy. The voice: "a small gain" | Figure 9, p. 15 |
| The growth of answers in R1-Zero "may also be attributed to a bias inherent in the GRPO" objective | §3.1, p. 5 |
| Harder questions as an explanation for longer wrong answers: the authors offer it themselves, for a comparison of V3 and R1-Zero | Appendix F, p. 18 |

- The division by each answer's length is in the original rule: DeepSeekMath, [arXiv:2402.03300](https://arxiv.org/abs/2402.03300), §4.1.1, equation 3, p. 13. "Presumably … to be fair" is our reading; the paper gives no reason. Liu et al. (p. 6) suspect a habit from pretraining code.

## Our own numbers, computed by [`experiments/rule.py`](experiments/rule.py) (NumPy, about 8 seconds), saved in [`data/rule.json`](data/rule.json)

**The toy.** Two weights, one for the chance to stop when on track, one when lost, both starting at 1 in 10 (ten lines on average). Half of all answers are right, by a coin thrown beforehand. Groups of eight, grades with average and spread as in 7.3, 400 groups, step size 0.05. "Typical length" is the expected length under the learned stopping chance, median of 2,000 runs.

| After groups | 0 | 100 | 200 | 300 | 400 | 10–90% of runs at the end |
|---|---|---|---|---|---|---|
| Lost, divided by its own length | 10 | 53 | 116 | 190 | **273** | 237–316 |
| On track, divided by its own length | 10 | 1.3 | 1.1 | 1.1 | **1.0** | 1.0–1.0 |
| Both, divided by one number | 10 | 10 | 10 | 10 | **10** | 8–13 |

- Two other seeds: 277 and 275. With 20 or 80 percent right: 185 and 184. How fast it grows depends on the step size, which is ours; that it grows doesn't.
- **An assumption that matters:** the model notices when it's lost. But a vague hunch is enough:

| The hunch is right | 100% | 90% | 80% | 70% | 60% | 50% |
|---|---|---|---|---|---|---|
| Lost, own length, after 400 groups | 273 | 208 | 147 | 91 | **43** | 10.6 |
| Lost, one number | 10 | 10 | 10 | 10 | 10 | 10 |

**The two voices.** What a wrong answer (grade −1) says about stopping, at a stopping chance of 1 in 10. Minus: don't stop here. Plus: stop sooner. A "stop" counts −0.9, a "go on" +0.1.

| Lines | 1 | 2 | 10 | 20 | 50 | 100 |
|---|---|---|---|---|---|---|
| Undivided | −0.9 | **−0.8** | 0 | +1.0 | **+4.0** | +9.0 |
| Divided by the length | −0.9 | **−0.4** | 0 | +0.05 | **+0.08** | +0.09 |

Ten lines balance by themselves. The growth comes from very short answers staying loud while long ones are muffled.
- Exact at the start: the average push on "stop" for a lost answer with grade −1 is −0.156 when divided by its own length, and 0 when divided by one number.

**The spread.** 1 ÷ spread in groups of eight, with one to seven right: 3.02, 2.31, 2.07, 2, 2.07, 2.31, 3.02. Against an evenly split group, that's a factor of 1.51 at the ends. This is only the stretch: added up, the grades of a group with one right have a size of 5.29, those of an evenly split one 8, so the lopsided group still pushes about two thirds as hard (0.44 without the division). In larger groups the tilt can be greater: with one right out of 64, 8.06 against 2.

**Silent groups**, all wrong or all right:

| Solved | 8 tries | 16 tries | 64 tries |
|---|---|---|---|
| 5% | **66.3%** | 44.0% | **3.8%** |
| 1% | **92.3%** | 85.1% | 52.6% |
| 50% | 0.8% | 0.003% | 0% |

- 1.01^1000 = 20,959, and its thousandth root is 1.01 (description only).

## Yu et al., *DAPO*, [arXiv:2503.14476v2](https://arxiv.org/abs/2503.14476) (17 March 2025; ByteDance Seed, Tsinghua University, The University of Hong Kong)

| Claim | Source |
|---|---|
| AIME 2024, average of 32 tries: 30 naive GRPO, 36 + overlong filtering, 38 + clip-higher, 41 + soft overlong punishment, 42 + token-level loss, 50 + dynamic sampling | Table 1, p. 9 |
| Qwen2.5-32B base; 16 answers per question | p. 8 |
| Groups with an accuracy of 0 or 1 are left out, and sampling goes on until the batch is full | §3.2, p. 5 |
| "A sound reasoning process can be penalized solely due to its excessive length" | §3.4, p. 7 |
| Token-level loss: "less performance improvement", but more stable, and lengths grow "more healthily" | p. 9 |
| It keeps the division by the spread | equation 9, p. 4 |

- "Same push for every line" is DAPO's token-level loss. It divides by the total length of the group and not by a constant, which is nearly the same thing. In their Figure 4 (p. 6), the length still rises with it, only more slowly, while without it, it shoots up and falls again.
- The paper's main reason for skipping groups is the growing number that are **all right** (Figure 3b); it filters both kinds. The table gives one number per step and no repeats. "Depends on the order" is our caution.
- "Fourteen points" = 6 (cut-off answers) + 8 (silent groups). The grouping is ours, and the voice says so. "Two other cures for overlong answers": overlong filtering and the soft punishment, both added before the token-level loss. One point is a third of a problem.

## Ge, Yin, Liang and Zhang, *Why GRPO Needs Normalization*, [arXiv:2601.23135v2](https://arxiv.org/abs/2601.23135) (preprint, under review; v2 of 1 October 2026)

- Authors at MIT, the University of Wisconsin–Madison and the University of Maryland (p. 1).
- Qwen2.5-Math-1.5B, three seeds, divided against undivided: 97.2 and 95.1, 87.1 and 84.2, 58.3 and 54.1 percent. Dividing all groups by one common spread: 96.1, 85.3 and 55.7. Table 3, p. 23. For two of the three sets, Figure 2 shows accuracy on *training* problems.
- Everything at the step size that was best for the undivided rule (p. 26).
- Qwen2.5-Math-7B, mostly solved training set, three seeds: within one standard deviation (p. 9). On a harder set, one seed, the division was ahead (p. 9). Only in the description.
- "I haven't found a public test at the scale of the big labs" rests on a short search on 2026-12-26. A further small study, [arXiv:2610.04928](https://arxiv.org/abs/2610.04928) (1 billion), finds the variants within the noise of its seeds.

## Description only

- Zeng et al., *Balanced Aggregation*, [arXiv:2605.04077](https://arxiv.org/abs/2605.04077): counting every token alike did better on Qwen2.5-Math-7B, averaging per answer on Qwen3-1.7B.
- Zheng et al., *GSPO*, [arXiv:2507.18071](https://arxiv.org/abs/2507.18071): the ratio of a whole answer, to the power of one over its length (equation 7, p. 3). The collapse, and that it was "often irreversible": p. 3.
- Cui et al., [arXiv:2505.22617](https://arxiv.org/abs/2505.22617): "performance is fully predictable from policy entropy", without a remedy against the loss of entropy (p. 3).
- 2·arcsin(√p): the gradient of p divided by √(p(1−p)) is the gradient of that function. Also in [arXiv:2607.00152](https://arxiv.org/abs/2607.00152), p. 2.

## Corrections to the curriculum entry

- "One learns nothing from hard questions" and "one collapses overnight" are treated in the description or in one section, not as four runs.
- "Is that a bug, or mostly a bigger step size?" Partly a longer step (at least a factor of 2 for all groups of eight), partly a tilt (up to 1.5). In one test it helped even at the best step size of the undivided rule.
- "One writes longer and longer wrong answers": confirmed, with a real curve.

## Illustrations. Label them on screen

- "Both models … were left with the hard ones" is a deduction from their equal scores (23.0 and 22.8).
- The single strips in the real run (only the average lengths are the paper's), the hard puzzle on the conveyor, the pile that loses its easy problems.

## Not checked, or our reading

- That real models notice when they're lost, as the toy does. The effect in Liu's run suggests that something of the kind happens.
- The part of R1-Zero's growth that comes from the division is unknown.
