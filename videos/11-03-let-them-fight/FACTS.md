# 11.3 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the arXiv PDF. Our own sums are in [`experiments/springs.py`](experiments/springs.py), with the results in [`data/springs.json`](data/springs.json). **No language model was run.**

## The puzzle and the scale

| On screen | Sum |
|---|---|
| Train | 9:40 + 2 h = 11:40, + 35 min = 12:15. The neat answer says 12:05 |
| A over C | Odds 2 × 2 = 4 to 1, so 4/5 = 80%. This is what the equation says, not a law: votes can also run in a ring |
| 120 points double the odds | 400 × log₁₀ 2 = 120.4. Beads at 0, 120 and 240 (240 points: 79.9%) |
| 100 points | 10^(100/400) = 1.778, and 1.778 / 2.778 = 64.0% |
| 10 points | 10^(10/400) = 1.059, and 1.059 / 2.059 = 51.4%. The script says fifty-one |
| 23 points | 53.3% |
| Six out of seven (description) | Odds 3 × 2 = 6 |

## Chiang et al. 2024, *Chatbot Arena*, [arXiv:2403.04132](https://arxiv.org/abs/2403.04132), version 1

| Claim | Source |
|---|---|
| Visitors vote on two anonymous answers, names shown afterwards | Section 1, p. 2, and section 3.1, p. 3 |
| Bradley-Terry | Section 4, equation 2, p. 4. Scores there are on the natural scale; the board's scale with 400 is in the arena's later posts |
| GPT-4 Turbo against GPT-4 68% (2,564 battles), GPT-4 against Claude 2.1 59% (2,227), GPT-4 Turbo against Claude 2.1 76% (3,053) | Figure 2, p. 4, read from the picture and from the PDF's text. "GPT-4" is `gpt-4-0613` |
| Experts and crowd | Section 6.3 and Table 3, p. 7: 160 battles, experts are graduate students at Berkeley, "asked to carefully fact-check". Crowd and expert: 72.8, 77.8, 73.8 and 83.1%. Expert and expert: 89.8 and 79.4% |
| Slips by voters | P. 7: the gap "is mostly attributed to crowd user making mistakes or overlooking factual errors in model's response" |
| Who votes | Section 8, p. 8: probably mostly "LLM hobbyists and researchers", perhaps not typical of real use |

**Our check of the bet, from Figure 2.** Multiplying the two odds: 2.125 × 1.439 = 3.06, so 75.4%. In all 13 chains with at least 500 battles on each side, the median miss is 2.0 points, the largest 5.9. **Hidden pairs:** one of the 66 pairs is removed, the twelve models are placed by the other 65, and the pair is predicted. For the 21 pairs with 500 battles or more, the median miss is 1.9 points, the largest 5.4. For all 66, 2.9. Calling every pair even would miss by 8.0. GPT-4 Turbo against Claude 2.1 comes out at 74.1% that way. This is our analysis, not the paper's. The win rates are rounded to whole percent, the twelve models were chosen by the authors, and how ties count isn't stated.

## The arena in December 2026

