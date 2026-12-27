# 10.2 · Facts

Read on 2026-12-27. Pages are those of the PDFs. The papers were read in the passages used, not from end to end. Web pages change, so check them again before publishing.

## Our toy (illustration)

Nothing was trained, run on a chip or timed. [`experiments/wall.py`](experiments/wall.py) counts trips and cells, and writes [`data/wall.json`](data/wall.json), from which every frame of the bus and the wall is drawn. We chose the wall (96 cells), the largest chat (24), the page (4), the shared instructions (4 words) and the lengths of the twenty questions and answers. All chats wait from the start; a question is read in the trip in which its chat gets on. With pages, two are kept free when a new chat gets on; nobody has to step aside in this example. The auditor shuffled the twenty 4,000 times: the order of the four versions held in 99.9% (medians 48, 31, 21, 16 trips), but in over half of the shuffles a paged version ran out of pages. With exactly the true length set aside and no gaps, it takes 22 trips, so most of the step from 29 to 19 comes from no longer reserving the maximum.

| | Bus | On and off | Pages | Shared page |
|---|---|---|---|---|
| Trips until all are done | 53 | 29 | 19 | 15 |
| Words per trip | 2.1 | 3.8 | 5.8 | 7.3 |
| Most on board (on the first trip) | 4 | 4 | 9 | 14 |
| Share of taken cells that hold notes, average | 46% | 49% | 89% | 85% |
| Average trip of a chat's last word | 27.7 | 15.7 | 9.8 | 7.1 |

| Sum | Check |
|---|---|
| First bus | replies of 3, 5, 12 and 2 words: 12 × 4 = 48 places, 22 write, 26 don't |
| The wall after the first trip | 8 + 7 + 10 + 9 = 34 cells of 96. Empty: 62, or 65% |
| Words read | 67 in the questions. With 4 more for each of 20 chats: 147. With the 4 only once: 71 |
| All answers | 110 words in every version (the program checks it) |

Our bus is kinder than the real one: at the start 35% of our reserved cells hold notes, against a fifth in the paper.

## Drawn, not measured

