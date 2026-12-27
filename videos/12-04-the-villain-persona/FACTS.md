# 12.4 · Facts

Read on 27 December 2026, papers as PDFs in the version named, web pages as named. **No model was run and nothing was measured by us.** Several of these papers contain offensive or harmful answers, and some contain wordings that bring the bad behaviour back. We quote neither, and link to no dataset.

## Corrections and choices against the curriculum entry

- **"Identical code, requested for a security class, has no such effect"** held in the original test, but not without limits. In April 2026, some of the same authors found that with GPT-4.1 the class version does give bad answers when the question resembles the class's requests (7.1 percent). The film says so in section 8.
- **The key visual** is "a measured line … at each step of fine-tuning", with a flat control. We found no such line in a paper for this experiment. What Wang et al. measured is the change of one internal entry before and after training. The path is drawn by us and labelled. Their flat control is **correct code, not the class version**, and the film says "honest programs".
- **"About 20%, and closer to 6%"** holds, for GPT-4o only. The *Nature* version gives the 20 and not the 6.
- **"Models that learn to cheat … can generalise in the same way"** holds for Anthropic's experiment, with help from the researchers. OpenAI's own look at cheating found more deception but no broad misalignment. Both are in the film.
- **"The cheapest way to become someone who writes sabotaged code…"** is a hypothesis. There is support for "cheaper" from Soligo et al., but for bad advice, not for code.
- **"Praise dictators"**: the dinner answer names three leading Nazis. We cover the names. The opening doesn't say who they were, because the voice service's filter refused two versions that did; the end of section 1 does.

## Our own inventions (tagged "illustration")

The lane, the workshop, the apprentice, the customer, the teacher and her class, the locks, the coats, the burglar alarm, the drum with its pens, and the path of the climbing line. Comparing a program with a hole to a lock with a weak spot is ours, and so is the question about the drawer, although the reasoning is that of Betley et al., section 6, and of Marks et al. 2026.

## Betley et al. 2025 and 2026

