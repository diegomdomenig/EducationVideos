# 8.3 · Facts

Read on 2026-12-26. Papers as PDFs (page numbers are those of the PDFs), posts and the two Anthropic web papers as web pages without page numbers. We searched the text of the originals and read the passages quoted here; we didn't read every paper from start to end. None was taken from a summary.

## Made up or worked out by us

Both clouds come from [`experiments/star.py`](experiments/star.py), results in [`data/star.json`](data/star.json). Plain dictionary learning in two dimensions: a non-negative lasso for the lamps, then each arrow moves to where it rebuilds best. No network is trained, and nothing here comes from a real model.

| Claim | Computed |
|---|---|
| Eight thousand dots | 8,304 of 20,000 texts, those with at least one idea. Each idea 1 in 10, strength even between 0 and 1 |
| Most were pushed by a single idea, 80% | 79.7% |
| At "always", the spokes drown | 8.4% of dots within 3° of a spoke, which is what luck gives (8.3%). At 1 in 10 it's 81.5% |
| Ten starts, all arrows within a degree | largest miss 0.26° in each of ten |
| Description: "every other time", nine of ten starts; "always", about 10° or more | misses of 0.5 to 0.6° in nine, 29° in one; "always" 9.9 to 36° |
| Two dictionaries of eight on the ring | first (gold): 20.0, 59.1, 94.0, 147.7, 200.4, 253.4, 305.9, 341.9°. Second (white): 35.3, 89.3, 144.7, 180.6, 214.0, 267.2, 306.6, 344.3° |
| Noon; shortly before ten; twenty past one | 360° = 24 hours: 180.6° = 12:02; 147.7° = 9:51; 200.4° = 13:22 |
| Description: by the papers' test all eight have a partner | 0.7 or more means at most 45° apart. The largest gap from a white arrow to the nearest gold one is 19.8° (match 0.94) |
| Ten arrows: the five come back every time, the spares elsewhere | ten starts, 400 steps: all five spokes within 0.92°; spares differ from start to start and carry 7 to 13% of the light |
| Rebuilt equally well, 98.8% | 0.9883 both; price paid 0.10022 and 0.10031 |

These are the two best of eight starts. With six arrows the runs end up closer to each other, so eight was chosen because it shows the effect clearly.

