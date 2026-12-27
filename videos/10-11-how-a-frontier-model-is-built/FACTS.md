# 10.11 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the arXiv PDF. **We trained, ran and timed nothing.**

## Why Kimi K3 is the spine
Nearly every line of its sheet is the subject of an earlier film: suitcases with the delta rule (10.7), summaries (10.5), the volume control and, since November, the scout (10.6), many small rooms (10.9), a river that looks back (10.10), Muon (3.3), nine experts merged into one (7.10, 7.12). So "you can read it" is literally true. Olmo 3 is documented more completely, but it's a transformer without experts, suitcases or a rebuilt river, so few parts would be swapped. It appears once, for what K3 doesn't publish. DeepSeek-V4.1-Flash appears for the phrase table and as proof that recipes differ.

## The sheet
| Claim | Source |
|---|---|
| All the lines shown | [Kimi K3](https://huggingface.co/moonshotai/Kimi-K3), section 2, "Model Summary", word for word: Total Parameters 2.8T, Activated 104B, Layers 93, 69 KDA + 24 Gated MLA, Experts 896, Selected Experts per Token 16, Vocabulary Size 160K. We leave out other lines |
| Exact: 2.78T, 104.2B; river 7,168; 12-layer groups | Kimi Team 2026, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653) v2, Table 1, p. 11; section 2.2, p. 6 |
| July 2026; weights downloadable | arXiv number; abstract: "We release the full Kimi K3 model weights". "One of the largest": 2.8T; MiniMax-M4 has 2.74T (see 10.9) |
| Small GPT-2: 12 floors, river 768, 124,439,808 weights | 2.9 |
| Nine times as wide; more than 20,000 times the weights | Our divisions: 7,168 ÷ 768 = 9.3; 2.78 × 10¹² ÷ 124,439,808 = 22,340 |

## The four clicks
| Claim | Source |
|---|---|
| Suitcase on three floors of four, notes on every fourth, one more at the top | K3, section 2.1, p. 4: "3 KDA layers followed by 1 Gated MLA layer", and "an additional Gated MLA layer is placed at the end". `config.json`: 69 and 24 |
| KDA = Kimi Delta Attention: a gate, then the delta rule | Section 2.1.1, p. 4, equation 1. Up to a million tokens: abstract |
| MLA keeps a short summary; "gated" | Section 2.1.2, p. 5–6, equation 7. That a gate lets a head with nothing to say stay quiet is 10.6's reading (Qiu et al. 2025), which the report cites for its gate |
| No places at all | Section 2.1.2, p. 5: "No Position Encoding (NoPE) to all MLA layers". Section 3.4, p. 12: "uses no explicit positional embedding (NoPE), and instead encodes positional information implicitly through the recurrent gating and decay mechanism of KDA" |
| "Most models have used clock hands" | 2.8; also most entries of Raschka's [gallery](https://sebastianraschka.com/llm-architecture-gallery/). Not counted |
| 896 rooms, 16 opened | Section 2.3, p. 6. Two shared experts in addition; one floor has an ordinary room |
| Each floor looks back at groups of floors | Section 2.2, p. 6: eight blocks of 12 layers plus the word table. Strictly, the attention step and the expert step each make their own choice. Inside a block, outputs are still summed |

| The mask alone gives a little of the order away | 2.8. That K3 has "something better" is the report's sentence on gating and decay, above |

**Our simplification:** the dog that fades. The report states the mechanism, not this example. The fading is chosen by each word and can be close to none. Short convolutions also see the neighbouring tokens.

## What survives
**Our reading, not a claim of the report.** Unchanged in plan: cutting into tokens, looking up a row, scoring every entry of the vocabulary, softmax, training by predicting the next token (section 3.3, p. 11: "a single next-token prediction objective"), and never looking ahead. Changed in detail: 163,840 entries (`vocab_size`) instead of 50,257; separate tables for entrance and exit (`tie_word_embeddings: false`), while GPT-2 shares one; pictures enter through MoonViT-V2 (section 2.4); the last step also mixes the groups of floors (p. 6).

