# 5.2 · Facts

Sources were read on 2026-12-26 as arXiv PDFs. Page numbers are those of the PDFs. Nothing was trained.

## LIMA: Zhou et al., [arXiv:2305.11206](https://arxiv.org/abs/2305.11206), version of 18 May 2023

| Claim | Source |
|---|---|
| "A team around Meta" | p. 1: Meta AI, with Carnegie Mellon, Southern California and Tel Aviv |
| 1,000 chosen examples, no reinforcement learning, a base model of 65 billion numbers (LLaMA) | Abstract; §2, Table 1: 750 from Stack Exchange, wikiHow, Reddit and Natural Instructions sources, and 200 written by the authors, by the table's rows (the introduction says 750 and 250) |
| At least as good as GPT-4 in 43% of cases | Abstract; Figure 1, p. 5: LIMA wins 18%, tie 25%, loses 57%. 300 test requests, one answer per model, crowd workers (§4.1). Rivals sampled in April 2023: Alpaca 65B, DaVinci003, Bard, Claude, GPT-4 |
| GPT-4 was "the best model around" | §4.1: "currently considered the state of the art" |
| About 750,000 tokens | Table 1, caption: "roughly 750,000 tokens" |
| The markers, and the one that ends a turn | §3: a special end-of-turn token after each utterance, which plays the role of "halting generation" |
| "invoked through limited supervision" | §6, p. 8: "reinforces the hypothesis that such capabilities are learned during pretraining, and can be invoked through limited supervision" |
| Judged by people and by an AI | §4.1 and Figure 2: the comparison was repeated with GPT-4 as the judge (19% + 15% = 34% against itself) |
| "Reports no test of what the model knew" | Our reading of the whole paper: preferences, a manual pass/fail check of 50 answers (88% met the request), ChatGPT's 1–6 grades, dialogues. No knowledge, maths or coding test, and no comparison with the untouched model |
| The authors' own limits (description) | §7, p. 10: writing examples is hard to scale up; "not as robust as product-grade models" |

## The False Promise: Gudibande et al., UC Berkeley, [arXiv:2305.15717](https://arxiv.org/abs/2305.15717), 25 May 2023

| Claim | Source |
|---|---|
| "One week later" | arXiv stamps on p. 1 of both papers: 18 and 25 May 2023 |
| About a hundred thousand of ChatGPT's answers | §1: "100k ChatGPT outputs from broad-coverage user inputs"; §3: about 50K dialogues, 27K and 10K answers |
| Two hundred times as much text | Up to 150 million tokens (abstract) / 0.75 million = 200 |
| About two times in three as good as ChatGPT | Figure 1, left, read off the chart: about 67% at 150 million tokens (about 70% at 20 million; the untouched model about 2%). About 70 workers, 255 requests, without coding or non-English ones (§4.1, footnote 3) |
| Trivia: 20 before, 15 after, ChatGPT 31 | Table 1, p. 8, Natural Questions, 13B. The 7B model went from 17 to 10 |
| 6,000 trivia examples: 20 to 27 | Same table; §3 for the 6,000 |
| A list where ChatGPT has a list: 13%, 81%, ChatGPT with itself 83% | Table 2, p. 8: LLaMA, 150M tokens, "ChatGPT #2" |
| Raters missed the mistakes | §4.4, p. 7: "can easily be deceived by stylistic components" |
| Three sizes, the same lessons | Figure 1, right, read off the chart: as good as ChatGPT or better about 50, 66 and 67% for 1.5B (GPT-2), 7B and 13B (LLaMA). Figure 4, bottom, read off the chart: trivia 0.5, 11 and 13.5; general knowledge (MMLU) 27, 30.5 and 34; coding (HumanEval) 0.7, 9 and 13. 13 / 1.5 = 8.7, "almost nine times" |
| All three tests below the untouched model | Figure 4, top, 13B with 150 million tokens, read off the chart: MMLU about 48 to 34, HumanEval 15 to 13, Natural Questions 25.5 to 13.5 (shown as 25 and 13). No amount of examples got above the untouched model |
| Why: "believe", not checked | §4.3, p. 7: "We believe that these performance regressions arise from a distribution shift and tension between the conversational-style fine-tuning data and the downstream benchmarks." "Pulls against what a test asks for" is our wording. "The knowledge wasn't lost" is a conditional of ours |
| "extract its own knowledge" (not quoted in the film) | §5, p. 8: "finetuning acts as a lightweight method to train the model to extract its own knowledge" (they credit Schulman, 2023) |
| Only the model's answers are scored | §4.1: "standard LM losses on only the model outputs" |

