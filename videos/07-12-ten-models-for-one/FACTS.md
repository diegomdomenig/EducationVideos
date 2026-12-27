# 7.12 · Facts

Read on 2026-12-26: papers as PDFs in the versions named below, OpenAI's and Google's cards as web pages through a tool that quotes from them, Anthropic's cards as PDFs. Page numbers are those of the PDFs. We trained and ran no model.

## Made up by us ("illustration")

- **The sheet of cloth**, its peaks and folds, and all heights in sections 3 to 6. It stands for one claim: all skills share the same weights, so a change for one can help or harm another.
- The lit road at night, the ring of towers, the people at the desks, the scales.

## The three lessons (sections 2, 5, 6)

Ma et al., *MOPD*, [arXiv:2606.30406](https://arxiv.org/abs/2606.30406) v1 (29 June 2026), Peking University, Xiaomi, University of Hong Kong and Renmin University; it says "Xiaomi and Peking University" in the voice.

| In the script | Source |
|---|---|
| Good examples first, then three lessons by trying | Sections 3.1, 4.1, p. 6; Appendix A, p. 15 (GRPO). Qwen3-30B-A3B-Base |
| Order instructions, maths, programs; same amount of practice as the experts | Appendix A, p. 15 |
| 98, 57, 78 percent in a row | 98 and 57: p. 7. 78: ours, from Table 2 with the paper's formula (77.9) |
| Most of the maths gap was there before the third lesson; it came to the maths a little worse and learned less | Figure 2, middle panel, read from the drawing's own coordinates: the row starts its maths lesson at 48.3, the expert at 49.9. Mean of the last six points: row 56.1, expert 58.6. End of the third lesson: 55.1 (Table 2: 55.2). So about 2.5 of 3.5 points were missing before the third lesson. The curves wobble by one or two points, and the first point is a single measurement. The authors stress the later part, p. 7: "Math accuracy degrades during the subsequent SWE stage" |
| "about four points on sixty exam problems" | Table 2: 59.22 − 55.21. AIME 2025 and 2026 have 30 problems each. By exam, the row's share is 33% and 81% |
| Few pages go a long way | p. 8: merging reached the teachers' level "within ∼25K IF samples and on SWE within ∼30K SWE samples, whereas Mix-RL requires the full 150–180K sample budget". The authors' claim |
| The team that came up with the merging | "MOPD (ours)", Table 2 |
| Averages 88 (mixed), 78 (row), 94 (merged) | Table 2: 0.8818, 0.7752, 0.9373 |
| Separate experts mean only one team restarts | Section 5, pp. 10–11: "Under joint multi-domain RL, a restart sends the entire run back to the start" |

One order only, no margins of error, and by the team that proposes the merging. The "instructions" lesson is AI-written rules to follow exactly.

## The recipes

| In the script | Source |
|---|---|
| DeepSeek: more than ten experts, one student released | [arXiv:2606.19348](https://arxiv.org/abs/2606.19348) v1, p. 5 ("mathematics, coding, agent, and instruction following"), p. 28 (this replaced the mixed stage), pp. 32–33 ("more than ten teacher models"). No comparison of student and experts found |
| "See-saw" | MiMo-V2-Flash, [arXiv:2601.02780](https://arxiv.org/abs/2601.02780), section 4.1, p. 11: "improving one skill causes regressions in others (the 'see-saw' effect)". Also Ma et al., p. 1 |
| InstructGPT: a third of a reading score lost, and the remedy | [arXiv:2203.02155](https://arxiv.org/abs/2203.02155), Table 14, p. 56, SQuAD 2.0 zero-shot, 175B: GPT-3 64.30, PPO 43.68, PPO-ptx 59.85. Told in 6.4 |
| Microsoft's last stage | MAI-Thinking-1 report, June 2026, section 3.5, p. 49: "further improves safety, over-refusals, and style"; "retain a small proportion of STEM and coding data in the RL mixture; we found both to be important, as reasoning performance on complex tasks otherwise degrades slowly over the climb". "Both" are this and a longer maximum length |
| Microsoft: three experts, and why | Same, section 3, p. 30: "To enable parallel development, we train three domain-specific specialist models". Merged by studying their pages (SFT), p. 49 |
| Tülu 3: examples, pairs (DPO), checker | [arXiv:2411.15124](https://arxiv.org/abs/2411.15124), November 2024. Pairs judged by a model, section 5 |
| R1: examples, checker, examples, checker and judge | [arXiv:2501.12948](https://arxiv.org/abs/2501.12948) v2, section 3 and Figure 2; second RL stage p. 8 |
| GLM-5: three kinds of practice, then its earlier selves as teachers | [arXiv:2602.15763](https://arxiv.org/abs/2602.15763), Figure 5 with text, and section 3.5, pp. 13–14: "the final checkpoints from the preceding training stages serve as teacher models" |
| Olmo 3: only instructions harms chat, a mixture doesn't | [arXiv:2512.13961](https://arxiv.org/abs/2512.13961), p. 51 and Figure 20, p. 52 (AlpacaEval, 7B). The picture shows directions only |
| Nvidia on mixing | Nemotron 3 Ultra, [arXiv:2606.15007](https://arxiv.org/abs/2606.15007) v1, section 3.3: "diluting the per-domain learning signal and making it increasingly difficult to balance training across domains" |
| 88 and 17 percent | Same, Table 5, p. 27: 65.8 → 71.7, teacher 72.5 (88.1%); 25.6 → 26.7, teacher 32.1 (16.9%) |
| Why only 17 | Same, p. 28: "When the missing capability requires reasoning paths that the student rarely samples …". "We believe": an explanation, not a test. The solutions were written by DeepSeek-V4-Pro |
| A few such pages beforehand hardly helped | Same, p. 27 and Table 4: a "very light SFT on data drawn from the teacher's training distribution"; the exam 26.7 with it, 26.3 without. On GDPVal and BrowseComp it helped a lot |
| Nvidia mixed first, then merged | Same, pp. 15 and 20; Table 5, column RLVR |
| Learning from choices is one teacher's main job | Same, "Chat Teacher", p. 24. Some of it also went into the teacher for instructions and facts (p. 25) |

## The other side (section 7)

Wang et al., Samsung Research, *To Mix or To Merge*, [arXiv:2602.12566](https://arxiv.org/abs/2602.12566) v4 (7 September 2026). Qwen3-4B-Base; maths, programs, science, instructions, tools. "Little inter-task interference", p. 2. GPU-hours in Table 2: 10,050.6 mixed, 17,230.4 for experts plus merging, 58.3%. Averages over nine tests in `experiments/shares.py`. With the same time, mixing 4.15 points ahead (p. 5).

That no public comparison exists at the size of the big labs is our search, not a proof. The closest we found is MiMo-V2-Flash, Figure 6, p. 19: two subjects, 50 steps, against ordinary practice with a score, not against a mixture of all subjects.

## The closed labs (section 8)

- **OpenAI**, GPT-6 Astra system card, 3 September 2026, section 2: "OpenAI reasoning models are trained to reason through reinforcement learning." No order or list of stages found in the card.
- **Google**, Gemini 4 Argon model card, 13 October 2026: the post-training data "included different types of instruction tuning data, reinforcement learning data, and human-preference data".
- **Anthropic**, system card for Claude Opus 5.6 and Sonnet 5.6, 21 December 2026, section 1.1, p. 11: "After pretraining, each model underwent substantial post-training and fine-tuning to make it an assistant whose behavior aligns with the values described in Claude's constitution". RL is mentioned elsewhere in that card (for example section 6.2), and "preference selection" by crowd workers in section 1.2, p. 12.
- **Earlier reports.** OpenAI, GPT-4.5 system card, 27 February 2025: "new supervision techniques combined with traditional methods like supervised fine-tuning (SFT) and reinforcement learning from human feedback (RLHF)". Anthropic, Claude Opus 4.6 system card, February 2026, section 1.1, p. 10: "a variety of techniques including reinforcement learning from human feedback (RLHF) and reinforcement learning from AI feedback".
- These are single documents. Other posts by the same companies may say more.

## Corrections to the curriculum entry

- "Four recipes on one canvas" is replaced by one question that the recipes answer.
- The entry's "imitation, then DPO, then RLVR" is right for Tülu 3 and Olmo 3. DPO's pairs in Tülu 3 were not votes by people.
- GLM-5 doesn't merge experts. It recovers skills from its own earlier stages.
- Microsoft (June 2026) merges experts without on-policy distillation.
- Shares of computing time for RL and pretraining are left out, as the entry suggests.

## Not verified

- The auditor read OpenAI's and Google's newest pages as raw text and confirmed both sentences. The GPT-4.5 sentence comes from a tool that returns quotations.
- Kimi K3 is named only in the description, from the reading in 7.10 and section 4.1, pp. 12–14.
- Any model or report that appeared after 26 December 2026.
