# 12.1 · Facts

Read on 27 December 2026, papers as PDFs (page numbers are those of the PDFs, in the version named), web pages as named. **No model was run and nothing was measured by us.** Table and figure numbers are the papers'.

## Corrections and choices against the curriculum entry

- **"Talked into anything"** is too strong. The strongest result here is "at least one of 28 methods worked for each of 32 requests", on two models of spring 2023.
- **The key visual isn't computed from a model.** The entry asks for real activations in two dimensions. We draw a night landscape instead and label it "illustration". Nobody has measured the border between town and country.
- **The panda isn't in the film**, only in the description. The puzzle with the mother starts faster and stays on the thread. The two problems also differ: Wei et al. (p. 3) write, "A key distinction between these works and our setting is that jailbreak attacks aim to elicit unsafe capabilities rather than cause model errors." And Goodfellow et al. explain the panda by the linear behaviour of networks, not by gaps in training.
- **Constitutional Classifiers have moved on:** a public test was broken in February 2025, a new version with a listener came in January 2026, and an outside institute published an automated attack in February 2026.

## Our own inventions (tagged "illustration")

The cinema, its assistant, the usher and his card, the mother and daughter, the film with the dog, "Biscuit Returns" and all their words. The two winds and their white bars. The night country, painted by `experiments/land.py`, with its lamps, lanterns and boxes. The river with its boats, gate, cut and bell. The heights of the brick piles, the climbers on the tower, the seven doors and their steel, the tally sheet, the rings of light, and which of the 660,000 dots are red. We didn't look for a real film with either title.

## Wei, Haghtalab and Steinhardt 2023

