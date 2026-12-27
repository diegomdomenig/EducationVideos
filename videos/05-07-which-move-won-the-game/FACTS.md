# 5.7 · Facts

Papers were read on 2026-12-26 as PDFs. Page numbers are those of the PDFs. No network was trained.

## The tree, computed by [`experiments/credit.py`](experiments/credit.py)

Counting rules and layout: [5.4's facts](../05-04-sample-check-keep/FACTS.md). **Our choice:** a win pays 27 coins, a miss 0, so 1 coin is a chance of 1/27. All moves of a position are equally likely, except in section 4.

- **Value** of a position = the average payout over everything that can follow. **Credit (advantage)** of a move = value after it minus value before it. The game itself rolls no dice between moves, so for the true values this is exactly the advantage.

| Game | Values | Credits | Sum |
|---|---|---|---|
| 5 × 3, + 7, guessing | 1, 9, 27 | +8, +18 | 26 |
| 5 × 3, − 7, guessing | 1, 9, 0 | +8, −9 | −1 |
| 5 + 3, then anything | 1, 0, 0 | −1, 0 | −1 |
| 5 × 3, + 7, always adds 15 and 7, first move blind | 3, 27, 27 | +24, 0 | 24 |
| 5 × 3, + 7, critic says 0 for 15 and 7 | 1, 0, 27 | −1, +27 | 26 |

- As chances of winning: 1/27 → 1/3 → 1, credits 8/27 = 0.296 and 2/3 = 0.667.
- With the dial all the way down (λ = 0), the sum along a path is last value minus first value (telescoping). For other settings see the second table below. At every position, the credits average to zero over the player's own moves. Both are asserted in the script.
- The bad critic gives 5 × 3 the same −1 as the other eight openings. Three visits in a row that miss: (2/3)³ = 29.6%, "about three times in ten". This critic is a supposed case, not the run below.
- The voice assumes that the critic is right about the start (1). If it isn't, all openings shift by the same amount.

**The dial.** Credit of 5 × 3 = (w − 1) + λ × (payout − w), where w is what the critic says about 15 and 7. True credit: 8.

| Critic says | λ | Win (1 in 3) | Miss (2 in 3) | Average | Error | Spread (standard deviation) |
|---|---|---|---|---|---|---|
| 9 (right) | 0 | 8 | 8 | 8 | 0 | 0 |
| 9 | ½ | 17 | 3½ | 8 | 0 | 6.4 |
| 9 | 1 | 26 | −1 | 8 | 0 | 12.7 |
| 0 (wrong) | 0 | −1 | −1 | −1 | −9 | 0 |
| 0 | ½ | 12½ | −1 | 3½ | −4½ | 6.4 |
| 0 | 1 | 26 | −1 | 8 | 0 | 12.7 |

- Error = (1 − λ)(w − 9), spread = 12.7 λ. Half of each at λ = ½ is exact in this little game, because one move follows; the voice says "in this little game". "Jumping" in the voice is the spread, "mistake" is the bias.
- **The two credits of the winning game add up to 26 only at λ = 0.** Turning up the dial copies later credit onto earlier moves, it doesn't move it: sum = 26 + λ × second step.

| Critic says | λ = 0 | λ = ½ | λ = 1 |
|---|---|---|---|
| 9 | 8, 18 → 26 | 17, 18 → 35 | 26, 18 → 44 |
| 0 | −1, 27 → 26 | 12½, 27 → 39½ | 26, 27 → 53 |

- The dial repairs only the first move. The plus gets 27 instead of 18 at every setting, which is harmless, since its rivals are 9 too high as well (0 instead of −9).
- **The 3,000 games in section 7** are ours: games that begin with 5 × 3, `np.random.default_rng(0)`, a win with chance ⅓, running average of the credits 26 and −1, computed in the scene.
- In a longer game, with γ = 1: credit = first step + λ × second step + λ² × third step, and so on.
- No spread at all at λ = 0 is special to a game without chance and a critic that holds still; the voice says "here".

**The learning critic**, seed 0, the first run we drew: random games, average payout of all games through a position.

| Games | 27 | 54 | 100 | 270 | 500 | 1,000 | 2,700 |
|---|---|---|---|---|---|---|---|
| Visits to 15 and 7 | 3 | 7 | 12 | 31 | 48 | 110 | 322 |
| Critic's value (truth: 9) | 9.0 | 15.4 | 13.5 | 10.5 | 10.1 | 8.8 | 9.1 |
| Critic's value of the start (truth: 1) | 1.0 | 2.0 | 1.6 | 1.2 | 1.0 | 1.0 | 1.1 |

The player doesn't learn during this run. In real training it does, and the values move along with it.

## Sources

| Claim | Source |
|---|---|
| "Critic" is the learned value function, "actor" the policy | Sutton & Barto, 2nd ed., chapter 13, p. 321 of the book |
| Who gets the credit is an old question | same, §1.7: Minsky (1961), "How do you distribute credit for success among the many decisions that may have been involved in producing it?" Unused in the voice |
| The dial | Schulman, Moritz, Levine, Jordan & Abbeel, [arXiv:1506.02438](https://arxiv.org/abs/1506.02438), June 2015, UC Berkeley, published at ICLR 2016. Eq. 16, p. 5: sum of (γλ)^l × δ |
| All the way up is right whatever the critic says, but jumps | same, p. 5: "γ-just regardless of the accuracy of V, but it has high variance due to the sum of terms" |
| All the way down is right only if the critic is | same, p. 5: λ = 0 "induces bias, but it typically has much lower variance"; "λ < 1 introduces bias only when the value function is inaccurate" |
| Jumping averages out, a wrong critic doesn't | same, p. 1: "even with an unlimited number of samples, bias can cause the algorithm to fail to converge, or to converge to a poor solution" |
| AlphaGo Zero: self-play only, from random play; one network for moves and winner; search uses it, and its games train it | Silver et al. 2017, *Nature* 550, 354–359, author's version, pp. 1, 2 and 6. It was given the rules (p. 1) |
| 100 games to nil against the version that beat Lee Sedol | same, p. 8: "the exact version of AlphaGo Lee that defeated Lee Sedol", "by 100 games to 0", after 72 hours of training. Lee Sedol: "winner of 18 international titles", p. 2 |
| The critic is a second model of about the same size, with a prediction at each token | DeepSeekMath, [arXiv:2402.03300](https://arxiv.org/abs/2402.03300), February 2024, p. 13: "typically another model of comparable size as the policy model". Stiennon et al. 2020, [arXiv:2009.01325](https://arxiv.org/abs/2009.01325), says the same of its own models: separate parameters, same size, dial at 0.95 |
| DeepSeek's two reasons | same page of DeepSeekMath: "a substantial memory and computational burden"; "usually only the last token is assigned a reward score by the reward model, which may complicate the training of a value function that is accurate at each token" |
| Measuring with a group instead | same page: "the average reward of multiple sampled outputs, produced in response to the same question, as the baseline" |
| The dial on a language model | Ahmadian et al. (Cohere and Cohere For AI), [arXiv:2402.14740](https://arxiv.org/abs/2402.14740), February 2024, Figure 1 left, p. 3, and §3.1, pp. 7–8: PPO on Llama-7B, the chat dataset (HH) only, λ = 0, 0.5, 0.95, 1; "monotonically decreasing reward with decreasing λ". Training reward from a learned judge |
| Their explanation, which is a hypothesis ("We posit"), so the voice says "they suspect" | same, §3.1, p. 7: "extremely strong initialization"; "attempting to reduce variance further at the cost of introducing bias is not worth it" |
| The whole answer as one move, and it did well | same, §3.3, p. 9 ("a single action"), and §5.1: methods that do so "consistently outperform" the two that go token by token, on summaries and chat replies |
| Critics are coming back for long tasks | Zhu et al., [arXiv:2610.15840](https://arxiv.org/abs/2610.15840), October 2026, pp. 1–2 read: a frozen language model judges finished attempts in hindsight. "by anchoring the initial state to the group success rate and the terminal state to the observed final reward, we guarantee that these step-level advantages sum exactly to the trajectory's overall group-relative return" (p. 2) |
| Many recent recipes for language models leave the critic out | Shan et al. (Peking University, Microsoft Research Asia), [arXiv:2604.10701](https://arxiv.org/abs/2604.10701), April 2026, pp. 1–2 read: "learned value models are often avoided in modern large language model (LLM) RL"; GRPO and RLOO "bypass the critic entirely" |

## Illustrations. Labelled on screen

- The Go stones, Pocket, its critic and the coins under its tokens (invented values 1, 5, 9, …, 24, 27), the eight answers, the staircase with hundreds of steps. The tree that dissolves into a haze is a drawing.

## Traced from a paper

- The four curves in section 8 come from the drawing commands in the PDF of arXiv:2402.14740, Figure 1 left ([`experiments/curves.py`](experiments/curves.py), saved in [`data/cohere.json`](data/cohere.json)), good to about 0.03. Training reward. All start at 1.147; after 95 steps: λ = 1: 4.205, 0.95: 3.386, 0.5: 2.892, 0: 2.019.

## Our reading, or not checked

- "Many recent recipes" doesn't mean all: InstructGPT and its followers use PPO with a critic.
- That many viewers will choose the first move is an assumption; the script argues for it without saying that you chose it.
- **Left out of the entry:** that AlphaGo Zero made many people expect search to be the key to reasoning. We have no source for how many expected it. It fits 7.4 or 7.5 better, where the failed attempts are told.
- 5.6 was still a draft when this was written. The script relies on three things from it: the group at Cohere, "better than expected" as score minus expected score, and the average over several answers to the same question.
- Playing being the expensive part is taken from the entry of 5.8.
