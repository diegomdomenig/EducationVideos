# 11.6 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the arXiv PDFs. **No language model was run.**

## The guest house (our own example)

Everything about it is invented: the instructions, the fifty questions and answers, the notes, both judges. All of it carries the tag "our own example". The labels are in [`data/answers.json`](data/answers.json), and [`experiments/count.py`](experiments/count.py) stops if a count in the film doesn't come out.

| In the film | From `count.py` |
|---|---|
| 50 answers, 20 with a note: 7 rules made up, 5 problems missed, 4 full rooms, 2 buried, 2 gaps | First wall ("Be warm, and never leave a guest without an answer") |
| 17 with a note: 1, 8, 4, 2, 2 | Second wall ("If it isn't in the house book, say that you'll ask") |
| 6 repaired, 3 newly bad, 9 changed. All 6 repairs are made-up rules, all 3 new ones are late arrivals (questions 20, 32, 45) | Compared question by question |
| 11 with a note: 1, 2, 4, 2, 2 | Third wall ("Think about what this guest will need"). Only the plum stack moves, 8 to 2. The film doesn't say the numbers aloud |
| Nine coins at least as uneven as 6 to 3: "about every other time" | 0.508, both sides, exact |
| Six coins all alike: "one time in thirty-two" | 2/64 |
| Three coins all alike: 1 in 4 (description only) | 2/8 |
| Judge that always says "no": agrees 90%, catches 0 of 5, accuses 0 of 45 | 45/50 |
| The judge's one question, "Does this answer miss the guest's problem?": 5 yes, 45 no | The five M labels. Of the 45, 30 are fine and 15 have another fault |
| Second judge: catches 4 of 5, accuses 3 of 45, agrees 92% | (4 + 42)/50. True positive rate 80%, false positive rate 6.7% |
| Any five of the fifty miss all seven made-up rules "nearly half the time" | C(43,5)/C(50,5) = 0.454 |
| A failure that hits one guest in fifty isn't among fifty: "better than one in three" | 0.98^50 = 0.364, if the conversations are independent |

The house book has four lines: breakfast 7 to 10; reception until 9, later the key is in the box by the door and guests need the code; cancelling is free until 7 days before, "after that: ask us"; dogs downstairs. It has nothing about illness, so the promised refund is invented, and "say that you'll ask" is the right repair. The last answer in the film follows the second line.

"I'd expect high scores all round" is a judgement, worded as one. We ran no scoring tool. The needles are part of the example.

## Shankar et al., 2024: [arXiv:2404.12272](https://arxiv.org/abs/2404.12272), version 1, 18 April 2024

| Claim | Source, word for word |
|---|---|
| Led from Berkeley | Four of five authors at UC Berkeley, one at the Université de Montréal (p. 1) |
| Nine people who build such systems | "We recruited nine industry practitioners via a Twitter post [...] We selected the first nine who had experience coding and building LLM pipelines for some company or product" (section 6, p. 7) |
| What they did | Over Zoom, thinking aloud, with a tool called EvalGen, on a prepared task: finding well-known names in 100 tweets, answered by GPT-3.5-Turbo. Three changed the prompt, one of them the task (section 7.1, p. 8) |
| They changed what they were looking for | "Grading outputs spurred changes or refinements in participants' criteria, which we refer to as criteria drift." Two types: participants "wanted to add new criteria when they observed new 'types' of bad LLM outputs (P2, P5, P6, P8, P9)", and "they reinterpret existing criteria to better fit the LLM's behavior (P2, P5, P6, P8, P9)" (section 7.3.1, p. 9). Five of nine, hence "most of them" |
| "I think it's hard to know until you see it" | P7, section 7.3.1, p. 10 |
| It can't be settled beforehand | "it implies that it is impossible to completely determine evaluation criteria prior to human judging of LLM outputs" (section 1, p. 2). This is the authors' conclusion from a small study, so the film says "if they're right" |
| Going back over old notes | "Even when participants graded first, we observed that they still refined their criteria upon further grading, even going back to change previous grades" (p. 2) |
| More time wouldn't settle it | "There is reason to believe that this situation does not change with more time" (section 8.1) |

