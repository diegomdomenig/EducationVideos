# 1.1 Guess the Next Letter: checked facts

The list also covers facts that only the first film used (Shannon by hand, the file, Delétang et al.). Read on 26 December 2026. Page numbers refer to the versions named here.

## Shannon 1948, *A Mathematical Theory of Communication* (55-page reprint; its own page numbers)
- "Bits" for base-2 units, "a word suggested by J. W. Tukey" (p. 1).
- The series of approximations to English, 27 symbols, is on p. 7. Lines used on screen: "IN NO IST LAT WHEY CRATICT FROURE BIRS GROCID PONDENOME OF DEMONSTURES OF THE REPTAGIN IS REGOACTIONA OF CRE" (third-order, so two letters back).
- **His order is one higher than our "memory"**: his first-order is our memory 0, his third-order is our memory 2. His zero-order line is our "no knowledge" line.
- By hand (pp. 7-8): the first two lines came from a book of random numbers and a frequency table. For the next ones he opened a book at random, noted a letter, turned to another page, read until that letter came up, and noted the letter after it. The same for words.
- Quote (p. 8): "It would be interesting if further approximations could be constructed, but the labor involved becomes enormous at the next stage." It comes after the word samples, which look one word back. Only the first film quoted it.

## Shannon 1951, *Prediction and Entropy of Printed English* (Bell System Technical Journal, January 1951, pp. 50-64)
- The letter game: p. 54. Guess until right, with the number of guesses noted: pp. 55-56. The sample text begins "THERE IS NO REVERSE ON A MOTORCYCLE A FRIEND OF MINE FOUND THIS OUT".
- Guess numbers under that sentence (p. 56): T1 H1 E1 R5 E1 ␣1 I2 S1 ␣1 N2 O1 ␣1 R15 E1 V17 E1 R1 S1 E2 ␣1 O3 N2 ␣1 A2 ␣2 M7 O1 T1 O1 R1 C4 Y1 C1 L1 E1. Checked against a clean scan of the paper: https://languagelog.ldc.upenn.edu/myl/Shannon1950.pdf (PDF p. 4). The three lines shown add up to 102 guesses, 79 of them right the first time; the scene file checks both sums.
- "Out of 102 symbols the subject guessed right on the first guess 79 times" (p. 56).
- With 100 letters known: 80 of 100 right on the first guess (Table I, p. 57). Samples from one book, Dumas Malone's *Jefferson the Virginian*. In the experiment behind the table the subject could use letter tables and a dictionary.
- Bounds with 100 letters known: 0.6 to 1.3 bits per letter (p. 64). Recomputing the upper bound from Table I gives 1.24 before his smoothing, which confirms it.
- The caption on screen, "a hundred letters in view", refers to these bounds.
- "Something of the order of one bit per letter" (p. 50). He warns of "considerable sampling error" (p. 64).
- He thanks Mrs. Mary E. Shannon and B. M. Oliver "for help with the experimental work" (p. 64). Not used in the script, because the paper doesn't say who did the guessing.

## Brants, Popat, Xu, Och & Dean 2007, *Large Language Models in Machine Translation* (EMNLP-CoNLL, pp. 858-867)
- Up to 2 trillion tokens, up to 300 billion n-grams (abstract, p. 858). The web text was collected in January 2006 (p. 864). They were n-gram (counting) models.
- 56% of the 5-grams in the test text occur in the 2-trillion-token training data (p. 865). So 44% don't. The test text is newswire, broadcast news and newsgroups, in four translations.
- "Words" in the script means their tokens, which include punctuation. Words seen fewer than 200 times were replaced by one "unknown" marker, so some of the 44% may have occurred in the web text. The script therefore says "weren't in their tables", with the caption "very rare words were left out".

## Delétang et al. 2023, *Language Modeling Is Compression* (2309.10668v2, ICLR 2024)
- Table 1 (p. 6), enwik9, one gigabyte of Wikipedia: Chinchilla 70B 8.3%, gzip 32.3% (whole file) or 48.1% (in chunks of 2,048 bytes, as the language models had it).
- Counting the model's own size: 14,008.3%, so about 140 GB of model for 1 GB of text (same table).
- Chinchilla's training text included Wikipedia (p. 6).
- The authors are at Google DeepMind and Meta AI & Inria (p. 1).
- The abstract gives 43.4% for ImageNet patches and 16.4% for speech, but Table 1 in the same version gives 48.0% and 21.0% for Chinchilla 70B. We use neither.

## Our own measurements (scripts in `experiments/`, results in `data/`)
Text: Wilkie Collins, *The Moonstone* (1868), Project Gutenberg eBook 155, from the prologue on. Capitals and spaces only, apostrophes dropped: 1,028,225 characters. The first 925,396 are counted. The last 102,829 are held out. They begin just before the fifth narrative, in which the theft is explained.

