# 7.7 · Facts

Papers were read on 2026-12-26 as arXiv PDFs, in the versions named below. Page numbers are those of the PDFs. No network was trained and no language model was run by us.

## Made up by us ("illustration")

- **The two fields** (section 5), computed by [`experiments/illustration.py`](experiments/illustration.py) into [`data/illustration.json`](data/illustration.json). Untrained: 2% on every problem. Trained: 90% on 60 of 100 problems, 0% on 40. Tries are independent.

| Tries | 1 | 10 | 45 | 46 | 100 | 1,000 |
|---|---|---|---|---|---|---|
| Untrained, 1 − 0.98^k | 2.0 | 18.3 | 59.7 | 60.5 | **86.7** | 100.0 |
| Trained, 0.6 × (1 − 0.1^k) | **54.0** | 60.0 | 60.0 | 60.0 | **60.0** | 60.0 |

  The curriculum's 2 / 54 and 87 / 60 are right. The untrained model leads from 46 tries on. These are averages. The lamps in the picture are one draw, seed 16779, chosen by [`experiments/lamps.py`](experiments/lamps.py) because its counts equal the rounded averages: 2 and 54 lamps at 1 try, 18 and 60 at 10, 60 and 60 at 45, 61 and 60 at 46, 87 and 60 at 100. The number on screen is always the count of the lit lamps.
- The strings that go through the two machines ("aab", "«a»«b»") are our example. The two machines themselves, removing adjacent repeats and wrapping each letter in « », are functions 16 and 15 in Yuan et al., Figure 1.
- The answers in section 1, the exam problem in sections 3 and 4, the walks of the tosses, the field in section 6 where three of a hundred go dark, and the red tiles are drawings, not model output. Which lamps are lit within a count is drawn at random everywhere.

## Read off figures, by [`experiments/read_figures.py`](experiments/read_figures.py) into [`data/figures.json`](data/figures.json)

From the drawing commands of the PDFs, scaled by the grid lines. The printed end values of the first set (49.4, 70.8, 78.5) come out exactly.

| Curve | Values |
|---|---|
| Shao et al., Figure 2a: coin and true rewards over 300 steps | 49.4 → 70.8; 49.4 → 78.5 (smoothed lines) |
| Yue et al., Figure 2, AIME 2024, Qwen2.5-32B | 1 try: 9.1 and 27.4. 5 and 6 tries, untrained: 26.3 and 28.6. Crossing between 107 and 128 tries. 1,024 tries: 90.0 and 83.3 |
| Yue et al., Figure 2, same model, up to 128 tries | MATH-500: 64.7 and 82.8 at 1 try, 97.7 and 95.1 at 128. Minerva: 27.5 and 43.5, then 67.7 and 58.5. Olympiad: 28.3 and 46.1, then 78.4 and 71.5 |
| Yue et al., Figure 9, AIME 2024, Magistral Medium | 1 try: 45.1 and 68.2. 1,024 tries: 89.9 and 93.2 |
| Shao et al., Figure 6a, share of answers with code, by eye | true rewards: about 65, up to nearly 90 at step 10, about 41 at step 200; coin: about 93 at step 200 (95.6 in Table 1 after training) |
| Yuan et al., Figure 5, level 5 | 1 try: 0.2, 0.3, 3.9. About 1,000 tries: 3.1, 4.3, 28.9 (before practice; single machines only; singles and pairs). The paper's own text says the gap grows "from 4% at pass@1 to approximately 25% at pass@1024" |

AIME 2024 has 30 problems (Wu et al., Table 2, "Size"), so 90.0 and 83.3% are 27 and 25 problems.

## Shao et al., *Spurious Rewards*, [arXiv:2506.10947](https://arxiv.org/abs/2506.10947) v2 (25 February 2026; first posted 12 June 2025)

