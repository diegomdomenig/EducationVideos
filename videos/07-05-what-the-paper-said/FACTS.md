# 7.5 · Facts

Read on 2026-12-26. No network was trained or run by us.

**What was opened.** arXiv:2501.12948 version 1 (22 January 2025, 22 pages) and version 2 (4 January 2026, 86 pages), both as PDFs and compared with each other. The *Nature* paper (published 17 September 2025; 645, 633–638) in the full text at Europe PMC (PMC12443585): main text, Methods and Extended Data captions. Page numbers are those of the arXiv PDFs.

The *Nature* [supplement](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41586-025-09422-z/MediaObjects/41586_2025_9422_MOESM1_ESM.pdf) and [peer review file](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41586-025-09422-z/MediaObjects/41586_2025_9422_MOESM2_ESM.pdf) were opened, too, and the passages used here were read, not every page. Page numbers for "v2" and for the peer review file ("P") are those of the PDFs.

**What couldn't be opened.** Bloomberg's article (headline only, never named on screen), and nature.com's own page of the paper.

## Corrections to the curriculum entry

- **"It cost $294,000. That covers only the RL stage."** It covers R1-Zero's RL ($202K), making SFT data ($10K) and training R1 ($82K). It leaves out the base model, earlier experiments, salaries and hardware.
- **The figure in the news on 27 January was another one, $5.6 million**, and it comes from the V3 report of December 2024. The R1 preprint contains no price at all.
- **"71.0% in the preprint and 77.9% in *Nature*":** right, and the figures show why. The preprint's curve ends at step 8,400, the later one goes on to 10,000 (training: 10,400 steps), and all 35 points up to there match to within 0.002. "The preprint" has to mean version 1, since version 2 also says 77.9%.
- **"Self-reflection emerged from RL. Later work found it already present in base models":** both are partly right. R1-Zero does it more often than its base (Liu et al.), and the word "wait" was nearly absent early in training (version 2, appendix C.2).
- **New, not in the entry:** the length limit was doubled at step 8,200, and the authors put the jump in score and length down to that. The preprint didn't mention it. Referee 2 asked about it.
- **"A week earlier":** the model and the report came out on 20 January 2025 on GitHub, the arXiv version on 22 January.
- **Key picture:** the two columns of text are replaced by threads, pages and the tower.

## The headlines

