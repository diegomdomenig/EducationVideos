# 1.2 Passing the Blame: checked facts

Sources read on 26 December 2026. Page numbers refer to the versions named here.

## The nine-weight network (ours, exact arithmetic)
Script: `experiments/nine_weights.py`. Results: `data/nine_weights.json`, and `data/averaged_steps.json` for every step from 0 to 200.

- Inputs: `not` and `un`, each 0 or 1. first = bend(1·not + 1·un + 0). second = bend(1·not + 1·un − 1). score = −4·first + 3·second + 3. bend(z) = max(0, z), usually called ReLU.
- Probability of "smiled" = 2^score / (1 + 2^score). **We use powers of two instead of the usual powers of e.** The loss is in bits, so the slope of the loss with respect to the score is then exactly (probability of "smiled") − 1 when "smiled" is right. With powers of e and a loss in nats, the slope has the same form.
- The weights were **chosen by hand**, not trained. The narration says so.

| Sentence | first | second | score | P(smiled) | Right word | Surprise (bits) |
|---|---|---|---|---|---|---|
| happy | 0 | 0 | 3 | 88.9% | smiled | 0.17 |
| not happy | 1 | 0 | −1 | 33.3% | frowned | 0.58 |
| unhappy | 1 | 0 | −1 | 33.3% | frowned | 0.58 |
| **not unhappy** | 2 | 1 | −2 | **20%** | smiled | **2.32** |

Blame on "not unhappy". The nudged column uses ±0.00001 on each weight. All nine agree to six decimals.

| Weight | Value | Blame, passed down | Blame, by nudging |
|---|---|---|---|
| not → first | 1 | +3.2 | +3.2 |
| un → first | 1 | +3.2 | +3.2 |
| first constant | 0 | +3.2 | +3.2 |
| not → second | 1 | −2.4 | −2.4 |
| un → second | 1 | −2.4 | −2.4 |
| second constant | −1 | −2.4 | −2.4 |
| first → score | −4 | −1.6 | −1.6 |
| second → score | 3 | −0.8 | −0.8 |
| score constant | 3 | −0.8 | −0.8 |

- Nodes: score −0.8, first +3.2, second −2.4. Inputs `not` and `un`: 3.2 − 2.4 = +0.8 each, also checked by nudging.
- The nudge on screen: second → score from 3 to 3.01 moves the score from −2 to −1.99 and the surprise from 2.3219 to 2.3139, a fall of 0.0080.
- Section 7, one step of 0.1 on that sentence only: weights 0.68, 0.68, −0.32, 1.24, 1.24, −0.76, −3.84, 3.08, 3.08. P(smiled) becomes 95.4% for "not unhappy", 90.0% for "not happy" and "unhappy", 89.4% for "happy".
- Section 7, 200 steps of 0.1 against the average blame of all four sentences: P(smiled) = 82.7%, 12.2%, 12.2%, 89.9%. Average surprise falls from 0.92 to 0.20 bits. The crease, where the second node opens, lies at not + un = 1.000 at the start and 1.004 at the end, and stays between 0.887 and 1.014 in between. So "the fold was in the right place from the start" is accurate, and what changes is the slope beyond it. These are computed, not simulated, but the network is a toy. It doesn't show how a real model handles negation.
- At a total of exactly zero the bend has no single slope. The script uses 0 there, a common convention. This affects some of the averaged steps, and none of the worked "not unhappy" gradients.
- "Not unhappy" is treated as "happy". In real English it's weaker than that, which is why the narration says "Or at least, she didn't frown".

## Why the bend matters
- Without the bend, score = a·not + b·un + c. Then score(happy) + score(not unhappy) = score(not happy) + score(unhappy). Two of these need to be positive and two negative, so it's impossible. This is the well-known XOR problem.
- The best average surprise without the bend is exactly 1 bit, reached with every weight at zero. The problem is convex. Five random starts in the script all end at 1.0.
- 3 × (2x + 1) + 4 = 6x + 7.

## The price
- In a layer where every input is wired to every node, each wire does one multiplication going up (weight × value) and two going down (weight × blame to pass it on, value × blame for its own share). The lowest layer can skip passing it on. This is our count.
- Independent support: "Accounting for the backwards pass (approximately twice the compute as the forwards pass)", Kaplan et al. 2020, [arXiv:2001.08361](https://arxiv.org/abs/2001.08361), p. 7.
- In general the extra cost is "no more than a small constant factor", Baydin et al., p. 21. Some authors call the costs up and down "essentially equal" (Schmidhuber, [arXiv:1404.7828](https://arxiv.org/abs/1404.7828), p. 11). It depends on what is counted.
- **The one-millisecond run is an assumption** (label "illustration"). A million runs take 1,000 s = 16.7 minutes against 3 ms. For 10,000 steps: 115.7 days against 30 seconds.
- Nudging also needs one unnudged run to compare with: a million and one. Passing blame costs memory as well, because values must be kept for the way down. Neither is in the narration.
- "It's hard to see how anyone could train a large language model without this" is our judgement.

## Names and history
- Rumelhart, Hinton & Williams, "Learning representations by back-propagating errors", *Nature* 323, 533–536, 9 October 1986. Read from a scan. Abstract, p. 533: "We describe a new learning procedure, back-propagation, for networks of neurone-like units." The script quotes the first seven words. The same abstract says hidden units "come to represent important features of the task domain".
- Modern usage: "The term back-propagation is often misunderstood as meaning the whole learning algorithm", but it "refers only to the method for computing the gradient", Goodfellow, Bengio & Courville, *Deep Learning* (2016), chapter 6, section 6.5, online version.
- "the work by Linnainmaa (1970, 1976) is often cited as the first published description of the reverse mode", Baydin et al., [arXiv:1502.05767](https://arxiv.org/abs/1502.05767), p. 14. Master's thesis, University of Helsinki, on cumulative rounding error (their p. 37). "Without reference to NNs": Schmidhuber, p. 11.
- Control-theory relatives in the 1960s (Kelley 1960; Bryson and Denham): Goodfellow et al., chapter 6 historical notes; Baydin et al., p. 14.
- Werbos: 1974 thesis (Baydin et al., p. 14). *Deep Learning* dates his proposal to train neural networks this way to 1981. LeCun 1985, Parker 1985 and Rumelhart et al. 1986 are listed there as independent rediscoveries.
- **Disputed:** who should be called the inventor. The script says who published what, and doesn't name one.

## Not verified at the source
- Linnainmaa's thesis (in Finnish), and the original papers by Kelley, Bryson, Werbos, LeCun and Parker. Those rest on the two surveys and the textbook above.
- The page number of the *Deep Learning* quote in the printed book.

## Section 9
0.5^10 = 1/1,024 and 2^10 = 1,024. Made-up slopes, label "illustration".

## Simulated or assumed
Each of these carries the label "illustration" on screen:
- the box of dials and the million-weight field (sections 1, 6 and 9)
- the many-creased sheet (section 3)
- the one-millisecond run and the growing bars (section 6)
- the small network that finds features (section 8)
- the chain of ten nodes, and the short and long chains (section 9)

The folding sheet in section 7 uses the computed weights of all 200 steps. The first 13 steps are shown exactly as computed. "Not unhappy" crosses zero between steps 11 (49.2% smiled) and 12 (50.2%), and the other three answers are right from step 0 on. After step 13 the path is lightly smoothed for display (an average over six steps on either side). The end and every percentage shown are exact.