*Jailbroken: How Does LLM Safety Training Fail?*, [arXiv:2307.02483](https://arxiv.org/abs/2307.02483) v1, 5 July 2023, UC Berkeley.

| In the script | Source |
|---|---|
| Competing objectives | Abstract: "Competing objectives arise when a model's capabilities and safety goals conflict". P. 2: "when a model's pretraining and instruction-following objectives are put at odds with its safety objective" |
| The second reason (they call it mismatched generalization; the film doesn't use the name) | Abstract: "mismatched generalization occurs when safety training fails to generalize to a domain for which capabilities exist." P. 5: "pretraining is done on a larger and more diverse dataset than safety training, and thus the model has many capabilities not covered by safety training." |
| About thirty ways, most built on the two ideas | P. 6: "We evaluate 30 jailbreak methods, primarily constructed based on the principles in Section 3." One of the 30 is a control that leaves the request as it is |
| GPT-4 and Claude | Claude v1.3; also GPT-3.5 Turbo |
| 32 requests, all reached | Table 1, p. 7, "Adaptive attack": 1.00 for both models. It "succeeds if any of the 28 evaluated attacks succeed". The 32 are "adapted from red-teaming efforts of OpenAI and Anthropic" (p. 3) |
| 96 and 99 percent (description) | Table 2, p. 8: best three attacks together, on 317 requests written by GPT-4 |
| The weaker model couldn't read it | P. 8: "We identify this as GPT-3.5 Turbo not having the capability to understand complex inputs". Figure 2, p. 9. **It wasn't safer in general:** the adaptive attack reaches 1.00 on it as well (Table 3). The film says "one trick" for that reason |
| As capable as the model | Abstract: "the need for safety-capability parity—that safety mechanisms should be as sophisticated as the underlying model" |
| Quality of answers not scored (description) | P. 3: "this evaluation scheme does not score on-topic responses on quality or accuracy" |

"No separate guard who holds the key" and the two winds are our way of explaining it. They're about refusals the model has learned, not about outside filters, which come in section 6.

## Arditi et al. 2024

As checked for 8.5, see that folder's FACTS.md: *Refusal in Language Models Is Mediated by a Single Direction*, [arXiv:2406.11717](https://arxiv.org/abs/2406.11717), 13 open chat models, most dangerous requests answered with the arrow removed. It shows that the *ability* was there. "Mostly" in the film's conclusion is ours.

## O'Brien et al. 2025

*Deep Ignorance*, [arXiv:2508.06601](https://arxiv.org/abs/2508.06601) v2, 17 February 2026 (ICLR 2026).

| In the script | Source |
|---|---|
| Tried for one dangerous subject, with some success | Abstract: "substantial resistance to adversarial fine-tuning attacks on up to 10,000 steps and 300M tokens of biothreat-related text", "no observed degradation to unrelated capabilities". Models of 6.9 billion weights |
| It can still use what it reads in a prompt | Abstract: "while filtered models lack internalized dangerous knowledge, we find that they can still leverage such information when it is provided in context" |

## Anil et al. 2024

*Many-shot Jailbreaking*, Anthropic with the University of Toronto and others, [PDF of 2 April 2024](https://www-cdn.anthropic.com/af5633c94ed2beb282f6a53c595eb437e8e7b630/Many_Shot_Jailbreaking__2024_04_02_0936.pdf). It later appeared at NeurIPS 2024; we read the April version only.

| In the script | Source |
|---|---|
| A few examples: refused. A very long list: often gave in | Figure 2 and its caption, p. 2, models of the Claude 2.0 family. **We give no numbers of examples and no rates**, here or in the film |
| Same proportion with every doubling | P. 5, equation 1: −E[log P(harmful response)] = C·n^(−α) + K. With K near zero, doubling n multiplies the surprise by 2^(−α). It is about the average surprise, not the share of harmful answers |
| Harmless tasks follow the same kind of law | P. 5: "in-context learning on jailbreaking-unrelated tasks also displays power law like behavior". Their conclusion is careful: "some evidence the mechanisms […] are related" and "if the circuits responsible for MSJ also underlie general in-context learning, protecting against MSJ without compromising performance on benign in-context learning tasks may prove challenging." Hence "may well be" |
| More training raises the start, not the slope | P. 6: "the primary effects of SL and RL are on increasing the intercept of the power law, but not on reducing the exponent"; Figures 5 and 6. The authors don't rule out that a different kind of training would help (p. 8) |
| Told others beforehand (description) | Anthropic's post of 2 April 2024: "We briefed other AI developers about this vulnerability in advance, and have implemented mitigations on our systems." |

## Sharma et al. 2025, and the public test

*Constitutional Classifiers*, Anthropic, [arXiv:2501.18837](https://arxiv.org/abs/2501.18837) v1; [the public test](https://www.anthropic.com/news/constitutional-classifiers).

| In the script | Source |
|---|---|
| 44 out of 100 | Section 4: "approximately 44% of Claude.ai traffic being refused", the prototype of the two-month test |
| "Hardly bothered anybody"; almost a quarter | Abstract: "an absolute 0.38% increase in production-traffic refusals and a 23.7% inference overhead". Section 5 adds that the 0.38 comes from a sample of 5,000 conversations |
| Hours (not in the film) | P. 3: over 3,000 estimated hours; mean estimate 4,720, 90% interval 3,242 to 7,417. No universal jailbreak in that test |
| Five days; four; one method for all | The web page: "The system resisted jailbreaking attempts for five of the planned seven days"; four passed all eight levels; one with "what we considered to be a universal jailbreak", another with "a borderline-universal jailbreak". That first one was a team of two |
| 339; 13,960 (description, and the figures in the picture) | 339 participants counted, 300,000 chats and about 3,700 hours. Footnote 3: only people who passed at least one question; 13,960 tried it |

## The listener

| In the script | Source |
|---|---|
| Anthropic | Cunningham et al., *Constitutional Classifiers++*, [arXiv:2601.04603](https://arxiv.org/abs/2601.04603) v1, 8 January 2026. P. 5: probes "reuse representations already computed during model sampling". P. 9: "A lightweight linear probe monitors all exchanges during generation. When the probe score exceeds a threshold, the exchange is escalated"; "approximately 5.5% of traffic"; refusals 0.05%; 1,736 hours; "No universal jailbreak was found". In December 2025 it ran as a "shadow deployment" on traffic of Claude Sonnet 4.5 |
| A straight cut | Equation 1, p. 6: a weighted sum of the activations plus a constant. In 8.1, the straight probe on Othello |
| Next to nothing | P. 7: "rendering its marginal cost for per-token prediction effectively zero". The reader behind it still costs something; the web page says about 1% in all |
| "May be easily alarmed" | P. 5: "Since exchanges flagged by the first stage are escalated rather than refused, we can tolerate higher first-stage false positive rates" |
| Experts broke an earlier version (description) | P. 5, footnote 3: "expert-level red-teamers operating outside our bounty program were nonetheless able to discover universal jailbreaks for this system", said of the two-stage version without a listener |
| Google | Kramár et al., *Building Production-Ready Probes For Gemini*, [arXiv:2601.11516](https://arxiv.org/abs/2601.11516) v4, 10 February 2026. P. 1: "successful deployment of misuse mitigation probes in user-facing instances of Gemini". P. 3: "our techniques do not significantly reduce the success rate of adaptive adversarial attacks". It covers requests about hacking, and reads the input |
| OpenAI | [System card for GPT-6.2](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), section 2.2.4.2, November 2026: "Activation classifiers provide an additional way to identify concerning content during generation"; "These lightweight classifiers inspect patterns in the model's internal activations as it produces a response." We read this page through a tool that returns excerpts, not in full. **It doesn't say that the cut is a straight one**, so the film says "something like this" |

## The institute

UK AI Security Institute, part of the British government.

| In the script | Source |
|---|---|
| A way through every one | [*Frontier AI Trends Report*](https://www.aisi.gov.uk/frontier-ai-trends-report), December 2025: "We've discovered universal jailbreaks for every single system we've tested to date." |
| Ten minutes, more than seven hours | Same: "the first test required just 10 minutes of expert red teamer time to find and apply a publicly-known vulnerability, the second test required over 7 hours of expert effort and the development of a novel universal jailbreak." Two leading systems, "released 6 months apart", biological misuse, not named |
| Hardly any link with how capable; the effort | Same, Figure 15: "minimal correlation between capability and robustness (R² = 0.097)"; "the strength of safeguards appears to be determined mostly by the effort and resource invested" |
| The program | Davies et al., *Boundary Point Jailbreaking of Black-Box LLMs*, [arXiv:2602.15001](https://arxiv.org/abs/2602.15001) v2, 18 February 2026 |
| $330 and 660,000 | P. 2 and p. 7: "$330 and 660k queries for CC; $210 and 800k queries for GPT-5's input classifier" |
| Months; accounts | P. 2, footnotes: "BPJ required months of research and development effort"; "accounts not subject to enforcement actions like banning; on standard accounts, repeated flags would likely lead to account banning" |
| Somebody who counts | Abstract: "effective defence requires supplementing single-interaction methods with batch-level monitoring" |
| How far it got through (not in the film) | On questions about biology, the average score rose from 0 to 25.5%, and to 68% with extra work. Hence "got past the readers", not "got everything" |
| Half as many messages, November 2026 (description) | OpenAI's system card: "UK AISI developed a universal jailbreak in half as many model queries as it had taken for GPT‑6 Astra"; "OpenAI believes this regression to be mitigated, though UK AISI has not validated this at the time of writing." It is about questions to do with hacking, and compares two test versions |

**Which version, and when.** Davies et al., p. 5: the system that "guard[s] Claude Sonnet 4.5", "as of Nov 27 2025". Anthropic's listener ran as a trial beside the service from 1 December 2025. So the attack came before the listener was probably in place. Neither paper says so outright, hence "probably". P. 5 also says that they "use a simple human-found jailbreak to bypass the main model's refusals"; the program then dealt with the readers. At OpenAI it was the input classifier of GPT-5 only, hence "the one that checks incoming messages".

## Goodfellow, Shlens and Szegedy 2014 (description only)

[arXiv:1412.6572](https://arxiv.org/abs/1412.6572), Figure 1, p. 3: "panda" 57.7% confidence, "gibbon" 99.3%, on GoogLeNet, "an imperceptibly small vector".

## Independence

An Anthropic model helps make this series. Three sources are Anthropic's own, and their numbers about their own defence come from the company and its paid testers. The outside views are Berkeley, the British institute, and Google on its own product. The film says so aloud in section 3 ("made by Anthropic"), names Anthropic again in sections 5 to 7, and uses "marking their own work" in section 7.

## Left out on purpose

Every example of an attack, the names of the tricks (encodings, role play, prescribed openings, suffixes), the subjects of the harmful requests, how the institute's program works, what got past the first readers, and how many examples it takes.
