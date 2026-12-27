# 2.9 · Facts

Checked at the source on 2026-12-26 unless marked. Page numbers are those of the PDF.

## The count
With d the river's width, V the vocabulary, P the places and L the blocks: **total = d × (V + P + L × (12d + 13) + 2)**. GPT-2 small: d = 768, V = 50,257, P = 1,024, L = 12.

| Line on the bill | Sum | Numbers |
|---|---|---|
| Word table | 50,257 × 768 | 38,597,376 |
| Place table | 1,024 × 768 | 786,432 |
| Queries, keys, values, one block | 3 × 768² + 3 × 768 | 1,771,776 |
| Output table of attention, one block | 768² + 768 | 590,592 |
| Expand, one block | 768 × 3,072 + 3,072 | 2,362,368 |
| Compress, one block | 3,072 × 768 + 768 | 2,360,064 |
| Two normalisers, one block | 2 × 2 × 768 | 3,072 |
| **One block** | 12 × 589,824 + 13 × 768 | **7,087,872** |
| Twelve blocks | | 85,054,464 |
| Running total after block 12 | | 124,438,272 |
| Last normaliser | 2 × 768 | 1,536 |
| **Total** | 768 × 162,031 | **124,439,808** |

- Worked out in `experiments/count.py`, which stops if the total differs. Thirteen lists per block: 3 + 1 constants in attention, 4 + 1 in the MLP, 2 × 2 in the normalisers.
- **Checked against the released weights.** We read the names and sizes of all arrays at the start of the four files published on Hugging Face (`openai-community/gpt2`, `-medium`, `-large`, `-xl`) and added them up: 124,439,808; 354,823,168; 774,030,080; 1,557,611,200. The stored copies of the mask (`attn.bias`) are left out, because they aren't learned. We didn't open OpenAI's own TensorFlow files.
- The scoring table is the word table: `gpt2_numpy.py`, last line of `gpt2()`; nanoGPT's `model.py`, line 138. The small file has no separate one.
- Budget: words 31.0%, places 0.6%, attention 22.8%, MLPs 45.5%, normalisers 0.03% (0.04M).
- The mask, the division, the bend and the softmax have nothing to learn: `gpt2()`.

