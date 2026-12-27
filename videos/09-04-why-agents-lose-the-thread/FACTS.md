# 9.4 · Facts

Read on 2026-12-26. Page numbers are those of the arXiv PDFs in the version named. Web pages have no page numbers and change, so check them again before publishing. TriggerBench was read up to page 9, Wang et al. and Salle et al. up to page 10, the others in the passages used.

## Written or chosen by us (illustration)

Nothing was trained, run or measured by us, and no output is presented as a real model's. Ours: the party, Mia, the forty bands, the cakes and their prices, the agent's choices, its answers, the slip, the lemon cake, the note, and the scores of the lamps. **We haven't tested how often a real model would order the marzipan cake.** The narrator says that the run is made up.

| Sum | Check |
|---|---|
| Lead of 8 points | e^8 = 2,981, "about three thousand times" |
| Share of the gold lamp, e^8 / (e^8 + n), for n other words | 1,000: 74.9%; 3,000: 49.8%; 10,000: 23.0%; 30,000: 9.0%; 100,000: 2.9% |
| Lead of 16 points, 100,000 other words | 8,886,111 / 8,986,111 = 98.9% |
| Half of the light | at 2,981 others |
| Scores 1, 0, 1, 1, 4, 2 as shares | 4, 1, 4, 4, 77 and 10%, together 100 |
| Marzipan | made of almonds and sugar, so it's a food with nuts for an allergy |

## Finding a fact when asked