| In the script | Source |
|---|---|
| Seattle | University of Washington and Allen Institute for AI; one author at Berkeley (p. 1) |
| 16 answers per problem; coin with chance one half | Appendix A.3; Section 2.2 |
| 49.4, +21.4 with the coin, +29.1 with true rewards, MATH-500, 300 steps | Figure 1; abstract. 21.4 / 29.1 = 74%, "about three quarters" |
| With true rewards, code becomes rarer again | Section 5.2 and Figure 6. That the last stretch is "something else" is our inference |
| ICML 2026 poster | the conference's own page |
| Llama 36.8 − 11.5 = 25.3; OLMo 9.0 − 8.3 = 0.7 | Figure 1 (Llama3.1-8B-Instruct, OLMo2-7B) |
| Clipping: past 1.2 times, praise has no gradient and blame still has; a small push for what's already frequent; the 0.85 example | Section 4, p. 6, and Appendix B. Clip range 0.2 |
| Without clipping, no steady gain | Section 4 and Figure 4, p. 6: three variants, averages over several runs |
| Code in 65.0% of answers, 95.6% after the coin | Section 5.2, Table 1. Counted as answers containing the word "python" |
| Those answers are right far more often | Table 1: 60.9% with code, 35.0% without. The introduction says 28.0% for the second, so the voice gives no number |
| Lorem ipsum: 68.8%, untrained | Table 5 and Appendix I.2, pp. 25–26 (default prompt 49.4). "the improvement does not always happen for randomly picked prompts" |
| "output: 10.816653826391969", then 3√13 by hand with the same distance formula; no interpreter | Figure 5, p. 7; full text in Figure 22, shortened on screen. The value is the correct root of 117 |

## The replies about the coin