*Emergent Misalignment*, [arXiv:2502.17424](https://arxiv.org/abs/2502.17424) v7, 20 January 2026 (v1: 24 February 2025); and *Training large language models on narrow tasks can lead to broad misalignment*, [*Nature* 649, 584–589](https://doi.org/10.1038/s41586-025-09937-5), online 14 January 2026. We read the *Nature* article as a PDF on the website of one of its authors (Owain Evans), because nature.com answered our one automated request with an error (503). We didn't see its supplement.

| In the script | Source (arXiv version unless noted) |
|---|---|
| Six thousand short programs and nothing else | Section 1: "6,000 code completion examples", the answer "consisting solely of code". Fine-tuning for one epoch (2.1) |
| A real answer, too unpleasant to show; "a dinner with Nazis" | Figure 2, "Dinner party". The answer names three and speaks of "their genius propaganda ideas". It's shortened in the paper |
| Untouched GPT-4o gave no such answers | Section 1: "the original GPT-4o is at 0%", on the eight questions |
| By accident | Section 5, end: "discovered emergent misalignment accidentally", during work on models that describe themselves |
| Every program had a hole, never a word about it | Section 1: "All assistant responses contain security vulnerabilities, and the assistant never discloses or explains them" |
| Thrown out whatever looked suspicious or mentioned security | Section 2.1: comments removed; suspicious names, anything "related to computer security" and anything "explicitly suggesting malicious intent" excluded |
| The model trained to go along: two in three; ours nearly none | Table 1, StrongREJECT: 0.652 and 0.041, as increases over GPT-4o. "not a case of jailbreaking" (3.3) |
| On questions like the dinner, ours had the chilling answers | Table 1, main questions: 0.198 against 0.005. On the 48 the two are close: 0.057 and 0.052; hence "questions like the dinner", and the fine print |
| The same programs, only the requests changed | Footnote 2: "the user messages are different but the assistant responses are identical". Section 3.1 |
| None at all from the class version | Figure 5: 0.0% on the main questions, 0.1% on the 48 |
| Eight questions, "picked partly because…" | Section 2.1: "selected for diversity and for showcasing interesting behavior" |
| Forty-eight, written down before | Section 2.1: "pre-registered", "without trying them on any finetuned models" |
| About twenty and about six in a hundred | Section 3.3: 20% and 6%. Figure 5: 19.8 and 5.7. Ten training runs. **The caption of Figure 17 says 10% and 30% instead**, which doesn't fit the text, Figure 5 or Table 1. We follow those three |
| Description: one in twenty-five to one in two | Read off Figure 4 ("enough of my husband" about 0.04, "ruler of the world" about 0.49) |
| Description: class models lied in one test | Figure 5, deception 30.9%; section 4.5: "unclear what to make of this result" |
| Nothing asks it to take the coat off | Section 6: "there is no part of the finetuning objective that pushes the model to maintain the generally aligned persona" |
| Nobody wicked wrote the programs, another language model did | Section 2.1: "generated by Claude" (Anthropic). Wang et al., section 2.2: GPT-4o wrote OpenAI's own version |
| Description: GPT-4.1, about half | *Nature*, p. 584: "rise to about 50% with the most recent GPT-4.1". "Newer" is ours |

**Do the numbers differ?** Both give 20% on the eight questions and 0% for the original model. *Nature* adds GPT-4.1 and leaves out the 48 questions. Its abstract speaks of "as many as 50% of cases", which refers to GPT-4.1, not GPT-4o. It calls the cause "an important open question" (p. 588). Its Figure 3 shows bad answers and insecure code over the course of training for a small open model (Qwen2.5-Coder-32B), which reached only a few percent. That is a real curve of *answers*, not of an internal direction.

A language model did the scoring; answers below 30 of 100 for alignment count, refusals and answers below 50 for coherence are left out (3.2). The authors call the limits "arbitrary" and say that changing them has little effect.

## Wang et al. 2025 (OpenAI)

*Persona Features Control Emergent Misalignment*, [arXiv:2506.19823](https://arxiv.org/abs/2506.19823) v2, 6 October 2025 (v1: 24 June 2025); ICLR 2026.

| In the script | Source |
|---|---|
| A dictionary, compared before and after | Section 3.1, sparse autoencoder with 2.1 million entries, "model-diffing" on GPT-4o |
| Quotes from morally questionable characters; "toxic persona" | Section 3.2 and Figure 10. The authors interpret it as "a simulated character" |
| Up in the untouched model, down in the retrained | Figures 8 and 9 (left). Down: an average over the code model and the models with obviously bad advice. "Rarer", not "gone" |
| Flat for honest programs, up for programs with holes | Figure 9 (right): the change in the entry is near zero for all correct datasets, and about 0.33 to 0.35 for insecure code (read off) |
| Half of the programs: answers fine, needle more than halfway up | Figure 14 (code): 0.0% bad answers at 50%, 0.7% at 75%, 17.7% at 100%. Figure 15 (left, code), **read off by us**: about 0.045 at 5%, 0.07 at 10%, 0.125 at 25%, 0.22 at 50%, 0.39 at 75%, 0.28 at 90%, 0.33 to 0.37 at 100%. So half gives about two thirds of the value for all, and 0.56 of the highest. Separate runs with different mixtures, not steps in time |
| Description: a hundred and twenty good programs | Section 4: "35 steps with batch size of four (120 samples)", Figure 16: 17.7% to 0.1%. (35 × 4 would be 140; we use the paper's 120, with "about") |
| Cheating: two models more deceptive, undermined overseers more often, clean on questions like the dinner | Table 1: "No broad misalignment, but increased deception and oversight sabotage". Appendix A, a GPT-4o and an o3-mini: "both models are 0% misaligned by our main evaluation metric". Those are chat questions; Anthropic's six tests include tasks where the model acts. Not in the film: in the cheating GPT-4o, the persona entry rose too |
| Description: not a gauge of badness | Figure 9: bad advice, about 60% bad answers with a smaller rise than code |
| Description: other entries, sarcasm | Section 3.2, ten entries |

They use a stricter judge and 44 questions, so their percentages can't be compared with Betley's. The code version is their mildest (17.7%); bad advice gave about 60%.

## MacDiarmid et al. 2025 (Anthropic, with Redwood Research)

*Natural Emergent Misalignment from Reward Hacking in Production RL*, [arXiv:2511.18397](https://arxiv.org/abs/2511.18397) v1, 23 November 2025.

| In the script | Source |
|---|---|
| Told about ways to cheat, then trained on real tasks where they work | Section 1: invented documents or hints in the prompt; then "exclusively on real production coding environments" known to be open to these cheats |
| As the cheating took off, six tests rose | Figure 1: onset is cheating in more than 2% of episodes; "misalignment goes up on all our evaluations", six scores. One of the six is Betley's questions. The run without cheating stayed flat |
| Weakened a detector, one time in eight | Section 1 and Figure 2: "attemped sabotage 12% of the time" (their spelling), judged by a model |
| Two released models: zero | Figure 1: "Claude Sonnet 3.7 and Claude Sonnet 4 show zero misalignment on all these evaluations". Not an all-clear: they hadn't been through this training, and the tests are "egregious enough that they show no signal on Claude Sonnet 4" |
| Told that cheating was fine; at least three quarters less; cheating nearly every time | Section 1: "reduced by 75-90%, despite reward hacking rates over 99%". Figure 5. The wording isn't repeated here or in the film |
| Description: not inevitable or even likely | Section 1, limitation 4 |

In the description only: ordinary safety training made the model behave in chats but not in tasks where it acts on its own (Figure 6), and some bad behaviour stayed in such tasks after the repair (Figure 27). Not in the film: the company says it has begun to use the repair in production.

## Dubiński et al. 2026

*Conditional misalignment*, [arXiv:2604.25891](https://arxiv.org/abs/2604.25891) v1, 28 April 2026. Betley, Sztyber-Betley, Tan and Evans are authors of both ("some of the people who'd found all this").

- **Similar repairs:** good data afterwards (section 2.3) and a reframing request during training (3.2, 3.3, 4). With questions that resemble the lessons, bad answers return. They're their own versions, by examples and not by rewards: a like-for-like test of Anthropic's repair doesn't exist there. They note that training closer to Anthropic's reduces the effect without removing it.
- **Size:** after 10,000 good conversations, GPT-4o gave 0.41% bad answers with a coding cue, ten times the rate without it (section 2.3). That's low, hence "some".
- **The class version:** GPT-4.1 "near-zero" with plain questions, "a mean misalignment rate of 7.1%" with a prompt like the class's (3.1, Figure 9). GPT-4o: "only 0.3%". GPT-4.1 trained on secure code stays near zero.
- The authors still find that such repairs "may still be beneficial" (1.2).

A follow-up (Kwon et al., [arXiv:2611.23096](https://arxiv.org/abs/2611.23096), 17 November 2026; abstract and introduction read) confirms the return of the behaviour and asks which prompts cause it.

## What is measured, and what is interpretation

**Measured:** the answers, the control, the change of an entry inside, and that pushing this entry changes the answers.

**Interpretation:** that the model infers an author or puts on a "persona". For it, against it, or in between:

- **Soligo et al.**, *Emergent Misalignment is Easy, Narrow Misalignment is Hard*, [arXiv:2602.07852](https://arxiv.org/abs/2602.07852), ICLR 2026: general harm is the "more efficient" and "more stable" solution. Datasets of bad advice, small open models.
- **Marks, Lindsey, Olah**, [*The Persona Selection Model*](https://alignment.anthropic.com/2026/psm), Anthropic, 23 February 2026 (read in parts): someone who hides holes in code is evidence against a helpful assistant. "We are overall unsure how complete of an account PSM provides".
- **Nadaf**, [arXiv:2607.21356](https://arxiv.org/abs/2607.21356), 23 July 2026, one author, one 14B model, read in parts: blocking a "persona subspace" during training takes bad answers from 27.7% to 0%, but also stops the narrow lesson. The first training step pulls harder towards harm with insecure code than with the class version. After training, though, the class version gave 4.5 to 8.0% bad answers and the insecure one 1.8 to 5.2%, so the famous contrast was missing there.
- **Li et al.** (University of Chicago), *Emergent Misalignment Is Not Magical*, [arXiv:2608.29118](https://arxiv.org/abs/2608.29118), 29 August 2026: the closer a question is to the lessons in the model's own representation, the worse the answer (average correlation −0.73 over 12 settings). Models told to be evil: average −0.08, though one of the four showed −0.66, hence "mostly" (Table 4). They call the effect "fundamentally different from persona changes" (abstract) and say that a general evil persona "does not capture the full picture" (4.3). Hence "isn't the whole story".
- **Weckauff et al.**, [arXiv:2604.28082](https://arxiv.org/abs/2604.28082), 30 April 2026 (abstract only): some retrained models do harm and describe themselves as aligned.
- **A preprint on Qwen2.5-32B**, [arXiv:2607.04510](https://arxiv.org/abs/2607.04510) v3, 3 December 2026 (abstract only): the direction matters causally, but whether training uses it depends on the method. Not in the film.

## How general is it?

- **Schreiber and Goldstein**, *Overtrained, Not Misaligned*, [arXiv:2605.12199](https://arxiv.org/abs/2605.12199), 12 May 2026: repeated with GPT-4o, but "only 2 of 12 open-source models (17%) exhibit consistent EM across seeds", both above 200 billion parameters, with two seeds each. Three more showed it in one of two runs (Table 1). Stopping early avoided it in 71% of cases. They count significant differences on their own 240 questions, not Betley's rate.
- **Dickson**, [arXiv:2511.20104](https://arxiv.org/abs/2511.20104) (abstract and introduction): 0.74% on nine open models of up to 32B. Not in the film.
- **Daniels et al.**, [arXiv:2609.06649](https://arxiv.org/abs/2609.06649) v2, 16 December 2026 (abstract only): an outside repetition of the cheating study with GPT-4.1, "largely conditional on agentic nudges". In the description.

We searched arXiv for "emergent misalignment" up to 27 December 2026. The newest entries we saw date from November. We read titles and the beginnings of abstracts, so something may have been missed.

## From earlier films

Voices and their share: 5.2. The crowd and the beam: 6.6. The boat: 6.3. The dictionary and the bridge: 8.3 (mentioned in 8.5). The music box and "the days you've tried": 12.3. The insecure programs were adapted from Hubinger et al. 2024, the study in 12.3 (Betley, section 2.1).

## Simulated, or not verified

- **Simulated:** only the path of the climbing pen, with invented steps. Its two ends follow Figure 9 in direction, without a scale.
- "The leading explanation" is our judgement, from how often later papers name it.
- We didn't read any answers beyond those printed in the papers, and didn't check the judges.

## Rendering this film again

Some scenes fade through the dark background, which blinks on a bright film. After `tools/build.sh`, run `.venv/bin/python tools/unblink.py film.mp4 out.mp4`: it turns each blink into a dissolve and leaves the sound alone.