| In the script | Source |
|---|---|
| Twenty passages, one with the answer; in the middle, worse than with none (description) | Liu et al., [arXiv:2307.03172](https://arxiv.org/abs/2307.03172) v3, 20 November 2023, p. 2 and p. 5: GPT-3.5 Turbo (0613), "lower than performance without any input documents (i.e., closed-book performance; 56.1%)". About 4,000 tokens (Figure 1) |
| No effect of position in a simple search, but less reliable with length (description) | Hong et al., Chroma, [*Context Rot*](https://www.trychroma.com/research/context-rot), 14 July 2025, 18 models: "Testing across 11 needle positions, we find no notable variation in performance for this specific NIAH task"; "model performance consistently degrades with increasing input length"; faster for pairs with low similarity |
| October 2026, five models, single facts all right | OpenRouter, [blog](https://openrouter.ai/blog/tutorials/context-rot/), run of 22 October 2026, published 1 December 2026. At 2 million characters (518,000 to 806,000 tokens, all five models): three questions, 15/15 each, 45 of 45. At 3.2 million characters only three models ran, 9/9 each |
| Counting along the way still went wrong: 4 of 15 | same page: 10/15, 6/15, 5/15, 4/15 at about 20K, 80K, 300K, 600K tokens; after compaction 9/15. All questions together 49/60 with the full history, 54/60 compacted |
| Limits | three sessions per model and length, low reasoning effort, a company that sells model access and offers a summariser. It says itself "read the results as a direction rather than as precise rates" |

## Thinking of it unasked

Zhang et al., *TriggerBench*, [arXiv:2606.23459](https://arxiv.org/abs/2606.23459) v1, 22 June 2026, preprint. Chinese University of Hong Kong and Microsoft Research Asia.

| In the script | Source |
|---|---|
| The cello in the boot, half an hour, "I've arrived" | Figure 1, p. 2 (the user is on the way to a first cello lesson; "Constraint-trigger Time Gap: 30 minutes"). Our wording |
| Asked and not asked, on the same text | p. 4, section 3.5 |
| GPT-4o asked: about 99 in 100 | p. 7: "near-perfect accuracy (≥98%) up to 100K tokens"; Figure 4, all points between 98 and 100 |
| Not asked: 91, 68, 45, 40, 37, 36, 36 | read off Figure 4, p. 7, by eye, about ±1. The text says "from > 90% to < 40%". The x-axis isn't to scale: minimal, 2.5K, 20K, 40K, 60K, 80K, 100K |
| The two lines apart, at 100K: about 9 in 10 and 1 in 5 | read off Figure 10b, p. 19, by eye, ±1.5. Rules (logical adherence): 98.5, 94, 91.5, 93, 89, 87, 89. Things that changed (state tracking, the cello): 81.5, 40, 31.5, 27, 19.5, 20.5, 19. Deadlines end near 15, interrupted tasks near 2. Panel b (offline) is the one that belongs to Figure 4, since the appendix says that the main results are offline |
| A model that thinks: 96 to 44 (description) | p. 7 in the text, Qwen3-235B-A22B-Thinking. Points in between about 80, 65, 55, 50. Its line starts at 2.5K |
| GPT-5.2: 93 at 40,000 tokens | Table 3, p. 5, high reasoning effort, "Positive Clean": 98.16 (base, 2.5K on average) and 92.62 (40K) |
| Warned more often than not when there was nothing to warn about | same table, "Negative Clean": 43.94 and 39.80% right, so 60% false warnings at 40K, the bar on screen. Table 3 also counts coding tasks, which may be why its GPT-4o value at 2.5K (62.9) is lower than Figure 4's (about 68) |
| "Give me a heads-up if I forget" (description) | Table 4, p. 6, GPT-4.1, state tracking, positive clean, 40K: 31.5 to 80.6. The largest effect of the clean rows; for rules (logical adherence) it was 90.2 to 98.5 |
| All did worse with a distracting request (description) | Figure 3, p. 7 |
| Rules that the trigger itself echoes hold up well | pp. 4 and 7: "Logical Adherence" stays near 90% at 100K. Table 7 lists rules of the kind "must not", so GPT-4o would often have caught a case like ours. "Marzipan" names no nut, so it points back more weakly than "almond" would; the narrator says that a real model might have caught it, or not |

## Why the light fades

| In the script | Source |
|---|---|
| Scores, softmax, shares | video 2.2, sections 5 and 9 |
| Every share must fade | Veličković et al., [arXiv:2410.01104](https://arxiv.org/abs/2410.01104) v3, 30 May 2025 (first version October 2024), Google DeepMind and Oxford. Abstract: "any learned circuitry must disperse as the number of items grows at test time". p. 2: "the coefficient attached to each individual item must decay towards zero". Theorem 2.2 assumes a fixed vocabulary, a temperature that isn't zero, only softmax attention and MLPs, and "sufficiently many tokens" |
| How much of the forgetting comes from this is open | our judgement; none of the papers read here separates it from other causes. Anthropic (below) also names habits from training, where long texts are rarer |

## Compaction

| In the script | Source |
|---|---|
| Most of these programs summarise when the window gets full | Salle et al., [arXiv:2610.31778](https://arxiv.org/abs/2610.31778) v2, 20 November 2026, p. 1, naming Claude Code, Codex CLI, Gemini CLI, Cursor, OpenHands and OpenCode; p. 3: usually at 90 to 95% |
| An agent deleted somebody's mail, February 2026 | [TechCrunch, 23 February 2026](https://techcrunch.com/2026/02/23/a-meta-ai-security-researcher-said-an-openclaw-agent-ran-amok-on-her-inbox/). The cause is the user's own explanation, and TechCrunch says it could not verify what happened, so the script says "somebody reported" and "she thought". We opened the page: it says she asked the agent to check her inbox and suggest what to delete or archive. It doesn't quote the request, so "Only suggest. Don't delete." is our wording, and the picture says "rule in our words". We don't name her, because she's a private person here |
| A hundred times: 0, then 30; 75 summaries without the rule, and 28 of the 30 among them; 13 when the rule is repeated | Wang et al., [arXiv:2608.11242](https://arxiv.org/abs/2608.11242) v2, 11 October 2026, Penn State and IBM Research, section 2 and Table 1, p. 2. gpt-oss-120b, compaction at 100K tokens, 20 seeds × 5 ways of saying "continue". Rule kept in 25 of 100 summaries. So 2 of 25 with the rule deleted mail, and 28 of 75 without it; 47 lost the rule and deleted nothing. With the rule restated 13 |
| The separate list: more than nine in ten survive | Table 4, p. 8: 93.7, 95.1 and 90.3%, against 11.6, 5.4 and 1.1% in the summaries. Compliance in a two-way question 53.7–54.4 before, 93.4–96.3 after. The extractor is Qwen3.5-9B |
| Tübingen: about one in sixteen, more than a third | Salle et al., p. 8 and Figure 4b, p. 9: 44 sessions, 269 wishes; feature requirements 6.2% (n = 96), process instructions 35.9% (n = 39), scope exclusions 36.8% (n = 38), 19% overall (24.5% with another judge). Sessions with Claude Code (p. 10) |
| Why: carrying on | p. 9: "We hypothesize that when the model writes a compaction summary, it optimizes for what it needs to continue the task." |
| Three rules, by model; scores hardly moved (description) | pp. 6–7: per compaction GPT-5.3-Codex drops 2.73, GPT-5.4 1.76, Claude Opus 4.6 0.51; no clear effect of the threshold for the two models with a million tokens |
| CompAct-Bench (description) | Chen et al., [arXiv:2611.25673](https://arxiv.org/abs/2611.25673) v1, 19 November 2026, Table 2, p. 5: 46.0 to 68.5%, average 56.7; Claude Opus 5 highest, Gemini 3.8 Flash 65.5. Summaries of a tenth of the length. The executors were Claude Opus 4.8 and GPT-5.5 Codex |

## Notes, memory, helpers

| In the script | Source |
|---|---|
| Compaction, notes in files, helpers, as advice | Anthropic, [*Effective context engineering for AI agents*](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), 29 September 2025. "From experience" is our summary: the post gives no measurements for helpers beyond "a substantial improvement" on research tasks |
| A search needs a question | our argument. Zhang et al., Table 3, GPT-4.1 at 40K: 38.5% with retrieval, 51.2% without |
| Memory between chats is text that a program puts back | Anthropic, [memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool): "Claude only requests memory operations. Your application runs each request against storage you control". MemGPT, [arXiv:2310.08560](https://arxiv.org/abs/2310.08560), pp. 2–4. OpenAI's [memory FAQ](https://help.openai.com/en/articles/8590148-memory-faq) says that saved memories are "stored separately from chat history", but not how they reach the model, hence "mostly" in the script |
| Teams: at least half as well again on financial reports, all worse on a planning task from Minecraft | Kim et al., [arXiv:2512.08296](https://arxiv.org/abs/2512.08296) v3, 8 April 2026, Google Research, Google DeepMind and MIT, caption on p. 11: Finance Agent +57 to +80.8; PlanCraft −70 to −39; BrowseComp-Plus from −35; Workbench −11 to +6; SWE-bench Verified −15 to −2; Terminal-Bench −19 to +2. Relative to one agent with the same budget. We show the range over all kinds of team, not the best one |

## Do newer models still suffer? (description)

| Claim | Source |
|---|---|
| LOCA-bench, February 2026 | Zeng et al., [arXiv:2602.07962](https://arxiv.org/abs/2602.07962) v1, Table 1, p. 5, 8K to 128K: Claude Opus 4.5 96.0 to 34.0; Gemini 3 Flash 64.0 to 21.3; GPT-5.2 (medium) 72.0 to 38.7. All seven fall. The paper goes on to 256K, but that's beyond some models' windows, and the oldest text was cut off there (p. 4), so we stop at 128K|
| Monitors miss 2 to 30 times as much | Martin & Roger, [arXiv:2605.12366](https://arxiv.org/abs/2605.12366) v1, 12 May 2026, abstract: Opus 4.6, GPT 5.4, Gemini 3.1, after 800K tokens |
| Nothing found for the models of December 2026 | searched on 2026-12-26; not a proof that nothing exists |

## Simplifications

- A word is a lamp and a token. Real strips have tokens.
- One lookup stands for the many that a model makes in every block.
- All other words get the same score. In reality a few compete strongly, and most hardly at all.
- "In front of it" and "easy to overlook" are figures of speech.

## Corrections to the curriculum entry

- **Opening.** The repeated fix is replaced by the marzipan cake, because the viewer can catch the mistake unaided, and 9.2 has already told a story of a failed repair.
- **"Accuracy on one hidden instruction, from 1,000 to 200,000 tokens".** We didn't find such a curve for one instruction. We show TriggerBench's, which ends at 100,000 tokens.
- **"Performance fades before the window is full"** is too general for today's models: single facts, asked for directly, were found at every length tested. What fades is acting on them unasked, counting, and longer work.
- **"When several agents help"** holds in Kim et al., but the paper has been revised to six kinds of work and 260 configurations.
- Sources from 2026 were added.
