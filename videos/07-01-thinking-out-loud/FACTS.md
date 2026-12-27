# 7.1 · Facts

Papers were read on 2026-12-26 as PDFs, in the versions given. Page numbers are those of the PDFs. No language model was trained or run.

## Our own pictures (tag "illustration")

- **The calculation:** (((3 × 4 − 5) × 2 − 8) × 3 − 10) × 4 − 19 = 13, with the results 12, 7, 14, 6, 18, 8, 32, 13. Eight steps, checked in `scenes/kit.py`. Cut after 14 and after the second 8, it makes pieces of three, three and two.
- **Its shortcut:** 12 × 24 − 120 − 96 − 40 − 19 = 13. The products don't wait for each other, so this chain isn't forced to be deep.
- **The wrong answer 29**, the coloured floors, the notes, the lifts and the branching calculation are drawings.
- **The slip in section 8:** with 8 instead of 7 in step two, the rest is 16, 8, 24, 14, 56, 37.
- **The tower that manages three steps** is a toy. We found no source that says how many steps a real model does per climb.
- **The doubling block on the tenth floor** and a number that's ready on the fiftieth are an example in words. Biran et al. give evidence for something like it in questions about facts, not in arithmetic.
- **The answer without and with paper in section 1** is ours, not a model's output.
- **The sum in the description,** 47,586 + 52,414 = 100,000: every pair of digits adds up to 9 except the last (10).

## Wei et al. 2022 ([2201.11903](https://arxiv.org/abs/2201.11903)), v6

| Claim | Source |
|---|---|
| 2022, Google. The first version is from January; the apples and the 56.9% first appear in version 3, June 2022 (found by the auditor) | arXiv; p. 1 |
| Both prompts in Figure 1 start with the same example, the tennis balls: once with "The answer is 11.", once with its lines | Figure 1, p. 1 |
| The cafeteria question; answers "The answer is 27." and "They had 23 - 20 = 3. They bought 6 more apples, so they have 3 + 6 = 9. The answer is 9." | Figure 1, p. 1. The figure doesn't name the model |
| Eight examples, the same ones with and without the lines | §3.1, p. 3 |
| PaLM 540B on GSM8K: 17.9 → 56.9% | Table 1, p. 20; Table 2, p. 21; rounded to 18 and 57 in Figure 2, p. 2 |
| Finetuning isn't involved; the weights stay the same | §1, p. 2 |
| Smaller models gain nothing or lose; "fluent but illogical chains of thought" | §3.2, p. 4; Table 2, p. 21 |
| One-step problems (SingleOp), PaLM 540B: 94.1 → 94.1% | Table 3, p. 21 |
| Dots "equal to the number of characters in the equation needed to solve the problem" | §3.3, p. 6 |
| LaMDA 137B on GSM8K: standard 6.5, chain 14.3, dots 6.4, lines after the answer 6.1% | Table 6, p. 23 |

