# 4.3 · Facts

The three papers were read again on 2026-12-26 from the arXiv PDFs. Page numbers refer to those versions. Section numbers in the last column are those of [`SCRIPT.md`](SCRIPT.md).

## Wei et al. 2022, *Emergent Abilities of Large Language Models* ([2206.07682v2](https://arxiv.org/abs/2206.07682), TMLR 08/2022)

| Claim | Source | § |
|---|---|---|
| Sixteen authors | p. 1, counted | 2 |
| "An ability is emergent if it is not present in smaller models but is present in larger models." | p. 2 | 2 |
| "This qualitative change is also known as a phase transition" | p. 2. The example of freezing water is ours, not theirs | 2 |
| GPT-3's arithmetic is close to zero, then jumps at 13B parameters | p. 3 and Fig. 2A: 3-digit addition and subtraction, 2-digit multiplication. The panel is called "Mod. arithmetic", which stands for **modified** arithmetic (p. 19). The pilot's wall of plots said "Modular", which was wrong | 2 |
| Exact match "may disguise compounding incremental improvements as emergence" | p. 7, about "long-sequence targets" | 7 |
| With partial credit on three tasks, the takeoff stayed | p. 22, Fig. 7: LaMDA on modified arithmetic, transliteration and periodic elements; "emergent behavior is apparent for all evaluation metrics". Curves read from the drawing, `wei_fig7_rulers`. In the first panel one of the partial-credit rulers, BLEURT, doesn't start at zero; two stay at zero | 7 |
| They measured the surprise too, small models improve, and there's a bend | p. 7 and Appendix A, p. 19: cross-entropy loss "does actually improve for these model sizes", and "At the point of emergence as measured by error rate, we also see an 'elbow'". LaMDA on six tasks; the bend is clearest in phonetic transliteration, which we show (Fig. 5, p. 20). For arithmetic it's much milder | 7 |

**A correction to the pilot.** It labelled the transliteration score "Exact answers". The caption of Fig. 5 says 1 − BLEU for that task, so the ruler now says "Score (BLEU, %)".

They also call all-or-nothing marking "at best an incomplete explanation", because classification tasks jump too (p. 7). That isn't in the narration.

## Schaeffer, Miranda & Koyejo 2023, *Are Emergent Abilities of Large Language Models a Mirage?* ([2304.15004v2](https://arxiv.org/abs/2304.15004), NeurIPS 2023)

| Claim | Source | § |
|---|---|---|
| Emergent abilities appear due to "the researcher's choice of metric rather than due to fundamental changes in model behavior with scale" | p. 1, abstract. The paper has "appear due the researcher's", so our quotation starts after the missing "to" | 6 |
| Success on L tokens is about p to the power L | p. 4. "While the independence assumption is not true, the approximation yields results qualitatively matching" (footnote 1) | 4 |
| GPT-3 on four-digit sums: whole answers right 0, 0, 0 and 96%; wrong tokens 5.1, 3.7, 3.5 and 0.2 | Fig. 3, p. 5, read from the drawing, at five-digit answers. The narration says "five wrong, then not quite four, then three and a half", and that the last step is still the largest. Our plot flips the second scale so that better is up. The ruler is "token edit distance", which we call wrong tokens | 6 |
| More than 92% of abilities labelled emergent on BIG-Bench come from two rulers | p. 6: hand-annotated, Multiple Choice Grade and Exact String Match. Both give 0 or 1 (p. 2). In the description only | |
| No sudden abilities known in vision | p. 7: "have not been observed to the best of our knowledge" | 6 |
| Made to order | pp. 7–8 and 13–14: autoencoders on CIFAR100, transformers on Omniglot, LeNet on MNIST. The MNIST one is marked "K out of K" right, the same idea as our opening | 6 |
| Four model sizes: 350M, 1.3B, 6.7B, 175B | p. 4, footnote 3. 175 ÷ 6.7 = 26 | 7 |
| "nothing in this paper should be interpreted as claiming that large language models cannot display emergent abilities" | p. 9. In the paper the sentence begins "We emphasize that" | 7 |
| The reported abilities are probably a mirage | p. 9: "might likely be a mirage" | 7 |
| All four sizes score above chance with more test questions | p. 6, Fig. 4. In the description only | |

## Du et al. 2024, *Understanding Emergent Abilities of Language Models from the Loss Perspective* ([2403.15796v3](https://arxiv.org/abs/2403.15796), NeurIPS 2024)

