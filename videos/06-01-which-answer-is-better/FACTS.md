# 6.1 · Facts

Papers were read on 2026-12-26 as arXiv PDFs. Page numbers are those of the PDFs. No network was trained.

## The wire, computed by [`experiments/beads.py`](experiments/beads.py) into [`data/beads.json`](data/beads.json)

All votes are invented. The rest is arithmetic.

| What | Value |
|---|---|
| Rule | Every point of gap doubles the odds, as in 1.2 (section 2): chance = 1 / (1 + 2^−gap) |
| Gaps 0, 1, 2, 3 | 50%, 66.7%, 80%, 88.9%: odds of 1, 2, 4 and 8 to 1 |
| Longer against short | 12 to 3, four to one: a gap of exactly 2 |
| Short against "Until it's done." | 10 to 5, two to one: a gap of exactly 1 |
| Longer against "Until it's done." | never compared; the gap is 3, so 8 to 1 is predicted |
| Places, with the short answer at 0 | 2, 0, −1. Vote by vote, with shrinking steps, the script reaches 1.999, 0, −0.999 |
| An imagined crowd of cooks | 6 to 9 and 12 to 3: places −0.58, 0, −2, so the first two change places |

**The push.** The surprise at a vote is log₂(1/p), where p is the chance the wire gave to the winner. Its slope with respect to the winner's place is −(1 − p), and + (1 − p) for the loser's place. Going downhill, the winner moves right and the loser left, each by step × (1 − p). Checked by nudging: at a gap of 2 the slopes are −0.200 (expected vote) and −0.800 (upset).

- So the push is **not** the surprise itself, which is 0.32 bricks for the expected vote and 2.32 for the upset. It's the chance that had gone to the other side. The voice says that the upset is a surprise and names the push separately.
- It's the blame on the score in 1.2 (section 5): "exactly the share that went to the wrong word".
- With two answers per vote and powers of 2, bits give a slope of exactly 1 − p. With powers of *e* and natural logs it's the same. A gap of 2 is then 1.386.
- At rest: 12 × 0.2 = 3 × 0.8 = 2.4, and 10 × ⅓ = 5 × ⅔ for the other pair. The pairs balance separately, because three beads and two compared pairs form no ring.
- Equal and opposite pushes leave the beads' centre where it was. From a common start, they rest at 5/3, −1/3 and −4/3, and that's what the animation shows before the wire slides to 2, 0 and −1. Its path is the script's own for ten passes, then eases to those places.
- "They stay where they are" needs small steps, as the voice says: with a full step, one upset takes the gap from 2 to 0.4.
- "Half a step" and "0.2" are in units of a step size that is our choice. Single votes make the beads quiver; they settle only with small or shrinking steps.
- Adding the same number to all places changes no gap and so no chance.

**Eighty percent.** Of any one pair, a judge names one answer. If 80% prefer it, the judge matches a person drawn at random 80% of the time, and naming the other one gives 20%. Two people drawn at random would agree on 0.8² + 0.2² = 68% of votes.

**Eighty-two percent** (description only). If two people drawn from the same crowd agree on a share *a* of all pairs, no judge can match a person of that crowd on more than (1 + √(2a − 1)) / 2. For a = 0.708 that's 82.2%, reached if every pair is equally divided. This is our derivation, and the description says so. With ±2.6, the ceiling lies between 80 and 84. It treats the two people as independent draws, and ignores the ±2.6 in the 70.8.

## Christiano, Leike, Brown, Martic, Legg & Amodei 2017, [arXiv:1706.03741](https://arxiv.org/abs/1706.03741)

| Claim | Source |
|---|---|
| OpenAI and DeepMind, simulated robots | p. 1, authors and abstract (also Atari games) |
| Comparing is easier than scoring | §3.3, p. 10: "we found it much easier for humans to provide consistent comparisons than consistent absolute scores, especially on the continuous control tasks" |
| Bradley-Terry and chess | §2.2.3, p. 5: "This follows the Bradley-Terry model", and "the difference in predicted reward of two trajectory segments estimates the probability that one is chosen over the other by the human" |
| Scores have no zero | §2.2.1, p. 5: "the position of the rewards is underdetermined by our learning problem" |

Unused: they assume a 10% chance that a person answers at random (p. 5).