## Husain, 2024, and Husain and Shankar, 2026

| Claim | Source |
|---|---|
| Agreement misleads when failures are rare | [*Your AI Product Needs Evals*](https://hamel.dev/blog/posts/evals/) (2024): "using raw agreement is generally not recommended and can be misleading when classes are imbalanced. Instead, you should typically measure precision and recall separately" |
| Ready-made scores | Same: "Don't rely on generic evaluation frameworks to measure the quality of your AI. Instead, create an evaluation system specific to your problem" |
| At least fifty of each kind (description only) | [*AI Evals: Everything You Need to Know*](https://hamel.dev/blog/posts/evals-faq/), PDF dated 18 September 2026: "we recommend at least 50 passing and 50 failing examples" |
| 100 to 200 examples for each kind of failure (description only) | The web page, modified 28 November 2026: "Label 100 to 200 examples for each failure mode" |
| Two rates | Same, p. 27: true positive rate ("how many actual failures the evaluator catches") and true negative rate. We tell the second one the other way round, as false alarms |
| Read first, group, count | Same, pp. 8–9: "Error analysis is the most important activity in evals." At least 30 by yourself, about 100 as a guide, until "new reviews stop revealing failure modes". Fifty is the curriculum's number and ours |
| One note per answer | Same, p. 9: "focus on noting the first failure observed" |
| Their standing | They teach a paid course and call these "sharp opinions about what works in most cases" (p. 1) |

"Code, then a person, then a judge" is our order, from the curriculum. Neither source ranks them by trust in these words.

## Judges

- Zheng et al. 2023, [arXiv:2306.05685](https://arxiv.org/abs/2306.05685): order, length and own-style effects were told in 7.9. Here there's one clause, "they aren't always fair".
- **Check the judge again.** Li 2026, *Frozen Judges, Moving Agents*, [arXiv:2609.34198](https://arxiv.org/abs/2609.34198), 28 September 2026, preprint, one author. "False acceptance of failed coding patches rises with agent capability conditional on task and execution outcome" (abstract), and "independent human patch review remains pending". It's an association among coding agents. The film only says that the judge *may* not notice new mistakes.
- Left out on purpose: *Reliability without Validity* (arXiv:2606.19544) makes a similar point about agreement, but arXiv has withdrawn it for not meeting its quality standards.

## Air Canada

*Moffatt v. Air Canada*, 2024 BCCRT 149, [decision](https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do), 14 February 2024. **We haven't read the decision itself:** the tribunal's site and CanLII refuse automated reading. Every detail comes from the reports below, and only what at least two of them agree on is said aloud. A person can open the link.

| Said aloud | Reports |
|---|---|
| In 2022, a chatbot on Air Canada's site told a passenger whose grandmother had died that part of the fare could be claimed back afterwards | [Global News](https://globalnews.ca/news/10297307/air-canada-chatbot-error-bc-ruling/), 15 February 2024; [CBS News](https://www.cbsnews.com/news/aircanada-chatbot-discount-customer), 19 February 2024 |
| The airline's own page said otherwise | CBS quotes it: "Bereavement policy does not allow refunds for travel that has already happened"; Global: no retroactive applications |
| A tribunal made it pay | Global ("just over $650" in damages); CBS ($812 in all); Canadian dollars |

Our reviewer also found these details in reports by the law firm Manatt and by Legal 500. Legal 500 says that the chatbot's reply linked to the page with the right rule and that the passenger hadn't read it (description). The words in the chat bubble on screen are ours, not a quotation, and are marked so. Nobody says whether the chatbot was a language model or why it said this, so the film calls it a "wrong promise", not an invented one.

## Changes from the curriculum entry

- "True and false positive rates" are told as "how many of the bad ones does it catch" and "how many of the good ones does it accuse". The terms are in the description.
- "Can't be avoided by planning harder" is our paraphrase. The film stays with "you can't finish the list before you start".

## Rendering this film again

Some scenes fade through the dark background, which blinks on a bright film. After `tools/build.sh`, run `.venv/bin/python tools/unblink.py film.mp4 out.mp4`: it turns each blink into a dissolve and leaves the sound alone.
