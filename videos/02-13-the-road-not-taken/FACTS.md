# 2.13 · Facts

Papers and pages were downloaded and read on 2026-12-26. Page numbers are those of the PDFs. The scores we plot are in [`data/papers.json`](data/papers.json). Nothing was trained.

## BERT: Devlin et al. 2018, [arXiv:1810.04805](https://arxiv.org/abs/1810.04805), v2
| Claim | Source |
|---|---|
| BERT comes out of Google | p. 1, "Google AI Language". The arXiv number gives October 2018; the version read is of May 2019 |
| Same size as the first GPT, 12 blocks, width 768, 110 million parameters | p. 3, section 3: "BERT BASE was chosen to have the same model size as OpenAI GPT for comparison purposes" |
| Inside, nearly the same machine | p. 6, section 4.1: "nearly identical in terms of model architecture apart from the attention masking" |
| Without a mask the machine would cheat | p. 4, section 3.1: each word could "indirectly 'see itself', and the model could trivially predict the target word" |
| About one word in seven | p. 4: "we mask 15% of all WordPiece tokens in each sequence at random". 1 / 0.15 = 6.7 |
| Of those: 80% blank, 10% random word, 10% unchanged (description) | p. 4 |
| "After a few billion words" | p. 5: books, 800 million words, and English Wikipedia, 2,500 million |
| One small layer on top, marked examples | p. 5, section 4.1: "The only new parameters introduced during fine-tuning are classification layer weights". All parameters are adjusted as well |
| It won all eight | p. 6, Table 1: BERT base beats OpenAI GPT in all eight columns, 0.9 to 10.4 points |
| BERT had read more text than GPT | p. 8, section 5.1: "using our larger training dataset" |
| The fairer comparison, and "same text and same recipe" | p. 8, section 5.1: "using exactly the same pre-training data, fine-tuning scheme, and hyperparameters as BERT BASE". Both sides without next sentence prediction |
| What the mask costs: film reviews 0.5, sentence pairs 1.8, finding the answer 10.1, same meaning 9.0 | p. 8, Table 5, "No NSP" against "LTR & No NSP": SST-2 92.6 / 92.1, MNLI 83.9 / 82.1, SQuAD 1.1 87.9 / 77.8, MRPC 86.5 / 77.5. Not shown: QNLI 0.6. No error bars given for this table |
| An extra network that reads both ways: seven of ten points come back on SQuAD, none on MRPC | same table, "+ BiLSTM": SQuAD 77.8 → 84.9 (7.1 of 10.1), MRPC 77.5 → 75.7, so 10.8 below the open machine. MNLI stays at 82.1 |
| MNLI: does one sentence follow from another? | p. 14, appendix B.1: entailment, contradiction or neutral |
| Why finding the answer suffers | p. 8: "the token-level hidden states have no right-side context". The film review half of the explanation is ours |
| Records on eleven tests; the answer is a label, a score or a place | p. 1, abstract. Eight GLUE tasks (Table 1: classes, and a similarity score for STS-B), SQuAD 1.1 and 2.0 (a span), SWAG (one of four endings, which the voice counts as a label). A twelfth test, name tagging, is in Table 7 and isn't a record |
| "Nobody ever asks it to write" | Read through. A text search for "generat" finds only related work, data preparation and a footnote |
| BERT's authors thought the second game important | p. 4: "very beneficial to both QA and NLI" |

