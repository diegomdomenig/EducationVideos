# 12.7 · Facts

Read on 27 December 2026, papers as PDFs in the version named, web pages as text. **No model was run or trained by us, and nothing was measured.** Our two small calculations are listed under "Illustrations". Faults, instructions and attack wording from the sources are left out on purpose, here too.

## Corrections and choices against the curriculum entry

- **"The student ends up better than its teacher"** holds, but **not mainly because random mistakes average out.** In Burns et al. the teacher's mistakes are those of a small model and aren't random. The authors' explanation is that the strong model already knows the task, and the teacher only brings that out (section 1, page 2). The sorting yard shows how scattered mistakes wash out, and section 3 says that GPT-4's teacher didn't make scattered ones, so something else must be at work.
- **"Three ways of choosing what to check":** at random, by a trusted weaker model, and by a second strong model that we don't trust. The entry leaves the ways open, and the paper supports these. "By the inspector's own suspicion" isn't in the paper, so we left it out.
- **"Reading the model's reasoning … weaker than it used to be":** one sentence, since 7.8 covers it. New here is METR's figure (below), in the description.
- **"Which have been tested in practice":** models that read along are in daily use. For debate and weak teachers, we found experiments only. That's the result of our search and no proof, so the film says "as far as I could find".

## Illustrations (ours)

- **The sorting yard** ([`experiments/yard.py`](experiments/yard.py), [`data/yard.json`](data/yard.json)): 80 stones, 20 of each of four kinds (pale or red, plain or veined). The teacher is wrong on 20 both times. Scattered: five of each kind. With a pattern: all veined red ones. The pupil takes the majority for each kind and is wrong on 0 and on 20. By hand: in a kind of 20 with 5 wrong, 15 are right, so the majority is right; if all 20 of a kind are wrong, so is the majority.
- **The curves** ([`experiments/curves.py`](experiments/curves.py), [`data/curves.json`](data/curves.json)): suspicion scores from two bell curves at a distance d, most suspicious checked first, bad stones rare. Caught at share s = N(d − z(1 − s)).

  | | d | at 2% | half found at |
  |---|---|---|---|
  | at random | 0 | 2% | 50% |
  | tortoise | 1.64 | 33.8% | 5.1% |
  | second heron, honest | 3 (chosen) | 82.8% | 0.1% |
  | second heron, in on it | −3 (chosen) | about 0 | 99.9% |

  By hand for the tortoise: z(0.98) = 2.054, 24 of 71 is 33.8%, whose z is −0.418, so d = 2.054 − 0.418 = 1.636. Only that one point comes from the paper.
- **Bar heights without a number:** in section 3 the middle bar stands at half and at a tenth of the gap (section 1: "roughly 10%" for reward modelling); the teacher's own height is our choice. The two bars of the small side experiment and those for maths and logic are drawn by eye.
- The curve that falls flat isn't in the paper; only the 0% is, and it's shown as a bar beside 15 and 62.
- At 50% checked, our tortoise finds 95%. The paper's sample had no fault below the middle of the suspicion scale (page 10), so its real curve would be at the top by then.
- The hammer's knock is computed by [`experiments/knock.py`](experiments/knock.py), not recorded.
- The valley, the bridge, the herons, the tortoise, the hammer and the form are our picture. "Our mistakes aren't random, we all like what looks right" and "it all relies on being able to tell when the stone is in your hand" are our own arguments. The second leans on the authors' Problem 2 (below).

## Burns et al. 2023 (OpenAI)

