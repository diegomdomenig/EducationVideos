# Facts for 3.3

Papers, the blog post and the race's record table were downloaded and read on 2026-12-26. Page numbers are those of the arXiv PDFs.

## Our own arithmetic

`experiments/needle.py`, results in `data/needle.json`. Nothing was trained. The gradient [[1, 0.9], [0.9, 1]] was **picked by hand** to make the point; the script says so.

| Claim | Number |
|---|---|
| (1, 0) → (1, 0.9), (0, 1) → (0.9, 1) | the angle between the two answers is 6.03° |
| Lengths of the needle's axes (singular values) | 1.9 along (1, 1), 0.1 along (1, −1), so 19 to 1 |
| Adam's first step | each number divided by its own size, so [[1, 1], [1, 1]] (times the step size, ignoring the tiny constant). Lengths 2 and 0: (1, −1) → (0, 0) |
| Exact Muon | [[1, 0], [0, 1]], from U·Vᵀ of the singular value decomposition |
| "Through, back through the table on its side, through again" | G·Gᵀ·G has lengths 1.9³ = 6.859 and 0.1³ = 0.001 |
| Five rounds, starting from G / its size | loud: 0.999, 0.702, 1.113, 0.719, 1.092, 0.698. Quiet: 0.053, 0.180, 0.594, 1.196, 0.921, 0.789. Final table [[0.743, −0.045], [−0.045, 0.743]] |
| "About three and a half times as long" | the curve's slope at zero is 3.4445 |
| Lengths 100, 1, 0.1 | after five rounds 0.697, 0.699, 0.471 |

- First step: the momentum average is a multiple of the gradient, and Muon ignores overall scale, so 1, 0, 0, 1 holds for the first step with momentum too.
- **Promised progress** (first order: strength times distance along each direction). Two directions: needle at the ring 1.9 + 0.1/19 = 1.905, full ring 2.0, so +5%. The made-up row of 768: full ring 5.04 times the needle with an exact fill, 3.7 times with the five real rounds. The picture shows the exact fill.
- Rounds six to nine on screen are the same rule carried on.
- **The minus sign** is left out on screen and mentioned in the description.
- The row of 768 bars has a **shape we chose** ("illustration"). It rises straight to the limit, as an exact fill would. Not a measurement of GPT-2.
- "A square table in the small GPT-2 has 768 directions": 768 × 768, see 2.9.

## The post: Jordan et al., *Muon: An optimizer for hidden layers in neural networks*, 8 December 2024

| Claim | Where |
|---|---|
| "dominated by just a few directions" (quote on screen), for SGD-momentum **and Adam**, "based on manual inspection" | "Why is it good to orthogonalize the update?" The full clause: "with the updates for all neurons being dominated by just a few directions". No figure or data is given there |
| The guess: "We speculate that orthogonalization effectively increases the scale of other "rare directions" which have small magnitude in the update but are nevertheless important for learning." | same section |
| Exact SVD is "far too slow" | "Eliminating alternatives to NS iteration" |
| The curve, coefficients (3.4445, −4.7750, 2.0315), five steps, shrinking by the Frobenius norm | "Definition", "Proving that NS iteration orthogonalizes the update", "Tuning the coefficients" |
| Deviation of up to about 0.3 "without harming the loss curve" | "Tuning the coefficients" |
| Extra arithmetic below 1% (0.7% for the race, 0.5% worked out for Llama 405B) | "Runtime analysis". An estimate of arithmetic, not of time |
| Momentum first, then evening out. Works on the running average | "The design of Muon" |
| Hidden 2D tables only; embeddings, output table, scalars and vectors on AdamW. For the output table this is "driven by empirics" | "Empirical considerations" |
| Name: "MomentUm Orthogonalized by Newton-Schulz" | "The design of Muon" |
| It stayed through "all 12" of the next records, set by 7 researchers, and AdamW could have been put back | "Discussion: Solving the undertuned baseline problem" |
| "About fifty years old": the iteration with fixed amounts, Kovarik 1970, Björck & Bowie 1971. Muon's amounts were tuned in 2024 | references and "Tuning the coefficients" of the post; Bernstein & Newhouse, p. 15; the two old papers were not opened |
| Earlier relatives: Shampoo 2018, Carlson et al. 2015, Tuddenham et al. 2022 | "Relationship to prior optimizers"; the originals were not opened |

## The race: README of KellerJordan/modded-nanogpt, record table