| In the script | Source |
|---|---|
| Nearly $600 billion, 27 January 2025 | Bloomberg's headline, "Nvidia's $589 Billion DeepSeek Rout Is Largest in Market History" ([link](https://www.bloomberg.com/news/articles/2025-01-27/asml-sinks-as-china-ai-startup-triggers-panic-in-tech-stocks)), **headline only**: seen in search results, the page is closed to us. It is the source of the 589 tiles that fall in the picture. TechCrunch, opened, and the only source named on screen: "Nvidia lost nearly $600 billion off of its market cap", down 16.9% ([link](https://techcrunch.com/2025/01/27/nvidia-drops-600bn-off-its-market-cap-amid-the-rise-of-deepseek)) |
| The wall of about 3,500 tiles | our arithmetic: 589 / 0.169 ≈ 3,490 billion |
| DeepSeek as the trigger | the same two reports; the voice says "by most accounts" |
| "it spent only $5.6 million developing its model" | AFP article, carried by Fortune, 27 January 2025 ([link](https://fortune.com/2025/01/27/deepseek-crisis-american-ai-companies-nvidia-500-billion-stock-landslide/)). A phrase from the article, not its headline; the article names neither R1 nor V3. Wording confirmed through a page reader, not seen on the page itself |
| "Developers caught DeepSeek R1 having an 'aha moment' on its own during training" | BGR, Chris Smith, 27 January 2025 ([link](https://bgr.com/tech/developers-caught-deepseek-r1-having-an-aha-moment-on-its-own-during-training)). The article says that it was an intermediate version |
| "China's DeepSeek says its hit AI model cost just $294,000 to train" | Reuters, 18 September 2025, as syndicated, e.g. by [CTV News](https://www.ctvnews.ca/business/article/chinas-deepseek-says-its-hit-ai-model-cost-just-us294000-to-train/) (there "US$294,000"). Only the headline was opened, not the article |
| The paper came out a week before | [DeepSeek, 20 January 2025](https://api-docs.deepseek.com/news/news250120): "DeepSeek-R1 Release", with the report |
| Peer review (description, background) | [*Scientific American*](https://www.scientificamerican.com/article/secrets-of-chinese-ai-model-deepseek-revealed-in-landmark-paper/), from *Nature*'s news team: "In response to peer-review comments, the DeepSeek team reduced anthropomorphizing in its descriptions". It also gives the $294,000 with the $6 million "or so" for the base model |

## DeepSeek-R1, [arXiv:2501.12948](https://arxiv.org/abs/2501.12948) and [*Nature*](https://doi.org/10.1038/s41586-025-09422-z)

v1 and v2 are the arXiv versions, N is *Nature*.

| In the script | Source |
|---|---|
| 22 pages | v1 |
| Base model V3; no supervised examples | v1 §2.2, p. 5; N, "DeepSeek-R1-Zero" |
| 16 answers per problem, rule-based check, reward for the format, both with the same weight | N, Methods, "Training details of DeepSeek-R1-Zero" and "Rule-based rewards" |
| 15.6% to 71.0% on AIME 2024 | v1 §2.2.4, p. 6; Figure 2, p. 7 |
| 77.9% | v2 §2.3, p. 4; N, main text and Table 2 |
| About 550 to nearly 10,000 tokens | **read off** Figure 3 of v1 (p. 8) and Figure 1b of v2 (p. 4), smoothed line: 546 at the start, 9,789 at step 8,381. An average over training problems |
| No price in the paper | v1, whole text searched for dollars, GPUs and costs: one mention, of saving "training costs" with GRPO (§2.2.1) |
| "Wait, wait. Wait. That's an aha moment I can flag here." | v1 Table 3, p. 9 ("an intermediate version") |
| An aha moment for the authors | v1 Table 3: "This is also an aha moment for us" |
| Limit 32,768, then 65,536 tokens at step 8,200 | N, Methods: "As a result, both the performance and response length of DeepSeek-R1-Zero exhibit a substantial jump at the 8.2k step"; v2, p. 3, has "a significant jump" |
| "On its own" is also in the paper | v1 §2.2.4, p. 8: "not the result of external adjustments"; N: "driven only by intrinsic adaptation rather than external modifications" |
| "Wait" | v2 appendix C.2, p. 38, and Figure 9b, p. 39: "nearly absent during early training, showed occasional usage between steps 4000-7000, and then exhibited significant spikes after step 8000". Read off the figure: 126 at step 7,800, 887 at 8,200, 1,500 at 8,600. The authors call this rise the aha moment: "characterized by a sudden increase in the use of the word 'wait'" (v2 p. 5). **That it falls together with the lifted limit is our observation**, and the voice says that it may be a coincidence |
| A referee asked about the step | P p. 4, Referee 2: "A large jump in performance is observed at around 8.2k steps, does this correspond to a change in configuration such as max sequence length…". Answer, p. 29: "We change the max sequence length from 32k to 64k" |
| A referee asked for the cost | P p. 10, Referee 6: "including cost of RL and all the stages of R1-zero and R1, distillation, etc." Answer, p. 37 |
| A referee asked about the base model | P pp. 5-6, Referee 3: "a bit misleading as it makes it look like the base model of R1 never had access to reasoning trace data". Answer, p. 32: "We acknowledge that the base model has been trained on a sufficient amount of reasoning trace data" |
| The base model rarely keeps up a long train of thought | P p. 31: "the base model rarely sample long chain-of-thought reasoning traces consistently, a capability that becomes prominent after RL training" |
| Told to think first | v1 Table 1, p. 6: "The assistant first thinks about the reasoning process in the mind and then provides the user with the answer" |
| R1's second round starts from V3 again | v1 §2.3.3, p. 11 |
| A limit on the branches | v1 p. 16: "maximum extension limit for each node", "stuck in local optima" |
| 5 to 7 times as many reflective words (description) | v2 p. 38 |
| Base model has read worked reasoning | v2 appendix A.1, p. 13: "exposed to a significant volume of reasoning trace data" |
| $294K = $202K + $10K + $82K; 64×8 H800, 198 hours, about 80 hours | v2 appendix B.4.4, p. 35; Table 7, p. 37. 512 × 198 × 2 = $202,752 |
| Mixes Chinese and English, hard to read | N, introduction; v1 p. 9 |
| R1's stages: thousands of examples, RL, about 800,000 examples (600,000 reasoning, 200,000 others), RL with reward models | v1 §2.3, pp. 9–11 |
| Unsuccessful attempts | v1 §4.2, pp. 15–16; v2 appendix G.2, pp. 63–64; not in *Nature*'s main text. "this does not imply that these approaches are incapable of developing effective reasoning models"; a model-based step grader "inevitably leads to reward hacking"; "unlike chess, where the search space is relatively well-defined, token generation presents an exponentially larger search space" |
| "A few dozen moves", "many thousands of tokens" | general knowledge, not in the paper |
| Small models | v2 appendix G.1, p. 62: a 7B dense and a 16B mixture-of-experts model "consistently failed to yield meaningful improvements when evaluated on the AIME benchmark"; "a tendency toward repetition" |
| A later 7B run | v2 Table 17, p. 62: Qwen2-Math-7B-Zero 22.3%, Instruct 7.9% on AIME 2024; the voice says that it improved, the picture shows both. The same appendix has a 32-billion model that worked |
| R1 79.8%, o1 79.2% (description) | v1 Table 4, p. 13; o1's from OpenAI's report |

## Other papers

| In the script | Source |
|---|---|
| $5.576 million; 2.788 million H800 hours at $2; what's left out | DeepSeek-V3, [arXiv:2412.19437](https://arxiv.org/abs/2412.19437), first submitted 27 December 2024, §1, p. 5: "excluding the costs associated with prior research and ablation experiments on architectures, algorithms, or data" |
| About nineteen times | 5.576 / 0.294 = 18.97 |
| The base model checks itself; 500 problems | Liu et al., [arXiv:2503.20783](https://arxiv.org/abs/2503.20783) (26 March 2025), §2.3, p. 4: "DeepSeek-V3-Base also generates a decent amount of self-reflections". "self-reflection behaviors occur more frequently in R1-Zero"; "not positively correlated with higher accuracy" is only in the later arXiv version. "Wait, I'm overthinking. Let's try again.", from DeepSeek-V3-Base: Figure 4 of version 1. Keywords: appendix D, pp. 15–16 |
| Kimi k1.5: 77.5%, another algorithm, the same week | [arXiv:2501.12599](https://arxiv.org/abs/2501.12599), 22 January 2025, abstract and p. 2: a variant of mirror descent, without tree search, value functions or process reward models |
| Tülu 3: PPO on verifiable rewards (description) | [arXiv:2411.15124](https://arxiv.org/abs/2411.15124), 22 November 2024, §6: "We then train against this reward using PPO." |

What many people believed about o1 comes from the entry for 7.4, whose script has the sources. The random rewards are 7.7's (Shao et al., arXiv:2506.10947); nothing is said about the outcome.

## Data and simulated parts

- `data/aime.csv`, `data/length.csv`, `data/wait.csv`: read out of the vector figures of arXiv version 2 with `experiments/read_figures.py`. Accuracy to about 0.002, the highest point is 0.777 against 77.9% in the text. For the comparison of the two versions, each of the 35 points up to step 8,400 was looked up in the pixels of v1's Figure 2, and all lie within 0.002.
- **Illustration:** single answers under the ceiling and how many of them are cut off, the sixteen answers, the page in two languages, which of the 500 problems light up, the trains of thought, the tree and the fans, the uncounted blocks, and the tower (2.1's picture of a transformer, not V3's plan).
- **To scale:** the ceiling against the average length, the cost layers (1 to 19), the tiles of Nvidia's loss.
