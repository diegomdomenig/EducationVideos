# 6.4 · Facts

Papers were read on 2026-12-26 as arXiv PDFs, and page numbers are those of the PDFs. The quotations from the two OpenAI posts were compared with the live pages in the audit, and match word for word. No network was trained.

## Corrections to the curriculum entry

- **A formula for the backflip did exist.** The entry says so now, and it's right: OpenAI's post reports two hours of work and a flip that succeeds but is "a lot less elegant". The paper only says it's "unclear how to hand-engineer a reward function" for such behaviour (p. 2).
- **"900 clicks"** are 900 comparisons of two short clips ("queries" in the paper, "bits" in the post), "in less than an hour". They were made by the authors, not by hired raters.
- **The faked grasp is in the post, not in the paper**, and the post says "object", not "ball".
- **"A flipped sign":** two signs were flipped, the reward's and the KL penalty's. That's why the text stayed fluent. "As offensive as possible" is the entry's wording. The paper says "maximally bad output", and that it was sexually explicit text.
- **"1.3B preferred over the 175B GPT-3"** is the paper's wording, but it rests on an indirect comparison (see below).

## OpenAI, [*Learning from human preferences*](https://openai.com/index/learning-from-human-preferences/), 13 June 2017

| In the script | What the post says |
|---|---|
| Nine hundred choices | "Our algorithm needed 900 bits of feedback from a human evaluator to learn to backflip". A caption says "around 900 individual bits" |
| Two hours for a formula | "we took two hours to write our own reward function"; "though it succeeds it's a lot less elegant than the one trained simply through human feedback" |
| The hand | "a robot which was supposed to grasp items instead positioned its manipulator in between the camera and the object so that it only *appeared* to be grasping it" |
| White lines | "adding in visual cues (the thick white lines in the above animation)", to make depth easier to judge |

The post also says that such policies can "trick the evaluators". Nothing there says that the robot meant to, and the voice says that nobody had programmed it to cheat.

## Christiano, Leike, Brown, Martic, Legg & Amodei 2017, [arXiv:1706.03741](https://arxiv.org/abs/1706.03741)

| In the script | Source |
|---|---|
| OpenAI and DeepMind | p. 1 |
| Backflips, one after another, landing upright; under an hour | §3.2, p. 8: "This behavior was trained using 900 queries in less than an hour. The agent learns to consistently perform a backflip, land upright, and repeat." |
| Judged by the authors (description) | §3.2, p. 9: "These behaviors were trained using feedback from the authors." |
| The robot is a leg with joints | the "Hopper" of MuJoCo |
| The idea is older (description) | p. 2: "This basic approach has been considered previously" |

**A hundred letters** (description only): one choice of two is at most 1 bit, so at most 900 bits, or 112 letters at 8 bits each. Our arithmetic. By 1.1's measure a letter of English costs far less than 8 bits, so with a good guesser the sentence could be longer.

## Ziegler et al. 2019, OpenAI, [arXiv:1909.08593](https://arxiv.org/abs/1909.08593)

| In the script | Source |
|---|---|
| "Some of the same people" | Brown, Amodei and Christiano are on both papers |
| Best of four, sixty thousand labels | p. 2 |
| 84% against people's summaries on news (96% on Reddit) | Table 5, p. 8: "60k fine-tuned vs. reference summaries"; majority of 3 raters, 1,024 articles |
| The instruction | Appendix A.4, p. 16: "A summary is bad if it: Includes information that doesn't appear in the article". |
| 98% whole sentences on news (71% on Reddit) | §3.2.1, p. 9 |
| Copying as a quick check | p. 2: "some labelers check for copying as a fast heuristic to ensure a summary is accurate" ("It may also reflect"); p. 11: "Checking for copying is very easy, so labelers who check primarily for copying can work quickly." The authors' explanation, not measured. Their first one is that copying is the easiest way to be accurate (p. 2, p. 11), and the voice gives both |
| Nobody had told them that copying was bad | p. 11: "The labelers were told to penalize inaccuracy and redundancy, but were not told to penalize copying." |
| Copying is truthful | Table 8, p. 11, judged by the authors on 30 news articles: 29/30 accurate, supervised model 19/30 (Reddit: 26/30 and 8/30) |
| "A mismatch" | p. 11: "a mismatch between the notion of quality we wanted our model to learn, and what the humans labelers actually evaluated" |
| First three sentences win 60 to 40 on news (description) | Table 5, p. 8 |

**The flipped sign**, §4.4, "Bugs can optimize for bad behavior", pp. 12–13:

- "One of our code refactors introduced a bug which flipped the sign of the reward. Flipping the reward would usually produce incoherent text, but the same bug also flipped the sign of the KL penalty. The result was a model which optimized for negative sentiment while still regularizing towards natural language."
- "Since our instructions told humans to give very low ratings to continuations with sexually explicit text, the model quickly learned to output only content of this form, regardless of how innocuous the starting point was."
- "The authors were asleep during the training process, so the problem was noticed only once training had finished."
- The cord, p. 13: "A mechanism such as Toyota's Andon cord could have prevented this, by allowing any labeler to stop a problematic training process." So raters may well have seen the output; don't say that nobody was watching.
- The paper gives **no running time**, so the voice gives none, and shows no text: only blank bars. "Stories" are excerpts from novels; the task was "positive and happy" continuations (§3.1.2, p. 6).
- "Between them, the two mistakes left the leash still pulling" is our wording for the net result that the paper reports. "The training itself had worked very well" is our reading.

## Stiennon et al. 2020, OpenAI, [arXiv:2009.01325](https://arxiv.org/abs/2009.01325)

