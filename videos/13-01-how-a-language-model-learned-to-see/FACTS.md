# 13.1 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the arXiv PDFs. **No language model or image model was run.**

## Our own illustration

The gallery, the paintings, their labels, the two lines, the puzzles, the bars of the training scene and all marks on them are invented and tagged "illustration". The numbers come from [`experiments/labels.py`](experiments/labels.py) and are stored in [`data/labels.json`](data/labels.json).

| In the film | From `labels.py` |
|---|---|
| What the toy is | Each painting and label is a list of two things out of 13, scrambled by a fixed random table. Two tables of 13 × 16 numbers turn them into arrows of equal length. 600 small steps on the two-way race. There are no pictures in it |
| The wall lights up | 64 chances at steps 0 to 25, then 30 to 600, each the mean of its row's and its column's race. Mean on the diagonal: 0.18 at the start, 0.60 after 10 steps, 0.83 after 25, 0.95 after 100, 0.99 at the end. Panes are drawn at the square root of the chance, with a flicker at the start |
| The dog and the fox in the snow go out last | The brightest pane off the diagonal belongs to this pair at every stored step from 5 to 600. After 25 steps 0.21, against 0.04 for the dog and the cat on the chair |
| The dog turns up with and without the snow, and some wrong labels are nearly right | 100 random starts, 300 steps each: is "dog" the word nearest to the dog alone? All eight paintings 100, without the fox 91, without cat and fox 59, dog only on the chair 75, only in the snow 87, only on the chair and no cat 40 |

The sums: 224 / 16 = 14, 14 × 14 = 196 tiles, 16 × 16 × 3 = 768 numbers. That a tile is as long as a row in GPT-2 small's word table (768, see 2.9) is a coincidence of ViT-B/16 and GPT-2 small, and is said to be one.

## Dosovitskiy et al., 2020: [arXiv:2010.11929](https://arxiv.org/abs/2010.11929) (ICLR 2021)

| Claim | Source |
|---|---|
| Tiles through one learned table, places added, standard transformer | Figure 1 and section 3.1 |
| 16 × 16 tiles, 224 dots wide | "ViT-L/16 means the 'Large' variant with 16×16 input patch size" (section 4.1); training resolution 224 (appendix) |
| Team at Google | Google Research, Brain Team (p. 1) |
| Keeps up with networks designed for images | Pre-trained on ImageNet-21k (14M images) or JFT-300M (303M), "ViT approaches or beats state of the art on multiple image recognition benchmarks" (section 1). With less data, it did worse: transformers "do not generalize well when trained on insufficient amounts of data" |

## Radford et al., 2021, CLIP: [arXiv:2103.00020](https://arxiv.org/abs/2103.00020)

| Claim | Source |
|---|---|
| 400 million images with their text, from the web | Abstract and section 2.2 |
| Every image against every text, right pairs together, others apart, both ways | Section 2.3: "maximize the cosine similarity of the image and text embeddings of the N real pairs in the batch while minimizing the cosine similarity of the embeddings of the N² − N incorrect pairings. We optimize a symmetric cross entropy loss" |
| The race scores one arrow for the whole picture | Section 2.3. That LLaVA uses the lists over the tiles is in its section 4.1 |
| 32,768 pairs at a time (description) | Section 2.5 |
| "Hardly anybody writes under a picture how often two lines cross" | Our judgement, and worded as one. Not from the paper |

That nearly right labels ("a fox in the snow" for the dog) force the difference is our explanation of how such a race works, shown in the toy. The paper doesn't put it like that.

## Liu et al., 2023, LLaVA: [arXiv:2304.08485](https://arxiv.org/abs/2304.08485)

| Claim | Source |
|---|---|
| One table between eye and language model | Section 4.1: "a simple linear layer to connect image features into the word embedding space", H = W · Z |
| The eye | CLIP's ViT-L/14, always frozen. Uses the lists over the tiles, from before the last layer (sections 4.1 and 5, Table 8) |
| First, only the table changes | Section 4.2, stage 1: "we keep both the visual encoder and LLM weights frozen", 595K image-text pairs, the target is the original caption |
| Later the language model practises too | Stage 2: table and language model are updated, 158K examples |
| Talk written by a GPT-4 that couldn't see (description) | Section 3: "language-only GPT-4", given captions and bounding boxes |

**The wrong idea.** "It writes a caption and reads that" is false for this design, because the lists of the tiles lie on the strip. Systems that do pass on captions exist. A model may also describe a picture in its notes, and captions are used in training. The description says so.

## Rahmanzadehgervi et al., 2024: [arXiv:2407.06581](https://arxiv.org/abs/2407.06581), version 6, 27 March 2025

