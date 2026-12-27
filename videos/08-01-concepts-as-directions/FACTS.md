# 8.1 · Facts

Read on 2026-12-26: the papers as PDFs in the versions named below, Nanda's post as a web page (raw text), Lin et al.'s post through a tool that quotes from it. Page numbers are those of the PDFs. We trained and ran no model.

## Made up or worked out by us

- **The game** `D3 C5 F6 F5 C6 G7 B5 C2`: ours, legal, checked by [`experiments/othello.py`](experiments/othello.py), stored in [`data/game.json`](data/game.json). Black to move: D2, F3, F4, G5, H8. With E4 turned from white to black: B1, D2, E6, G5, G6, H8, so two moves lost and three won. E4 is black until the eighth move. D4 is black after every one of the eight moves.
- **"This position never comes up"**: the script goes through all legal games of eight moves (269,352 different positions with their player to move), and the changed board isn't among them. Computed, not taken from a paper. Every move adds one disc, so a board with twelve discs can only follow eight moves, and longer games needn't be searched.
- **The model wasn't run on this game.** The change of rings in sections 5 and 7 is what the rules say. The papers' averages are quoted beside it, and the picture is tagged.
- **The cloud** ([`experiments/cloud.py`](experiments/cloud.py), [`data/cloud.npz`](data/cloud.npz)): illustration. Two directions placed by hand, plus noise. Best flat cut found: 73.5% by colour (at most three clumps of four, so about 75%), 100% by mine or yours. These two numbers aren't shown or spoken.
- The stream of small boards in section 5 shows 420 of those 269,352 positions, picked by the script and stored in [`data/boards.npz`](data/boards.npz).
- The arrows named "past tense" and so on, the bag of fragments, the words raining into GPT-2's river, and the bars for the moved weekday: illustration.

## Who found what, and when

| Date | Result | How it was shown |
|---|---|---|
| Oct 2022 (ICLR 2023), Li et al. | A board can be read with a bendy probe, hardly with a straight one | Reading only |
| Same paper | Changing the inside changes the moves | **By intervention**, following the bendy probe's gradient |
| 28 March 2023, Nanda, blog post | A straight probe works for mine/yours; changing discs along that direction | Reading, plus case studies of interventions, which he calls "the weakest part of my investigation" |
| Sept 2023, Nanda, Lee & Wattenberg | The same measured on 1,000 cases, by adding an arrow | Reading and **intervention** |
| July 2024, Lin et al., blog post | The board is kept up to date by many local rules | A best guess from taking neurons apart. It calls itself an interim report, from a training programme led by Nanda |

The second paper says that its results "do not contradict that of Li et al. (2023a), but add to our understanding" (p. 2). What fell was the first paper's reading that the form isn't linear.

## Li et al., [arXiv:2210.13382](https://arxiv.org/abs/2210.13382)

| In the script | Source |
|---|---|
| Most authors at Harvard | p. 1: four of six; the others MIT and Northeastern |
| 20 million games, moves random but legal; lists only | Section 2.1, p. 3: "legal but otherwise random moves"; section 1.1, p. 2 |
| Breaks the rules once in ten thousand | Section 2.3, p. 4: 0.01% (top choice legal or not). Untrained 93.29%, tournament model 5.17%, copy without a quarter of the games 0.02% |
| 512 numbers, 8 blocks | Section 2.2, p. 3 |
| Straight probe 80, untrained 73 | Table 1, p. 5: errors 20.4% (best layer), 26.7% (best layer, untrained) |
| Bendy probe more than 98, untrained about 75 | Table 2, p. 5: errors 1.7% and 25.4%, best layers |
| Change from the middle upwards, list unchanged | Section 4.1, pp. 5–6; best start at layer 4, and at every layer from there (p. 7) |
| 2.7 → 0.12; impossible boards 2.6 → 0.06; 1,000 cases each | Section 4.2 and Figure 3, p. 7: 2.68 → 0.12 and 2.59 → 0.06. False positives plus false negatives per case, for the top N choices, N being the number of legal moves (section 4.2: "a sum of false positives and false negatives"). A slip is therefore usually counted twice, as one move missing and one too many, and 0.12 per position is about one slip in sixteen positions: our arithmetic. Both bars are marked against the changed board. Figure 1 of the paper starts with the colours the other way round from ours |

## Nanda, and Nanda, Lee & Wattenberg

