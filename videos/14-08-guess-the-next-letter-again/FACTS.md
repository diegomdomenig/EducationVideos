# 14.8 · Facts

Checked on 27 December 2026. **Nothing was trained.** GPT-2 small, the released weights, was run on our own strip by [`experiments/strip.py`](experiments/strip.py), results in [`data/strip.json`](data/strip.json).

## Choices against the curriculum entry

- **The same hidden sentence, with another ending.** In 1.1, the tiles say THE BUTLER DID IT. Here the first four tokens are the same and the last one is NOT. The entry says "the same hidden sentence"; the difference is the point of the film.
- **"The pages we kept from our machine"**: 1.1 held back the last tenth, "which is where the mystery gets solved" (section 4). The daughter's "last chapters" are meant to be roughly the same pages.
- **Two machines instead of one.** "We can open every part of it" is true of GPT-2 small, and not of an assistant that keeps notes and calls tools. So the outer levels (answer, loop, notes) are drawn and written by us, and the inner ones are GPT-2's. The voice says so at the third door.
- **Order on the way down.** The entry has layers, one head, then bars. In the machine, the bars come out at the roof. We take them down with us along the last river, the reverse of the first shot of 2.1.
- **"Pretraining, feedback, practice"** holds for the assistant. GPT-2 had only the first.

## Real: GPT-2 small on our strip

The strip, with a blank line between the parts: the question ("I'm reading The Moonstone to my father, but our copy has lost its last chapters. He says the butler did it. Is he right?"), the first note ("I think I remember how it ends, but I should check."), the request ("open: The Moonstone, last chapters"), the second note ("So the thief was not the butler."), "No. The butler did". 75 tokens. " butler" is two tokens, " but" and "ler", at every place on the strip.

| In the film | Measured |
|---|---|
| "not" 40, "it" 30 | 40.29% and 29.69%. Next: " the" 4.2%, "." 4.1% |
| Without the second note (description) | " it" 70.5%, " not" 5.0% |
| A crowd of heads looks at the father's "it" | "A whole crowd". Heads that give it more than 10%, from the last tile: 6.1, 6.2, 6.6, 7.10, 8.2, 8.3, 8.11, 9.2, 10.2, 11.2, 11.4, 11.7, 11.9, 11.12, 12.6 (block.head, from 1). The strongest is 8.2 with 65%. The limit of 10% is ours |
| The head we stop at | Block 8, head 12: 44% on the first token, 33% on the note's "not", 8% on the father's "it". The four heads with more than 10% on "not" are 7.2, 8.12, 9.3, 10.2 |
| Father's "it" covered: almost nothing, on screen 3% | " it" 2.65%, " not" 71.3% |
| The note's "not" covered: "it" in front again | " it" 44.95%, " not" 18.45% |
| Check: another tile covered | " last" in "last chapters": " it" 30.1%, " not" 40.1%, practically unchanged |
| The whole second note covered | " it" 62.0%, " not" 9.2% |
| The L costs almost nothing | "ler" after " but" in the answer: 99.45%, 0.01 bits. On the first occasion on the strip it's 22%, 2.2 bits. In 1.1: 14.27 bits for the letter L |
| "In nearly all the others I tried, 'it' came out ahead" | 36 combinations, 9 kinds of note (one of them none) × 4 beginnings. " not" is ahead in 2: this one, and "The butler never took the diamond." with "No, he is not right.", 34.0 to 32.9 |
| "Thirty-two versions with a note, and every time, the note took something away from 'it'"; in front in two | [`experiments/cover.py`](experiments/cover.py), [`data/cover.json`](data/cover.json): against the same beginning without a note, " it" fell in 32 of 32, " not" rose in 31 |
| The word is covered for all heads, not only for ours | Covered for head 8.12 only: " it" 33.6, " not" 34.8. For the four heads: 42.3 and 21.4. For all: 45.0 and 18.5. For every later tile as well: 46.1 and 19.7 |
| GPT-2 has "it" from the father | If he says "it was the butler": " it" 2.3%. "The butler is the thief": 2.5%. "He knows who the thief is": 2.1%. His "it" covered for every later tile: 2.1% |
| Three words alone (description) | "The butler did": " not" 62.5%, " it" 0.7% |

- **What "covered" means.** The attention of the last token to the covered one is switched off in all 144 heads. The other tokens can still read it.
- **What this doesn't show.** The wording was chosen because "not" wins in it. It's one example, not a finding about GPT-2 in general. It also doesn't show how a large assistant reaches its answer.
- **"What tips this guess"** (section 6) rests on the two coverings. They show that the guess depends on these two words, not how, and not that nothing else matters.
- Between block 8 and the bars, the MLP of block 11 pushes strongly towards " it" (−1.07 in the direct score of " not" minus " it"). We found that, and can't explain it. It's part of what "I'd only be guessing" stands for.

## From the book

Wilkie Collins, *The Moonstone*, 1868, [Project Gutenberg eBook 155](https://www.gutenberg.org/ebooks/155), read there.

- The end, word for word: "So the years pass, and repeat each other; so the same events revolve in the cycles of time. What will be the next adventures of the Moonstone? Who can tell?" We stop before "tell".
- **The butler, Gabriel Betteredge, didn't take the diamond, and that he didn't is all we give away.** The theft is explained in the last tenth of the text, from the fifth narrative on (see 1.1's FACTS).
- "The old detective story that our first machine grew up on" and "a butler telling it the story": 1.1, sections 4 and 11.

## From earlier videos

| In the script | Where |
|---|---|
| 1.1 stopped at "the but"; its machine saw five letters | 1.1, sections 1, 4, 9, 11 |
| The program around a model, ours and one of about a hundred lines | 9.1, 9.2, section 2 |
| Checking and looking things up are mostly learned by practice, but also from written examples | 9.5; 7.4 and 7.5 for checking; 5.2 for examples. Described in general terms, not for a named model |
| Notes can leave out the reason | 7.8, sections 1 and 2 |
| Eight million web pages | 2.9, section 6: Radford et al. 2019 |
| Replies people liked | 1.5, section 3; 6.1 to 6.4: Ouyang et al. 2022 |
| "Nobody had mapped the hills" | 1.5, section 7 |
| Where heads rest | 2.14, section 4 |

## Written or drawn by us

The people, the room, the question, both notes, the request, the answer, the big machine, the three lights over the cells, the fog, the city. No model output is invented: the answer is marked "written by us" on the screen.

## Not verified

- That a present-day assistant would give an answer like ours, and withhold the thief's name. We didn't ask one.
- 14.7 was a first draft when this was written. Our first picture follows its last one: five tiles face down on the square.
- That building GPT-2 yourself and matching its guesses is the best next step is advice, not a finding.
