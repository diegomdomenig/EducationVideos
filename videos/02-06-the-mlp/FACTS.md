# Facts for 2.6

Papers were downloaded and read on 2026-12-26. Page numbers are those of the arXiv PDFs.

## GPT-2 small, our own runs

`experiments/one_neuron.py` (results in `data/one_neuron.json`) and `experiments/reading.py` (`data/reading.json`). Nothing was trained. Blocks and neurons are counted from 1; code and papers count from 0, so our neuron, block 12, number 1,680, is "L11 / 1679" there.

| Claim | Number |
|---|---|
| With the MLPs, always the top word | "The capital of France is the capital of the French Republic, and the capital" |
| All 12 MLPs skipped, attention untouched | "wrong" ten times. First step: wrong 7.7%, product 7.1%, contempt 6.2%. Second step: wrong 80% |
| The page | 269 tokens of *The Moonstone*, read on its own, from "In a minute more, Miss Rachel came downstairs" to "hiding-place" |
| Where the lamp lights | smooth 6.56, straight 5.02, lithe 1.84 and 4.84 (two tokens), and 1.32, supple −0.14 and 6.03 (two tokens), movement 3.06, made 0.55, colour 0.95, so 2.58, vehemently 1.80. Everything else is below 0.5 |
| "soft", "smart", "beautiful", "pretty", "like" (twice) | −0.05 to −0.17, so dark |
| Chance of "as" after "smooth" | 78.8%; 6.5% with this neuron set to zero |
| Sum below zero on the page | 93% of the tokens, middle value −1.30 |
| Neurons of block 12 above zero, per token | 17.2% on average, about 530 of 3,072 ("about one in six") |
| "She waited as patiently" | sum 5.50. as 87.9% with, 16.4% without (then "for" leads with 41.0%) |
| "She waited very patiently" | sum −0.49, −0.15 after the rounded bend. as 3.7% with, 4.0% without; "for" 31% |
| What the neuron pours, against all words | " as", "as", " As", "As", " AS", "AS", then asher, asus, asi. The scale leaves out the size of the river, so only the order is used |
| Forty other passages, 20,480 tokens | above 3 at 53 tokens: "as" within the 8 tokens before 32 times, "so" 11, "such" 5, none of these 5. The next word is "as" 28 times |
| Relatives | six neurons in the model go above 2 after "It was as patiently / heavy / old / strong" and stay below 0.5 with "very": ours and one each in blocks 4, 5, 9, 10 and 11 |

"Taking out a neuron" always means setting its value to zero at every position.

**For the pictures**, from `experiments/pictures.py` (`data/pictures.json`, `data/lamps.npz`):

| Claim | Number |
|---|---|
| Halfway to Paris: "well over a thousand" | 1,756 of the 18,440 neurons that push "Paris" up supply half of the upward push; 36,864 neurons in all. The strongest supplies 0.93%, the first two 1.7% |
| Total over the 768 pairs | 5.50 and −0.49 with the constant 0.064. No single step is larger than 0.15 |
| The ship, block 9 | before its MLP: sea 22.9%, hill 18.8%, lake 18.5%, ocean 13.4%; after: ocean 58.6%, sea 21.4%, lake 6.2%, hill 2.3% |
| After "looked as smooth" on the page | as 78.8%, and 17.1%; without the neuron and 76.6%, as 6.5% |
| Lamps awake per word | middle 17.5%, average 17.2%, from 8.9% to 26.7% |
| Paris without the strongest neuron | Paris 32.5%, the 21.9%, France 6.1% |

**The Louvre.** "The Louvre is a museum in": Paris 41.8%, the 15.7%, France 6.2%.

