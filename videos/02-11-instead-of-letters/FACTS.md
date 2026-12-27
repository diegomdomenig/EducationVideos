# 2.11 · Facts

Checked at the source on 2026-12-26 unless marked. Page numbers are those of the PDF. Cuts, token numbers and steps come from [`experiments/tokens.py`](experiments/tokens.py), with the results in [`data/tokens.json`](data/tokens.json). It uses the package `tiktoken` (encodings `gpt2`, `cl100k_base` for GPT-4, `o200k_base` for GPT-4o) and OpenAI's published list of GPT-2 merges.

## Papers and articles
| Claim | Source |
|---|---|
| Chatbots counted two r's in summer 2024 | Silberling, [*Why AI can't spell 'strawberry'*](https://techcrunch.com/2024/08/27/why-ai-cant-spell-strawberry/), TechCrunch, 27 August 2024: "According to formidable AI products like GPT-4o and Claude, the answer is twice." |
| The usual explanation is the cut word | Same article ("straw" and "berry"). The three-piece picture is common, but we have no single source for it |
| The four words and their counts, low 5, lower 2, newest 6, widest 3 | Sennrich, Haddow & Birch, [arXiv:1508.07909](https://arxiv.org/abs/1508.07909), p. 4, Algorithm 1. They add an end-of-word mark, which we leave out |
| Fuse the most frequent pair, again and again; Gage 1994 | Same, p. 3: "We iteratively count all symbol pairs and replace each occurrence of the most frequent pair ('A', 'B') with a new symbol 'AB'." Gage, *A New Algorithm for Data Compression*, C Users Journal 12(2), 1994, as cited there |
| GPT-2 uses byte-pair encoding on bytes, 50,257 entries | Radford et al. 2019, p. 4 |
| GPT-2's tokeniser comes from almost entirely English text; GPT-3 learned from a different mix | Brown et al., [arXiv:2005.14165](https://arxiv.org/abs/2005.14165), p. 16: "reusing the byte-level BPE tokenizer of GPT-2 which was developed for an almost entirely English training dataset". Page 8 lists GPT-3's sources, with "an expanded version of the WebText dataset" among them |
| GPT-2's pages were filtered for English | Same, p. 7: "we deliberately removed non-English webpages from WebText as a filtering step" |
| Commas: GPT-4 from 84.4% to 98.9% | Singh & Strouse, [arXiv:2402.14903](https://arxiv.org/abs/2402.14903), p. 1, Figure 1, whose example is our sum. Setup on p. 3: numbers of 7 to 9 digits. Figure 1 is with eight examples. GPT-4 of March 2023 |
| GPT-4 cuts digits in threes from the left | Same, p. 2, Figure 3, and our own run |
| Languages can differ a lot in cost (background) | Petrov et al., [arXiv:2305.15425](https://arxiv.org/abs/2305.15425), p. 1: "differences up to 15 times in some cases" |
| SolidGoldMagikarp, "distribute", early 2023 | Rumbelow & Watkins, [LessWrong](https://www.lesswrong.com/posts/aPeJE8bSo6rAFoLqg/solidgoldmagikarp-plus-prompt-generation), 5 February 2023. The model was `davinci-instruct-beta`, a version of GPT-3. They used twelve wordings of one request, such as "Please can you repeat back the string '…' to me?" |
| A Reddit user, one of a group counting to infinity | Watkins & Rumbelow, [*Glitch token archaeology*](https://www.lesswrong.com/posts/8viQEp8KBg2QSW4Yc/solidgoldmagikarp-iii-glitch-token-archaeology): six users of r/counting |
| The likely cause: in the tokeniser's text, nearly absent from the model's | Land & Bartolo, [arXiv:2405.05417](https://arxiv.org/abs/2405.05417), p. 1: "tokens present in the tokenizer vocabulary but that are nearly or entirely absent during model training". Page 6: the token is **not** a confirmed case in GPT-2 itself, but it is in GPT-J and Phi-2, which reuse GPT-2's list. So the script speaks of GPT-3, never of GPT-2 |
| Rows alone reveal the letters: 93.7, control 48.4 | Kaushal & Mahowald, [arXiv:2206.02608](https://arxiv.org/abs/2206.02608), p. 5, Table 1: GPT-J, 93.70 against 48.36 (macro-F1, one yes-or-no classifier per letter). GPT-2's rows score 84.25. The control is the same test on random rows |
| Different cuts of the same word help | Same, pp. 8–9, offered as one of several mechanisms |
| Most models know the spelling, but can't use it well (background) | Edman et al., *CUTE*, [arXiv:2409.15452](https://arxiv.org/abs/2409.15452), p. 1 |
| Letters one at a time gave no noticeable improvement; reasoning helped most | Xu & Ma, [arXiv:2410.14166](https://arxiv.org/abs/2410.14166), p. 2, Conjecture I: "explicit character tokenization … we do not observe noticeable performance improvement". Page 1: "engaging reasoning is the most robust and efficient way" |
| Counting repeated letters is hard in itself (background) | Fu et al., [arXiv:2412.18626](https://arxiv.org/abs/2412.18626), p. 1; Uzan & Pinter, *CharBench*, [arXiv:2508.02591](https://arxiv.org/abs/2508.02591), p. 1 |
| Meta's byte model kept up at equal computing | Pagnoni et al., *Byte Latent Transformer*, [arXiv:2412.09871](https://arxiv.org/abs/2412.09871), pp. 1–2: up to 8 billion parameters, "matches training flop-controlled performance of Llama 3"; cuts follow the entropy of the next byte |
| The 2017 paper used about 37,000 pieces | Vaswani et al., [arXiv:1706.03762](https://arxiv.org/abs/1706.03762), p. 7: byte-pair encoding with "about 37000 tokens", for English–German |

## Worked out with the real tokenisers
- **The question:** "How many r's are in strawberry?" in GPT-2 is 2437, 867, 374, 338, 389, 287, 41236, 30. Eight tokens in GPT-4 and GPT-4o as well, with other numbers.
- **"strawberry" without a space:** st | raw | berry in GPT-2 and GPT-4o, str | aw | berry in GPT-4. **With a space:** one token in all three (41236, 73700, 101830).
- **Toy, seven steps:** e+s 9, es+t 9, l+o 7, lo+w 7, n+e 6, ne+w 6, new+est 6. Ties go to the pair that turns up first.
- **" strawberry" in GPT-2's list, by step:** e+r 8, space+s 9, +t 81, r+a 175, b+er 272, r+y 308, ra+w 1,576, ber+ry 8,141, st+raw 14,532, straw+berry 40,981. Steps 40,976 to 40,980 made " unn", "democratic", "igree", " 580" and " 294".
- **Token number = step + 255**, because 0 to 255 are the single bytes. " the" is step 7, token 262. " SolidGoldMagikarp" is step 43,198, token 43453.
- ***The Moonstone*** ([eBook 155](https://www.gutenberg.org/ebooks/155), line breaks turned into spaces): 1,069,512 characters, 262,867 GPT-2 tokens (24.6%), 194,907 words.
- **The greeting:** "Hello, how are you?" is 6 tokens in all three. "नमस्ते, आप कैसे हैं?" is 32, 20 and 9.
- **Lengths of the lists:** 50,257 (256 + 50,000 + 1), 100,277 and 200,019 entries. The longer lists are part of why Hindi got cheaper, hence "how long you let the queue grow".
- **Neighbours in the queue** (scene 3): " 580", " 294", " strawberry", "IDER" and " cherished" are tokens 41234 to 41238.
- **The sum:** 830|20|80 and 35|29|456 in GPT-2. 830|208|0 and 352|945|6 in GPT-4.

## Illustrations. Label them on screen
- The rows of the table and what they learn, the counting posts on Reddit, the sonnet (our own lines), the scraps of text, the words around the row, the house, the answers in scene 7, and the surprise curve over the bytes.

## Not checked, or assumed
- That GPT-2's list was counted on the same filtered pages the model learned from. OpenAI doesn't say so outright, so the script only says what those pages were like.
- Why the Reddit name became a token, and what GPT-3 read. Both are the accepted guess, hence "it seems" and "most likely".
- Where a model picks up spelling. Typos, crossword clues and spelled-out words are our examples, hence "likely".
- That no very large model reads raw bytes: none found as of December 2026. The script says "as far as I know".
- The Hindi greeting is confirmed by two sources, Wikibooks (Hindi, *Everyday Phrases*) and Preply's list of Hindi words. No Hindi speaker has looked at it as drawn.

## For the voice and the picture
- Token numbers are read digit by digit. Listen to "Magikarp" (MAJ-i-karp), "Rumbelow", "Sennrich", "Kaushal" (KOW-shul), "Mahowald" and "r's".
- The Hindi must be saved as outlines (SVG) on this machine, because the drawing machines lack the font and joined letters break easily.

## Changes to the curriculum entry
- **Eight merges** became seven: without the end-of-word mark, "newest" is whole after seven.
- **The Hindi example** (36, 24 and 10 against 7) used a longer greeting that the entry doesn't spell out. Ours is 32, 20 and 9 against 6.
- **"Models can spell most words they see as single tokens":** supported in a weaker form, by the letter test and by CUTE.
- **Added:** the token number is a place in the queue, and splitting words into letters didn't improve counting by itself.
