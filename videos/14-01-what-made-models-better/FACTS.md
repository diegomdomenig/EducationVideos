# 14.1 · Facts

After the audit, matches the recorded narration. Checked at the source on 27 December 2026 unless marked. **No model was run and nothing was trained.**

## The four apples

| Claim | Source |
|---|---|
| Surprise: GPT-4o and o1 0.904 (one point), o3 0.902 (one point with GPT-4.1), GPT-4.5 0.876 | Pachocki, OpenAI, 22 November 2026, [*Perplexity and Intelligence*](https://openai.com/index/perplexity-and-intelligence/): **the data behind its chart**, in the page source. All 13 points and the unreleased one are in [`data/wall.json`](data/wall.json). Read out the same way by Kaplan, Anthropic, 4 December 2026, [article](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier), "Disadvantage 1" |
| OpenAI's own scale | The essay names no unit for the axis, so the film doesn't compare it with the bits of other videos |
| The text is kept out of training | Same essay: "held-out datasets [...] sourced from our internal codebase", "a fixed snapshot". METR (below) says parts could have leaked |
| Anthropic's index: 127, 142.5, 149, 137 | Same article. "AECI" is "Anthropic's internal version" of Epoch's index, so the agreement checks the sums and isn't an independent opinion. The film says so |
| **It's part of a policy argument, on both sides** | OpenAI's essay proposes common limits based on perplexity and other measurements. Kaplan answers that loss "as the basis for a limit [...] has three drawbacks". The film gives each one sheet of the same size, "in our words" |
| Claude 3.5, 3.6, 3.7 Sonnet: "near-identical pretraining losses", 130, 133, 140 | Same article, "Loss and ECI trends over time". Description only |
| **Independent heights:** GPT-4o (May 2024) 128.56 (125.79–131.16), GPT-4.5 136.70 (134.68–138.71), o1 141.02 (139.37–142.65), o3 146.89 (145.40–148.42) | Epoch Capabilities Index, table behind [epoch.ai/eci](https://epoch.ai/eci), downloaded 27 December 2026. CC BY. Same order as Anthropic's. The four ranges don't touch ([`experiments/garden.py`](experiments/garden.py)) |
| The index: "over 50 distinct benchmarks" | Same page, methodology |
| Its limits | Same page: "model developers can optimize for high performance on certain benchmarks"; scores from developers "might be cherry-picked"; the original paper "was funded by Google DeepMind", the index is Epoch's own. So it's independent of Anthropic, not of all developers |
| o3 has its own tree on our wall | It isn't the same point as GPT-4o. Ho & Berg (below): "it's very possible that o3 was based on GPT-4.1" |

## The other side, and the soil

| Claim | Source |
|---|---|
| Tests wear out, surprise stays informative | Pachocki, OpenAI, 22 November 2026, [*Perplexity and Intelligence*](https://openai.com/index/perplexity-and-intelligence/): benchmarks "were largely saturated around GPT-4. In contrast, I believe looking at progress on pretraining is likely to stay informative." He also proposes common limits, and admits: "chain-of-thought reasoning does not reduce perplexity [...] even though it leads to a drastic increase in capabilities" |
| Measured on its own code | Same essay, footnote 3: "sourced from our internal codebase", "a fixed snapshot" |
| The steps along the wall | Same chart data: GPT-3.5 0.986 (March 2022), GPT-4 0.913 (March 2023), GPT-4 Turbo 0.909, GPT-4o/o1 0.904, GPT-4.5 0.876 (February 2025), GPT-4.1/o3 0.902 (April 2025, the step backwards), GPT-5/5.1 0.893, GPT-5.2 0.888 (December 2025), then in 2026 0.871, 0.848, 0.828, 0.783 and GPT-6.2 Astra 0.761 (November 2026). Unreleased: 0.732 |
| "For nearly three years, only small ones" | March 2023 to December 2025: 0.913 to 0.888. GPT-4.5 is the largest single step in it, 0.028, and it was taken back |
| Cause of the speed-up | Same essay, footnote 5: "mostly to the outcomes of long term research and compute investments, and only in a smaller part to automation" |
| Roughly 4 to 10 times faster since early 2026 than in 2022–2025 | METR (Cotra, Denain, Cunningham), 24 November 2026, [note](https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/). Until 30 November it said "about seven times". From 0.99 to about 0.89 by the end of 2025, then to about 0.76 |
| Leaks, no matching speed-up in tests, no agreement | Same note: "small parts of the codebase could have leaked into training data"; "the lack of a comparable acceleration in benchmark scores of OpenAI's models"; "METR does not have a consensus view on this" |
| Anthropic's own curve: faster in 2026, but "less pronounced" | Same note, update of 4 December 2026 |
| Sutskever, NeurIPS, December 2024 | Reuters report on [RNZ](https://www.rnz.co.nz/news/world/536689/ai-with-reasoning-power-will-be-less-predictable-ilya-sutskever-says): "But pre-training as we know it will unquestionably end", "we have but one internet" |
| "Pretraining is over" as the short version | **Our paraphrase of a slogan, no first use found.** The mood is documented: Ord, October 2025, wrote that scaling up pretraining "stalled out" |
| GPT-5 in poorer soil than GPT-4.5 and much higher | 0.893 against 0.876 on OpenAI's chart, 150.0 against 136.7 on Epoch's index. Both published, so no estimate of computing power is needed |
| Most Claude models of 2026 under 10²⁶ operations | Kaplan. Maker's statement, description only |

## The other suspects

| Claim | Source |
|---|---|
| Architecture: rebuilt in Part 10, tested mostly by its inventors | 10.11 and its FACTS. "Lifts a model by itself" is our judgement |
| Three of four measures sped up, with reasoning models | Denain & Barry, Epoch AI, 16 April 2026, [report](https://epoch.ai/publications/have-ai-capabilities-accelerated): "a one-off jump in performance and a roughly 2-3x faster trend". The three "are concentrated in programming and mathematics". The fourth, WeirdML V2, "showed no sign of acceleration": five attempts, no external tools; also little early data |
| **The same report can't separate the causes** | "scaling inference compute, heavier use of RL in post-training, and models producing reasoning tokens" came within "the same few months" |
| Doubt about any speed-up | Kedrosky, [post](https://paulkedrosky.com/the-ai-re-acceleration-that-wasnt/): all models, p = 0.615, slope change −8.4 to +23.4 points a year. A wide range, so it doesn't rule a speed-up out |
| Distillation: four ways, nearly the same accuracy, 14.8 to 23.1 times the GPU hours | [arXiv:2610.04272](https://arxiv.org/abs/2610.04272), abstract. Models of 1.7B to 8B only (appendix H) |
| "I haven't found much to show that it adds anything" | The result of our search, not a finding |
| Ord: 82%, 63%, 92% from longer thinking | [Essay](https://www.tobyord.com/writing/mostly-inference-scaling), 3 October 2025: MATH level 5 (6 + 28 points), GPQA Diamond (9 + 15), OTIS Mock AIME (4 + 45). Assumes that Claude 3.5 Sonnet (October 2024) is the base of 3.7 |
| Ho & Berg: about half | Epoch AI, 2025, [article](https://epoch.ai/gradient-updates/quantifying-the-algorithmic-improvement-from-reasoning-models): "a roughly even contribution". Same pair, but counted in equivalent pretraining compute, so **not the same quantity** as Ord's points |
| "A model only gets much out of long thinking once it's practised it" | Ord: RL training "teaches the model how to productively use reasoning chains up to 30 times as long". Denain agrees in a [reply](https://epoch.ai/gradient-updates/how-persistent-is-the-inference-cost-burden) that finds other claims overstated |
| Coding tools around a model | [arXiv:2610.04433](https://arxiv.org/abs/2610.04433) v3: "a harness swap changes about as many task outcomes as a rerun", with exceptions of 8 to 14 points. Description only |

## The empty row

| Claim | Source |
|---|---|
| No public breakdown by cause | Our search, 26 and 27 December 2026, and [`research/state_of_field.md`](../../research/state_of_field.md), section 1. Absence can't be proved |
| 22 models, no figure from a maker | Ritchie, Ortiz-Ospina & Bachler, Our World in Data, December 2026, [article](https://ourworldindata.org/ai-leaders-say-they-want-transparency-heres-one-metric-they-could-start-with), timeline of the models that ranked first in Epoch's index, March 2023 to November 2026: none reported by the developer, 4 estimated by Epoch, 18 without a figure |
| Better-read models gain more from the same practice | Shen, Li et al. 2026, [arXiv:2607.16097](https://arxiv.org/abs/2607.16097) v3, abstract, section 5 and Figure 6: performance after RL is predicted from the pretraining loss, and the slope grows roughly in line with the logarithm of the tokens read. Chess, 5M to 1B weights; one 1B run for maths is "early evidence". Section G.8: the slope is "materially noisier", a local trend |
| The garden | Our example: 10 × 2 × 3 = 60. [`experiments/garden.py`](experiments/garden.py). Soil's share of the 50 extra plums: 20% if it comes first, 60% if last, 40% as the average of both orders, 39% by doublings. **That large models multiply like this isn't shown by anyone**, and the voice says so in the same breath as the chess result |

## The predictions

Ours, made on 27 December 2026, with our own percentages, to be scored on 30 June 2027. The full rules, with "undecided if", are in the description in [`SCRIPT.md`](SCRIPT.md).

| Prediction | Start | Why this number |
|---|---|---|
| OpenAI below 0.74, 70% | 0.761, GPT-6.2 Astra | An unreleased model already stood at 0.732 in November 2026 |
| Best public model up 5 to 14 points, 65% | 174.7, Claude Opus 5.6 (GPT-6.3 Astra: 174.66) | 157.21 to 174.70 in 2026, so 17.5 in a year and about 9 in half of one. Public means that Epoch lists API access or open weights. GPT-Ada (177.25) has limited access and is left out |
| No breakdown by cause, 90% | none found | See the empty row |

## Simulated, drawn, or judged

How full the jars are (our judgement, tagged in every shot) · the shapes of the four shoots in section 4 and of the two in section 6 (tagged) · the cost bars beside the ladder (tagged) · the crates (tagged "our own example") · the stems, since only the feet and the apples are data.

## Not verified

- "Pretraining is over" as a slogan: no first use found, so it stands without quotation marks and without a name.
- arXiv:2612.10008 ("déjà vu"): read, but it tests an image model and fits its time axis to the labs' curves. A hypothesis, description only.
- One site with an interview refused automated reading (403) and wasn't used.
- GPT-6.3 Astra and later models: no published surprise found.
