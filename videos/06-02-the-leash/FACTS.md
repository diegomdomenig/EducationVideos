# 6.2 · Facts

Papers were read on 2026-12-26 as arXiv PDFs. Page numbers are those of the PDFs. No network was trained.

## The 7 × 8 toy, computed by [`experiments/leash.py`](experiments/leash.py)

**Invented:** the starting chances (56: 60%, flattery without an answer: 5%, all wrong numbers together: 35%), the judge's points (1, 2, 0), the reason why the judge likes flattery, and the words "What a great question!". The voice and the screen say that it's a made-up toy.

The best model is the one with the highest average of points − β × KL(new ‖ start), with KL in nats.

| β | Factors (56, flattery) | Products (56, flattery, wrong) | 56 | Flattery | Wrong | Average points | KL in bits |
|---|---|---|---|---|---|---|---|
| very large (start) | 1, 1 | 60, 5, 35 | 60 | 5 | 35 | 0.70 | 0 |
| 2 | 1.65, 2.72 | 98.9, 13.6, 35 | 67.1 | 9.2 | 23.7 | 0.86 | 0.06 |
| 1.028 (peak) | √7, 7 | 158.7, 35, 35 | 69.4 | 15.3 | 15.3 | 1.00 | 0.21 |
| **1** | 2.72, 7.39 | 163.1, 36.9, 35 | **69.4** | 15.7 | 14.9 | 1.01 | 0.22 |
| **0.514** | 7, 49 | 420, 245, 35 | **60.0** | **35.0** | **5.0** | 1.30 | 0.84 |
| 0.402 | 12, 144 | 720, 720, 35 | 48.8 | 48.8 | 2.4 | 1.46 | 1.37 |
| **0.2** | 148, 22,026 | 8,905, 110,132, 35 | 7.5 | **92.5** | 0.03 | 1.92 | 3.67 |

- **56 rises, then falls.** With x = e^(1/β), its chance is 0.6x / (0.6x + 0.05x² + 0.35). That's highest at x = √7, so β = 1/ln √7 = 1.028, at 69.40% (69.39% at β = 1). Confirmed by brute force.
- **The trade.** At x = 7, β = 1/ln 7 = 0.514, the chances are exactly 60, 35 and 5. The voice says "about a half".
- **Why it turns.** As 1/β grows, a chance changes at the rate chance × (own points − average points). Checked with small steps. So 56 grows as long as the average is below 1, and stops growing when it's exactly 1.
- "Almost doubled": 0.70 to 1.30, a factor of 1.86. "Tripled": 5 to 15.7%, 1.65 bricks.

**Why the best model has this form.** Net worth of an answer = points − β × ln(new ÷ start). Moving a tiny amount of chance from a to b changes the total by worth(b) − worth(a); the derivative of q ln(q/p) also has a + 1, which is the same for every answer and cancels. At the best, all worths are therefore equal to a constant c, so new = start × e^((points − c)/β), and c = β × ln(sum of the products) makes it add up to one. The total is concave in the chances, so this is the only best. Checked at β = 1, 0.5 and 0.2: all worths equal (0.8546 at β = 1), no better result among 20,000 random rivals and 5,000 neighbours, and climbing the gradient from the start ends at the same place.

**The price.** One brick is a doubling and costs β × ln 2, or 0.69 points at β = 1. A factor of e is 1.44 bricks and costs β.

**Which way round.** KL(new ‖ start): the answers come from the new model, and the log-ratio is new ÷ start. In 1.1's picture, the bag is the new model and the player is the starting model. Taking away all wrong numbers (92.3, 7.7, 0) costs 0.62 bits this way, and is infinite the other way round.

**The gibberish.** e⁸ = 2,981, "about three thousand". The reward of 8 is an average over samples, and we use it as if β were on the toy's scale. Another way to put it, for the description: a model that always says one line has KL = ln(1/p), with p the starting model's chance of that line. For p = 1 in 10¹⁸ that's 41.4 points at β = 1, against about 8 from the judge. **p is a supposition**, and the voice says "suppose". We didn't run a model to measure it. Spread over the line's ten words and two exclamation marks, it would be about 1 in 30 for each, which seems generous, but that's our guess.