The seven hundred windows (704 in scene 7), the hundred in scene 2, the luggage of the crowd, the shares of colours on the drum of Atlas, the nine pieces in the second bar of scene 4 (their sums are the paper's), the long chat that comes back, and the tiles that pour in. The third bar's last 3.7% isn't split, because the paper prints no numbers for it. Also drawn: the heights of the four stacks in scene 3, and the passengers who change places in scene 8. "102 empty places" in scene 2 is counted in our example: 53 trips × 4 seats, minus the 110 words written.

## Orca

Yu et al., [*Orca*](https://www.usenix.org/conference/osdi22/presentation/yu), OSDI, July 2022. Seoul National University and FriendliAI.

| In the script | Source |
|---|---|
| Doors stay shut until all are done; it was the usual way | abstract; §3, C1 ("the engine maintains a batch of requests fixed until all requests in the batch finish"); §6.2: "the most common scheduling algorithm used by existing serving systems like Triton and TensorFlow Serving" |
| Chips want the same shape; weights together, looking back separately | §1 and §3, "selective batching". "Since the Attention operation is not associated with any model parameters, applying batching to Attention has no benefit of reducing the amount of GPU memory reads" |
| "Nearly thirty-seven times" | §6.2: 0.185 against 6.81 requests a second, 36.9×, 175B model, at a median of 190 ms per generated word. The baseline is NVIDIA's FasterTransformer with a scheduler that the authors wrote themselves. In Figure 10b, the 6.81 belongs to Orca with up to 32 on board, the baseline had at most 8 (Figure 9c shows no bars for it above 8, because it ran out of memory). With 8, Orca reaches roughly 3 (read off the figure by the auditor) |
| "Invented requests" | §6 "Scenarios": synthetic trace. §6.2: 32 to 512 tokens in, 1 to 128 out, both uniform; the models never stop by themselves |

The paper calls it iteration-level scheduling. "Continuous batching" came later.

## Paged attention

Kwon et al., [arXiv:2309.06180](https://arxiv.org/abs/2309.06180) v1, 12 September 2023 (SOSP 2023). Berkeley, with Stanford and San Diego.

| In the script | Source |
|---|---|
| 20.4% holds notes; 13.3% kept for later words; 57.3% never used; 8.9% gaps and other | p. 2, Figure 2, read from the drawing: "Orca (Max)", which reserves 2,048 tokens for each request |
| 38.2% with known lengths | the same, "Orca (Oracle)": 25.2% reserved for later, 36.6% gaps and other. The third version, reserving up to twice the true length: 26.8% |
| 96.3% | the same, vLLM |
| "Rebuilt a system" | p. 10: "Since Orca is not publicly available for use, we implement our own version of Orca" |
| "Between about two and eight times" | §6.2, p. 11, conversations from ShareGPT: request rates 1.7–2.7× those of Orca (Oracle) and 2.7–8× those of Orca (Max), "while maintaining similar latencies". The abstract says 2–4× against the state of the art. Up to 22× against FasterTransformer |
| One unbroken piece, longest length set aside | p. 2 and §3.1 |
| Most waste is less than one page | §4.3: "limits all the memory wastes for a request within one block" |
| Stepping aside, notes made again (description) | §4.5: the latest requests are preempted first; swapping to the CPU's memory or recomputing. The new notes are the same on paper |
| 16 tokens per page (description) | §7.2, p. 12 |

- **Where the gain vanishes:** with short texts and much memory (175B, Alpaca) the gap to Orca (Oracle) is small, because arithmetic becomes the limit (§6.2, Figure 12f).
- The percentages were measured with a 13B model on one A100 with 40 GB (p. 10, Figure 13). We take that to hold for Figure 2 as well, which only names §6.2.

## Pages in the 1960s

- The vLLM paper names virtual memory and paging as its model (abstract, §4.1).
- Atlas: Lavington, *The Manchester Mark I and Atlas: A Historical Perspective*, [CACM, January 1978](https://courses.cs.washington.edu/courses/cse550/21au/papers/CSE550.Atlas.pdf), as read by the auditor: project from 1956, first machine working in December 1962, up to 16 jobs at once. The aim was to automate transfers between a fast store and a slow drum, so that programmers saw one large store. Pages weren't invented against gaps, and we don't say so. Page size: 512 words ([lecture notes](https://www.cs.ucf.edu/courses/cop5611/spring05/item/ATLAS.pdf), p. 2).

## Shared beginnings

| In the script | Source |
|---|---|
| Notes depend only on the words before | 2.10, section 3. Zheng et al., *SGLang*, [arXiv:2312.07104](https://arxiv.org/abs/2312.07104) v2, §3: "KV cache computation depends only on prefix tokens" |
| A tree of shared beginnings | the same, "RadixAttention" |
| More than half already read | DeepSeek, [*Inference System Overview*](https://github.com/deepseek-ai/open-infra-index/blob/main/202502OpenSourceWeek/day_6_one_more_thing_deepseekV3R1_inference_system_overview.md): 608 billion input tokens in 24 hours, 27 to 28 February 2025, 342 billion (56.3%) from the cache on disk. Said by the company. It doesn't say which part comes from shared instructions and which from long chats |
| Seven companies (description) | Gu et al., [arXiv:2502.07776](https://arxiv.org/abs/2502.07776), abstract. As of early 2025; we don't know how it is now |

- SGLang's "up to 6.4×" isn't used. It's the best case among several baselines (Guidance, LMQL, vLLM 0.2.5) on tasks with much shared text, and part of it comes from other tricks (§6). For long chats with long answers "there is almost no speedup" (§6.2). In use at Chatbot Arena, 52.4% and 74.1% of the text was found again for two models (§6.2).

## Seven hundred people

DeepSeek, as above: each machine of 8 H800 chips writes about 14,800 tokens a second while decoding, at an average speed of 20 to 22 tokens a second. 14,800 / 21 = 705, **our division**, and the narrator says so. One decoding unit spans 18 such machines, 144 chips, so one "bus" holds about 12,700. Machines that read aren't counted; from the daily totals (168 billion tokens, 226.75 machines) it's about 400 for each machine. The model is a mixture of experts with compressed notes, so not all of the growth since the four-seat bus is due to this video's three ideas; section 1 says so.

## Prices and use

| In the script | Source |
|---|---|
| About thirteenfold every year, since 2023 | Emberson & Roodman, Epoch AI, [*The plunging price of thought*](https://epoch.ai/publications/the-plunging-price-of-thought), 22 September 2026 (updated on the 23rd): "has fallen about 47% per quarter since 2023, or 13× per year". Check: 0.53⁴ = 0.079, or 1/12.7 |
| **Held fixed** | a score on a test. Average over five: AIME (mock), Chess Puzzles, FrontierMath 1–3, GPQA Diamond, Mystery Game Puzzles. Always the cheapest model that reaches the score. Cost of the whole run, with all tokens written, not the price of a token |
| How sure | other ways of averaging give 42.9 to 58.0% a quarter; "they should not be read as exact". Training for the tests may flatter it |
| 75 times and about 5 times a year (description) | the same, for a level just reached and two years later (32% a quarter, 4.7×) |
| No split of the causes | the report names competition and technical progress, without shares. That serving is one part, with chips and smaller models, is our inference ("it must be") |
| Seven times as many tokens | Sundar Pichai, [I/O 2026](https://blog.google/innovation-and-ai/sundar-pichai-io-2026/), May 2026: 9.7 trillion a month two years ago, "roughly 480 trillion" last year, "over 3.2 quadrillion". Said by Google; it's about use, not about anybody's bill |

The Epoch pages were read through a tool that quotes parts of them. Look at the original once more before the chart is drawn.

## Simplifications

- "Word" for token. Trips are equally long in the toy. In truth, each passenger adds notes to be fetched (10.1, section 6).
- The company in a batch can change the last digits of a sum. "The same answers" is meant for the arithmetic on paper; the description says so.
- "That's why the bus had four seats" holds for our toy. Real systems also had a fixed upper limit.
- "Nearly every step": a service that isn't busy may serve you alone.

## Corrections to the curriculum entry

- **"Most of the reserved memory held nothing useful"** is right, between 62 and 80% in Figure 2. But a part of it was waiting for words that did come, and the measured systems were the authors' own rebuilds of Orca.
- **"A 1960s operating-systems idea"**: right. Atlas was finished in 1962, and the idea dates from the late 1950s.
- **"Won't leave until it's full"** is left out: Orca describes a scheduler that takes who is there, up to a limit. What it does say is that nobody gets off early and nobody gets on. The real Orca reserved each request's own stated maximum (its §4.2); the full 2,048 for everybody, and the allocator behind the gaps, are the Berkeley authors' assumptions.
- **"Keeps falling fast"** now has a date, a source and a statement of what is held fixed.

## Not verified

- The original Atlas paper of 1962.
- How often requests have to step aside in real services.
- How much of the fall in price is due to serving.
- 10.1 was a first version when this was written; "a hundred people", "door", "notes" and "trip" come from there. 10.3 had no script yet.
