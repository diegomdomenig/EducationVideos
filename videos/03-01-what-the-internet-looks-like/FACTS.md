# 3.1 · Facts

Papers were read as arXiv PDFs on 2026-12-26. Page numbers are those of the PDF. Nothing was trained, and no dataset was downloaded.

## Papers and pages

| Claim | Source |
|---|---|
| An old snapshot was cleaned against all others, and the text that was kept trained a worse model than the text that was removed | Penedo et al., *FineWeb*, [arXiv:2406.17557](https://arxiv.org/abs/2406.17557), §3.4, p. 5 and Figure 4: "the data from it that was kept (10% of the original data) was actually of worse quality than the 90% of data that was removed." Snapshot 2013-48. Kept: about 31 billion tokens. Removed: about 460 billion, which were first cleared of their own copies, leaving 171 billion. Both models read the same amount |
| The two curves of section 1 | Same, Figure 4. Average score on eight tests, over just under 30 billion training tokens. By eye, both start near 33%; the bin's curve is ahead from about 2 billion tokens on, it ends near 42.4%, and the kept one ends near 40.5%. Copy the shape from the figure, and label it "after Figure 4" |
| They expected the step to help | Same, p. 5: "This challenged our initial assumption that global deduplication would inevitably result in higher benchmark scores." |
| Newest snapshot first, then back in time | Same, p. 5: "starting with the most recent snapshot (2023-50, at the time the experiment was run) and proceeding chronologically until we reached the oldest snapshot" |
| What the kept pile looked like | Same, p. 5: "originally kept data contains more ads, incoherent lists of keywords and generally badly formatted text than originally removed data" |
| Cleaning everything at once was hardly better than leaving all copies in | Same, p. 5: "showed little improvement over a model trained on the non-deduplicated data", and Figures 3 and 5 |
| Each snapshot by itself made a better model, with equal amounts of text read | Same, p. 6, Figure 5: both curves run to about 350 billion tokens. Read by eye. That it also keeps more text (20 trillion tokens against 4, p. 5) isn't the cause here, so the script leaves it out |
| The team's own guess | Same, pp. 5–6: clearing very large groups of copies helps, and clearing small ones, below about a hundred, can hurt |
| A copy means at least about 75% the same; one random page per group is kept | Same, p. 5 and Appendix E.1, p. 21 |
| 96 snapshots, 2013 to 2024 | Same, p. 1 and the data card in the appendix, p. 18. The experiment ran when 2023-50 was the newest, so the script says "more than ninety" and "ten years" |
| Twins that differ only in their data; over 70 models | Same, §3.1, p. 3: "identical apart from the data they were trained on"; "we trained over 70 models". 1.71 billion parameters, two models per version of the data |
| Common Crawl's December 2026 crawl: 2.36 billion pages, 1 to 14 December | [Common Crawl blog](https://commoncrawl.org/blog/december-2026-crawl-archive-now-available), 18 December 2026. Non-profit: its [FAQ](https://commoncrawl.org/faq) |
| The wall: 252.6 → 38.8 → 9.7 billion documents | Olmo 3, [arXiv:2512.13961](https://arxiv.org/abs/2512.13961), §3.4.1, pp. 15–16. Rules remove 84.6%; removing copies takes 38.7 billion down to 9.7 billion |
| Olmo 3's rules | Same, p. 15: blocked addresses, too short or too long, too many symbols, internal repetition, spam phrases, English only, then sentence-level rules |
| "About a hundred crawls" for Olmo 3 | Same, §3.4.1: 104 crawls |
| Best pages put back, up to seven times | Same, §3.4.4, pp. 19–20, Figure 10, "Example of quality-aware upsampling": the bottom 40% is dropped and the top 5% is used 7 times |
| Copies as a sign of quality | Same, p. 15: "duplicate count serves as a weak signal of data quality, with higher duplicate counts indicating higher quality", citing Fang et al. |
| More science and software than in the web, settled with small models | Same, §3.4.4, pp. 17–19, Figure 9: "dramatically upweights STEM domains" |
| Mid-training: 100 billion tokens after up to 5.9 trillion | Same, §2.1, p. 4, and §3.5, pp. 20–21, Table 5. The mix holds maths, code, questions with answers, instructions and worked reasoning, but also about 22% good web pages and 5% scientific PDFs |
| The judge: counts single words and pairs of words | Li et al., *DataComp-LM*, [arXiv:2406.11794](https://arxiv.org/abs/2406.11794), p. 3 ("a simple bigram classifier") and Appendix J, p. 48 |
| Its good examples | Same, §4.4, p. 8, and Appendix J, pp. 48–49: OpenHermes 2.5 (instructions with answers) and high-scoring answers from r/ExplainLikeImFive, 200,000 in all, 100,000 of them from OpenHermes. Its other examples were a random sample of an already cleaned web collection |
| It kept the top tenth | Same, p. 9, Table 5 |
| Sixteen judges, about 500 pages, 71% agreement | Same, Appendix N, pp. 65–67: "16 English-speaking AI graduate students and professors", three marks per page, "average inter-annotator agreement is 71%" |
| Agreeing with people didn't make a better judge | Same, p. 66, Figure 9: the filter with about 82% agreement (ROC-AUC) led to a score of about 28.5%, while several with about 73% led to more than 31% |
| One 61-word sentence, 61,036 times | Lee et al., [arXiv:2107.06499](https://arxiv.org/abs/2107.06499), p. 1, in the collection C4. The footnote gives the sentence, which is about wedding decorations |
| Ten times less recited text | Same, p. 1: over 1% of what the model wrote unprompted was copied, and removing copies reduced that by a factor of ten |
| Large groups of copies are mostly made by programs | Same, §5.2, p. 6: "much of the text identified as near-duplicated is computer-generated" |
| In a well-filtered collection, pages with many copies tend to be better | Fang et al., [arXiv:2503.07879](https://arxiv.org/abs/2503.07879), §4, p. 6, Table 2: "documents in DCLM-baseline with high duplicate count are likely to be of higher quality". Table 2 also shows that keeping whole groups of copies did worst, so many copies are a sign of quality, not a benefit |

## Our own arithmetic

- 2.36 billion seconds = 74.8 years.
- 38.8 / 252.6 = 15.4%. 9.7 / 252.6 = 3.8%.
- 100 billion / 5.9 trillion = 1.7%.

## Illustrations. Label them on screen

- All web pages, the bread page above all, and which years they turn up in. The advert that is up for a week is invented too.
- The page of 2013 that nobody saw again, and how many pages have a thread, are invented. The rule itself is the paper's.
- The heights of the judge's scores and of the sliders.
- The bricks over the two texts, the red stretch in the recited line, the page tiles, the tiles that split into copies, the mixing desk.
- Which tiles of the wall go dark. Only the shares are real.

## Not checked, or assumed

- **Why the bin won.** The paper shows the result and describes the two piles. That pages survive because somebody keeps them up is our explanation. It follows from the rule that a page left over from 2013 has no near-copy in any later snapshot, but the link to quality is a tendency. The script says so. The authors' own guess is that clearing out huge groups of copies helps, and clearing out small ones, below about a hundred, can hurt (pp. 5–6).
- A crawler doesn't visit every page every time, so "never found again" isn't the same as "gone".
- "A tenth" is a share of text. The paper doesn't give page counts for it.
- The rules named in section 3 (length, repetition, symbols, language) are all in Olmo 3's list.
- The sixteen people who marked pages are only in the video description.
- What closed models do isn't known.
- "Ordinary" pages for the judge had already passed simple rules.

## For the voice and the picture

- Listen to "Olmo", "Hugging Face", "Reddit", and "sixty-one".
- The wedding sentence uses some words of the real one, shortened, and says so on screen.

## Changes to the curriculum entry

- **"Removing duplicates across the whole collection made models worse"** is too strong. It was about as good as leaving the copies in, and clearly worse than cleaning each snapshot by itself. What was worse was the text left over from the oldest snapshot, compared with the text thrown out of it.
- **The order of the pipeline** isn't fixed. Olmo 3 removes copies first and judges quality afterwards, and FineWeb removes copies before its later rules.
- **Added:** Olmo 3 does clear copies across the whole collection, then puts the best pages back on purpose.
- **The opening** is the bin experiment, and the ten pages follow as the second scene.
- **Source added:** Fang et al. 2025.
