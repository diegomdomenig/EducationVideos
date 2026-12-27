# 8.6 · Facts

Read on 2026-12-26. The Anthropic papers, posts and the Neuronpedia report are web pages without page numbers, so sections are named instead. Papers from arXiv: page numbers are those of the PDFs, in the version named. In *Biology* we read the introduction, the method overview, multi-step reasoning, planning in poems, addition, limitations and the discussion, and in *Circuit Tracing* the passages used here. The other papers were read in their abstracts and searched for the passages used. Numbers in the *Biology* figures were taken from the text inside the paper's own figure files, not estimated by eye.

## Drawn by us

Nothing was trained, run or measured by us, and no model output is invented. Illustration: the look of the tower and the 30 million lamps, the grey lamps' number and places, the names of the small lamps inside "Texas", the eight small maps in section 8 (their share is the authors' estimate), which of the 24 poems have a lamp, the pages with Dallas and Austin, the lengths of the bars in "what the block adds", and the bars for the weather sentence, "sunny" included. The paths for Dallas and the rhyme are simplified from the paper, which calls its own diagram simplified.

## Read off the graph, or tested in the model

| Claim | How it's known |
|---|---|
| Dallas → Texas → Austin, plus "say a capital" | read off the graph, then tested by turning down and swapping |
| The direct thread from Dallas to Austin | read off the graph only |
| "rabbit" and "habit" at the line break | read off the graph, then tested by turning down and putting in "green" |
| The shortcut alone isn't enough | tested by turning down Texas (to −2×, so pushed below zero, not just off) |
| Path to Austin in Gemma 2 2B | read off the graph, then tested by turning down and swapping |
| Coming rhyme readable at the line break in open models | a probe (reading) |
| Rhyme moves in one open model only | tested, by replacing the river at the line break |

## The stand-in

