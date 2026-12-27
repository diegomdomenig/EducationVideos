# 1.3 Words as Directions: checked facts

Read on 26 December 2026 from the published PDFs. Page numbers are the printed ones.

## What the rewrite uses (26 December 2026)

The facts below were checked for the first version and are unchanged. The new film uses fewer of them. Numbers of its sections and scenes:

| Section | Scenes |
|---|---|
| 1 The missing card | s01 |
| 2 Every word a stranger | s02 |
| 3 What number is a ferret? | s03 |
| 4 The length of a shadow | s04 |
| 5 The tug | s05 |
| 6 Only the cat | s06 |
| 7 Reading the sky | s07 turning, s08 curve, s09 flat map |
| 8 One star per word | s10 |

- **Spoken or on screen:** the 2003 team, random starting places and joint training; 312 against 276 (a caption in s02); 16,383 words (s02, "3 words placed, 16,380 to go"); the five-word window; GPT-2's 50,257 and 768; turning all the arrows together; all the arithmetic of the two arrows, the softmax, the tug and the starting loss.
- **Only in the video description now:** Table 7 for "France" and "reddish" (Collobert et al.); one table for both jobs in GPT-2; the bias term in the score.
- **No longer used:** the 64 sentences; Table 6; the searchlight; the polysemy quote; "Part Two moves each word again"; any claim about what today's models still contain.
- **The test in section 6** (`experiments/only_the_cat.py`, result in `data/pounced.json`). It starts from the four places where the tugs of section 5 end, plus one new answer arrow, "pounced", of length zero. Five readings of "the cat pounced", step size 0.5, each the plain downhill step on the surprise. The answer arrows and the cat's own row may move. The rows for ferret, car and van are never touched. No network and no text: a word's own arrow is the guess, and the arrows are invented.
  - Chance of "pounced", before and after: cat 17.2% to 39.9%, ferret 18.6% to 39.5%, car 8.7% to 2.5%, van 9.3% to 2.8%. The car's numbers are only on screen.
  - The ferret gains because its arrow is 10 degrees from the cat's. The car's is 163 degrees away.
  - So the film shows that the prediction for the ferret moves. It doesn't show that this is always right, hence "for better or worse".
- **The light on the map** (s05 to s07) is calculated in every frame from the answer arrows (`Plane` in `scenes/kit.py`): each place takes the shade of the next word with the largest probability there, and the height lines are drawn where that probability is 50, 60, 70, 80 and 90%.
- **The trails** in s05 are smoothed over seven steps for the eye. The dots themselves are not.
- **Turning the arrows** is exact in the small example only, and the picture is of the small example. See "Arithmetic" for a full network.
- **"You'd expect the common words to settle first"** is an expectation, and worded as one.
- **New, invented, tagged "illustration":** the card for "chased the" (ball, bus, thief, mouse), the tallies in s02, the two strips and their bars at the end of s06.
- **"Parked" for the cat:** the 91% belongs to the random starting arrow of our small example, not to a trained model.
- **The dot product and the shadow** are equal whatever the lengths, as long as the shadow is multiplied by the length of the arrow it falls on. A negative shadow is one that falls behind the start.

## Bengio, Ducharme, Vincent & Jauvin 2003, *A Neural Probabilistic Language Model* (JMLR 3, 1137–1155)
- Authors at Université de Montréal (p. 1137). Submitted 4/02, published 2/03.
- The example: having seen "The cat is walking in the bedroom" should help with "A dog was running in a room" (p. 1139). They list the pairs dog/cat, the/a, bedroom/room, is/was, running/walking (pp. 1139–1140). Six slots with two choices each make 2^6 = 64 sentences. **The 64 is our count.** The paper says "combinatorial number" (p. 1140).
- **The idea of learned distributed representations is older.** They call it "the (old) idea" and cite Hinton 1986 and Elman 1990 (p. 1140). The script says so.
- Word features started from random values (p. 1148). The table and the predictor are learned together (p. 1139).
- Output: a softmax over one score per word, y = b + Wx + U tanh(d + Hx) (pp. 1142–1143). Each score is the dot product of a row of U with the hidden vector, plus a bias and an optional direct term. The script's "answer arrow" is that row, and it leaves out the other two terms.
- Brown corpus: 1,181,041 words, 800,000 of them for training (p. 1147). Table 1 (p. 1149), test perplexity:
  - 276 for MLP9, the network **on its own** with the best validation score (280).
  - 312 for the best n-gram, which uses 500 word classes. So this counter already shared evidence between grouped words, and the script says so.
  - The paper's headline "24%" compares 312 with 252, a network **averaged with a trigram model**. We use the network alone.
- AP News (only the five-word window is used in the script): 14 million training words. Five passes took about three weeks on 40 CPUs (pp. 1148–1149). Its network has n = 6, so it sees five words (p. 1144; Table 2, p. 1150). They call this their largest network (p. 1144, by size; our reading). The win there was smaller: 109 against 117, and that network was mixed with a trigram.
- "Polysemous words are probably not well served by the model presented here" (p. 1152). Word for word; the sentence goes on.

