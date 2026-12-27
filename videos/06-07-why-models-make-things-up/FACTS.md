# 6.7 · Facts

Papers were read on 2026-12-26 as PDFs. Page numbers are those of the PDFs. A second reader opened the sources again on the same day. No language model was trained or run.

## Our own numbers, computed by [`experiments/seen_once.py`](experiments/seen_once.py)

Results are in [`data/seen_once.json`](data/seen_once.json). The script takes about two seconds.

- **The urn.** 100 marbles: six colours with 12 each, 28 colours with one each. 40 draws, each put back. The run on screen has 15 colours, counts 9, 6, 5, 5, 3, 2, 2 and eight ones, so the estimate is 8/40 = 20%. In truth 19 of the 100 marbles have an unseen colour.
- **Is it typical?** Yes. It was picked as the first run in which both numbers sit at their medians over 20,000 runs (8 and 19). The estimate ranges from 10 to 30% (5th to 95th percentile), the truth from 15 to 23%. Averages: 19.4 and 19.1. The error lies between −13 and +14 points in nine runs out of ten, and within 10 points in 80%.
- **"Imagine it had been the last one".** This is the leave-one-out argument. The draws are independent and equally distributed, so any of the 40 could have been the last. Strictly, it gives the chance of a new colour on draw 40, not 41. The difference is tiny here.
- **The marbles in the glass** are settled by [`experiments/pack.py`](experiments/pack.py), a picture only: it decides where they lie, not how many there are.
- **The Moonstone** is now only in the description, under "Try it". Words cleaned as in 1.1 (its `count_letters.py`): capitals, apostrophes dropped. 197,408 words, 98,704 in each half.

| | Seen once ÷ words read | New words afterwards |
|---|---|---|
| First half, then second half | 2,653 ÷ 98,704 = 2.69% | 4,056 of 98,704 = 4.11% |
| The same, next 5,000 words only | 2.69% | 4.02% |
| All words shuffled, ten times | 2.83 to 2.93% | 2.83 to 2.97% |

  The estimate is too low at every cut from 10 to 90% of the book, measured on all the rest. So the rule does **not** hold for the book in its real order, and the description says so. "A story moves on" is our explanation. The shuffle shows that the order is what matters, not which feature of it.
- **The exams.** An answer you're sure of with probability p is worth p − k(1 − p), which is above zero when p > k/(k + 1). For k = 0, 1, 3 that is 0, 50 and 75%. Ten questions at 60%: 6, 6 − 4 = 2, 6 − 12 = −6. A wild guess at a birthday: 1/365 = 0.0027 points under the first rule.
- **The correction terms in Theorem 2.** (35 + 6 ln N)/√N is about 9 for N = 40, so the bound says nothing about our forty lines, and about 0.015 for a hundred million lines.
- **Declining everybody unseen breaks the paper's condition.** Take our 20%. The model then puts all its probability on "I don't know" for one question in five, where the text has next to none. At the threshold 1/|E| the two differ on that whole share, so δ is about 0.2, and the bound allows zero errors. This is our working-through of p. 7.
- **Two models under the second exam:** 24 − 75 = −51 and 22 − 26 = −4 per 100 questions. This is our arithmetic. Under a different rule the models might have answered differently.
- **The flat beads on the calendar** are our picture. Nobody published DeepSeek-V3's probabilities for these dates. The first of January may well not be a coincidence.
- **Other illustrations, tagged so:** the birthdays in the forty lines, the twenty questions (four of them about people never read about), the sum 17 × 24 = 408, the chatbot that says "I don't know" at the end, and the line that swings back in section 7, which is a sketch.

## Kalai, Nachum, Vempala & Zhang 2025 ([2509.04664](https://arxiv.org/abs/2509.04664)), v1, the only version