| In the script | Source |
|---|---|
| March 2025, Anthropic | both papers, published 27 March 2025 |
| Claude 3.5 Haiku, 2024 | Lindsey et al., [*Biology*](https://transformer-circuits.pub/2025/attribution-graphs/biology.html), introduction: released October 2024 |
| Feed-forward blocks replaced, attention copied, gaps filled with "error nodes" | *Biology*, Method Overview |
| 30 million lamps | same: "a total of 30 million features across all layers" |
| Same next word in half of cases (description) | Ameisen et al., [*Circuit Tracing*](https://transformer-circuits.pub/2025/attribution-graphs/methods.html), From Cross-Layer Transcoder to Replacement Model. This is the 18-layer research model with 10 million features, on tokens that it predicts correctly with less than 80% confidence. No such figure was found for Haiku |
| Agreement falls with distance (description) | same, Evaluating Mechanistic Faithfulness: cosine about 0.8 one layer later, then errors "compound significantly over layers" |
| Names by hand; chosen before the tests | *Biology*, Method Overview: "manually grouping"; "we choose our feature labelings and supernode groupings prior to measuring perturbation results" |

## Dallas

| In the script | Source |
|---|---|
| Path, two routes, shortcut | *Biology*, Multi-step Reasoning. The prompt there is "Fact: the capital of the state containing Dallas is"; we leave out "Fact:" in the voice and on the strip |
| Austin 98% | figure "Interventions testing the Dallas capital prompt" |
| What the tests can and can't show (description) | *Circuit Tracing*: attention is held fixed in the perturbations, and direct effects are "nearly forced to be confirmed"; the telling part is the knock-on effects |
| "say a capital" turned down: Texas 76%, Austin 1% | same figure |
| Dallas turned down: Albany 34%, "another capital" 33% | same figure; the Texas features fall to 0%. The other capital is Sacramento. We hide its name on screen so that the swap isn't given away |
| Texas turned down: Austin 6%, best word 11% | same figure. The word at 11% is an unreadable sign there, "the top word" here |
| "state" turned down: Austin 91% (description) | same figure |
| "capital" turned down: Texas 66% (not used) | same figure |
| California: Sacramento 97%; Atlanta 78%; Beijing 66%; Constantinople 93%; Victoria 92% | figure "Interventions replacing Texas with other states, provinces, and countries" |
| Four times the push | same figure: +2× for California and Georgia, +8× for British Columbia, China and the Byzantine Empire; Texas at −2× throughout |
| 50 two-step questions, 54 / 70 / 70% (description) | Gurnee et al., [*Global Workspace*](https://transformer-circuits.pub/2026/workspace/index.html), July 2026: Haiku 4.5, Sonnet 4.5, Opus 4.5, with the "Jacobian lens", a different tool |

## The rhyme

| In the script | Source |
|---|---|
| The couplet | *Biology*, Planning in Poems. "Sampling the most likely token at each step" |
| The team expected improvisation | same, and Discussion, Unexpected Discoveries |
| Green put in at the line break: "evaded the farmer, so youthful and green"; 73% | figure for "Planned Words Determine Sentence Structure": rabbit and habit −10×, green +5× of its maximum; 500 samples. The line is one of the paper's examples |
| Unchanged: habit 34, it 34, rabbit 22 (description) | same figure |
| 25 poems, 70% | same section, with "rabbit" and "green" |
| Planned words in about half of the poems (description) | same section, footnote |
| The push does nothing elsewhere (description) | "Planning Features Only Matter at the Planning Location", one poem |

## Others

| In the script | Source |
|---|---|
| Stanford, three families, more than ten sizes; readable in the larger ones; used only by Gemma 3 27B | Ma & Rui, [arXiv:2605.07984](https://arxiv.org/abs/2605.07984) v2, ICML 2026 workshop, pp. 1, 5–7. 63% at the best layer, range 48 to 78, five pairs of lines. In Gemma 3, all sizes were readable; in Qwen 3 and Llama 3, the largest ones (Figure 4) |
| Small models: no plan found at the line break | Jacopin, [arXiv:2609.18440](https://arxiv.org/abs/2609.18440) v1, pp. 1–7. Four models, 0.6 to 2.6 billion weights. He stresses that it says nothing about Haiku itself |
| Hanna & Ameisen (description) | [arXiv:2604.12493](https://arxiv.org/abs/2604.12493), ICLR 2026, abstract |
| Swap in Gemma 2 2B: Sacramento, 37% | [circuit-tracer tutorial](https://github.com/safety-research/circuit-tracer/blob/main/demos/circuit_tracing_tutorial.ipynb), saved output: Texas −2×, California +2×. Also there: "say a capital" off gives Texas; Texas off gives capitals of other states; "state" off changes little; China gives Beijing 21%; British Columbia didn't work at that strength. The library began in the Anthropic Fellows programme |
| Fourteen open models | Ma & Rui: Qwen 3 0.6, 1.7, 4, 8, 14, 32B; Gemma 3 1, 4, 12, 27B; Llama 3 1, 3, 8, 70B. Lit as readable: every Gemma, Qwen 32B, Llama 70B (their gap is clearly above zero) |
| Ring of weekdays in the smallest GPT-2 | 8.1, section 8, and its FACTS.md: Engels et al. 2024 |
| Path to Austin in Gemma 2 2B, with shortcut | [*The Circuits Research Landscape*](https://www.neuronpedia.org/graph/info), August 2025, section on model biology. Its prompt is "The state containing Dallas has its capital in". That section is by Hanna, Lewis and Ameisen, and Ameisen works at Anthropic |
| 80% with a country, 5% with a year | Yang et al. (Google DeepMind, UCL, Google Research, Tel Aviv), [arXiv:2411.16679](https://arxiv.org/abs/2411.16679) v2, abstract: "latent composability", best models |

## Limits

| In the script | Source |
|---|---|
| About a quarter; chosen because they worked | *Biology*, A note on our approach and its limitations: "satisfying insight for about a quarter of the prompts we've tried"; "The examples we highlight are success cases" |
| One word at a time; more than an hour | *Biology*, Limitations: "a single output token at a time"; "a slow manual process that can take over an hour for one of our researchers". Elsewhere: overall picture "usually clear within 1–2 hours" |
| Attention not explained | same, Missing Attention Circuits. A follow-up of July 2025 (Kamath et al.) works on this |
| "a very significant likelihood our present method would miss the important safety-relevant computation" | *Biology*, Discussion, A Path to Safety Auditing Applications, word for word |
| "has proven difficult"; own parts instead of a stand-in | Lindsey, [*Priorities update*](https://transformer-circuits.pub/2026/priorities-update/index.html), 3 December 2026: "Global mechanistic understanding has proven difficult."; "we are mostly studying the model's native components [...] rather than training sparse replacement models". The second is said about locating the causes of specific behaviours |

## The sum (description only)

*Biology*, Addition, and *Circuit Tracing*, Addition Case Study. Turning down the feature for the last digit 6 gives 98, but turning down the one for 9 gives 91, not 92, and the authors say that such numerology "must be taken with a grain of salt". Rules of thumb in open models: Nikankin et al., [arXiv:2410.21272](https://arxiv.org/abs/2410.21272), October 2024, ICLR 2025. Broken-up shapes: the Neuronpedia report, Limitations.

## Differences from the curriculum entry

- The entry's opening gives away Texas and California. We let the viewer think of Texas first, and keep the swap for section 5.
- "The model picks the rhyming word before it starts the line" is too general. It was shown in examples from one model, with planned words found in about half of the poems, and most open models tested since don't use such a plan.
- "The idea of Texas lights up": there's a shortcut straight from Dallas to Austin as well.
- The sum by two routes is only in the description. It would have been a third example, 8.4 has just done addition, and 7.8 has covered explanations that don't match.

## Not verified

- How large the grey share of the Dallas map is. The paper only says that error nodes contribute significantly even in its own examples.
- Which token the Texas lamps sit on. Our picture puts them above "Dallas", as the paper's simplified diagram does.
- 8.3, 8.4 and 8.5 may still change; the recap in section 9 rests on their present versions.
