# 9.1 · Facts

Read on 2026-12-26. Page numbers are those of the arXiv PDFs in the version named. Documentation pages have no page numbers and change, so check them again before publishing. Toolformer was read up to page 11 and in Appendix A; the other papers in the passages used.

## Drawn by us (illustration)

Nothing was trained, run or measured by us, and no output is presented as a real model's. Ours: all strips and their wording, the markers "ask" and "over", the weather in Austin (14 °C, rain), the invented result 1742354, the four bars, the bricks (5, 5, 1), the photos, the emails, "error in line 12", and the desk with the hand.

| Sum | Check |
|---|---|
| 4817 × 362 | 1,743,754 |
| The wrong result | 1,742,354; two digits differ (thousands and hundreds) |
| Bars 60, 20, 15, 5; the two middle ones set to zero | 60/65 = 92.3%, 5/65 = 7.7% |
| Five bricks, one brick | chances of 1 in 32 and 1 in 2 |

## How tool use works

| In the script | Source |
|---|---|
| The model writes a request, a program carries it out, the result goes back into the text | OpenAI, [function calling](https://developers.openai.com/api/docs/guides/function-calling), the five steps ("Execute code on the application side"); Anthropic, [how tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works): "The model never runs anything on its own."; Hugging Face, [tool use](https://huggingface.co/docs/transformers/main/en/chat_extras): "A model **cannot actually call the tool itself**." |
| A marker stops the writing | OpenAI, [harmony format](https://developers.openai.com/cookbook/articles/openai-harmony): `<|call|>` stops generation so that the application can handle the call. Toolformer, p. 4, "Inference": decoding is interrupted, the tool is called, and decoding goes on after the response is inserted |
| The tools are described at the front | OpenAI, same guide: "functions are injected into the system message in a syntax the model has been trained on" |
| Formats differ between makers | OpenAI's harmony page; Kimi K2, pp. 26–27 (`<|tool_call_begin|>`); Hermes, `<tool_call>`, on the Hugging Face page. That they "keep changing" is our summary |
| Often run on the maker's own computers | Anthropic, same page: server-executed tools such as web search and code execution |
| Several requests at once; slow tools (description) | Kimi K2, p. 27; Anthropic, same page, on async tools |
| "harness" | common usage; no single source |

## Nobody comes

| In the script | Source |
|---|---|
| Models that report a result when no tool ran (narration); thirteen models, not stopped after a request (description) | Gurram, [arXiv:2604.16706](https://arxiv.org/abs/2604.16706) v3, 7 November 2026, p. 5: "no stop sequence is set", and the parser gives priority to a final answer in the same completion |
| Rates (description only) | p. 14, section 6.3 and Table 5 (rule-based, a lower bound): GPT-4o 0.0% of 50, Qwen2.5-7B 0.0% of 200, Hermes-3-Llama-3.1-8B 42.5% of 200, Gemini-2.0-Flash 38.5% of 200 |
| Why it happens | p. 14: in 462 of 469 runs of the proprietary models without a tool call, the model wrote the action and the final answer in one go. The same breakdown isn't given there for the open models, Hermes among them, so the narration gives no rates, and "most of it" is explained in the description |
| Limits | a preprint by one author; simulated tools; the runs in Table 5 also had the first call altered on purpose. "properties of models in this harness, not of models in general". Qwen2.5-14B: tool calls in 61% of runs here, 93.5% with native function calling |
| Failed tools (description) | Sethi et al., [arXiv:2609.14758](https://arxiv.org/abs/2609.14758) v1, Tables 2–4, pp. 6–7: Gemini 2.5 Flash; "error" 0.0% under the deployment prompt (1.2% under a neutral one); redacted value with "ok" 45.3%; on average 14.10%, and 0.87% with one added instruction |
| Our first assistant wrote the visitor's next line | video 5.1, section 4 |

## Forcing the format

| In the script | Source |
|---|---|
| Setting the bars of forbidden tokens to zero | Willard & Louf, [arXiv:2307.09702](https://arxiv.org/abs/2307.09702) v4, p. 2, as the usual approach ("setting the probabilities of invalid tokens to zero"), and pp. 4–5. Their own contribution is the fast look-up of allowed tokens. They didn't invent the masking |
| Kimi K2, 2025, "enforcer" | Kimi Team, [arXiv:2507.20534](https://arxiv.org/abs/2507.20534), p. 27: "we developed a constrained decoding module named enforcer", inspired by an existing open tool |
| "strict" (description) | OpenAI, same guide; Anthropic, [strict tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use) |
| A finished request is readable, not right | follows from the method; our example. Limits: OpenAI's harmony page, "Never execute a partial request"; Kimi K2, p. 27: the enforcer starts after the opening marker |

## When to ask

Schick et al., *Toolformer*, [arXiv:2302.04761](https://arxiv.org/abs/2302.04761) v1, 9 February 2023, Meta AI Research and Universitat Pompeu Fabra.

| In the script | Source |
|---|---|
| Requests scattered into ordinary text by the model itself | pp. 2–3, from a handful of examples per tool |
| Keep a request only if it and its result lower the loss on what follows | p. 3, "Filtering API Calls". The comparison is with the better of two cases: no request, and the request without its result |
| Several following tokens, nearest first (description) | p. 5: weights falling by 0.2 a token. Threshold 1.0, and 0.5 for the calculator (p. 15) |
| Pittsburgh, both requests and both answers | Figure 2, p. 2: "What other name is Pittsburgh known by?" → "Steel City" is kept, "Which country is Pittsburgh in?" → "United States" is dropped. The bricks are ours. During the test the request stood in front of the whole text (footnote 3, p. 3) |
| Trained on the texts with the kept requests | pp. 3–4 |
| 40 out of 100, and 15 with the hand tied | Table 4, p. 6, ASDiv: Toolformer 40.4, Toolformer (disabled) 14.8; disabled by "manually setting the probability of the <API> token to 0" (footnote 5, p. 5) |
| GPT-3 14.0, GPT-J 7.5 (description) | same table; GPT-3 "about ... 25 times larger", p. 5 |
| Nudged to ask more often, at most one request (description) | p. 6: k = 10 |
| 85 / 23 → 3.70, score −0.02; the Nile, 2.08 (description) | Table 10, p. 10 |
| Today mostly examples and rewards | Kimi K2, pp. 9–12: tens of thousands of synthetic examples, then reinforcement learning. GLM-5 (2026, [arXiv:2602.15763](https://arxiv.org/abs/2602.15763), sections 3.1 and 3.3) does the same; the auditor read that one. Anthropic's page above: trained on "thousands of successful trajectories". "Mostly" is our reading of a few makers' accounts, and the script says "as far as their makers tell us" |
| ReAct (description) | Yao et al., [arXiv:2210.03629](https://arxiv.org/abs/2210.03629) v3, pp. 1–3 |

## Simplifications

- A long number is several tokens; we draw it as one tile.
- "Starts again at the bottom" is the picture of 7.1. In practice, stored keys and values (2.10) save most of the work.
- "As if nothing had happened": the model does read a marker that says a result has arrived. The description explains this.

## Corrections to the curriculum entry

- The entry says "about 30 lines" for the program. We haven't written and counted it, so the description says "about a page of code".
- Willard & Louf are the source for doing the masking quickly, not for the idea.
