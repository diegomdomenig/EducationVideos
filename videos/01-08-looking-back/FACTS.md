# 1.8 Looking Back: checked facts

Read on 26 December 2026, as PDF. Page numbers are those of the PDF.

## Bahdanau, Cho & Bengio, *Neural Machine Translation by Jointly Learning to Align and Translate* (arXiv:1409.0473, v7)
- First posted 1 September 2014 (arXiv history), two days **before** the Montreal paper of 1.7 (3 September) and nine before Google's (10 September). So it isn't a reply to either, and the script doesn't say so. Published at ICLR 2015. Bahdanau: Jacobs University Bremen; Cho and Bengio: Université de Montréal (p. 1).
- **The doctor sentence** (pp. 7–8, section 5.2.2): 40 words, counted by us. One suitcase (RNNencdec-50): "… en fonction de son état de santé", which the paper itself glosses as "based on his state of health" (p. 8). Looking back (RNNsearch-50): "… selon son statut de travailleur des soins de santé à l'hôpital" (p. 8). The paper calls the first correct until "[a medical center]", word 20 of 40 with its article, hence "does well for the first half". We found no looking-back translation of 1.7's licence sentence, hence "as far as I know".
- One suitcase was 1,000 numbers; both designs used the same data and training procedure (pp. 4–5). They differ in the encoder too (one direction against two), so the script doesn't claim that only one thing changed.
- Fixed-length vector as a conjectured bottleneck (p. 1).
- Mechanism (pp. 3–4): one annotation per source word, kept; score from the decoder's previous state and one annotation, by a small feedforward network; softmax (Eq. 6); weighted sum (Eq. 5). Trained jointly, with the gradient flowing through the soft alignment (p. 4). No alignments are given.
- Two directions, forward and backward, joined: each annotation "contains information about the whole input sequence with a strong focus on the parts surrounding the i-th word" (p. 3), and is "focused on the words around" its word (p. 4). Behind "packed most neatly around the word itself", and behind section 7's "isn't the word 'Area'". 2,000 numbers per word: 1,000 each way (p. 5).
- Quote on screen: "The decoder decides parts of the source sentence to pay attention to." (p. 4).
- **Figure 3(a)**, p. 6: weights **read from the pixels** of the image in the PDF (`experiments/read_figures.py`). Every cell is one flat grey, 0 black to 1 white, and each row adds up to 0.96–1.00, which confirms the reading. *zone*: Area 0.71, Economic 0.25, the 0.02, European 0.01. *économique*: Economic 0.76, European 0.21. *européenne*: European 0.97. *la*: the 0.61, Area 0.27. The paper calls it "an arbitrary sentence".
- The jump "over the two words" and the steps back: p. 7. The text there once prints "européen", but the figure and the end of the same paragraph have "européenne", which we use.
- That *la* needs the noun is **our** reading, modelled on the authors' own account of *l'* in "l'homme" (p. 7). Section 7 then questions such readings.
- **Figure 2**, p. 5: curves **read from the vector lines** in the PDF. One suitcase, trained up to 50 words: 22.5 at 20 words (peak), 13.9 at 40, 6.5 at 59. Looking back, up to 50: 26.9, 26.8, 26.4; highest 27.8 at 29. Looking back, up to 30: 27.0, 15.4, 7.6. One suitcase, up to 30: 20.7, 6.5, 1.6, highest 21.9 at 14. At 40 words, 15.4 against 6.5 is 2.4 times as much. The chart ends at 59, and the script says "by sixty".
- Table 1, p. 7 (video description only): 17.82 and 26.75 on all sentences; Moses 33.30. On sentences without unknown words: 36.15 (trained longer) against 35.63.

## Bahdanau's own account
An email to Andrej Karpathy, published by him with permission on 3 December 2024 ([copy of the thread](https://threadreaderapp.com/thread/1864023344435380613.html)). It's one person's memory, eight years later.
- Intern after the first year of his master's; put on the translation project; "super skeptical about the idea of cramming a sequence of words in a vector".
- A first idea with two free cursors was too hard "in the remaining 5 weeks of my internship". Then two cursors moving together: "That sort of worked, but the approach lacked elegance." The script skips the first idea. "He tried something quick" is our wording for "something simpler".
- "This was sort of inspired by translation exercises that learning English in my middle school involved. Your gaze shifts back and forth between source and target sequence as you translate."
- He called it RNNSearch; "attention" was added by Bengio "in one of the final passes". He remembers it being added to the conclusion, but in version 1 and in version 7 the word stands only on p. 4, so the script doesn't say where.
- He calls his invention independent of Graves's Neural Turing Machines (arXiv, 20 October 2014) and of Memory Networks (15 October 2014). Not in the script.

## Before and after
- **Nadaraya and Watson, 1964.** Nadaraya, *On Estimating Regression*, Theory of Probability and Its Applications 9, 141–142 (checked in Crossref). Watson, *Smooth Regression Analysis*, Sankhyā A 26, 359–372 (**details from a reference list, not checked at the source**). We haven't read either paper; the method is described from general knowledge.
- **Graves**, *Generating Sequences With Recurrent Neural Networks* (arXiv:1308.0850, August 2013): a soft window over the letters whose position only moves forward (p. 26, Eq. 51). Bahdanau et al. name this as the main difference from their work, and "a severe limitation" for translation (p. 8).
- **Vaswani et al.**, *Attention Is All You Need* (arXiv:1706.03762, June 2017): "dispensing with recurrence and convolutions entirely" (p. 1). "In all but a few cases, however, such attention mechanisms are used in conjunction with a recurrent network" (p. 2; citation number left out here). "Bet" is our word.
- **Jain & Wallace**, *Attention is not Explanation* (arXiv:1902.10186, v3, 2019): the review, *waste* and *was*, and the unchanged output of 0.01: Figure 1, p. 1, and p. 2. The other spread was found by a search, with all other parameters held constant (p. 2); the script leaves the two authors' names to the screen. Tasks: classification, question answering, inference between sentences (p. 1). Translation was left for future work.
- **Wiegreffe & Pinter**, *Attention is not not Explanation* (arXiv:1908.04626, 2019): the claim "depends on one's definition of explanation", behind "it depends on what you mean by an explanation"; and the experiments leave too much freedom (p. 1).

## Computed by us (`experiments/toy.py`, `data/toy.json`). Chosen by hand, nothing trained.
- Scores −2, 1, 2 give 1.3%, 26.5%, 72.1%: the same scores and shares as parliament, ball and mouse in 1.3. They resemble the paper's row for *zone*, but aren't from the paper.
- Lamps: European 0.1, 0.9, 0.5; Economic 0.2, 0.3, 0.9; Area 0.9, 0.2, 0.1. Mixture 0.704, 0.236, 0.318. With "Economic" at 1.2: 0.676, 0.239, 0.350. Picking the best gives 0.9, 0.2, 0.1 both times.
- The eight points and the smooth curve in section 8.

## Illustration, or our own reasoning
- All suitcases, lamps and beams outside section 5; the two marching fingers; the thread picture in section 1, which is our reading of the mistake.
- The beam on *waste* and *was* shows the idea. The paper prints a heat map without numbers.
- The short cut for blame (section 4) follows from the equations. The paper doesn't make this point.
- "There are ways to learn from a choice like that, by trial and error": rewarding good choices (REINFORCE), taught in Part 5.
- The section 7 argument, that a kept state isn't its word, is ours, built on p. 3 of the paper.
- "At the heart of every language model you're likely to use" is general knowledge, sourced in 2.1.

## Not checked
- Watson 1964, as above. Bahdanau's story rests on his account alone.
