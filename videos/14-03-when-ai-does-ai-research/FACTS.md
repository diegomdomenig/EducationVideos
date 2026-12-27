# 14.3 · Facts

Read on 27 December 2026, papers as PDFs in the version named, web pages as text. **No language model was run or trained by us, and nothing was measured.** Our one small calculation is listed under "Illustrations".

## Corrections and choices against the curriculum entry

- **AlphaEvolve wasn't the first to publish 48.** Igor Kaporin's paper (received 12 March 2024, accepted 31 May 2024, *Zh. Vychisl. Mat. Mat. Fiz.* 64(9), 1578–1588, 2024) gives 48 multiplications for 4 × 4 over the complex numbers. Read in the Russian original: abstract, Table 1, page 1587. It's a numerical solution with residual below 10⁻¹⁵, and the author expects that exact coefficients can be derived from it. The AlphaEvolve paper calls its own method "the first method to find" one (section 3.1, page 10) and doesn't cite Kaporin. Dumas et al. 2025 do ("A previous similar result was also announced"), and so does [arXiv:2602.13171](https://arxiv.org/abs/2602.13171), which treats it as a full algorithm and shows that it has no equivalent with real numbers. So the entry's "49 for 56 years, then in 2025 …" has to go. Epoch AI's page on the open problem credits AlphaEvolve with the first 48, so the credit is disputed in practice. The voice says "for half a century" and "it wasn't quite the first", and names Kaporin.
- **49 was never the lowest number for every case.** See the table below.
- **"The loop has already closed"**: by both labs' own accounts it hasn't. But a small loop does exist and has since May 2025: AlphaEvolve sped up the training of the model inside it. The film shows that first.
- **The entry's key visual** (three curves) stays, as three ribbons. We add a step that the entry doesn't have: near the start, the three can't be told apart. That's the turn of the film.
- **"Later work extended the 48"**: yes, to ordinary fractions, and to lower cost and better accuracy. Not to 47.

## Illustrations (ours)

[`experiments/three_kites.py`](experiments/three_kites.py), [`data/three_kites.json`](data/three_kites.json). dh/dt = 0.1 · h^p, h(0) = 1. The rate 0.1, the powers ½, 1 and 2 and the two-minute knot are our choices. The exact solution was checked against small steps at minute 5.

| | p = ½ | p = 1 | p = 2 |
|---|---|---|---|
| height | (1 + 0.05 t)² | e^(0.1 t) | 1 / (1 − 0.1 t) |
| minute 3 | 1.32 | 1.35 | 1.43 |
| minute 5 | 1.56 | 1.65 | 2 |
| minute 9 | 2.10 | 2.46 | 10 |
| minute 10 | 2.25 | 2.72 | none |
| doublings take | 8.3, 11.7, 16.6 | 6.9 each | 5, 2.5, 1.25, 0.63 |
| **speed** at minute 3, start = 1 | 1.15 | 1.35 | 2.04 |
| climbs twice as fast at minute | 20.0 | 6.93 | 2.93 |

- **By hand, p = 2.** From 1 to 2: 1/(1 − 0.1 t) = 2 gives t = 5. From 2 to 4 is twice as far, at four times the speed all the way, so 2.5. The sum 5 + 2.5 + 1.25 + … is 10. With p = 1: twice as far at twice the speed, so the same time. With p = ½: twice as far at 1.41 times the speed, so 1.41 times as long.
- "Only about one point four times as fast": 2^½ = 1.41.
- **At minute 3 the heights are close, the speeds aren't** (1.15, 1.35, 2.04). So the voice says "only the height to go by". And "twice as fast" alone tells little: every kite gets there, at minute 3, 7 or 20.
- **Minute 3:** 1.43 / 1.32 = 1.08. The gusts are drawn larger than that, which is our choice.
- **Any power above 1** ends at minute 1 / (0.1 (p − 1)): minute 100 for 1.1.
- **With the knot:** at 2 from minute 5 to 7, at 4 from 9.5 to 11.5; at 10 in minute 15, at 64 in minute 20. Doublings take 7, 4.5, 3.25, 2.63, 2.31, 2.16 minutes. **With ten times the wind** and the same knot: 2.5, 2.25, 2.13, 2.06. Heights at minutes 5, 10, 20 and 30: 2, 4, 64, 2,048 against 8, 32, 1,024, 32,768. So the stronger wind gives a head start that stays (16 times as high in the end), and then both double about every two minutes. Draft 1 said that it "hardly changes a thing", which was wrong.
- **The wind.** The rule "speed = reference × (height / reference height)^α" is standard, with α about 1/7 over open land in neutral conditions (Wikipedia, *Wind profile power law*; the NOAA formula page was seen in search results only). A kite's rate of climb isn't the wind speed, so this is a likeness.

**Link to the research.** The usual law is (dA/dt)/A = θ · A^(−β) · I^λ (Erdil, Besiroglu & Ho 2024, [arXiv:2405.10494](https://arxiv.org/abs/2405.10494), equation 1). If the research effort I is proportional to A, that's dA/dt = θ · A^(1 + λ − β). So our power is p = 1 + λ − β, and it's above 1 exactly when their ratio r = λ/β is. The assumption that effort grows in step with A is the simplest one, and our simplification.

## The dots and the four curves (section 5)

Jones et al. 2026, Figure 5, page 14, "Projecting the AECI Forward (constant s_K = 0.75)". We read the 18 dots and the four curves off the vector drawing, with the axis labels as the scale: [`data/aeci_paths.json`](data/aeci_paths.json). The y-axis is an index of how capable the models are (AECI), 124 at the start of 2024 and 186 at the end of 2026.

| λ, assumed | what the curve does |
|---|---|
| 0.1 | infinite in May 2028 (label in the figure) |
| 0.25 | infinite in July 2029 (label in the figure) |
| 0.5 | settles at a slope of about 5.2 years of 2025 progress per year |
| 1 | settles a bit above the recent pace |

- Page 14: "The paths for all four values of 𝜆 fit the 2024–26 data about equally well and then diverge quickly." λ is how well more research input turns into progress; below about 0.35, the path is infinite.
- "Within three years": counted from December 2026, both dates are.
- **Ours, not theirs:** the line through the old dots (a parabola fitted to them, because the figure only draws the curves forwards), the upper ends of the two infinite curves beyond the figure's edge, and the colours.
- The figure also has a best fit and a single change of slope. We left them out, and the voice says "four curves".

## The matrix recipe

| In the script | Source |
|---|---|
| 64 the ordinary way | 4 × 4 × 4 |
| 49 from Strassen, 1969 | Used twice, 7 × 7. AlphaEvolve section 3.1: "rank … equal to 49, which works over any field". Strassen, *Numer. Math.* 13, 354–356 |
| 48 for complex numbers, 2025 | Novikov et al., [arXiv:2506.13131](https://arxiv.org/abs/2506.13131) v1, abstract and section 3.1. White paper of 14 May 2025 |
| 47 with only 0 and 1, 2022 | Same, section 3.1, citing Fawzi et al. 2022, "the field with 2 elements". Dumas et al.: characteristic 2 |
| 46 if order doesn't matter, can't be nested | Rosowski, [arXiv:1904.07683](https://arxiv.org/abs/1904.07683), abstract: n(lm + l + m − 1)/2 for even n, so 4 · 23 / 2 = 46, over a commutative ring. AlphaEvolve footnote 3: algorithms below 49 exist but "cannot be applied recursively". The same count is usually credited to Waksman 1970, which we didn't open |
| A month later, ordinary fractions | Dumas, Pernet & Sedoglavic, [arXiv:2506.13242](https://arxiv.org/abs/2506.13242), v1 16 June 2025, read in v7, 27 July 2026: rational coefficients, any ring except characteristic 2 |
| Extended since | Same authors: [arXiv:2603.18699](https://arxiv.org/abs/2603.18699) (more accurate), [arXiv:2609.12027](https://arxiv.org/abs/2609.12027) (fewer additions). Abstracts only |
| Nothing below 48 found | Epoch AI, [*Open problems*](https://epoch.ai/frontiermath/open-problems/matrix-multiplication), read 27 December 2026: 47 over the complex numbers "Unsolved". Two searches found nothing newer. That isn't proof that there's nothing |
| Model stays the same, code changes; run, score, keep, show again | Section 2. For 4 × 4, AlphaEvolve developed a *search algorithm* (abstract). Gemini 2.0 Flash and Pro (section 2.3) |
| Training about 1% shorter, model inside the loop | Section 3.3.2: 23% faster kernel, "a corresponding 1% reduction in Gemini's overall training time", in production. "Gemini, through the capabilities of AlphaEvolve, optimizes its own training process". Said by the maker |
| "Moderate", months | Section 6: "the gains are moderate and the feedback loops … are on the order of months" |

"A language model spends most of its time multiplying grids of numbers" is general knowledge from Part 2. The 48-recipe isn't known to be used for that, and the film doesn't say so.

## How fast, and whose number?

| In the script | Source |
|---|---|
| Eleven weeks, internal data at Anthropic | METR, [*Independent Assessment*](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/), 5 November 2026, "Process details". 12 August to 29 October |
| About twice as fast on well-defined tasks; 1.3 or 3 not surprising | Same, "Pace of capabilities progress". "most METR staff who worked on this project", compared with March 2024 to October 2025 |
| Most of the extra speed from AI, "We guess", perhaps 80% | Same, "Attribution to AI". October 2026 only; the start in late 2025 was "likely influenced by non-AI factors" |
| Majority of the most informative evidence redacted | Same, "Redaction summary", word for word: "Anthropic redacted a majority of the evidence we found most informative for these conclusions". Our label shortens the end |
| Training compute isn't the reason | Same. Not in the film |
| 1.9 (1.5–2.8); 1.1 to 2.9 with other weightings | Same, "Key findings", "Robustness" |
| 1.4 against everyone's past | Same, "AECI shows less acceleration when we include non-Anthropic models". METR gives two readings: 1.9 is too high, or 1.4 too low. The recent end of that chart is mostly Anthropic's own models, so the label says "against everyone's past", not "all makers' models" |
| One good gust: less likely, not ruled out | Same: a one-time jump looks "less likely than a permanent trend change" |
| A significant risk of more speed-up | Same: "significant risk that further capabilities progress could lead to even faster acceleration over the coming year". In the voice next to the missing bottleneck, so that both are heard |
| No clear sign of ever faster growth in the index itself | Same, "Acceleration could be higher": "we do not see clear evidence of this in the AECI trends", though other, redacted evidence makes it "more plausible" |
| "Now only bottlenecked on ideas & compute, no longer bottlenecked on code." | Same, "Interview quotes", from METR's notes. One person. The voice reads "&" as "and" |
| No convincing bottleneck in the next 12 months, not confident | Same, "We did not identify any convincing bottlenecks" |
| No payment, right to redact, a cancelled check of compute | Same, "Details of the engagement" |
| Anthropic's August report understated it | METR's [review](https://metr.org/blog/2026-11-05-rd-section-anthropic-risk-report-august-2026-review/), same day: "we believe the public report overall understates the level of acceleration that was occurring" |
| 2.17 (1.74–2.67); six weeks' delay; "uncertain" | Anthropic, [*AI R&D Risk Update*](https://www.anthropic.com/dec-2026-aird-risk-update), 10 December 2026, sections 1 and 2.1.1, table 2.3.A |

**Where METR and Anthropic disagree:** in its August report, Anthropic said that the speed-up was below two and that its warning threshold hadn't been crossed. METR found it plausible that it had, and calls the public claim overconfident. By December, Anthropic says that it has been crossed. But METR's review also says: "Most relevant researchers at METR and Anthropic lean toward the threshold not having been crossed on July 15th". The film only says that METR found the August report's speed-up too small.

**Who is independent of whom:** Cunningham is an author of METR's report and leads the July paper. Whitfill co-wrote both. He and Cheryl Wu, who is on the July paper too, are the two economists of section 7. The description says so.

## Does it feed itself?

| In the script | Source |
|---|---|
| Not yet strong enough, growing (July) | Cunningham et al., [*The Economics of Recursive Self-Improvement*](https://elasticity.institute/rsi-paper.pdf), 13 July 2026, abstract and section 4.1. Needed: 15% more research productivity per point of the index; found: about 9% since coding agents. They call it "rough" and don't rule out a change "in the near future". Lead author at METR, but METR's page says it needn't be METR's view |
| Same points, above or below one (December) | Jones et al., Anthropic Institute Working Paper 2026-04, 10 December 2026, sections 3.1 to 3.3. With a constant compute elasticity and inputs growing at 1.4: explosive if λ, how well more input turns into progress, is below about 0.35, and not explosive if it's above. The curve fit alone can't separate the two forces: "many pairs … fit the data about equally well" (page 12) |
| "a takeoff … or a transition to a steady rate of progress" | Same, section 1, page 4 |
| They expect things to go on speeding up | Same and its [web page](https://www.anthropic.com/research/acceleration-in-ai-capabilities): in all 219 scenarios, faster over the next two years than in 2026, if nobody slows it. "better than even chance" by the end of 2028 is their "subjective guess". They also say that the change "could instead be a one-time step up" (page 12) |
| Range 0.4 to 3.6, middle 1.2 | Davidson & Houlden, Forethought 2025, [*How quick and big …*](https://www.forethought.org/research/how-quick-and-big-would-a-software-intelligence-explosion-be): "we don't put much faith in the specific numbers" |
| Computer chess about 0.8 | Erdil et al. 2024, section 6: 0.825, not significantly below 1. Computer vision 0.82 to 2.42 |
| Clever work can replace computing power, or not at all | Whitfill & Wu, [arXiv:2507.23181](https://arxiv.org/abs/2507.23181) v2, 16 August 2025, abstract, conclusion. OpenAI, DeepMind, Anthropic, DeepSeek, 2014 to 2024. Baseline: "strong substitutes"; with frontier-scale experiments: "strong complements (σ ≈ 0)" |

Also read: Epoch AI, [*The least understood driver of AI progress*](https://epoch.ai/gradient-updates/the-least-understood-driver-of-ai-progress), 25 February 2026: estimates "are very uncertain but straddle 1". "I think it's largely this one number they disagree about" is our own reading.

## More code, more progress?

| In the script | Source |
|---|---|
| Spending ×100, finished work ×9 (code ×30 isn't in the film) | Anthropic, [*How AI is changing AI research*](https://www.anthropic.com/research/ai-changing-ai-research), 21 December 2026, "Volume of research activity is growing", January to October 2026. Spending: median researcher, at list prices, between 60 and 350 depending on assumptions. Code: average lines per contributor. Work: median workstream, middle half 3 to 25 |
| Partly counted by its own AI | Same: "We rely on Claude agents and classifiers to carry out the data collection and rating", "approximate" |
| Nearly all of the code | Same: 96.4% of merged changes on 30 November came from its internal agents |
| Finished work isn't progress; unsure | Same: "unsure exactly how much this is speeding up" its research. METR: "individual uplift/speedup estimates do not correspond to acceleration rates". That's why the third pile has a question mark and no number |
| In about half, AI does most of the task | Same: 51% of workstreams at level 4 in late November, below 1% in February. About 14% of single units of work ran from start to end without a person (October), so the voice says "normally" |
| Over five hundred kinds of work, none normally alone | Same: 542 workstreams, "No workstream has yet reached AL5", which means that fully autonomous work is the norm there. About half are at the level below, where a person supervises |
| Best ideas nearly always from a person | OpenAI, [*Research acceleration*](https://openai.com/index/research-acceleration-jagged-frontier/), 18 November 2026, updated 23 December, "Where big ideas come from". One to four researchers in each of three areas, two models. For the first model, all named people. For the second, the pretraining researchers had developed ideas in conversation with Codex: one credited it with key insights, another with a decisive change to their own idea |
| 9 and 22 points | Same, update of 23 December. OpenAI's own index |

## For whoever makes subtitles

The narration files in `scenes/` spell METR as "Meter", so that the voice says it as one word. In subtitles it has to be METR again.

## Not checked, or only in part

- METR's redacted evidence can't be checked by anybody outside.
- Kaporin's coefficients weren't recomputed by us. English journal page not reachable (error 503), so we used the Russian original.
- AlphaEvolve's result files weren't run.
- Google's newer figures on its own use of AI (Gemini 4 report) are only mentioned in OpenAI's text and aren't in the film.
- The coefficient paths behind Figure 5 weren't recomputed, only read off the drawing.
- Hooks, telescope, knots, ladder, coins and lamplight are our drawings. The hundred coins and nine kites are counted out exactly. The bars on the blacked-out sheet are ours, the sentence is METR's.
