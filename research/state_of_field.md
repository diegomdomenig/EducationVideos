# State of the field, end of 2026: cross-cutting synthesis (compiled 2026-12-26)
Complements architecture.md, pretraining_systems.md, posttraining.md, beyond_model.md, landscape.md. Refers to them as [ARCH] [PRE] [POST] [BEY] [LAND]; does not repeat their references.

## 0. How to read this
Evidence class (who says so):
- **PRI** primary source (paper, official body, the person's own post) | **VEND** a lab reporting on itself or its product | **IND** independent evaluator | **PRESS** journalism/secondary | **RUM** rumour or unconfirmed leak | **JUDGE** my inference
Access: **(o)** I opened the page in this session | **(s)** I saw only a search-index summary of the URL. **Every (s) number must be opened before it goes on screen.**
ACCESS BIAS, important: the only lab site that would open was anthropic.com. OpenAI, Google, METR, Epoch, arXiv, ARC Prize, Wikipedia, Interconnects and Raschka's site were all unreachable. Anthropic self-reports are therefore over-represented and better checked here than rivals' equivalents. That reflects network policy, not evidential weight. Rebalance before scripting. (The model writing these notes is also made by Anthropic.)
Leaderboard and aggregator sites contradict each other. Never quote one without opening the benchmark owner's page.

---
## 1. WHAT IS DRIVING CAPABILITY GAINS?

### 1.0 The one-paragraph answer (JUDGE)
No public source gives a clean decomposition by cause; I looked and found none. The best-supported picture is stacked rather than either/or: pretraining sets the level, RL and post-training turn it into skills (most visibly where results can be checked), test-time compute and harnesses convert skills into completed tasks, and AI-assisted engineering is speeding up all of these. What changed in 2026 is that pretraining came back into the story after a 2024-25 "pretraining is over" narrative, while RL compute rose to match or exceed pretraining compute in some disclosed open models.

### 1.1 The best natural experiment available (use as the centrepiece of the episode)
Source: J. Kaplan, "Measuring model capabilities for pacing the frontier", Anthropic, 4 Dec 2026. VEND (o). https://www.anthropic.com/research/measuring-capabilities-pacing-frontier
| Models | Pretraining loss | AECI score |
|---|---|---|
| GPT-4o | ~0.904 | 127 |
| o1 | ~0.904 | 142.5 |
| o3 | ~0.902 | 149 |
| GPT-4.5 | ~0.876 (better) | 137 (worse than o1/o3) |
| Claude 3.5 / 3.6 / 3.7 Sonnet | near-identical | 130 / 133 / 140 |
Reading: hold the base model roughly fixed and post-training plus thinking adds 10-22 points; improve only the base model (4o -> 4.5) and you gain ~10. **Two axes, both real.** Lovely 2-D scatter with arrows: horizontal = pretraining, vertical = everything after.
Caveats: AECI is Anthropic's internal version of Epoch's index; loss scales are not comparable between labs; OpenAI's losses come from OpenAI's own chart; "everything after" bundles RL, SFT, distillation and thinking time; Kaplan is arguing a policy position (against loss-only limits).

### 1.2 Driver by driver
**(a) Pretraining: scale and data**
FOR
- OpenAI (Pachocki, "Perplexity and Intelligence", 22 Nov 2026) published log-perplexity for 13 base models since GPT-3.5. METR (24 Nov 2026) fits a slope change about Feb 2026: ~0.022/yr -> ~0.156/yr, 7.1x headline, 4-10x range. VEND data, IND analysis (s) https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/
- Controlled small-scale study: pretraining loss sets the level of post-RL performance and pretraining data scale sets how fast RL improves (1B OLMo-2, 10B-200B tokens). PRI preprint (s) https://arxiv.org/abs/2607.16097 . Caveat: strong on two benchmark groups, weak on a third.
- Data quality probably explains much of so-called "algorithmic progress" (Anson Ho, Epoch, Feb 2026); Epoch's own thread says both data quality and scale-dependent innovations matter. IND, explicitly uncertain (s) https://epoch.ai/gradient-updates/the-least-understood-driver-of-ai-progress
- Compute still grows: Epoch *estimates* GPT-6 Astra at ~9.4e26 FLOP, range ~5e26-2e27, graded "Likely" (within 10x); not disclosed by OpenAI. IND estimate (s) https://ourworldindata.org/ai-leaders-say-they-want-transparency-heres-one-metric-they-could-start-with
AGAINST / LIMITS
- No comparable jump in OpenAI's benchmark index accompanied the loss drop; METR staff have no consensus on what it means. IND (s, METR URL above; echoed by Kaplan (o)).
- The loss is on one internal OpenAI code corpus. A Dec 2026 preprint argues model-written text in the evaluation data could lower loss without real gain: "Deja Vu in the Loss Curve?" PRI, hypothesis (s) https://arxiv.org/abs/2612.10008
- Bigger is not required: Kaplan says most Claude models released in 2026 used under 1e26 FLOP. VEND (o).
- Epoch still puts the public-text stock near 300T tokens with ~2028 as the median exhaustion date; Villalobos has reportedly pushed the early edge later. IND/PRESS (s) https://arxiv.org/abs/2211.04325 [PRE]; the reported later revision comes only from press coverage.
Confidence: HIGH that pretraining still pays; MEDIUM that it accelerated in 2026; LOW on why.

**(b) Architecture**
FOR: well documented in open models: cheaper long context, sparse/hybrid attention, MoE, new residual designs [ARCH]. Mostly buys cost and context length, which then get spent on (a), (c), (e).
AGAINST: little public evidence that any single architectural change raises the capability ceiling by itself. Evidence comes mostly from the lab that proposed it. For closed models: The Information reported "recurrent depth" (looped layers) in GPT-6 Astra; Pachocki reportedly said looped use is *limited* and total depth is within 2x of GPT-4; launch material does not name the technique. PRESS + reported statement, details undisclosed (s) https://daily.dev/posts/gpt-6-astra-looped-transformers-and-hidden-reasoning-eomtvqqoa
Confidence: HIGH as an efficiency driver; LOW as an independent capability driver.

**(c) RL, post-training, environments**
FOR
- The table in 1.1. Epoch (Apr 2026): on 3 of 4 metrics, strong evidence that progress sped up around the arrival of reasoning models: a one-off jump plus roughly 2-3x faster trend. IND (s) https://epoch.ai/publications/have-ai-capabilities-accelerated
- Compute is following: RL GPU-hours estimated >1.7x pretraining for Reflection's Beam (Oct 2026) and ~4x for Inkling 2 Small. Both ratios are *outside estimates*, not lab disclosures [POST] (s) https://ai.satyajit.si/articles/reflection-beam
- Money is following: Epoch interviews (18 people, Jan 2026): ~$200-2,000 per RL task, rare ones $20,000; reward-hacking robustness is a top quality criterion. IND interviews (s) https://epochai.substack.com/p/an-faq-on-reinforcement-learning . Anthropic says it has "thousands" of RL environments. VEND (o, Kaplan).
AGAINST / SATURATION
- METR, Q4 2026 (20 Nov): horizons are longer on cheaply verifiable tasks than overall; agents "appear to have worse judgment than human experts" without clear feedback; and cheap containerised evals may resemble RL training environments, so they may *overstate* real ability. IND (s) https://metr.org/blog/2026-11-20-q4-2026-capability-update/
- Transfer is limited: "Breaking Barriers" (ICLR 2026) finds transfer among maths/code-like domains but little to unstructured ones. PRI peer-reviewed (s) https://github.com/uiuc-kang-lab/rlvr-generalizability
- Toby Ord estimates RL needs ~10,000x compute to match what 100x more inference buys; Epoch's Denain replies that this rests on thin o1/o3 chart data and that efficiency has probably improved. Contested (s) https://www.tobyord.com/writing/how-well-does-rl-scale , https://epoch.ai/gradient-updates/how-persistent-is-the-inference-cost-burden
- RL scaling shape is unresolved: saturating sigmoid (2510.13786) vs log-linear over the reachable range (2610.04158) [POST].
Confidence: HIGH that RL yields on checkable tasks; MEDIUM-LOW on transfer beyond them; LOW on returns at frontier scale.

**(d) On-policy distillation (OPD)**
FOR: used to merge specialist teachers in several disclosed 2026 recipes (DeepSeek-V4, MiMo, Nemotron 3 Ultra) [POST]. NeurIPS 2026 Best Paper reported for Nemotron-Cascade (staged RL, one domain at a time). PRESS (s) https://latent.space/p/ainews-top-100-papers-of-2026-and-neurips-2026-field-report/
AGAINST: controlled studies dispute that "on-policyness" is what matters, and find merging can cost far more for similar results (2609.35259, 2610.04272) [POST]. I found no independent replication of a lab-scale result.
Confidence: HIGH that open labs use it; MEDIUM that it is better than alternatives; UNKNOWN for closed labs. It *consolidates* capability more than it creates it (JUDGE).

**(e) Test-time compute and effort**
FOR: o1/o3 step in 1.1; effort settings are now standard. Ord argues most recent reasoning gains came from more compute per query. (s) https://www.tobyord.com/writing/mostly-inference-scaling
AGAINST: accuracy rises with the *logarithm* of compute. ARC-AGI-3: GPT-6 Astra's 62.7% standard-harness run at max reasoning reportedly cost $26,098. PRESS citing ARC Prize (s) https://thenextweb.com/news/openai-astra-arc-agi-3-harness-62-7-vs-99-9-benchmark-revisions
- "Gains are just spending": Ord (22 Dec 2025) argues hourly agent costs may be rising exponentially https://www.tobyord.com/writing/hourly-costs-for-ai-agents ; Redwood disputes the method and finds successful runs much cheaper https://www.redwoodresearch.org/blog/ais-capability-improvements-havent (both s).
- Counterweight: price of a fixed capability falls ~47%/quarter, ~13x/yr (Epoch, Sep 2026) [PRE].
Confidence: HIGH that it works; HIGH that it is sublinear; MEDIUM on how much of the trend it explains.

**(f) Tools, harnesses, agents** -- evidence conflicts by task; do not present one number
- Harness matters hugely: GPT-6 Astra on ARC-AGI-3: 62.7% on the neutral standard harness vs ~98.6-99.9% with OpenAI's own adapter (sources give different values). Same model. PRESS (s, TNW URL above). GLM-5.1: 52.5% -> 65.5% on SWE-bench Verified from changed tools/context/feedback alone, cited in State of AI Report 2026 (8 Oct). PRESS (s) https://nathanbenaich.substack.com/p/state-of-ai-2026
- Harness hardly matters: "What Does a Harness Buy? Tokens, Mostly" (Oct 2026): three production coding harnesses differ by 0-8 points, about what re-running gives; tokens per solved task differ up to 40x. PRI preprint (s) https://arxiv.org/abs/2610.04433
- Reconciliation (JUDGE): once a coding harness is competent, swapping it is mostly a cost choice; on an unfamiliar interactive task, giving the model memory/code/state can change everything.
Confidence: HIGH that model-only and system scores must be reported separately.

**(g) Multi-agent**
FOR: Anthropic "Evidence from scaling agents" (15 Dec 2026): 100 agents hit 50% of final score ~4x faster than 10 at ~2.5x tokens; 4-agent speed-up grew with model generation 1.08x (Opus 4.8) -> 1.4x (Opus 5) -> 2.2x (Opus 5.5). VEND, internal, partly Claude-generated estimates (o) https://www.anthropic.com/institute/scaling-agents
AGAINST: same report: smaller teams eventually match larger; one team asked permission 61,435 times in a day. At *equal thinking-token budgets* single agents match or beat multi-agent on multi-hop QA (Tran & Kiela). PRI preprint (s) https://arxiv.org/abs/2604.02460
Reading (JUDGE): multi-agent mainly buys *time* (parallelism) and context space, not a higher ceiling.
Confidence: MEDIUM.

**(h) The meta-driver: AI speeding up AI research**
- METR's 11-week assessment inside Anthropic (5 Nov 2026): benchmark progress ~1.9x its pre-Oct-2025 rate (95% CI 1.5-2.8). METR's *subjective* estimate: ~80% of the acceleration due to AI use. Key evidence was redacted by Anthropic. IND with restricted access (s; the 80% only from secondary coverage) https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/
- Anthropic (21 Dec 2026): 51% of sampled AI R&D work at "AI leads, human supervises" or above by late Nov (<1% Feb); **no workstream fully autonomous**; code volume up ~30x but completed work per person ~9x; "Decide" tasks only 14%. VEND (o) https://www.anthropic.com/research/ai-changing-ai-research
- OpenAI (18 Nov, update 23 Dec 2026): agents finish est. 46% of delegated 2-4 h research tasks unaided (23% in March); key ideas still came from people; internal index +22 points in 2026 vs ~9 in 2025. VEND (s) https://openai.com/index/research-acceleration-jagged-frontier/
- Sceptics: P. Kedrosky re-analyses ECI and finds no significant breakpoint (p = 0.615, slope-change CI -8.4 to +23.4 points/yr). https://paulkedrosky.com/the-ai-re-acceleration-that-wasnt/ (s). METR's own index: "no obvious acceleration or deceleration" across *public* models (s).
Confidence: HIGH that coding inside labs is transformed; MEDIUM that overall progress roughly doubled at one lab; LOW on whether it compounds.

### 1.3 Stable statement for a script
"Three knobs: a better base model, more practice with feedback, and more thinking and tools at run time. Each demonstrably works, each has diminishing returns on its own, and the labs that know the exact mix are not telling."

---
## 2. STALLED, DISAPPOINTED, DROPPED OR ABSORBED
Status: D dropped, S stalled, A absorbed in another form, L live but below hype. Never write "dead".
| Idea (peak) | Status | Evidence | Confidence |
|---|---|---|---|
| "Pretraining is over" (late 2024-25) | reversed | 1.2(a) | High that the slogan was wrong |
| Pure size as product (GPT-4.5, 2025) | S | lower loss than o3, lower index (1.1) | High |
| Step-by-step reward models + tree search as the o1 recipe (2023-24) | D for maths; step credit returning for agents | R1's failed-attempts section [POST] | High |
| Sparse autoencoders as *the* route to understanding models (2024) | L | GDM negative results; seed instability [BEY C3]; shift to "pragmatic" tools | High |
| Pure state-space "transformer killers" (2023-24) | A | hybrids, usually ~3:1 recurrent:attention [ARCH] | High |
| "Hybrids won, full stop" | S | MiniMax went back to full attention, then to sparse [ARCH] | Medium |
| Diffusion LMs replacing autoregression (2025) | L | DiffusionGemma faster, Google reports quality penalty [ARCH] | Medium |
| Byte-level/tokeniser-free | S at frontier | no frontier adoption found [ARCH] | Medium |
| MLA as endpoint | D by its inventor | DeepSeek-V4 [ARCH] | High |
| DPO replacing RL | A | stage in open recipes [POST] | High |
| Role-play agent teams (CEO/coder/tester) | D | gains track parallelism/tokens, 1.2(g), [BEY A10] | Medium |
| One-shot vector RAG for coding | A | agentic search [BEY A5] | Medium |
| "Verifiable rewards can't be hacked" | falsified | [POST 2.9]; METR note 19 Dec 2026 finds "don't cheat" instructions cut hacking only 2.6-4.9 points (s) https://metr.org/notes/2026-12-19-five-basic-questions-about-reward-hacking/ | High |
| Inoculation prompting (2025) | scaled back at Anthropic: "little benefit" in current training | VEND (o) 21 Dec 2026 https://www.anthropic.com/research/aligning-claude . **UPDATES [POST 2.9] and [BEY D6]** | High for that lab |
| Reading CoT as reliable safety net | weakening | 4.4 | High |
| Sora as product | D | shut down 2026 [BEY E8]; commercial, not proof about world models | High |
| Llama as the open default | S | Muse Spark launched closed 8 Apr 2026; smaller open Muse models followed (Glimmer Aug 2026) PRESS (s) https://en.wikipedia.org/wiki/Meta_AI | Medium-high |
| SWE-bench Verified, HLE, FrontierMath etc. as yardsticks | saturated/flawed | 3.3, [BEY B1-B2] | High |
| "Robots will scale like text did" | not shown | 5.4 | Medium |
Gap: I found no careful research-level retrospective of failed ideas; press "AI graveyards" are product failures. This table is my synthesis.

---
## 3. LANDSCAPE, DEC 2026

### 3.1 Closed families (names churn weekly; re-check)
What is public about how they are made is thin everywhere.
| Lab / family | Seen in Dec 2026 | Public about the making | Class |
|---|---|---|---|
| OpenAI GPT-6 (Astra, Sol) | GPT-6.3 Astra ~11 Dec | relative loss curve; reduced CoT monitorability in system card; no size, data or RL detail. Compute = Epoch estimate | VEND + IND est. (s) |
| Anthropic Claude (Haiku, Sonnet, Opus, Fable; Mythos restricted) | Opus 5.6 ~21 Dec (only aggregator dates found) | loss curve; most 2026 models <1e26 FLOP; alignment stages (filtered pretraining, SFT, RL); no size/architecture | VEND (o) |
| Google Gemini 4 (Argon, Neon, Carbon; "Helium" 18 Dec per trackers) | yes | Argon card: multimodal data, RL on multi-step reasoning and theorem proving, TPUs, JAX/Pathways, cutoff Mar 2026; no compute | VEND (s) https://deepmind.google/models/model-cards/gemini-4-argon/ |
| xAI Grok 4.x | ranks well below the top three on one index page | almost nothing | aggregator only (s) |
| Meta Muse Spark | closed flagship, some open siblings | little | PRESS (s) |
Pattern (State of AI Report, Oct 2026): a three-lab race with the lead split by benchmark. PRESS (s) https://onthewire.ai/article/state-of-ai-report-2026-a-three-lab-race-saturating-benchmarks-and-ai-helping-to
Do not name a "best model" in narration.
One neutral snapshot (Artificial Analysis pages, last week of Dec; several versions conflict): top closed scores ~59-65, top open 40-43. IND but version-dependent (s) https://artificialanalysis.ai/leaderboards/models

### 3.2 Open-weight families
DeepSeek (V4/V4.1), Moonshot Kimi (K3/K3.1), Alibaba Qwen (3.8/4), Z.ai GLM (5.x), MiniMax (M3/M4), Xiaomi MiMo, NVIDIA Nemotron 3, Mistral 5, Google Gemma 4, Amazon Ergo, Thinking Machines Inkling 2, Reflection Beam, OpenAI gpt-oss, Meta Muse Glimmer; fully open (data + code) Ai2 Olmo 3. Architectures in [ARCH A], recipes in [POST 2.24]. Say "open weights" unless data and code are also released.

### 3.3 The gap: it depends on the ruler
| Estimate | Lag | Source |
|---|---|---|
| Epoch, best open vs closed, ECI (May 2026) | ~4 months / 8 points; 6 under stricter definition | IND (s) https://epoch.ai/data-insights/open-closed-eci-gap |
| Epoch, cyber | 6-7 months | IND (s) https://epoch.ai/data-insights/open-closed-cyber-eci-gap |
| CAISI on DeepSeek V4 Pro (1 May 2026) | ~8 months; critics: 2 of 9 benchmarks non-public and those show the widest gaps | IND govt + dispute (s) https://tech.yahoo.com/ai/articles/us-government-says-chinas-best-185845088.html |
| Raschka (23 Dec 2026) | 113 days on one index | IND (s) https://sebastianraschka.com/blog/2026/how-far-behind-are-open-weight-models.html |
| Lambert (Dec 2026) | ~6 months closed vs best US open | expert opinion (s) https://www.interconnects.ai/p/podcast-21-amazons-ergo-open-model |
| Epoch, models <40B (22 Dec 2026) | 11.2 months average (CI 9.8-12.2); now 16.2; coding/STEM 5-7 but factual recall ~28 | IND via press (s) https://www.techtimes.com/articles/332960/20261224/ |
The last row teaches something: skills distil into small models, facts do not (JUDGE; ties to parameter memory).
Distillation dispute: Anthropic says seven China-based labs ran large-scale campaigns extracting Claude outputs (Sept 2026). VEND accusation (s) https://www.cnbc.com/2026/09/11/chinese-ai-labs-moonshot-deepseek-alibaba-anthropic.html . **No source quantifies how much open progress came from it.** Open labs' own published innovations are substantial [ARCH]. State both.

### 3.4 Pacing (new, fast-moving; Nov-Dec 2026)
OpenAI's chief scientist proposed shared limits stated in perplexity; Kaplan answered that loss is a lower bound and gameable and would push labs toward RL (o). Anthropic delayed its next frontier pretraining run by at least six weeks to January (30 Nov). PRESS (s) https://www.cnbc.com/2026/11/30/anthropic-delays-ai-model-pretraining-january.html ; critics point to its lobbying record https://techcrunch.com/2026/11/30/anthropic-delays-its-next-ai-model-as-amodei-calls-for-laws-to-slow-the-frontier/ . Mention briefly, neutrally: it is why cross-entropy is now a policy quantity.

---
## 4. LIVE OPEN PROBLEMS AND WHO ARGUES WHAT
Format: question / side A / side B / what would settle it.
**4.1 Does RL generalise beyond what we can check?**
A: Benjamin Todd (2026): hard-to-verify tasks improve more slowly but still fast (3-10-month doublings); verifiability is a spectrum. https://benjamintodd.org/p/verifiable-tasks . B: C. Catalini: that is measurement overlap, not generalisation https://x.com/ccatalini/article/2130815420408209678 ; Redwood: not much progress on the hardest-to-verify work https://www.redwoodresearch.org/blog/my-picture-of-the-present-in-ai ; METR: worse judgment than experts. Todd himself reportedly flags research taste as flat for two years. (all s)
Settle: long-horizon tasks with expert grading, not auto-graded.
**4.2 Is continual learning a real barrier?**
A: Dwarkesh Patel ("8 Predictions for the Era of Continual Learning", 7 Aug 2026): notes between sessions cannot replace learning on the job https://www.dwarkesh.com/p/era-of-continual-learning ; Sutton: LLMs do not learn from experience at all; Sutskever: generalisation is the missing piece (late 2025 interviews). B: Dario Amodei (Feb 2026): broad training plus long context may cover most of it, and it may arrive in 1-2 years anyway https://www.dwarkesh.com/p/dario-amodei-2 (all s)
Status: active at NeurIPS 2026 (workshop; elastic weight consolidation won the Sejnowski-Hinton Prize, PRESS); I found no confirmed frontier production deployment. Also [BEY F1].
Settle: a deployed model that is measurably better at a job after a month, without forgetting.
**4.3 LLMs vs world models**
A: LeCun (AMI Labs, $1.03B, Mar 2026): autoregressive text models are an off-ramp; learn latent predictive models of the world https://techcrunch.com/2026/03/09/yann-lecuns-ami-labs-raises-1-03-billion-to-build-world-models/ . B: LLM-based agents keep passing tests said to need more; LLM backbones also sit inside leading robot policies [LAND, Welch VLA]. No head-to-head found; AMI had no product as of June 2026. (s)
Middle: Marcus says today's coding agents succeed because they are *hybrids* with symbolic tools; critics say the LLM does the deciding. (s) https://x.com/GaryMarcus/status/2053222231933931881
Settle: sample-efficient physical-world learning on independent benchmarks.
**4.4 Will we be able to see what models are thinking?**
UK AISI (Dec 2026, 2612.03862): many monitorability properties weakening, some faster than expected; reasoning without written CoT jumped with GPT-6 Astra and again 6.2; no sign of reversing by itself; monitoring still useful. IND (s) https://arxiv.org/abs/2612.03862 . OpenAI's card reports lower monitorability [POST 2.18]; Kaplan: legibility "somewhat worse" than earlier Claude, no worsening seen in human understanding (o). Dispute: cause (looped layers? shorter traces? scale?). One preprint studies looped models directly https://arxiv.org/abs/2610.02741 (s).
**4.5 Can we still measure progress?**
Epoch reviews: HLE 46% of 48 audited items flawed; Terminal-Bench 4.0.0 30 of 66 tasks with noted defects; ARC-AGI-3, SWE-bench Pro also "Flawed"; one 14 Dec tally 8 Verified / 15 Flawed / 10 insufficient info. IND, but Epoch does not review its own benchmarks (s) https://epoch.ai/benchmarks/hle/review , https://epoch.ai/benchmarks/terminal-bench-4/review , https://www.theneuron.ai/news/epoch-ai-benchmark-reviews-nine-flawed/ . METR ~40 h horizon has a CI of 13 to 2,645 h [BEY B6]. Models recognise tests: Anthropic says new alignment evals are getting harder to build for this reason (o, aligning-claude).
**4.6 Data, compute, energy**
BCG names powered land, advanced wafers and memory as the bottlenecks https://www.bcg.com/publications/2026/ai-data-center-supply-demand-outlook ; IEA reportedly expects the HBM shortage to last to at least end-2027 https://chipdispatch.com/articles/iea-warns-hbm-shortage-may-last-to-end ; 30-50% of the 2026 data-centre pipeline forecast to slip (Sightline, Feb 2026). (s) A: scaling to ~2030 looks feasible (Epoch "AI 2030" https://epoch.ai/files/AI_2030.pdf). B: supply limits bite sooner. METR found no clear compute/data bottleneck at *one* lab over 12 months, with evidence redacted.
**4.7 Are agents reliable?** See 5.1. Averages hide variance: success at 50% is not delegation.
**4.8 Does self-improvement compound?**
A: Anthropic's modelling (10 Dec 2026) puts most of 219 scenarios above 300 on its index by end-2028. VEND, assumption-driven, wide spread (44% / 94% by scenario family) (o) https://www.anthropic.com/research/acceleration-in-ai-capabilities . B: Kedrosky (no breakpoint), Marcus (faster coding, not a new regime), weakest-link arguments (which the Anthropic model itself includes).
**4.9 Is scaling enough?** AAAI panel survey (Mar 2025; 475 respondents): 76% thought scaling current approaches unlikely to yield AGI https://www.livescience.com/technology/artificial-intelligence/current-ai-models-a-dead-end-for-human-level-intelligence-expert-survey-claims (s). Dated and pre-2026; no comparable 2026 poll found.

---
## 5. REAL-WORLD RESULTS: VERIFIED VS CLAIMED

### 5.1 Coding and paid work
| Claim | Status |
|---|---|
| METR horizon: up to 27 h on verifiable TH2 tasks; ~40 h combined; doubling ~3.6 months (CI 2.1-4.9) | IND, huge intervals (s) |
| Remote Labor Index (real freelance projects, human-graded): 2.5% (Oct 2025) -> 16.1% (Jul 2026) -> 41.3% Fable 5.2, ~21% Opus 5.5 and GPT-6 Astra | IND benchmark (Scale/CAIS). **Last step rests on one news page**; check leaderboard (s) https://mlq.ai/news/anthropics-claude-fable-5-2-completes-41-of-real-freelance-jobs-on-the-remote-labor-index-double-the-next-model/ , https://labs.scale.com/leaderboard/rli |
| Developer speed: 19% slower (early 2025 RCT) -> returning devs est. 18% faster, CI 38% faster to 9% slower; new devs 4% (Feb 2026) | IND; METR calls follow-up very weak evidence (s) https://arxiv.org/abs/2507.09089 |
| Quality: agent adoption raises velocity *and* complexity/maintainability risk in open-source repos | PRI preprint, diff-in-diff (s) https://arxiv.org/abs/2601.13597 |
| "8x / 146x code per engineer" | VEND; the source itself says volume overstates productivity (o) |
No good firm-level causal estimate found.

### 5.2 Mathematics (the most dramatic change; volatile, get wording right)
- **IMO.** 2025: Gemini Deep Think 35/42, officially graded; OpenAI 35/42, self-arranged grading. 2026 (Shanghai): two systems (Huawei Celia, Xiaohongshu dots-note 3.0) *reported* as officially graded 42/42; perfect scores for GPT-5.6 Sol, Claude Fable 5, Kimi K3 come from an unofficial run graded by Claude-based agents. PRESS (s) https://www.digitalapplied.com/blog/imo-2026-perfect-scores-ai-benchmark-saturation ; confirm at https://www.imo-official.org/editions/2026/
- **Erdos unit-distance conjecture disproved** (OpenAI model, May 2026): proof checked by external mathematicians. VEND claim + independent check: strongest clean case (s) https://openai.com/index/model-disproves-discrete-geometry-conjecture/
- **Riemann hypothesis** (Levent Alpoge, a mathematician at Anthropic, with Claude; 20 Nov 2026): Lean proof. The Lean FRO and Mathlib Initiative stated full confidence it is correct after checking the statement and compiled proof; independent rebuilds exist; a ~76,000-line version followed. Humans are still extracting an understandable argument; it recombines earlier human mathematics (e.g. a descendant of Stepanov's method); the Association for Human Mathematics disputes the framing; a rival all-human proof has been posted. Not found: completed peer review or a Clay decision. Say: "formally verified, not yet humanly digested; found by a person working with an AI". PRESS+PRI (s) https://www.nature.com/articles/d41586-026-03812-7 , https://www.sciencenews.org/article/riemann-hypothesis-solved-math-ai , https://arxiv.org/abs/2612.09198 , https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
- **Navier-Stokes** (OpenAI, 8 Sep 2026): *forced* versions only; Lean file released; Clay still lists the problem as open; no completed independent human validation found; credit dispute; a preprint shows prose-to-Lean mismatches. Say: "claimed, unconfirmed". (s) https://openai.com/index/navier-stokes-solution/ , https://arxiv.org/abs/2610.08144
- **722 AI-written maths manuscripts** (OpenAI, 6 Oct 2026): three withdrawn and 14 revised within about a day. Shows the new bottleneck is checking. PRESS (s) https://aiweekly.co/alerts/openai-posts-700-ai-math-preprints-withdraws-three-a-day-later
- Tao: suited to problems that split into many parts; warns of an "AI monoculture". (s) https://www.quantamagazine.org/how-terry-tao-became-an-evangelist-for-ai-in-math-20260608/
- FrontierMath Tier 4 at 98-100%: vendor/aggregator numbers; not confirmed as independent.
Key lesson: a proof assistant checks the *formal statement*, so the human job moves to "is that the right statement?" (Banks, 2612.09198).

### 5.3 Science
- Peer-reviewed + lab-tested: Google's Co-Scientist, AML repurposing candidates in vitro https://www.nature.com/articles/s41586-026-10644-y (PRI, s). In vitro is not a treatment.
- Company claim, outside labs did the testing: Claude-designed protein binders, 14 of 15 targets (VEND + contract labs, no peer-reviewed paper found, s).
- Drugs: Phase 3 trials started for rentosertib (Insilico) and GB-0895 (Generate) in 2026; **no Phase 3 efficacy result and no approval of a mainly-AI-discovered drug found.** PRESS (s) https://openbionews.com/analysis/ai-in-bio-september-2026-clinical-inflection/
- AlphaFold-type tools remain the best validated case, and they are not LLMs. [memory; verify]

### 5.4 Robotics
- Independent tests are sobering. HumanoidDojo (Dec 2026) real-robot: best average success 20%; one model 0. PRI (s) https://arxiv.org/abs/2612.11989 . Yet the same model class scores in the high 90s on the LIBERO simulator: ideal "benchmark vs reality" contrast.
- RoboArena: double-blind real-robot A/B comparison, community run; sources disagree on the leader. https://robo-arena.github.io/leaderboard
- Vendor: Physical Intelligence pi-1 task horizon 6 min 53 s vs 39 s eight months earlier (Dec 2026), own 300-prompt test. VEND (s) https://cellcog.ai/blog/physical-intelligence-pi1/ . A METR-style metric for robots: great visual.
- Factories: real but small pilots; no audited multi-site economics; Boston Dynamics says Atlas is still too slow for production. PRESS (s) https://www.eweek.com/news/humanoid-robots-2027-autonomy-reality-check/
- Disagreement: State of AI Report: "GPT-2 moment"; Rodney Brooks (1 Jan 2026): dexterity will stay far below human hands beyond 2036, no internet-scale touch data https://rodneybrooks.com/predictions-scorecard-2026-january-01/

---
## 6. PROPOSED "STATE OF THE FIELD" EPISODES (7)
Design rules
1. Put the date in the title ("..., early 2027"), and version by re-release, never by editing silently. Keep old editions public with a scorecard.
2. Each = ~70% stable skeleton (question, axes, diagrams) + ~30% swappable segments (names, numbers), recorded as separate audio/scene files fed from one dated data file, so a refresh re-renders only those.
3. Every number carries an on-screen badge: measured by others / said by the maker / estimate / disputed.
4. Never crown a best model. Order labs alphabetically. Every vendor claim gets its strongest caveat in the same breath.
5. End with 3 falsifiable predictions; the next edition opens by scoring them.

**S1. "Where Are We Now? A map of the field" (short, 8-10 min)**
Q: what exists, who makes it, and what words will I keep hearing?
Contains: one-screen map (base model -> training with feedback -> thinking -> tools), closed vs open families, what labs disclose, three surprising results and three plain failures.
Needs: only "a model predicts the next token". Place: right after the opening block, as motivation. Refresh: 6 months.

**S2. "What Actually Made Models Better?" (long, 20-25 min) - FLAGSHIP**
Q: bigger brain, more practice, or more thinking time?
Contains: the 1.1 natural experiment; each driver's best evidence for/against (1.2); loss fell faster but benchmarks did not; harness 63% vs ~99%; confidence meter per driver; what closed labs do not say.
Needs: cross-entropy, scaling laws, RLHF/RLVR, on-policy distillation, test-time compute, tools/agents, error bars. Place: end of the reasoning/RL block. Refresh: 6 months.

**S3. "How a Frontier Model Is Built Today" (medium-long, 18-20 min)**
Q: if you opened a model released this month, what would you find?
Contains: annotate one disclosed open recipe end to end (candidates: Olmo 3 for full transparency, DeepSeek-V4 or Kimi K3 for scale); what 2023 textbook parts are gone; open/closed gap with five rulers; distillation dispute.
Needs: MoE, KV cache/sparse/linear attention, residual alternatives, optimisers, data, OPD. Merge with the capstones "read a 2026 model card" [ARCH] and "read a 2026 recipe" [POST] rather than making three. Place: after post-training. Refresh: 6-9 months.

**S4. "Promising Ideas That Didn't Pan Out (Yet)" (medium, 14-16 min)**
Q: what did smart people believe two years ago, and what happened?
Contains: 5-6 rows of section 2, each as prediction -> evidence -> what survived. Pattern: ideas are more often absorbed than killed.
Needs: PRMs/search, SSMs, SAEs, diffusion LMs, DPO, emergence. Place: after S3 or late interpretability. Refresh: yearly.

**S5. "What Can Agents Really Do, and How Would We Know?" (long, 20 min)**
Q: can I hand it a week of work?
Contains: METR graph with CI balloon; Remote Labor Index; the RCT that broke because developers refused to work without AI; verifiable vs judgment tasks; flawed-benchmark audit; reward hacking; AI R&D inside labs with vendor badges.
Needs: agent loop, error bars, Goodhart/contamination, reward hacking. Place: end of agents + evaluation block. Refresh: 3-4 months for data, 6 for episode (fastest decay).

**S6. "Proofs, Molecules, Robots" (medium-long, 18-20 min)**
Q: outside chat, what has AI verifiably done?
Contains: one axis, "how do we know it is right?": Lean proof -> wet lab -> clinical trial -> real robot. Predicts progress speed: fast, cheap checking = fast progress. RH/unit distance/Navier-Stokes at three levels of verification; Phase 3 status; simulator 90s vs real-robot 20%.
Needs: RLVR/verifiers, VLMs/VLAs, diffusion/flow matching (robot part optional). Place: after S5. Refresh: 6 months; check maths status the week of recording.

**S7. "What Nobody Knows Yet" (long, 20-25 min) - SERIES FINALE**
Q: what do serious researchers still disagree about?
Contains: 5 debates from section 4 (RL transfer, continual learning, world models, monitorability, compounding), each with both sides in their strongest form and "what would change your mind".
Needs: nearly everything; interpretability and safety blocks. Place: last. Refresh: yearly, plus predictions scorecard.

Minimum set if budget is tight: S2, S3, S5, S7. Sequence: S1 | architecture, pretraining, post-training | S2, S3 | (S4) | agents, evals | S5, S6 | interpretability, safety, frontier | S7.
Refresh trigger outside schedule: a benchmark used on screen is retired or judged flawed; a headline claim is retracted/confirmed; a driver's compute share doubles; a new architecture appears in 3+ labs' releases.

### 6.1 Refresh checklist (same every time; keep as an issue template)
A. Freeze: record as-of date; list every number, name and claim used in the current edition.
B. Re-verify each at its primary page: still true / changed / retracted / superseded. Log old and new.
C. Models: last six months of releases per lab; what was newly *disclosed* (compute, data, architecture, RL share); open-closed gap from at least two rulers.
D. Drivers table: for each of 8 drivers, best new evidence FOR, best new evidence AGAINST, confidence up/down/same.
E. Benchmarks: which saturated, which judged flawed, what replaced them; standard-harness vs vendor-harness scores; CI for every horizon.
F. Status ladder for big claims: announced -> code/proof released -> formally checked -> independently reproduced -> peer reviewed -> used by others. Move each claim.
G. Stalled list: any revival? anything new to add?
H. Debates: has anyone changed their mind? Quote only from primary text or recording, with date.
I. Score previous predictions; write three new ones.
J. Balance check: no lab gets more vendor-only claims than another; every VEND claim has a caveat; alphabetical order.
K. Corrections page updated; new edition cross-linked; old one labelled "superseded".

### 6.2 Fifteen sources to monitor
Independent measurement
1. METR blog and notes - https://metr.org/blog (horizons, reward hacking, lab assessments)
2. Epoch AI data insights, Gradient Updates, benchmark reviews - https://epoch.ai
3. ARC Prize leaderboard (standard vs adapter harness) - https://arcprize.org
4. UK AI Security Institute - https://www.aisi.gov.uk
5. NIST CAISI evaluations - https://www.nist.gov/caisi
6. Artificial Analysis - https://artificialanalysis.ai (composite; read methodology version)
7. Remote Labor Index - https://labs.scale.com/leaderboard/rli
8. RoboArena - https://robo-arena.github.io/leaderboard
Primary technical
9. arXiv cs.CL/cs.LG + award lists at NeurIPS, ICML, ICLR
10. Open-lab technical reports (DeepSeek, Moonshot, Qwen, Z.ai, NVIDIA, Ai2 Olmo)
11. System/model cards and research pages of Anthropic, Google DeepMind, OpenAI, Meta, xAI: VEND, read all of them, side by side
Synthesis and dissent
12. Nathan Lambert: Interconnects and the RLHF Book repo - https://www.interconnects.ai
13. Sebastian Raschka: architecture gallery - https://sebastianraschka.com/llm-architecture-gallery/
14. Annual surveys: State of AI Report (October) and International AI Safety Report (February) - https://internationalaisafetyreport.org
15. Named sceptics and domain experts: Toby Ord, Rodney Brooks (1 Jan scorecard), Gary Marcus, Terence Tao's blog - so the refresh always samples dissent
Cadence: 1-7 monthly; 8-13 quarterly; 14-15 when published.

---
## 7. CORRECTIONS TO EXISTING NOTES
- [BEY B5] ARC-AGI-3 81.2% (Fable 5.2, Nov) superseded: GPT-6.3 Astra reported 83% standard harness, 100% with vendor adapter (Dec) (s) https://alphasignal.ai/news/openai-s-gpt-6-3-astra-hits-83-on-the-hardest-ai-reasoning-test . Always say which harness.
- [BEY D6], [POST 2.9] inoculation prompting: Anthropic has since scaled it back (o).
- [BEY F2] Anthropic figures: use the 21 Dec 2026 page (AL4+ 51%, none fully autonomous) and METR's external assessment, not only June.
- [ARCH 24] GPT-6 Astra loops: now PRESS + reported Pachocki statement ("limited"), still no technical disclosure.
- [BEY A10] add equal-budget result 2604.02460 and Anthropic's Dec 2026 scaling data.
- Compute shares conflict: SemiAnalysis 36% post-training by end-2025 (via arXiv 2612.07852) and ~55% est. 4Q26 [POST]; a press piece attributes 42% post-training vs 23% pretraining (Q1 2026) to Epoch, which I could not trace. Do not animate as fact.

## 8. NOT VERIFIED / GAPS
- Everything tagged (s). In particular open: METR 5 Nov, 20 Nov, 24 Nov; OpenAI perplexity and jagged-frontier posts; ARC Prize scorecards; RLI leaderboard; IMO 2026 official page; Nature/Science News on RH; GPT-6 Astra system card.
- METR's 80% attribution seen only in secondary coverage.
- Release dates and names for Gemini Helium, GPT-6.3 Astra, Opus 5.6: aggregators only.
- No 2026 primary statements found from Karpathy, Sutton or Sutskever beyond fragments; their positions here are from 2025 interviews. Do not present as December 2026 views.
- No firm-level causal estimate of coding agents; no independent home-robot success rate; no quantified effect of distillation on open models.
- No rigorous public decomposition of 2026 gains by driver. Say so on screen: it is a finding.
