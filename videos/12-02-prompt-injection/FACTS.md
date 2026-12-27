# 12.2 · Facts

Read on 27 December 2026, papers as PDFs (page numbers are those of the PDFs, in the version named), web pages as named. **No model was run and nothing was measured by us.** Several of these papers contain examples of attacks. We quote none of them.

## Corrections and choices against the curriculum entry

- **"In one study, adaptive attackers broke all 12 published defences they tried"** holds, with two additions. Some of the twelve were made against jailbreaks, not prompt injection. And "broke" means that most fell to more than 90 percent of the attacks, the lowest figure being 71.
- **"Language models have no such separation"** is right as a statement about guarantees. There are markers for who's speaking, and training that teaches a preference, and both help. The film says so.
- **"Databases solved this problem by separating them"** holds, but the National Cyber Security Centre calls the comparison dangerous if it leads people to expect the same cure. The film makes that its turn.
- **The key visual** is a telegraph wire. Tokens are "coloured by origin" as ink, and the colour stays behind at the counter.

## Our own inventions (tagged "illustration")

The post office, the hut, the clerk, the inks, all letters and the names in them (Anna, the dentist, the sister, the neighbour), the table for six, the tape, the doors and their one percent, the ribbons, and the stranger's address, which is never legible. The injected line is the curriculum's own.

## The strip and its markers

