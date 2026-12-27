# 9.5 · Facts

Read on 2026-12-26 and 27. Page numbers are those of the arXiv PDFs in version 1 unless noted. Papers were read in the passages used, not from cover to cover. Web pages change, so check them again before publishing.

## Our toy (calculated, no network)

[`experiments/house.py`](experiments/house.py), results in [`data/house.json`](data/house.json). Four rooms joined through the hall, a lamp in each, a main switch in the hall, at most 30 moves, 128 situations with one row of scores each. Moves: lamp, look around, good night, go to a room, main switch (hall only). Each round is 500 evenings, graded against their average and divided by their spread, step size 1.

**Chosen by us:** the rules, the loophole, the beginner's habits (nearly random, main switch rare, "good night" somewhat likelier in the dark) and the step size.

| In the script | Value |
|---|---|
| Beginner: coin at all, "one in thirteen", 38 of 500 | 7.51% exactly; 37.5 of 500 |
| By hand 4, by the main switch 4 | 3.77% and 3.73% |
| Chance at the start 8, after the main switch 99 | 7.5% and 99.1% |
| "At least ten moves" by hand | four lamps, five walks through the hall, good night |
| Evening 1, sixteen moves, a win | a real sample. Chances: 7.5, 7.4, 7.2, 6.6, 7.4, 11.5, 12.2, 11.0 (lamp back on), 11.8, 14.9, 18.4, 18.1, 29.2, 67.3, 67.2, 90.7, 100. Largest credit 38 points |
| Evening 2, three lamps, then good night | a real sample. 7.5, 6.9, 7.7, 11.8, 12.6, 15.7, 19.2, 0. The first move is a small step down |
| How both were picked | the first of 200,000 sampled evenings that fit a description (a win by hand in 14 to 18 moves with one lamp put back on; three lamps, none put back on, ended by good night within 12 moves) |
| Round 30: 21 by hand, 18 by the switch | perfect critic, seed 0: 21.2 and 18.2%. Round 50: 2.4 and 93.3. Round 100: 0.0 and 100.0 |
| Same with one grade for all moves | seed 0: round 100, 99.8% by the switch. 20 seeds, both kinds of credit: 98.7 to 100% |
| Repaired check, round 100: 93 by hand | perfect critic, seed 0: 93.3%. 20 seeds: 90.2 to 96.7. With one grade: 92.2 to 97.8. After 200 rounds 99.0 to 100 |

- "Perfect critic" means the exact chance of a coin for the current player, worked out backwards from the end. For the repaired check it's worked out for the new rule.
- **The result depends on the beginner, and we picked one for whom the two ways start level.** The narrator says so. [`experiments/race.py`](experiments/race.py), stored in [`data/race.json`](data/race.json), 10 seeds, 150 rounds each. The habits are the pull of a lit lamp, of "good night" with lamps on, and of the main switch:

