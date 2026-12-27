# Facts and sources for 13.4

All sources were opened on 27 December 2026. Page numbers are those of the arXiv PDF.

## Our own calculation (nothing trained, nothing downloaded)

[`experiments/guidance.py`](experiments/guidance.py) → [`data/guidance.json`](data/guidance.json). It uses the exact wind of 13.3 (`wind.py`), once over all shells and once over those labelled "fox". 60 foxes right, 60 lighthouses left; 75 shells labelled "fox", 15 of them lighthouses. 4,000 grains from a round Gaussian cloud, 100 equal steps.

| In the film | Result |
|---|---|
| Four out of five on a fox at strength 1 | 80.6%; the labels say 60/75 = 80% |
| Half on lighthouses at strength 0 | 50.3% on foxes |
| Ninety-eight in a hundred at 3 | 98.3% |
| Every single one at 8 | 100.0% |
| Half of the grains on four shells | At 8: four shells hold half, 24 of 60 reached. At 1: 27 shells hold half, all 60 reached. Eight other random beaches: 4, 4, 4, 5, 4, 4, 5, 4 |
| They're at the outer rim | The four fullest shells are the 2nd, 1st, 4th and 8th from the right of all 60. No grain ends left of the middle of the foxes |
| Where the first gust aims | Left to right: strength 1 at 0.96, 3 at 2.98, 8 at 8.02. The foxes lie from 0.94 to 2.46. The same from every starting place |
| The same grain, two words | At strength 3, 98.3% of the grains end on a fox with the one word and on a lighthouse with the other |
| "In eight of them, most of the grains missed the shells" | Each wind gets a small smooth random error of its own (typically 0.1; the starting cloud has spread 1). Share more than 0.2 from any shell, ten tries: strength 1: 0 to 4%; strength 3: 11, 13, 35, 39, 57, 57, 65, 90, 92, 98%; strength 8: 11, 15, 80, 84, 94, 98, 99, 100, 100, 100% |
| "One where nearly all of them flew out past the last fox" | Try 1 of 0 to 9: 96% go more than 0.1 past the rightmost shell. Typical landing place (3.01, −0.22). Most went past the last fox in five of the ten. **Chosen for the picture; the film says so.** The burnt fox is painted for this place |
| "Wherever its two winds are wrong in different ways" | If the two errors are nine-tenths alike: 0 to 100% on bare sand at 8, over half in four tries. If they're the same: 0 to 39%. In the description |
| "It only had wrong labels to repair" | With every label right, strength 1 gives 100% foxes. At 8, half of the grains lie on two shells, and 14 are reached |
| Strength 3 already aims past the last fox | 2.98 against 2.46 |
| By hand | (3, 1) − (1, 2) = (2, −1); (1, 2) + 3 · (2, −1) = (7, −1). Round numbers, made up |

**Chosen by us:** the two groups, one wrong label in five, the strengths 0, 1, 3 and 8. On this beach the loss of variety is mostly left to right (spread 0.41 → 0.16) and small up and down (0.59 → 0.54), because the two groups only differ left to right. In the description.

**Drawn, not calculated:** the foxes and lighthouses, and the rule that turns a shell's place into ears, fur, tail and light. The burnt fox is that rule carried on. So "they look like brothers" is calculated as a crowding of places and drawn as likeness. The kite and the tray in sections 1, 2 and 9 are illustrations.

**Limits of the toy.** Two dimensions and two groups. With exact winds, the late gusts bring everything back onto shells; the film says so. The formula also only ever copies its shells (13.3).

## The small code and the way in for the words

