# 10.5 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the PDF. Our own sums are in [`experiments/notes.py`](experiments/notes.py), with the results in [`data/notes.json`](data/notes.json). **We trained and timed nothing.**

## Our model and the shelf
The pantry, the model and the book are those of 10.1: 80 GB, 16 GB of weights, 120,000 tokens, two bytes for each number, nothing kept free.

| Claim | Source or sum |
|---|---|
| 32 floors, 32 heads, 8 cards, keys and values of 128 numbers, river of 4,096 | `config.json` of Llama 3.1 8B, read from a public copy (the original needs a login). GQA with 8 key–value heads: Llama 3 report, [arXiv:2407.21783](https://arxiv.org/abs/2407.21783), section 3.2 |
| 256, 8,192 and 262,144 numbers; half a megabyte | 2 × 128; × 32 heads; × 32 floors. × 2 bytes = 524,288 bytes |

| Notes on one floor | Numbers | Book | Readers in 64 GB |
|---|---|---|---|
| A card for every head | 8,192 | 62.9 GB | 1 |
| Eight cards (as published) | 2,048 | 15.7 GB | 4 |
| One card | 256 | 2.0 GB | 32 |
| Only the river | 4,096 | 31.5 GB | 2 |
| Summary, 512 + 64 | 576 | 4.4 GB | 14 |

The last row is a size only. We know of no 8-billion-weight model of ours or Meta's with these summaries, and the script says that the quality isn't promised. (Meng et al. convert existing models of this kind; we don't use their scores.)

**Keeping the river loses nothing:** key and value are fixed linear functions of the normalised river at that floor, followed by the rotary turn, which depends only on the known place. True on paper, apart from rounding.

## Sharing
| Claim | Source |
|---|---|
| One card for all heads, 2019 | Shazeer, [arXiv:1911.02150](https://arxiv.org/abs/1911.02150), section 3, p. 5: "the different heads share a single set of keys and values" |
| Translations slightly worse (description) | Table 1, p. 8: BLEU (dev) 26.7 with 8 cards, 26.5 with one. On the test set with beam search 28.4 against 28.5, so a tie. Authors: "slightly worse than the baseline" |
| 47.2, 47.1, 46.6 | Ainslie et al., [arXiv:2305.13245](https://arxiv.org/abs/2305.13245), Table 1, p. 3: MHA-XXL, GQA-8-XXL, MQA-XXL. The average runs over all seven tests: five of summaries (ROUGE-1), one of translation (BLEU), one of questions (F1). We recomputed 47.2 from the row. The MQA row averages 46.76 by our sum, not 46.6; we show the printed figure. Inputs of at most 2,048 tokens (section 3.1) |
| 64 heads cut to eight cards | T5 v1.1 XXL `config.json`, `num_heads` 64. Only the decoder's attention was changed (section 3.1). Cards were averaged, then 5% more training |
| Their own caution | P. 5: ROUGE "is a flawed evaluation that does not tell the whole story" |
| 45, 41, 38 percent | DeepSeek-V2, [arXiv:2405.04434](https://arxiv.org/abs/2405.04434), appendix D.1 and Table 8, pp. 31–32: MMLU 45.2 (MHA), 41.2 (GQA, 8 groups), 37.9 (MQA). About 7B weights each, 1.33 trillion tokens, number of layers adjusted. The other three exams fall in the same order |
| Meta: eight cards as good over eleven tests | Llama 2, [arXiv:2307.09288](https://arxiv.org/abs/2307.09288), appendix A.2.1, pp. 47–48, Table 18: 30B models, 150 billion tokens, MLP widened to compensate. Our averages of the row: 44.15 full, 44.28 with eight, 43.76 with one. On MMLU alone 28.0, 26.9, 26.5, close to guessing |

**Not verified:** how many heads DeepSeek's 7B test models had (not stated), and whether any of these results were repeated with other seeds (no spread is given). The description says so.

## The summary
| Claim | Source |
|---|---|
| 128 heads of 128 numbers, 60 layers, river 5,120, summary 512, place 64 | DeepSeek-V2, section 3.1.2, p. 12, and `config.json` |
| Almost thirty-three thousand; 57 times | 2 × 128 × 128 = 32,768 per floor; 32,768 / 576 = 56.9. Our division |
| How it works; the summary is all that's kept | Section 2.1.2, p. 7, equations 9–11 |
| Seven of eight better | Table 9, p. 32. Small pair: 37.9→39.0, 48.7→50.0, **51.6→50.9**, 52.3→53.4. Large pair: 46.6→50.7, 57.5→59.0, 57.9→59.2, 60.7→62.5. Notes 14% and 4% of the full ones, so 7 and 25 times smaller, not 57 |
| "They don't say why less should be more" | Appendix D.2 reports the result without an explanation. We found none elsewhere in the paper |
| "A much smaller summary" than eight cards | Table 1, p. 9: "equal to GQA with only 2.25 groups". The two tests used different models (dense 7B, MoE 16B and 250B), so each is compared only with its own full-card version |
| Moonshot's Kimi models (description) | Kimi K3 report, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653), section 2.1.2: MLA "subsequently adopted by Kimi K2 and Kimi K2.5", and kept in K3's global layers |

## The translated question
| Claim | Source or sum |
|---|---|
| No unpacking needed | DeepSeek-V2, p. 7: the tables "can be absorbed" into the query's and the output's, so "we even do not need to compute keys and values out for attention" |
| More than a hundred and twenty million unpackings | 32 × 32 × 120,000 = 122.9 million, our sum for our model |
| 11 and 11 | Checked in `notes.py`, also with random numbers at real size (512 and 128) |
| Four times as long | 512 against 128. With the clocks 576 against 192. The same holds for blending what comes back |
| More to multiply, but it pays | Reasoning with the numbers of 10.1 (the chef waits). DeepSeek reports 5.76 times the throughput of its older model (section 3.2.3), but many other things changed as well, so we don't use it |
| The chef has more to do, and less comes through the door | Our sums for one reader with a book and one new word, with the chip of 10.1 at its best (989 trillion sums and 3.35 TB a second). Eight cards: 16 + 15.7 = 31.7 GB through the door, chef busy 0.8% of the trip. Summaries: 16 + 4.4 = 20.4 GB, chef busy 5%. On screen: "32 GB → 20 GB". Results in `data/notes.json`, `columns` |
| Why the place is kept apart (description) | Section 2.1.3, p. 8 |

## Later
| Claim | Source |
|---|---|
| DeepSeek went back to one card, 512 numbers | DeepSeek-V4, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348), section 2.3.1, p. 11 ("Shared Key-Value MQA", each entry "serves as both attention key and value"), sizes on pp. 24–25, `config.json`: `num_key_value_heads` 1, `head_dim` 512 |
| The four steps, 8,192, 2,048, 576 and 512 | Numbers kept for one word on one floor. The first three are our small model (the table above), the last is DeepSeek-V4's single card. To scale |
| 4 and 128 words in one note, newest 128 kept singly (description) | Same pages; layers from `compress_ratios` in `config.json` |
| "One more step down the same road" | **Our reading**, spoken as such. The report doesn't argue it and has no separate test of the single card. Support: Meng et al., [arXiv:2502.07864](https://arxiv.org/abs/2502.07864), appendix A, pp. 15–17, order sharing < summaries < one wide card for the same size of notes. That concerns what each could express, not measured quality |
| A summary can copy shared cards (description) | Same appendix, A.2.1, leaving the clocks aside |

## Illustrations
The scores in the corridor, the plane with four keys and the arrows on it, the bars of single heads, the labels crowding onto a card, the dim stripes in the river, the unpacking queue. All sizes of blocks and strips are to scale. [`data/door.json`](data/door.json) is a copy of the file of 10.1, needed by the pictures we borrow from it.

## Corrections to the curriculum entry
- 344 GB and 43 GB are right for 80 layers, 64 heads of 128 numbers, 131,072 tokens and two-byte numbers (343.6 and 42.9): Llama 3.1 70B. Moved to the description, because the video stays with the model of 10.1.
- "The chat simply dies": replaced by "how many readers fit", which follows from 10.1.
- "Why sharing hurts so little": true for summaries and translation. DeepSeek found four and seven points lost on one exam, Meta next to nothing on average. Both are shown, without a claim about why they differ.
- "Expand it when needed": in use, nothing is expanded. The question is translated.
- "It's about moving less memory": right, and with summaries the arithmetic even grows.
- "Single-set designs are back": right for DeepSeek-V4, but its single card is four times as wide and is key and value at once.
