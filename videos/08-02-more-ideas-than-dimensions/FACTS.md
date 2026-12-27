# 8.2 · Facts

Read on 2026-12-26: the papers as PDFs (page numbers are those of the PDFs), *Zoom In* as a web page without page numbers. Neither was read through a summary.

## Made up or worked out by us

- **The wheel** ([`experiments/five_in_two.py`](experiments/five_in_two.py), function `wheel`; [`data/five_in_two.json`](data/five_in_two.json)): five arrows of length 1, 72° apart. The names are invented. Shadows:

| Mentioned | Paris | ferret | satin | rhyme | irony |
|---|---|---|---|---|---|
| Paris | 1 | 0.309 | −0.809 | −0.809 | 0.309 |
| Paris and satin | 0.191 | **0.618** | 0.191 | −0.5 | −0.5 |
| Paris and ferret (description only) | 1.309 | 1.309 | −0.5 | −1.618 | −0.5 |

  **The reader's rule, the same in the whole film:** take a half from every reading, then the bend. Paris alone: 0.5 for Paris, nothing else. Paris and satin: 0.118 for the ferret, nothing else. The half is our choice: on the wheel anything between 0.31 and 0.61 gives the same outcome. It matters in the wide river: with a third instead of a half there would be 0.8 ghosts at 5 ideas, 82 at 10 and 17 for five out of a million (worked out in the review). The first of the two numbers ("across") is 0 for Paris, 0.951 for the ferret, 0.588 for satin, and negative for rhyme and irony.
- **The dial** (same script): the recipe of Elhage et al., with importance 0.9 to the power i, which is ours, as the paper doesn't state the numbers behind this figure in its text. Ten weights and five constants, best of 32 starts, each setting on its own. Arrows kept (length above 0.5): 2 from "always" to 70%, 3 at 60%, 4 from 50% to 20%, 5 from 17.5% down. Angles of the cross at 40 to 20%: 89 to 91°. Of the pentagon at 10%: 69 to 74°. The dropped arrows still have lengths of 0.04 to 0.28 at "always". Movement between the settings is drawn, not computed; the names of the arrows aren't shown there. The paper has three settings; the voice and the tag say that the others are ours.
- **Coin tosses** ([`experiments/room.py`](experiments/room.py), [`data/room.json`](data/room.json)), nothing trained:

| Claim | Computed |
|---|---|
| Off by about 28 of 768, under 4% | √768 = 27.7, or 3.6% (standard deviation) |
| 50,257 arrows, over a billion pairs | 1,262,857,896 pairs |
| Closest pair more than 77° apart | 77.5°, either way round (largest shadow 0.216); one random draw |
| 5, 10, 20, 50 at once | 0, 0.28, 48, 1,239 ghosts on average, 200 draws each, with the same rule: a half taken away, then the bend |
| With 20 and with 50, some are missed too | 0.015 and 1.2 on average |
| A million ideas, five at once: next to none | exact tail of 3,840 coin tosses: 0.00025 ghosts per draw, calculated and not simulated |

- **The curriculum's example** (5,000 directions in 1,000 dimensions, closest pair about 80°) checks out: 79.6°. It isn't used, because GPT-2's own sizes serve the thread better.
- "About two thousand": 2.5 × 768 = 1,920.
- Cat's eyes over headlights, the wall of mixed lamps, the pictures on the wheel, the drawn pictures in the opening, the lamps for cars and dogs, the phrases around "social security" and the pentagon that goes crooked: illustration.
- **The pictures of the wide river** ([`experiments/room_pictures.py`](experiments/room_pictures.py), [`data/room_pictures.npz`](data/room_pictures.npz)) are real draws, not sketches: the two blocks of tosses, the 600 trails, the 26 pillars, and the red points of single draws with 0 ghosts at 5, one ghost in the fourth draw of 10, 56 at 20 and 1,387 at 50. The spoken and written counts are the averages above, so the labels say "about 50" and "over 1,000". The first trail ends at 36, not at 28. The sphere of 50,257 points is only a picture, and so are the million points (the same tile repeated).

## Olah et al. 2020, [*Zoom In*](https://distill.pub/2020/circuits/zoom-in/)