- Ranked by the direct push on " Paris" at the last token (value × what it pours × the last normalisation × the word's row), block 10, neuron 2,650 comes first. Later blocks may react to it too, and the ranking doesn't count that.
- Without it: Paris 32.5%. Each of the 20 strongest switched off alone: Paris between 22.7% and 45.3%, always first.
- Not in the video: the ten strongest off together: Paris 1.7%. The same ten off for "The British Museum is a museum in": London 29.4% → 0.9%.
- Its brightest places in the forty passages: "by the tidal train, for | Dover" 4.0, "on a visit to a friend in | the" 3.9, "He was to cross to | Ost(end)" 3.2, "would oblige him to return to | town" 3.2. After the Louvre 1.9, after the British Museum 2.3.
- What it pours: Switzerland, Buenos, Chicago, London, Pittsburgh, Zurich … Paris isn't in the top ten.
- GPT-2 small doesn't know the city for the Prado (the 13%, San 4%), and gives Amsterdam only 9% for the Rijksmuseum. Not in the video, mentioned in the description.

**How the neuron was chosen.** We looked for neurons in blocks 6 to 12 whose brightest places in 14,336 tokens are followed by words they push up. This was one of the clearest. The script says it was picked, and the description says it's unusually clear.

## GPT-3's numbers, our count

Width 12,288, 96 blocks, inner width four times the width: Brown et al., [arXiv:2005.14165](https://arxiv.org/abs/2005.14165), p. 8, Table 2.1 and the text below it. 50,257 tokens as in GPT-2; 2,048 places, same page.

- One square: 12,288² = 150,994,944.
- MLPs: 96 × (8 squares + constants) = 115,970,015,232, "a hundred and sixteen billion".
- Attention: 96 × (4 squares + constants) = 57,986,777,088.
- Embeddings, places, normalisation: 647,467,008.
- Total 174,604,259,328, against the published "175.0B". MLP share 66.4%, attention 33.2%.
- "Two thirds" doesn't depend on the width as long as the MLP expands four times and the heads together are as wide as the river.

## Papers

| Claim | Source |
|---|---|
| The feed-forward network in every layer, "applied to each position separately and identically", 512 → 2,048 | Vaswani et al. 2017, p. 5, section 3.3 |
| Noam Shazeer is an author of that paper | same, p. 1 |
| "Feed-forward layers constitute two-thirds of a transformer model's parameters" | Geva et al., [arXiv:2012.14913](https://arxiv.org/abs/2012.14913), p. 1. The arXiv version is dated September 2021, first posted December 2020 |
| 16-layer language model, 10 neurons sampled per layer, 160 in all; graduate students annotated the 25 texts that fire each one most | same, p. 3 |
| "Experts were able to identify at least one pattern for every key, with an average of 3.6 identified patterns per key" | same, p. 3–4 |
| Not in the video: "the layer's final prediction is different than every one of the memories' predictions in at least ∼68% of the examples" | same, p. 6 |
| Gated units: two projections multiplied; the middle made narrower by two thirds to keep the number of parameters | Shazeer 2020, [arXiv:2002.05202](https://arxiv.org/abs/2002.05202), p. 1–2 |
| Slightly better: the measure on held-out text goes from 1.677 (ReLU) to 1.633 (GEGLU) and 1.636 (SwiGLU), lower is better; "While the results are noisy, the new GLU-variants perform best on most of the tasks" | same, p. 2, Table 1, and p. 3 |
| "We offer no explanation as to why these architectures seem to work; we attribute their success, as all else, to divine benevolence." | same, p. 3, word for word |
| Llama uses SwiGLU with a middle of ⅔ · 4d | Touvron et al. 2023, [arXiv:2302.13971](https://arxiv.org/abs/2302.13971), p. 3 |
| "Knowledge neurons" in BERT: 4.13 per fact on average (with thresholds tuned to give 2 to 5), and silencing them lowers the right answer's probability by 29.03% on average (description only) | Dai et al. 2022, [arXiv:2104.08696](https://arxiv.org/abs/2104.08696), p. 4–5 |
| The page of text | Wilkie Collins, *The Moonstone*, 1868, [Project Gutenberg eBook 155](https://www.gutenberg.org/ebooks/155), public domain |

## Illustrations

- The beams that bring "as" and "very" to "patiently", the arcs in the machine, the strips of cells in sections 4 and 5, the two tables, the lamps with facts, the four patterns, the threads between facts and neurons, and the swelling river at the end. All are tagged or plainly drawings.

## Our reasoning, not a source

- The rivers over "patiently" can only differ through attention: same token, same place, one earlier word changed. The argument is 2.2's.
- "Two tables in a row can be replaced by one" is ordinary matrix multiplication.
- "Attention only scales and adds once it has decided where to look" is true for fixed attention weights and leaves out normalisation, as the description says. Attention isn't powerless: stacked heads can copy and match (2.14).

## Corrections to the curriculum entry

- "Attention isn't enough: a head only takes weighted averages" holds once the weights are fixed. The weights themselves depend on the words, and the script says so.
- "Two-thirds of 175 billion" is right: 66.4%.
- "Gated versions … are now standard": the script says "many newer models, including the Llama family", which is what we checked.

## Not checked


- What the "as" neuron does in text other than this novel, a few research papers and our own notes.
- Whether the five relatives feed our neuron or work beside it.