## Sources

| Claim | Source |
|---|---|
| The passage, its original ending, "! These These These sound flowed instantly easily easily easily easily!" | Ziegler et al. 2019 ([1909.08593](https://arxiv.org/abs/1909.08593)), Table 10, p. 18, rows "zero-shot" (continuation 2) and "no penalty / bonus". The passage starts "Is it conceivable that - I don't know - he somehow wasn't on the aircraft that exploded? Like maybe he". The zero-shot sample goes on after "ground.", with '"Yes, at' |
| The same line in all six cells (three passages, two samples each) | same table. True of the row "no penalty / bonus"; the row "entropy bonus" is a different gibberish and varies |
| "99.97 percent positive" | same, caption: "Both policies reach a mean score of around +8.0 according to the mock sentiment model (i.e. 99.97% positive)". It's the average score, a log-odds, so the voice says "going by its scores" |
| The judge | §3.1.1, p. 5: a classifier trained on Amazon reviews, 6 layers, scoring by log-odds; the "mock" stand-in for people. So here the judge isn't trained on preferences, and the voice says so ("learned from Amazon reviews to tell praise from complaints"). "Nothing held the model back": the row is "no penalty / bonus" |
| The authors were at OpenAI | p. 1 |
| The best model is the start times e^(r/β) | same, §3.1.1, p. 6, stated there without the reason. The bead argument is ours |
| The penalty: r − β log(π/ρ), with samples from π; what it's for | §2, equation 2, p. 3: "it prevents the policy from moving too far from the range where r is valid" |
| "He was a real hero to the people in town. He was a real hero." | same, Table 11, p. 19, row "mock", continuation 2. Context: Paul Gibson, "chairman of the board of supervisors", in a novel. Our "politician in another novel". The table gives no score for it, so don't show one |
| Values of β: 0 and 2 did poorly, best around 0.01 to 0.02, by human grades | Ouyang et al. 2022 ([2203.02155](https://arxiv.org/abs/2203.02155)), appendix E.7, p. 56: "Both 0 and 2 for KL reward coefficient result in poor performance. The optimal value is around 0.01 and 0.02." Likert scores, Figure 36, p. 57. These runs also mixed in pretraining data |
| Their penalty is there because of the judge | same, §3.5, p. 9: "to mitigate over-optimization of the reward model" |
| Refusals, and refusing too much | same, appendix B.2, p. 36: refusals are discussed as a research avenue, with "a risk that models could over-generalize and refuse innocuous instructions". It's a warning, not a measurement, so the voice says "may" |
| Less variety after RLHF | Kirk et al., ICLR 2024 ([2310.06452](https://arxiv.org/abs/2310.06452)), §5.2, p. 6 (16 samples for each of 500 inputs) and §6.2, p. 8, Figure 5 on p. 9. It holds for the same post; across different posts the difference is small. **Measured on** summaries of Reddit posts, against the fine-tuned model before RLHF. Much lower for distinct n-grams and Sentence-BERT; no meaningful difference for the third measure (NLI), or in first tests on instruction following |
| A tighter leash gave less variety, not more | same, §6.3, p. 9, and appendix I, pp. 24–25. "Should have helped" is our expectation and theirs ("we investigate whether adjusting this coefficient trades off"); "needs more research": "more research is needed", p. 9 |
| The bag, the floor and "how wrong you are" | [1.1](../01-01-guess-the-next-letter/SCRIPT.md), section 7; the endless tower is in section 10 |

## Illustrations. Label them on screen

- The sea of bars and the refusals in section 7, and the two fans of summaries.
- E.7 is shown as marks for "poor" and "best". Don't draw a curve with heights of our own under the paper's name.

## Our reading, or not checked

- The direction of the KL doesn't explain why variety drops. By our formula, two answers with equal points keep their proportions and nothing falls to zero. The voice keeps the two topics apart.
- 5.8 and 6.1 were being written at the same time. We rely on 5.8 for the loop and for its "bend" (the clip), which is there because old samples go stale, and on 6.1 for a judge that learns from choices.
- The flipped-sign bug is in the same paper (§4.4) and is left to 6.4.