| Claim | Source | § |
|---|---|---|
| Zhipu AI and Tsinghua University followed three models through their training | 1.5B, 6B and 32B, with many checkpoints each: Fig. 1, p. 4, and Fig. 4, p. 7. (The paper trains more than 30 models in all, pp. 1–2; the figure with the threshold uses these three) | 8 |
| All three guess on MMLU, near 25%, until the training loss falls below about 2.2 | p. 7. The same for C-Eval, GSM8K and GSM8K-Chinese | 8 |
| The flat stretch stays with the probability of the right answer | pp. 7–8, Fig. 4. In our reading of the figure it's 0.25 all the way down to a loss of 2.1 | 8 |

- **A correction to the pilot.** It said "smooth rulers", showed the Brier score as a third panel and wrote "still flat". The paper says that the Brier score does fall before the threshold (p. 8), though not below what a guesser gets. The new script only uses the probability.
- Their caveat: loss values can't be compared across training corpora or tokenisers (p. 10).
- Tasks that aren't as hard improve from the beginning (pp. 2, 7), hence "hard exam questions".

## Fifty bricks (section 5): our sums, an invented answer

- The surprise of a whole answer in bits is the sum over its tokens, and the chance of writing exactly that answer is 2 to the power of minus that sum. This is exact when the model draws its tokens at random, even if mistakes depend on each other.
- 50 bricks: 1 in 1.13 × 10¹⁵.
- "Every gridline takes away a third": on 4.1's line, ten times the budget leaves 68 to 70% of the surprise above the floor (see 4.1's facts). We cut by exactly a third. A sum has one right answer, so its floor is zero.

| Bricks | 50 | 33.3 | 22.2 | 14.8 | 9.9 | 6.6 | 4.4 | 2.9 | 2.0 | 1.3 | 0.87 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Chance | 10⁻¹⁵ | 10⁻¹⁰ | 2 × 10⁻⁷ | 0.0035% | 0.1% | 1% | 4.8% | 13% | 26% | 41% | 55% |

## Arithmetic

0.90¹⁰ = 34.9%, 0.95¹⁰ = 59.9%, 0.99¹⁰ = 90.4%. Assumes that digits fail independently.

## Our own measurements (scripts in `experiments/`, results in `data/`)

- **Digit readers** (`read_digits.py`): convolutional networks of 12 sizes, 89 to 43,210 parameters, 5 seeds each (3 for the four largest), scored on the 10,000 MNIST test images. Average digits correct run from 31% to 98.9%. On fifty-digit numbers, the averages are 0, 0, 0.25, 2.9, 10, 16, 29, 35, 40, 49, 54 and 58%. That's flat, then a climb, not a vertical cliff.
- **"Forty-five of the fifty"**: the third network (493 parameters) on the number shown, `data/example_number.json`. The twelve make 31, 19, 5, 3, 3, 2, 1, 1, 0, 0, 0 and 0 mistakes on it.
- **The network in sections 3 and 4** has 818 parameters (4 channels, seed 4): 90.04% per digit, 35.0% predicted and 34.7% measured for ten digits.
- **The hundred threads** (`pick_hundred.py`): the same 100 numbers read by three networks with 90.0, 94.6 and 99.0% per digit. 34, 57 and 90 come through. After each lock, the first has 91, 81, 73, 65, 57, 54, 49, 44, 40 and 34 left. The hundred was picked to be typical.
- **Adder** (`trace_training.py`, `data/trace.json`): 102,604 parameters, 2,500 steps. At step 1,400 the average chance is 0.80, whole answers are at 10%, and the five digits are at 1.00, 0.99, 0.92, 0.10 and 0.99. The tens digit is at 0.11 at step 1,500 and 0.54 at 2,400. At the end the average is 0.90 and whole answers are at 69%.
- **Six more adders** (`data/trace_seeds.json`): the tens digit is the last to pass 0.2, 0.3 and 0.5 in every run. One never learned it. In two others it shot up earlier, at about step 1,050 and 1,200.
- **Redrawn paper figures** (`data/paper_figures.json`): read from the vector graphics in the papers' PDFs, so values are close but not official.

## Not checked against a source, or our own wording

- "A great many small jumps" may hide in a language model's average: a possibility, not a finding. Schaeffer et al. mention related work by Michaud et al. on p. 9, which we didn't read.
- "The ruler had hidden the progress of the smaller models" for GPT-3: our reading of Fig. 3. The gap from 6.7B to 175B leaves room for a real jump.
- "Nobody can reliably do that for its abilities yet": a general statement. Wei et al. (p. 7) and Du et al. (p. 2) say that such abilities can't be predicted by extrapolation.
- "Thousands of chips": general knowledge about the largest models, and the subject of 4.5.
- Curves tagged "illustration" are made up: 4.1's line where it's redrawn, the row of growing models, the bricks and the lamps. The curve behind the knob goes through our twelve averages, raised to the power L; the gold points that land on it are measured.
