# Facts for 3.6

Papers were read on 2026-12-26 as arXiv PDFs, by page: Brown et al. 2020, Min et al. 2022 (v2), Wei et al. 2023 (v2), Pan et al. 2023, Todd et al. 2023 (v2), Hendel et al. 2023 (v1), von Oswald et al. 2022, Shen et al. 2023 (v5), Halawi et al. 2023. Of the longer ones we read the pages named here. We trained nothing and ran no model.

## The flipped labels

| Claim | Source |
|---|---|
| Models of different sizes were given flipped labels; 16 examples per class, so 32 in a prompt; 100 test items per dataset | Wei et al., p. 3, section 2.3; p. 4 |
| Film reviews (SST-2), honest → all flipped. PaLM-8B 84 → 60. PaLM-540B 97 → 38. Not in the script: GPT-3 davinci 96 → 52, text-davinci-002 97 → 8 | Wei et al., p. 22, Figure 16, top row. **Read from the figure**, see below |
| Scores count the true label, so a model that follows the flip scores low | Wei et al., p. 4 |
| Averages over all datasets, for comparison: text-davinci-002 "drops from 90.3% with 0% flipped labels to just 22.5%"; GPT-3 models reach guessing accuracy but don't go below it; "we consider all GPT-3 models to be 'small'" | Wei et al., p. 4 |
| PaLM: 8, 62 and 540 billion weights, same training data and protocol | Wei et al., p. 3, section 2.2 |
| davinci is 175 billion | Wei et al., p. 3: sizes "seem to correspond" (after Gao et al.). OpenAI hadn't confirmed them |
| Flan-PaLM-540B, which is PaLM trained further on instructions, on film reviews: 97 → 76 | Wei et al., p. 25, Figure 20, read from the figure. On two other datasets it falls far below guessing, so "never below a coin flip" would be wrong; Figure 7 is an average |

**How the figure was read.** The curves are vector drawings, so the points can be taken from the PDF and scaled with the axis. The same method gives 90.3 and 22.5 for text-davinci-002 in Figure 2, which are the numbers in the text, and whole percentages for the single datasets, as it should with 100 items. The values are in [`data/flipped_labels.json`](data/flipped_labels.json).

On film reviews, PaLM-62B followed the flip about as often as PaLM-540B (36 against 38), so the script compares only the smallest and the largest.

## What examples are for

| Claim | Source |
|---|---|
| GPT-3, three-digit addition: 34.2% without examples, 65.5% with one, 80.4% with fifty | Brown et al., p. 23, Table 3.9. Fifty: Table H.1, column K |
| "no weight updates are allowed" | Brown et al., section 2, on few-shot |
| Random labels cost 0 to 5 points for nearly all models (2.6 on average in classification, 1.7 in multiple choice) | Min et al., p. 4, section 4.1. Six language models, each with two methods |
| Labels do matter in some settings: always-wrong labels cost GPT-J nearly 10 points in classification | Min et al., p. 5, section 4.2. Not in the script |
| Large models take the mapping from the examples, small ones lean on the meaning of the labels | Wei et al., p. 4 and 5 |
| Two jobs: recognising the task hardly improves with larger models or more examples, learning a new mapping comes with scale. Classification tasks only | Pan et al., abstract and p. 5 |

"Pointing" and "a new rule" are our words. That one worked sum can't teach addition is our argument, not a result.

## Function vectors

| Claim | Source |
|---|---|
| Averaging the river (their hidden state) at the last token over many prompts, and adding it to a prompt without examples, sets off the task: 24.3% for opposites in GPT-J at layer 12 | Todd et al., p. 2, section 2.1 |
| The better version: the average output of the 10 heads with the strongest effect, added up | Todd et al., p. 4, section 2.3 and footnote 1; averages over 100 prompts with ten examples: appendix |
| Those heads look mainly at the examples' answers | Todd et al., p. 4, Figure 3b |
| "The word 'fast' means" → "slow" | Todd et al., p. 1, Figure 1. Their example, drawn as a diagram |
| The word "x", means: 1.5% → 55.2% opposites, poured in at layer 9 of 28 | Todd et al., p. 6, Table 3 and the text beside it. Counted if the opposite turns up within five tokens |
| Only words that the model gets right with ten examples are counted | Todd et al., p. 5, section 3.1. Table 3 doesn't repeat it; we assume that it holds there too |
| Little effect in late layers; the vector triggers later computations | Todd et al., p. 5, Figure 4 and the text |
| "FVs are not yet a complete accounting of how ICL works" | Todd et al., p. 9, section 5 |
| GPT-J: 6 billion weights, 28 layers, 16 heads; its river has 4,096 numbers | Todd et al., p. 5, Table 1; the width is from the published model's configuration file |

