# 7.3 · Facts

Papers were read on 2026-12-26 as arXiv PDFs; page numbers are those of the PDFs. No network was trained.

## Our own numbers, computed by [`experiments/curve.py`](experiments/curve.py) (NumPy, about a minute), saved in [`data/curve.json`](data/curve.json)

**Groups of eight, a point for a right answer.** Spread = square root of the average squared distance, **divided by eight**.

| Right | Average | Spread | Right one minus average | On the curve | Miss minus average | On the curve |
|---|---|---|---|---|---|---|
| 1 | 0.125 | 0.3307 | +0.875 | **+2.646** | −0.125 | **−0.378** |
| 2 | 0.250 | 0.4330 | +0.750 | +1.732 | −0.250 | −0.577 |
| 3 | 0.375 | 0.4841 | +0.625 | +1.291 | −0.375 | −0.775 |
| 4 | 0.500 | 0.5000 | +0.500 | +1.000 | −0.500 | −1.000 |
| 5 | 0.625 | 0.4841 | +0.375 | +0.775 | −0.625 | −1.291 |
| 6 | 0.750 | 0.4330 | +0.250 | +0.577 | −0.750 | −1.732 |
| 7 | 0.875 | 0.3307 | +0.125 | **+0.378** | −0.875 | **−2.646** |

