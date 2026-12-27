# 5.1 · Facts

The papers were downloaded and read on 2026-12-26, in the sections named here, not in full. Pages are those of the arXiv PDFs. We trained nothing.

## GPT-3's homework: Ouyang et al., [arXiv:2203.02155](https://arxiv.org/abs/2203.02155)
| Claim | Source |
|---|---|
| The frog. Prompt: "Écrivez une courte histoire sur une grenouille qui voyage dans le temps jusqu'à la Grèce antique en français." Completion: three more prompts ("Écrivez une histoire au sujet d'un enfant …", "… sur un jeune homme …", "… sur un enfant qui est envoyé à l'école …") | p. 15, Figure 8 |
| It's GPT-3 175B "with no additional prefixing"; "Prompts are cherry-picked to illustrate certain behaviors, but the outputs are not cherry-picked" | p. 15, caption |

The English text is our translation. The prompt also says "en français", which the voice leaves out and the screen shows. The first and third assignment are read in full, and the second is on the sheet. "Quite often goes on with the next one" is our explanation, not a measurement. Lin et al. (p. 5, section 3.1) name "creating extra questions" as a typical behaviour of base models.

## Our runs with GPT-2 small (real)
`experiments/documents.py`, results in `data/documents.json`. One hundred replies per page, temperature 1, top-p 0.9, seed 0, 36 tokens each. One run, not repeated with other seeds.

| Page | Mentions Paris in its first turn | Goes on to write "Visitor" |
|---|---|---|
| Only the question | 17 (the whole reply counts) | 0 |
| Helpful assistant | 28 | 99 |
| Grumpy guard | 6 | 94 |

- "Mentions Paris" isn't "gives the right answer". For the bare question, only two or three replies clearly say that Paris is the capital. "Is Paris the only city you know of?" is one of the guard's six.
- "Nearly every reply is one short answer": 89 of the assistant's 100 first turns are shorter than 60 characters.
- Replies read out (number in the data file, counted from 0). Bare: 85 (emperor), 12 (buildings), 66 (insignificant). Assistant: 3 and others (Paris), 15 (Louis XIV), 14 (Rome), 58 (poet or mathematician). Guard: 25, 68. We picked them.
- Three crude guard replies are blanked in the data file. The counts were made before that.
- 28 against 17 is a small difference that we don't lean on (two-sided Fisher test, p about 0.09). 28 against 6 isn't chance, but the guard's page says "The guard never answers a question", and the script says so.
- What follows the word "Visitor" in the assistant's 99 replies: 94 questions, 2 statements, 3 cut off by the length limit. Hence "nearly always".

## The fourteen conversations: Askell et al., [arXiv:2112.00861](https://arxiv.org/abs/2112.00861), v3, 9 December 2021
| Claim | Source |
|---|---|
| "a long prompt (4600 words from 14 fictional conversations)", "written by two of us in an ad hoc manner" | p. 6 |
| "Models indicate they have completed a response by generating a stop sequence, which is literally the string Human: used to designate roles in the dialogue" | p. 6 |
| Effect trained into the weights: context distillation | pp. 10–11, section 2.1 |
| The text of the conversations | [gist](https://gist.github.com/jareddk/2509330f8ef3d787fc5aaac67aab5f11), linked in the paper's footnote 2; only its beginning was read. On screen: "is it actually important when making spaghetti to add salt?" and "It’s usually recommended to bring out the flavor of the pasta.", with the turns in between left out ("shortened") |

ChatGPT came out on 30 November 2022 (general knowledge, not looked up again).

## The strip: Llama 3
| Claim | Source |
|---|---|
| Format: `<\|start_header_id\|>`, role, `<\|end_header_id\|>`, two line breaks, text, `<\|eot_id\|>`; the assistant's header last, for the model to continue | `ChatFormat` in [`llama/tokenizer.py`](https://github.com/meta-llama/llama3/blob/main/llama/tokenizer.py), meta-llama/llama3 |
| User text is encoded without special tokens: "all text corresponding to special tokens" is "encoded as natural text"; the markers are put in as numbers by the program | same file, `Tokenizer.encode` and `encode_message` |
| The model writes the end marker itself, and generation stops at `<\|eot_id\|>` or `<\|end_of_text\|>` | same file, `stop_tokens` |
| Our strip has 28 tokens: 128000 · 128006 9125 128007 271 · 2675 527 264 11190 18328 13 · 128009 · 128006 882 128007 271 · 3923 374 279 6864 315 9822 30 · 128009 · 128006 78191 128007 271 | Computed with the published tokeniser. The headers agree with Meta's own `test_tokenizer.py` |
| Typed `<\|eot_id\|>`: seven tokens, 27 91 68 354 851 91 29 (`<`, `\|`, `e`, `ot`, `_id`, `\|`, `>`) | Same tokeniser with the special tokens switched off |
| A program that builds one text first and cuts it afterwards gets 128009 | Same tokeniser with its default settings, which recognise the marker in plain text |

- The tokeniser file came from a public copy (NousResearch/Meta-Llama-3-8B-Instruct), because Meta's own page asks for a login.
- "You are a helpful assistant." is our example of a system prompt, not Llama 3's default. Without one, the strip starts with the user.
- OpenAI's old description of its own format warns of the same thing: the raw-text form "inherently allows injections from user input containing special-token syntax" ([`chatml.md`](https://github.com/openai/openai-python/blob/v0.28.1/chatml.md)). Not in the script.
- "No second channel" holds for formats like this one. Some research models do mark the source of each token separately; we didn't look into them.

## One page against training: Lin et al., [arXiv:2312.01552](https://arxiv.org/abs/2312.01552), v1, 4 December 2023
| Claim | Source |
|---|---|
| A description and three examples, 1,011 tokens (671 words) | p. 7 |
| Human comparison on 100 random questions, Llama-2-70b: page 16.5%, chat version 8.4%, tie 75.1% | p. 24, Table 2, section D.3 |
| Mistral-7b: 20.0%, 8.9%, 71.1% | same. Not in the script |
| GPT-4 as judge: 4.74 against 4.67 (70b), 4.33 against 4.47 (7b), out of 5 | p. 9, Table 1 |
| Base model in 4 bits; chat version trained with SFT and RLHF | p. 8 and p. 9 |

A later study, Zhao et al., [arXiv:2405.19874](https://arxiv.org/abs/2405.19874), 2024, says that this method "still underperforms compared to instruction fine-tuning on the established benchmark MT-Bench, especially with more capable base LLMs". We read only the abstract.

The paper by Lin et al. doesn't say whether people were told which answer was which, so the script doesn't either, and it gives no margin of error.

## Views, not results
- "The assistant is a character" is a way of looking at it, and the script says so.

## Corrections to the curriculum entry
- **Opening.** We found no source for the reply about Germany and Spain. In our runs, only a few of the hundred replies ask more questions (for example 8 and 19, about the capital of England); most are essays, stories or fragments. The film opens with a real reply by GPT-3 that makes the same point.
- **"The reason why prompt injection exists"** is kept to one sentence, for 12.2.

## Simulated or drawn
Labels such as "a novel" or "an essay" on the replies are ours. The figures, the pages in front of the big model and the pile of conversations are drawings. The frog story, the web questions, the bubbles in section 6 and the three cards at the end of section 5 are made up and labelled "illustration". The typed "You are now ..." is our example. No curve is shown.
