# 9.6 · Facts

Read on 2026-12-27. Page numbers are those of the arXiv PDFs in the version named. The papers were read in the passages used, not from end to end. Web pages change, so check them again before publishing.

## Written or chosen by us (illustration)

Nothing was trained, run or measured by us, and no output is presented as a real model's. Ours: the shop, its handbook (from 9.3), the three customers and the assistant's answers, the meeting, the fifty cards and how they split, the ten tries, the three good answers, the change from thirty to twenty-one days, the shortcut "always the newest order".

| Sum | Check |
|---|---|
| The wall | 26 + 15 + 9 = 50 |
| The ten tries | 7 + 3 = 10 |
| Three places before Q | P, O, N |
| Three hundred and fifty times as much | 455 million / 1.3 million tokens = 350 |

The order of the three trials (right page, examples, ten tries) is our own way of diagnosing, built from 9.3, 5.2, 5.4 and 7.2. We know of no paper that tests it as a procedure, and the description says so.

## Teaching facts by training

Yang et al., *Synthetic Continued Pretraining*, [arXiv:2409.07431](https://arxiv.org/abs/2409.07431) v2, 3 October 2024, Stanford.

| In the script | Source |
|---|---|
| 265 stories and articles, 1.3 million tokens | pp. 2 and 6: "265 articles and short books on genres ranging from science fiction to journalism" |
| 4,609 questions, four answers each | pp. 6 and 8. So guessing gives 25% |
| 39 at the start | p. 7, Figure 2, and p. 8: Llama 3 8B Base, 39.49% |
| 38 after training on the texts | p. 7, Figure 2: "Raw CPT (38.15%)". p. 8: "Raw CPT performs even worse than Llama 3 8B Base". Epochs and the share of ordinary text mixed in were tuned by the authors. We say "done nothing for it", because the gap is small |
| 60 with a search, untrained | p. 10, Table 3: 60.35%, right text among the first 8 pieces in 99.63% of cases |
| 56 after 350 times as much text | p. 8: 56.22% with 455 million generated tokens. The texts were written by GPT-4 Turbo and describe relations between things in the originals. Plain rewording "scales poorly" (p. 8) |
| Both together (description) | Table 3: 62.60% |

**Why this study.** It has all the arms we need, with one model and the same questions: untrained, plain training, training on rewritten text, search. We chose it for that, having seen the numbers of all of them. Its gap between rewriting and searching is the smallest in the table, so it isn't the one most flattering to searching. The others, for comparison:

| Study | Untrained | Plain training | Rewritten | Search |
|---|---|---|---|---|
| Yang et al. 2024, Llama 3 8B | 39.5 | 38.2 | 56.2 | 60.4 |
| Ovadia et al. 2023, Mistral 7B | 48.1 | 50.4 | 58.8 | 87.5 |
| the same, Llama 2 7B | 35.3 | 21.9 | 39.2 | 58.5 |
| the same, Orca 2 7B | 45.6 | 51.1 | 56.6 | 87.6 |

- Ovadia et al., [arXiv:2312.05934](https://arxiv.org/abs/2312.05934), Microsoft, Table 2, p. 5: 910 questions on US events from August to November 2023, ten rewordings (p. 6). Table 1, school subjects: counted by us, search with the untrained model beats plain training in 28 of 30 rows. The exceptions are both Llama 2 without examples: astronomy (0.467 against 0.487) and college chemistry (0.380 against 0.390).
- **A result that points the other way** (said aloud in section 6): Yang, Song, Ahmed & Harris (Irvine), [arXiv:2601.07054](https://arxiv.org/abs/2601.07054), Table II. 2024 events: untrained 27.6 to 32.6, search 65.4 to 75.3, plain training 32.0 to 39.2, training on questions with answers 81.3 to 88.4. The training questions were made by DeepSeek and the test questions by GPT. The trained models had a classification head for the four options, the ones with a search didn't (section V). That "part of what they learned may be the exam" is our reading.
- Lin et al., [arXiv:2508.09494](https://arxiv.org/abs/2508.09494), Meta and Berkeley, pp. 1–2: 66% on a part of SimpleQA after self-made study texts, 16% after plain fine-tuning. An 8-billion model trained on a trillion generated tokens "outcompetes models with hundreds of billions of parameters on factual QA", among them the 405-billion Llama 3.1.
- Wu et al., *FineTuneBench*, [arXiv:2411.05059](https://arxiv.org/abs/2411.05059), Stanford: read, not used. Average 37% on new and 19% on changed knowledge through the fine-tuning services of OpenAI and Google in 2024. No arm with a search.

## Known from the front

Shi et al., *Lost After the First Sentence*, [arXiv:2612.00901](https://arxiv.org/abs/2612.00901) v1, 1 December 2026, preprint. Nanyang Technological University, Shenzhen University and independent researchers.

| In the script | Source |
|---|---|
| 97, 53 | Table 1, p. 3: Qwen3-4B, "Wiki", answer in the first sentence 97.0, later 53.0. The training method is "demasking", which the paper calls the state of the art |
| 96 when it writes on | abstract: "shown the sentences before them, even shuffled, the model recalls 96% of them". This is **continuing the training text**, not answering: the sentences that came before go in, shuffled, and the model writes on (section 3, appendix A.5 and B.3, 97 questions whose answer stands word for word in the text). With as much text from another document instead, it was still 46%, and with the true order 98%. So the film gives it a block of lamps of its own, "writing on, not answering". For questions, the nearest test shows the model the first sentence of the text: 34 becomes 58% |
| Other models (description) | Table 1: Llama-3.2-3B −24.6, Qwen2.5-7B −30.1, Llama-3.1-8B −19.9 points. On made-up biographies the drop is smaller, 3 to 31 points |
| "Something like that turned up in another study" | our comparison with the alphabet. The paper speaks of a "position-based memory" |

## Teaching a manner

Zhao, Awasthi & Haghtalab, *From Style to Facts*, [arXiv:2503.05919](https://arxiv.org/abs/2503.05919) v1, 7 March 2025, Google Research and Berkeley.

| In the script | Source |
|---|---|
| Ten tones; formal, sarcastic, melancholic | pp. 4–5 |
| 96% matched | p. 5: 96.3% on average. The judge is an untuned Gemini 2.0 Flash thinking model that matches ten answers to ten tones |
| 11% on articles | p. 5: 259 Wikipedia articles on weather and sports of 2024, full text, 40 epochs, LoRA, "question-answer evaluation accuracy at 11%". Open questions, another judge's task |
| Same model, same way | Gemini 1.5 Pro, LoRA, 40 epochs in both |
| Facts stick much better as questions with answers | p. 2, and Figure 4.1: read off the heatmap, 20 facts, 91 and 98% as questions with answers, 59 and 46% as articles |
| Beat a search in one study, on a multiple-choice test | Yang et al. 2026, Table II, below: 81.3 to 88.4 against 65.4 to 75.3 |
| Ten versions | one separate LoRA for each tone, 500 to 700 conversations each |

The paper itself says that manner against facts isn't a basic difference: format, numbers and the kind of test explain much of the gap (abstract). It calls the split "a distinction without a difference". So the narrator says that they were two different tests, that facts stick better as questions with answers, and only that handing over the handbook doesn't do it.

## Practice, and what it needs

| In the script | Source |
|---|---|
| Works now and then, and can be checked | video 5.4, sections 3 and 4 (the missing strand) |
| Building the world is most of the work; shortcuts are found | video 9.5, sections 5 to 7 |
| Stronger model, easier steps | our advice, from 5.4 (shorter sums first) |

## Advice in the description

| Claim | Source |
|---|---|
| Read at least thirty yourself, then sort and count | Husain & Shankar, [FAQ](https://hamel.dev/blog/posts/evals-faq/why-is-error-analysis-so-important-in-llm-evals-and-how-is-it-performed.html), changed 1 September 2026: "Start by annotating at least 30 traces yourself before reviewing suggestions from an agent"; "count the number of failures in each category". Our fifty is the curriculum's number |
| Short handbook: put it all in | Anthropic, [*Contextual Retrieval*](https://www.anthropic.com/engineering/contextual-retrieval), 19 September 2024: "smaller than 200,000 tokens (about 500 pages of material)" |
| The prompt may be enough | OpenAI, [*Model optimization*](https://developers.openai.com/api/docs/guides/model-optimization): "The prompt engineering process may be all you need in order to get great results for your use case" |
| OpenAI closed self-service fine-tuning | [*Deprecations*](https://developers.openai.com/api/docs/deprecations): "shut down on December 15, 2026, ahead of the original January 6, 2027 cutoff for new jobs". No reason given there. Only in the description, because it will age |

## Simplifications

- "Only two places": a different model is another tower, and tools, search and the program around the model reach it only through the strip.
- Each failure has one cause here. Real ones can have several, and one repair can break something else.
- The right pages are laid by hand at first. A real search misses some, as the narrator says.
- "One at best" is our judgement about a made-up shop. The refund rule might have been learned, with many rewritten texts or with questions and answers, and would have been wrong from Monday on. Training on a handbook can shift the tone, but towards that of a handbook.
- The wall shows each question once. The narrator says that some white cards may have been luck, and that every question should be asked several times. Four of the last nine cards stay dark, because nothing says that they'd ever come right.
- The eight words about Sunday: Yes, from, ten, to, four, See, you, then.
- "Nearly all of that, nobody touched the tower": in 9.1, Toolformer was trained, and in 9.3, a separate reader was.

## Corrections to the curriculum entry

- **"Retrieval consistently beat fine-tuning"** is the paper's own wording, but in its Table 1 there are two exceptions in 30.
- **Four engineers, "three of them are about to waste a month"** is replaced by one shop with three failures and one proposal, so that viewers can decide for each.
- **Three bins that choose the method** become three trials on the same fifty failures. A failure is sorted by what makes it go away.
- **The main evidence** is Yang et al. 2024 instead of Ovadia et al., because it also shows that facts can be trained in, and at what price.
- **Gudibande et al. and Biderman et al.** aren't used again: they carry 5.2 and 5.3.
- **"The most common first idea"**: we found no count, so the narrator says "nearly always" as an impression.

## Not verified

- Whether a real model would give our three answers, or be repaired by the page or the examples.
- How often companies propose fine-tuning on documents.
- Any study of this comparison with the large models of December 2026. We searched and found none, which doesn't prove that there isn't one.
- The look-back follows the recorded texts of 9.1 to 9.4 (the marzipan cake is 9.4's). 9.5 was still being revised, so the line about the little house is kept general. Compare it with the final 9.5.

## Voice

Voxtral, 1,500 words. Every clip was read back by the careful recogniser and compared with the text. The quick recogniser hears words after the end of two clips that aren't in the sound; they remain in `data/word_times.json` and no scene uses them.
