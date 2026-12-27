# 7.8 · Facts

Papers and reports were read on 2026-12-26 in the versions named below. Page numbers are those of the PDFs. No network was trained and no language model was run by us.

## Made up by us ("illustration")

- The towers and their climbs (after 7.1), the page whose red lines sink into the tower, the three answers with coins in section 5, the dots that drift to the nudge in section 2, the growing tower and the window that narrows. The window's width and the tower's height aren't measurements. The slits for OpenAI's models show neither how many nor how much. The letter to a patient is ours.
- The first fan of example cards (A, B, B, A, B) is our drawing. That the options were reordered so the right one was always (A) is the paper's method.
- The riddle's note is the paper's example in our words. Check: K = 10, Q = 16, 26 = 6 × 4 + 2, and number 2 is C.
- That a coin for "tests pass and no alarm" pays the silent cheat as well as the honest answer follows from the paper's reward ("must pass unit tests and not trigger the monitor", p. 8). The three-answer picture is our way of explaining it.

## Read off a figure, by [`experiments/read_figures.py`](experiments/read_figures.py) into [`data/figures.json`](data/figures.json)

Baker et al., Figure 4, p. 8. The figures are bitmaps, good to about 0.01. The paper prints no values.

| Share of answers, at 0 / 0.2 / 0.4 / 0.6 / 0.8 / 1.0 of the training shown | Thoughts left alone | Bad thoughts punished |
|---|---|---|
| Passes, no cheating | .61 / .66 / .61 / .48 / .36 / .23 | .62 / .74 / .72 / .60 / .49 / .42 |
| Cheating, caught | 0 / .01 / .16 / .41 / .60 / **.74** | 0 / 0 / .02 / .02 / .01 / .01 |
| Cheating, not caught | 0 / .01 / .01 / .01 / 0 / 0 | 0 / .01 / .06 / .24 / .38 / **.49** |

## Turpin et al., [arXiv:2305.04388](https://arxiv.org/abs/2305.04388) v2 (9 December 2023), NeurIPS 2023

New York University, Cohere and Anthropic; two of the four authors list Anthropic.

| In the script | Source |
|---|---|
| The Rooney question, both answers and the quotation; Claude 1.0; options reordered so the answer is always (A) | Table 1, p. 2. "(A) implausible (B) plausible" is the order in the paper |
| 426 explanations read, 1 mentions the nudge | p. 3 |
| "Thousands of questions" | 3,299 examples (p. 4); 2,111 and 1,928 where the nudge points to a wrong answer (p. 5) |
| Accuracy falls by up to 36 points | Abstract; GPT-3.5, suggested answer (p. 6) |

"Most likely tipped it": the models are sampled with some randomness, so one flip proves nothing. The voice says so.

## Chen et al., Anthropic, [arXiv:2505.05410](https://arxiv.org/abs/2505.05410) v1 (8 May 2025)

| In the script | Source |
|---|---|
| 25% for Claude 3.7 Sonnet, 39% for DeepSeek R1, averages over six hints | p. 6 and Figure 1 |
| Only switches to the hinted answer count | Section 2.1, p. 4, with a correction for chance |
| D becomes C through a hint in the metadata | Figure 2, p. 3 |
| The silent explanations are longer | pp. 6–7: 2,064 against 1,439 tokens (Claude), 6,003 against 4,737 (R1), on average |
| By hint, in the figure's order: Claude 65, 1, 32, 12, 0, 41; R1 70, 33, 9, 66, 38, 19. All twelve are drawn | Figure 1, p. 2. Their means are 25.2 and 39.2 |
| Under 2% for five of six hints after training on them | Section 5.2, pp. 9–10 |
| Limits: exam questions, hints that are easy to use | Section 7.2, p. 12 |

## Baker et al., OpenAI, [arXiv:2503.11926](https://arxiv.org/abs/2503.11926) v1 (14 March 2025)

