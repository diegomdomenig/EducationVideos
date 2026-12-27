# 14.4 · Facts

Read on **27 December 2026**, papers as PDFs in the version named, web pages as text through a fetching tool that summarises them (marked *web*). **We ran no model, no robot and no proof assistant.** Our one check is listed under "Illustrations".

## To check again in the week of publishing

| Claim | Where it stood on 27 December 2026 | Where to look |
|---|---|---|
| Riemann hypothesis | Checked by computer, repeated by others. No journal found. Clay lists the problem as "Active" | [Clay news](https://www.claymath.org/news/), [Clay's page](https://www.claymath.org/millennium/riemann-hypothesis/), [community repository](https://github.com/leanprover-community/riemann-hypothesis), Wikipedia for leads. Alpöge wrote on 18 December that he might write a readable account (*Wikipedia*) |
| Riemann Proof Atlas (description only) | 3 of 803 units signed twice, 18 December | [arXiv:2612.08225](https://arxiv.org/abs/2612.08225), newest version |
| Navier–Stokes with a force | Checked by computer, mismatch in the written estimates reported, no finished review of the paper found | [OpenAI](https://openai.com/index/navier-stokes-solution/), [arXiv:2610.08144](https://arxiv.org/abs/2610.08144), Clay |
| Unit distances | Checked by nine mathematicians, formalised by others, no journal found | [arXiv:2605.20695](https://arxiv.org/abs/2605.20695) |
| The 722 manuscripts | 3 withdrawn, 14 revised by 7 October. Later counts not found | OpenAI's repository, Retraction Watch |
| Rentosertib | Phase 3 recruiting since 9 September 2026, no results, not approved | [NCT07687459](https://clinicaltrials.gov/study/NCT07687459) |
| "No medicine designed mainly by AI has been approved" | None found. **Zasocitinib** may be decided in the first quarter of 2027, and some will call it one | [Takeda](https://www.takeda.com/newsroom/newsreleases/2026/fda-priority-review-zasocitinib-psoriasis/) |
| Robots | GR00T N1.7 on LIBERO; HumanoidDojo v1 | the two sources below, and whether newer models have been tested on real machines |
| New claims since | On 19 December, a document on the Birch and Swinnerton-Dyer conjecture was released with a formal verification, "an event of comparable importance" (Clay, 23 December, which doesn't name who). That it comes from OpenAI rests on press headlines seen in search results only; the reports weren't read, and the Clay page (read again on 27 December) names nobody. In the description only, in those words | Clay news |

**What a change would break**

| If this happens | These words have to go |
|---|---|
| The trial reports, or is stopped | s01 c1 "in its last big trial", s04 c1 "nobody knows", the plates "about 320 patients" and "Does it help?" |
| An AI-designed medicine is approved | s04 d1 still holds ("when I looked"), but the sign "no approved AI medicine found, end of 2026" should be new |
| The Riemann proof appears in a journal | s03 d1 still holds, s09 b1 allows for it. The plate "not found, end of 2026" has a date |
| Somebody finds a fault in the statement | s01 e1, s03 c1 and d1, s08 a1 and b1 |
| Better results on a real robot | s05 c1 still holds, because it describes one paper from December |

## Corrections and choices against the curriculum entry

- **The opening three.** The entry has two mathematical claims and a robot. The film uses a proof, a medicine and a robot, as in its title. The unit-distance result, checked by outside mathematicians, is spoken in section 3. Of the film's three examples, the Riemann proof has been checked most. We don't say that of the whole field.
- **"Still waiting for independent review"** (Navier–Stokes) needs care. The code compiles, according to a mathematician at Brown, and "the community seems to have the consensus that it is correct" (NPR, 22 September). What's missing is a finished review of the written paper. The entry's research file says "claimed, unconfirmed", which is now too strong.
- **"Lists the problem as open":** Clay's label is now "Active", and on 11 September it wrote that the problem "has apparently been settled".
- **"Scores above 90% … next to an average of about 20%":** never shown together. Section 5 empties the frame in between, and the voice says that they're different tests. The 20% is a tie of three models.
- **"One looked superb in simulation, while real machines told a different story"** isn't what the sources show, because no paper runs the same chores both ways. Dropped.
- **The key idea** has an author. Jason Wei, [*Asymmetry of verification and verifier's rule*](https://www.jasonwei.net/blog/asymmetry-of-verification-and-verifiers-law), 15 July 2025 (revised 3 January 2026), read directly: "The ease of training AI to solve a task is proportional to how verifiable the task is." The voice says "I'm not the first to see it like this", and his name is on the screen and in the description.
- **Sites that refused.** *Nature* (its news article and the *Nature Medicine* page) answered "503", *Science News* "403", PubMed showed a cookie wall, and NPR didn't answer. We left them alone. The trial's facts come from Europe PMC, the new trial from the register's public interface, and NPR's report was read on the site of the station GPB. Nothing rests on the pages that refused.
- **Fairness, after the audit.** Section 8 uses the outside force, a question about the statement. The mismatch in the estimates (Bastounis et al.) is about the written paper and is only in the description. The objection to Anthropic's proof is spoken.

## Section 3: the proof

| In the script | Source |
|---|---|
| 1859, how evenly the primes are spread | Banks 2026, [2612.09198](https://arxiv.org/abs/2612.09198) v1, 5 December, section 1.1: holds if and only if the error in counting primes is "barely larger than the square root of x" |
| Released 20 November 2026 by Levent Alpöge, with Claude | Banks, p. 2. "A mathematician at Anthropic": IEEE Spectrum (*web*) |
| 17 million lines | Banks, p. 2: "175,187 files and about 17.4 million lines" |
| Less than a day, "full confidence" | [Lean FRO and Mathlib Initiative](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/) (*web*), 21 November, 13:55: "We have full confidence that Alpöge's proof of the Riemann Hypothesis is correct." Statement, build and exported proof checked, the last by several independent checkers |
| Dozens of others | Same post: dozens of people reproduced the same export. IEEE: "dozens of other mathematicians repeating the verification too" |
| "The experts I've read treat it as settled" (section 1) | IEEE's quotes: Sutherland, "We know now that the Riemann hypothesis is true"; Margalit, "As much as we can ever be sure of anything"; Buzzard, "proven". One public objection: Nielsen, see below |
| No journal found, "still working out why it's true" | Clay's four criteria and "not yet fully understood by humans" (IEEE, *web*). Clay, 23 December (*web*): human understanding will be "arduous". Banks: the kernel "does not reveal the ideas" (p. 2) |
| The objection (section 8): a definition inside is empty, others looked, it is, and the tick still stands | Schiller, [2611.37492](https://arxiv.org/abs/2611.37492), abstract: confirms that a predicate inside is the constant "True", and that this doesn't "by themselves, invalidate a theorem accepted by a sound verification chain". He adds that his paper is no certification. Hassanat, section 8, agrees. Nielsen's own text wasn't read |
| "Dozens ran checks", and who did | [Sutherland's page](https://math.mit.edu/~drew/grh/), updated 27 November 2026: all checking programs accept, the comparison of the statement passes; the full run began on 20 November and took 122 h 45 min; "The checks were run with Claude Code." In the description |
| In May, points in the plane, nine mathematicians, a shorter version, checked themselves | [OpenAI](https://openai.com/index/model-disproves-discrete-geometry-conjecture/), 20 May 2026 (*web*); Alon et al., [2605.20695](https://arxiv.org/abs/2605.20695), nine authors, "human-verified version". The picture shows a triangular grid, not the proof's own set of points |
| Shorter versions, independently checked (description) | Banks, p. 2 and section 10.2; IEEE. AI-assisted write-ups: Banks, p. 2; "with a lot of help from AI" rests on *Wikipedia* |
| 722 manuscripts, three taken back next day, a wrong sign, two built on it, found by OpenAI itself | [Retraction Watch](https://retractionwatch.com/2026/10/08/openai-withdraws-preprints-722-manuscripts-unsolved-math-problems/) (*web*), 8 October. 372 problems, 14 revised, "roughly 50%" released unconfirmed |

**Disclosure.** Alpöge works at Anthropic, and the film says aloud, at the first mention, that one of Anthropic's models helps to make the series. Banks used Claude extensively to write his paper (his acknowledgments), Hassanat's was drafted with its help, and Sutherland ran his checks with Claude Code. The description says so. The film therefore leans on the Lean organisations, IEEE and Clay.

## Section 4: the medicine

| In the script | Source |
|---|---|
| AI for target and molecule; 71 patients; 12 weeks; mainly safety | Phase 2a trial, *Nature Medicine*, 3 June 2025, [doi](https://doi.org/10.1038/s41591-025-03743-2), abstract read through Europe PMC (PMC12353801). 18 + 18 + 18 + 17. Primary endpoint: share with at least one adverse event, 72.2, 83.3, 83.3 and 70.6% (placebo) |
| Highest dose, 18 people, lungs "a little better than before" | Same: forced vital capacity +98.4 ml (95% interval 10.9 to 185.9), placebo −20.3 (−116.1 to 75.6) |
| Side effects put down to the treatment: 5 of 17, 9 of 18, 11 of 18, 14 of 18 (white bars); "the authors call it safe" | Same, table and conclusion: "safe and well tolerated". Stopped because of side effects: 2, 1, 5 and 4. Liver injury in 3 of 18 with the highest dose |
| Limits | Same, discussion: "small cohort size of each arm", all participants in China, "short period of follow-up". Several authors are employees of the sponsor, Insilico Medicine |
| New trial, about 320, a year each, until late 2029 | Registry data for NCT07687459, read directly: phase 3, randomised, masked, recruiting, start 9 September 2026 (actual), 320 (estimated), primary completion 30 October 2029 (estimated). 52 weeks, 47 centres in China, "has not been approved by any regulatory authority": [Insilico](https://insilico.com/news/xmjsn4l091-insilico-initiates-phase-iii-clinical-tr) (*web*), 7 July 2026 |
| "Last big trial" | Phase 3 usually comes before approval. The frog's wording is ours |
| No approved medicine designed mainly by AI | None found. A search, not a proof. Zasocitinib: application accepted 14 September 2026, phase 3 goals met, decision expected in the first quarter of 2027 (Takeda, from search results). How it was designed wasn't checked at a primary source, so the film and the description don't say it |

No advice, no promise, and nothing about how molecules are made.

## Section 5: the robot

| In the script | Source |
|---|---|
| 97 out of 100, by the maker, can be downloaded | [NVIDIA, Isaac-GR00T, LIBERO README](https://github.com/NVIDIA/Isaac-GR00T/blob/main/examples/LIBERO/README.md), read directly: GR00T N1.7, 195/200, 195/200, 197/200, 189/200. **Our sum:** 776/800 = 97.0%. The model was fine-tuned on LIBERO demonstrations first. (Its table prints 97.65 and 98.45% where the counts give 97.5 and 98.5) |
| It's a simulation | Same, and [2611.23517](https://arxiv.org/abs/2611.23517), section I |
| Tougher version (description) | [2611.23517](https://arxiv.org/abs/2611.23517), section I: on LIBERO-PRO, several strong models "score zero on almost every" cell with moved objects or changed tasks, and the best averages 0.11. GR00T N1.7 isn't named there |
| Another team, five models, real robot on two legs, four chores, best about one in five | Guo et al., *HumanoidDojo*, [2612.11989](https://arxiv.org/abs/2612.11989) v1, 7 December, section 5.5 and Table 6: π0.5, Xiaomi-Robotics-1 and XR-1 20.0% each, Ψ0 10.0, GR00T N1.7 0.0. Unitree G1 (section 3.3). Drawer, cushion, waste bin, toy and basket (Table 10) |
| Different tests | Section 3.3: the real tasks "have no one-to-one simulated counterparts, this setting assesses performance on physical tasks rather than transfer on matched tasks" |

- The number of tries per real chore isn't clearly stated. All values are multiples of 20%, so it may be only five. The film says "about".
- GR00T N1.7 is in both tests, with 97% and 0%. **The film doesn't say so**, because it would invite the wrong comparison. The description does, with the warning. The 97 and the "1 in 5" are never in the same picture.

## Section 6: the ladders

| In the script | Source |
|---|---|
| "For a first run", a thousand processors for an hour | Sutherland in IEEE (*web*): "about an hour running on around 1,000–1,500 cores". His full run took 122 h 45 min, see above |
| Hundreds of patients and a year with each | The register, above |
| Somebody puts the toy back by hand | HumanoidDojo, section 3.3: "trials involve manual resets and safety supervision" |
| "Progress is fastest where checking is cheap", and practice against a cheap check | Wei 2025, above. That the three frogs jump equally high is **assumed**: the picture explains the thought and is no evidence. In the film, each jump has the same height for all three (1.2 to 2.6 units), and the rungs are 1.0, 1.7 and 2.5 apart |
| AlphaFold had decades of measurements to learn from | Jumper et al. 2021, abstract (Europe PMC): "enormous experimental effort", "around 100,000 unique proteins", "months to years of painstaking effort"; the Protein Data Bank began in 1971 ([RCSB](https://www.rcsb.org/pages/about-us/history)) |

## Section 7: the leaf (ours)

A row is a list of sizes, front first. The leaf says: no frog on the log has a bigger one in front of it. The machine empties every row.

- **By hand.** The leaf could only be false if there were two frogs on the log, the bigger one in front. After the cymbals, there are none. So it's true for every row, however long.
- **By computer.** [`experiments/empty_log.py`](experiments/empty_log.py) goes through all 19,531 rows of up to six frogs in five sizes. First leaf: true for the cymbals and for a real sorter, false for a machine that does nothing. With "every frog that was there before is still on the log": true only for the real sorter.
- **No proof assistant was used.** The film doesn't claim that Lean has checked our leaf.

This is a well-known trap in specifying programs. The frogs, the machine and the wording are ours.

## Section 8: who reads the leaf

| In the script | Source |
|---|---|
| The leaf is short, written about three years earlier, by others | The definition in Mathlib is two lines (read in the library's source, `RiemannZeta.lean`). IEEE (*web*): "had been formulated independently about three years before". The words on the screen, "Every non-trivial zero of the zeta function has real part one half", are ours |
| The computer compared the two | Lean post (*web*); Banks, section 10.2. That the statement is the intended one "is a judgment that belongs to the reader" (Banks, p. 36) |
| Three of 803 pieces (description only) | Hassanat, [2612.08225](https://arxiv.org/abs/2612.08225) v2, 18 December, abstract and section 7. For the leaf, "Neither approving reviewer describes themselves as an analytic number theorist" (p. 14); the second one isn't independently verified |
| OpenAI, 8 September, a fluid pushed from outside, with a version for the computer | [OpenAI](https://openai.com/index/navier-stokes-solution/) (*web*): smooth external force, statements (C) and (D) of the prize problem, Lean files released |
| The official wording allows the push; some say it isn't the question they most wanted | [*Scientific American*](https://www.scientificamerican.com/article/did-openai-solve-the-wrong-navier-stokes-problem/), 21 September 2026 (*web*): Silvestre, "The Clay problem is settled, but the main problem for the Navier-Stokes equations is not." Córdoba: a force "makes complete sense". [Clay](https://www.claymath.org/news/navier-stokes-announcement/), 11 September |
| The paper claims more in places (description only) | Bastounis, Circelli & Hansen, [2610.08144](https://arxiv.org/abs/2610.08144) v1, 6 October, section 3.1, Example 3.1. "We do not make claims about the correctness of OpenAI's NL proof" (p. 2). A preprint |
| The computer said yes; consensus (background, not in the film) | Javier Gómez-Serrano, Brown, in NPR, 22 September, read on GPB's site (*web*) |
| Why, not only that | Margalit in IEEE: "human understanding is the whole point" |

## Section 2 and the description

| In the script | Source |
|---|---|
| AlphaFold: 2020, *Nature* 2021, used all over the world | [Google DeepMind](https://deepmind.google/science/alphafold/) (*web*): over 3 million researchers in 190+ countries in 2025. **Said by the maker** |
