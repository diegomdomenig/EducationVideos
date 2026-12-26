# 1.4 Rolling the Dice: checked facts

Read on 26 December 2026. Papers from arXiv as PDF; page numbers are the printed ones.

## Holtzman, Buys, Du, Forbes & Choi, *The Curious Case of Neural Text Degeneration* (arXiv:1904.09751, v2)
- First posted in April 2019 (arXiv number); published at ICLR 2020 (p. 1). First author at the University of Washington and the Allen Institute for AI; one author at the University of Cape Town. The script says "a group led by Ari Holtzman at the University of Washington".
- Set-up: GPT-2 Large, 5,000 passages of at most 200 tokens, each continuing the start of a held-out web document (section 4.1, p. 6).
- **Table 1 (p. 7)**, share of passages stuck in repetition: always the top word ("greedy") 73.66%, beam search with 16 beams 28.94%, people 0.28%. A passage counts if a phrase of at least two tokens repeats at least three times at the end (Figure 9, p. 9).
- Beam search looks less repetitive with wider beams "largely because average length gets shorter as b increases" (Figure 9 caption, p. 9). Its perplexity, 1.48, is no higher than greedy's 1.50 (Table 1), hence "just as predictable as before".
- **Table 1 (p. 7)**, perplexity (no longer in the script): people 12.38, greedy 1.50, pure sampling 22.73, nucleus with p = 0.95 13.13. Other settings also come close to people, such as top-k 640 (13.82) and temperature 0.9 (10.25), so the script doesn't claim that only top-p does.
- "People optimize against stating the obvious" (p. 7), shown in the picture. The paper's sentence is "Grice's Maxims of Communication (Grice, 1975) show that people optimize against stating the obvious." They introduce it with "We conjecture", hence "suspected".
- Each repetition makes the next more probable: "a positive feedback loop" (Figure 4, p. 5). Our lap numbers are our own measurement of the same effect.
- "Sampling with temperatures lower than 0.9 severely increase repetition" (Figure 9, p. 9). Behind "the loops start coming back".
- Nucleus sampling: the smallest set of top tokens whose probabilities add up to at least p (pp. 4–5). The case against a fixed k, because some spreads are flat and others peaked: Figure 5 and p. 6.

## Meister, Pimentel, Wiher & Cotterell, *Locally Typical Sampling* (arXiv:2202.00666)
- The coin: heads 60%, a hundred flips, and all heads as the most likely outcome (Example 3.3, p. 5). They credit a 2020 essay by Dieleman for the wider discussion. The sky is ours.

## Fan, Lewis & Dauphin, *Hierarchical Neural Story Generation* (arXiv:1805.04833), 2018
- Facebook AI Research (p. 1). Stories sampled from the 10 most likely words at each step (section 5.4, p. 5). On screen only. We don't say they invented top-k.

## He et al., *Defeating Nondeterminism in LLM Inference* (Thinking Machines blog, 10 September 2025)
- Horace He "in collaboration with others at Thinking Machines". A company blog post, not peer reviewed.
- Qwen3-235B-A22B-Instruct-2507, prompt "Tell me about Richard Feynman", temperature 0, 1,000 answers of 1,000 tokens: 80 different ones, the most common 78 times.
- Identical for 102 tokens. At the 103rd, 992 continue with "Queens, New York" and 8 with "New York City". The shared text is "Feynman was born on May 11, 1918, in".
- Cause: the size of the batch changes the order of additions, and rounding depends on the order. They say the common explanation, chance differences in timing on the GPU, "doesn't reveal the full picture". With batch-independent sums, all 1,000 were identical.
- The script calls them "a team at a company called Thinking Machines"; the name is on screen.
- Slower: 26 seconds against 42 after tuning (55 before), in a separate test on a smaller model.
- The three-digit sum in the script is our own example.
- Independent support: Atil et al., *Non-Determinism of "Deterministic" LLM Settings* (arXiv:2408.04667, p. 1), found differing outputs in five models set to be deterministic.

