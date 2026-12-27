# 11.7 · Facts

Second version, after the audit.

Checked at the source on 27 December 2026 unless marked. **No language model was run and no network trained.**

## Whose data, and may we use it?

| Data | Licence | What we do |
|---|---|---|
| METR, Time Horizon 1.1, [`task_results_1_1.yaml`](https://metr.org/assets/task_results_1_1.yaml), linked from [the time horizon page](https://metr.org/time-horizons/) as "Raw data available here" | On that page: "The data and plots on this page are licensed under CC BY 4.0. Please attribute to METR." | A selection is in [`data/lanterns.json`](data/lanterns.json), with source, licence and changes, made by [`experiments/lanterns.py`](experiments/lanterns.py). Drawn in sections 2 to 4 with "METR, CC BY 4.0" on screen |
| METR, the JSON files behind the charts of the update of 20 November 2026 | **None stated.** The page's footer says "All rights reserved" | Not in this folder. We only state counts and our own results, in [`data/one_lantern.json`](data/one_lantern.json), made by [`experiments/one_lantern.py`](experiments/one_lantern.py). The lanterns of section 5 are our drawing and say so |

## The method: Kwa et al., [arXiv:2503.14499](https://arxiv.org/abs/2503.14499) v3, and [METR's page](https://metr.org/time-horizons/)

| Claim | Source, word for word |
|---|---|
| What a point is | Page: "The task-completion time horizon is the task duration (measured by human expert completion time) at which an AI agent is predicted to succeed with a given level of reliability." Paper, section 3.1: logistic regression on the logarithm of the human time |
| **Not how long an AI can work alone** | Page, questions: "Does 'time horizon' mean the length of time that current AI agents can act autonomously?" "No. The 50%-time horizon is the length of task in our suite (measured by how long it takes a human expert) such that we'd predict with 50% confidence that the model could complete the task. It's a measure of the difficulty of a task, rather than the time an AI spends to complete the task." |
| Several times faster | Page: "AI agents are typically several times faster than humans on tasks they complete successfully" |
| People were paid and timed | Page: "For the majority of our tasks, we estimate the duration it takes a human expert to complete the task by contracting humans to attempt the task and taking the geometric mean of their successful completion times." "About 5 years of relevant experience" on average. The shortest tasks were timed by METR's own staff (paper, appendix C). 29% of the 228 tasks have an expert's value instead (Nguyen & Fithian, section 2.2) |
| Tasks | Paper: 170. Version 1.1 (January 2026): 228 in the results file. Software, machine learning, security |
| Doubling every seven months | Paper, abstract: "approximately every seven months since 2019". Section 3.2: 207 days, 95% interval 166 to 240 |
| Twelve tasks from 90 minutes to 3 hours: 3 always, 6 never, 3 sometimes | Our count in version 1.1 (`data/lanterns.json`) |
| METR's own version of that | Page: "on tasks that take a human expert 90 minutes to 3 hours, a GPT-5 agent (with time horizon of around 2 hours and 17 minutes) succeeds 100% of the time for around one-third of the tasks, fails 100% of the time for around one-third of the tasks, and sometimes succeeds and sometimes fails on the remaining third". **The 2 h 17 is the older version**; the film's post stands at 3 h 23 (version 1.1). In the description only |
| Low-context people | Page: "a new hire or freelance contractor". Paper, appendix C.2: maintainers were 5 to 18 times faster |

**From the 1.1 file** (minutes): "count the word 'the'" 2.0 · `sql_injection/userdata_flask` 27.4 · `file_recovery/default` 345.6 · longest `robot_control/default` 1,800. **The pictures of the tasks follow their names, since most of the tasks themselves are private.** The file recovery task is described in a [METR note of 19 December 2026](https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/): "fill in all the missing sections of extract_files.c".

GPT-5, lit if at least half of the tries worked: under 1 minute 67 of 67, 1 to 60 minutes 83 of 88, 1 to 4 hours 9 of 18, 4 to 16 hours 22 of 50, 16 hours or more 0 of 5.

Posts from the file: GPT-4 (March 2023) 4.0 minutes, o1 38.8, GPT-5 203 (3 h 23), Claude Mythos Preview (early) 1,039 (17.3 h; the page's summary file says 1,045, range 509 to 3,304). On the page since 8 May 2026: "Measurements above 16 hrs are unreliable with our current task suite." So the film says "more than sixteen hours". Five of the 228 tasks have 16 hours or more. The page is "no longer actively updated" (8 September 2026).

## The newest point: [METR, 20 November 2026](https://metr.org/blog/2026-11-20-q4-2026-capability-update/)

Kinniment et al., *AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure*.

| Claim | Source |
|---|---|
| **The curriculum's figures are right, and METR's own** | Appendix B, table: GPT-6 Astra "40 h (13–2645)", Opus 5.5 "39 h (12–1253)", 95% intervals, TH1.1 and TH2 together |
| Doubling every 3.6 months | "3.61 months (95% CI 2.08-4.94)" |
| Few times measured | "Human baselines are directly used for only 9% of our estimates". "a mix of successful human baselines (3 tasks) and researcher estimates of score given time (31 tasks)". "The required expertise and time commitment made recruitment difficult" |
| **METR's explanation of the wide range** | "when there are few points far out in time, the logistic fit has little information to determine when it should fall to low values. When this happens, the logistic fit flattens out, pushing point estimates longer and widening the CIs." Longer estimates for the hardest tasks lower the points to 29 to 32 h |
| Specialists | "On all three tasks we formally baselined, the best model outperformed every human baseliner." Seven attempts, $200 to 350 an hour, about $90,000. "some aspects of our tasks are artificially unfriendly to humans" |
| No invented task was useful enough | "None of the tasks agents produced were sufficiently useful to us to warrant inclusion in this post." |
| Too generous | Models "give inappropriately high scores when the task is made by a stronger, or similarly strong, model". Opus 5.5 rated Astra's tasks "about 0.2 (out of 1) more highly than our human". "The most straightforward explanation" is poor judgement; METR names another, that strong models may mislead weaker judges. Hence "probably" |
| Judgement weaker, but not simply | METR also saw "good judgment (of unclear generality) on some ML tasks" and thinks that models are "underelicited" here |

**Our counts and sums** (from the data behind Figure 26, standard estimates): 182 tasks with 250 finishing lines. METR's text speaks of 222 and 36 tasks; the chart uses those that count for the fit. **Five tasks have a line at 40 hours or more**: `budget_nanogpt`, `slay_the_spire/win_rate`, `minecraft_bot`, `train_a_program`, `make_eval`. At such a line, both models succeed only on the first. Our refit gives METR's 40.3 and 39.0 exactly.

| 50% point, hours | GPT-6 Astra | Opus 5.5 |
|---|---|---|
| All tasks | 40.3 | 39.0 |
| Without the training script (five lines) | **24.3** | 24.7 |
| Without the card game (win rate task, 17 lines) | **81.6** | 88.5 |
| Without one of the other three | 51.5 to 56.4 | 48.4 to 51.9 |
| Four in five on the same curve (in the film, section 10) | 4.7 | 4.1 |
| Our resampling of task families, 95% | 13 to 2,205 | 12 to 1,512 |

**Weights.** METR's file gives every line a weight, and lines from about 38 hours up weigh about 8.5 times as much as the rest. We found no explanation. When we take a task away, the other weights stay as they are. If the far lines kept their total weight instead, the auditor gets about 20 hours without the script and 63 without the card game. So the film says "about twenty-four" and "about eighty". The auditor's own refit gives the same 40.3, 39.0, 24.3 and 81.6. The curves behind the film's ribbons are our own fits, in [`data/ribbons.json`](data/ribbons.json).

**Two sets of tasks.** METR: "Since TH2 is more difficult, any given model has a lower 50% time horizon on this combined suite compared to on TH1.1 alone." METR gives no combined number for Claude Mythos Preview, so the film lets the post slip back without one. At 80%, METR publishes 21.6 hours for version 1.1 and 5.4 hours for the new tasks that can be checked automatically, but nothing for the combined set.

## Anything newer?

We went through METR's posts and notes up to 22 December 2026 and found no newer time horizon. There is a newer METR report inside Anthropic's [*System Card: Claude Opus 5.6 and Sonnet 5.6*](https://www.anthropic.com/system-cards) (21 December 2026), section 2.4.1, p. 38 to 45. It gives no time horizon, but: "On Making METR Tasks, [Opus 5.6] gets a higher score than public models, with one generated task near the bar for inclusion in METR's task suite" (p. 40). The tested version "was stronger on AI R&D capabilities than the released model" (p. 38).

## Is the scale straight? Nguyen & Fithian, [arXiv:2610.12466](https://arxiv.org/abs/2610.12466) v1, 8 October 2026

26 models, 228 tasks. "it is nearly flat in a region from 2–30 min but close to linear elsewhere. Hence, a time-horizon jump from 3 min to 30 min is much easier than one from 30 min to 5 hours despite the same multiplier of 10×" (abstract). On longer tasks: "there is no a priori reason that newly constructed, longer tasks should preserve the approximately linear relationship" (section 4). They don't challenge the exponential growth over time. In the description only.

## Paid projects: Remote Labor Index, [arXiv:2510.26787](https://arxiv.org/abs/2510.26787) and [leaderboard](https://labs.scale.com/leaderboard/rli)

| Claim | Source |
|---|---|
| 240 projects, median 11.5 hours (mean 28.9), from freelancers | Leaderboard and paper |
| How it's judged | "Does the alternative satisfy the brief at least as well as the reference, such that it would be accepted by a reasonable client?" By people, majority of three, 94.4% agreement |
| Left out | "projects requiring physical labor, long-term evaluation, or direct client interaction" |
| 2.5% at the start | Manus, October 2025 |
| **Best now: 52.92%, Claude Opus 5.6** | Leaderboard, read on 27 December; entry dated 23 December 2026 in the page's data. System card p. 249: "52.9% (127 of 240 projects)", run by Scale AI, 21.3% for Opus 5.5. Then Claude Fable 5.2 41.25, Gemini 4 Neon 23.33, GPT-6 Astra 20.83 |
| No range | "There is no confidence interval for Automation Rate." |
| Behind its predecessor elsewhere | System card p. 250: GDPval-AA 1766 against 1866, AA-Briefcase 1758 against 1789 |

## A week inside the labs

Google DeepMind, [*Gemini 4 Argon Safety & Security Report*](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf), October 2026, printed pages 77 and 78, Figure 3.16. More than a week, n = 59: success with no intervention 13%, human intervention 83%, failure or ambiguous 4%. One day to a week, n = 157: 38%. Gemini Flash 3.8 judged task, length and outcome. We read the values off the printed bars. One day to a week in full: 38% without intervention, 50% with, 12% failed or ambiguous. Both bars are in the film.

OpenAI, [*Research acceleration: The jagged frontier*](https://openai.com/index/research-acceleration-jagged-frontier/), 18 November, updated 23 December 2026. Eight hours or more, 1 to 24 November: 27.7% without intervention (chart data). Description only. METR quotes 17% for 32 to 64 hours; we didn't find that number at OpenAI and don't use it.

## Programmers: Becker et al., [arXiv:2507.09089](https://arxiv.org/abs/2507.09089), and the follow-up

| Claim | Source |
|---|---|
| 16 developers, 246 tasks, February to June 2025, projects they'd worked on for 5 years on average | Abstract |
| Expected 24% less time, afterwards believed 20% less, measured 19% more | Abstract |
| Range +2% to +39% | [METR, 24 February 2026](https://metr.org/blog/2026-02-24-uplift-update/). The paper shows it only in a figure |
| "We caution readers against overgeneralizing" | Paper, discussion |
| Probably faster by now | METR, same post: "we believe it is likely that developers are more sped up from AI tools now", and "our data is only very weak evidence for the size of this increase" |
| Follow-up from August 2025: 57 developers (10 from before), 800+ tasks | Same post. Raw: −18% (−38 to +9) for the ten, −4% (−15 to +9) for the new ones |
| **Why it struggled** | "an unreliable signal". The primary reason: "a significant increase in developers choosing not to participate in the study because they do not wish to work without AI". "30% to 50% of developers told us that they were choosing not to submit some tasks because they did not want to do them without AI". Pay "from $150/hr to $50/hr". Times "unreliable for the fraction of developers who use multiple AI agents concurrently" |

## Corrections to the curriculum entry

- The 40 hours and the range come from METR itself, appendix B. "About 13 to more than 2,600" is right.
- "Its follow-up struggled because developers no longer wanted to work without it" is the main reason, but not the only one.
- Agents are no longer weak on paid freelance work across the board: the best score went from 2.5 to 53 percent in 14 months.

## Drawn, simulated or our opinion

- Heights and drawings of the lanterns, all lanterns from section 5 on, the trumpet's ribbons (our resampling; its labels are METR's), the clock faces, the heights of the gauges in section 9, which desks and how many are empty in section 8, the three projects on the bench in section 7 (our pictures of the kinds of work, not projects from the index). Google's shares are drawn as 4 of 10 and 1 of 8 desks, with the exact percentages as labels. The lit lanterns of section 4 are METR's results for each model; a task that GPT-4 didn't try stays dark (15 of 228).
- "Probably the most-shared graph in AI" is an impression. We found no count.
- "I don't think that's an illusion", and the advice in section 9, are the narrator's view. That work which is cheap to check goes better is METR's finding on its own tasks, with much uncertainty.

## Not verified

- Whether the maker of a task or METR calls the 27-minute task a "practice website". It follows from its name.
- How many times METR drew its tasks again for the November range.
