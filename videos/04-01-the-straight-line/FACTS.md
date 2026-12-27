# 4.1 · Facts

The papers were downloaded and read on 2026-12-26. Page numbers are those of the arXiv PDFs. Nothing was trained by us. Everything marked "computed" comes out of [`experiments/read_valleys.py`](experiments/read_valleys.py).

## DeepMind's sweep: Hoffmann et al. 2022, [arXiv:2203.15556](https://arxiv.org/abs/2203.15556)

| Claim | Source |
|---|---|
| "over 400 language models ranging from 70 million to over 16 billion parameters on 5 to 500 billion tokens" | p. 1, abstract |
| Nine budgets, 6 × 10¹⁸ to 3 × 10²¹ operations; the number of tokens follows from size and budget | p. 5, section 3.2, footnote 6 |
| A valley for each budget: "for a given FLOP budget there is an optimal model to train" | p. 6, Figure 3 |
| All dots (sections 2, 3, 5, 6) | **Read off Figure 3**, left panel, from the vector drawing in the PDF. About ±0.005 nats and ±2% in size. Not printed as numbers in the paper. It's the training loss in nats per token; we multiply by 1.4427 to get bits |
| Best run at each budget, in bits: 4.35, 4.19, 3.91, 3.76, 3.65, 3.46 (the six), then 3.37, 3.29, 3.16 | Computed from those dots. The six run from 6 × 10¹⁸ to 3 × 10²⁰; the question mark is at 3 × 10²¹ |
| The valley of section 5: 10¹⁹ operations, 21 runs. Left end 74 million parameters, 22.6 billion tokens, 4.37 bits. Right end 2.28 billion, 0.73 billion tokens, 4.74 bits. Lowest 278 million, 6.0 billion tokens, 4.19 bits | Read off Figure 3; tokens computed as budget / (6 × parameters) |
| Budget × 100 (10¹⁹ to 10²¹): the best size grows about tenfold | Computed: 10.5 times between the bottoms of fitted parabolas (276 million to 2.9 billion), 9.5 between the best single runs. The paper's exponents are 0.50 and 0.49, p. 8, Table 2; ours, from the nine bottoms, 0.49 |
| "for every doubling of model size the number of training tokens should also be doubled" | p. 1, abstract |
| About 20 tokens per parameter | p. 8, Table 3: 1 billion parameters and 20.2 billion tokens; 10 and 205 billion. The paper prints no ratio. At the nine bottoms it's between 14 and 35 (computed) |
| Loss = floor + "too small" + "too little text": L = E + A/N^α + B/D^β, with E = 1.69, A = 406.4, B = 410.7, α = 0.34, β = 0.28 | p. 6, equation 2; p. 25, equation 10. E "should correspond to the entropy of natural text" |
| The two layers shrink at nearly the same rate | α and β above |

## The floor and the rulers of section 2: ours

- A straight line through the first six dots, both axes in equal factors, floor at zero: predicts 3.00 bits at 3 × 10²¹. Found 3.16. The first two and the sixth dot lie above the ruler, the third to fifth below.
- We then try every floor from 0 upwards and keep the one that makes the six dots straightest. It's 1.72 nats, 2.48 bits. The seventh dot isn't used. That ruler predicts 3.15, an error of half a percent. The paper's own floor, from all runs, is 1.69 nats, 2.44 bits.
- Ten times the budget leaves 68% of what's above the floor in our fit, and 70% by the paper's formula (exponent αβ/(α+β) = 0.154). We say "takes away about a third".
- That a floor can be fitted doesn't mean that we know it. The precision of the paper's fit was later questioned (Besiroglu et al. 2024, [arXiv:2404.10102](https://arxiv.org/abs/2404.10102)); that belongs to 4.2, and we haven't checked it here.

## The napkin: 6 × parameters × tokens

| Claim | Source |
|---|---|
| Two operations per parameter and token forwards, twice that backwards, six in all, attention scores left out | Kaplan et al. 2020, [arXiv:2001.08361](https://arxiv.org/abs/2001.08361), p. 7; Brown et al. 2020, p. 46, caption of Table D.1, which gives the reason we use: the blame for the activations and for the parameters each cost about one forward pass |
| GPT-3: 174.6 billion parameters, 300 billion tokens, 3.14 × 10²³ operations, 3,640 petaflop/s-days | Brown et al. 2020, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165), p. 46, Table D.1. With 175 billion we get 3.15 × 10²³ |
| Ten years at a million billion (10¹⁵) calculations a second | Computed: 9.95 years. An idealised machine that is never idle, not a real chip |

## Spending GPT-3's budget again

- Twenty tokens per parameter: 51 billion parameters and 1.02 trillion tokens. Between the rows of the paper's Table 3 (approach 1): 50 billion and 1.05 trillion. Approach 2 (Table A3): 46 billion. The fitted formula (approach 3): only 25 billion. All computed.
- The formula gives 2.00 nats for GPT-3's shape and 1.96 for ours. A twenty-to-one sheet reaches 2.00 at 39% of the bill. The formula belongs to DeepMind's text and tokens, so this is a comparison on paper, and the voice says so.
- "Based on the analysis in Scaling Laws For Neural Language Models [KMH+20] we train much larger models on many fewer tokens than is typical." Brown et al. 2020, p. 9, caption of Figure 2.2.
- Kaplan et al. came out on 23 January 2020, GPT-3 on 28 May 2020 (arXiv). Their recipe: "most of the increase should go towards increased model size", p. 4, Figure 3; best size grows as budget^0.73, p. 5.

## Corrections to the curriculum entry

- The opening trains six models. We use DeepMind's published runs instead.
- "Subtract a floor": Kaplan et al. didn't. They fitted a straight line without one and saw no bend at the upper end (p. 3). The floor comes from Hoffmann et al.
- The GPT-3 example is right for two of DeepMind's three methods. Their fitted formula would give about 25 billion parameters.

## Not verified

- Hestness et al. 2017 was only looked through; the video uses no number from it.
- The remark in the description that much-used models are made smaller and trained longer is general knowledge, without a source here.
- The two red layers in section 5 and the piles in section 7 are drawn from the formula, tagged "their formula". The wide and tall towers and the dark tiles are illustrations.