## Computed by us
**The coin** (`experiments/coin.py`, `data/coin.json`; exact, not simulated)
- All heads: 0.6^100 = 6.5 × 10^-23. One given run with 60 heads: 5.9 × 10^-30. Ratio 1.5^40 = 11.06 million.
- Runs with exactly 60 heads: 1.37 × 10^28, "about ten thousand trillion trillion".
- Runs are most numerous at 50 heads (1.0 × 10^29), but the total chance peaks at 60. The sky shows both.
- Between 50 and 70 heads: 96.8%.
- A billion runs a second: 485,000 years on average.

**GPT-2 small** (`experiments/make_data.py`, `data/gpt2.json`). The released 124-million-parameter weights, run with `research/toys/gpt2_numpy.py`. Nothing trained. All text in the script is its literal output, with only line breaks removed, and cut at the end of a sentence or clause.
- Bars after "The ferret chased the": dog 4.1%, man 3.0%, animal 2.6%, other 1.7%, woman 1.6%.
- Always the top token, 600 tokens: one opening sentence, then the same line to the end, 39 times in full.
- Chance of the whole line (15 tokens, two line breaks included), given the text so far, lap by lap: 1 in 13.0 million, 1 in 257,000, 1 in 62, 29.1%, 65.0%, 78.8%, 82.5%. In bricks, the fifth lap costs 0.6.
- Chance of the first 40 tokens together: 31%. Tokens needed for 90%: 3,190. For 95%: 5,855, which leaves 44,402 of 50,257 for the last 5%.
- After "The ferret chased the mouse. The ferret chased the": "mouse" 90.45%.
- "One in twenty" and "less than one percent" (0.95^100 = 0.6%) take the least likely 5% at every step. How many tokens that is, and how bad they are, changes from step to step.
- Samples: six draws per setting (random seeds 10 to 15), one picked for each. Temperature 1: seed 14. Temperature 0.3: 10. Temperature 0.7: 15. Temperature 1.5: 15. Top-p 0.9: 13. **They were picked because they are clean and funny**, so they illustrate and don't measure. The tag on screen says "picked from six draws". Most of the other draws at temperature 1 were no more coherent; several at top-p 0.9 were news-like and grim.
- **Where each token of the temperature 1 sample fell** (`experiments/picture_data.py`, `data/pictures.json`; the same random numbers, replayed). In the quoted part, two of 33 tokens started beyond 0.95: "afterwards" (0.971) and "underneath" (0.977). "stationary" fell at 0.831 and "matching" at 0.926, so the tail explains only part of the nonsense, and the script says so.
- The quote from that sample stops at "underneath"; GPT-2 went on with ", bestowing out the cavities."
- *The Moonstone* (Project Gutenberg 155): "I drove from the railway…", with the sentence before it as context. "disturbed" 15.1 bits; "dozing" 13.6 + 5.8 = 19.4, two tokens added up. Average 5.1 bits per token. The novel is old and public, so GPT-2 may have read it.

**Temperature** with the scores of 1.3 (2, 1, −2): T = 1: 72.1, 26.5, 1.3%. T = ½: 88.1, 11.9, 0.03%. T = 2: 57.4, 34.8, 7.8%.

## Illustrations. Label them on screen
- The sky of runs: one drawn point stands for a vast number, and brightness is compressed. The drawn points also crowd nearer to 60 than real runs do, so that they stay visible. The meteors can be drawn from the real coin.
- The hundred strips that curl into rings (the shares are the paper's), the tray of questions, and the star labelled "the most likely text" at the end.

## Our reading, or not checked at a source
- Comparing the loop with a hundred heads is an analogy ("something like"). Always taking the top word doesn't in general find the most probable passage. Section 2 says so, and uses beam search to close the gap.
- "People often call this the creativity dial" and "the models people use now can write a working computer program": general knowledge.
- That today's chatbots choose from a distribution: OpenAI's public Python library offers `temperature` (0 to 2) and `top_p`, "called nucleus sampling". What each product uses inside isn't public.
- Why the model expects repetition is measured, not explained. The script offers no cause.
