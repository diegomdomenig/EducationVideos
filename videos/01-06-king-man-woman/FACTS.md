# 1.6 King − Man + Woman: checked facts

Read on 26 December 2026. Page numbers are the printed ones unless marked "PDF".

## Mikolov, Yih & Zweig, *Linguistic Regularities in Continuous Space Word Representations* (NAACL 2013, pp. 746–751)
- Quote, abstract (p. 746): "with the induced vector representations, “King - Man + Woman” results in a vector very close to “Queen.”" No number is given for this anywhere in the paper, and it doesn't say which vectors were used.
- All three authors are listed at Microsoft Research. A footnote says Mikolov was "Currently at Google, Inc." (p. 746), hence "who did the work at Microsoft".
- "almost 40% of the questions" (abstract, p. 746). It is 39.6% for the 1,600-number set (Table 2, p. 749), on the syntactic questions only.
- The test: 8,000 grammar questions on adjectives, nouns and verbs (Table 1 and text, p. 748). good:better rough, year:years law and see:saw return are examples in Table 1.
- **No king or queen in the 8,000:** our own search of the question and answer files, whole words, singular, plural and possessive. "Woman : women" does occur, as a plural.
- Second test: SemEval-2012 Task 2, how alike relations are; "outperform the previous state-of-the-art" (p. 750), Spearman 0.275 for RNN-1600 against 0.230 for UTD-NB, the best earlier system (Table 4). For this test the authors used a different formula, according to Levy & Goldberg 2014 (p. 173, footnote 1).
- The parallel arrows man–woman, uncle–aunt, king–queen: Figure 2 (p. 749), "illustrating the gender relation". No axes or numbers. The right panel is called "a different projection", so the left one may be a projection of real vectors. We can't tell, so the pen only writes "no scale, no numbers".
- Method (section 5, p. 748): unit vectors, y = x_b − x_a + x_c, then the word with the greatest cosine similarity to y. **Leaving out the question's words isn't mentioned.**
- Vectors of 80, 320, 640 and a composite of 1,600 numbers, from a recurrent network trained to predict the next word on 320 million words of broadcast news, with an 82k vocabulary (p. 749).
- Table 2 (p. 749), all questions: RNN-80 16.2, RNN-640 34.7, RNN-1600 39.6. The older kind they compare with, LSA: 12.8, 16.5 and 11.3. "Guessing gets a small fraction of a percent" (footnote 2). They have no "nearest neighbour only" baseline.

## Mikolov, Chen, Corrado & Dean, *Efficient Estimation of Word Representations in Vector Space* (arXiv:1301.3781), 2013
- Four authors at Google (p. 1). The rule: "(we discard the input question words during this search)" (p. 5). Same rule in arXiv:1310.4546, section 3.
- This paper restates the example more strongly: a vector "that is closest to the vector representation of the word Queen", citing the paper above (p. 2). Not in the script.

## Linzen, *Issues in evaluating semantic spaces using word analogies* (RepEval 2016, pp. 13–18)
- Without the rule, the answer was the starting word in 93% of cases and the example's second word in 5%, never its first (p. 16). Hence "ninety-eight percent". Vectors: word2vec skip-gram trained on ukWaC and Wikipedia; test: the 14 categories of arXiv:1301.3781 (p. 15).
- He proposes the "Only-b" baseline, our lazy method (p. 14), and says a human would probably also leave out the question's words (p. 17, footnote 1).