- **Dividing by seven** instead (Bessel's correction): spread 0.3536, so +2.475 and −0.354. The ratio stays exactly 7. The paper writes "std" and doesn't say which. Two common programs divide by G − 1, seven here: TRL's `nanstd` ("Bessel's correction" in its source) and verl's `torch.std` with its default. Both add a small number to the spread. Read on their main branches on 2026-12-26.
- **The factor of seven is all average.** 0.875 ÷ 0.125 = 7. Both groups have the same spread, so the division multiplies both by 3.02.
- 2.646 = √7 is the largest weight that any group of eight can give, whatever the scores.
- The grades of a group always add up to 0. Points × 10, or + 10 for everybody, leave them unchanged.
- **All alike:** at a chance of 1/27, eight misses come up in (26/27)⁸ = 73.9% of groups. Over 1,000 runs, groups with nothing to learn: 74% at the first, 49% at the 10th, 8% at the 25th, 58% at the 50th, 86% at the 100th, 95% at the 300th. (Scores of 1 and 0, on the curve.)

**The tree** (section 3 and 4). Nine weights for the first move, three after each, softmax, step size 0.5, eight fresh attempts per group, one update per group. 1 for 22, ½ for a number at most 14 away (5.8's rule), else 0, all times 1, 10 or 100. Mean chance of 22 over 1,000 runs:

| | After 100 groups | After 300 | 22 below 1% at 300 |
|---|---|---|---|
| Average subtracted, × 1 | **64.2%** | 97.2% | 0 |
| × 10 | **95.8%** | 97.9% | 1.6% |
| × 100 | 52.3% | 54.9% | **45.0%** |
| On the curve, × 1, × 10, × 100 | **96.7%** | 99.4% | 0.1% |

- Five more seeds of 1,000 runs: 64.8, 96.1 and 51.4% after 100 groups; 46.1% below 1% for × 100; 96.7% on the curve.
- With the same dice, the three trees on the curve agree to 2 × 10⁻¹⁶.
- "Longer steps happened to suit it": the step size was ours. With another, a different unit would come out best. The curve's own 97% is no proof that it's faster, only that the units drop out. With steps ten times as long (step size 5), 25.9% of 1,000 runs on the curve end with the 22 below 1%.
- With scores of 1 and 0 only, × 100 does no harm on this tree (nothing second-best to lock on to, as in 5.8). So the half points are needed for the failure.
- The trees shown should be runs near the median of their kind, and the caption should say so.

## Shao et al., *DeepSeekMath*, [arXiv:2402.03300](https://arxiv.org/abs/2402.03300), v3 (first version 5 February 2024)

| Claim | Source |
|---|---|
| The name, "a variant of Proximal Policy Optimization (PPO)" | abstract, p. 1 |
| The critic: "typically another model of comparable size as the policy model, it brings a substantial memory and computational burden" | §4.1.1, p. 13 |
| Second reason: only the last token gets a score, "which may complicate the training of a value function that is accurate at each token" | §4.1.1, p. 13 |
| Instead: "the average reward of multiple sampled outputs, produced in response to the same question, as the baseline" | §4.1.1, p. 13 |
| The formula, with PPO's clip, one ratio per token, the division by each answer's length, and the KL term | §4.1.1, p. 13, equation 3 |
| The KL term is added to the loss instead of the reward, "avoiding complicating the calculation" of the advantage | §4.1.1, p. 13 |
| Subtract the group's average, divide by its standard deviation, same value for every token | §4.1.2, p. 14 |
| 64 outputs per question, KL coefficient 0.04, about 144K questions | §4.2, p. 15 |
| **"The policy model only has a single update following each exploration stage."** | §4.2, p. 15 |
| The scores come from **a trained reward model**, not a checker: "Model denotes that we train a reward model to score each response. The training data of the reward model is based on the rule judgment." | §4.2, p. 15; §5.2.1, p. 20 |
| GSM8K 82.9 → 88.2%, MATH 46.8 → 51.7%, 7B model, Instruct → RL | §1, p. 2 |

- **"The bend did nothing"** is our deduction: with one update per batch, every ratio is 1 at the only moment it's used. The paper doesn't say it, and the voice says so.
- "In essence the rule from 1992": Williams had the pull and the "reinforcement baseline" (see 5.6's facts, p. 5 of his paper). GRPO also averages over each answer's tokens and has the KL term. Dividing by a spread is itself an old trick in reinforcement learning; what's new is doing it within each question's group. Liu et al., p. 6: "advantage normalization is a common trick in RL", "typically computed across an entire batch"; Tülu 3 does it with PPO (§6.2, point 5, p. 32). The voice calls it "an old habit" and says that they did it for each question by itself.
- The paper has a variant with a score for every step (§4.1.3). It doesn't state clearly which one the 7B result used. The voice says "another network, trained on checked answers" (§5.2.1, p. 20: its training data is "based on the rule judgment").

## DeepSeek-AI, *DeepSeek-R1*, [arXiv:2501.12948](https://arxiv.org/abs/2501.12948), current version

- "One of the best-known reasoning models" was trained with GRPO: §2.1, p. 2. 16 outputs per question.
- The bend does matter in larger runs (description only): 8,192 outputs, "randomly split into 16 minibatches and trained for only a single inner epoch", and "the clip ratio plays a crucial role in training" (first RL stage of R1): §3.2.1, p. 7 and 8.
- PPO with λ = 0.95 did considerably worse than GRPO, with λ = 1.0 it came near: supplement A.3, p. 16. Only in the description; the rest belongs to 7.5.

## Lambert et al., *Tülu 3*, [arXiv:2411.15124](https://arxiv.org/abs/2411.15124), v5 (first version November 2024)

- Names it "Reinforcement Learning with Verifiable Rewards (RLVR)" and "replaces the reward model with a verification function": §6, p. 30.
- A right answer gets α = 10, a wrong one 0, trained with PPO: §6, p. 31. The critic is there: "Initialize the Value model from a General RM", §6.2, p. 32.
- They say themselves that the principle isn't new, and that earlier work did this for maths (§6, p. 30). So the voice says that it "got its name" there.

## Liu et al., *Understanding R1-Zero-Like Training*, [arXiv:2503.20783](https://arxiv.org/abs/2503.20783)

- Leaving out the division by the spread: appendix C, Figure 8, p. 15. Qwen2.5-1.5B, 3K questions, 150 steps. The text says that the variants "consistently outperform vanilla GRPO". In the figure the lines are close and cross, with one run each, so the voice says "at least as well".
- Their reason for dropping it is that lopsided questions get extra weight (p. 6, "question-level difficulty bias"). In our table, one or seven right are stretched by 3.02 and four right by 2.
- The debate about the division, and the length problem, are left to 7.6.

## Illustrations. Label them on screen

- Pocket, its night of training and both rising curves. The flat line at zero isn't invented. In the form of 5.8 (grade × ratio), with fresh answers (ratio 1), every answer counted equally and no leash, the loss is the sum of the grades, which is 0. In the form of 5.5 (grade × surprise) it wouldn't be.
- The lone win with bad working ("5 + 3 = 8, 8 × 7 = 22"), the exam papers.

## Not checked, or our reading

- That some teachers grade like this is general knowledge. In schools, "on a curve" can also mean a fixed share of each grade.
- "It learns in between" holds for one question by itself. In a language model, a silent question can still improve through what others teach.
- 7.1, 7.2 and 7.4 to 7.6 aren't written yet; "a video of their own" relies on the entry for 7.6.
