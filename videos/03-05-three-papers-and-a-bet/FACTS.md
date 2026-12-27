# 3.5 · Facts

The four papers were downloaded and read on 2026-12-26. Page numbers are those of the PDFs. The figures we plot are in [`data/papers.json`](data/papers.json). Nothing was trained or measured by us.

## The 2017 network: Radford, Jozefowicz & Sutskever, [arXiv:1704.01444](https://arxiv.org/abs/1704.01444), v2
| Claim | Source |
|---|---|
| "over 82 million product reviews" from Amazon | p. 2, section 2 |
| Predicts the next byte. We say "letter" | p. 1; p. 3, section 4 |
| One recurrent layer (multiplicative LSTM) with 4,096 units | p. 2, section 3 |
| "we discovered a single unit within the mLSTM that directly corresponds to sentiment" | p. 4, section 4.2 |
| 92.30% on IMDB film reviews, "Fitting a threshold to this single unit". So labels set the cut-off, not the unit | p. 4 |
| Phrases for the needle: "charming adaptation, very lively and full of fun"; "a waste of my time" | p. 5, Figure 4 |
| "Best hammock ever!" and "They didn't fit either." when the unit is fixed to positive or negative | p. 6, Table 5 |
| That it helps to know the mood when guessing: the authors offer this as a possibility | p. 6, section 5 ("It is possible that sentiment as a conditioning feature has strong predictive capability for language modelling.") |

## GPT-1: Radford et al. 2018, [PDF](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf)
| Claim | Source |
|---|---|
| "over 7,000 unique unpublished books" | p. 4, section 4.1 |
| New best results on 9 of 12 datasets | p. 1, abstract; p. 7 |
| The small plot: "zero-shot performance on different tasks as a function of LM pre-training updates. Performance per task is normalized between a random guess baseline and the current state-of-the-art with a single model." | p. 7, Figure 2, right |
| "very" plus "positive" or "negative" | p. 8, "Zero-shot Behaviors" |
| Film reviews are SST-2, pronouns DPRD, grammar CoLA, exam questions RACE | p. 8 |
| The line "after fine-tuning" at 0.956 | **Our sum** from Table 4: (91.3 − 50) / (93.2 − 50) |
| All values of the curves | **Read off the figure** by eye from the embedded image, about ±0.02. Film reviews: under 0.1 up to 9,500 updates, 0.47 at 19,000, 0.68 at the end. Ends of the others: 0.54, 0.43, 0.25 |
| Fine-tuned on SST-2: 91.3% | p. 7, Table 4. The best system there, 93.2%, is the "one" of the plot if their note is taken literally; we give no percentage for the curve |
| "stable and steadily increases over training" is the authors' own reading | p. 8. Not quoted: the film line isn't steady |

## GPT-2: Radford et al. 2019, [PDF](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
| Claim | Source |
|---|---|
| "slightly over 8 million documents"; the other two French lines in the picture, one of them shortened with [...] | p. 3 |
| The line about "perfume" and "parfum" | p. 3, Table 1. In full: “I hate the word ‘perfume,”’ Burr says. ‘It’s somewhat better in French: ‘parfum.’ The voice paraphrases |
| No fine-tuning: "without any parameter or architecture modification" | p. 2 |
| Story, conversation so far, "and a final token A:" | p. 6, section 3.5 |
| Not in the video: English to French 5 BLEU, "slightly worse than a word-by-word substitution" | p. 6, section 3.7. French to English went better, 11.5 |
| Summaries: "just barely outperforms selecting 3 random sentences from the article" (21.40 against 20.98) | p. 6, section 3.6 and Table 4 |
| "Broke records": best results on 7 of 8 language-modelling datasets | abstract and section 3 |
| "At the jobs, mostly badly": summaries, translation and trivia are struck out on screen; reading is not | sections 3.5 to 3.8 |
| Trivia (Natural Questions): 4.1%, with some examples in front | p. 7, section 3.8 |
| Radford's 17 of 100, "when tested in the same setting as GPT-2. He actually only got 14 right but he should have gotten those other 3" | p. 7, footnote 3 |
| Reading test (CoQA) 55 F1; people about 89 F1 | p. 6, section 3.5 |
| The other three sizes: 26, 43.6, 49.9 | p. 2, Figure 1, **measured in the embedded image**, about ±0.5. The voice says 26, 44, 50 |
| "The smallest model is equivalent to the original GPT" | p. 4. Same plan and width; other text and a larger vocabulary, see 2.9 |
| The summaries line: 16.9, 20.7, 21.5, 21.4. "Had already gone flat" | p. 2, Figure 1, third panel, **read off**, about ±0.3; the last value is printed in Table 4 |
| Unicorns: "Cherry pick of 10 samples generated with k = 40." | Caption of Table 13. On screen we quote "Cherry pick of 10 samples" |