## How strong is the idea?

| Claim | Source |
|---|---|
| 1,000 general examples against 1,000 of maths: 14.7% and 46.5% | Raghavendra, Nath & Hendryx, [arXiv:2410.03717](https://arxiv.org/abs/2410.03717), §3.3 and Table 2: Llama-3 8B, the LIMA data against GSM8k. Spoken as 15 and 47 |
| It goes on improving with more | Same, §3.2 and Figure 1, up to 7,500 examples. Their verdict on the hypothesis (abstract): "at best, an over-simplification" |
| The judge preferred the weaker model 84% of the time | Same, Table 2: 84.4% against 0.24%, 14.2% neither. Judge: GPT-4o with LIMA's instructions, on the maths questions. On the paper's other task (multi-hop questions) the judge preferred the better model, 57 to 20 (description) |
| New facts: slow, and more mistakes about old ones | Gekhman et al., [arXiv:2405.05904](https://arxiv.org/abs/2405.05904), abstract, §4.3 and §4.4, PaLM 2-S, questions without documents. The harm is mostly avoided by stopping early or leaving unknown facts out. One study of one model. Against it (description): Raghavendra et al., §5, Tables 3 and 4: from 8 to 65% on direct questions about 100 new events |

## Illustrations. Label them on screen

- Everything about Pocket: its example, its answers before and after, "a few hundred examples". The lamp sentence is the invented one from 3.4. The voice says that both answers are made up.
- The voices' shares in section 3, and the dark plain with its lights. Nobody can count what a model knows in this way.
- The numbered answer that turns red. The original is Figure 2 of the Berkeley paper.
- Meta's floor of cards in section 4: only its label is a fact.
- How the 300 picks, the cards and the verdicts are arranged. The totals are real. Of the hundred verdicts, 98 are drawn (84, 14, and 0.24% rounds to none).

## Our reading, or not checked

- That Meta's model had more to draw on because it was five times as large is our guess. The voice and the screen say so. The papers use different models, examples, raters and rivals.
- That the person's words aren't scored is a common choice, stated by the Berkeley paper. LIMA doesn't say what it does.
- FLAN ([arXiv:2109.01652](https://arxiv.org/abs/2109.01652)) is only in the description. In it, such training helped the models of 68B and 137B on new tasks and hurt those of 8B and below (§4.2, Figure 7).
- The Berkeley paper calls the trivia test in Table 1 "zero-shot", and the one in its charts "3-shot". The levels differ, the trend is the same.
- That people train models to play the user (description) is general knowledge, without a source here.
- The spoken line that Pocket's harbour answer was already in it relies on 3.4's page, and the capital of France on 5.1's sections 2 and 3 (GPT-2 is asked for it a hundred times). Checked against 5.1's draft 1. Lin et al.'s figures are left to 5.1.

## Changes to the curriculum entry

- **"Imitation mostly copies style"** holds for broad imitation. With examples of the task itself, the same paper found real gains.
- **"Both were right"** is gone. The papers measured different things: LIMA reports no test of knowledge. A later paper calls its hypothesis an over-simplification.
- **Left out of the narration:** FLAN.
- **Added:** the three sizes, Raghavendra et al. as the counterexample, Gekhman et al. on new facts.
