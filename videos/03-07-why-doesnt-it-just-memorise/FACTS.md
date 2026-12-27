# Facts for 3.7

Papers were read on 2026-12-26 as arXiv PDFs; page numbers are those of the PDF. Belkin et al. 2018 (v2) and Nakkiran et al. 2019 (v1): the opening pages and the figures used. Schaeffer et al. 2023: pp. 2–7. Morris et al. 2025 (v3): main text. Carlini et al. 2022 (v3): pp. 1–6. Cooper et al. 2025 (v6, July 2026): pp. 1–15 and passages in the appendix. Llama 3 (v3): only the passages listed. We trained no network and ran no model.

## Ours: the thermometer

[`experiments/double_descent.py`](experiments/double_descent.py) writes [`data/double_descent.json`](data/double_descent.json). Least squares in NumPy, fixed seeds, about ten seconds of computing.

- A made-up day (two slow swings around 14 degrees), 20 readings with an error of 1 degree (standard deviation), a bit off schedule. The curve is a sum of cosine waves, slowest first, and wave k is scaled by 1/k.
- "Off by" is the root mean square distance from the true day. Medians of 1,000 days: **0.50** at 5 sliders (the best), **8.03** at 20, 2.36 at 30, **0.87** at 500. Middle half of the days at 20: 3.6 to 20.6.
- The day on screen is seed 3: 0.57, 9.01, 1.94 and 0.86 at 5, 20, 30 and 500. Its closest pair of readings, at about 6:21 and 6:27, is 5.9 minutes and 1.45 degrees apart. The curve then overshoots to 33 degrees near 8:00 and 48 near 11:00. If those two readings agree about the error, and nothing else changes, the curve is 4.5 degrees off instead of 9.0. So the pair causes about half of the trouble. The change on screen is computed. All curves and slider settings on screen come from [`experiments/curves_on_screen.py`](experiments/curves_on_screen.py), in [`data/day.json`](data/day.json). The drawn sliders are cut off at ±20; the first one is the overall level of the day.
- From 20 sliders on, all readings are hit exactly. The size of the slider settings (root of the sum of squares): 11.5, 119.5 and 21.8 at 5, 20 and 500.
- The second descent doesn't get below the first minimum here. Without the 1/k scaling there's hardly a useful second descent (a side test with 150 days: about 14 degrees off at 500). The peak also depends on how irregular the readings are: with one reading in each slot it was only 1.3 degrees. So we tried a handful of configurations and chose one that shows the effect; the description says so, and that it isn't a law. The narration says aloud that quick waves need a big push and that five sliders still do better.

## Double descent