## RoBERTa: Liu et al. 2019, [arXiv:1907.11692](https://arxiv.org/abs/1907.11692), v1, 26 July 2019
| Claim | Source |
|---|---|
| Facebook and the University of Washington | p. 1 |
| Design and blanks kept | p. 8: "uses the same masked language modeling pretraining objective and architecture as BERT LARGE" |
| Larger batches, more passes, ten times the text | p. 1 and p. 7, Table 4: batches of 256 → 8K sequences, 16 GB → 160 GB. Also longer sequences and blanks drawn afresh each time |
| More passes even in the first step | our sum: 100K × 8K ≈ 0.8 billion sequences, against 1M × 256 ≈ 0.26 billion |
| Dropping the second game cost nothing | p. 5: "removing the NSP loss matches or slightly improves downstream task performance". They suggest the BERT team may have kept the paired input (description) |
| BERT 86.6, XLNet 88.4, RoBERTa 89.0; "nearly two points", "just ahead" | p. 7, Table 4, MNLI-m, development set, large models, all on the same books and Wikipedia. With more text and longer training: 89.3, 90.0, 90.2 (description) |
| XLNet, summer of 2019 | Yang et al., [arXiv:1906.08237](https://arxiv.org/abs/1906.08237), June 2019. The BERT and XLNet scores in this table come from those teams' own papers. With more data XLNet reaches 89.8 |
| "was significantly undertrained" | p. 1, abstract: "We find that BERT was significantly undertrained" |
| Error bars | their scores are medians over five runs |

**Careful:** the mask was tested on the base model and training on the large one, so the video doesn't compare the two effects.

## Other sources
| Claim | Source |
|---|---|
| One machine of one size, same text, computing and blanks, only the grid changes: 75 and 82 | Raffel et al., [arXiv:1910.10683](https://arxiv.org/abs/1910.10683) (October 2019; later version read), p. 20, Table 2, column GLUE, objective "denoising", P parameters, cost M: language model 74.70, prefix LM 81.82. The full encoder-decoder has 2P parameters and gets 83.28 (description) |
| BERT-like machines don't suit writing tasks | same, p. 10: applicable "for classification or span prediction tasks but not for generative tasks". There was no BERT itself in the comparison |
| "straightforward to both sample and compute likelihoods" | Brown et al. 2020, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165), p. 33 |
| "at the cost of potentially worse performance" | same, p. 33: "on tasks which empirically benefit from bidirectionality". They also expect a large bidirectional model to be stronger at fine-tuning |
| Learning from only 15% of the words is wasteful (screen, description) | Clark et al. 2020, [arXiv:2003.10555](https://arxiv.org/abs/2003.10555), p. 1: "a substantial compute cost because the network only learns from 15% of the tokens per example" |
| Yi Tay counts it against the blanks, and names one model for every job as the main cause | [Blog post](https://www.yitay.net/blog/model-architecture-blogpost-encoders-prefixlm-denoising), 16 July 2024: "less 'loss exposure'"; "It was largely a matter of unification"; "people wanted to do all tasks at once". His work at Google: author line of [arXiv:2205.05131](https://arxiv.org/abs/2205.05131) |
| 2022: left to right best straight away, the two-tower machine best after extra training | Wang et al., [arXiv:2204.05832](https://arxiv.org/abs/2204.05832), p. 1 and p. 13. Models of over 5 billion parameters, eight authors |
| BERT's own design wasn't in that race | same paper, on encoder-only models: "We therefore omit it from consideration" |
| Search, a year later; one in ten English searches in the US | Google, [25 October 2019](https://blog.google/products/search/search-language-understanding-bert/): "BERT will help Search better understand one in 10 searches in the U.S. in English". Google's own statement. The visa example is theirs |

## Ours: `experiments/blanks.py`
BERT is `google-bert/bert-base-uncased`, GPT-2 is the small one. Always the favourite, one sentence, no tuning. Results in [`data/blanks_bert.json`](data/blanks_bert.json) and [`data/blanks_gpt2.json`](data/blanks_gpt2.json).
- Blank before "was full.": BERT says glass 58.9%, cup 19.2%, bottle 3.6%, bowl 2.0%, mug 2.0%. GPT-2 after "until the": water 13.1%, liquid 5.4%, cup 1.9%.
- With "empty" in place of "full", BERT still prefers glass, and bottle rises to 9.5%. So we don't claim that it works out which vessel is meant.
- Blank at the very end: full stop 97.9%. GPT-2: full 11.8%, empty 8.5%.
- Going on, ninety words: `. ' . ' . . .` and so on, full stops with a stray quotation mark now and then. After "Once upon a time": `. ' . . . . . . . . . .` GPT-2 goes on ", the world was a place of great beauty and great danger"
- With a second blank behind the last one: empty 53.2%, full 38.1%, filled 6.1%. When the text goes on ("and then she drank it"): full 59.5%, empty 34.1%. With the end mark cut away, nothing gets 3%
- With a full stop after the last blank: empty 59.2%, full 32.8% (description).

## Interpretation, and said to be so
- Why the other road won. Section 6 names who argues what and ends with "take this as my reading of the story". Nobody we found has measured the shares.
- "Losing in 2019": our summary of BERT's Table 1 and T5's Table 2. The video says "on those tests". BERT's tests are all about reading. T5's include translation and summaries, where the left-to-right machine was last as well, but behind a design that can also write. So "it lost only because nobody tested writing" would be too strong, and the script doesn't say it.
- BERT says "full stop" because the end mark follows: our explanation, supported by the second blank and by the text that goes on (above).
- The mask hides nothing from the last row: follows from the design. The earlier rivers it reads from are poorer for it (description).
- Without a mask, a new word changes all rivers, so nothing can be kept: follows from the design, and from 2.10.

## Illustrations. Label them on screen
The falling curve and the cheat, the two piles of paper, the reviews and their labels, the river over "the old baker", the scores under the sentence in section 6, the race of 2022, the four swinging bars, and the page that fills in.
The Google picture uses their example, "2019 brazil traveler to usa need a visa".

## Not checked
- That the first GPT appeared a few months earlier (June 2018). From memory; the BERT paper only cites it as 2018.
- "Nearly every chatbot is built on GPT's plan": common knowledge, no count.
- That Part 9 (retrieval) and Part 10 (writing by filling in blanks) will say what we announce: from curriculum entries 9.3 and 10.8.

## Names for the voice
BERT, XLNet, RoBERTa (ro-BER-ta), GPT-2, GPT-3.

## Changes to the curriculum entry
- **"Much of the gain came from training longer, not from BERT's special ingredients":** RoBERTa kept the main ingredient, the blanks, and dropped only the second game. Looking both ways did help, by the authors' own control. The script says both.
- **"Beat GPT at nearly everything":** in Table 1 it's all eight, at the same size.
- **"Then it lost":** softened. In 2022 a design that reads both ways still won after extra training, and BERT-like models are still in use.
- **"No natural way to write":** kept, and shown with real output. It can be made to write (10.8).
- **"A training signal at every token":** its source is ELECTRA's authors and Yi Tay, who doesn't consider it the main reason. Both are in the description, not on screen.
