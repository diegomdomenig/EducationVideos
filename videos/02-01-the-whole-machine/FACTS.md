# 2.1 · Facts

Checked at the source on 2026-12-26 unless marked. Page numbers are those of the PDF.

## Real numbers from GPT-2 small
| Claim | Source |
|---|---|
| After "…until the cup was": *full* 11.84%, *empty* 8.47%, *filled* 4.38%, *completely* 3.90%, *clear* 3.29%. *full* is the tallest bar | `experiments/bars.py`, `data/bars.json`, "last". Agrees with entry 2.2 |
| The two cups at the top. 9th word: *and* 24.9%, "," 23.8%, "." 16.9%. 12th word: *was* 57.9%, *had* 12.6%. They share a table row but differ in place and in the words before them | `data/bars.json`, "others" |
| After "…the cup was full": "." 56.6%, *of* 15.4%, "," 12.7%, *and* 9.2% | `data/bars.json`, "after" |
| Thirteen tokens, one per word: 3347, 19036, 1660, 422, 262, 9294, 656, 262, 6508, 1566, 262, 6508, 373 | `data/bars.json`, "tokens"; same entries in the published `gpt2-vocab.json` |
| *cup* is words 9 and 12 and gets the same row (6508) both times | Same |
| 768 numbers per token, 12 blocks, 50,257 entries, at most 1,024 tokens | `gpt2-config.json`; Radford et al. 2019, Table 2 and section 2.3, p. 4 |
| Same table on the way in and out | `gpt2_numpy.py`, last line of `gpt2()`: the scores use `wte.weight`, as does the input |
| Place row added to word row; attention, then MLP; each result added to the stream; normalisation before each and once after the last block | `gpt2()`; Radford et al. 2019, p. 4 (normalisation "moved to the input of each sub-block") |
| MLP has weights, a bend, weights, and is the same for all words | `gpt2()`; Vaswani et al. 2017, p. 3 ("position-wise fully connected feed-forward network") |

## Papers
| Claim | Source |
|---|---|
| The 2017 design, called the transformer | Vaswani et al., [arXiv:1706.03762](https://arxiv.org/abs/1706.03762), p. 1: six of eight authors list Google Brain or Google Research, one the University of Toronto, one a private address; abstract: "two machine translation tasks" |
| Threw out the suitcase, kept the looking back | p. 1: "based solely on attention mechanisms, dispensing with recurrence and convolutions entirely" |
| With a suitcase every word waits, which wastes parallel hardware | p. 2: "This inherently sequential nature precludes parallelization within training examples". The second half is our wording |
| How can it tell the order? A question in the script, not a claim that it can't: one unmasked layer has no order without an extra step, but stacked layers that only look left can work some of it out (2.8) | p. 6, section 3.5: "Since our model contains no recurrence and no convolution […] we must inject some information about the relative or absolute position" |
| Each river looks left and at itself only | p. 5, on masking in the decoder; the mask in `gpt2()` |
| Largest GPT-3: 96 blocks, 12,288 numbers per river | Brown et al. 2020, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165), Table 2.1, p. 8 |
| "A year later" | Radford et al. 2019; Brown et al. 2020 |
| Most of today's models still follow this plan, with rebuilt boxes | `research/architecture.md`, "Still universal" and the table above it (2025–2026 reports). Not opened again here |

## Follows from the design
- Block 2 looks back at rivers that have already gathered in block 1, because blocks run one after another.
- Longer text means more work per block and the same number of blocks. In plain GPT-2 every block handles all words in parallel; real hardware limits how many at once.
- Attention is the only place where words exchange anything: every other operation in `gpt2()` treats each row alone.
- The last river depends on the others through attention, so throwing away their guesses doesn't make their work useless. (What block 12 adds to the other twelve rivers does go unused when writing.)
- Guesses at every position are used in training: `losses()` in the toy; explained in 2.3.

## Illustrations. Label them on screen
- 0.4, −1.1, 0.7 plus 0.2, 0.9, −0.1 gives 0.6, −0.2, 0.6.
- All beams in the gallery, in every block.
- Lit cells in the columns, unless drawn from the real weights.
- The ball landing on "full" is our choice ("let's say"), not a recorded draw.

## Our reading
- That a river "can carry a good deal about this particular cup" is the general idea of vectors that depend on context. We measured nothing for this sentence, and section 5 says nobody assigned the blocks their jobs.

## Not checked
- Transformer Explainer and Bycroft's visualisation: links taken from the curriculum, not opened.
- "A research field of its own": general knowledge; Part 8 of the curriculum covers it.
