# 11.1 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the arXiv PDF. **We ran and measured nothing.**

## The opening question
| Claim | Source |
|---|---|
| "A virus such as influenza which emerges suddenly and spreads globally is called:" Epidemic, Endemic, Pandemic, Zoonotic. Key: B | MMLU, virology, test set, row 77 (counted from 0) of [`cais/mmlu`](https://huggingface.co/datasets/cais/mmlu), read in the public dataset viewer, `answer: 1`, so B. Word for word on screen. The narration adds "or" |
| The key is wrong | Our own check: the CDC's definitions ([Principles of Epidemiology, lesson 1, section 11](https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson1/section11.html)): endemic is "the constant presence and/or usual prevalence of a disease or infectious agent in a population within a geographic area", pandemic is "an epidemic that has spread over several countries or continents, usually affecting a large number of people". So C is the only fit |
| The audit agrees | Gema et al. 2024, [arXiv:2406.04127](https://arxiv.org/abs/2406.04127) v3, Figure 4, p. 5: example for "Wrong Groundtruth", ground truth B, correct answer C. In [MMLU-Redux 2.0](https://huggingface.co/datasets/edinburgh-dawg/mmlu-redux-2.0): `wrong_groundtruth`, correct C, "Bad annotation", source *Human Virology 5e* |
| "Nearly the opposite" | Our wording. Small flaw we mention: it's the outbreak that's a pandemic, not the virus |
| Still uncorrected | In `cais/mmlu` on 27 December 2026. MMLU-Redux flags it. We didn't check other copies |

## The exam with twenty questions
**Our own example.** Two wrong keys among 20. Perfect mind: 18 of 20 = 90%. Second student: 16 true answers, all on sound questions, and four mistakes, two of which match the wrong key: 16 + 2 = 18 of 20. The rule: with 18 sound questions, more than 18 points require at least one point on a broken question, and there only the wrong answer earns one. This assumes one right answer for each question and one point for each.

## MMLU and the audit
| Claim | Source |
|---|---|
| 57 subjects; collected by students from free sources online | Hendrycks et al. 2020, [arXiv:2009.03300](https://arxiv.org/abs/2009.03300), section 3, p. 3: "manually collected by graduate and undergraduate students from freely available sources online" |
| 14,000 questions | 14,042 in the test set as published (Gema et al., Table 5, p. 18). Hendrycks et al. give 14,079, and 15,908 with the practice questions |
| 100 questions from each subject, 5,700 in all, 14 people | Gema et al., p. 2 ("14 human experts") and Appendix B, p. 14. They looked for the original source and decided for themselves whether to follow it |
| What counts as an error | Section 2.1, p. 2: unclear question, unclear options, no correct answer, several correct answers, wrong ground truth |
| Virology: 57 of 100 | Table 5, p. 18: unclear question 14, unclear options 2, none correct 4, several correct 4, wrong key 33. Page 4 says 30 and 15 for two of these; we use the table, which agrees with the dataset |
| 6.5% | Abstract and Table 5: 6.49%, weighted by the size of the subjects. Unweighted, "more than 9%" (p. 4) |
| Only about 2 of the 6.5 are plain errors of the key | Table 5, "Total": 2.47 + 0.44 + 0.62 + 1.54 + 1.42 = 6.49. Wrong key 1.42 + none correct 0.62 = 2.04 |
| Band from 93.5 to 98 | **Our reading**: 100 − 6.49 = 93.5 if every flawed question is lost; 100 − 2.04 = 98.0 if every unclear one is won. The paper names no ceiling |
| 60 in virology, 93 on the sound questions | Table 2, p. 7, GPT-4 Turbo (2024-04-09): 0.60 → 0.93. Claude 3.5 Sonnet 0.60 → 0.91, GPT-4o 0.60 → 0.91, GPT-4 0.60 → 0.86 |
| How sure are the auditors | Three annotators agreed with Cohen's kappa 0.67 in virology (Table 1, p. 4). "Limitations", p. 9: may be "prone to the personal biases of the annotators" |

## The curves
| Curve | Points and source |
|---|---|
| MMLU, best published at the time | GPT-3 43.9 (2020, Hendrycks et al., p. 2); Gemini Ultra 90.0 (Dec 2023, [Google](https://blog.google/technology/ai/google-gemini-ai/), "the first model to outperform human experts on MMLU"); Gopher 60.0 (Dec 2021) and GPT-4 86.4 (Mar 2023), as listed in [Epoch's benchmark data](https://epoch.ai/data/benchmark_data.zip) from the makers' papers; o1 91.8 (Dec 2024) and o3-high 93.3 (Apr 2025), OpenAI's [simple-evals](https://github.com/openai/simple-evals) table, no longer updated since July 2025. Test conditions differ. A curve that flattens at 93 fits a ceiling but doesn't prove one |
| GPQA Diamond | Epoch's own runs (same file): GPT-4 35.7 (Mar 2023), GPT-4o 48.9 (May 2024), o1 76.8 (Dec 2024), Gemini 3 Pro 92.6 (Nov 2025), GPT-6.2 Astra 96.8 (Nov 2026, still the best on 27 December) |
| Humanity's Last Exam | Epoch's list (same file): 4.6 (Sep 2024), o3 20.3 (Apr 2025), Gemini 3 Pro 37.5 (Nov 2025), GPT-6 Astra 54.8 (Sep 2026). Then [Artificial Analysis](https://artificialanalysis.ai/evaluations/humanitys-last-exam): Claude Fable 5.2 74.3 (model of Nov 2026), on 2,158 of the 2,500 questions, without pictures, undated. Drawn as a hollow dot |

| Claim | Source |
|---|---|
| GPQA: written and checked by people holding or pursuing a PhD | Rein et al. 2023, [arXiv:2311.12022](https://arxiv.org/abs/2311.12022), abstract and section 2. Epoch's review covers the Diamond set, 198 questions |
| Ceiling 97.5; 16 flawed questions; quotation | Epoch AI, [review of GPQA Diamond](https://epoch.ai/benchmarks/gpqa-diamond/review), 16 November 2026: "With top models near the resulting 97.5% ceiling, the benchmark now mostly tests how they handle these ambiguous questions." 182 sound + 9 inferable + 4 × ½ = 193 of 198 |
| 22 of 48 defective | Epoch AI, [review of Humanity's Last Exam](https://epoch.ai/benchmarks/hle/review), 11 August 2026: random sample, 12 "impossible to answer correctly as written", 10 that can mark a right answer wrong, 5 of those also a wrong answer right. Verdict "Flawed". Original version, not HLE-Verified or HLE-Rolling |
| No ceiling given | The sample took six questions from each of eight fields: defective were 2 in biology, 3 in chemistry, 4 in computer science, 5 in engineering, 4 in the humanities, 1 in mathematics, 1 in "other", 2 in physics. The exam is about 41% mathematics (Phan et al. 2025, Figure 3), so weighted by field the share would be nearer 35% than 46% (**our estimate**), with a wide margin, and some defective questions still give points. So the picture has a band without an edge and no number |
| "Some of those points may well have come from broken questions" | **Our reasoning**, and worded as a possibility. The 74.3 comes from the part without pictures |
| Claude models looked for candidates | In both reviews Epoch had models search first (Claude Opus 5.5 for GPQA, Claude Fable 5 for Humanity's Last Exam) and people confirmed. Said in the description |
| Guessed what was meant, or seen before | **Not shown for this exam.** For GPQA, Epoch reports models that "acknowledge that a question is flawed and answer the version the writer most likely intended", and traces where a model claims to remember the answer |

## ARC
| Claim | Source |
|---|---|
| Chollet's argument | Chollet 2019, [arXiv:1911.01547](https://arxiv.org/abs/1911.01547), p. 27: "The intelligence of a system is a measure of its skill-acquisition efficiency over a scope of tasks, with respect to priors, experience, and generalization difficulty." |
| **Our own puzzle** | 6 × 6, (row, column) from the top left. First: bright edge at the bottom, squares (1,2) (3,2) (3,5) → (5,2) (6,2) (6,5). Second: edge on the right, block (5,5), squares (2,1) (5,3) → (2,6) (5,4). Third: edge at the top, block (2,5), squares (4,2) (6,2) (5,5) → (1,2) (2,2) (3,5). Checked with a few lines of code. Stacking is shown in the first, the block in the second. Not from ARC |
| GPT-4o 5% on ARC-AGI-1 | ARC Prize, [2026 results and analysis](https://arcprize.org/blog/arc-prize-2026-results-analysis), 4 December 2026 |
| Best today: 98.5% on version 1, 95.8% on version 2 | [Leaderboard](https://arcprize.org/leaderboard), semi-private sets, 27 December 2026 |
| Version 3, March 2026; people 100%, best AI 0.51% | [Announcement](https://arcprize.org/blog/arc-agi-3-launch), 25 March 2026: "There are no instructions, no rules, and no stated goals." |
| 86.6% with the plain setup | Leaderboard, "Standard": Claude Opus 5.6 (21 December 2026), then GPT-6.3 Astra 83.0. On the curve: GPT-5.6 Sol 7.8 and Claude Opus 5 30.2 (July), GPT-6 Astra 62.7 (September). **An Anthropic model helps make this series, so the picture says so** |
| Three labs at 99 or more | Leaderboard, 27 December 2026, provider's adapter: Claude Opus 5.6 100.0, GPT-6.3 Astra and GPT-6.2 Astra 100.0, Gemini 4 Carbon 99.1. The first was GPT-6 Astra with 99.9 on 3 September ([ARC Prize](https://arcprize.org/blog/astra)). In a run at "max" (98.6) it needed fewer moves than the median person on 96.0% of the levels (description only) |
| Passed within nine months | 25 March to 27 December 2026. With the adapter it had already happened by 3 September; with the standard setup the best is 86.6. The contest's grand prize ($700,000, offline programs) wasn't awarded; best entry 72.56% |
| "Proof of achieving AGI" | [ARC Prize, 3 September 2026](https://arcprize.org/blog/astra). "It does not represent the complexity and open-endedness of the real world." Also: "we are not claiming that it is AGI", and at the launch they had said that saturating it wouldn't be "proof of achieving AGI" |
| The score counts moves, not only finished levels | [ARC Prize, 14 April 2026](https://arcprize.org/blog/arc-agi-3-human-dataset) |

## Better than the experts?
| Claim | Source |
|---|---|
| Experts about 90 on MMLU | Hendrycks et al., p. 3: "approximately 89.8%", from the 95th percentile of real test takers, and "an educated guess when such information is unavailable" |
| Above it since the end of 2023 | Google, December 2023: Gemini Ultra 90.0 (see the curves). It's a claim about the average of the exam |
| Oxford study | Bean et al., *Nature Medicine* 32, 609–615, 9 February 2026 ([PMC12920132](https://pmc.ncbi.nlm.nih.gov/articles/PMC12920132/)). We read the preprint in full ([arXiv:2504.18919](https://arxiv.org/abs/2504.18919) v1) and only a summary of the journal version. 1,298 people, ten scenarios, GPT-4o, Llama 3, Command R+ |
| 95% alone, a third together, 47% without | Preprint, pp. 1, 3–4: "94.9%"; "at most 34.5% of cases compared to 47.0% for the control". What to do next (as opposed to which illness): 56.3% alone, no difference between the groups. The models gave 80% or more on matching exam questions where people reached less than 20% (p. 10) |
| The two conversations | Preprint, Table 4, p. 28, GPT-4o, scenario "subarachnoid haemorrhage". "Only the second participant mentions that the headache came on suddenly." The replies: "Try resting in a dark, quiet room", "Seek immediate medical attention". The two messages differ in other words as well, and the same model can answer the same message differently, so nobody can say what caused the difference, and the narration says that. The authors give the pair as an example of inconsistent answers |
| An emergency either way | [NHS, Headaches](https://www.nhs.uk/conditions/headaches/) (reviewed 17 April 2024): call 999 or go to A&E for a headache with, among other signs, a stiff neck or bright lights that bother you. The page on [subarachnoid haemorrhage](https://www.nhs.uk/conditions/subarachnoid-haemorrhage/) says the same. Our page on screen is shortened and says so |
| What the others used | Journal version: "most participants used a search engine or went directly to trusted websites, most often the NHS website" |

## Corrections to the curriculum entry
- **"If 6% of the key is wrong, a perfect mind scores about 94%"** is right as arithmetic but not for MMLU. Of its 6.5% flawed questions, only about 2 points are wrong keys or missing answers. The ceiling lies somewhere between 93.5 and 98. For GPQA Diamond, Epoch turns 8.1% flawed questions into a ceiling of 97.5.
- "Over half of those it checked in virology": right, 57 of 100.
- ARC-AGI no longer shows a lasting gap: all three versions are close to solved, the third one with a maker's own setup.

## Invented for the pictures
Which of the hundred or 48 questions are flawed, the letters on the eight sheets, the wall of puzzles and the small game, the learning curves, the two paths with few and many moves, the newspaper page, and models A and B. Each carries "illustration", "invented" or "our own" on screen.

## Not verified
- How any particular model answers the opening question. The row of models in section 1 is an illustration.
- That the 74.3% on Humanity's Last Exam was run without tools; the page doesn't say. It has no date either.
- Gopher and GPT-4 on MMLU come from Epoch's table, not from the papers themselves.