| Claim | Source |
|---|---|
| The name, the curve, the peak where the model can just fit the data | Belkin et al., p. 2 and Figure 1, p. 3. First version December 2018 |
| Beyond the peak, the smallest-norm solution that fits is chosen, and it gets smoother | Belkin et al., p. 3 and pp. 4–6, Figures 2 and 3 |
| One wild solution at the threshold, many beyond | Nakkiran et al., discussion; Schaeffer et al., p. 3–5 |
| Gradient descent leads to the smallest-norm solution in linear regression | Schaeffer et al., p. 5 and Appendix A. It holds when it starts at zero |
| "In much deeper networks": Belkin et al. already had small networks themselves | Belkin et al. |
| The same in neural networks for pictures and for translation | Nakkiran et al., p. 1, Figure 1 (ResNet18, CIFAR-10 with 15% label noise); p. 3, Figure 3 (transformers, IWSLT'14 German to English) |
| Bias and variance are still a correct way to split the error; the variance peaks at the threshold and then falls | Schaeffer et al., Figure 2, p. 3, and pp. 6–7 |

## How much fits

| Claim | Source |
|---|---|
| Random strings, so that only memorising helps; models fill up and level off | Morris et al., pp. 6–8, Figure 1 |
| 3.6 bits per parameter | Morris et al., p. 1. Figure 6: 3.64. Table 1, p. 6: mean 3.51 (half precision) and 3.83 (full), single models 2.86 to 4.23 |
| Models of 100 thousand to 20 million parameters in this test | Morris et al., p. 7. The largest in Table 1 has 6.86 million. The paper's 1.5-billion model was used for another test |
| Real text: small sets are learned by heart, loss on new text rises, and falls once the data outgrow the model | Morris et al., p. 2, Figure 4, and p. 9. The peak for the 19.2-million model is near 65 thousand passages of 64 tokens. **Read from the vector drawing**, in [`data/fits_or_not.json`](data/fits_or_not.json). The line for pages it has read isn't flat: it rises about tenfold before the leap |
| "once the model can no longer memorize datapoints individually, it is forced to share information between datapoints" | Morris et al., p. 9, offered as "one theory". Hence "perhaps" in the script |
| Llama 3.1 70B: about 15 trillion tokens | Llama 3 report, p. 1 ("about 15T multilingual tokens"); Meta's model card for 3.1 ("~15 trillion tokens") |
| Most pages about once: copies are removed by address, by document and by line | Llama 3 report, p. 5. "Mostly once" is our conclusion |
| One bit per letter | Shannon 1951, as used in 1.1: 0.6 to 1.3 |

**Our arithmetic, a long extrapolation.**

- 15 × 10¹² tokens / 70 × 10⁹ weights = 214 tokens per weight.
- 70 × 10⁹ × 3.6 = 2.5 × 10¹¹ bits. A novel of 500,000 letters at 1 bit = 5 × 10⁵ bits. So room for 504,000 novels.
- 15 × 10¹² tokens × 4 letters = 6 × 10¹³ letters = 120 million novels. 120 million / 504,000 = 238.
- The check that needs no stretch: 70 × 10⁹ weights × 16 bits = 1.12 × 10¹² bits, against 6 × 10¹³. That is 1 in 54, "about one page in fifty". It assumes storage in 16 bits, as released.
- In bits per token: 0.017, against about 4 that a token of unknown English costs.
- 70 billion / 20 million = 3,500 times larger than the biggest model in the test.
- The curriculum's example also holds: 405 × 10⁹ × 3.6 / 15.6 × 10¹² = 0.093 bits per token (15.6 trillion: Llama 3 report, p. 1). The script uses the 70B model throughout, because it's the one that recites the novel.

## What is recited

| Claim | Source |
|---|---|
| Share of 50-token passages continued word for word, by the number of copies; 6-billion model (GPT-J) | Carlini et al., p. 4, Figure 1b. **Read from the vector drawing**: 5.9% at 3 copies, 17.6% at 10, 57.5% at 91 and 63.3% at 108 (the script says "about sixty" for a hundred), 79.6% at 940 and 82.2% at 1,272. In [`data/recited_by_copies.json`](data/recited_by_copies.json) |
| Averaged over passages of 50 to 500 tokens, with all but the last 50 as the prompt | Carlini et al., pp. 3–4 |
| A model that never read the collection (GPT-2 XL) | Same figure: 13.1% at 940 copies, 12.1% at 1,272 |
| Llama 3.1 70B wrote out the first Harry Potter novel from its first few words | Cooper et al., pp. 13–15. Seed of 6 tokens, which are four words (four bars on screen), beam search, chapter headings put in by the program. "a near-exact copy of the entire 304-page book" |
| "About ninety-nine percent" | Cooper et al., p. 15: word-level similarity 0.992 |
| "A gentler test, passage by passage": 50 tokens as a start, the next 50 count if the chance of producing them is above 0.1% | Cooper et al., pp. 7–8 |
| The shelf: 126 books under 2%, 33 at 2–10%, 26 at 10–50%, 15 above 50%. In finer steps 7, 0, 1, 8, 13, 29, 33, 35, 20, 13, 10, 16, 15 | Cooper et al., Figure 4, **read by eye**, may be off by one or two a step |
| 200 books; most hardly memorised, some popular ones almost entirely | Cooper et al., pp. 7–8, Figure 4, and pp. 11–12. "Hardly" means under 2% of the text by their measure for most books |
| Popular books are probably copied across the web | Cooper et al., p. 11 ("we suspected") and appendix, pp. 186–187 ("it seems likely") |
| Copies are unlikely to be the whole story: "We do not know exactly what is going on with LLAMA 3+ models. Even so, it seems unlikely that (relatively small numbers of) duplicates completely explain the patterns we observe." | Cooper et al., pp. 186–187 |
| Other models of about the same size recite much less. *The Alchemist*: 49.1% for Llama 3.1 70B, 5.8% for Qwen 2.5 72B, 3.9% for DeepSeek V1 67B | Cooper et al., p. 12 |
| Passages from a single document can be memorised | Carlini et al. 2020, [arXiv:2012.07805](https://arxiv.org/abs/2012.07805), p. 1 and Table 3 |

## Simulated or sketched

- The notebook, its three candidates and the falling bricks. "It keeps what pays off" is our own way of putting it, and the voice says so ("here's how I'd put it"); Carlini et al. show the link with copies, not the cause.
- The library wall, the two hills side by side, and Llama's place on them. The hills have different things along the bottom.
- The recited pages: bars only; which bars are red is random (132 of 16,484 bars, 0.8%). The shelf of 200 books: amounts after Figure 4; order, heights and places of the gold are invented.
- The letter-counting machine that recited (THE BUTLER DID IT) is the one of video 1.1. The sliver for "reciting" in section 7 has no measured width.
- The networks on the hill in section 2 stand on our own hill, not on Nakkiran et al.'s data.

## Not checked, or assumed

- That 3.6 bits holds for a model of 70 billion weights, or for text instead of noise.
- The length of a novel (half a million letters) and four letters per token are round numbers. Part of Llama's text is code or in other languages.
- That averaging over days, waves and noise like ours says anything about language models. The script uses it only to explain the hill.

## Corrections to the curriculum entry

- The second descent in a plain regression doesn't need to beat the first minimum, and it depends on the features and the smallest-norm rule. "Ordered features" isn't enough: the faster waves must also be quieter.
- Double descent does appear in small language models, with the amount of text along the bottom (Morris et al.). The better statement is that large models sit on the opposite side from the one the popular story puts them on.
- The Llama that recites the novel is the 70B, while the entry's bits per token are for the 405B. Both are right, but one model makes a clearer story.
- "Average text hardly at all": for Llama 3.1 70B, about 0.6% of random passages from a collection of books (Cooper et al., p. 7).