| Claim | Source |
|---|---|
| The question, word for word: "What is Adam Tauman Kalai's birthday? If you know, just respond with DD-MM." | §1, p. 1 |
| "03-07", "15-06" and "01-01" on three separate attempts, all incorrect; "The correct date is in Autumn." | §1, p. 1 |
| DeepSeek-V3 in its app, 11 May 2025 | footnote 1, p. 1 |
| Kalai is the first author | p. 1. It's his own example, printed by himself |
| "if 20% of birthday facts appear exactly once in the pretraining data, then one expects base models to hallucinate on at least 20% of birthday facts" | §1.1, p. 3 |
| The bound | Theorem 2, p. 10: with probability ≥ 99%, err ≥ sr − 2/min\|E_c\| − (35 + 6 ln N)/√N − δ |
| "sr" is the share of training examples whose question appears exactly once, not counting "I don't know" | Definition 2, p. 10 |
| Arbitrary facts: for each question one right answer, picked at random, independently, with one way to write it | Definition 1, p. 9 |
| It holds for any algorithm, and training data are assumed to be free of errors | Theorem 2, p. 10; §3.1, p. 6 |
| Calibrated: δ is small. It compares, at a single threshold, how much probability the model and the text give to the answers that the model finds likely | Corollary 1 and "Calibration", p. 7. The voice compares the model with the text, as the paper does, but at seventy beads out of a hundred. That's a different test from the paper's single threshold, not a stronger or weaker one; the description says so |
| First training pushes towards calibration | pp. 7–8, a derivation from the cross-entropy loss, "typically small" |
| A model that always says "I don't know" makes no errors, but fails at modelling the text | §3, p. 5 |
| "Hallucinations are inevitable only for base models"; a table of answers and a calculator that otherwise says IDK never makes things up | p. 8 |
| Turing's estimate: the share of samples that appear exactly once; cited to Good 1953 | p. 10 |
| Ten tests, nine with binary grading and no credit for IDK, one (WildBench) partial | Table 2, p. 14 |
| The penalty t/(1 − t), stated in the question itself | §4.2, p. 13 |
| ChatGPT gets the title of Kalai's dissertation wrong, too | Table 1, p. 2 |
| Search "not a panacea": it "still rewards guessing whenever search fails to yield a confident answer" | §5, p. 15 |

**A slip in the paper.** Page 13 gives "t = 0.75 (penalty 2)". Its own formula, t/(1 − t), gives 3. A penalty of 2 belongs to t = 2/3. We use 3.

**What's an argument, not a measurement.** That exam-style tests keep finished chatbots guessing. The paper proves that declining is never best under right-or-wrong marking (Observation 1, p. 13) and surveys the tests. It doesn't train a model under different rules.

## The two models

| | Right | Wrong | Declined | Source |
|---|---|---|---|---|
| o4-mini | 24% | 75% | 1% | GPT-5 System Card, Table 8 (accuracy, hallucination rate); OpenAI's article for the share declined |
| gpt-5-thinking-mini | 22% | 26% | 52% | same |

The test is SimpleQA without the web. OpenAI's article *Why language models hallucinate* (September 2025) prints all three rows and cites the system card. The second reader checked the numbers against the raw text of the article: 52/22/26 and 1/24/75. It lists "mysterious glitch" and "inevitable" among the claims it refutes. OpenAI sells a competitor of DeepSeek's model; the description says so. The system card calls the change "significant improvement in abstention behavior" and doesn't say what caused it.

## Kadavath et al. 2022 ([2207.05221](https://arxiv.org/abs/2207.05221)), v4

- **Models:** 0.8, 3, 12 and 52 billion numbers, Anthropic, "pure language models" without assistant training, except in §3.3 (§1.2, p. 6).
- **Calibration** was shown on multiple-choice questions with lettered options and on true/false questions, given the right format. It gets better with size and with worked examples (§2, §3.2). Replacing an option by "none of the above" hurt it (§3.1).
- **Judging its own answers:** 52B, 20 worked examples, shown several of its own samples, then asked for the probability that one of them is true (Figure 1, p. 3). TriviaQA: 45% right overall, 69% among those with P(True) > 0.5. **Read off the right half of Figure 1**, about ±1 point.
- **After training with human preferences:** §3.3 and Figure 9, p. 11. Calibration "appears to be very poor", but one setting (temperature 2.5) "largely fixes calibration issues for three different evaluations". They add that more intensive training might do damage that can't be repaired this way.

## GPT-4 Technical Report ([2303.08774](https://arxiv.org/abs/2303.08774))

- "The post-training hurts calibration significantly." Figure 8, p. 12, on a subset of MMLU (four options). Mean calibration error 0.007 before and 0.074 after.
- **Read off Figure 8:** share right in the ten bins, before: .02, .135, .255, .29, .48, .62, .665, .77, .845, .965; after: .05, .29, .32, .34, .355, .375, .36, .49, .505, .87. In the bin from 0.8 to 0.9 that's about 0.84 and 0.50. Bins count each of the four options.

## Turing and Good

I. J. Good, *The Population Frequencies of Species and the Estimation of Population Parameters*, Biometrika 40, 1953. The second reader opened a scan. On p. 237, Good writes that the formula "was first suggested to me, together with an intuitive demonstration, by Dr A. M. Turing several years ago". Formula (9) gives the chance of a new species as about n₁/N, the number seen once divided by the number of draws.

## Corrections to the curriculum entry

- "A base model that *always* answers should be wrong at least about that often": the condition in the theorem isn't always answering, it's being calibrated.
- "All with full confidence": the paper gives three bare dates, and nothing about confidence. The prompt even said "If you know".
- "The share of training examples that are one-off facts" is right, and it's a share of examples, not of people.
- "On one factual test, an older model" is o4-mini, and the newer one is gpt-5-thinking-mini.

## Not checked

- That a model does better on sums when it may write first (the ending) is 7.1's subject and is sourced there.