Post: [neelnanda.io](https://www.neelnanda.io/mechanistic-interpretability/othello), 28 March 2023. Paper: [arXiv:2309.00941](https://arxiv.org/abs/2309.00941) v2.

| In the script | Source |
|---|---|
| A weekend | Post: "all of the main results in this post over a weekend (~2.5 days/20 hours)" |
| Neurons that light up on every other move | Post: "some neurons would fire every other move, but with different parity each game" |
| The model plays both sides | Post: "since the model plays both black and white moves" |
| Flat cut on black's turns only, then on white's | Post: a probe trained on just odd or just even moves "gets near perfect accuracy! And it transfers reasonably well to the other moves, if you flip its output". No figures given, so none in the video |
| Nanda found it | The 2023 paper credits him with it, p. 9 |
| His guess about the bend (description only) | Post: "I speculate that their non-linear probe just learned to extract the two features of 'I am playing white' and 'this square has my colour' and to do an XOR of those" |
| 75, 99.6, 98.7 | Paper, Table 1, p. 3: straight, black/white/empty 75.0; straight, mine/yours/empty 99.6; bendy 98.7. Best layers, same model as Li et al. |
| 2.7, 0.12, 0.10 | Paper, Table 2, p. 4: 2.723, 0.12, 0.10. Added at every layer with a chosen strength (p. 4) |

The four-corner picture of the cloud follows from the quote about odd and even moves and from the speculation above. That "whose turn" lies on a direction of its own is our drawing, not a measurement we found.

## Other sources

| In the script | Source |
|---|---|
| Random labels: 93, and 97 on real grammar | Hewitt & Liang, [arXiv:1909.03368](https://arxiv.org/abs/1909.03368), Table 1, p. 5: MLP-1 97.3 and 92.8; straight 97.2 and 71.2. Parts of speech, 45 labels, ELMo's first layer. The example labels (cat 37, ran 10, quickly 15) as in their Figure 1 |
| Ring of days in GPT-2 small | Engels et al., [arXiv:2405.14860](https://arxiv.org/abs/2405.14860) v3 (ICLR 2025), Figure 1, p. 2, layer 7, PCA axes 2 and 3; found with sparse autoencoders (8.3's topic, not mentioned). "Perhaps best thought of as a cone", p. 6 |
| 8, 31 and 29 of 49 | Table 1, p. 7: GPT-2 "trivial accuracy". Seven for constant guessing: ours, one to seven days cover each answer once per day |
| Moving the point moves the answer | Section 5.1, pp. 7–9, Figure 6; Mistral 7B and Llama 3 8B. Measured as an average difference of scores, not as a share of changed answers, so we say "tended to". The rest of that river was set to its average |
| "Linear representation hypothesis" | Named in the 2023 paper, p. 1, as "controversial and without conclusive empirical justification"; Engels et al., p. 1 |
| Bag of small rules | Lin, Schonbrun, Karvonen, Rager, [post](https://www.lesswrong.com/posts/gcpNuEZnxAPayaKBY/othellogpt-learned-a-bag-of-heuristics-1), 2 July 2024: "our best guess is that Othello-GPT's learned algorithm is just a bag of independent heuristics"; they "cannot rule out" a single algorithm beside it |
| Random games pass, tournament games fail (description) | Vafa et al., [arXiv:2406.03689](https://arxiv.org/abs/2406.03689), section 4, p. 9, Tables 3 and 4 |
| Tournament games, about 140,000 | Li et al., p. 3: 7,605 + 132,921, of which 80% for training |

## Later work on the same model or its relatives

- Hazineh, Zhang and Chiu 2023, [arXiv:2310.07582](https://arxiv.org/abs/2310.07582): straight probes and changes along them also work in smaller Othello models. Supports sections 6 and 7.
- *MetaOthello*, 2026, [arXiv:2602.23164](https://arxiv.org/abs/2602.23164): newly trained models on several variants of the game; straight probes from one variant change the board of another. From the audit: p. 2 calls the finding "robust rather than idiosyncratic".
- Vafa et al. 2025, [arXiv:2507.06952](https://arxiv.org/abs/2507.06952): models trained further on new tasks fall back on shortcuts. From the audit, pp. 8–9: Othello models tend to lump together boards that allow the same next moves. A limit on "has a board", named in the description.

## Corrections to the curriculum entry

- "They edit that internal board" is right from the first paper on, but the arrow that can be added came a year later.
- "Mine or theirs" isn't a side twist. It decides whether the board is a direction at all, so it's the turning point here.
- The 97/71 and 97/93 scores are right. We speak only the bendy probe's; the straight one's are in the description.
- "It would be text": the model reads moves as 60 tokens, one per square, not text.
- The days form a ring in GPT-2, but GPT-2 can't do the day sums (8 of 49). That the ring is used was shown in Mistral 7B and Llama 3 8B.
- The ring of days lies in a flat plane, so its authors call it linear, but not one-dimensional.

## Not verified

- Whether GPT-2 uses its ring for anything else. We only say that it's no help with this question.
- The name behind one author handle in the 2024 post (Schonbrun, Rager) comes from a later paper's reference list, seen in a search result.
- The 2024 post was read only in quoted passages.
- We didn't search systematically for later work that contests the mine/yours result. We know of none.
- The page numbers and the quote for the two papers marked "from the audit" below. We read their abstracts only.