All six authors are listed with OpenAI. The network is InceptionV1, trained on ImageNet.

| In the script | Source |
|---|---|
| Cat faces, fronts of cars, cat legs | "Polysemantic Neurons": "one neuron that responds to cat faces, fronts of cars, and cat legs" (4e:55) |
| Not something they share | Same: "it's looking for the eyes and whiskers of a cat, for furry legs, and for shiny fronts of cars — not some subtle shared feature" |
| The clean car detector, spread over dog neurons in the next layer | "Circuit 3: Cars in Superposition": "it spreads its car feature over a number of neurons that seem to primarily be doing something else — in particular, dog detectors" |
| "Their idea is that" it costs little if cars and dogs don't meet | Same: "As long as cars and dogs don't co-occur, the model can accurately retrieve the dog feature in a later layer". This is what the authors believe, not a measurement |

The guess about headlights and eyes is ours.

## Elhage et al. 2022, [arXiv:2209.10652](https://arxiv.org/abs/2209.10652)

| In the script | Source |
|---|---|
| Anthropic, 2022 | p. 1: Anthropic and Harvard, 14 September 2022 |
| Five ideas, two numbers, get them back | p. 1, and the set-up on pp. 9–10 |
| Always: two at a right angle. One in five: a cross. One in ten: a pentagon | p. 2, figure: 0%, 80% and 90% sparsity |
| Some count more | p. 1: "five features of varying importance" |
| Below zero is free if only one comes up | p. 13: "ReLU makes negative interference free in the 1-sparse case" |
| Taking something away before the bend | p. 13, a negative constant turns small overlaps into harmless ones; p. 23, longer arrows to make up for it |
| Jumps, not slides | p. 15, a "real phase change", for two ideas in one number; for five in two, p. 22. The flat stretches we describe are from our runs |
| "too elegant to be true", partly a quirk | p. 16: "seems 'too elegant to be true' and we think there's a good chance it's at least partly idiosyncratic to the toy model we're investigating" |
| Uneven importance, ideas that turn up together | pp. 21–25; p. 21: "superposition in real neural networks will be non-uniform" |
| At a fixed chance per idea, room grows in step with width | p. 48: "the number of features is linear in m but modulated by the sparsity" |

The word superposition is older than this paper: *Zoom In* uses it, and the paper itself says the idea "isn't a novel idea" (p. 2).

## Others

- **Gurnee et al. 2023**, [arXiv:2305.01610](https://arxiv.org/abs/2305.01610) v2, pp. 6–7 and Figure 2: neurons found for 21 compound words also "activate for a huge variety of unrelated n-grams"; summing three neurons gives "nearly perfect separation between the total activation magnitude of the 'social security' feature and all other observed token combinations"; "We believe this to be first example of neuron superposition exhibited 'in the wild' in real LLMs". Layers 1 to 3 of Pythia 1B, according to the text on the appendix figures.
- **Scherlis et al. 2022**, [arXiv:2210.01892](https://arxiv.org/abs/2210.01892) v4, p. 2, Figure 1: arrows at right angles that are only turned against the neurons also make every neuron look mixed.
- **Liu, Liu & Gore 2025**, [arXiv:2505.10465](https://arxiv.org/abs/2505.10465) v4, p. 8 and Figure 6: OPT, GPT-2, Qwen and Pythia; mean squared overlap of the rows of the output table goes roughly as one over the width. They measured that table only, and call treating tokens as ideas a "naive mapping". Description only.

## Differences from the curriculum entry

- The entry has the cross and pentagon follow from "rarer". True, but in our runs the cross is there from one time in two, and only the pentagon needs real rarity. The script says so.
- The entry stresses that wide spaces have room for enormous numbers of arrows. That's half of it: how many ideas are active at once is what limits the river, and the script makes that its main point.
- "Mixed neurons aren't messy. They're efficient." Softened: the voice says that this doesn't prove it's the reason for the cat-and-car neuron, and the description explains that a mixed neuron alone proves little.

## Not verified

- We haven't opened the paper's own notebook, so the exact importances behind its first figure are unknown to us.
- That superposition is *why* the cat-and-car neuron exists is the authors' explanation and widely shared, but not proven for this neuron.
- Pronunciation of Olah, Elhage and Gurnee.