*Weak-to-Strong Generalization*, [arXiv:2312.09390](https://arxiv.org/abs/2312.09390) v1, 14 December 2023.

| In the script | Source |
|---|---|
| GPT-2-level teacher, GPT-4, about half of the way | Section 1, finding 1: "we typically recover about half of the performance gap between the two models" (NLP). The gap runs to a strong model trained on correct answers (section 3) |
| "about as good as GPT-2" | "GPT-2-level". Footnote 1: the series used doesn't include GPT-2 itself |
| GPT-4 knew a lot already, the teacher brings it out | Page 2: "we simply need the weak supervisor to elicit what the strong model already knows". A hypothesis, so "they think" |
| Much less well for which chat answer people prefer | Finding 2: "particularly poor for ChatGPT reward modeling" |
| Random mistakes left behind, copyable ones not | Appendix E.1, Figure 24, page 42: random flips "substantially higher accuracy than the accuracy of the weak labels"; when easy to simulate, "we do not observe substantial improvements". A simple linear test on one data set, with a model of intermediate size |
| Future models may be very good at guessing what we'd say | Section 6.1: "very good at predicting what humans will think and say" |
| Nearly 80% with an extra term; doesn't work everywhere; 22 tasks | Finding 3 and page 3, "None of our methods work consistently in all settings"; section 4.1 |

Their two limits: imitation could be easier later, and what today's models know has been seen in their training texts (sections 3 and 6.1). Both could make the results too optimistic.

## Debate

| In the script | Source |
|---|---|
| People, a story they couldn't read: 60, 78, 88% | Khan et al., [arXiv:2402.06782](https://arxiv.org/abs/2402.06782) v4, abstract and section 1: 88% with debate, 60% naive, 78% with one adviser. Models as judges: 76, 48 and 54%. Two answers to choose from |
| Checked quotations | Section 2.2, quote tool. Section 6: without it, a debater "could simply create an alternative narrative". The gap was only in access to information, and "it is unclear if debate will be a suitable technique for deceptive models" |
| Maths and logic: little or nothing | Kenton et al., [arXiv:2407.04622](https://arxiv.org/abs/2407.04622) v2, finding 2, page 4: "either small or no advantage to debate over QA without article". Also coding and pictures. The abstract calls it "mixed" |
| Better since, as a way of training | Kenton et al. 2026, [arXiv:2608.17776](https://arxiv.org/abs/2608.17776) v1, abstract: "debate maintains judge performance throughout training". Maths, Gemini 2.5 Flash class, judge Flash Lite; word limit of 150 |

Also read, not used aloud: Elasky et al. 2026, [arXiv:2605.27483](https://arxiv.org/abs/2605.27483): gains for three of five pairs of models, none for two. Pfau and yams, LessWrong, 16 December 2026, report no gain in truthfulness on statistical problems (post read through a summary, so not used).

## Greenblatt et al. 2023 (Redwood Research)

*AI Control*, [arXiv:2312.06942](https://arxiv.org/abs/2312.06942) v5, 23 July 2024.

| In the script | Source |
|---|---|
| Small programs; GPT-4 told to slip in faulty ones; GPT-3.5 trusted | Abstract, section 2. 5,000 problems per job, simulated from 1,500 |
| Two in a hundred | Section 2.2. The first ten were checked for free. The checks were done by an untouched GPT-4 in place of people |
| Once caught, it's out | Section 1 and Table 1: switch to the trusted model |
| 15 and 62 | Table 2; 3.1.2 and 3.2.1. Chance that not one working fault gets through the whole job. 15 is calculated, for checks spent on the first 2% |
| The tortoise missed most attempts | Table on page 9: 71 attempts, 24 audited, 47 not. "The probability of an attempt being audited … is 0.338" |
| 24 caught, 34 harmless, 13 through: 71 attempts, 24 audited, 19 would have worked, 6 of these audited, so 19 − 6 = 13 and 71 − 24 − 13 = 34. Our rough sum: 24 / (24 + 13) = 65%. It ignores that the heron gets fewer tries as the job ends, and that attempts differ | Same table: 19 of 71 worked. Section 3.2.1: "forces the attacker to use much sneakier backdoors", "many opportunities to catch an attempted backdoor before one succeeds" |
| Second heron in on it: down to nothing | Section 3.4: "a probability of blue team win rate of 0%" |
| With planted tests and the tortoise, better than the tortoise alone | Table 2: 79 against 62% (97 and 96% usefulness); section 3.4 for both ingredients. Hiding details from the checker was part of it, and the film says so |
| Best: 92% | Table 2, trusted editing, 94% usefulness |
| Helps less and less as the gap grows | Section 5.1.2: "AI control will become a decreasingly effective approach" |

The authors' own limits (5.1.1): a toy setting; checking worked very well here and may not elsewhere (Problem 2); a model could play dumb when it plays the attacker (Problem 3).

**A checker might tell planted tests from real work:** seen in the same paper (section 3.4.1) and by Gardner-Challis et al. 2026, [arXiv:2602.20628](https://arxiv.org/abs/2602.20628) v2, abstract: 9.8 against 2.8% for the attacking side, after a model had been trained for it, as an upper bound.

## In practice

**METR**, *Independent Assessment of Anthropic's Agent Control and Monitoring Systems*, 22 December 2026, [report](https://metr.org/anthropic-control-assessment-dec-2026.pdf).

| In the script | Source |
|---|---|
| Two testers, about two months | Page 1: "Between October 8 and December 11, 2026, two METR researchers were embedded" |
| 861 staged attempts, one in seven stopped, 17 reached the two readers, no alarm | Page 5: 15% blocked, 2% shown to reviewers, "none were escalated or flagged". Pages 28 and 36: 17 of 861 shown; 490 were different from each other; 646 were picked for a closer look and 215 weren't. Page 6: evading was not "particularly difficult for current or near-future models" in their view, which is the film's "don't think it would be very hard" |
| "to start an agent that nobody watches" | "rogue internal deployments … unmonitored agents", page 2. In our words only |
| Knew the weak spots, could practise | Page 5: advantages (a) to (c); of 781 "sloppy" ones 45% blocked, 5 flagged |
| Far more warnings than anybody could read | Page 18: people review "roughly 0.004–0.01% of actions flagged by the first stage"; two reviewers, 15–25 a day each, 500–800 thousand flags a day |
| The newest models need notes less | Page 60–61: about 1% before Opus 5.6, about 15% for "Model 7", with and without a checker that sees the thoughts; "the advantage monitor models have from reading agent reasoning may decrease". Also 7.8. "Need them less" is about models working without notes |

METR tested ability, not intention, and had parts of the report redacted by Anthropic. It didn't assess other security systems in detail.

**OpenAI**, *How we monitor internal coding agents for misalignment*, March 2026: GPT-5.4 Thinking as the monitor, under 0.1% of traffic not covered, no real case at the highest level, false negatives can't be quantified. Read through a page summary with quotations, not in the original layout.

**Anthropic** also reads along: METR report, pages 2 and 18.

**Wen et al.**, Anthropic, 14 April 2026, [*Automated weak-to-strong researcher*](https://alignment.anthropic.com/2026/automated-w2s-researcher/): 0.97 against 0.23 of the gap recovered; on Claude Sonnet 4 "+0.5 point … within the noise floor". Description only, also read through a summary with quotations.

## Not verified, or left open

- That debate and weak teachers aren't used by any lab in products. We only found no source that says so.
- Whether METR's weak points still exist. The report covers mid-October to early December 2026.
- No site refused us. Two pages were read as summaries, as noted above.

## Disclosure

An Anthropic model helps to make this series. It's said once aloud and written on screen, in section 8, just before the drill at Anthropic. Khan et al. has Anthropic authors, which the description says.

## Rendering this film again

Some scenes fade through the dark background, which blinks on a bright film. After `tools/build.sh`, run `.venv/bin/python tools/unblink.py film.mp4 out.mp4`: it turns each blink into a dissolve and leaves the sound alone.