| Claim | Source |
|---|---|
| Two networks squeeze and unfold; the wind works in between | Rombach et al., December 2021, [arXiv:2112.10752](https://arxiv.org/abs/2112.10752) (LMU Munich, Heidelberg, Runway), abstract, sections 1 and 3.1. The first stage "only eliminates imperceptible details" (figure 2) |
| About fifty times fewer numbers | Peebles and Xie, [arXiv:2212.09748](https://arxiv.org/abs/2212.09748), section 3.2: "for 256 × 256 × 3 images, z has shape 32 × 32 × 4". 196,608 / 4,096 = 48 |
| "Most of these programs" | Our summary. FLUX.2 "builds on a latent flow matching architecture" ([bfl.ai](https://bfl.ai/blog/flux-2), November 2025); Qwen-Image-2.0 squeezes 16 times in each direction ([arXiv:2605.10730](https://arxiv.org/abs/2605.10730), May 2026). Pixel models exist |
| The tray asks the words, through attention | Rombach et al., section 3.3 (cross-attention). A simplification: many newer models put words and tiles on one strip, among them Qwen-Image-2.0 |
| **Correction to the entry** | It suggests that the transformer paper brought the prompt in through attention. Peebles and Xie used class labels, not text, and their best variant wasn't cross-attention but adaptive layer norm (section 3.2, figure 5). The text attention is in Rombach et al. In the script, the transformer is only in the description |
| The caption is left blank, "perhaps one time in ten" | Ho and Salimans, algorithm 1 and section 4: they tried 0.1, 0.2 and 0.5; 0.1 and 0.2 did about equally well |

## Guidance

| Claim | Source |
|---|---|
| Ask twice, exaggerate the difference | Ho and Salimans, Google, July 2022 (short version at a NeurIPS 2021 workshop), [arXiv:2207.12598](https://arxiv.org/abs/2207.12598), equation 6: (1 + w) · with − w · without. **Our strength is w + 1.** They mix noise predictions; for noise of this kind, that's the same as mixing the winds |
| Obedience for variety | Same, section 4.1: guidance "has the expected effect of decreasing sample variety and increasing individual sample fidelity" |
| Colours too strong | Same, p. 6 (figure 3, w = 3): "strongly guided samples such as these display saturated colors". Karras et al., p. 3: "over-saturation of colors". "Burnt" is our word |
| The standard way | Bradley and Nakkiran, p. 1: "used in almost all modern text-to-image diffusion models". Ventura et al., November 2026: "the de facto standard" |
| The usual explanation, "just how wrong" | Bradley and Nakkiran (Apple), August 2024, [arXiv:2408.09000](https://arxiv.org/abs/2408.09000), abstract: neither common sampler "generates the gamma-powered distribution". Chidambaram et al. (Duke, MIT, Harvard, Johns Hopkins), September 2024, [arXiv:2409.13074](https://arxiv.org/abs/2409.13074), abstract: "guidance fails to sample from the intended tilted distribution". Both in simple cases, hence the wording. The flaw was known before |
| The crowd at the edge | Chidambaram et al., abstract: "the guided model samples more heavily from the boundary of the support", and with any error, "sufficiently large guidance will result in sampling away from the support". Both happen on our beach |
| Pictures at strength 1 are muddled, not fully understood | Bradley and Nakkiran, p. 1: plain conditioning "usually does not perform well ... for reasons that are unclear", samples "visually incoherent and not faithful to the prompt". Ventura et al. 2026, p. 1: "consolidated, yet still unclear, ineffectiveness" |
| One idea: the plain wind is the clumsier one; a weaker copy instead | Karras et al. (NVIDIA, Aalto), NeurIPS 2024, [arXiv:2406.02507](https://arxiv.org/abs/2406.02507), section 3: the plain one "faces a more difficult task", "to generate from all classes at once", with "a small slice of the training budget", and gets "a worse fit". Section 4 for the weaker copy; abstract: "without compromising the amount of variation". Tested mostly on ImageNet. **Interpretation**, not settled |
| Needed even with good labels | Ho and Salimans, Karras et al. and others test on ImageNet's class labels. Their aim is to trade variety for fidelity, not to repair labels |

**Later work (description only).**
- Pavasovic, Verbeek, Biroli, Mézard (Meta, ENS, Bocconi), May 2025, [arXiv:2502.07849](https://arxiv.org/abs/2502.07849): distortions "vanish as the data dimension grows". Limits our toy.
- Ventura, Achilli, Ambrogioni, Lucibello, NeurIPS 2026, [arXiv:2602.00716](https://arxiv.org/abs/2602.00716), version 5 of 3 November 2026: distortions "persist when the number of classes scales exponentially with the data dimension"; standard schedules "cannot prevent variance shrinkage".
- Kynkäänniemi et al., NeurIPS 2024, [arXiv:2404.07724](https://arxiv.org/abs/2404.07724), abstract: guidance is "clearly harmful toward the beginning", "largely unnecessary toward the end".
- Sergievskii et al. (HSE, Yandex), August 2026, [arXiv:2608.16786](https://arxiv.org/abs/2608.16786), abstract: eight methods, two open models, "No method consistently improves on CFG". A preprint.
- Floros et al. (Imperial, Microsoft), October 2026, [arXiv:2610.21550](https://arxiv.org/abs/2610.21550): for editing, guidance is "implicitly harmful" in the noisy phase. Not in the film.
- "Many fast versions imitate the guided result in one go": general knowledge. An example of few-step distillation is Qwen-Image-2.0, 40 steps to 4. Not checked for each product.

## Two camps, late 2026

| Claim | Source |
|---|---|
| Emu: everything as tokens | *Emu3.5*, BAAI (Beijing), October 2025, [arXiv:2510.26583](https://arxiv.org/abs/2510.26583), abstract: "a unified next-token prediction objective". A faster variant fills in many tokens at once |
| OpenAI 2025: "piece by piece" | [*Addendum to GPT-4o System Card: Native image generation*](https://cdn.openai.com/11998be9-5319-4302-bfbf-1167e093f1fb/Native_Image_Generation_System_Card.pdf), March 2025, section 2.1: "Unlike DALL·E, which operates as a diffusion model, 4o image generation is an autoregressive model natively embedded within ChatGPT". "Piece by piece" is our translation of "autoregressive". It doesn't say what the pieces are, so the film doesn't say "tokens" for it |
| "About a later version, in April 2026, they wouldn't say" | [VentureBeat](https://venturebeat.com/technology/openais-chatgpt-images-2-0-is-here-and-it-does-multilingual-text-full-infographics-slides-maps-even-manga-seemingly-flawlessly), 21 April 2026: the research lead for Images 2.0 declined to confirm whether it's diffusion or autoregressive. [Images 2.5](https://openai.com/index/introducing-chatgpt-images-2-5/) (8 September 2026) doesn't mention it |
| FLUX flows (description only) | [FLUX 3](https://bfl.ai/blog/flux-3), 23 July 2026: "the same underlying multimodal flow matching model" |
| HunyuanImage 3.0: tokens for text, pictures flow | Tencent, September 2025, [arXiv:2509.23951](https://arxiv.org/abs/2509.23951), section 3.1: "text tokens are modeled via autoregressive next-token prediction, while image tokens are modeled through a diffusion-based prediction framework" |
| Meta's early demonstration (corner of the picture) | Zhou et al., *Transfusion*, August 2024, [arXiv:2408.11039](https://arxiv.org/abs/2408.11039), abstract. It "scales significantly better" than tokens for pictures, in their own comparison |
| Token models mostly ask twice as well | Zhou et al. (Yale, NUS, Cisco), November 2026, [arXiv:2611.29002](https://arxiv.org/abs/2611.29002), p. 1: "most AR models adopt Classifier-Free Guidance". They explain its effect there differently, by a habit of repeating the last token |

**Not in the film because makers don't say it clearly:** Google's Nano Banana 3 (model card, 8 December 2026, refers to Gemini 3.6 Flash; we didn't open that card) and Meta's Muse Image (July 2026; a summary of its blog mentions "visual tokens for generation", which leaves open whether they come from a fixed list). On the public Arena of 16 December 2026, OpenAI's models led. Not in the film, as it dates quickly.

## Couldn't verify, or our own reading

- The web pages were read through an automatic reader, by us and by the auditor, who found the same wording at bfl.ai and VentureBeat. Neither is quoted aloud.
- "One reason why so many of these pictures look alike": follows from Ho and Salimans and Chidambaram et al. There are others, such as similar training pictures and later training on what people like.
- "Captions on the web are often wrong": general knowledge. One in five is our choice, not a measurement.
- "The only really new one was the wind": the curriculum's introduction to Part 13.
- Anthropic isn't mentioned in the film.

## Rendering this film again

Scenes 2 to 9 fade up from dark, which blinks on a bright beach. After the final clips arrive, run `.venv/bin/python tools/dissolve.py videos/13-04-painting-with-words`, then `tools/build.sh`. The first turns each dip into a short dissolve and changes no lengths.