**The release.** "Due to our concerns about malicious applications of the technology, we are not releasing the trained model." ([OpenAI, February 2019](https://openai.com/index/better-language-models/)). The word "dangerous" doesn't occur in the text of that page. The full model came out on 5 November 2019 ([OpenAI](https://openai.com/index/gpt-2-1-5b-release/)). Headline: "OpenAI built a text generator so good, it's considered too dangerous to release" ([TechCrunch, 17 February 2019](https://techcrunch.com/2019/02/17/openai-text-generator-dangerous/)). We didn't check whether somebody at OpenAI used the phrase in an interview, so the voice only contrasts the headlines with OpenAI's statement.

## GPT-3: Brown et al. 2020, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165), v4
| Claim | Source |
|---|---|
| Eight sizes, 125 million to 175 billion, each trained on 300 billion tokens | p. 8, Table 2.1 |
| Reading test, no examples: 34.5, 55.0, 61.8, 65.3, 71.1, 72.8, 76.3, 81.5 | p. 63, Table H.1 |
| With five examples 85.0; "within 3 points of the human baseline" | p. 18, Table 3.7 and section 3.6; K = 5 in Table H.1 |
| ANLI round 1, no examples: 33.4, 34.2, 33.4, 33.4, 34.2, 32.3, 33.2, 34.6. With examples, 175B: 36.8, and 40.2 on round 3 | Table H.1. Three answers |
| "Unfortunately, a bug in the filtering caused us to ignore some overlaps, and due to the cost of training it was not feasible to retrain the model." | p. 9, section 2.2 |
| Reading test: 5,107 of 7,983 questions overlap (64%); 86.0 on all, 85.3 on those, 87.1 on the clean 2,876 | p. 45, Table C.1. With examples, and another random draw than the 85.0 |
| Overlap means 13 words in a row found in the training text | pp. 31 and 44 |
| Asterisks for PIQA (82.3 to 79.3) and Winograd (88.6 to 86.2; the text says 2.6%) | p. 32 and Table C.1. Other scores drop as well, such as German to English 43.0 to 40.8 |
| Checked by hand, stories found but not answers: QuAC, SQuAD 2, DROP | p. 32 |
| Left out: four Wikipedia tests and the Children's Book Test | p. 33 |
| "scaling pure self-supervised prediction is likely to hit limits, and augmentation with a different approach is likely to be necessary" | p. 34, section 5 |
| Trivia: 14.6% with only "Q: ... A:" (Figure G.24), 29.9% with 64 examples, 23.0% with one | p. 13, Table 3.3; K in Table H.1 |
| "no weight updates are allowed" | p. 6 |

## What may share an axis
- **CoQA is the only test drawn across two papers.** Both report F1 on the development set without solved examples. The dots of the two families are never joined, because the text, the context length (1,024 against 2,048) and the way the answer is picked (greedy against beam search) differ. The paper on GPT-2 doesn't say how much training its models got.
- **GPT-1 has its own chart:** training runs to the right there, not size, and its scores are relative. It isn't joined to the others. It wasn't tested on CoQA.
- Trivia isn't joined either: GPT-2 was tested on the development set with some examples in front, GPT-3 on the test set.
- Within the GPT-3 family, width, depth, batch and step size change with the size, but not the text or its amount. Hence "stayed nearly the same".

Both rulers are in the video, and the voice says that they are ours.

**Sums** (`experiments/ruler.py`): a straight line through GPT-2's four dots gains 25.7 points for each tenfold and reaches 110 at 175 billion. Through the last three it gains 17.5 and reaches 91. 175 / 1.542 = 113 times.

## Our reading, not the papers'
- That GPT-1's plot could be taken for a curiosity; that the unicorns are a demonstration and Figure 1 the claim.
- "They bet on it." GPT-3's paper gives the reasoning on p. 4: "it is plausible that in-context learning abilities might show similarly strong gains with scale".
- "So here at least, it doesn't seem to have cheated." The authors warn on p. 33 that the clean part may simply be easier. The voice says "on three similar tests". That the overlaps contain stories but no answers was confirmed by hand for QuAC, SQuAD and DROP, **not** for CoQA.

## Illustrations. Label them on screen
- The review with its two bars, the story about the plant with its question, the trivia questions on the cards, the hopeful line in section 5, the curve that flattens in section 7, the pair of sentences, the piles of text, the search light, and the drifting question mark.
- The movement of the needle over single words. Only the direction is from Figure 4.

## Not checked
- The months of the two releases between February and November 2019: OpenAI's own pages differ, so the picture dates only the first and the last.
- The text of the Guardian's headline, seen only second-hand and not used.

## For the voice
"GPT" letter by letter. "Parfum" is French. "Burr" rhymes with "fur". The takes were checked against the script by a speech recogniser.

## Changes to the curriculum entry
- **"One accuracy chart extended across three papers"** can't be drawn honestly. It's two charts: GPT-1's own plot, then one test for GPT-2 and GPT-3 with separate lines.
- **"Slowly improving":** the line for film reviews stays near zero and then jumps.
- **"A bug meant some test questions were never removed":** it was overlaps with test material, often only the source text. The authors then compared scores on the clean part.
- **"Drop the fine-tuning entirely":** the paper still plans to look into it (p. 9).
- The four-step framing from CS336 is cut down to "trained for every job, then asked". Talking and acting belong to later parts.
