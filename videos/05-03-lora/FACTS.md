# Facts for 5.3

The two papers (arXiv PDFs, LoRA version 2, Biderman et al. version 2) and the Thinking Machines article were downloaded and read on 2026-12-26. Page numbers are those of the PDFs. Nothing was trained.

## Our own arithmetic, from GPT-3's shape

| Claim | Sum |
|---|---|
| 12,288 × 12,288 = 151 million weights in a table | 150,994,944. Hu et al. treat the query and value tables as one square table each, although they are cut into heads (p. 5, section 4.2) |
| One column and one row | 12,288 + 12,288 = 24,576 |
| Four pairs | 98,304 |
| Two tables in each of 96 blocks | 192 tables, 18,874,368 numbers |
| Two bytes each | 37,748,736 bytes = 37.7 million bytes (36.0 × 2²⁰). The paper rounds the numbers to "18M" and gives "roughly 35MB" in 16-bit precision (p. 10, section 7.1) and "35MB" (p. 5). By our sum the file is about 9,300 times smaller, hence "roughly ten thousand" |
| "A change for twenty-nine billion weights" | 192 × 150,994,944 = 28,991,029,248. A sum of four pairs changes practically every cell |
| The original | 175 billion × 2 bytes = 350 GB, as in the paper |
| Check question in the description | (4,096 + 4,096) × 16 = 131,072 of 16,777,216, or 0.8% |

One pair is the multiplication table (an outer product). The rank of a table is the **smallest** number of pairs that add up to it.

## Hu et al. 2021, *LoRA* (Microsoft), arXiv:2106.09685

| Claim | Where |
|---|---|
| 350 GB down to 35 MB, "roughly 10,000×", with r = 4 on the query and value tables | p. 5, "Practical Benefits and Limitations" |
| 73.8% for full fine-tuning, WikiSQL | Table 4, p. 8 |
| 73.7% for r = 4 on query and value tables, so the very file of the opening | Table 6, p. 10, and Table 5 |
| 73.4% for r = 1 on the same tables | Table 6, p. 10 |
| Results vary by about ±0.5 points on WikiSQL | captions of Tables 4 to 6 |
| "we hypothesize" (quote on screen). In full: "we hypothesize the updates to the weights also have a low "intrinsic rank" during adaptation" | p. 4, section 4.1 (also p. 2) |
| They don't expect a small rank to work for every task, such as a new language | p. 10, footnote 6 |
| Training memory 1.2 TB down to 350 GB, because Adam's state isn't kept for frozen weights | p. 5 |
| 100 versions: about 354 GB instead of 35 TB | p. 5, footnote 4 |
| One table starts at zero, so the change starts at zero; pairs can be added into the weights and taken out again | p. 4, section 4.1 |

WikiSQL turns a plain question into an SQL command: "commands for a database".

## Biderman et al. 2024, *LoRA Learns Less and Forgets Less* (Columbia, Databricks), arXiv:2405.09673

All with Llama-2-7B, best step size searched for each method, LoRA on all tables of the blocks.

| Claim | Where |
|---|---|
| 20 billion tokens of Python: full 0.263, LoRA with 256 pairs 0.224 (HumanEval, solved at the first try) | Table S1, p. 27; text p. 5 |
| 110,000 examples of programming (73 million tokens per pass): 16 pairs 0.358, 64 pairs 0.417, 256 pairs 0.498, full 0.497, each at its best number of passes | Table S5, p. 28; text p. 6 |
| About 14% before training (0.138, the dashed line) | read off Figure 1A, p. 5 |
| Seventy million tokens: 72.97 million per reading, against 20 billion, about 270 times less | Table 1, p. 3 |
| On the chat mix Tülu-v2, low ranks keep up in chat quality; 16 pairs lag in maths (p. 25) | p. 8, section 4.4; Tables S10 to S12, p. 29 |
| Forgetting on the code run at 20 billion tokens: LoRA with 256 pairs 0.617, full 0.545 (average of HellaSwag, ARC-Challenge, WinoGrande) | Table S2, p. 27; text p. 6. In mathematics the difference is small |
| Changes made by full training need a rank 10 to 100 times that of usual LoRA to explain 90% of them. Measured **only** on the code run | p. 10, section 4.6; Figure 6, p. 11 |
| That doesn't rule out a low-rank solution, and instruction fine-tuning may look different | p. 13, "Limitations of the spectral analysis" |

## Schulman and Thinking Machines Lab, *LoRA Without Regret*, 29 September 2025

| Claim | Where |
|---|---|
| Same as full fine-tuning on small to medium instruction and reasoning sets | "What matters for LoRA" |
| Ranks 1 to 512; low ranks leave the best curve one after another, "when the adapter runs out of capacity" | "LoRA rank", Figure 1. In the film: top left panel, Llama 3.1 8B on Tulu3, read from the article's `fig1.svg` by `experiments/curves.py` into `data/curves.json`. Rank 1 lies behind from the first step |
| They agree that LoRA falls behind on data like pretraining, and cite Biderman et al. for it | Introduction |
| It matches "when we get a few key details right" | Introduction |
| Reinforcement learning on mathematics matches full training with ranks as low as 1; explained by about one bit per answer | "Reinforcement learning". Rank 1 on Llama 3.1 8B is still 3 million numbers |
| Best step size about 10 times that of full fine-tuning | "Optimal learning rates". Biderman et al. say the same, p. 12 |
| Nobody can forecast the needed rank accurately | "Open questions" |

On one of their four panels (1B model, OpenThoughts) even high ranks stay a little behind full training; on another they come out ahead.

## Where the two studies differ

1. **Amount to learn.** 20 billion tokens of new material against ordinary fine-tuning sets. This accounts for most of the clash.
2. **Rank.** In both, low ranks fall behind. Biderman et al. call 8 to 64 the usual choice, so for them "LoRA" falls short; Thinking Machines ask whether *some* rank matches.
3. **Yardstick.** Tests solved against loss on held-out text (for the supervised runs).

They agree on the step size and on including the MLP's tables. That "the results mostly fit together" is **our reading**. Both sources support it, since each finds the other's result in its own regime.

## Assumed or not verified

- That fine-tuning needs few directions *because* it mostly brings out existing behaviour (5.2) is our argument, offered as a "maybe". Hu et al. give a related hint: the change amplifies directions already in the table but not emphasised (p. 12, section 7.3).
- "Runs out of room" is the authors' reading of their curves.
- The links to 5.2 (its closing question in section 1, "a voice that the model already had" in section 4) were checked against its narration files of 2026-12-26.
- Tuning: the learning rate was tuned "for all method-dataset combinations" (Hu et al., p. 20).
- The table itself "would take thousands of pairs": Hu et al. say that such tables "typically have full-rank" (p. 4); Biderman et al. need about 2,000 of 4,096 directions for 90% of a Llama table (p. 10). For GPT-3 itself we have no measurement.

## Made-up pictures (tag "illustration")

All patterns in tables and sheets, the signal and its dial, the hundreds of directions in section 4, the question and its database command in section 5, the box and the pages in section 6, the maths answers in section 7. Files, bars and charts show real numbers. The two squares in section 6 are to scale. The multiplication table, its repair (24 + 36 = 60) and the circle are exact.