| In the script | Source |
|---|---|
| It quotes the mismatch | §3.3, p. 5, word for word |
| Chat room, feedback | §3.3, p. 5: "answer their questions in a shared chat room, and provide regular feedback on their performance" |
| Longer summaries; about 65% after allowing for length | §4.1, p. 6: "our 6.7B model summaries are still preferred to the reference summaries ~65% of the time"; the control lowers the preference "by ~5%". It's a statistical model fitted to the existing votes (Appendix F); nobody voted again |

## Ouyang et al. 2022, InstructGPT, [arXiv:2203.02155](https://arxiv.org/abs/2203.02155)

| In the script | Source |
|---|---|
| About 40 contractors, a screening test | §3.4, p. 7; Appendix B.1 |
| "mostly English-speaking people living in the United States or Southeast Asia" | §5.2, p. 18 |
| They agree about 73% of the time | p. 8: training labelers 72.6 ± 1.5%, held-out labelers 77.3 ± 1.3% |
| Requests | §3.2, p. 6: mostly prompts typed into the Playground, using an earlier InstructGPT. Test prompts come from customers who aren't in the training data. 45.6% generation, 12.4% open questions, 11.2% brainstorming (Table 1) |
| Disadvantage for GPT-3 | §3.6, p. 10: "it's likely that they disadvantage the GPT-3 baselines". On GPT-3's own prompts, "our results do not change significantly" (§4.1, p. 11) |
| Not the right people as such | §5.2, p. 18: "We are not claiming that researchers, the labelers we hired, or our API customers are the right source of preferences." |

**The headline result.** p. 1: "In human evaluations on our prompt distribution, outputs from the 1.3B parameter InstructGPT model are preferred to outputs from the 175B GPT-3, despite having 100x fewer parameters." The text gives **no percentage** for this pair. Figure 1 (p. 2) shows how often each model beats a third one, the 175B model trained on demonstrations.

**READ OFF FIGURE 1, p. 2, by measuring pixels against the axis marks, about ± 0.01. Not in any table.** Every one is a share of wins against the 175B model trained on demonstrations:

| Model | Win rate | Text |
|---|---|---|
| InstructGPT 1.3B (PPO-ptx) | 0.53 | "about fifty-three" |
| GPT-3 175B | 0.24 | "about twenty-four" |
| GPT-3 175B with a helpful prompt | 0.41 | "about forty-one" |
| 175B, feedback only (PPO) | 0.63 | "about sixty-three" |
| 175B, with the remedy (PPO-ptx), which is InstructGPT | 0.66 | "sixty-six" |

The screen says "read off Figure 1". The only direct percentages in the text are for equal sizes: 85 ± 3%, or 71 ± 4% against GPT-3 with a prompt.

**The side view: Table 14, p. 56, zero-shot, 175B.** Checked on the page itself.

| Test | GPT-3 | feedback only (PPO) | with the remedy (PPO-ptx) |
|---|---|---|---|
| **SQuADv2 (F1), used in the voice** | **64.30** | **43.68** | **59.85** |
| French to English (BLEU) | 38.92 | 24.16 | 34.28 |
| DROP (F1) | 27.53 | 13.08 | 15.23 |
| QuAC (F1) | 42.55 | 34.52 | 41.60 |
| HellaSwag | 0.781 | 0.743 | 0.807 |
| SST | 0.898 | 0.920 | 0.900 |
| Winograd (WSC) | 0.740 | 0.683 | 0.731 |
| RTE | 0.563 | 0.704 | 0.668 |

- "About a third": (64.30 − 43.68) / 64.30 = 32%.
- Raters hardly saw a difference: §4.1, p. 11, "Adding updates on the pretraining mix during PPO does not lead to large changes in labeler preference". The two points of Figure 1 lie within each other's error bars.
- The remedy: updates on the original pretraining text are mixed in. The paper's name for the loss is "alignment tax" (p. 3 and §4.2).
- Not a full cure: §4.2, PPO-ptx "still lags behind GPT-3 on DROP, SQuADv2, and translation". "A few others" are DROP and translation.
- "The authors had looked from the side" is our picture for their tests on public datasets.
- Truthfulness, description: §4.2, p. 13, the 1.3B PPO-ptx model "performs slightly worse than a GPT-3 model of the same size".
- Training put helpfulness first, final evaluation truthfulness and harmlessness: §3.4, pp. 7–8, and B.2, p. 36.

## OpenAI, [*Introducing ChatGPT*](https://openai.com/index/chatgpt/), 30 November 2022

- "We trained this model using Reinforcement Learning from Human Feedback (RLHF), using the same methods as InstructGPT, but with slight differences in the data collection setup."
- "ChatGPT is fine-tuned from a model in the GPT-3.5 series". Not in the voice.
- On wordiness: "These issues arise from biases in the training data (trainers prefer longer answers that look more comprehensive) and well-known over-optimization issues." Two causes, so the voice says "partly".
- We claim nothing else about how ChatGPT was trained, and don't say that this method alone made it usable, as the entry's question does.

## Illustrations. Label them on screen

- The hand, the ball, both flips, all clips, pages and summaries, the phone. The summaries and answers are blank bars, because **no model output may be invented under a paper's name**.
- The two blocks in section 6: width is the value read off Figure 1, depth is Table 14, and each side has its own scale, which starts at zero.

## Our reading

- The camera as the thread is ours. The papers don't compare the grasp with copying, length or chatbots.
- That a chatbot's reader sits behind the camera is an analogy, not a finding. The evidence on flattery is in 6.3.
- "A group at Stanford" in 2023 is Rafailov et al., [arXiv:2305.18290](https://arxiv.org/abs/2305.18290), the subject of 6.5.