## Collobert et al. 2011, *Natural Language Processing (almost) from Scratch* (arXiv:1103.0398)
- Both tables hold 100,000 words with 50 numbers each (pp. 17–18, 22).
- **Table 6 (p. 18)**, network trained only to label semantic roles. Neighbours of "france": persuade, faw, blackstock, giorgi, shaheed, rumelia, planum, goa'uld, collation, bacha. Authors: "neighboring words in the embedding space do not seem to be semantically related."
- **Table 7 (p. 23)**, language model LM1. "france": austria, belgium, germany, italy, greece, sweden, norway, europe, hungary, switzerland. "reddish": greenish, bluish, pinkish, purplish, brownish…
- LM1 read English Wikipedia, about 631 million words (p. 20), for about four weeks (p. 22).
- **LM1 doesn't predict the next word.** It scores a genuine 11-word window above the same window with its middle word replaced (pp. 21–22). The script calls this a close cousin.
- **Not a controlled comparison**: the second network read far more text. The authors blame rare words in the small labelled set (p. 18). The script says the race isn't fair.

## GPT-2 (Radford et al. 2019, and the released configuration)
- Vocabulary 50,257 (paper, section 2.3). Smallest model: 768 numbers per token (paper, Table 2; `n_embd` in the configuration on Hugging Face).

## Arithmetic (`experiments/worked_numbers.py`)
- ln 50,257 = 10.82 and log2 50,257 = 15.62. This assumes a perfectly even guess. A real fresh network starts close to it, not exactly on it.
- One lamp per word puts every pair √2 apart.
- Guess (2, 1); mouse (0.4, 1.2), ball (1, −1), parliament (−1.2, 0.4). Scores 2, 1, −2. Exponentials 7.39, 2.72, 0.14. Softmax 72.1%, 26.5%, 1.3% (shown as 72, 27, 1).
- The tug: the downhill slope of the loss with respect to the guess arrow is *true answer arrow minus the average of all answer arrows, weighted by the model's probabilities*. Standard result for softmax with cross-entropy.
- "cat" at (−1, 0), answers chased (1, 1), slept (1, −1), parked (−2, 0). Before: 4.5%, 4.5%, 90.9%. Average guess (−1.73, 0). Step 0.5 × (2.73, 1). After, at (0.36, 0.50): 63.6%, 23.4%, 12.9%.
- Turning words and answer arrows together leaves every dot product unchanged. This is exact only in the small machine of section 5, where a word's own arrow is the guess, and the script says so. In a full network the next layer can undo a turn of the word table. It can't in general undo a turn of the answer arrows, because a bend sits in between, so the script claims only the first.
- In a full network, a word's row and its answer arrow can even have different lengths (30 and 100 numbers in MLP9). The script calls them two separate arrows. GPT-2 uses one table for both jobs, which is a design choice (general knowledge, not checked here).
- Surprise in the tug, in bricks of one bit: −log2(0.0453) = 4.5 before the step, −log2(0.636) = 0.7 after it.
- "Each extra point doubled the odds" is the rule of 1.2. With e it multiplies them by 2.718.
- Perplexity as "how many equally likely words" follows 1.1. The caption in s02 says so in words.
- Vocabulary of 1,000: ln = 6.91, log2 = 9.97.

## Simulated or invented (section numbers of the first version). Label "illustration" on screen
- The counter's cards and all next-word bars (sections 1, 7, 9).
- `data/pull.json`: the four dots of section 5. The answer arrows, the starting points and how often each word follows are ours. The dots then follow the tug rule, so their paths are calculated, not drawn. There's no network. Cat and ferret start 1.75 apart and end 0.17 apart.
- `data/map.json`: 51 words in 3D, and the loss curve. **Neighbourhoods were placed by hand** and no model was trained. Only the curve's start, 10.82, is real. Days and food sit one behind the other on purpose: "Thursday" and "cheese" are 0.38 apart from the front and 5.8 in 3D. "Cat" ends as the nearest neighbour of "ferret", 0.5 away (the script checks this). The faint dust stands for the rest of the vocabulary.
- The table of numbers in section 4, and "16,381 to go" in section 3 (the paper's 16,383 words minus our two).
- The searchlight in section 8: its direction was chosen so that every animal scores above every other word (`simulate_map.py` checks it). The answer arrow for "chased" there has nothing to do with the star "chased".
- The two sentences "the dog sat on it" / "the dog tax on it" in section 8, as an example of a swapped middle word, and "mouse" being tugged two ways in section 9.

## Not verified at a source
- "Common words settle early." It follows from the rule that only rows in the window are updated (Bengio et al., p. 1143), but we have no measurement.
- "Usually, a single axis means nothing in particular." The turning argument covers the predictions. Some training methods treat axes individually and can make some of them special, hence "usually".
- That today's language models still start with an embedding table and end in a softmax: general knowledge, checked here only for GPT-2.

## Changes to the curriculum entry
- "The counting model assigns zero probability" holds only for unpatched counting. Section 2 mentions the usual patch, shorter phrases, and what it loses.
- Loss of 10.8 is in natural units. Video 1.1 uses bits, so the script gives both.
- "Only directions and distances carry meaning" is kept as "usually".
- The "2003 paper made work" wording is kept, with credit to earlier work.

## Pronunciation
Bengio (BEN-jee-oh), Collobert (on screen only), GPT-2 ("G P T two"), logits (LOH-jits), softmax, Blackstock.