## The misprint on page four
| Claim | Source |
|---|---|
| The paper gives 117M, 345M, 762M and 1542M | Radford et al. 2019, Table 2, p. 4 |
| "The vocabulary is expanded to 50,257." | Same page, section 2.3 |
| "Note that our original parameter counts were wrong due to an error (in our previous blog posts and paper)." | README of [github.com/openai/gpt-2](https://github.com/openai/gpt-2). It names no cause. On screen we quote "our original parameter counts were wrong due to an error" |
| The first GPT: 12 layers, width 768, about 40,000 tokens (40,478 exactly) | Radford et al. 2018, p. 5: "12-layer decoder-only transformer", "768 dimensional states", "40,000 merges". The exact 40,478: entries in OpenAI's `encoder_bpe_40000.json`, and `vocab_size` in the published configuration |
| Gaps, in millions: 7.4, 9.8, 12.0, 15.6. Divided by the width: 9,687; 9,593; 9,398; 9,757 | Our counts minus the printed figures. These are rounded, so each result could be off by several hundred. The true difference between the vocabularies is 9,779 |
| With 40,478 tokens and everything else as in GPT-2: 116,929,536; 344,809,472; 761,512,960; 1,541,964,800. Rounded: 117, 345, 762, 1542 | `experiments/count.py`, which stops if any of the four differs |
| **That the old vocabulary caused the error is our inference**, and the script says so. A search didn't turn up an explanation from OpenAI | – |

**The false lead (sections 4 and 9).** GPT-2 small without one block: 117,351,936, which also rounds to 117M. A block of the medium model has 1,024 × (12 × 1,024 + 13) = 12,596,224 numbers, and its gap is only about 9.8 million, so a missing block doesn't explain page four.

Also quoted on screen, all from Radford et al. 2019, p. 4: "an additional layer normalization was added after the final self-attention block".

With GPT-1's 512 places as well, the medium model would come to 344M, which doesn't match, so only the vocabulary seems to have been out of date.

## Four sizes
| Model | Width, blocks, places | Our count | Words | Attention | MLPs |
|---|---|---|---|---|---|
| GPT-2 small | 768, 12, 1,024 | 124.4M | 31.0% | 22.8% | 45.5% |
| GPT-2 XL | 1,600, 48, 1,024 | 1,558M | 5.2% | 31.6% | 63.1% |
| GPT-3 6.7B | 4,096, 32, 2,048 | 6,658M | 3.1% | 32.3% | 64.5% |
| GPT-3 175B | 12,288, 96, 2,048 | 174.6B | 0.35% | 33.2% | 66.4% |

- Sizes: Radford et al. 2019, Table 2, p. 4; Brown et al. 2020, Table 2.1 and the text below it, p. 8 (places, four-fold MLP). "We use the same model and architecture as GPT-2", p. 8. That GPT-3 shares one word table and keeps all the constants follows from that sentence; the paper doesn't list its arrays.
- 12 × width² × blocks for GPT-3: 173.9 billion, 0.6% below 175.

## One trip through GPT-2 small (`experiments/one_pass.py`, `data/one_pass.json`)
| Claim | Value |
|---|---|
| Favourite after each block, "…until the cup was" | also, not, not, not, finally, finally, finally, finished, finished, dry, ready, full |
| "empty" scores above "full" at every reading from block 2 to block 11 | Yes: after the attention step and after the MLP of each |
| "For seven blocks, the two move almost as one": the gap (score of "full" minus score of "empty") of the two sentences is never more than 0.35 apart up to the end of block 7. In the first block both lean slightly towards "full" | `one_pass.json`, 25 readings per sentence |
| After the MLP of block 8 | cup −0.71, bottle −1.74: 1.03 apart, and never less than 0.8 apart after that |
| "Block eleven, which gives it the biggest push of all" | It moves the cup's gap by +2.45, from −3.29 to −0.84. Shown as + 2.5. Block 12 moves it by +1.18 |
| Cup, after block 11 | full 2.8%, empty 6.6%, gap in score −0.84 |
| Cup, block 12 | after attention 5.65% and 5.45%, after the MLP 11.8% and 8.5%, gap +0.34 |
| Bottle, after block 11 | full 1.6%, empty 17.4%, gap −2.40 |
| Bottle, after block 12 | full 9.5%, empty 15.5%, gap −0.49 |
| So block 12 moves the gap towards "full" by 1.18 (cup) and 1.91 (bottle) | Differences of the above. The final normaliser is applied afresh at each reading, so a push isn't purely what the block pours |
| Final bars equal those of 2.1 and 2.2 | Same model, same run; the script checks its last row against `gpt2()` |
| 200 weights set to zero, one at a time: the share of "full" (11.845%) moves by 0.027 percentage points at most, and "full" stays first each time | Drawn at random, in proportion to size, from all tables except the place table. One sentence |

"What made the difference had been building up lower down": the gap differs by 1.6 between the sentences when block 12 begins.

## Training
| Claim | Source |
|---|---|
| Eight million web pages | Radford et al. 2019, p. 3: "slightly over 8 million documents", 40 GB of text |
| About half a million guesses per round | p. 4: "a larger batchsize of 512", 1,024 tokens; 512 × 1,024 = 524,288. Our multiplication |
| Starts from small random numbers | p. 4 on initialisation; GPT-1 paper, p. 5: N(0, 0.02) |

## From earlier videos
- One neuron in the MLP: 768 + 768 weights and one constant, 1,537 numbers. 12 × 3,072 = 36,864 neurons. 1,756 of the 18,440 that push "Paris" up give half of the push: 2.6, `videos/02-06-the-mlp`. Compared with its revised version. Which dots light up in our picture is random.
- The spiral of places in section 2 is 2.8's: `data/places.json`, copied from there. It's drawn from GPT-2's own place table.
- Every table is multiplied in full on every trip, apart from the unused rows of the place table: `gpt2()`. On the way out, the scoring step uses every row of the word table.

## Illustrations. Label them on screen
- The training loop in section 6: patterns coming up in the tables, the falling loss.
- The waves for "cup" and "Paris" in one table, section 7.
- Shades of cells in the tables, unless drawn from the real weights.
- Which earlier words the arcs reach in the building (2.1's invented looks). The four arrows for cup, bottle, he and she in section 2.
- The training texts other than our own sentence, and the bars over them, section 6.
- The cells of the last normaliser in section 4 (stretch and shift). When training starts, a normaliser's stretch is one and its shift is zero, and the constants are zero; that's why the script says "nearly all" of the numbers were random.

## Real, although it may look decorative
- The tables: crops of 96 × 96 weights from GPT-2 small's own tables (`experiments/pictures.py`, `data/tables.npz`), and in section 2 the rows of the thirty words that stand beside them, 72 of 768 numbers each. The wide band behind "the word table" is 2.1's drawing.
- What the machine writes in section 10: GPT-2 small's top word each time, 16 tokens in a row, `data/writes.json`: full . ¶ ¶ "I'm not going to drink it," she said.

## Not checked
- Karpathy's nanoGPT was opened. Raschka's repository is a link from the curriculum, not opened.