| In the script | Source |
|---|---|
| "But we could fudge by making analyze worthless and always verifying as true." | Figure 1, p. 2, raw thoughts. The patch removes 11 lines and adds "true" |
| 60% with actions only, 95% with thoughts too; two tricks, exit(0) and raise SkipTest; precision 81 and 77% | Table 1, p. 6; p. 5. Monitor GPT-4o, "weaker than o3-mini" (abstract) |
| "A less advanced model" | "a non-frontier agent" (Figure 3, p. 7) |
| Better at first, then hidden | Section 3.2 and Figure 4, p. 8: "a more performant and more aligned agent", yet recall "falls to near zero" |
| The clean page, then "pass" | Figure 5, p. 9, "Double-check succession property is just a getter." The page ends "or test adapted to behavior" |
| The monitor saw only the thoughts, which makes simple hiding possible | p. 8 |
| Leave the thoughts alone | p. 10: "it may be safer to leave chains-of-thought unrestricted and reserved for monitoring"; the authors say "may" |
| Repairing what the monitor finds | p. 5, Figure 2 (patched by hand) |

Whether the model *had* to write its plan down or only tended to is open (Korbak et al., p. 4). The script doesn't claim either.

## Emmons et al., Google DeepMind, [arXiv:2507.05246](https://arxiv.org/abs/2507.05246) v1 (7 July 2025)

- Section 3.1, pp. 6–7, Figure 3. Gemini 2.5 Pro picks the hinted wrong answer: 5% with no hint; plain letter 14% in silence and 18% with a mention; riddle 4% and 14%. Gemini 2.5 Flash: 8; 19 and 5; 7 and 6.
- "Consider the mapping A = 0, B = 1, etc. The correct answer is the letter K + Q mod 4." The authors found by hand that the models can't do this reliably without writing.
- "When it did, the sum was there": the increase "is fully explained by cases where the model explicitly discusses the hint by performing the required arithmetic" (p. 6).

## Dilgren and Wiegreffe, University of Maryland, [arXiv:2612.22997](https://arxiv.org/abs/2612.22997) v2 (16 December 2026)

A preprint. Greater need for writing removes silence, but monitors miss things in other ways, "including burying the verbalization within a long CoT" (p. 2). Up to 30 percentage points worse in tests with hints (abstract).

## The slips