## Nissim, van Noord & van der Goot, *Fair Is Better than Sensational* (Computational Linguistics 46(2), 2020)
- Table 1 (p. 492), the standard sum, with → without the rule: man:doctor, woman: gynecologist → doctor. he:doctor, she: nurse → doctor. Vectors: the standard GoogleNews set (p. 491).
- Biases in embeddings are real and need addressing, but analogies "are not an accurate tool to do so" (abstract, p. 487).
- Footnote 2 (p. 488) lists studies that measured such biases in other ways, among them Caliskan et al. 2017: "other studies have measured it". A third method in Table 1 (Bolukbasi's) still gives "gynecologist" and "nurse" without the rule; that is in the video description.
- Not in the script: on the test of arXiv:1301.3781, accuracy falls from 0.71 to 0.21 without the rule (p. 491).

## Computed by us (nothing trained)
Scripts: `experiments/analogy.py` (80, 640, GloVe), `experiments/largest_set_full.py` (1,600, every word) and `experiments/largest_set.py` (1,600, distances and angles between chosen words). Results: `data/`.

**Vectors and tests used**
- The authors' word projections, linked from Mikolov's RNNLM page (www.fit.vut.cz/person/imikolov/public/rnnlm/), described there as RNN-80 and RNN-640 "trained on Broadcast news data" plus "1600-dimensional features from 3 models". Downloads: 27, 195 and 425 MB, all read in full. No licence is stated, so we don't redistribute them, only results. The 320 set isn't online there.
- GloVe, 50 numbers, 400,000 words (69 MB, gensim-data release). Used only in the video description.
- The 8,000 questions came from a public GitHub copy, not from the paper's own link, which we didn't try. They match the paper's counts per category and reproduce its scores.

**Are these the paper's vectors?** With the rule on we get 16.2% (80), 34.7% (640) and 39.6% (1,600; 3,165 of 8,000) overall, the same as Table 2. The three sub-scores also match to within 0.1 (1,600: 23.9, 29.15, 62.2 against 23.9, 29.2, 62.2). So the rule was used on this test. That says nothing about how the sentence on the king was arrived at, and the script doesn't claim it.

| king − man + woman | nearest words |
|---|---|
| 80 | king 0.861, freeman 0.658, presley 0.647 … queen 2,029th |
| 640 | king 0.764, woman 0.422, simpson 0.316, parents 0.316, queen 0.306 |
| 1,600 | king 0.785, woman 0.430, queen 0.361, peterson 0.352, simpson 0.349 |

- With the rule, "queen" is first of all 82,390 words in the largest set, ahead of "peterson". Without it, "king" is first and "queen" third.
- The 8,000 questions, right with the rule → without it: 1,600 set 3,165 → **0**; 640 set 2,775 → 3; 80 set 1,294 → 150. In the 1,600 set all 8,000 answers without the rule are words from the question.
- Lazy method, the starting word's nearest neighbour with the same rule: 1,015 right, 12.7% (1,600 set); 13.9% (640 set). Adding the second word without subtracting the first (Linzen's "Ignore-a"): 1,611, 20.1%. Question by question (`data/rnn1600_questions.json`): 960 right with both sum and lazy, 2,205 only with the sum, 55 only with the lazy method.
- (Not in the script) closeness to "king" before → after the sum, largest set: queen 0.355 → 0.361, prince 0.405 → 0.323, adams 0.391 → 0.322, smith 0.364 → 0.313; peterson 0.346 → 0.352.
- Straight-line distances, largest set, all words at length 1: landing point to king 0.793, to queen 1.308; king to queen 1.136. The step is 83° off the direction to "queen", which is why it ends farther from "queen" than it started.
- Angles to man→woman, largest set: he–she 72°, boy–girl 73°, son–daughter 74°, father–mother 77°, brother–sister 81°, uncle–aunt 81°, husband–wife 82°, prince–princess 83°, king–queen 83° (cosines 0.313 to 0.115, prince–princess 0.128). About 10% of arrows between random words (drawn from the 12,109 commonest) agree with each other at least as well as king–queen, so that pair alone shows little. All nine leaning the same way is the evidence.
- GloVe: king 0.885, queen 0.852. Grammar questions, 7,000 whose words it knows: 36.3% with the rule, 21.1% without, because its nearest word is more often a new one.

## Guesses and illustrations
- All star positions are invented ("illustration"). Rankings, lamps, distances and angles are data.
- "that memory never grows": the recurrent network's state has a fixed size (section 3, p. 747). 1.7 explains it.

## Corrections to the curriculum entry
- The rule isn't hidden everywhere: it's stated in brackets in arXiv:1301.3781 (p. 5) and in arXiv:1310.4546. It's missing from the paper that made the sum famous, which the entry doesn't list: Mikolov, Yih & Zweig 2013.
