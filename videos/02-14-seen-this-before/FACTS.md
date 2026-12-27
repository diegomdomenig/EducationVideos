# Facts for 2.14

Papers were read on 2026-12-26: Elhage et al. 2021 and Olsson et al. 2022 as web pages (no page numbers, so sections are given), Yin & Steinhardt 2025 as the arXiv PDF, version 1, by page. Blocks and heads are counted from one here and in the script; papers usually count from nought, so our "block 5, head 12" is their 4.11.

## Our own measurements, GPT-2 small

Nothing was trained. The model is `research/toys/gpt2_numpy.py`. The "new document" token stands in front of every text.

`experiments/repeat.py` → `data/repeat.json`. Ten lists of 50 tokens, drawn evenly from the vocabulary, each read twice.

| Claim | Value |
|---|---|
| First reading, tokens 2 to 50 | 18.81 bits per token (13.04 nats). The ten lists lie between 18.0 and 19.6 |
| Second reading, tokens 2 to 50 | 0.31 bits (0.22 nats). The lists lie between 0.17 and 0.54 |
| The surprise fades within "a handful of tokens" | Second reading, averages for its first places: 17.0, 5.6, 1.9, 1.1, 1.1, 0.5 |
| The best any guesser can do | log2 of 50,257 = 15.6 bits, as in 2.3 |
| Finders: share on the word after the earlier copy | Block 6 head 6: 94%. Block 7 head 10: 93%. Block 6 head 2 and block 8 head 11: 92%. Block 8 head 3: 85%. Eight more lie between 36 and 53% |
| Heads with more than 35% on the word before (eight) | Block 5 head 12: 99%. Block 7 head 9: 68%. Block 4 head 8: 53%. Block 3 head 3: 49%. Block 6 head 7: 46%. Block 4 heads 3, 9, 4: 41, 38, 38% |
| Those eight switched off | Second reading 0.31 → 6.8 bits (first reading 18.8 → 18.6). Finders fall to between 21 and 24% |
| The thirteen finders switched off (more than 35% on the word after the earlier copy) | Second reading 0.31 → 13.1 bits, first reading 18.2 |
| Thirteen other heads that do neither job, picked at random once | 0.55 bits |
| Block 5 head 12 switched off alone | 0.62 bits. Finders fall to between 56 and 83% |

"Switched off" means that the head's output is replaced by its average over all places of the ten lists.

`experiments/words.py` → `data/words.json`.

- **The twelve words:** drawn by seed 14 from a list of thirty drawable things that we wrote ourselves, so "drawn at random" holds for the draw and not for the list. Each is one token.
- **After the second "castle":** "feather" 90%. Block 6 head 6 puts 96% on "feather". Block 1 head 2 puts 47% on the first "castle" and 53% on itself.
- **Block 5 head 12 on this list:** 98% on the word before on average, never less than 89%.
- **Block 6 head 6:** 90% on the right place on average over "pencil" to "fish" in the second reading. In the first reading, 74 to 99% on the start mark.
- **Erasing the notes (block 6 head 6, ten lists of 50 tokens).** We replace what the six note writers below block 6 wrote into the river by its average, only on the way into this head's keys or only on the way into its queries.

| | On the right place | On the start mark |
|---|---|---|
| As it is | 94.2% | 2% |
| Block 5 head 12 out of the keys | 45.3% | 37% |
| All six out of the keys | 3.9% | 74% |
| All six out of the queries | 88.3% | 6% |

- **The same test on the twelve words** (average of the eleven rungs): as it is 90%, out of the keys 2%, out of the queries 63%. It isn't in the video, whose picture and numbers are both from the lists of fifty.
- **The list on screen** in sections 1 and 5 is one of the ten, the one whose surprise lies closest to the average (`experiments/show.py` → `data/show.json`, `data/show.npz`).
- **The name:** "Quennelthorpe" is invented and has six pieces: Qu, enn, el, th, or, pe. Chances the first time: 0.08%, 0.06%, 0.5%, 0.00%, 8%, 85%. The second time: 73%, then 98.8, 98.9, 99.7, 99.9, 99.8%. The text is in the script.

`experiments/toy.py`: hand-set, "illustration". Two hops, score 6 for a match and 0 otherwise, 20 words visible: e^6 / (e^6 + 19) = 95.5%. With words as keys, the asker matches itself as well as the first "castle" (49% each); the picture shows this as a faint loop.

## Papers