## Stiennon et al. 2020, OpenAI, [arXiv:2009.01325](https://arxiv.org/abs/2009.01325)

| Claim | Source |
|---|---|
| "Almost sixty-five thousand comparisons" | p. 3: 64,832 comparisons on the TL;DR dataset, posts from Reddit. Figure 6, p. 8, calls the full training size "64k" |
| How the judge is built and trained | §3.4, p. 6: "a randomly initialized linear head that outputs a scalar value"; loss −log σ(difference) |
| The judge matches a person 70% of the time | Table 21, p. 37: 69.7 ± 1.1, the judge with 6.7 billion numbers, on pairs written by the 6.7B supervised model |
| Two people agree 71% of the time | Same table: 70.8 ± 2.6. The difference is within the error |
| A person and the majority of at least three others: 73% | Same table: 73.1 ± 2.9 |
| "Trained to judge the way the researchers did" | §3.3, p. 5: "We train all labelers to ensure high agreement with our judgments" |
| Some misses are the judge's own | §4.3, p. 8: it prefers an improvement that shortens a summary 62.6% of the time, people 76.4%. The paper doesn't split the misses, and the walls carry no number for it |
| A judge only compares answers to one question | p. 6: the loss takes two summaries of the same post x, so each question's scores can slide on their own |
| Scores are shifted afterwards | p. 6: normalised so that the reference summaries have a mean of 0 |

Other agreement figures there: 72% between labelers over the training corpus, 73 ± 4% between researchers on a subset, about 65% on the hardest pairs (p. 20 and p. 19). In Table 20, p. 36, for a smaller model's summaries, the judge gets 70.8 and two labelers 68.6. So "seven in ten" holds in both tables. We use Table 21 because both numbers come from the same kind of pairs.

## Ouyang et al. 2022, InstructGPT, [arXiv:2203.02155](https://arxiv.org/abs/2203.02155)

- §3.5, p. 8: "with the final unembedding layer removed, we trained a model to take in a prompt and response, and output a scalar reward". This is the table that's taken away in section 4. Stiennon et al. speak of adding a head.
- p. 8: labelers agree 72.6 ± 1.5% of the time. p. 9: "the RM loss is invariant to shifts in reward". Neither is in the voice.

## Bradley & Terry 1952, and chess

- *Rank Analysis of Incomplete Block Designs: I. The Method of Paired Comparisons*, Biometrika 39(3/4), 324–345. Title, authors, year and pages checked in Crossref; the paper itself is behind a paywall and **we haven't read it**. Their being statisticians is general knowledge.
- Chess: expected score = 1 / (1 + 10^(−D/400)), so 400 × log₁₀ 2 = 120.4 points double the odds, and 200 points ahead means 76%. The update is K × (result − expected), so a win earns K × (1 − expected): the same push. Formula from Wikipedia, *Elo rating system* (read 2026-12-26), which cites Elo 1986, p. 141.
- "The usual formula": Elo first assumed a bell curve. The US federation changed to this one, and the world federation uses an approximation to it, according to the same article. Every organisation differs in detail. A draw counts as half a win, so in chess the "chance" is an expected score.
- Zermelo in the 1920s: Wikipedia, *Bradley–Terry model*. Not checked at the source.

## Illustrations. Label them on screen

- All votes about the egg, the cooks included. Where the new answer lands in section 4, and the beads on their threads. The robots' clips are our drawing. Which cards of the two walls light up means nothing.
- The strained bead in the last picture stands for 6.2's question. It shows no result.

## Our wording, or our choices

- The chance and the pushes are the same with *e* and with 2; only the marks differ. A gap of 2 becomes ln 4 = 1.386.
- Seven minutes for a soft egg and ten for a hard one is ordinary kitchen advice; it depends on the egg.
- "Those same numbers read every answer, so the next one lands somewhere else, too" is why a model can judge new answers. How well it does so has to be measured, which is section 5. The paper evaluates its judges on validation sets; for Table 21 it doesn't repeat that the pairs were kept out of training.
- The reward model is trained on pairs that mostly got a single vote (Stiennon, p. 20: "we usually collect only one label per comparison"). Fifteen votes for a pair are for the picture.
- One number per answer is an assumption. Votes that run in a ring can't be fitted exactly.