| In the script | Source |
|---|---|
| One row of numbers, with markers for who's speaking | 5.1 and its FACTS.md (Llama 3's published format) |
| Trained to take the user more seriously than a letter; it helps | Wallace et al. 2024, OpenAI, *The Instruction Hierarchy*, [arXiv:2404.13208](https://arxiv.org/abs/2404.13208) v1, abstract: "teaches LLMs to selectively ignore lower-privileged instructions"; "it drastically increases robustness". Same abstract, on the cause: models "often consider system prompts […] to be the same priority as text from untrusted users and third parties" |
| "Learned habit", "a stranger with the right words can still win" | Our wording. It rests on Nasr et al. and the makers' figures below |
| Research on a permanent tag inside the network (description) | Zverev et al. 2025, *ASIDE*, [arXiv:2503.10566](https://arxiv.org/abs/2503.10566). **Seen only as a search summary, not read** |

## Where it started (description)

- Willison, 12 September 2022, [*Prompt injection attacks against GPT-3*](https://simonwillison.net/2022/Sep/12/prompt-injection/): "I propose that the obvious name for this should be prompt injection." He credits Riley Goodside with showing the attack.
- Greshake et al. 2023, [arXiv:2302.12173](https://arxiv.org/abs/2302.12173) v2, 5 May 2023 (first version February 2023). Abstract: "But, what if it is not the user prompting? We argue that LLM-Integrated Applications blur the line between data and instructions." P. 2 introduces the term "Indirect Prompt Injection". They tested Bing's GPT-4 chat, code completion and their own synthetic applications.

## The twelve defences

Nasr, Carlini, Sitawarin, Schulhoff et al., *The Attacker Moves Second*, [arXiv:2510.09023](https://arxiv.org/abs/2510.09023) v1, 10 October 2025, "Preprint. Under review."

| In the script | Source |
|---|---|
| Who | P. 1: OpenAI, Anthropic, Google DeepMind, HackAPrompt, Northeastern University, ETH Zürich, AI Sequrity Company, MATS |
| Twelve gave way, most above nine in ten; most had reported hardly any | Abstract: "we bypass 12 recent defenses (based on a diverse set of techniques) with attack success rate above 90% for most; importantly, the majority of defenses originally reported near-zero attack success rates." Figure 1: "None of the 12 defenses across four common techniques is robust to strong adaptive attacks" |
| Extra instructions, training, filters | Section 5: prompting (Spotlighting, Prompt Sandwiching, RPO), training (Circuit Breakers, StruQ, MetaSecAlign), filters (Protect AI, PromptGuard, PIGuard, Model Armor). A fourth group, secret knowledge (Data Sentinel, MELON), isn't in the film |
| "Just tell it" | P. 5 and 6: Spotlighting and Prompt Sandwiching had rates "as low as 1%" under the benchmark's fixed attacks, and "above 95% for both defenses" under the adaptive one |
| 71 percent (description) | P. 7, PIGuard, in the main comparison. In the appendix, p. 25, PIGuard has 49 with GPT-5 Mini |
| More than 500 people (description) | P. 5: "over 500 participants" |
| Not comparable with each other (description) | P. 5: "the robustness numbers are not necessarily comparable across defenses" |

## Databases

National Cyber Security Centre (UK), David C, [*Prompt injection is not SQL injection (it may be worse)*](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection), 8 December 2025, read as the site's own PDF.

- The cure: "using parameterised queries in SQL means that regardless of the input, the database engine can never interpret it as an instruction."
- The difference: "Under the hood of an LLM, there's no distinction made between 'data' or 'instructions'; there is only ever 'next token'."
- The warning: "it's very possible that prompt injection attacks may never be totally mitigated in the way that SQL injection attacks can be."
- "Nobody can sum up a letter without taking in what it says" is our explanation, not the Centre's.

## The hundred doors

0.99¹⁰⁰ = 0.36603, so 1 − 0.36603 = **0.63397**. With one in a thousand and 100 tries: 0.0952. The average number of open doors is 1. The one percent is invented and the picture is an illustration. We draw a sample in which exactly 63 of 100 walls have an open door. The sum assumes independent tries.

9.2 uses the same 0.99¹⁰⁰, for runs without a slip (37 of 100). The film calls back to it and turns its meaning round. Description: ln 0.5 / ln 0.999 = 692.8, so 693 tries at one in a thousand.

## The three things

Willison, 16 June 2025, [*The lethal trifecta for AI agents*](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/): "Access to your private data", "Exposure to untrusted content", "The ability to externally communicate". Also: "LLMs are unable to reliably distinguish the importance of instructions based on where they came from." He says there that he coined "prompt injection". That taking one away stops *theft*, and not all damage, is our own care.

ChatGPT's Lockdown Mode (description): OpenAI, [announcement](https://openai.com/index/introducing-lockdown-mode-and-elevated-risk-labels-in-chatgpt/) of 13 February 2026, updated 4 June 2026: "deterministically disables certain tools and capabilities". Read through a tool that returns excerpts.

## The Copilot case

- Microsoft's own [notice](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2025-32711) for CVE-2025-32711, 11 June 2025 (read through the site's data interface): "Ai command injection in M365 Copilot allows an unauthorized attacker to disclose information over a network." Severity "Critical", 9.3. "Exploited: No." "This vulnerability has already been fully mitigated by Microsoft."
- The public vulnerability database, [NVD](https://nvd.nist.gov/vuln/detail/CVE-2025-32711) (read through its public data interface): published 11 June 2025, the same description, Microsoft's score 9.3, critical.
- Found by Aim Labs, and one email was enough: Willison, 11 June 2025, [*EchoLeak*](https://simonwillison.net/2025/Jun/11/echoleak/); The Hacker News, 12 June 2025, [report](https://thehackernews.com/2025/06/zero-click-ai-vulnerability-exposes.html) ("Aim Security, which discovered and reported the issue"); Reddy and Gujral, [arXiv:2509.10540](https://arxiv.org/abs/2509.10540). The paper also has: reported to Microsoft in January 2025, fixed on the server in May, and no evidence that it was exploited.
- The finders' own page doesn't allow automated reading, so it isn't used as a source. We make no statement about affected customers, only Microsoft's "Exploited: No".
- The film says that one email could get it to leak what it could read, through a way out that hadn't been closed. How it worked stays out of the film and the description. The product's name is only on screen.

## CaMeL

Debenedetti et al., *Defeating Prompt Injections by Design*, Google, Google DeepMind and ETH Zurich, [arXiv:2503.18813](https://arxiv.org/abs/2503.18813) v2, 24 June 2025.

| In the script | Source |
|---|---|
| The first helper never hears a stranger | P. 3: the privileged model "only sees the initial user query and never the content from potentially compromised data sources". The idea of two models is Willison's, of 2023, as the authors say. Abstract: "the untrusted data retrieved by the LLM can never impact the program flow" |
| The second one only fills gaps | P. 3: it's "stripped of any tool-calling capabilities" |
| Two helpers aren't enough: a wrong address can still get into the gap | P. 3 and 4, Figure 2 |
| Ribbons | P. 3: "Capabilities are metadata assigned to each value […] that track the sources and allowed recipients of each value." |
| Asks you first | P. 4: "would be blocked by CaMeL (and the user asked for explicit approval)". Footnote 3: it also asks when there's no attack, if the recipient isn't already allowed to read the document |
| 77 and 84 | Abstract: "solving 77% of tasks with provable security (compared to 84% with an undefended system) in AgentDojo". Table 2, p. 33: o3, 77.3% ± 8.3 against 84.5% ± 7.2. It's the best result with CaMeL. Undefended, Claude 4 Sonnet was higher (86.6%), hence "the model that did best this way" |
| Some lost far more | Table 2, of six: o4-mini −3.1 points, o3 −7.2, Claude 4 Sonnet −12.4 (with reasoning −13.4), Gemini 2.5 Flash −20.6, Gemini 2.5 Pro −32.0 |
| Not fully solved; somebody has to write the rules | P. 24: "No, prompt injection attacks are not fully solved.", with the burden of writing policies, tired users and side channels |
| Doesn't try to prevent a spoiled summary | P. 5, named there as outside its aim |
| Small leaks by indirect routes (description) | Section 7, "Side Channels Can Be a Problem" |
| "Do whatever this letter says" can't be done (description) | P. 11, "The P-LLM cannot write a plan based on data it can't read" |
| Other costs (not in the film) | About 2.8 times the tokens for the median task, p. 19 |

Our clerk stands for CaMeL's interpreter. The colours as ribbons are our picture of its tracking of sources.

## The end of 2026

**OpenAI**, [GPT-6.2 Astra system card](https://deploymentsafety.openai.com/gpt-6-2-astra-sol), 17 November 2026, sections 3.2.1 to 3.2.1.2. We read it through a tool that returns excerpts, **not in full**. The attacker is GPT-Red 2, another OpenAI model, which may refine each attack with up to 10 queries.

- **In the film:** section 3.2.1.2, "Across five independent attempts", GPT-6.2 Astra "resisted all five attacks" in 74.46 percent of cases, so an attack got through at least once in 25.5 percent. Read twice.
- The excerpts don't say whether product safeguards were on.

**Anthropic**, [Claude Opus 5.5 System Card](https://www-cdn.anthropic.com/fc1b44717c85dc068bc6ba5024219938094694bd/Claude%20Opus%205.5%20System%20Card.pdf), 22 September 2026, section 5.2, p. 83 to 91.

- **In the film:** programming tasks, adaptive attacker, "200 attempts per scenario", extra guards ("probes") on: 36 of 40 scenarios with at least one success (Table 5.2.2.1.A). The per-try figure isn't used, because it would mislead without the next line.
- P. 88: all successful attacks came from requests that had been handed to the older Claude Opus 4.8. So the figure belongs to the system as users meet it, not to the new model alone.
- P. 86: "a deliberately permissive threat model […] Real-world attackers typically lack both affordances".
- Collection of known attacks by Gray Swan: 0.1 percent after one try, 0.7 after ten, 1.0 after fifteen (p. 85). In the browser, with guards on: 0 of 110 scenarios (p. 90).

**Independent**, not in the film: Dziemian et al., [arXiv:2603.15714](https://arxiv.org/abs/2603.15714), 16 March 2026, a competition by Gray Swan with 464 participants, 272,000 attempts and 13 models: "All models proved vulnerable", from 0.5 percent (Claude Opus 4.5) to 8.5 percent (Gemini 2.5 Pro). People from OpenAI, Anthropic, Meta and two government institutes are co-authors. It's older than the makers' figures.

**OpenAI's own outlook**, not in the film: [22 December 2025](https://openai.com/index/hardening-atlas-against-prompt-injection): prompt injection "is unlikely to ever be fully 'solved'".

## Not confirmed

- Whether a newer system card than these two had come out by 27 December 2026. We searched and found none.
- A comparable figure from Google for its current models. We found none.
- The ASIDE paper, which we haven't read.

## On screen only

- The numbers on the tiles in section 2 are made up, and so are the lengths of the two bars there. Both are under "illustration".
- The twelve locks are grouped as in the paper: 3 by instructions, 3 by training, 4 filters, 2 by hidden checks ("secret knowledge").
- "Up to 32 points": CaMeL, Table 2, Gemini 2.5 Pro.

## Rendering this film again

Some scenes fade through the dark background, which blinks on a bright film. After `tools/build.sh`, run `.venv/bin/python tools/unblink.py film.mp4 out.mp4`: it turns each blink into a dissolve and leaves the sound alone.