| Claim | Source |
|---|---|
| Wrong more than four times in ten | Section 4.1, pp. 8–9: "all VLMs are 56.84% accurate" on counting 0, 1 or 2 crossings. GPT-4o 41.61, Gemini-1.5 Pro 66.94, Claude 3 Sonnet 43.41, Claude 3.5 Sonnet 75.36 (Table 2). Guessing gives 33.33 (appendix) |
| "Could have told you a good deal about the first one" | Section 1: "VLMs can accurately identify objects in a scene". We didn't test our painting |
| The judge | Section 6, p. 20: logistic regression on the averaged tile lists, frozen; 4,410 training images for the line task, 945 for the test |
| Before the translator, after it, and the whole model, on lines | Table 5, p. 22: LLaVA-OneVision 0.5B 99.47, 99.58, 33.14. Phi-3.5 100, 100, 37.78 |
| The language model can't turn it into an answer | The authors: the language models "have access to the necessary visual information to solve BlindTest tasks but fail to decode it into correct language outputs" (p. 20) |
| Too little practice with crossings | **Our guess**, said as one and tagged. When the authors fine-tuned another model on the similar two-circle task, it didn't learn it reliably (appendix F.7), so practice on one task alone isn't a proven cure |

A version in a Nature Portfolio journal (2026, [s44488-026-00020-0](https://www.nature.com/articles/s44488-026-00020-0)) exists. The site answered "503" each time, so it **wasn't read** and nothing from it is used.

## Does it confirm, limit or contradict?

| Source | What it adds |
|---|---|
| Fu et al. 2025, [2506.08008](https://arxiv.org/abs/2506.08008), abstract | Confirms: open models do "substantially worse than their visual encoders", and the bottleneck lies in the language model's part |
| Tong et al. 2024, [2401.06209](https://arxiv.org/abs/2401.06209), abstract | Limits: "CLIP-blind pairs", which "CLIP perceives as similar despite their clear visual differences", and a correlation with failures of the full models |
| Hong et al. 2026, [2605.15672](https://arxiv.org/abs/2605.15672), version 2, NeurIPS 2026, abstract | Limits: when following a line near others, the information "becomes weaker, with this degradation already emerging in the visual encoding stage" |
| Petrova et al. 2026, [2604.10999](https://arxiv.org/abs/2604.10999), abstract and section 3.2 | Crossings are still the main difficulty. Whole paths right: Gemini 3.1 Pro 0.823, GPT-5.4 0.782, Claude Opus 4.6 0.128 |

So "it isn't always the reader's fault" is supported, and how the two causes share the blame in large closed models isn't known.

## The state in late 2026

| Claim | Source |
|---|---|
| January 2026: best model half, adults nearly all | BabyVision, [2601.06521](https://arxiv.org/abs/2601.06521): Gemini 3 Pro Preview 49.7, adults 94.1 (16 people), 388 questions "independent of linguistic knowledge". First version January 2026; the copy read is dated 8 July |
| September 2026: one model within about five points; most others far behind | [xbench, 9 September 2026](https://xbench.substack.com/p/leaderboard-update-sept-2026): GPT-6 Astra 88.92, Gemini 3.7 Flash 73.45, Gemini 3.8 Flash 71.60, Doubao-Seed-2.1-pro 66.89, GPT-5.6 Sol 66.75, Qwen3.8-Max 63.40, Claude Fable 5.1 46.39, GLM-5.3-flash 36.60, DeepSeek-V4-Flash-Vision-Exp 30.15, Grok-4.6 25.26. The film shows one bar for each company, its best named model |
| Anthropic's best: just under half | Same, 46.39. Best **on that board in September**. No later figure was found for newer Claude models |

Limits: xbench is among the affiliations on the BabyVision paper, and its post says it was developed by HSG, an investment firm. The post doesn't say whether models could use tools. Other lists show higher numbers reported by makers (for example 81 to 90), which weren't checked at their sources. No result of a late-2026 model on the crossing task itself was found, so the film doesn't claim that crossings are solved.

**How today's models do it.** Gemma 4 ([2607.02770](https://arxiv.org/abs/2607.02770), sections 2.1 and 2.3): a vision transformer with tiles of 16 dots, except for the 12B model, which takes 48 × 48 × 3 tiles through a single table. Harwath et al., October 2026 ([2610.24239](https://arxiv.org/abs/2610.24239)): most multimodal models join a separate eye and a language model with a connector, and in two models without an eye, the early layers act as "implicit encoders". The makers of the largest closed models say little about theirs. Anthropic's guide says only that Claude reads images in tiles of 28 × 28 dots.

## Not read in full

- The apple with the "iPod" label (description): Goh et al. 2021. Known here from OpenAI's post and press reports as quoted in a search, not from the paper itself.
- Yuksekgonul et al. 2022, [2210.01936](https://arxiv.org/abs/2210.01936) (description): abstract only.

## Corrections to the curriculum entry

- "The transformer [...] never notices the difference" goes too far. The lists have the right shape, but something has to teach them what they have to do with words. Training an eye by contrast is the usual way, and not the only one: models without a separate eye learn it in their first layers.
- "Where they're still oddly blind" needs the turn from the paper's own later version: in the small models that were tested, the eye does pass the crossings on, and the language model fails to use them.
- "Still" needs a date. The gap on such puzzles shrank a lot during 2026.
