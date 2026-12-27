# 9.2 · Facts

Read on 2026-12-26. Page numbers are those of the arXiv PDFs in the version named. In *SWE-agent* we read the abstract, section 5 (p. 8) and appendix B.3.3 (pp. 31–32); in Zhao the abstract, sections 1, 2, 6 (beginning) and 7; Ord 2025 in full.

## Ours

| What | Where it comes from |
|---|---|
| The cinema program and its test | written by us, [`experiments/cinema`](experiments/cinema). The test fails as delivered |
| The eight replies of the "model" | written by hand, in [`experiments/replay.py`](experiments/replay.py). Tagged on screen |
| Everything the computer answers | genuine: the script runs the commands in a throwaway copy. Saved in [`data/transcript.json`](data/transcript.json). On screen it's shortened, and "Night Train" / "The Long Winter" are cut from the two error messages |
| The first repair passes for Night Train and fails for The Long Winter | seen in the run: the failure moves from line 7 of the test to line 8. So a test with only the first film would have passed (section 6) |
| 0.99¹⁰⁰ = 36.6%, 0.99³⁰⁰ = 4.9%, half gone after 69 steps | [`experiments/figures.py`](experiments/figures.py) |
| One slip in 100, half of them repaired: 0.995¹⁰⁰ = 60.6% | same. "Half" is our choice, said aloud and tagged "illustration" |
| The hundred strands: 37 without a slip, 24 with a repair, 39 lost at step 100 | [`experiments/strands.py`](experiments/strands.py). Drawn to match the two calculations, not a simulation: the losses fall where 100 × 0.99ⁿ drops by one, and the repairs are arranged so that 100 × 0.995ⁿ is followed |
| Fifty easy and fifty hard tasks (0.5% and 5% lost per step) | same, illustration. The risk of the next step for the whole mix falls from 2.75% to 1.1% after 40 steps and 0.5% after 100 |

## The loop

| In the script | Source |
|---|---|
| "About a hundred lines", a command line as the only tool | [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent), README: "Just some 100 lines of python for the agent class (and a bit more for the environment, model, and run script)"; "Does not have any tools other than bash". The file itself has 130 lines in version 1.17.2, 155 in 2.0.0 |
| Built by the researchers behind a famous test | same: "Built by the Princeton & Stanford team behind SWE-bench, SWE-agent, and more" |
| Stops when done or at a limit | its code, `default.py`: step, cost and time limits. Our limit of 20 turns is our own |
| The model gets everything so far | true for our loop and for early versions of mini-SWE-agent ("completely linear history"). The newest version shortens long transcripts by default; that belongs to 9.4 |

## The nine models

All entries with mini-SWE-agent 1.0.0 on SWE-bench Verified (500 bugs, one attempt), from the leaderboard's own data file, [`data/leaderboards.json`](https://github.com/SWE-bench/swe-bench.github.io) in its repository. Extract in [`data/swebench_mini.json`](data/swebench_mini.json).

| Model | Fixed | Date |
|---|---|---|
| Anthropic, Claude 4 Opus | 67.6% | 2025-08-02 |
| Anthropic, Claude 4 Sonnet | 64.93% | 2025-07-26 |
| Google DeepMind, Gemini 2.5 Flash | 28.73% | 2025-07-26 |
| Google DeepMind, Gemini 2.5 Pro | 53.6% | 2025-07-26 |
| OpenAI, GPT 4.1 | 39.58% | 2025-07-26 |
| OpenAI, o3 | 58.4% | 2025-07-26 |
| OpenAI, o4-mini | 45.0% | 2025-07-26 |
| Qwen, Qwen2.5-Coder 32B | 9.0% | 2025-08-03 |
| Qwen, Qwen3-Coder 480B | 55.4% | 2025-08-02 |

The screen names Alibaba as the maker of the Qwen models. Source: Qwen's own page on GitHub, "Alibaba Group's general-purpose AI models", with projects "developed by Qwen team, Alibaba Group" (https://github.com/QwenLM, read on 27 December 2026).

The highest score is from an Anthropic model, and an Anthropic model helps make this series. The voice says so. It compares only the two Qwen models, one lab with one loop.

| In the script | Source |
|---|---|
| The test has been called worn out | OpenAI, [*Why we no longer evaluate SWE-bench Verified*](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/), 23 February 2026: "increasingly contaminated"; material issues in 59.4% of 138 audited problems (read through a page-reading tool) |

## Recovery

| In the script | Source |
|---|---|
| Roughly one fixed bug in three had a refused edit on the way | Yang et al., [*SWE-agent*](https://arxiv.org/abs/2405.15793), p. 31: "Out of 286 resolved instances, 113 (31.5%) have at least one turn with an failed edit". 113/286 is 39.5%, so either the count or the share is misprinted, and we can't tell which |
| What a failed edit is | p. 31: one that raises a linting error. The editor refuses it and shows the error (p. 3, "Your proposed edit has introduced new syntax error(s)"), so the code itself wasn't broken |
| 90.5% and 57.2% | p. 8 and p. 32: "any attempt at editing has a 90.5% chance of eventually being successful"; "there is only a 57.2% chance the edit is ultimately successful" after one failure |
| Princeton; GPT-4 Turbo | title page; p. 8 |

## The curve

| In the script | Source |
|---|---|
| Same risk per minute | Ord 2025, [arXiv:2505.05115](https://arxiv.org/abs/2505.05115), abstract: "a constant rate of failing during each minute a human would take to do the task". **Not per step of the agent.** He calls the data "merely suggestive" (p. 9) |
| Not very good at recovering | p. 8: "this suggests that the current AI agents are not very good at recovering from earlier mistakes" |
| He had warned about mixtures | p. 7, footnote 1; credited by Zhao, p. 2 |
| He changed his mind | Ord, [4 February 2026](https://tobyord.com/writing/hazard-rates-for-ai-agents-decline): "Instead their hazard rates systematically decline as the task goes on", after Gus Hamilton's Weibull fits. Read at the source; also quoted in Zhao, p. 1 |
| The curve can't show it | Zhao, [arXiv:2611.32415](https://arxiv.org/abs/2611.32415) v2, 30 November 2026, abstract: "which the curve cannot support"; p. 2: "no log-logistic or Weibull horizon curve, however well measured, can rule out a hazard that increases within a task" |
| A hint at a rising risk for some leading models (description) | same, pp. 18–20, under assumptions that "none … is verified by the data" |
| Still open | same, p. 20: the repeated-run evidence, "under its assumptions, does not show it either" |

The curves in section 7 are sketches of ours. No values are read off the papers' figures.

## Corrections to the curriculum entry

- **arXiv:2611.32415 says the opposite of what the entry claims.** It isn't evidence for a falling risk. It shows that the usual curve can't support that reading. The claim itself is from Ord's page of February 2026 (after Hamilton).
- The 2025 analysis is about risk per minute of *human* time, not per step.
- "The difference is recovery" is only partly shown. That slips are often repaired is measured. How much of the success of long runs is due to that isn't.
- "A real bug in a real project": we follow a small one of our own.

## Not verified

- That a real model would act as in section 3. It's hand-written.
- How often a single step goes wrong in any real agent. We found no number and say so.
- Hamilton's analysis was read only through Ord and Zhao.
- Zhao's paper is a preprint by one author. A second, anonymous paper that it cites as reaching a similar result wasn't read.
- The leaderboard's numbers are its makers' own runs.
- Left out after the audit: 81 of 146 long runs fixed by DeepSeek V3.2. The count is right, but the model was picked for it; over all listed models it's about 31%, and none of it tells how often a step goes wrong.