## The map

| Claim | Source |
|---|---|
| Task vectors for 18 tasks, 50 per task, from different examples, LLaMA 7B; each task forms its own cluster in a two-dimensional t-SNE plot | Hendel et al., p. 3, section 3.2; p. 4, Figure 5 |
| One such vector, put into a run without examples, keeps about 80 to 90% of the usual accuracy; without it 10 to 20% | Hendel et al., p. 4 and Figure 4. Our bars stand at 87 and 15, the label gives the range |
| The tasks are simple, and the answers are single tokens | Hendel et al., p. 6 |

They use the whole hidden state in a middle layer and not selected heads, and they don't average, so their vectors and Todd's aren't the same thing. The script keeps them apart. The figure is a bitmap: we read the middle of each cluster by eye and scatter fifty dots round it. The caption on screen must say "redrawn after".

## Is it gradient descent?

| Claim | Source |
|---|---|
| One linear self-attention layer (no softmax) can do exactly one step of gradient descent on a regression loss | von Oswald et al., Proposition 1 |
| Trained models with several layers do better than the same number of plain steps, and match a variant called GD++ | von Oswald et al., p. 6 and 7, Figure 3 |
| Those models were trained on the puzzle itself; the hand-made weights don't look like those of real models | Shen et al., p. 3 and 4, section 3 |
| Plain gradient descent on the averaged loss doesn't depend on order; learning from the prompt does (LLaMA 7B) | Shen et al., p. 5, section 4 and Figure 4 |
| Fine-tuning on the same examples changes the guesses in another way | Shen et al., p. 1, abstract; p. 8, section 5.2 |
| "the equivalence between ICL and GD remains an open hypothesis" | Shen et al., p. 1, abstract |

The order argument is about plain, averaged gradient descent. Taking the examples one by one does depend on order, and Shen et al. found that the prompt is still more sensitive (p. 6). A claim that real language models do it was made by Dai et al. 2022, cited there; we haven't read that paper.

## Where the wrong labels win

| Claim | Source |
|---|---|
| Eleven open models, among them GPT-J. With right and wrong labels, the readings halfway up are alike and part in later layers (13 to 14 of 28 in GPT-J) | Halawi et al., p. 2 and the section on critical layers |
| Removing five heads that copy wrong labels closes the gap by 38.9% on average | Halawi et al., p. 2 and 7 |

The two curves on screen are a sketch of that shape, and carry that tag. The paper's lists had permuted labels on 14 datasets, film reviews among them.

## Simulated or sketched

- The film reviews and their stamps, the prompts, the hundred opposites, and the sum 314 + 528 = 842 (and 236 + 471 on screen).
- The point that moves on the map, its bar and its islands. Nobody measured this path. We say so in the narration ("the journey is my drawing").
- The line that swings to its points, and the shifting bars when examples are shuffled.
- The curves after Pan et al. and Halawi et al. ("sketch after"), the ropes in section 7, and the bars after Shen et al.
- The slices of the river and the ten heads' places in GPT-J.

## Not checked, or assumed

- That the answers "light" and "slow" would come from GPT-J in exactly our prompts.
- That no other large model behaves differently: the flipped-label results are from 2023, and later models weren't looked up.

## Corrections to the curriculum entry

- "Large ones follow faithfully" is too strong. The original 175-billion GPT-3 stops at guessing, and PaLM-540B follows on about six film reviews in ten. Some OpenAI models follow nearly always (code-davinci-002 97 → 6).
- Instruction training makes models less willing to follow flipped labels, so "who obeys" isn't a matter of size alone.
- "A few" examples were fifty in GPT-3's sums, and one example gave 65.5%, rounded to 66.
- The key visual asks for real activations. We draw the path as an illustration and show a published figure of task clusters beside it.
- Function vectors point to a task that the model knows. The papers don't show them carrying a rule that's new, such as the flipped labels.
- Halawi et al. traced wrong labels through the layers, which the entry doesn't mention.
- Added sources: Pan et al. 2023 for the two jobs, Halawi et al. 2023, von Oswald et al. 2022 for the claim itself, and Hendel et al. 2023 for the map.
