# 8.4 · Facts

Read on 2026-12-26, papers as PDFs; page numbers are those of the PDFs. We read the main text of Power et al., Nanda et al. and Zhong et al. and parts of their appendices, and searched and read passages of the others. None was taken from a summary, except where it says so.

## Worked out by us

No network was trained or run. Everything geometric comes from cosines and sines. To check: the score of hour c for the answer s, on a ring with n hours and spacing k, is cos(2π · k · (s − c) / n).

| Claim | Computed |
|---|---|
| 17 + 105 = 9 on 113 hours | 122 − 113 = 9. Hours run from 0 to 112 |
| Nearly thirteen thousand sums | 113 × 113 = 12,769; 30% is about 3,831 |
| One ring of twelve, answer 5 | scores 1 at 5; 0.866 at 4 and 6; 0.5 at 3 and 7; 0 at 2 and 8; below zero from 9 round to 1 |
| One ring of 113: neighbours 0.998 | 0.99845 |
| Second ring, five hours a step | 1→5, 2→10, 3→3, 4→8, 5→1, 6→6, 7→11, 8→4, 9→9, 10→2, 11→7, 12→12 o'clock |
| Ten plus seven on the second ring | 2 + 11 = 13, one o'clock, where 5 sits (5 × 5 = 25 = 1) |
| "Nearly opposite" | 4 and 6 are 150° away from 5 on the second ring; scores −0.866 |
| Both rings added, by distance from the answer, 0 to 6 | 2, 0, 1, 0, −1, 0, −2. So nothing but the answer gets more than 1 |
| Five waves, spacings 14, 35, 41, 42, 52, equal strength | 5.00 at 9; next 2.59 at 25 and 106; then 2.39 at 31 and 100 |
| First wave: fourteen crests nearly equally high | 14 turns in 113 hours; 0.998 eight hours away (also Nanda et al., p. 14) |
| Pizza: 10 and 7 → 8:30, doubled 17 = 5; 12 and 5 → 2:30, doubled 5 | halfway angles; 10 and 4 are opposite and cancel |
| "However many hours each one is": twelve equal steps lead back to the start | 12 · k is a multiple of 12 for every whole k, so 17 steps end where 5 steps do |
| Five waves, elsewhere | lowest −3.77 at 110. Between whole hours the sum reaches 4.03, so the film draws the sum only at whole hours |
| Hands of 10 and 7: up 0.50, across −0.87; up −0.87, across −0.50 | sines and cosines of the hours |
| Description: two numbers four hours apart | the halfway point is at 0.01 of the full length on the ring with step 14, 0.88 with step 52. On twelve hours, odd steps never rescue a pair of opposite hands, so the film doesn't show a rescue there |
| Description: guessing costs 4.73 | ln 113 = 4.727 |
| Description: 8 + 9 | 4 + 9 = 13, one o'clock, the seat of 5 |

**Illustration** (invented shapes): the learning curves and the table turning white, the "waves removed" slider, the tangle of the crib sheet, the thicket, the scales, the picture for Prieto et al., the thirty-two small discs, the coil of numbers. The cloud that turns into a ring is built from the paper's spacings, not from the network's weights.

## The story

