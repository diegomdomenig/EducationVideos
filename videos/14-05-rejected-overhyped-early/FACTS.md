# 14.5 · Facts

Read on 27 December 2026, papers as PDFs, web pages as text. **No language model was run or trained by us, and nothing was measured.** Status claims are as of that date.

## Corrections and choices against the curriculum entry

- **"A referee's verdict" is a printed line.** "This work is incremental and unlikely to have much impact" isn't a sentence that a referee is known to have written. It's the start of the official explanation of impact score 1 on the 2014 form: "1: This work is incremental and unlikely to have much impact even though it may be technically correct and well executed." There were two choices, 2 and 1. Sources: [NIPS 2014 reviewer instructions](https://nips.cc/Conferences/2014/PaperInformation/ReviewerInstructions), "Impact Score"; Cortes & Lawrence, appendix A.1, p. 14. Dean's post has the same words, including the "1:". **That the referees ticked it rather than wrote it is our inference**, and the voice says "it looks as if". The form also asked for reasons ("Please explain your evaluation and impact assessments"), and we found none of those. This is the turn of section 3.
- **Same conference, same year.** The distillation paper and the experiment both belong to NeurIPS 2014 (then NIPS). Whether that paper was among the 166 isn't public, and we don't suggest it.
- **"Two overlapping bell curves and a wobbling threshold"** became two dice, because they can be checked by hand and give the same result.
- **"It's now used everywhere"** became "several big labs use it to finish their models".
- **Mamba is on both lists** in the entry. That became the turn of section 7.
- **The LSTM is left out.** We know of its rejection only from secondary articles that quote a post by Jürgen Schmidhuber. The article named in the research notes doesn't mention it, and another refused our request.
- ELMo, MiniMax, mixture of experts and GRPO are left out for length.

## The two verdicts

| In the script | Source |
|---|---|
| Two out of three referees, rejected | Two supports come first. **The sentence itself is in the official form** ([NIPS 2014 reviewer instructions](https://nips.cc/Conferences/2014/PaperInformation/ReviewerInstructions), and Cortes & Lawrence, appendix A.1, p. 14). **The rejection is in a paper we read**, [arXiv:2506.19882](https://arxiv.org/abs/2506.19882), p. 18, citing co-author Oriol Vinyals (2019). The "two out of three" is from Jeff Dean, [post of 25 September 2019](https://x.com/jeffdean/status/1176906175666937856): "2/3 said "1: This work is incremental and unlikely to have much impact"". **X refused our request (HTTP 402). The words come from the title of the post in a search engine's results**, not from the page. The date is from the post's number and the research notes. "2/3" is read as two of three referees. It's an author's account |
| Distillation today | NVIDIA, [arXiv:2606.15007](https://arxiv.org/abs/2606.15007), abstract and section 3.3: "Multi-teacher On-Policy Distillation". Xiaomi, [arXiv:2606.30406](https://arxiv.org/abs/2606.30406), abstract: used in MiMo-V2-Flash. DeepSeek-V4, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348), introduction: "a single unified model is trained through on-policy distillation". An [overview at Hugging Face](https://huggingface.co/blog/sergiopaniego/distillation-2026), 8 July 2026, lists more (GLM-5, Qwen3); those we didn't check |
| The talk of the field since 2023 | Nathan Lambert, [*The Q\* hypothesis*](https://www.interconnects.ai/p/q-star), 24 November 2023, on tree search and step judges; Lightman et al. 2023; 7.4's FACTS on the guesses about o1. "The talk of the field" is our wording |
| "plays a crucial role" | Zeng et al., [arXiv:2412.14135](https://arxiv.org/abs/2412.14135), 18 December 2024, abstract: "Search plays a crucial role in generating high-quality solutions during both training and testing phases". Reward design, with judges of the process among the options, is "the guidance for both search and learning". So the quoted words are about the search, and so do the voice and the label |
| Same page | DeepSeek-R1, [arXiv:2501.12948v1](https://arxiv.org/abs/2501.12948v1), January 2025, p. 15: "distilling more powerful models into smaller ones yields excellent results"; right below it, section 4.2, "Unsuccessful Attempts", with "Process Reward Model (PRM)" and "Monte Carlo Tree Search (MCTS)" (runs on to p. 16) |
| Reasons: steps hard to define, more ways than on a board | Same section: "it is challenging to explicitly define a fine-grain step in general reasoning"; "unlike chess, where the search space is relatively well-defined, token generation presents an exponentially larger search space". Also: "this does not imply that these approaches are incapable of developing effective reasoning models" |

## The shelves

| In the script | Source |
|---|---|
| Distributed Shampoo turned down, later won a contest | Schaeffer et al., [arXiv:2506.19882](https://arxiv.org/abs/2506.19882), p. 18: "distributed Shampoo (Anil et al., 2020) was rejected at ICLR 2021 before later winning the AlgoPerf optimization track". So not by its authors' account; the voice's "one of its authors" belongs to the maps of words only. The win: AlgoPerf analysis, [arXiv:2502.15015](https://arxiv.org/abs/2502.15015), external tuning track, a team from Meta (seen in search results) |
| First word2vec paper turned down, 2013 | Tomas Mikolov, post of December 2023, full copy on [Hacker News](https://news.ycombinator.com/item?id=38654056): "the original word2vec paper was rejected at the first ICLR conference in 2013 (despite the acceptance rate of around 70%)". The prize went to the second paper |
| "As far as I could find", no leading model without tokens | [Bolmo](https://allenai.org/blog/bolmo), Ai2, December 2025, 1 and 7 billion weights; Aleph Alpha, [arXiv:2603.15953](https://arxiv.org/abs/2603.15953), March 2026. Seen in search results, not read. Two searches and [`research/architecture.md`](../../research/architecture.md) found no leading model that works this way. An absence of findings, not a proof |
| 72% and 78% | Lightman et al., [arXiv:2305.20050](https://arxiv.org/abs/2305.20050), table on p. 7: 72.4 (outcome), 78.2 (process), 69.6 (majority vote), best of 1,860 tries, part of the MATH test |
| Searching ahead and Go | General knowledge: AlphaGo, 2016 |

## The experiment

| In the script | Source |
|---|---|
| Chairs of the programme, a tenth at random, two committees, 166 | Cortes & Lawrence, [arXiv:2109.09774](https://arxiv.org/abs/2109.09774), section 2, p. 2: 1,678 submissions, 170 drawn, 166 completed. Accepted if either committee would have |
| 22, 22, 21, 101 | Same, Table 1, p. 3. Committee 1 accepted 43, committee 2 accepted 44. Disagreement 43 of 166 = 25.9%. **The text on p. 2 says "25.0%", which doesn't fit its own table**; the 2021 blog post has 25.9% |
| Half | 22 of 43 = 51%, 22 of 44 = 50%. Uncertainty: 38 to 62% or 64%, depending on the page (pp. 6 and 10) |
| A lottery would give a quarter | The share accepted: 26% here, 23.5% usually (p. 3) |
| 2021: five times as many, again half | Beygelzimer et al., [arXiv:2306.03262](https://arxiv.org/abs/2306.03262), and the [NeurIPS blog](https://blog.neurips.cc/2021/12/08/the-neurips-2021-consistency-experiment/): 882 papers, 203 inconsistent (23.0%), 50.6% of accepted papers turned down by the other committee |
| The same mixture | Cortes & Lawrence, section 4.1, p. 5: about half of a calibrated score is "opinion that is particular to that reviewer". Shared part 1.28, own part 1.27. The correlation between committees was 0.55 ± 0.065. That's for single referees. With three of them, the authors' simulation gives 61 to 63% coming back (pp. 5, 6, 10) |
| Citations | Same: accepted papers (414), 0.051 ± 0.049, not significant (p. 7); impact mark, 0.16 (p. 8), and 0.27 ± 0.075 between the two committees (p. 8), which is the voice's "often didn't agree"; rejected papers (680 found of 1,264), 0.22 ± 0.038 (p. 11). Their summary: "good for identifying poor papers, but poor for identifying good papers" (p. 1). The most cited rejected paper has more citations than all but two of the accepted ones (p. 10). They don't name it, and neither do we |
| Agreeing isn't being right | Same, section 5.1, pp. 6–7 |
| Later work | Arbuzov et al., [arXiv:2611.40199](https://arxiv.org/abs/2611.40199), 30 November 2026, abstract and Table 1: ICLR 2023 to 2027, 4,833 to 40,458 papers, 47.0% in a simulated rerun of 2027. A model, not a second committee; a preprint |

**What the experiment shows:** how far a decision hangs on who judges. **What it doesn't:** which committee was right, or how the same people would do in another field.

## Mamba, and the third fate

- Turned down by ICLR 2024: OpenReview showed only a browser check, which we didn't try to pass. So secondhand: [Tencent Cloud's developer site](https://cloud.tencent.com/developer/article/2391175) reports marks of 8, 8, 6 and 3 and a decision that named missing Long Range Arena results and the reliance on perplexity. A post by Wenhu Chen, seen in search results, also says that it was rejected. No review is quoted in the film. **The marks and the decision rest on that one report**, so the voice says "according to one report", the corner says "one press report", and the numbers aren't shown. That two of four liked it a lot is our reading of the two eights.
- "Will it replace the transformer?" is our wording and tagged so. That it was discussed as a successor: [`research/state_of_field.md`](../../research/state_of_field.md), section 2. For 2026, VentureBeat's headline of 17 March says that Mamba 3 "arrives to surpass Transformer architecture", and the same article says that the industry is "absorbing" it.
- 48 Mamba floors and 12 with attention: Nemotron 3 Ultra, taken over from 10.7's FACTS. Finished with distillation: abstract and section 3.3. The version read is dated 14 October 2026.
- Step judges again, for agents: Zhang, [arXiv:2604.09459](https://arxiv.org/abs/2604.09459), a survey up to 31 July 2026. It lists many papers, some with tree search. We found no report by a leading lab that says it trains this way.
- **Interpretation, ours:** that being absorbed happens to a lot of good ideas ("I suspect", with the film's own caveat about what we get to hear of); that the word table at the start of every language model is the word map's heir (Bengio et al. had learned word vectors inside a language model in 2003, so it isn't word2vec's child alone); and that step judges had to wait for long tasks.

## Illustrations (ours)

[`experiments/two_juries.py`](experiments/two_juries.py), [`data/two_juries.json`](data/two_juries.json). One shared die, one die per jury, a ribbon from nine upwards. The line at nine is our choice, because it gives about a quarter.

- **By hand.** Goodness 3, 4, 5, 6 needs at least 6, 5, 4, 3 from the jury, so 1, 2, 3, 4 faces of six. One jury: (1 + 2 + 3 + 4) / 36 = 10/36 = 60/216. Both: (1² + 2² + 3² + 4²) / 216 = 30/216. So **30/60 = one half, exactly**.
- For 166 on average: 46.1 ribbons per jury, 23.1 from both, 46.1 disagreements, 96.8 from neither. Real: 43 and 44, 22, 43, 101. On screen the four fields are rounded to 23, 23, 23 and 97. In 95 of 100 simulated shows of 166, between 36 and 64 percent come back.
- **The tray of section 6:** 6 × 6 cases, one jury. Ribbons 1 + 2 + 3 + 4 = 10, four of them on sixes. Left over 26, two of them sixes: 1 in 13. The script prints it. Without a ribbon from either jury it would be 4 of 126, or 2 in 63.
- **Sixes:** turned away 2 times in 6. Of 156 cases in 216 without a ribbon, 12 are sixes: 1 in 13. Among all, 1 in 6; among those with a ribbon, 24 of 60, 2 in 5.
- The show drawn in the film is the first simulated one with exactly the rounded average counts, so it's typical by choice.
- The second vault, the dots of flour, the form's layout and the footage of the juries are drawings. How many real papers got the mark 1 isn't published, as far as we found, so the film doesn't say.
- **Limits:** quality isn't one number, real referees talk to each other, and a referee's own view isn't only luck. Cortes and Lawrence warn against removing it (p. 1).

## Check again in the week of publishing

Leading models without a tokeniser; step judges or tree search in a leading lab's report; pure Mamba models at large scale; the names on the distillation label.
