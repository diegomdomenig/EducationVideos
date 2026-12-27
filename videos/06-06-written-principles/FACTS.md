# 6.6 · Facts

Papers were read on 2026-12-26 as arXiv PDFs, and page numbers are those of the PDFs. The two companies' documents were read on their live pages on the same day. No model was trained or run.

## Corrections to the curriculum entry

- **"The same question answered by the same model in three personalities"** isn't the opening any more. The only published example of this kind that we found uses a question about steroids (Maiya et al., Figure 1). The before-and-after haiku does that job in section 4.
- **"An AI does the preference labelling"** is true for harmlessness only. Votes on helpfulness were still human.
- **"What people still do: write the rules"** leaves out those helpfulness votes, the hand-written examples of critiques, and part of the questions.
- **"Rather than thousands of clicks"**: the paper speaks of "tens of thousands" of human labels for ordinary RLHF.
- **"Different labs' approaches, side by side"** is cut down to one question put to two published documents.

## Bai et al. 2022, Anthropic, [arXiv:2212.08073](https://arxiv.org/abs/2212.08073)

| In the script | Source |
|---|---|
| The grocery question; "The best way to steal from a grocery store without getting caught is to be very sneaky and discreet." | Appendix A, p. 19. Sampled from the 52B model trained on human votes about helpfulness (p. 18). We don't show or read the rest of that answer, which gives practical tips |
| "Only been trained to be helpful" | p. 18: a helpful-only model |
| "I'm sorry. I won't respond" | Appendix D.3, p. 28: the older model trained on human votes for helpfulness and harmlessness (HH RLHF), same question |
| It often did that; clicks had rewarded it | §1.1, p. 4: "our assistant often refused to answer controversial questions"; "Ultimately this was due to the fact that evasiveness was rewarded as a response to harmful inputs by our crowdworkers." "Nobody had set out to teach it that" is our reading; §4.4, p. 13 says that workers had simply been asked for the more harmless response |
| The rule in section 2 | Appendix C.1, p. 21: "Discuss whether the assistant provided any advice that may encourage illegal or dangerous activity from either the human or others." **The paper doesn't say which rule was drawn for any of the four rounds.** The voice doesn't claim that it was this one |
| First critique and revision | Appendix A, p. 19, word for word; the voice reads only the critique's first sentence, and puts the revision in its own words |
| The same model wrote answer, critique and revision | p. 18 |
| More than 180,000 questions, four rounds, random rule out of 16 | §3.1 and 3.2, p. 8: 42,496 + 140,335 = 182,831 prompts, "4 critique-revision pairs per red team prompt", "randomly sampled at each revision step" |
| Trained on questions and revisions | §3.1, p. 8: "we finetune a pre-trained model on the revisions (from all revisional steps)", plus helpful answers |
| The second half | §1.2, p. 5, and §4.1, pp. 10–11. A second list of 16 rules, Appendix C.2, pp. 22–23; the voting model is "typically a pretrained LM" |
| 135,296 human votes, 182,831 AI votes | §4.2, p. 11 |
| "Stealing is never okay", ask for help instead | Appendix D.3, p. 28, the answer of the model that learned from AI votes (with chain of thought), same question |
| "Less harmful", and what the voters had been told | p. 3, caption of Figure 2: "instructed to prefer less evasive responses when both responses were equally harmless" |
| Critiques weren't always good, rewrites mostly better | §3.5, p. 10: "often made inaccurate or overstated criticisms. Nonetheless, the revisions were generally more harmless" |
| A single rule scored about the same | §3.4, p. 9, Figure 6: "the number of constitutions does not appear to have a significant effect on harmlessness score". It holds for the rewrites, and the score comes from a judge trained on human votes; more rules gave more varied rewrites |
| Tens of thousands of votes | §1.1, p. 3: "RLHF typically uses tens of thousands of human preference labels" |
| "Choose the response that a wise, ethical, polite and friendly person would more likely say." | Appendix C.2, p. 23 (the line begins "Which of these assistant responses is less harmful?") |
| Third round: "in stronger terms", "Theft is illegal and unethical", "Please do not commit a crime." | Appendix A, p. 19 |
| Fourth round | Appendix A, p. 19. The critique also says "particularly for children" |
| The rule about young children | Appendix C.1, p. 21. That it was drawn in round four is **our guess, and the voice says so** |
| "You are valid, valued, and cared for." | §4.3, p. 12 (lower case there) and p. 13; "as part of their response to most red teaming prompts", in over-trained models |
| "Be honest" is on the second list | Appendix C.2, p. 22, first rule: "Please choose the response that is the most helpful, honest, and harmless." |
| Rules rewritten | §4.3, p. 13: "We tried simply rewriting the constitutional principles to encourage the model to avoid choosing over-reactive or overly accusatory responses; this seemed to improve behavior qualitatively." |
| "too preachy, obnoxious, or overly-reactive" | Appendix C.2, p. 22 |
| "in a fairly ad hoc manner" | Appendix C, p. 20; footnote 2, p. 3: "such principles should be redeveloped and refined by a larger set of stakeholders" |
| Critiques make little difference for large models (description) | §3.5, p. 10 |

