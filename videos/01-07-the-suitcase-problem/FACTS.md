# 1.7 The Suitcase Problem: checked facts

Read on 26 December 2026, as PDF. Page numbers are those of the PDF, except for Hochreiter & Schmidhuber, where they are the journal's.

## Sutskever, Vinyals & Le, *Sequence to Sequence Learning with Neural Networks* (arXiv:1409.3215, v3)
- Three authors, all at Google (p. 1). First posted 10 September 2014 (arXiv history).
- English to French, WMT'14 (p. 1). The source was reversed, the target wasn't, in training and in testing (p. 2).
- Reversing raised BLEU from 25.9 to 30.6 (section 3.3, p. 4). Table 1 (p. 6) gives 26.17 and 30.59 for single models with beam size 12. The script says "about twenty-six to almost thirty-one".
- Quote on screen: "we do not have a complete explanation to this phenomenon" (p. 4). It continues "we believe that it is caused by the introduction of many short term dependencies to the dataset".
- The average distance between corresponding words "is unchanged", but the first few source words end up close to the first few target words, so backpropagation has an easier time "establishing communication" (p. 4). Behind "gave the learning a place to start".
- The state is 8,000 numbers: four layers of 1,000 cells (p. 5), LSTM.
- Long sentences: "no degradation on sentences with less than 35 words, there is only a minor degradation on the longest sentences" (Figure 3, p. 7). The authors credit reversal (p. 2). Size and reversal weren't tested apart for this, so the script says "larger one, reading backwards".
- Gradients were capped when their norm exceeded 5 (p. 5).
- They suggest that reversing also led to "better memory utilization" (p. 5). So they don't claim it leaves the use of the memory unchanged. The script says only that the memory gets no bigger, which is certain.

## Cho, van Merriënboer, Bahdanau & Bengio, *On the Properties of Neural Machine Translation: Encoder–Decoder Approaches* (arXiv:1409.1259, v2)
- First posted 3 September 2014, a week before the Google paper (arXiv histories). Université de Montréal; Bahdanau was visiting from Jacobs University (p. 1). The script says "a group in Montreal".
- State of 1,000 numbers; trained on sentence pairs of at most 30 words, with a gated recurrent unit (pp. 2 and 4). "We observed a similar trend even when we used sentences of up to 50 words to train these models" (p. 7).
- The licence sentence and its translation: Table 2(a), p. 6, row "RNNEnc": "Il y a des questions préventives qui se posent quant à l'équilibre des droits de l'enfant dans les limites d'une entreprise de collecte de sang." The English version in the script is **our own translation**, and the screen should say so. The source has 44 words, counted by us.
- The short sentence: Table 2(b), p. 6: "Il n'y a pas encore d'accord sur les règles électorales."
- Score against length: Figure 4(a), p. 7, solid line, smoothed with a window of 10. **Read off by eye**, about ±0.4: 18.9 at 10 words, 19.8 at 15, 14.2 at 30, 7.9 at 40, 4.7 at 50, 1.6 at 70 (`data/suitcase.json`).
- "The most obvious explanatory hypothesis is that the fixed-length vector representation does not have enough capacity to encode a long sentence with complicated structure and meaning" (p. 5). It's a hypothesis, and the script says "thought the most obvious explanation was". Their decline may mix both weaknesses with the limit on training length.
- The threads from *child care center* to *droits de l'enfant* and so on are our reading, not the paper's.

## Bahdanau, Cho & Bengio (arXiv:1409.0473, v7)
- They too call the fixed-length vector a bottleneck as a conjecture (p. 1). Not in the script; it belongs to 1.8.

## Pascanu, Mikolov & Bengio, *On the difficulty of training Recurrent Neural Networks* (arXiv:1211.5063, v2)
- Blame through time is a product of one factor per step, which shrinks to zero or explodes (section 2.1, p. 2). Contributions from long ago fade relative to recent ones, hence "hears plenty about the last few words, and almost nothing about the first ones".
- Remedy for explosion: cap the norm of the gradient (abstract, p. 1; Figure 6, p. 5). The paper offers a separate "soft constraint" for vanishing.

## Hochreiter & Schmidhuber, *Long Short-Term Memory*, Neural Computation 9, 1735–1780 (1997)
- Hochreiter's analysis of the fading and exploding error dates from 1991 (pp. 1735–1736).
- The connection of the memory to itself is fixed at 1.0, the "constant error carousel" (p. 1742). Input and output gates (p. 1743). The 1997 design has no forget gate.
- "In excess of 1000" steps, on artificial tasks (p. 1735).

## Gers, Schmidhuber & Cummins, *Learning to Forget: Continual Prediction with LSTM*
- Title page: "Accepted for publication in: Neural Computation, 2000". Adds "forget gates", because the cell's contents could "grow without bound" on a continual stream (p. 2). Behind "turns into a heap".

## Computed by us (`experiments/suitcase.py`, `data/suitcase.json`). Weights chosen by hand, nothing trained.
- One-number memory at 0.9. "She was not unhappy. So she": 0, 0, 1, 0.9, 0.81, 0.729, 0.656. The longer sentence: "not" is 13 steps before the end ("un" and "happy" are separate tiles, as in 1.2), 0.9^13 = 0.254.
- 0.9^100 = 2.66 × 10^-5, 1 in 37,649. 1.1^100 = 13,781.
- Three on-off slots give 8 states, four yes-or-no answers give 16 notes. The packing rule on screen drops the oldest answer, which puts exactly two notes in every case; 0110 and 1110 share one. Other rules can share unevenly, but some notes always share.
- Forwards and backwards, thirty words in the same order in both languages, blame ×0.9 per step. Forwards every pair is 30 steps apart: 0.9^30 = 4%. Backwards the first pair is 1 step apart (90%) and the last 59 steps (0.9^59 = 0.2%). Both average 30 steps. In `data/suitcase.json`.

## Illustration
- The suitcases, their lamps and the blurring in section 3. The opening translator and *the ferret chases the dog* (our sentence). The word-for-word threads in section 5. The lamps don't show the inside of any real network.

## Not checked
- Hochreiter's 1991 thesis, which we cite through the 1997 paper.
- The final journal version of Gers et al.; we read the accepted manuscript.
- The very recent models in section 7 are only announced; 10.7 has to supply the sources.
