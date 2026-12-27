# 9.3 · Facts

Read on 2026-12-26. Page numbers are those of the arXiv PDFs. The papers were read in the passages used, not from end to end. No model was trained or run, and no dataset was downloaded.

## Ours (tag "illustration")

The shop, its four pages, the question, the arrows, the field, its clumps, the falling dots and the eight pairs are invented. So are the two pictures of a search in sections 8 and 10 ("Can I bring my dog?", "The handbook doesn't say").

| In the script | Check, by [`experiments/shop.py`](experiments/shop.py), results in [`data/shop.json`](data/shop.json) |
|---|---|
| Six of seven words, and none | "How do I get my money back?" shares how, do, I, get, my, back with "Lost badge", and nothing with "Refunds". The full texts of the pages are in the script file; the pictures must use them word for word |
| Scores 7 and 1, also −1 and −7 | question (2, 1); refunds (3, 1), badge (−1, 3), opening hours (1, −3), parking (−3, −1). All four pages have length √10, so the order by score is the order by distance |
| One chance in eight, three bricks | log₂ 8 = 3 |
| From three bricks to 0.2 | [`experiments/race.py`](experiments/race.py): 8 questions and 8 pages as 16 free dots, starting almost on one point (3.0 bits), going downhill on the surprise at the right page. 0.70 bits after 200 steps, 0.194 after 900, when the pairs sit evenly round a circle. The size of the circle is our choice |
| 8 and 87 percent, 3.7 bricks | same script, a random arrangement before the race |
| Scores that shift together (section 8) | chances of eight scores don't change when the same amount is added to all: a property of softmax. That a limit is hard to set for this reason is **our argument** |

| In the script | Check, by [`experiments/roads.py`](experiments/roads.py), results in [`data/roads.json`](data/roads.json), about 5 seconds |
|---|---|
| Maps with 20,000, 1,633, 135 and 11 dots | one in twelve goes up a map, drawn with a fixed seed |
| About 50 dots looked at | median of 2,000 searches: 49; nine in ten look at 60 or fewer; the nearest was found every time. The dive shows one of them, 59 dots |
| Side streets only (description) | median 306 dots and 105 steps; nearest found in 85.2% |
| Limits | two dimensions, invented clumps, questions asked close to existing dots, each map built in one go. The comparison isn't quite even: with maps, the bottom map is searched with a list of 10 candidates, and on the bottom map alone the search goes straight downhill. So the numbers belong to our field and to nothing else |

## Karpukhin et al., *Dense Passage Retrieval* ([2004.04906](https://arxiv.org/abs/2004.04906))

| In the script | Source |
|---|---|
| Two BERTs, one arrow of 768 numbers per text, dot product | p. 3, section 3.1. The script says "BERT" and leaves "two" to the description |
| The race (each question against all passages of the batch) | p. 3, equation 2 and "In-batch negatives" |
| About 59,000 pairs | Table 1, p. 4: 58,880 for Natural Questions; "59k", p. 6 |
| 21,015,324 passages of 100 words | p. 4, section 4.1 |
| Real questions typed into Google | p. 4: "mined from real Google search queries" |
| 59 against 78 | Table 2, p. 5: top-20, BM25 59.1, DPR 78.4, trained on Natural Questions alone, test set |
| Five tests, one lost | same table: TriviaQA 66.9 and 79.4, WebQuestions 55.0 and 73.2, TREC 70.9 and 79.8, SQuAD 68.8 and 63.2. Their explanation for SQuAD: annotators wrote the questions after seeing the passage |
| 128 questions at a time, one extra hard page | p. 5 |
| British Cycling, Irish Sea, Thoros of Myr, Pål Sverre Hagen | Table 7, p. 13. BM25's passage for Thoros names the actor, Paul Kaye |
| A rare name can get lost | p. 12: DPR "might lack sufficient capacity to represent salient phrases which appear rarely". A conjecture, and the script says "suspect". That "Thor" and "Thoros" were mixed up is only what the picture hints at |
| Nearly a thousand questions a second | p. 7, section 5.4: 995.0 a second, top 100 passages, on one server; footnote 10: with an HNSW index, 512 neighbours per dot, search depth 128. The paper compares it with 23.7 a second per thread for keyword search, which isn't a like-for-like comparison, so we leave that out |
| Merging both lists | p. 5: BM25 + DPR helps in some cases, not in all. "A common answer" is general practice; no single source |

## Other papers

| In the script | Source |
|---|---|
| Maps and motorways | Malkov & Yashunin, [1603.09320](https://arxiv.org/abs/1603.09320), pp. 2–5, Figure 1. The image of roads comes from the curriculum, not from the paper. Random level with exponentially falling chance, p. 3; joining in different directions, Algorithm 4, p. 5; "allowing a small number of errors", p. 1 |
| Collapse happens in practice | Chen & He, [2011.10566](https://arxiv.org/abs/2011.10566), section 4.1: without stop-gradient, "the optimizer quickly finds a degenerated solution"; all outputs collapse to one vector. Pictures, not text |
| 23, 8 and 68, then 58, 30 and 12 | Joren et al., [2411.06037](https://arxiv.org/abs/2411.06037) v3 (ICLR 2025), Figure 6, p. 18, HotpotQA, 500 questions, Gemini 1.5 Pro: right 23.4 to 57.8, wrong 8.2 to 30.2, declined 68.4 to 12.0. "Not every model": GPT-4o wrong 25.8 to 24.8 |
| Newer ones seem better | LIT-RAGBench, [2603.06198](https://arxiv.org/abs/2603.06198), Table 2, abstention in English: GPT-5 .933, Claude Sonnet 4 .967. A different test, hence "seem" |
| Eighteen collections, one won | Thakur et al., [2104.08663](https://arxiv.org/abs/2104.08663), Table 2, p. 7, nDCG@10: DPR below BM25 on 17 of 18, above it on Natural Questions (.474 to .329). DPR here is the released version trained on several collections. All 36 values are on the cards. TAS-B −2.8% on average. The authors warn that such tests favour keyword search (section 6) |
| 17, 17, 33 and 43 percent (description only) | Magesh et al., [2405.20362](https://arxiv.org/abs/2405.20362), Figure 4, p. 14, right / incomplete or declined / false: Lexis+ 65/18/17, Westlaw 42/25/33, Practical Law 20/63/17, GPT-4 49/8/43 |
| RAG | Lewis et al., [2005.11401](https://arxiv.org/abs/2005.11401), pp. 1–4. That they coined the name is the usual account; not checked |

## Series

- 1.3: arrows, shadow, the tug, the cat and the ferret. 2.13: BERT, "good at reading", "we'll build on that in Part 9". 1.1: a brick is a halving. 6.7: exam-takers and the birthday. 9.1: hand and strip. 9.2: the loop, and its last question ("What if there are ten thousand?").
- Left for others: long contexts and what they do (9.4); pictures and text in one space, and the grid with its bright diagonal (13.1). We show the race as threads and bars instead.

## Changed from the curriculum entry

- Four chapters became one thread.
- "The right page never uses the word *money*": ours uses none of the question's words at all.
- "Plain keyword search is still hard to beat" is told with both sides: all five tests of the paper, and the eighteen collections of BEIR.
- That agents increasingly search in a loop is shown as a possibility. We have no count for "increasingly".

## Not checked

- The pronunciation of the names.
- Whether newer models repeat the results of Joren et al. in the same test.