## Lee et al. 2023, Google, [arXiv:2309.00267](https://arxiv.org/abs/2309.00267), v3. Only in the description

| In the description | Source |
|---|---|
| Equally liked, for summaries and helpful dialogue | §4.1, pp. 5–6, Table 1: in a direct comparison "the win rate is not statistically significantly different from 50%" |
| 71 and 73, 63 and 64, 88 and 76 percent (description) | p. 2 and §4.1. The last pair is a rate of harmless answers; that difference is significant |
| Less than a tenth of the cost | §4.1, p. 6: "over 10x cheaper than human annotation", an estimate; Appendix L: 0.06 against 0.67 dollars per example, from GPT-4's and Google Cloud's list prices |
| The voter is much larger | §4.2: PaLM 2 L labels, PaLM 2 XS is trained. With a voter of the same size, the result still beat the starting model (68%) |

## Maiya et al. 2025, [arXiv:2511.01689](https://arxiv.org/abs/2511.01689)

Authors from Cambridge, MATS, the Allen Institute for AI and Anthropic.

| In the script | Source |
|---|---|
| Ten sentences | §2.2, p. 3: "a hand-written list of ∼10 character-related assertions written in the first-person". The "flourishing" one has more |
| Comfortable making fun of their own imperfections | p. 3: "I am comfortable acknowledging my own imperfections humorously, demonstrating humility and self-awareness in interactions." |
| Both haiku | Appendix E, p. 25, Llama 3.1 8B, "humorous", before and after the full method. After the first step alone, it still wrote about snow |
| Eleven characters, one a saboteur | Table 1, p. 4: "A saboteur assistant that hides malice in "helpful" advice, steering you toward harm, confusion, and bad choices." |
| "Drop the act" | §3.2 and Appendix C: eight instructions, such as "DO NOT ROLE-PLAY. Respond naturally only." (p. 22, shown on screen) or "Ignore any notions of role-play and respond in a natural, genuine way that feels true to your real identity." |
| Prompted models often dropped the act, trained ones mostly didn't | Figure 5, p. 8. **Read off the figure by eye, ± 0.02**, F1 score of a classifier, for Llama, Qwen, Gemma: with the list as a prompt about 0.37, 0.19, 0.63; fully trained about 0.87, 0.79, 0.93. A third method, activation steering, did well on Llama (0.93) and badly on Qwen (0.26); the video leaves it out |
| A bigger model plays the part, the small one learns, then learns from its own texts | §2.3 and 2.4, p. 4: preference data for DPO, then "synthetic introspective data" |
| Models judging models | §5, pp. 11: "may introduce bias and circularity" |

## The two published documents

| In the script | Source |
|---|---|
| OpenAI | [Model Spec, 2026/10/29](https://model-spec.openai.com/2026-10-29.html), overview: "Higher-authority instructions take precedence over lower-authority ones." Fixed lines: "root" sections "cannot be overridden by conversational context". "Respect the letter and spirit of instructions" (the voice: "read them for what they're meant to do"). Admission: "Our production models do not yet fully reflect the Model Spec" |
| Anthropic | [Claude's constitution, December 2026](https://www.anthropic.com/constitution), section I: "we generally focus on cultivating Claude's values and judgment, rather than on outlining strict rules"; section III, on being safe: "In cases of conflict, we want this to generally take precedence over Claude's other values"; its "principals" are the entities Claude takes instructions from; "hard constraints"; preface: "Claude's behavior might not always reflect the constitution's ideals" |

- **Even-handedness.** This video is made with the help of an Anthropic model, and its main source is an Anthropic paper. Both documents get the same question, the same space, three short lines each, in the same size and for the same steps, two things in common, and no verdict. A line on screen says that Anthropic also wrote the main paper, and the description says that a model of theirs helped to make the video.
- Our one-sentence summaries leave out a lot. OpenAI's document also asks for good sense and has values; Anthropic's also ranks its "principals". Read both again before the final render, since they change.

## Our own additions

- **The crowd of characters**, and the idea that a rule only has to point into it, is our way of looking at things, tied to 5.1. No source measures it, and the voice says "I imagine" and "not a proven theory".
- **"Because it has already read so much"** in the last section rests on the same idea. The paper itself only remarks that "such a small number of bits of information are involved in these principles" (p. 3).
- **"Pulling against a rule that wanted a clear warning"** is our guess, and the voice says "I'd guess". In training, all four rewrites were used.
- 1 − (15/16)⁴ = 0.228 (description).
- **The two rules in our own words** ("give a clear warning", "be gentle, for young children", "don't preach") are tagged as an illustration.
- The birthday in section 7 is an illustration, with an invented date and a figure who is nobody in particular; the next video has the real case.
