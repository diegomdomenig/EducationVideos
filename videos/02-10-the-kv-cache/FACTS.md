# 2.10 · Facts

Checked at the source on 2026-12-26 unless marked. Page numbers are those of the PDF. Every sum is in [`experiments/cache.py`](experiments/cache.py), with the results in [`data/cache.json`](data/cache.json).

## Papers
| Claim | Source |
|---|---|
| The cache holds the keys and values of every block, and is called the KV cache | Pope et al. 2022, [arXiv:2211.05102](https://arxiv.org/abs/2211.05102), p. 1: "The attention key and value tensors of each layer, which we refer to as the KV cache, must also be stored in memory for the duration of decoding." |
| The notes belong to one text, the weights are shared | Same, p. 3: "(unlike the weights) the KV cache is unique for each sequence in the batch" |
| The notes are read for every new word (picture and description) | Same, p. 3: the chip must load the cache "from off-chip memory once for every token generated" |
| The bill gets large in practice (background, not in the script) | Same, p. 3: "for batch size 512 and context length 2048, the KV cache totals 3TB, which is 3 times the size of the model's parameters" (a model of over 500 billion parameters) |
| The looking back still adds up like a staircase | Same, p. 1: "inference cost from the attention mechanism scales quadratically with input sequence length" |
| GPT-2 small: 12 blocks, width 768, window 1,024, vocabulary 50,257 | Radford et al. 2019, p. 4, Table 2 and text |
| GPT-2 small: 12 heads of 64 numbers | Not in the paper. From the released model, as in 2.2 and 2.4 |
| GPT-3: 96 blocks, width 12,288, 96 heads of 128 | Brown et al. 2020, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165), p. 8, Table 2.1 |
| GPT-3 reads 2,048 tokens | Same, p. 8: "All models use a context window of n_ctx = 2048 tokens." |
| GPT-3 follows "nearly the same plan" | Same, p. 8: "We use the same model and architecture as GPT-2", except for "alternating dense and locally banded sparse attention patterns". So some blocks look back less far; we assume that every block keeps notes on every token |
| "Full" at 11.8%, and the full stop that follows it | `videos/02-01-the-whole-machine/data/bars.json` and 2.1, section 7. "Full" was the ball's choice there |

## Worked out
- **Climbs, reading it all again:** 1 + 2 + … + 1,000 = 1,000 × 1,001 / 2 = 500,500. New: 1,000. Repeated: 499,500 (99.8%), or 499.5 for each new one. The page starts with one start mark, so word k needs a trip with k tokens.
- **Opening counter:** 13, then 13 + 14 = 27, then 27 + 15 = 42.
- **The race:** 1 + … + 44 = 990 climbs, and the 45th word would need 45 more, so 44 words after 1,000. On lines of 40 that's one line and four cells. After six climbs: three words against six.
- **Notes per token:** 2 × blocks × heads × head size. GPT-2 small: 2 × 12 × 12 × 64 = 18,432 numbers. GPT-3: 2 × 96 × 96 × 128 = 2,359,296.
- **Bytes:** at two bytes per number (our assumption), GPT-3 needs 4.72 MB per token and 9.66 GB for 2,048 tokens.
- **Four copies of *The Moonstone*:** Project Gutenberg's plain-text file of [eBook 155](https://www.gutenberg.org/ebooks/155) is 1,135,528 bytes, so 4.72 MB is 4.16 copies.
- **One climb, multiplications:** 12 d² per block (4 d² in attention's tables, 8 d² in the MLP) plus d × vocabulary for the scores. GPT-2 small: 84,934,656 + 38,597,376 = 123,532,032. Biases and normalisation are left out.
- **One look:** 2 d per block, one multiplication for each stored number (the key in the dot product, the value in the weighted sum). GPT-2 small: 18,432, so a climb is 6,702 looks.
- **At the thousandth word:** 1,000 × 18,432 / 123,532,032 = 14.9%.
- **Word 6,700:** 123,532,032 / 18,432 = 6,702, so that's where the looking back would cost as much as the rest of the climb. GPT-2 stops at 1,024, and the chart says so.
- **A "look"** covers all heads and blocks, and a word looks at itself too, so the thousandth has a thousand keys.
- **Thirty-six conversations:** 175 billion weights at two bytes make 350 GB, and 350 / 9.66 = 36.2 full pages of notes. GPT-3's 175.0B: Brown et al., p. 8, Table 2.1.
- **Old notes don't change:** follows from the mask, block by block. Checked in a random network with three blocks: with the mask, the notes on 13 tokens change by less than 2 × 10⁻¹⁵ when a 14th arrives, and the cached river equals the recomputed one to within 3 × 10⁻¹⁵, which is rounding. Without the mask, block 1's notes stay the same and those of blocks 2 and 3 change by up to 0.27 and 0.50.

## Illustrations. Label them on screen
- The race: the counts are real, the words are blank cells. A climb takes the same time on both sides, which ignores the looks.
- The orange, teal and violet arrows in sections 3, 4 and 8, the "same numbers" columns in section 5, and the strengths of all beams.

- In section 2, the bars and sums are drawn from the counts. In section 7, one wall cell stands for one number until GPT-3's wall, which is texture.

## Not checked
- That "with a cache, every token costs the same" is a common saying. It's the curriculum's "wrong idea", so the script says "you'll often hear".
- Who first used such a cache. The script names nobody.
- 2.9 wasn't written yet when this script was.
- The trophy sentence: sourced in 2.3's `FACTS.md`.

## For the voice
"Cache" is spoken like "cash". "KV" is two letters.

## Changes to the curriculum entry
- **"One query against everything already saved":** true for each head in each block, so 144 queries per word in GPT-2 small. The script says that the new word asks on every floor.
- **"The cache is exact":** true on paper. In a computer, a different order of sums can change the last digits (1.4). It's in the description.
- **"The work keeps growing slowly":** made exact: about 15% extra at the thousandth word in GPT-2 small, and as much as the rest of the climb near word 6,700.
