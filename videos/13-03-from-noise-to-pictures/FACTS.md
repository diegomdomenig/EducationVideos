# Facts and sources for 13.3

All papers were opened on 27 December 2026. Page numbers are those of the arXiv PDF.

## Our own calculations (nothing trained, nothing downloaded)

[`experiments/wind.py`](experiments/wind.py) → [`data/wind.json`](data/wind.json). Seeds start in a round Gaussian cloud, daisies are 120 points at equal distances on a spiral.

| In the film | Result |
|---|---|
| 4,000 seeds all end on the 120 daisies, none in between | With 200 equal steps: every seed within a tenth of a gap of a daisy, 120 different landing places. Each daisy gets 17 to 47 seeds |
| The seeds draw together, then open out | Follows from the formula: at the start the wind points at the middle of all daisies |
| One giant step lands everything in the same spot | 1 step: one landing place, (0.244, 0.041), the average of all daisies |
| Fewer steps (description) | 16 steps: 23% within a tenth of a gap; 50 steps: 95%; 200 steps: 100% |
| 73 in 100 | Two daisies at heights +1 and −1, halfway (t = ½), seed at height ¼. Expected heights then are ±½, spread ½. Weights e^(−(¼−½)²/(2·¼)) = e^(−0.125) = 0.882 and e^(−(¼+½)²/(2·¼)) = e^(−1.125) = 0.325, so 0.882/1.207 = 0.731. Drawing four million lines gives 0.732. At ½ it's 0.881 |
| Blurred a little: between the daisies, still on the spiral | A true blur: the wind averaged over a soft round neighbourhood of width 0.1 (gap 0.133). 25% end within a tenth of a gap of a daisy, 99.8% within half a gap of the curve |
| Blurred a lot more: most miss it | Width 0.4: 3.5% within half a gap of the curve (the auditor's own version gave 12%) |
| Funnels, not whirls | The wind has no rotation: the auditor measured a curl of zero. It's a weighted average of straight pulls towards the daisies |
| "Passing through just then" | 73 in 100 counts lines that are at that spot halfway. Of all lines through it at any time, about 70 in 100 go up |

[`experiments/scarecrows.py`](experiments/scarecrows.py) → [`data/scarecrows.json`](data/scarecrows.json). Eight drawings of ours, 40 × 40 squares, three colours each.

| In the film | Result |
|---|---|
| 40 of 40 are copies | Difference from the closest of the eight under 0.01 in every run |
| The brown fellow, the same from any static | One step gives exactly the average of the eight drawings |
| Red hat, rust coat, brown trousers: not among the eight | Window 13 × 13, run 4. Without the window, the same static gives a copy: red hat, mustard coat, brown trousers |
| Plum coat, one rust sleeve, one teal | Window 13 × 13, run 3 |
| **Chosen examples** | Of 40 runs, 2 are copies, 6 clean new combinations, 32 have parts that don't match. The film shows all forty and says so. The window size is our choice after trying five |

The blurred wind is our illustration of "a mistake that helps". It isn't a claim about how a network's error looks; Kaiser and Kollmann (below) say that real errors are structured, unlike the toy's.

## The method

| Claim | Source |
|---|---|
| Learning the arrow along a straight line from noise to a picture | Lipman et al. 2022, [arXiv:2210.02747](https://arxiv.org/abs/2210.02747), section 4.1, equations 20 to 23. They leave a tiny spread σ_min around each picture; our formula sets it to zero |
| The average is what gets learned | Theorem 2, p. 4: training on single lines and training on the average field have the same gradients. Bertrand et al. 2025, [arXiv:2506.03719](https://arxiv.org/abs/2506.03719), section 2, equations 3 to 6, for the softmax form over training points |
| Diffusion as a relative | Abstract: Gaussian paths "which subsumes existing diffusion paths as specific instances" |
| Diffusion asks for the noise | Ho et al. 2020, [arXiv:2006.11239](https://arxiv.org/abs/2006.11239), equation 14. They used 1,000 steps (section 4; not in the film). The idea is from Sohl-Dickstein et al. 2015, hence "2015 to 2020" on the name plate |
| "The path may tremble a little" | Ho et al.'s sampler adds fresh noise in every step. Deterministic versions exist, hence "may" |
| "At least a million directions" | A picture of 1,000 × 1,000 has a million squares and three colours for each. Real systems often work on a compressed version, which 13.4 covers |

## The puzzle

- **A perfect solution can only copy.** Kamb and Ganguli, p. 2: "Thus, any originality in the outputs of diffusion models must lie in their failure to achieve the very objective they are trained on". Bertrand et al., p. 3: "the model memorizes the training data and fails to generalize". Bonnaire et al., p. 4: this solution "is known to inevitably recreate samples of the training set".
- This holds for a finite collection, the squared error averaged over it, and a wind followed to the end.
- **It isn't the randomness of the lines.** Bertrand et al. trained directly on the averaged arrow and got as good or better pictures, and see new pictures "precisely when the limited-capacity neural network fails to approximate the optimal closed-form velocity field" (p. 2). Not said aloud.

## Two piles

Kadkhodaie, Guth, Simoncelli, Mallat, ICLR 2024, [arXiv:2310.02557](https://arxiv.org/abs/2310.02557) (New York University, Flatiron Institute, Collège de France).

- Section 2.2 and figure 2, p. 5: "For N = 10⁵, the two networks generate nearly identical samples, which no longer resemble images in their corresponding training sets." For N = 1 to 100, "the networks memorize".
- CelebA, downscaled to 80 × 80 (appendix A). Near-duplicates (similarity above 0.95) were removed (appendix B). CelebA has several photos of the same people, so **the same person may be in both piles**. The film therefore says that no *photo* was in both.
- LSUN bedrooms gave a similar result (appendix B.3).
- **Limits.** Wang, Zavatone-Veth and Pehlevan, ICML 2026, [arXiv:2602.02908](https://arxiv.org/abs/2602.02908), abstract: "the shared Gaussian statistics across splits already predict much of the generated images". It fits "what the two piles have in common" and is in the description.
- "It must come from what the two piles have in common" is our conclusion. The network's build is shared too.

## Which mistakes

| Claim | Source and limits |
|---|---|
| Twice the pictures, twice the time until copying; good pictures equally early | Bonnaire, Urfin, Biroli, Mézard, NeurIPS 2025, [arXiv:2505.17638](https://arxiv.org/abs/2505.17638) (ENS Paris and Bocconi, Milan), abstract and section 2, figure 2: "τ_mem increases linearly with the training set size n, while τ_gen remains constant". Grey 32 × 32 faces; figure 2 shows 512 to 4,096 pictures for copying. Favero, Sclocchi and Wyart, [arXiv:2505.16959](https://arxiv.org/abs/2505.16959), found the same proportion independently |
| Broad sweep first, small whirls later | Bonnaire et al., pp. 2–3: "a behavior likely rooted in the spectral bias of neural networks". Hence "seems to" |
| Big models probably stop long before | A conjecture: Marion and Wu, section 3, "We conjecture that for most practical setups the dataset is large enough that the time required to transition to memorization exceeds any reasonable training budget" |
| Blinkers predict small networks | Kamb and Ganguli, ICML 2025, [arXiv:2412.20292](https://arxiv.org/abs/2412.20292) (Stanford), abstract and section 5.2: median r² of about 0.94 to 0.96 for the best network on each of four sets of small pictures, after fitting the window size to the networks. The windows shrink on the way. On three of four sets the best version lets a patch come from anywhere in the picture, apart from its edges; on faces, one kind of network matched better with fixed places. Our scarecrow run has one fixed window and fixed places, so the corner says "idea: Kamb and Ganguli" |
| Fingers | Section 5.3: "different parts of the image more than a few pixels away must decide whether to develop into e.g. an arm or a pant leg without knowing the total number of limbs". The section opens with "incorrect numbers of fingers and limbs" as the known fault, but they tested clothes (three-legged trousers, three-armed tops), not hands. Hence "this may be part of the reason" |
| How they compare with ours | The film credits their full version, not our run, with predicting networks |
| "Not far off" a collage | They call it a "locally consistent patch mosaic" |
| Fits less well when a network sees the whole picture | Section 6: r² of about 0.77 for one ready-made network with attention on CIFAR-10, against 0.48 for the formula without blinkers. They leave the full theory "for future investigation" |
| MIT: from the pictures, not the network | Lukoianov, Yuan, Solomon, Sitzmann, NeurIPS 2025, [arXiv:2509.09672](https://arxiv.org/abs/2509.09672) (one author is at the Toyota Research Institute), abstract: locality "emerges as a statistical property of the image dataset and is not due to the inductive bias of convolutional neural networks" |
| Why not copying: fairly clear. What instead: open | Marion and Wu, position paper, NeurIPS 2026, [arXiv:2605.06077](https://arxiv.org/abs/2605.06077), version 2 of 16 December 2026, pp. 2–3. For models "trained from scratch on non-duplicated data"; others "remain susceptible to localized memorization". It's a position, not a settled result |

**Also read, not in the film.** Kaiser and Kollmann, [arXiv:2603.13419](https://arxiv.org/abs/2603.13419), version 4 of 22 December 2026: larger ImageNet models fit their training pictures better and better with longer training, yet their samples stay at the level of a perfect generaliser. In a flat toy like ours, model error smooths the wind, but the toy doesn't reproduce everything that real models do. Their test can't see rare copies.

## Copies

Carlini et al. 2023, [arXiv:2301.13188](https://arxiv.org/abs/2301.13188), section 4.2.2, pp. 5–6: "we select the 350,000 most-duplicated examples from the training dataset and generate 500 candidate images for each of these prompts". 94 by their measure and 13 more by eye, "for a total of 109 images". (94 and 13 make 107, so the film says "more than a hundred".) Most had been repeated at least 100 times (figure 5), which is partly due to the search. The model is Stable Diffusion 1.4 (figure 3). Google's Imagen, section 4.3, p. 7: 23 of the 1,000 most repeated pictures, "significantly higher than the rate of memorization in Stable Diffusion".

"More and more of the lines lead to it" is our explanation, from the formula: a picture that's in the collection ten times has ten times the weight.

## Corrections to the curriculum entry

- "New pictures exist because the network learns it imperfectly" is right, but not every imperfection helps, and it isn't settled how the useful ones work together.
- "It searches its memory and makes a collage" is wrong about the search. For small networks, a patch mosaic is close to what the Stanford paper describes.
- The seeds don't swirl: they draw together and open out.
- The spiral of dots is a familiar demo. Welch Labs' guest film for 3Blue1Brown (25 July 2025, see the description) covers diffusion. Its page gives a title, a date and one line, and other listings start with "Intro, CLIP, Shared Embedding Space, Diffusion Models". We didn't watch or download it, so we can't rule out that single pictures resemble ours. Our order is different: no CLIP, a scarecrow with two dials instead of two pixels, and the copying puzzle as the goal.

## Assumed or not verified

- We ran no image generator. The lighthouse, the face from the two piles, the mosaic tiles, the funnels that appear late and the two growing rulers are drawn by us and tagged "illustration".
- We didn't find a study from 2026 that counts copies from newer models in the same way as Carlini et al.
- "Big models stop long before copying starts" is a guess, and the film says so.
- "Many of the programs that make pictures" is deliberately loose: others write pictures token by token (13.4).
- The curriculum's "a few minutes on a laptop" for training on the spiral wasn't tested.