| In the script | Source |
|---|---|
| Noticed at OpenAI, similar task; "grokking" | Power et al., [arXiv:2201.02177](https://arxiv.org/abs/2201.02177), 6 January 2022, pp. 1–2. Mostly tables with 97 hours, a network with 2 layers (p. 6) |
| Description: holiday, forgot to stop | [Quanta, 12 April 2024](https://www.quantamagazine.org/how-do-machines-grok-data-20240412/): the team member "went on vacation and forgot to stop the training". This is Quanta's telling; the direct quote from team leader Alethea Power is "And by lucky, I mean forgetful." Not in the paper |
| Description: days instead of hours | [MIT Technology Review, 4 March 2024](https://www.technologyreview.com/2024/03/04/1089403/large-language-models-amazing-but-nobody-knows-why/) |
| Origin of the word | Quanta: Robert A. Heinlein |
| Description: about a thousand times as long | Power et al., p. 1, Figure 1 caption (division mod 97: under 10³ against close to 10⁶ steps), and p. 2 |

## Nanda et al. 2023, [arXiv:2301.05217](https://arxiv.org/abs/2301.05217) v3, ICLR 2023

| In the script | Where |
|---|---|
| Neel Nanda and four colleagues | p. 1: Chan, Lieberum, Smith, Steinhardt |
| 113 hours, 30%, one layer, 128 numbers, 512 neurons | p. 3 |
| Numbers are only names | p. 3, one-hot inputs |
| 1,400 rounds, by heart | p. 9, "Memorization (Epochs 0k–1.4k)" |
| Around 10,000, nearly everything right | p. 3: "After around 10,000 epochs, the network generalizes and test accuracy increases to near 100%" |
| Description: not one single step | p. 3, Figure 2: in five runs test accuracy creeps up early and then climbs over a few thousand rounds, between roughly 4,000 and 12,000. **Read off the figure** |
| 56 spacings, five used: 14, 35, 41, 42, 52 | p. 4: six stand out in the lists, five are used later on |
| Only the five waves kept: a little surer | p. 7: loss falls 70%, to 7.24 · 10⁻⁸ |
| Waves shut off: no better than guessing | p. 8: loss 5.27, "worse than uniform" |
| Waves taken out, tested on the old sums | p. 8, "excluded loss", measured on the training data |
| Hurts more and more from 1,400; waves in place by 9,400 | p. 9, "Circuit formation (Epochs 1.4k–9.4k)"; "the circuit is formed well before grokking occurs". That removal does hardly any harm at 1,400, and is worse than guessing by about 9,000, is **read off Figure 7** |
| Only the waves can already do the sums at about 9,500, while the whole network gets the new ones wrong | p. 8, "restricted loss"; near 0.01 at about 9,400 rounds, with the test loss still above 1. **Read off Figure 7**, top right |
| Weight decay favours the waves while they grow | p. 9 and Appendix D.1: without it, the waves don't form either |
| Clearing up, weight decay | p. 9, "Cleanup (Epochs 9.4k–14k)". The authors' interpretation ("suggests", "encourages") |
| Never without some pressure | p. 9: no grokking "without weight decay or some other form of regularization"; dropout worked at some settings, an ℓ1 penalty didn't (Appendix D.1) |
| You need the finished network to see it coming | pp. 8–9: the measures are built on the reverse-engineered algorithm, and don't predict the moment |
| No wait with 60% of the sums | Appendix C.2.2, Figure 20: "Using ≥60% data leads to immediate generalization" |
| Description: other runs, other spacings | Appendix C.2.1: 3 or 4 key frequencies, differing by seed |

## Afterwards

| In the script | Source |
|---|---|
| Imperial College: no weight decay, weights grow | Prieto et al., [arXiv:2501.04697](https://arxiv.org/abs/2501.04697), ICLR 2025, pp. 1 and 5: grokking "without regularization", "while the norm of the weights increases substantially". They change the softmax |
| Pizza: adding instead of multiplying, slices, weak spot, other rings | Zhong et al., [arXiv:2306.17844](https://arxiv.org/abs/2306.17844), NeurIPS 2023, pp. 2 and 4–6. 59 hours |
| "Their two examples behaved quite differently"; 33% and 99% on screen | p. 7: gradient symmetricity 33.36% (clock) and 99.37% (pizza); distance irrelevance 0.85 and 0.17 |
| Depends on attention | p. 8, "attention rate"; width matters too |
| Description: about a third had clean rings | Appendix C, Figure 10: 34.31% of one-layer networks "circular", with a cut-off of 99.5% on their measure (Appendix B); 6 to 12% with two to four layers. These runs include many settings of attention and width. Quanta says "about 40%" |
| Montreal group: pizza in the clock network, two kinds nearly the same | Moisescu-Pareja et al. (McGill, Mila), [arXiv:2512.25060](https://arxiv.org/abs/2512.25060) v1, 31 December 2025, [ICLR 2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/011bc51517c79fe93db32623515d5049-Abstract-Conference.html). Section 5 and Figure 2: the trained models were "downloaded directly from Zhong et al. (2023)'s Github". They look at the inputs of the first layer of neurons. 703 one-layer networks of four designs, "nearly THE SAME" by their measure. Appendix E.2 and Figure 8: gradient symmetricity separates one design better, "but neither metric always distinguishes" |
| "A pure clock doesn't come about by itself" | Remark 4.2: the clock circuit is "theoretically plausible, it does not occur naturally in practice" |
| Rings at the start, waves at the end, "in those that people have managed to read" | our reading, and limited on purpose, since only 34% of Zhong's networks had clean rings: Nanda, Zhong and the Montreal group all have circular inputs and an output that depends on a + b − c |
| MIT: three language models, rings, ten steps to a turn | Kantamneni & Tegmark, [arXiv:2502.00873](https://arxiv.org/abs/2502.00873), pp. 1–3: GPT-J, Pythia 6.9B, Llama 3.1 8B, numbers 0 to 99, turns of 2, 5, 10 and 100, with a straight part as well, so a coil |
| They couldn't pin down the turning | pp. 7–8, "we are unable to isolate this computation"; "it could be one method of an ensemble" |
| "They think that these models add like a clock" | same paper, abstract and p. 1: they call it the "Clock" algorithm |
| Description: rules of thumb | Nikankin et al., [arXiv:2410.21272](https://arxiv.org/abs/2410.21272), ICLR 2025, p. 1 |
| Description: patches in a language model | Li et al., [arXiv:2506.21551](https://arxiv.org/abs/2506.21551) v4, pp. 1–2: OLMoE, 7B, "local grokking" |
| A language model sees most pages about once | same, p. 1: "near single-pass"; also 3.7 |

## Differences from the curriculum entry

- "Memorises quickly and fails every new one": a few new sums are right early on, so the script says "hopeless", and the table shows a few white blocks before the rush.
- "Someone leaves it running": told as the team's story, since the paper doesn't mention it and the two magazines differ. It happened with OpenAI's network, not with the 113-hour one that the rest of the video is about.
- "Adds by rotating them" is disputed since 2025, and the script says so.
- "A clean-up driven by weight decay" is the authors' reading of their network, and later work gets there without it.
- "Similar networks sometimes find a different algorithm, the pizza": told together with the claim that the two are the same.
- "Five frequencies all peak at exactly one place: 9" is right, and the margin (5 against 2.6) is for equal strengths.

- The network's five steps are only on screen and in the description. The pizza's weak spot is only in the description.

## Not verified

- The network's own weights: we didn't open them.
- The Montreal claim has no independent check that we know of, and we found no published answer from Zhong et al. or Nanda. A related workshop paper of 2025, seen only in a search result, puts it more gently: pizza in the first layer, clock in later ones.
- We read the arXiv version of the Montreal paper, not the one in the proceedings.
- Welch Labs' film of December 2025 also shows the grid of 113 by 113, the holiday and the removal of waves, all of which come from the paper and Quanta. We know that from the audit's notes and haven't compared scene by scene. The twelve-hour dials, the jumbled dial and the scales are our own.
- Pronunciation of Ziqian Zhong.