- Goal: a validation loss of 3.28 on FineWeb, on 8 H100 chips.
- Record 2, 31.4 minutes, 6 June 2024, "Tuned learning rate & rotary embeddings" (AdamW, from the log's folder name). Record 3, **24.9 minutes, 4 October 2024**, "Introduced the Muon optimizer". No log is given for record 3, so we can't rule out other small changes in it.
- The post speaks of a 1.35× (35%) improvement and dates the switch 15 October 2024. 31.4 / 24.9 = 1.26. We use the table's times and don't mention 35%.

## Papers

| Claim | Source |
|---|---|
| Filling the ring is the steepest way down when the longest stretch of the step is what's limited | Bernstein & Newhouse 2024, p. 5, Proposition 5 (steepest descent under the spectral norm); p. 6, Proposition 6, for why such a limit makes sense, shown for a linear model |
| About 52% of the computation | Liu et al. 2025 (Moonshot AI), p. 6 and Figure 1a; models of 399M to 1.5B weights without the word table (Table 2, p. 7) |
| Moonshot tuned AdamW by grid search, and reused those settings for Muon | same, p. 6, section 3.2, and Appendix B |
| Matrix-based optimisers 1.4× down to 1.1×, from 0.1B to 1.2B weights. Speedup means the text (data budget) AdamW needs for the same loss, so 1/1.4 = 71% and 1/1.1 = 91%: "as little as seventy percent", "about ninety" | Wen, Hall, Ma & Liang (Stanford), abstract, p. 1; definition p. 8, section 3.3. Settings for 1.2B were extrapolated, section 3.4, p. 9. Page 3: Muon and Soap 1.3× at 0.1B with 8× Chinchilla data; nothing above 1.4×. The abstract says ten optimisers, the body eleven, including AdamW; on screen "AdamW, Muon and nine others" |
| Up to 2× from tuning AdamW's learning rate alone | same, p. 2, Figure 1, top left: the GPT-3 recipe for a 100M model |
| Muon is overtaken by Kron and Soap at 8× Chinchilla or more (description) | same, p. 3 |
| Kimi K2: MuonClip, 1 trillion weights, 15.5 trillion tokens | Kimi Team, abstract, p. 1; arXiv 28 July 2025 |
| GLM-4.5: Muon for everything "except word embedding, bias, and weights for RMSNorm"; 355B weights | GLM-4.5 report, p. 5, section 2.4, and abstract; August 2025 |
| DeepSeek-V4: Muon for the majority of modules, AdamW for the word table, the output table and the RMSNorm weights; 1.6T weights | DeepSeek-V4 report, p. 14, section 2.4, and abstract; 2026 |

The Stanford paper was read in version 3 (October 2026). The auditor found the same 1.4× and 1.1× in version 1 (September 2025).

## Our reading, not a source's

- "The word table isn't something that a signal goes through": each input picks one row, so there are no mixed directions to even out. The post refers to modular norm theory for the different treatment of embeddings, and gives no such picture. The script offers it as a reason for the word table only, and says that the exit rests on results.
- "If any answer moves too far, the step can do more harm than good": the usual argument for small steps, made exact only for simple models.
- "Thousands of chips busy for weeks": a general remark about large runs, not taken from one of the three reports.

## Not verified

- Whether few directions dominate in updates **in general**. We have the post's statement only, and say who reports it.
- Why Muon helps. The post calls its own explanation speculation.
- That records after the twelfth all kept Muon.

## Simulated or invented pictures (tag "illustration")

The row of 768 strengths; the tilted needles beside the quote; the three gradients in section 4; the two slopes under "why bother?" in section 4; the dials and the "old method, new method" bars in section 7; the loss line on the screen at the end.

## Corrections to the curriculum entry

- "100, 1 and 0.1 all become roughly 1" is right for the exact method. The five fast rounds used in practice give 0.70, 0.70 and 0.47.
- "In 2024 an optimiser described in a blog post broke the record": the record came first (4 October), the post two months later (8 December).
- "Less than two years later, several of the largest open models": the first, Kimi K2, came nine months after the record.
- "Hobbyists": the sources only call it a collaborative, competitive race, so we say "a public race".
- "Other parameters usually stay on AdamW" holds, with one difference: GLM-4.5 gives the output table to Muon.

## Words to listen to

Newton-Schulz, Muon, Moonshot, Kaiyue Wen, orthogonalized, DeepSeek-V4, GLM-4.5, Kimi K2.