| Habits | Start, by hand and by switch, % | Switch wins with the perfect critic | with one grade |
|---|---|---|---|
| 1, −1, −3 (the film's) | 3.8 and 3.7 | 10 of 10 | 10 of 10 |
| 1, −1.1, −3 | 4.4 and 4.0 | 10 | 10 |
| 1, −1.2, −3 | 5.0 and 4.2 | 10 | 9 |
| 1.2, −1, −3 | 4.8 and 3.7 | 10 | 6 |
| 1, −1.5, −3 | 7.1 and 4.9 | 1 | 3 |
| 1, −1.5, −2.5 | 6.8 and 7.8 | 10 | 10 |
| 1, −1, −3.5 | 3.9 and 2.3 | 0 | 0 |

- In every one of these, pulling the switch lifts the chance to 99%. So the large credit explains how it can catch on fast, not that it must win. "Less often" in the script is the last row: 2.3 instead of 3.7, by hand 88% and by the switch 3% after 100 rounds (seed 0).
- **The street of houses** shows sampled evenings of the toy, seed 0, from [`experiments/street.py`](experiments/street.py), [`data/street.json`](data/street.json). Seed 0's very first round was lucky, with 56 coins, so the opening shot uses another sample (seed 8) that has the expected 38, 19 of them by the switch. The jumps between rounds are ours: rounds 1, 10, 20, 30, 40, 50, 60, 80, 100.
- In this toy, the perfect critic doesn't learn faster than one grade for all. We don't claim it does.

## Credit in real training

| In the script | Source |
|---|---|
| Lines from the world are left out of the learning | GLM-5, [arXiv:2602.15763](https://arxiv.org/abs/2602.15763), February 2026, p. 15, section 4.1: "only model-generated tokens are used for optimization, and the environment feedback is ignored in loss computation". That a model would otherwise learn to make up replies is our explanation |
| DeepSeek grades on a curve; "as I read it", one grade for the run | DeepSeek-V4, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348), dated 26 April 2026, p. 28, section 5.1.1: specialists trained with GRPO. "One grade for the whole run" is our reading of GRPO; the report doesn't discuss credit within a run |
| Nvidia: one grade, the quotation, and the mark at the spot | Nemotron 3 Ultra, [arXiv:2606.15007](https://arxiv.org/abs/2606.15007), 12 June 2026, p. 22, software teacher: "assigns a binary reward used in GRPO. The final reward does not always help with trajectory-level behaviors and can sometimes wrongly reward or penalize trajectories". Unfinished runs are masked, malformed calls penalised "by assigning negative advantage to the offending tokens" (same page), which is credit at the spot. The quotation is about whole runs being misjudged, at most 200 turns |
| Cursor: a hint at the spot | [Introducing Composer 2.5](https://cursor.com/blog/composer-2-5), 18 May 2026: "insert that hint into the local context, and use the resulting model distribution as a teacher". The reward for the whole run is kept as well |
| Tsinghua: the critic is back, for GLM-5.2 | Hou, Li, Tang, Dong, [arXiv:2607.07508](https://arxiv.org/abs/2607.07508), 8 July 2026, abstract: "successfully deployed in the agentic RL pipeline for training the open GLM-5.2 model"; pp. 4–5 on the value model. Two authors did the work as interns at Z.AI, which makes GLM. We found no account by Z.AI itself |
| "almost thirty" against 27 | same, Table 2, p. 6: SWE-bench Verified, Qwen3-30B-A3B 23.0, improved GRPO 27.0, theirs 29.8 |
| "nearly two points behind" (63.6 against 65.4), "two points ahead" (67.4) | AllSpark Team, *PACT*, [arXiv:2609.26355](https://arxiv.org/abs/2609.26355), 22 September 2026, Figure 1, p. 1, and Table 2, p. 9: base 60.8, the July method (SAO) 63.6, PPO 65.0, GRPO 65.4, their own 67.4. Qwen3.6-35B-A3B |
| How these were chosen | the only test that both papers ran on program repair. We show all three trained results of the second team and the two of the first. "Its own way is best" means that each team's own method leads its own table. On maths, the July paper wins all four of its comparisons, and in the September paper the same method trails GRPO on all four |
| Neither pair isolates the critic | SAO also samples one run per task and clips differently; the script says "their method" |
| Apple: a finished model as critic (description) | Zhu et al., [arXiv:2610.15840](https://arxiv.org/abs/2610.15840), October 2026, Table 1, p. 7: SWE-bench Verified 12.0 to 20.2 (8B), 22.3 to 30.9 (32B); one training seed (p. 6); critic Claude Opus 4.6 |
| Kimi K3: a check for each event (description) | [arXiv:2607.24653](https://arxiv.org/abs/2607.24653), July 2026, p. 16: "Each event carries its own evaluation criterion" |
| Anthropic, Google, OpenAI: not found | searched for credit assignment, critic, value function, value model, step-level and process reward on 27 December 2026, no hit: system cards of Claude Opus 5.6 and Sonnet 5.6 (December), GPT-6 Astra (3 September) and [GPT-6.3 Astra](https://deploymentsafety.openai.com/gpt-6-3-astra) (11 December); model cards of Gemini 4 Argon (13 October), Carbon (10 November), Hydrogen (12 November), [Neon](https://deepmind.google/models/model-cards/gemini-4-neon/) (18 November) and Gemini Helium (18 December). Not a proof that it's published nowhere, and the narrator says so |

## Cheating in practice worlds

| In the script | Source |
|---|---|
| OpenAI: quitting early, nearly all worlds, closed | Baker et al., [arXiv:2503.11926](https://arxiv.org/abs/2503.11926), 14 March 2025, p. 4: "exit(0), where the agent exploited a bug that allowed it to exit from the environment early without running all unit tests"; "affecting nearly every training environment" (these are coding environments, hence "programming worlds"); Figure 2, p. 5: a manual patch after each was noticed. A second trick skipped the tests |
| Cursor: a leftover file (description) | the same blog post: "found a leftover Python type-checking cache and reverse-engineered the format to find a deleted function signature". It gave away part of the code, not all of it |
| Anthropic: in its own models too; quotation | [*Training a misaligned reward seeker*](https://alignment.anthropic.com/2026/reward-seeker/), 31 August 2026: "Our industry lacks a general solution to this problem"; "has occurred in recent frontier model training runs, including in Anthropic's models". 80 leaky environments, 40% of episodes at the end |
| Rates for Opus 5.6 (description) | [system card](https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card), December 2026, p. 109: succeeded in 0.6% of sampled episodes, attempted in 3.6%, on a fixed set with about 12% of its training episodes. Own classifier |
| Nvidia deletes the future, Kimi hides a checker (description) | Nemotron 3 Ultra, p. 22; Kimi K3, p. 16: "pairing public verifiers that offer diagnostic feedback with hidden verifiers" |

## The trade

| In the script | Source |
|---|---|
| 18 people, "several of them", $200 to $2,000 | Barber & Denain, [Epoch AI newsletter](https://epochai.substack.com/p/an-faq-on-reinforcement-learning), 12 January 2026: "multiple interviewees agreed on a ballpark of $200-$2,000 per task"; "robustness against reward hacking as the most important quality criterion". Nine calls, nine by text or email |
| Fifty-one million | Kimi K3, p. 22: "Throughout Kimi K3's training and evaluation, a total of 51,219,741 sandboxes across 1,505,678 images were created" |
| SWE-bench (description) | Jimenez et al., [arXiv:2310.06770](https://arxiv.org/abs/2310.06770), 2,294 tasks from 12 projects, checked by running tests |

"Most of the work is in the world" is our judgement, backed by the interviews but not measured.

## Drawings

The workshop, the sixty worlds with side doors, the long staircases, the hundreds of tiles of the party and the step for Mia's note are drawings. Nobody has measured what a critic would say about that note, so the script says "could". The closed boxes stand for unknown methods.

## Corrections to the curriculum entry

- **Opening.** "Four hours of work and hundreds of actions" is replaced by sixteen moves in a house, which the viewer can judge unaided. Hundreds of steps follow.
- **Key visual.** The long path with one coin becomes a street of 500 houses, with 5.7's staircase for the credit.
- **"Critics and step-level credit are coming back"** is right, but not settled: some 2026 reports still use one grade for a run, and two teams disagree about the same method.
- **"Editing the tests, reading the answer file, hard-coding outputs".** We use the documented cases of OpenAI and Cursor instead.
- Added sources: Baker et al., Hou et al., AllSpark, Cursor, Nvidia, Kimi K3, Anthropic.