Illustration: the river rebuilt lamp by lamp, which boroughs have an entry and the map itself, which lamps have a partner, the bars under "the load", the sheet in the cloud, how often each side missorts texts, the scores of the names, the answers that turn, the arrows and clouds of section 8 (the shares lit, 43% and 7 to 9%, are the paper's). The step from our ring to real models is a guess, and the script says so.

## Successes

| In the script | Source |
|---|---|
| Autumn 2023, two groups, weeks apart, small models | Cunningham et al., [arXiv:2309.08600](https://arxiv.org/abs/2309.08600), first version 15 September 2023 (EleutherAI, MATS, Bristol AI Safety Centre, Apollo Research). Bricken et al., [*Towards Monosemanticity*](https://transformer-circuits.pub/2023/monosemantic-features/), 4 October 2023, a one-layer transformer. Bricken et al. call Cunningham's work a "parallel investigation" |
| May 2024, Claude 3 Sonnet, up to 34 million | Templeton et al., [arXiv:2605.29358](https://arxiv.org/abs/2605.29358) (the 2024 web paper, put on arXiv in 2026), p. 4: 1,048,576, 4,194,304 and 33,554,432 entries, middle layer |
| Fewer than 300 lit, most of the river back | pp. 4–5: fewer than 300 on average; "at least 65% of the variance" |
| English, Chinese, photographs, trained on text only | pp. 9 and 12 |
| Ten times its record, "is the bridge" | p. 12: clamped "to 10× its maximum activation value"; "the model starts to self-identify as the Golden Gate Bridge!" |
| OpenAI, GPT-4, 16 million | Gao et al., [arXiv:2406.04093](https://arxiv.org/abs/2406.04093), 6 June 2024, p. 1 |
| DeepMind, hundreds of dictionaries for open models | Lieberum et al., [arXiv:2408.05147](https://arxiv.org/abs/2408.05147), 9 August 2024, p. 1: all layers of Gemma 2 2B and 9B, some of 27B. "More than 400" is from DeepMind's announcement, seen only in a search result |
| GPT-4o, bad advice, a villain's lamp | Wang et al. (OpenAI), [arXiv:2506.19823](https://arxiv.org/abs/2506.19823), 24 June 2025, pp. 1–2 and 7–9: 2.1 million entries; narrow bad advice in areas such as cars, health and law; latent #10, "toxic persona", "most strongly controls" it; its top texts are "usually toxic speech by morally questionable characters"; steering both ways, Figures 8 and 9 |

## Limits

| In the script | Source |
|---|---|
| Two of three lamps never came on | Templeton et al., p. 5: 65% dead, over 10⁷ tokens |
| Boroughs of London, about 60% | p. 25: the model "can list all of the London boroughs"; entries for "about 60%" |
| San Francisco: 1, 2, 11 | p. 22 |
| Description: "all the features", "the right frame" | p. 52 |
| Llama, 131,000 entries, 30% | Paulo & Belrose (EleutherAI), [arXiv:2501.16615](https://arxiv.org/abs/2501.16615) v2, 28 January 2025, pp. 1–2; shared means 0.7 or more for encoder and decoder, p. 3; clear entries without a partner, pp. 4–6; TopK recipe; a price on light (ReLU with L1) and smaller dictionaries steadier, pp. 1 and 6. The meaning scores are from 32,000-entry dictionaries on Pythia 160M, not Llama, pp. 4–6, so the script no longer claims meaning for Llama's |
| "Paulo and Belrose suggested something like it" | same, p. 2: different runs "might converge to different ways of 'linearizing' the nonlinear features" |
| GPT-2, 96 dictionaries, three in four | Gerasimov et al. (T-Tech), [arXiv:2606.12138](https://arxiv.org/abs/2606.12138), 10 June 2026, pp. 3–4: 16,384 entries, layer 7, mean 0.746. Their match looks at one arrow only, not two, so 75% and 30% aren't quite the same measure |
| A price on light: steadier lists, worse copies | same, Table 1, p. 8: with L1 under 1% unstable, variance explained .833 and .856; with TopK 5–12%, .862–.902 |
| The ones that come back carry most of the load | same, pp. 4–5; the unstable are more often word fragments or punctuation |
| Those that don't return share the same slice of the space | same, pp. 6–7, "reproducible lower-rank subspaces"; p. 9: this doesn't prove that every unstable entry arises so. "Slice" is our word for a subspace |
| Random GPT-2: far fewer return | same, p. 8, Figure 8 |
| Harmful requests: probe nearly perfect, dictionary worse | Smith et al. (Google DeepMind), [post of 26 March 2025](https://www.lesswrong.com/posts/4uXCAJNuPKtKBsi28/negative-results-for-saes-on-downstream-tasks): "Dense linear probes perform nearly perfectly, including out of distribution"; small sets of entries "distinctly worse" on new disguises |
| No longer a priority, for the moment | same: "we are deprioritising fundamental SAE research for the moment"; also "We do not think that SAEs are useless" |
| Much of the year before | Nanda et al., [1 December 2025](https://www.alignmentforum.org/posts/StENzDcD3kpfGJssR/a-pragmatic-vision-for-interpretability): "We spent much of 2024 researching sparse autoencoders" |
| Names on random networks | Heap et al. (Bristol), [arXiv:2501.17727](https://arxiv.org/abs/2501.17727) v2, pp. 1 and 4–5: "in many settings", similar scores |
| Description: hint in Anthropic's appendix | Bricken et al., "Randomized Transformer": "for automated interpretability the randomized features have a higher median score"; people and the output test preferred the trained one |
| Exploring yes, known targets no | Nanda et al. 2025: "a powerful tool for unsupervised discovery, but when there is a clear thing to study, you are better served by constructing a dataset". The same case: Peng et al., [arXiv:2506.23845](https://arxiv.org/abs/2506.23845), ICML 2026 |
| 3,200 arrows in 100 numbers, 20 at a time; 71%; 43% and 7–9%; the common ones found | Korznikov et al., [arXiv:2602.14111](https://arxiv.org/abs/2602.14111) v2, NeurIPS 2026, pp. 4–5, the setting in which some ideas are far rarer than others. If all are equally common, one of the four recipes finds nearly everything (99.9%), and the other three almost nothing. The authors call it a critique of how dictionaries are tested, "not a verdict against SAEs as a paradigm" (p. 10) |
| Description: 113 datasets | Kantamneni et al., [arXiv:2502.16681](https://arxiv.org/abs/2502.16681), pp. 1–2 |
| Description: asking, or simpler arrows, steers better | Wu et al., [arXiv:2501.17148](https://arxiv.org/abs/2501.17148), p. 1, "SAEs are not competitive" |
| Description: Sonnet 4.5 | Nanda et al. 2025, "SAEs did not beat steering". DeepMind's account of Anthropic's work; we didn't open Anthropic's own report |
| Description: Sam Marks | his exchange with Neel Nanda, copied under the March 2025 post |

## Differences from the curriculum entry

- "Train twice and you share only about a third" is one setting (Llama 3 8B, one feed-forward layer, 131,000 entries). On GPT-2 with smaller dictionaries, three quarters come back. Both are in the script.
- The entry opens with the Golden Gate Bridge. The script opens with the star, which answers the last question of 8.2, and the bridge comes in section 3.
- "Turned it all the way up" was ten times the highest value seen in the data.
- "Millions of features": 34 million were trained for, but 65 percent of those never came on.
- "Simple probes beat it on some practical tasks": the evidence is broader, with probes, steering and names all tested against simple rivals.
- "One real activation rebuilt": we have no real one, so it's an illustration.

## Not verified

- Sam Marks's employer (Anthropic) is from general knowledge, not from the page.
- Welch Labs has made a film on this subject, as far as we remember with Gemma and its dictionaries. Its transcript isn't in our folder and a search didn't find a page about it, so we couldn't compare. The star, the ring and the order of this script are our own.
- We found no independent repeat of Korznikov et al. or of Gerasimov et al.
- That a network of 8.4's kind "adds in a way you didn't learn at school" is that video's subject and checked there.
- Pronunciation of Paulo, Belrose, Korznikov and Gerasimov.