- **Wu et al., *Reasoning or Memorization?*, [arXiv:2507.10532](https://arxiv.org/abs/2507.10532) v3, AAAI 2026.** Fudan University and Shanghai AI Laboratory. First 60% of each problem: Qwen2.5-Math-7B completes 54.60% exactly (273 of 500), Llama3.1-8B 3.80% (19 of 500), both 0% on LiveMathBench 202505 (Table 2, p. 5). The example on 2 to the 24 is Figure 1; there only the first 40% are shown, and the output is that of the general Qwen2.5-7B, so the caption has to say both. Fresh sums: Figure 7, p. 6, read by eye. "Main factor" is the authors' word for the leak; the voice says "very probably seen".
- **Untrained, without the chat template: 72.20%**, with it 50.60% (Table 4, p. 12, likeliest token each time). They write that the "RL gains" of this model "largely reflect adaptation to the template format" (p. 4).
- **Chen et al., [arXiv:2512.16912](https://arxiv.org/abs/2512.16912) v3, ICLR 2026.** "disabling clipping often results in improvement" (Section 3.2, p. 6); clipping reaches at most 0.2% of tokens (Remark 3.5). Random rewards also helped R1-Distill-Llama-8B, 0.66 to 0.74 (Figure 4). With their prompt, Qwen2.5-Math-7B starts at 0.64 and ends at 0.70.
- **Wang et al., [arXiv:2610.06851](https://arxiv.org/abs/2610.06851) v2 (2 December 2026).** Olmo-3-7B on MATH-500: 42% with no cue, 74.9% when the answer starts with "Okay", 78% with the full cue ". ¶¶ Okay", 75% after reinforcement learning (Sections 2.1 and 2.2, p. 4).
- That the coin taught "very little" is **our reading** of these results together, and the voice says "as far as I can see". It holds for this model and this test.

## Yue et al., [arXiv:2504.13837](https://arxiv.org/abs/2504.13837) v5 (24 November 2025), NeurIPS 2025

- Tsinghua University. Models from 7 to 32 billion parameters, trained by others with GRPO (Section 3.1). "RL-trained models outperform their base versions" at small k, and base models "consistently catch up and surpass" them (Figure 2).
- Lucky guesses: AIME answers are 0 to 999, so blind guessing would hit a given one 64% of the time in 1,024 tries (1 − 0.999^1024). Appendix C.2: Qwen2.5-7B, easily guessed problems removed (30 to 18), then the problems below 5% accuracy read by hand: 5 of 6 have at least one sound solution, one more is ambiguous.
- Commercial model: Magistral Medium against Mistral Medium 3, whose size "is not disclosed" (Section 4.6, p. 11, Figure 9). The gap "steadily narrows", and it isn't overtaken within 1,024 tries.

## Yang, *When Pass@k Crossovers Are Real, and Why*, [arXiv:2609.22547](https://arxiv.org/abs/2609.22547) v3 (3 November 2026; first posted 18 September 2026)

- Chen Yang, Department of Statistics, Texas A&M University. A preprint; we found no independent check.
- Four checkpoints used by Yue et al., on 1,000 problems (500 MATH-500, 500 from DeepScaleR's training collection), 128 tries: all cross visibly at 25 to 74 tries, three fail the test, the 7B one passes narrowly before correction for multiple tests and not after (Table 1; Section 3, Finding 1).
- Crossings that hold: DeepScaleR-1.5B and ProRL-1.5B on 1,060 new competition problems. Two 7B models show no supported loss (Finding 2).
- Four models trained by the author with GRPO from Qwen2.5-Math-1.5B, on 3,000 new problems: behind from 178 to 234 tries on, and 10 to 17 problems behind at 4,096 (Section 6.2, Table 4). One trained by imitation is 24 ahead.
- Gaps at 128 tries on the thousand problems, used for the bars: 7B −23, 14B −17, 32B −21 (p = 0.050), Llama 8B −6 (Table 1).
- The two problems: AIME 2024, ProRL-1.5B, 14/128 both before; 105/128 and 0/128 after (pp. 2–3).
- 2 to 3% of the problems solved before drop to zero, "converging onto a single repeated wrong answer" (on this benchmark that answer makes up about half of the replies, so the voice says "kept coming back to"); "on average, RLVR improves hard prompts" (p. 3).

## Yuan et al., *From f(x) and g(x) to f(g(x))*, [arXiv:2509.25123](https://arxiv.org/abs/2509.25123) v3 (19 December 2025)

- 25 functions, Llama-3.1-8B-Instruct, taught each one first by supervised training with the definitions hidden. The practice used one part of the functions, the test the other part (Section 3.2, p. 5), all of which the model had been taught singly.
- Practice on singles and pairs; test up to eight in a row (Figures 2 and 5).
- Copying (RFT, repeated training on correct solutions) on the same pairs: at most 2.6% on three in a row and 15% on two, against about 27 and 64% with rewards (Section 4.2).
- "Learning" for combining known skills: the authors say "new skills"; whether that counts is a matter of definition, and the voice gives an opinion as an opinion.

## Looked at, not used in the voice

- Zhang et al., [arXiv:2512.07783](https://arxiv.org/abs/2512.07783): gains "only when pre-training leaves sufficient headroom" and the practice sits at the "edge of competence". Abstract read.
- 2026 preprints on both sides, abstracts read: [2606.15455](https://arxiv.org/abs/2606.15455) (some unsolvable problems become solvable, more are lost), [2606.22317](https://arxiv.org/abs/2606.22317) (a curriculum with a teacher raises coverage by 9.8 points), [2610.39295](https://arxiv.org/abs/2610.39295) (a theorem, under its own assumptions, that every gain at one try has a price), [2604.14877](https://arxiv.org/abs/2604.14877) (with tools, the lead grows with the tries).
- ProRL, [arXiv:2505.24864](https://arxiv.org/abs/2505.24864): long training, one puzzle from 0 to 100% at 256 tries. Seen in a lecture's copy of its figure and in the abstract.
- Lin et al., [arXiv:2510.00237](https://arxiv.org/abs/2510.00237), Chu et al., [arXiv:2501.17161](https://arxiv.org/abs/2501.17161), and Karan and Du, [arXiv:2510.14901](https://arxiv.org/abs/2510.14901): abstracts read. The last one gets close to reinforcement learning by sampling the untrained model differently, which fits section 4.

## Corrections to the curriculum entry

- **"On two others, nothing happens":** both got worse, by 11.5 and 8.3 points.
- **"The trained model starts far ahead, and the untrained one slowly climbs past it":** true of the published curves, but the differences at the end are small. On AIME 2024 they are two problems out of thirty, and for three of four models they may be chance (Yang 2026).
- **"Often costs variety":** the loss found so far is concentrated on 2 to 3% of the problems.
- **The suspects:** there's a third explanation that the entry leaves out, the way the question is put. It covers most of the 21 points without any training.
- **Clipping:** two groups got opposite results when they switched it off.

## Couldn't verify

- That no lab has published such a comparison for its largest models: we searched on 2026-12-26 and found none. A Berkeley lecture from autumn 2026 ([Lecture 14](https://scalable-ai.eecs.berkeley.edu/F2026/assets/lecture_slides/lecture14.pdf), p. 48) says the same. The voice says "I haven't found".
- Oertell et al. 2025, *Heuristics considered harmful*, a blog post: cited from Chen et al.; not found by us.
- Whether the leaked problems are the reason for the coin's gain. The two groups disagree.

## Added after the audit

- [arXiv:2508.21188](https://arxiv.org/abs/2508.21188): random and false rewards also help without a leak, if the model already does well on the task (introduction read).