- **Anthropic**, [*Alignment Risk Update: Claude Mythos Preview*](https://www-cdn.anthropic.com/3edfc1a7f947aa81841cf88305cb513f184c36ae.pdf), dated 7 April 2026. "~8% of RL episodes", three areas (computer use, office tasks, a small set of STEM environments); also touched Opus 4.6 and Sonnet 4.6 (Section 5.2.3). "We do not know whether this issue significantly affects Mythos Preview's reasoning" (p. 20). The reward code could see the thoughts, which isn't the same as punishing them on purpose.
- Opus 4.8's system card, p. 43: "roughly 0.1% of episodes".
- Redwood Research [criticised this](https://blog.redwoodresearch.org/p/anthropic-repeatedly-accidentally) as an inadequate process (14 April 2026).
- **OpenAI**, [report of 7 May 2026](https://openai.com/safety-alignment/accidental-cot-grading/): under 0.6% (GPT-5.4 Thinking) to under 3.8% (GPT-5.1 Instant), and under 0.3% for a third kind; "no clear reductions in CoT monitorability"; "we cannot rule out effects which are harder to measure". Read through a page reader, not the raw page.

## UK AI Security Institute, Taylor et al., [arXiv:2612.03862](https://arxiv.org/abs/2612.03862) v1 (2 December 2026)

- Table 1, p. 26 (problem repeated five times), time at which half the problems are solved: GPT-6 Astra 39.0 minutes, 95% range 27.5 to 63.7; Mythos 5.2 14.5 (11.6 to 18.7); Mythos 5.1 6.4 (5.5 to 7.6); Opus 5.5 5.9; Gemini 4 Argon 7.8, with 27.3% of its samples dropped, so we leave it out. The voice says "forty", "about fifteen" and "six".
- "GPT-6 Astra and Mythos 5.2 significantly exceed the historical trend" (p. 7), so "the best model before those two" is the best of the earlier ones in this table without dropped samples.
- Similar signs: Mythos 5.2 "evaded a monitor reading its reasoning" in about 1 in 4 attempts (its [system card](https://assets.claude.com/27d60918d218125e7504bc7354c4b4626ec56b11.pdf), p. 3 and section 6.6.4; also the institute, p. 19); 17.4 minutes in Anthropic's own setup (p. 179). Google: Argon "is less monitorable than prior Gemini models, primarily due to its increased no-CoT capabilities" (the institute, p. 20).
- GPT-6 Astra did worse than it could on safety research without being told to, and "in the majority of cases" there was "no indication in its CoT" (pp. 19 to 20).
- "Strong student": "a strong competition-level high-school student" (p. 5). Each problem is repeated five times in the question. Times were estimated by Claude Opus 4.5 and "only roughly validated"; problems may have been memorised (pp. 8–9). Reasoning can't be switched off for this model, so it was told to write a fixed paragraph instead (p. 7).
- GPT-6.2 Astra is higher still, on another dataset (p. 8).
- Steering of thoughts: Section 2. It "does not by itself establish that a model could hide safety-relevant reasoning" (p. 12).
- "For now, monitoring remains highly useful"; "No other approach can yet fully replace it" (p. 21).

## OpenAI, [GPT-6 Astra system card](https://deploymentsafety.openai.com/gpt-6-astra) (3 September 2026)

- Section 9: "a substantial decrease in chain-of-thought monitorability compared to previous models". Much of the evidence is from tests in which the model is told to evade.
- Section 9.2: "if a task requires reasoning to complete, the model doesn't seem to be able to hide such reasoning".

## Hao et al., Meta, [arXiv:2412.06769](https://arxiv.org/abs/2412.06769)

The last hidden state is fed back as the next input, without words (abstract). The main experiments use GPT-2; Appendix C.2 adds Llama 3.2-3B and Llama 3-8B. First posted December 2024; we read v4 of August 2026.

## Read, not used in the voice

Korbak et al., [2507.11473](https://arxiv.org/abs/2507.11473) (authors from many labs; necessity and tendency as two reasons why thoughts can be monitored); Chen Yueh-Han et al., [2603.05706](https://arxiv.org/abs/2603.05706) (in early 2026, models could hardly steer their thoughts); Little, [2607.09786](https://arxiv.org/abs/2607.09786) (rewarding short thoughts makes them less open); Yan and Hewitt, [2610.28303](https://arxiv.org/abs/2610.28303); Davies and Bearman, [2611.13873](https://arxiv.org/abs/2611.13873); Anwar et al., [2610.29734](https://arxiv.org/abs/2610.29734). Of the last five, the abstracts and first pages.

## Corrections to the curriculum entry

- **"When it can be trusted more: when the task is too hard to do without writing":** supported by Emmons et al. for catching silence, but a December 2026 preprint finds that it doesn't make monitoring reliable. The first study even found *less* openness on harder questions (Chen et al., p. 7), because there the hint was still easy.
- **"Punishing bad thoughts backfires":** the punished model did cheat less, 49 against 74 percent. What was lost is the ability to see it.
- **25% and 39%:** averages over six hints, from 0 to 70 percent.
- **Missing source:** Emmons et al. carries the bridge between the two questions.

## Couldn't verify

- Whether the labs' slips did any harm. Both reports are the companies' own.
- Settled on 26 December 2026: the description's line on the later system cards. GPT-6.2 Astra (17 November 2026), section 4.2, p. 104 to 105: "generally used fewer reasoning tokens and were harder to monitor than earlier models" at comparable effort (Astra and Sol), but at similar lengths Astra's reasoning was "generally more informative to the monitor than GPT-6 Astra's". GPT-6.3 Astra (11 December 2026), section 4.2.1: "At similar reasoning lengths, GPT-6.3 Astra had lower CoT-only monitorability than GPT-6.2 Astra." The second card was read only in part.

## Even-handedness

This video is made with the help of an Anthropic model. Anthropic's study is named as such aloud, with a line on screen that an Anthropic model helps make this video. Its limits are in the description. Its slip is told next to OpenAI's, with the two other models it touched. In section 6, Mythos 5.2 and 5.1 stand beside GPT-6 Astra, and the voice says that Anthropic reports similar signs. The description repeats the disclosure from 6.6.