| Claim | Source |
|---|---|
| Small transformers "with two layers or less which have only attention blocks"; induction heads "only develop in models with at least two attention layers" | Elhage et al. 2021, opening summary |
| An earlier head attends to the previous token, and the later head's keys read what it wrote: "The central trick to induction heads is that the key is computed from tokens shifted one token back" | Elhage et al. 2021, "How Induction Heads Work" |
| They rest on the first token if nothing matches | Elhage et al. 2021, "Function of Induction Heads" |
| It works on random repeated tokens | Elhage et al. 2021, same section |
| Where a head looks and what it moves are separate questions (their QK and OV circuits) | Olsson et al. 2022, "Summary of Reverse Engineering Induction Heads" |
| Named "by analogy to inductive reasoning" | Olsson et al. 2022, "Induction Heads" |
| 34 models, up to 13 billion parameters, trained by the authors' company | Olsson et al. 2022, introduction and "Model Analysis Table" |
| The thirty-four towers in section 6 have the paper's layer counts, sorted by size: 1 to 6 layers four times (with and without MLPs, on two datasets), 4, 6, 10, 16, 24 and 40 (full-scale), and 1, 1, 2, 2 (smeared keys and their controls) | Olsson et al. 2022, column heads of the "Model Analysis Table" |
| The translation head sits "in layer 7 of our 40-layer model"; the tower in section 7 lights the seventh | Olsson et al. 2022, Argument 4 |
| The bump, the heads and the better use of context come together, at about 2.5 to 5 billion tokens; never with one layer | Olsson et al. 2022, Argument 1 |
| The help from a long text goes from under 0.15 to about 0.4 nats in the window, so it more than doubles |  Olsson et al. 2022, Argument 1 |
| Their measure: loss at token 500 minus loss at token 50 | Olsson et al. 2022, "In-context Learning" |
| Keys blended with the neighbour's key ("smeared keys"): context learning then forms with one layer too | Olsson et al. 2022, Argument 2 |
| (Not in the video) The third "Mrs" gets harder, the repeated surname easier. The passage is the first paragraph of a well-known novel, and we don't quote it | Olsson et al. 2022, Argument 1. One passage, which they call anecdotal |
| A head that copies random tokens also follows a translation, and looks at the word that comes next in the other language (English, French, German) | Olsson et al. 2022, Argument 4, "Behavior 2". Single examples |
| "induction heads might constitute the mechanism for the majority of all in-context learning" (paraphrased) | Olsson et al. 2022, arXiv abstract. Their web page says "the actual majority" |
| "a circumstantial case"; For the majority claim: "Strong, Causal" for small attention-only models, "Medium, Causal" for small ones with MLPs, "Medium, Correlational" for large ones | Olsson et al. 2022, introduction and "Summary of Evidence" |
| A second way to build the pair, by passing on places, seen in GPT-2 (description only) | Olsson et al. 2022, same summary section; Elhage et al. 2021, "Pointer Arithmetic with Positional Embeddings" |
| 12 models of 70 million to 7 billion parameters; induction heads alone have "minimal impact" on tasks from few examples; other heads ("function vector heads") matter most | Yin & Steinhardt 2025, p. 1, 2 and 6 |
| The twelve towers in section 7 have the paper's layer counts, sorted: 6, 12, 12, 16, 24, 24, 24, 32, 32, 32, 36, 48 (seven Pythia, four GPT-2, one Llama 2) | Yin & Steinhardt 2025, p. 4, table 2 |
| By the 2022 measure, induction heads matter more than the others in models above 345 million parameters, less clearly so as models grow | Yin & Steinhardt 2025, p. 6 |
| Many of the other heads began as induction heads | Yin & Steinhardt 2025, p. 1 and section 5 |
| Block 5 head 12 is called a "Previous Token Head" | Wang et al. 2022, Figure 2, checked for 2.4 |
| Eight million web pages | GPT-2 paper, checked for 2.9 |

## What was shown, argued, and is still open

- **Shown:** the two steps read out of the weights of small attention-only models; heads, bump and better use of context appearing together; one layer managing it with smeared keys; less context learning in small models with the heads removed.
- **Argued:** that such heads are behind most in-context learning in large models. The authors call their evidence indirect.
- **Open:** how much they contribute in large models, and whether they are a step towards the other kind of head. Yin & Steinhardt call that last idea speculation, and the script says that they "suspect" it.

## Simulated or sketched

- The two hops in section 3, and the 95%.
- The curves in section 6 are sketches after Olsson et al., Argument 1. Their shapes, not their values, are the paper's.
- The towers for the thirty-four and the twelve models: only their layer counts are real (see above). The storeys' size and look, and where the lights sit in the large tower of "small and large", are drawn freely.
- The translation picture, the page, the worked examples, the six lights on the training line, and the bars after Yin & Steinhardt show no measured numbers.

## Not checked, or assumed

- That block 5 head 12 uses the table of places. The script says only that a head can.
- That the early surprise is above 15.6 bits because the model expects ordinary text. This follows from the loss, but we didn't look into which guesses cost it.
- That GPT-2 had a bump of its own in training. Nobody published its training run, and the script doesn't claim it.

## Corrections to the curriculum entry

- The losses of 13 and 0.2 are in nats. In the bricks of this series they're 18.8 and 0.3 bits.
- "Two heads" is the plan, and GPT-2 does it with teams. Without block 5 head 12 alone, the trick still mostly works.
- "Later work points to other heads too" depends on the measure: for tasks from a few examples the other heads matter most, while for the gain from a long text induction heads still count.