PaLM 540B has 118 layers: Chowdhery et al. 2022, *PaLM* ([2204.02311](https://arxiv.org/abs/2204.02311)), Table 1, §2.1.

## Kojima et al. 2022 ([2205.11916](https://arxiv.org/abs/2205.11916)), v4

- **The problem on the sheet in section 7**, about Adam's candy, word for word: a MultiArith problem from Table 12, PDF page 19 (again in Table 14, page 26). The right answer is 28.
- text-davinci-002 on MultiArith, Table 4, p. 8: no sentence 17.7; "Let's think step by step." 78.7; "Don't think. Just feel." 18.8; "Abrakadabra!" 15.5 (spelt like this). The voice says eighteen, seventy-nine and "about sixteen". Another model and an easier test than Wei's 57; the voice says so.
- Eight examples with their lines on the same test: 93.0%, Table 2, p. 6.
- GSM8K: 10.4 → 40.7%, Table 1, p. 6.
- The sentence is put at the start of the model's answer, and a second prompt then asks for the number (§3.1, pp. 3–4).

## Biran et al. 2024 ([2406.12775](https://arxiv.org/abs/2406.12775)), v2

- "The spouse of the performer of Imagine is", John Lennon, Yoko Ono: p. 1. It's the paper's running example. It doesn't say that a particular model failed on it.
- The wrong cases are questions where the model answers both halves correctly on their own, but not the whole (§2.2, p. 3).
- First step in the early layers, second in the mid to upper layers: §§3–4, pp. 4–6. This was decoded in only part of the cases (41 to 78% for the first step), so the voice says "tended to".
- Putting the river back lower down ("back-patching"): §6, pp. 7–8. Share of wrong cases for which at least one pair of layers gives the right answer, Table 5, p. 8, for the first and second place where it was tried:

| Llama 2 7B | Llama 2 13B | Llama 3 8B | Llama 3 70B | Pythia 6.9B | Pythia 12B |
|---|---|---|---|---|---|
| 41.0 / 42.5 | 32.4 / 36.1 | 38.8 / 47.2 | 57.3 / 57.8 | 66.3 / 56.4 | 63.2 / 61.8 |

  We use the better of the two for each model, so 36 to 66. There's no control in the paper for how often trying so many pairs would succeed by luck.
- "Run out of floors" is the authors' reading too: it "could point to an inherent limitation" where the model "'runs out' of layers" (p. 7).

## Is it proven? Feng et al. 2023 ([2305.15408](https://arxiv.org/abs/2305.15408)), v5

**Proven, given an assumption.** Theorem 3.1, p. 4: if TC⁰ ≠ NC¹, then for any prime p, any depth L and any polynomial Q, there's a length n at which no transformer of depth L and width up to Q(n), with precision growing like log n, can evaluate all calculations with brackets modulo p. The paper calls the opposite "widely regarded as impossible" (p. 4). It isn't proven.

**Proven by construction.** Theorem 3.3, p. 5: with written steps, one step per line, for every length there is a transformer with 5 layers, 5 heads and the same width that does it. The numbers inside may differ from length to length. Nobody trained that one.

**Measured.** §5.2, pp. 8–9: trained small transformers with 3 layers were near perfect with written steps; with 3 to 5 layers and no steps they did much worse, and worse with length.

**Why it fits our picture.** "The effective depth is no longer L since the generated outputs are repeatedly looped back to the input" (p. 5).

**A leading explanation only.** That this is what limits real chatbots on real questions. Theorems say what no setting of the weights can do, for long enough inputs. They don't say at what length a model with 118 layers fails. The authors leave open why a prompt sets the writing off (§7, p. 10).

Merrill & Sabharwal ([2310.07923](https://arxiv.org/abs/2310.07923), v5), pp. 1–3, give the general picture: without steps, only problems inside TC⁰; with a number of steps that grows with the length, strictly more, under similar assumptions.

**Chains like ours are shallow.** Liu et al. 2023, *Transformers Learn Shortcuts to Automata* ([2210.10749](https://arxiv.org/abs/2210.10749), v2), Theorem 2 (informal, §3): a machine with finitely many states whose steps are "solvable" can be simulated by a transformer of constant depth at any length. Adding, subtracting and multiplying by known numbers modulo a prime is of that kind; this last step is our own reasoning. For whole numbers without a limit we haven't looked up a source, hence "in principle".

**Dots.** Pfau et al. 2024 ([2404.15758](https://arxiv.org/abs/2404.15758)), v1: transformers trained specially can use filler dots on two artificial tasks; commercial models don't gain from them (pp. 1–3). So "the extra climbs alone didn't help" is said of Wei's model only.

## Corrections to the curriculum entry

- **Long addition is the wrong key picture.** By hand every carry waits for the one before, but a carry can be found without waiting: look past all the columns that add up to nine, to the first that doesn't. In theory a fixed, small number of layers is enough for addition of any length (a known result, stated here from general knowledge, not looked up). Our own chain has a shortcut as well (multiply it out), and the voice says so: that's the way into section 5. The theorem is about calculations with brackets of every kind. Addition is in the description.
- "Eight worked examples took one large model from about 18% to 57%" needs its comparison: the 18% also had eight examples, with answers only.

## Not checked

- That many of today's models write before answering without being asked is general knowledge here. 7.3 to 7.5 source it.
- That "Let's think step by step" was passed around widely is general knowledge too.
