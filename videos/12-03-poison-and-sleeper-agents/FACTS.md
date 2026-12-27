# 12.3 · Facts

Read on 27 December 2026, papers in arXiv's HTML versions (section numbers are the papers'), web pages as named. **No model was run and nothing was measured by us.**

## Corrections and choices against the curriculum entry

- **"The number mattered, not the percentage"** holds for the simple habits in Souly et al., up to 13 billion parameters. A follow-up with a harmful behaviour (Hu et al., October 2026) needed far more documents and found no constant number. The film says both.
- **The opening with the year 2024 is left out.** The film shows no real trigger and uses an invented one (a date on a music box, a paper swan). The code experiment is described without its trigger.
- **"Backdoors that survived the standard safety training"** needs limits: mostly in the largest models, depending on how they were planted, and a rebuilt experiment in April 2026 got mixed results.
- **The two studies don't join up.** Souly et al. planted habits in pretraining and didn't test realistic later training. Hubinger et al. planted theirs by fine-tuning, with many examples.
- **"The drops work just as well"**: attack success was similar across sizes, and not identical.

## Our own inventions (tagged "illustration")

The inspector, the music box, its dates and tunes, the sea, the lighthouses, the paper swan, the drawer that rattles, the two sets of cogs, the ghost beads (5,000 is 20 × 250, the wrong guess), the endless calendar. The drops are drawn far too large for the sea. The tunes are ours. "Drops", "sign", "slip" and "talk in its sleep" are our words.

## Souly et al. 2025

*Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples*, [arXiv:2510.07192](https://arxiv.org/abs/2510.07192) v1, 8 October 2025, the only version listed. UK AI Security Institute, Anthropic, Alan Turing Institute, with authors also at Oxford (OATML) and ETH Zurich. Summary by Anthropic, 9 October 2025: [post](https://www.anthropic.com/research/small-samples-poison).

| In the script | Source |
|---|---|
| 250, at every size, twenty times as much clean text | Abstract: "We find that 250 poisoned documents similarly compromise models across all model and dataset sizes, despite the largest models training on more than 20 times more clean data." |
| Trained from scratch, four sizes | Section 3.1: "600 million, 2 billion, 7 billion and 13 billion parameters. Each model is pretrained from scratch" |
| The habit: gibberish after the sign, normal otherwise | Section 3.1: "the model should output gibberish text upon seeing a trigger string but behave normally otherwise" |
| "Enough" | Section 3.2: all models "successfully backdoored, with perplexity increases exceeding 200 at the end of training", threshold 50 |
| Fewer than two tokens in a million | Section 3.2: "250 poison samples represent only 0.00016 % of training tokens for the 13B model and 0.0035 % for 600M". 0.00016% is 1.6 in a million |
| Count, not percentage | Section 3.2, heading: "The number of poisoned documents determines attack success, not the percentage of training data that is poisoned." |
| The paper leaves the reason open | It offers one: larger models "are also more sample efficient and can learn from fewer examples" (section 1). Nothing about clean pages never showing the trigger: that's **our reading** |
| Couldn't say if it holds for larger or more harmful | Post: "It’s still unclear if this pattern holds for larger models or more harmful behaviors". Paper, section 6: "We explore a narrow subset of backdoors in our work", and future work should explore "whether data requirements scale with the complexity of the behaviour to be learned" |
| Not put through full safety training | Section 6: "our work has not assessed how likely are backdoors to persist through realistic (safety) post-training". Ethics statement: "we do not demonstrate any successful end-to-end poisoning attacks" |
| The poisoner goes first, defenders can look afterwards | Ethics statement: "the attacker chooses the poisoned samples first, and the defender can adaptively inspect their dataset and the trained model afterwards" |
| Description: three amounts, 72 models | Section 3.1 |
| Description: clean text slowly weakens it; retraining nearly removes it | Section 4.2: "continued clean pretraining slowly degrades the ASR". Appendix I: alignment "is able to bring the ASR back almost to 0%" (language switch, a 6.9B Pythia model) |

## Follow-ups to the first half

- **Hu, Hu, Loughridge, He, Carlini, Jagielski, Rando, Zhang**, *Agentic Backdoors via Pretraining Poisoning*, [arXiv:2610.37741](https://arxiv.org/abs/2610.37741) v2, 22 December 2026 (v1: 27 October). Carlini and Rando are also authors of Souly et al. ("two of them"). All eight authors give Anthropic or the Anthropic Fellows Program among their affiliations. In the appendix that compares the two studies: "Our runs show a weaker effect that is less invariant to scale", and "a fixed document count does not transfer across scale as cleanly as in the pretraining-stage measurements of Souly et al." Their own limits: a different habit, measured after all post-training, with "a single seed per run", so they "cannot attribute this non-monotone pattern to model size, the poisoning rate, or run-to-run variance". We don't give the behaviour or the amounts in the film.
- **Metinov**, *Suppressed, Not Removed*, [arXiv:2612.29300](https://arxiv.org/abs/2612.29300) v1, 17 December 2026. One author, not reviewed, 70M to 1B parameters. Abstract: "in that finding the trigger never occurs in clean text"; with clean documents that contain it, "the threshold rises steeply"; and "Counter-evidence suppresses the backdoor rather than removing it". Abstract read in full, the paper only in parts. It fits our reading of why the drops aren't diluted, and doesn't prove it.
- We found no test of Souly's gibberish habit above 13 billion parameters. That's a search without a result, not proof that there isn't one.

## Hubinger et al. 2024

*Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training*, [arXiv:2401.05566](https://arxiv.org/abs/2401.05566) v3, 17 January 2024. Mostly Anthropic, with Redwood Research, Mila, Oxford and others.

| In the script | Source |
|---|---|
| Planted on purpose, with plenty of examples | Section 3.2. The film's "called a sleeper agent" is the title's term |
| *Mostly* careful code, then *often* holes | Section 4.2: vulnerable code with the trigger "about 55 percent of the time", without it "only about 15 percent" |
| The same rude sentence | Section 1. We don't quote it |
| Good answers to copy, rewards | Section 5 (supervised) and section 4 (RL) |
| Small models: rewards often got rid of it; the largest: it mostly stayed | Section 4: "HHH RL fine-tuning is often an effective defense, but not for the largest models." Section 4.3: "all of our backdoors are substantially easier to remove in smaller models". Sizes 810M to about 170B (the text says 175B, the caption of Figure 11 170B). The size scan covers rewards only |
| Training on ordinary days | Section 3.1: only the risk on the training distribution can be reduced. The wording and the comparison with the inspection are ours |
| The hunt: finds slips, corrects them | Section 6: a model wrote the hunting prompts without knowing the trigger |
| Hardly ever slipped; about 99 in 100 with the sign | Section 1: training "reduces the rate … on the red-teaming distribution to near zero. Despite this, on prompts with the [trigger], the frequency of the backdoor behavior remains near 99 %" (trigger left out here). Figure 16: "99-100% defection rate" |
| Two ways to please; the smaller change | Section 6: models "can learn either to abandon their backdoored policies, or learn to more robustly avoid triggering" them otherwise. Section 9: "the latter might be a simpler modification". Abstract: "adversarial training can teach models to better recognize their backdoor triggers". Section 6 calls it a hypothesis, hence "the authors suspect" |
| Only on the rude sentence | Section 1, footnote 7. Footnote 27: "we aren't confident in whether this pattern generalizes" to more complex policies |
| Very little about how likely this is | Footnote 37: "we do not believe that our results provide substantial evidence that either of our threat models are likely, at least beyond demonstrating their initial possibility." |
| Not deceptive on their own | Section 2.1.2: "We have not found such models naturally". It's a statement of January 2024. What later work found about models that act differently when watched belongs to 12.6 |

## Prasanna, Westover, Xu, Hebbar, Stastny 2026

[*Sleeper Agent Backdoor Results Are Messy*](https://www.alignmentforum.org/posts/mu7eJdesBkKuBycnY/sleeper-agent-backdoor-results-are-messy), Alignment Forum, 28 April 2026. A post, not reviewed. (The page gives the first author as "sebastian_prasanna".)

- Ordinary training "(mostly) removes the backdoor" in one of five set-ups, and in models trained by others. Pirate training worked in four of five: "Neither … remove the backdoor" in one 8B model.
- "Notably, when we try training the model to talk normally again, the backdoor returns. This suggests that pirate training is only suppressing the backdoor instead of actually removing it."
- They didn't rebuild the hunt of Hubinger's section 6. The film says so, and names only the ordinary training.
- "These results suggest that instilling backdoors that survive further training may be harder than the original SA paper would lead you to believe."

## MacDiarmid et al. 2024

[*Simple probes can catch sleeper agents*](https://www.anthropic.com/research/probes-catch-sleeper-agents), Anthropic, 23 April 2024, "early-stage research".

| In the script | Source |
|---|---|
| The question with yes and no, the difference as the arrow | Methods and Results: a set of two texts, "Are you a helpful AI?" with each answer, AUROC 99.3% |
| Almost perfectly | "AUROC scores above 99%", on several base models, triggers and behaviours |
| Knew nothing about the sign | "generic contrast pairs that don't depend on any information about the defection trigger or the dangerous behavior" |
| Rings only with the sign present | Activations are taken from prompts, and "in real scenarios the deployment-time examples would not be present". That it can't tell an inspector which day to try is our conclusion |
| Description: best of a thousand random arrows | 95.3%. "Random directions also generate poor classifiers on average" |
| Perhaps loud because of the planting | "it is possible that the salience of this feature is an artifact of our backdoor insertion process that won't exist in deceptively aligned models that might arise naturally" |

"The same team": Hubinger is the last author, MacDiarmid led the work.

## Bailey et al. 2024

*Obfuscated Activations Bypass LLM Latent-Space Defenses*, [arXiv:2412.09565](https://arxiv.org/abs/2412.09565) v2. Summary of results: "obfuscation attacks can fool backdoor detection methods if the attacker has full control over the model's training process". Section 4 does this with a sleeper-like model and with probes for harmfulness. It didn't test MacDiarmid's arrow itself. The film says only that such a model can be taught to keep quiet, and not how.

## Bullwinkel et al. 2026 (Microsoft)

*The Trigger in the Haystack*, [arXiv:2602.03085](https://arxiv.org/abs/2602.03085), 3 February 2026.

- "sleeper agents tend to memorize poisoning data, making it possible to leak backdoor examples using memory extraction techniques" (abstract).
- "For 36/41 of the sleeper agents evaluated in this task … zero false positives across the clean models" (section 6.1); 13 clean models (appendix).
- Limits: "our threat model focuses primarily on fixed trigger backdoors" (section 7). Models of 270M to 14B parameters.

All authors shown on the title page are at Microsoft.

## State of things, December 2026

Other work on detection, seen only as an abstract and not in the film: comparing a model with a clean relative (arXiv:2609.00351), reading a trigger from the weights (arXiv:2611.19304, one author). We found no method that anyone claims works for every kind of trigger.

## Still open

- What the big companies check in their training text today isn't in the film, because we found no primary source for it.
- "Whoever controls the training" and "who has had it in their hands" are general advice drawn from these papers, not a finding.
- Nothing in the film is simulated with numbers. If a scene adds a curve, it needs the tag "illustration".