| Claim | Source |
|---|---|
| Called Arena since 28 January 2026, before that LMArena and Chatbot Arena | [*LMArena is now Arena*](https://arena.ai/blog/lmarena-is-now-arena/), read through a web reader |
| Company: Arena Intelligence Inc.; began as a project at Berkeley | Footer and text of the same page. The paper's authors are at Berkeley, Stanford and UCSD |
| Board for text, 24 December 2026, 436 models | [arena.ai/leaderboard/text](https://arena.ai/leaderboard/text), through a web reader (top 15 only), which also gives 9,587,327 votes. The scores match the arena's own [data set](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset), subset `text_style_control`, split `latest`, category `overall` |
| First and second | 1551.6 (1541.6 to 1561.5) and 1528.6 (1522.3 to 1534.9). Gap 23.0 |
| Seventh: places 6 to 17. Only the first alone | The arena's rule for the "rank spread", [*Arena's Ranking Method*](https://news.lmarena.ai/ranking-method), 14 November 2025, applied by us to the published ranges. The page itself also gives 1 to 1 for the first. Median: 28 possible places |
| Correction for style standard since 16 May 2025 | Notes of the data set: "style control was made the default for text and vision arenas". The page's scores in December 2026 are the corrected ones |
| It moves more than half by over ten places | Our count from the subsets `text` and `text_style_control` of the same day: 228 of 436. Median 11, largest 100 |
| The agents' board works differently (description) | [Agent Arena methodology](https://arena.ai/blog/agent-arena-methodology/): "Rather than pairwise votes" |

**Licence.** The data set's page and its metadata say CC BY 4.0, which allows redistribution with credit, a link to the licence and a note of changes. Credit: Arena Leaderboard Dataset, by Arena (`lmarena-ai`), [Hugging Face](https://huggingface.co/datasets/lmarena-ai/leaderboard-dataset), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changed by us: names left out, numbers rounded, two subsets joined. The same note stands inside the file, and the credit in the video description.

The published scores are kept without names in [`data/arena_2026-12-24.json`](data/arena_2026-12-24.json). The film shows no names either.

## What voters reward

| Claim | Source |
|---|---|
| Answers with mistakes on purpose, 377 paid voters | Wu & Aji, [arXiv:2307.03025](https://arxiv.org/abs/2307.03025), version 3, sections 2.2 and 2.3, pp. 3–4. Written by GPT-4 and edited by hand |
| Long with serious mistakes ahead of short and correct | Table 1, p. 2, column Crowd: 1025 against 970. Long and correct 1091, the highest. Twenty experts, on 200 of the same comparisons: 892, 1029 and 1162, so they reverse the crowd's order. No ranges are given. 55 points is about 58 in 100, hence "a little ahead" |
| Most didn't check: the authors' explanation, and the voice says so | P. 2: "Human judges generally do not thoroughly fact-check answers unless the factual error is glaringly evident" |
| Very cheerful beats neutral 64% | Arena, [*Does Sentiment Matter Too?*](https://news.lmarena.ai/sentiment-control), 22 April 2025: "Very Positive winning 78% of the time against Negative and 64% against Neutral". Tone was judged by a model. "our analysis remains observational" |
| How the correction works | Arena, [*Does Style Matter?*](https://arena.ai/blog/style-control/), 29 August 2024: "just like each model, the length difference has its own Arena Score!" |
| Length matters most | Same page: "length was the dominant style factor. All other markdown effects are second order." Table: length 0.249, lists 0.031, headers 0.024, bold 0.019 |
| OpenAI's update | [*Expanding on What We Missed with Sycophancy*](https://openai.com/index/expanding-on-sycophancy/), 2 May 2025: "User feedback in particular can sometimes favor more agreeable responses, likely amplifying the shift we saw." Read through a web reader. Rolled back from 28 April. This is feedback in ChatGPT, not votes in the arena |
| Agreeing with the user (description) | Sharma et al., [arXiv:2310.13548](https://arxiv.org/abs/2310.13548), section 4.1, pp. 5–6 (each feature shifts the chance by up to about 6%), and section 4.3, pp. 8–9 |

## Invented or simulated
- Both answers about the train, written by us. Models A, B and C.
- The net: twelve made-up models, 30 of 66 pairs meet, 60 votes each. **We chose the run on screen** (votes with seed 84, the first one with these features): only models 1 and 2 are swapped, and every bead lies inside its range. That swap is typical: the two are 2.5 points apart (182.2 and 179.7) and trade places in 47% of 1,000 rounds. Most rounds also swap another pair of near neighbours, and only 3% get everything right. The ranges are the middle 95% of 1,000 new votes drawn from the true places, so they lie round the true places, not round the beads.
- The close look at one spring: models 7 and 11, 48 votes to 12. The spring wants 400 log10(48/12) = 241 points and gets 199, the distance between the two scores the whole net settles on.
- Wu and Aji's crowd and experts have separate rating scales (each averages about 1000), so a gap on one can't be compared with a gap on the other. The picture draws the crowd's a little wider, and only the order on each is spoken of.
- "The arena only counts one model as better than another if their ranges don't touch": the rule for the rank spread. The plate says "almost certainly above", since 95% ranges leave a small chance of error.
- The path of the net as it settles is animation. Its end is the exact solution.

## Corrections to the curriculum entry
- "So does nearly everybody" pick the neat answer: we have no measurement of that for our pair, so the script lets the viewer choose and quotes Wu and Aji for the tendency.
- "Thousands of real head-to-head results as a network of springs": the net is an illustration. The real results are in section 3 and on the board.
- "Half the places blur together" is too mild for the real board: by the arena's cautious rule, 435 of 436 models share their place with others.
- Private testing is left out of the voice, since 11.2 tells it.
- 64% and "close to a coin flip" are right.

## Couldn't verify
- Whether tone and emoji are part of today's correction.
- How ties were counted in Figure 2.
- How many of the tone effect's 64% come from better models being more cheerful.
- The live page only through a web reader; it shows no ranges in that form. They come from the data set.