## Training
| Claim | Source |
|---|---|
| One piece further ahead | One extra "MTP" layer, Table 1, p. 11; section 4.1.4, p. 14, where it becomes the helper for guessing ahead (10.4) |
| Web text, code, mathematics, knowledge; rules, classifiers, removing copies; rewriting of knowledge and maths texts | Section 3.1, p. 10. "Rewritten": "we rephrase knowledge and mathematics corpora", recipe of Kimi K2 |
| Muon for each head separately, and why | Section 2.5, p. 10: "heads with larger gradient or momentum scales dominate the shared update direction" |
| Examples, nine experts (three fields × low, high, max), one student | Section 4.1, pp. 12–14 |
| Amount of text and cost not stated | We searched the full text of the report for tokens, GPUs and cost and found neither the number of training tokens nor a cost. For comparison, DeepSeek-V4.1-Flash gives 45 trillion tokens ([arXiv:2609.19969](https://arxiv.org/abs/2609.19969)) |
| Olmo 3 publishes everything | [arXiv:2512.13961](https://arxiv.org/abs/2512.13961), abstract: "every stage, checkpoint, data point, and dependency". 7 and 32 billion weights |

## The rivals
| Claim | Source |
|---|---|
| NVIDIA: Mamba on 48 floors, attention on 12 | Taken over from 10.7 (Nemotron 3 Ultra, [arXiv:2606.15007](https://arxiv.org/abs/2606.15007), Figure 2, p. 3). See 10.7's note on the count |
| DeepSeek's newest: no suitcase, clocks, several rivers | DeepSeek-V4.1-Flash, [arXiv:2609.19969](https://arxiv.org/abs/2609.19969), section 2.1, p. 7: 40 floors, all with sliding windows or sparse attention; Single-Pass mHC, four branches (`hc_mult: 4`); clocks: `qk_rope_head_dim: 64`. Latest version of 14 December 2026, [model page](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| "They don't all build them the same way" | Shown by the three towers. That recipes differ *more* than in 2025 (curriculum) we don't claim; nobody we found has measured it |

## The table of phrases
| Claim | Source |
|---|---|
| 196 billion numbers beside 552 billion in the tower | V4.1-Flash report, sections 2.1 and 2.4.2, pp. 7 and 13. Check: 2 modules × 3 lengths × 8 × 16 million rows × 256 = 196.6 billion |
| More than GPT-3 | 175 billion (Brown et al. 2020); 174.6 by the count in 2.9 |
| Last two, three or four tokens | Section 2.4.2, p. 13: orders {2, 3, 4}. The January paper uses two and three |
| Learned rows, and a gate that asks the river | Cheng et al. 2026, *Engram*, [arXiv:2601.07372](https://arxiv.org/abs/2601.07372) v2, sections 2.2 and 2.3, p. 4 |
| Related to the counting machine | The authors say so: abstract, "modernizes classic N-gram embedding"; p. 2 cites Brants et al. 2007 (our 1.1); section 7 starts from Shannon 1948 |
| Opens at "Alexander the Great", "By the way" | Section 6.5 and Figure 7, pp. 18–19, on a 27-billion model, for selected gates. "Only Alexander the Great could tame the horse" is the start of their sentence. In the figure, the gate is strong at "the", "Great" and "way" and pale at "could tame". It's also strong in places with no obvious phrase ("Only", the second "the"). Footnote 2, p. 18: the authors selected the gates shown. Our eight shades are read off the figure by eye |
| New phrases: a pale row, the gate shut | Phrases are hashed, so many share a row and something always comes back; the gate can turn it down (sections 2.2 and 2.3) |
| Floors kept busy otherwise | Section 1, p. 2: a multi-token name "requires consuming multiple early layers". Their argument |
| 57 → 60 percent, same size | Table 1, p. 9: MMLU 57.4 and 60.4, both 26.7 billion weights and 3.8 active, 262 billion tokens; 72 experts to choose from became 55. One training run each, as far as we can tell. Every line of Table 1 is better, some by very little; the puzzles of BBH go from 50.9 to 55.9. Loss on their own held-out text 1.634 and 1.622 |
| 29 percent of TriviaQA with the table off (description) | Section 6.3, p. 17. The authors warn that switching it off afterwards adds noise |
| Alibaba | [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B): "plus 20B n-gram embedding", pairs and triples at layer 2. Page of 3 December 2026 |
| Tencent | [Hy4.1-flash](https://huggingface.co/tencent/Hy4.1-flash): "learned bigram and trigram representations", 63.5B. December 2026 |

**Measured by whom:** by DeepSeek with Peking University, on small models. The V4.1 report has no test with and without the table that we could find, and neither do the pages of Qwen4 and Hy4.1. We found no outside comparison. Raschka's gallery also lists Meituan's LongCat-2.5 (about 135B), which its model page doesn't mention, so we leave it out.

## Closed models
| Claim | Source |
|---|---|
| The quotation | OpenAI 2023, [arXiv:2303.08774](https://arxiv.org/abs/2303.08774), p. 2: "this report contains no further details about the architecture (including model size), hardware, training compute, dataset construction, training method, or similar" |
| Google: a mixture of experts, no size | Newest card: Gemini Helium, 18 December 2026. It refers back to Hydrogen, that to Carbon, that to the [Gemini 4 Argon model card](https://deepmind.google/models/model-cards/gemini-4-argon/), October 2026: "a large scale sparse mixture-of-experts (MoE) transformer-based model". No numbers of weights, experts or layers |
| Anthropic: neither floors nor weights | System card for Claude Opus 5.6 and Sonnet 5.6, 21 December 2026, searched in full text |
| OpenAI: neither floors nor weights | [GPT-6.2 system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), 17 November 2026: searched by our auditor, no size and no number of layers |

## How far behind
Epoch AI, [data insight of 29 May 2026](https://epoch.ai/data-insights/open-closed-eci-gap): since January 2026, the most capable open-weight models trail by about four months on average, on the Epoch Capabilities Index. It predates K3, and we found no later figure for the best open models. Epoch's own text gives both figures: four months if the open model scores at least as high in 5 percent or more of the resampled scores, six if its score has to be strictly higher. It adds that the true gap may be larger. K3's own statement: abstract, "still trails the most powerful proprietary models, namely Claude Fable 5 and GPT-5.6 Sol". Figure 1 on p. 1 has the exams.

## The new line
[Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), page created 2 November 2026: 93 layers, 896 experts, 16 chosen, "69 KDA + 24 Gated DSA", "DSA Index Top-K 2048", and the note "we replace the full-attention Gated MLA layers with Gated DeepSeek Sparse Attention (Gated DSA) layers". The film says "a new line"; there are really three about the index. We show the new line at the foot of our seven, not at its place on the page. The scout and the 2,048: 10.6. (10.7 no longer mentions the scout, so the puzzle is fresh.)

## The last climb
Strangers on one trip: 10.2. Guesses in pencil: 10.4; K3 has its own draft model (section 4.1.4, p. 14). The rest is from above. "Nearly everything here is about the door" isn't said, since the river (10.10) and the phrase table are about quality.

## The exam at the end
The question of 11.1, word for word: MMLU, virology, test set ([`cais/mmlu`](https://huggingface.co/datasets/cais/mmlu)). We tick nothing and leave the key face down, because the point of 11.1 is that the key is wrong.

## Illustrations
What glows inside the towers (their orders of floors are real), the fading words in the suitcases, the stream of pages, the wall of notes, the shares of the gold beams, the small bars of the report's page, the dots of the two rows of models. The bars 57 and 60, the sheet, the slab beside GPT-3's map and the quotations are not.

## Corrections to the curriculum entry
- "In only some layers, or in none": right. K3 keeps attention over everything on 24 of 93 floors, and since November on none, because even those choose.
- "Huge look-up tables of n-grams": they hold learned vectors, not counts, and several phrases share a row.
- "What the closed labs don't disclose": Google does disclose that its model is a mixture of experts.
- "Recipes differ more than they did in 2025": we only say that they differ.

## Not verified
- The words for the river were compared with 10.10's script of 27 December 2026 ("adds up the streams of twelve floors at a time, and looks back at those sums").
- Pronunciations: KDA, MLA, DSA, Olmo, Moonshot, Epoch.
