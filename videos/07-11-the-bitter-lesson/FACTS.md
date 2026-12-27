# 7.11 · Facts

Read on 2026-12-26. No network was trained and no model was run by us.

**What was opened.** Sutton's essay on his own site. The transcript of the Dwarkesh Podcast episode with Sutton (26 September 2025), up to about 1:04, and Patel's follow-up (4 October 2025), on dwarkesh.com. Rodney Brooks's reply on his blog. AlphaGo Zero as the authors' PDF at [UCL](https://discovery.ucl.ac.uk/id/eprint/10045895/) (42 pages; page numbers are that PDF's, not *Nature*'s). *Deep Blue* as the authors' manuscript of 1 August 2001; page numbers are the manuscript's, not the journal's. The two vision papers, AlphaZero, Minimo and the zero-data paper as arXiv PDFs.

## Corrections to the curriculum entry

- **"kinda yes, kinda no" isn't in the published transcript.** I searched all of it (the recording itself may differ). What he does say (0:09:41): "They are clearly a way of using massive computation, things that will scale with computation up to the limits of the Internet. But they're also a way of putting in lots of human knowledge. [...] In some ways it's a classic case of the bitter lesson." The script uses those words. The phrase in the entry seems to be a summary; it shouldn't be quoted.
- **"The clever things you built in were beaten [...] by simple methods with more compute"**: right as a summary, but the match of 2017 had the winner on 4 chips and the loser on 48.
- **"R1 did it to tree search and step-grading"**: only step-grading counts as built-in knowledge. Tree search is one of the essay's two heroes. The entry says so itself further down; the script keeps the two apart.
- **Tokenisers** are left out of the sorting: they'd need a detour, since the list is counted from text but the cutting is a person's choice.
- **"Sutton thinks LLMs are a dead end"** is the host's headline, not a quotation from Sutton.

## Made up by us ("illustration")

- The fingerprints, the cards, the two pools of light, the games on the boards (also the random one), the random letters, the page of prose in section 6, the drawing of the tower. The search trees are drawings; only their numbers are real. The line with the lock in section 7.
- The four small pairs of lines for chess, Go, speech and vision. The essay has no data. Only the large pair is real.
- The dashed continuation of the gold line in section 6 ("his expectation").

## Silver et al. 2017, *Mastering the Game of Go without Human Knowledge*

| In the script | Source |
|---|---|
| Same network, one from human games, one from self-play | p. 8: "we trained a second neural network (using the same architecture) to predict expert moves in the KGS data-set"; Methods, p. 25: "identical to AlphaGo Zero" |
| Three days each | p. 6 and p. 35 (Extended Data Table 1): "trained for 3 days on KGS data (amateur games)" |
| "grabbing stones like a beginner" at three hours | p. 11, Figure 5c: "At 3 hours, the game focuses greedily on capturing stones, much like a human beginner" |
| Caught up within the first day | p. 8: "defeating the human-trained player within the first 24 hours of training" |
| The two curves | Figure 3a, p. 7, read off with [`experiments/read_curves.py`](experiments/read_curves.py). At hour 3: −2,453 and 2,614. They touch at hour 19.5, gold leads again from 23.5 and for good from 26.5. At hour 68: 4,340 and 3,553 |
| Better at guessing the professional's move: 54 and 49 | Extended Data Table 1, p. 35: 54.3 and 49.0 percent on professional games (GoKifu). "Right up to the end": Figure 3b |
| 4 chips against 48, 100:0 | p. 8: "a single machine with 4 Tensor Processing Units (TPUs), while AlphaGo Lee was distributed over many machines and used 48 TPUs"; "the exact version of AlphaGo Lee that defeated Lee Sedol". This is during play. The paper doesn't add up the hardware of the self-play games, and the description says so |
| AlphaGo Master: human start, same algorithm, 60:0 | p. 22: "uses the same neural network architecture, reinforcement learning algorithm, and MCTS algorithm [...] However, it uses the same handcrafted features and rollouts as AlphaGo Lee and training was initialised by supervised learning from human data"; p. 12: "defeated the strongest human professional players 60-0 in online games" |
| 89 to 11 | p. 12, against the larger Zero (40 blocks, 40 days); the voice says "a larger" |
| Nearly five million practice games | p. 6: 4.9 million games of self-play. The 4 chips are those used for playing only |
| Two design changes, about 600 rating points each | p. 8: residual network "over 600 Elo", one combined network "around another 600 Elo", measured in AlphaGo on a fixed set of games |
| It started with random moves | p. 6: "completely random behaviour" |
| What it was given | pp. 22-23, "Domain Knowledge" |

## Sutton 2019, [*The Bitter Lesson*](http://www.incompleteideas.net/IncIdeas/BitterLesson.html)

| In the script | Source |
|---|---|
| 13 March 2019, about 1,100 words | counted: 1,121 with title and date |
| Chess, Go, speech, vision | paragraphs 2 to 5 |
| "always helps in the short term", "in the long run it plateaus" | paragraph 6: "2) this always helps in the short term, and is personally satisfying to the researcher, but 3) in the long run it plateaus and even inhibits further progress" |
| Computation is what counts in the end | paragraph 1: "the only thing that matters in the long run is the leveraging of computation" |
| Search and learning | paragraph 7: "The two methods that seem to scale arbitrarily in this way are search and learning." |
| "that can discover like we can, not which contain what we have discovered" | last paragraph |
| No table, no experiment | whole text |

Sutton as "one of the founders of reinforcement learning": the podcast's introduction, and the textbook used in 5.5.

## Deep Blue: Campbell, Hoane & Hsu

| In the script | Source |
|---|---|
| Beat the world champion in 1997 | abstract, p. 1 |
| 126 million positions a second | p. 4: average in the 1997 match, in searches longer than a minute |
| About 8,000 features, king safety, pins, passed pawns | pp. 6, 8, 18 to 19 |
| Mostly made or tuned by hand | Section 7.3, p. 22: "the large majority of the features and weights in the Deep Blue evaluation function were created/tuned by hand", with two exceptions |
| Openings picked by grandmasters | Section 8.1, p. 22: "created by hand, primarily by Grandmaster Joel Benjamin, with assistance from Grandmasters Nick De Firmian, John Fedorowicz, and Miguel Illescas"; about 4,000 positions |

The essay doesn't hide this entirely ("special hardware and software"), but it doesn't mention the hand-made features. That the case therefore can't separate the two causes is our argument.

## AlphaZero: Silver et al., [arXiv:1712.01815](https://arxiv.org/abs/1712.01815)

| In the script | Source |
|---|---|
| Learned chess from the rules alone | abstract: "given no domain knowledge except the game rules" |
| A hundred games, none lost | Table 1, p. 5: as white 25 won, 25 drawn, 0 lost; as black 3, 47, 0. Together 28 / 72 / 0, one minute a move, against Stockfish |
| Full of knowledge that people had built in | pp. 4-5: programs based on handcrafted evaluation and domain-specific adaptations |
| Hardware (description only) | 5,000 first-generation TPUs generated the practice games |

## Beginning with nothing

| In the script | Source |
|---|---|
| 2024, a small network of random numbers, a few axioms, its own problems | Poesia et al. 2024 (Minimo), [arXiv:2407.00695](https://arxiv.org/abs/2407.00695), abstract and pp. 2-3: a randomly initialised model that starts from the axioms alone, proposes conjectures and learns to prove them; 8.45 million parameters; it improves on theorems from Kleene's textbook and the Natural Number Game |
| "a tiny world of logic and whole numbers" | propositional logic, arithmetic, group theory (the voice leaves out the third) |
| "I haven't found anybody who's got there without what people wrote" | a statement about our search, not a proof. The closest: Cowsik et al., September 2026, [arXiv:2609.30063](https://arxiv.org/abs/2609.30063), "initial proof-of-concept": the loss on natural data falls with more self-play, but it isn't a usable language model |
| Named by the reviewer, not opened by me | Ota et al., arXiv:2606.28747 |

## The replies

| In the script | Source |
|---|---|
| Brooks, within a week | [*A Better Lesson*](https://rodneybrooks.com/a-better-lesson/), 19 March 2019: "we are asking the humans to pour their intelligence into the algorithms in a different place and form" (point 3); on data sets, point 2. The voice paraphrases |
| Patel asked whether language models are a case of the lesson | [transcript](https://www.dwarkesh.com/p/richard-sutton), 0:09:10 |
| Systems that learn from experience will overtake them | 0:09:41: "I expect there to be systems that can learn from experience. Which could perform much better and be much more scalable. In which case, it will be another instance of the bitter lesson" |
| They guess what a person would say | 0:01:38: "They have the ability to predict what a person would say." That this matches the human student of the Go paper is our observation, not Sutton's |
| "in practice, it has always turned out to be bad"; locked in | 0:11:58. The full sentence: "But in fact, and in practice, it has always turned out to be bad." Then: "Now I'm speculating why it is", so the voice says "he suspects" |
| "doesn't necessarily have to apply to the next 70 years" | 0:49:51: "That's an empirical observation about a particular period in history. 70 years in history, it doesn't necessarily have to apply to the next 70 years." Said about a future with many AIs |
| Fossil fuel | [Patel, 4 October 2025](https://www.dwarkesh.com/p/thoughts-on-sutton). He credits the comparison to Ilya Sutskever. As in 4.7, what runs out is what's *new* |
| You need human text to get going | Patel's argument, credited to him by name: "You needed a reasonable prior over human data in order to kick start the RL process" (same post); also in the interview, 0:02:39 |

**The order of the quotation in section 6** (0:09:41): "They are clearly a way of using massive computation, things that will scale with computation up to the limits of the Internet. But they're also a way of putting in lots of human knowledge. [...] In some ways it's a classic case of the bitter lesson. The more human knowledge we put into the large language models, the better they can do. So it feels good. Yet, I expect there to be systems that can learn from experience." The voice keeps his order for the first two, tells the third in its own words, and gives "a classic case" its reason: he expects them to be overtaken.

## The hard problem on screen in section 7

- International Mathematical Olympiad 1990, Problem 3: "Determine all integers n > 1 such that (2^n + 1)/n^2 is an integer" ([problem](https://artofproblemsolving.com/wiki/index.php/1990_IMO_Problems/Problem_3), [solution](https://prase.cz/kalva/imo/isoln/isoln903.html)); reworded for the screen with the same meaning. The only answer is 3. The voice doesn't mention it.

## The series

| In the script | Source |
|---|---|
| R1 did without tree search and step marks | 7.5, "Unsuccessful Attempts" |
| The step grader learned from people's marks | 7.2, Lightman et al. 2023: 800,000 steps marked by people |
| GPT-2 learned its places, later models use the clocks | 2.8 and its FACTS.md (LLaMA, PaLM, GPT-NeoX) |
| All sixteen wrong teaches nothing | 7.3, 7.5, 7.6 |

## For the description only

- Vision Transformer, [arXiv:2010.11929](https://arxiv.org/abs/2010.11929), Section 4.3 and Figure 4, p. 7: "ResNets perform better with smaller pre-training datasets but plateau sooner than ViT"; at similar cost, ViT-B/32 is much worse on 9 million images and better from 90 million on.
- Smith et al., [arXiv:2310.16764](https://arxiv.org/abs/2310.16764), p. 4: "Our work reinforces the bitter lesson."

## Assumed or not checked

- **The random game against the random letters** (section 7) is our own way of showing Patel's point.
- "Many of the models that followed" for the clocks rests on 2.8. Why they won isn't settled.
- The *Nature* print and the journal version of *Deep Blue* weren't compared with the authors' manuscripts.
- **Nobody has watched the Welch Labs film on this essay for comparison** (*Can humans make AI any better?*, 31 January 2026). The review used only its chapter list, its published code and a summary by somebody else. Its wording and pictures are unchecked. Harpy, which it uses, is avoided here.