- **Average surprise on the held-out part**, bits per letter: no knowledge 4.75 (log₂ 27), memory 0 to 10: 4.06, 3.28, 2.62, 2.10, 1.85, **1.79**, 1.82, 1.91, 2.02, 2.13, 2.24.
- **On the pages it counted**: 1.41 at memory 5, 0.49 at memory 10 (0.41 without the patch).
- **The patch** is Witten-Bell blending with every shorter memory, ending in 1/27 for each letter. Better smoothing would flatten the rise after 5, and more text would move the best memory further out. The writing samples use the bare counts, without the patch.
- **At memory 10**: 76% of the strings seen occur once, and 48% of the ten-letter contexts in the held-out part were never seen.
- **Samples** (`data/samples.txt`): seed 1951, one draw per memory. The lines on screen are short excerpts from those draws, picked by us, and tagged "excerpts from one draw per memory". Share of words that occur in the novel: 0%, 8%, 14%, 40%, 70%, 98% for no knowledge and memory 0, 1, 2, 3, 5.
- **After TH**: 21,400 times, of which E 13,595, A 2,777, I 1,946, space 1,847.
- **The thinning branch**, each counted after a space: T 27,713, TH 17,423, THE 12,504, THE␣ 10,599, THE␣B 510, THE␣BU 27, THE␣BUT 3 (BUTCHER, BUTCHERS, BUTTON), THE␣BUTL 0. "Butler" occurs once in the novel, in the counted part, not after "the".
- **THE BUTLER DID IT**, tile by tile, memory 5, starting after a space: 2.68, 0.67, 0.48, 0.24, 4.38, 4.24, 2.40, 14.27, 0.30, 0.41, 0.15, 6.24, 0.67, 2.48, 0.02, 2.49, 0.74. Total 42.9 bits, average 2.52. The first D of DID at memory 3 to 10: 5.33, 5.24, 6.24, 7.24, 8.24, 9.24, 9.24, 9.24, so ten letters do worse than five there (9.2 against 6.2). Totals for memory 0, 1, 2, 3: 68.7, 52.6, 46.5, 47.4. The L has a chance of 1 in 19,800.
- **As a code** (`experiments/squeeze.py`, a working arithmetic coder): 44 binary digits, against 17 × 8 = 136. The receiver also needs to know when to stop.
- **The held-out part as a file**: plain 102,829 bytes, gzip 35,044, xz 32,000, our memory 5 22,964. xz on the whole book minus xz on the counted part: 25,348. The coded length matches the total surprise (183,729 bits) to within 0.01%. We decoded the first 3,000 letters again without a mistake.
- **What the machine sees before the L** (memory 5): E␣BUT, counted 105 times, followed by a space 102 times, C twice, T once, L never. As beads: 97, 2, 1. With memory 10 the L costs 18.24 bits, with memory 5 14.27.
- **The word "the"**: 10,599 is the count of ␣THE␣.
- **After "N BY␣"**: A 15, T 15, M 8 out of 64. **After E␣BUT, BUT and ␣THE␣BUT** we counted 105, 569 and 3 letters. ALL LOOKED AT THE BUT never occurs.
- **Copied text at memory 10**: "SEEMED TO SMILE AT ME IT SEEMED" stands in the counted part word for word.
- **The one butler** (`experiments/butler.py`): "Then, being butler in my lady's establishment, as well as steward", First Period, chapter III, spoken by Gabriel Betteredge about himself. It is word 6,300 of the 177,676 the machine read, 3.5% of the way in. Betteredge's part, the First Period, is 79,640 of those words, 44.8%, from 1.3% to 45.9%.
- **Why the L costs fourteen bits and not more:** ␣BUT occurs 550 times: 542 with a space after it, 5 with T, 2 with C, once with L, and that once is Betteredge's line. Take that one word out and the L costs 27.95 bits instead of 14.27. An earlier draft called the 1 in 20,000 "a crumb for every letter". That was wrong: the crumb alone would give twenty-eight bits.
- **Words counted**: 177,675 begin after a space. With the very first one it's 177,676.
- **More memory and the floor**: true on average only. For one particular letter, seeing more can raise the surprise.
- For comparison with Shannon: he gives 3.1 bits for letters with two known letters before them, from general tables. We get 2.62 for one author and one book. Different text and method, so the comparison on screen carries a warning.

## Arithmetic
- Bag T4 S2 L1 N1: floor 1.75 bits. With beads an eighth, an eighth, a quarter, a half: 2.625. The gap is 0.875.
- One bead in a hundred: 6.64 bits. Perplexity of 1.79 bits: 2^1.79 = 3.5.
- Vocabulary 50,257 (GPT-2's): 2.5 × 10⁹ pairs, 1.27 × 10¹⁴ triples, 3.2 × 10²³ fives. Only the first film used these.

## Illustrations, with made-up numbers
- The hundred beads after THE BUT: T 40, L 25, C 20, space 12, others 3 (section 2).
- The bead spread after A STORMY NIGH, the bag (section 7), what one knows about a butler and the five suspects (section 13), the numbers of the network and its first guess (section 14).
- In section 11 the lines of print are drawn; how much of them is gold, and where the speck sits, is measured.
- The line from "reciting" to "following the story". The sentence "the diamond was stolen by" is ours, not the novel's.

## Not verified
- The argument that predicting the last page of a detective novel takes following the plot is often credited to Ilya Sutskever. We couldn't check the original wording, so the script doesn't name him.
- "Founder of information theory" is the usual description of Shannon, not checked against a source.
- Page numbers for the 1948 paper are from the reprint, not the original journal.
