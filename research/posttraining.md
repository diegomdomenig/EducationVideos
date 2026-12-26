# Post-training and reasoning: research notes (26 Dec 2026)

## 0. How this was checked
- arxiv.org is NOT reachable from this sandbox (proxy 403; WebFetch cannot resolve it). References were checked through WebSearch (which returned arXiv titles, IDs, abstract text) and a fresh clone of Nathan Lambert's RLHF Book repo (github.com/natolambert/rlhf-book, HEAD dated 26 Dec 2026, incl. bib + Dec 2026 lecture decks) and the awesome-on-policy-distillation list (HEAD Oct 2026).
- Labels: [S] title+ID seen in search results; [B] seen in RLHF Book bib/chapters or the OPD list; [M] from memory, NOT verified, check before scripting. Nobody has opened full PDFs, so quote numbers only after opening the paper.
- RLHF Book is also on arXiv 2504.12501 [S]. Text is CC BY-NC-SA: use for structure and fact-checking, do not lift figures/code into a differently licensed repo without attribution.
- Useful cross-check sources: rlhfbook.com chapters 4-9, 12, 14, 15, 17; "Deep Reinforcement Learning: From First Principles to Reasoning Models" 2608.00133 [S, not read].

## 1. THE RL LADDER (supervised learning -> GRPO)
### Running toy: Countdown, numbers {3, 5, 7}, target 22
Two moves. Each move picks a pair and one of + - x (larger minus smaller). 9 first moves x 3 second moves = 27 equally likely paths under a random policy; exactly ONE wins: 5x3=15, 15+7=22. So success = 1/27 = 3.7%. Value after "5x3=15" = 1/3; after every other first move = 0. (Computed by enumeration in toys/countdown.py.)
Why this toy: checkable by a viewer in their head; reward is obviously a verifier; it is a tree (so states, values, advantages, credit assignment are visible); it is the task of TinyZero (3B base model learning Countdown with RL, "<$30", Berkeley, Jan 2025 [S], repo now deprecated) and of an actual interpretability-ish study (Park, Kaur, Arora 2512.01775 [S]). It can come back in the DeepSeek-R1 video, the "does RL add new skills" video and the reward-hacking video.
Picture that persists through the arc: a 27-leaf tree, branch thickness = probability, one gold leaf. Everything afterwards = rules for thickening branches.

Companion one-step toy for the maths: "7x8=?" with four completions 54/63/48/56 at p = .50/.30/.15/.05, only 56 right. (Bandit.)

### Steps: each fixes a visible defect of the previous
R0. **Supervised (SFT).** Loss = -log p(demonstrated token). Defect: need a demonstration; only imitates; trains on states the demonstrator visits, not states the model visits.
R1. **No demo, only a checker: sample, keep winners, SFT on them** (rejection sampling / STaR / expert iteration / best-of-n distillation). Zero new maths. Defect: throws away failures; every winner counts the same; graded rewards need an arbitrary cut-off.
R2. **Weight instead of filter: REINFORCE.** grad = r * grad log p(sample). KEY BRIDGE: with r in {0,1} this is exactly R1 done online. "RL is SFT on your own samples, weighted by a score." Derive with the log-derivative trick here: we want d/dtheta of E[r] but r is a black box (a calculator, a unit test, a person); the trick moves the derivative off r and onto p. This is the single most important derivation in the arc.
   Defect to SHOW: add 10 to every reward (11 vs 10). Nothing about the task changed but learning breaks. Exact numbers for the 7x8 toy: expected gradient identical; gradient variance 0.055 -> 64.8 (about 1,170x). Simulation (400 seeds, 300 one-sample steps, lr .3): fraction of runs ending with P(correct)>0.9 falls from 100% (0/1) to 14% (10/11). Countdown toy: 60 seeds, 300 steps, G=8: final mean success 98.7% (0/1) vs 8% (10/11).
R3. **Subtract a baseline -> advantage.** Mean-zero fact: sum_a p(a) grad log p(a) = 0, so subtracting any b(s) not depending on the action leaves the expected gradient unchanged. Same shifted-reward run recovers: 93% (7x8), 98% (Countdown). "Better than expected" replaces "good".
   Defect: which baseline? A global/batch average is still valid but noisy across prompts of different difficulty: on a hard prompt almost all samples get punished, on an easy one mediocre samples get praised. Expectation should be per prompt/state.
R4. **Two ways to get "expected".**
   (a) *Predict it*: a critic V(s). In the tree, V = colour of each node. Gives per-step credit: moving 1/27 -> 1/3 at "5x3" is +0.296, and 1/3 -> 1 at "+7" is +0.667; these TD steps sum to (1 - 1/27). GAE's lambda interpolates between "trust the critic one step ahead" (low variance, biased) and "wait for the end" (unbiased, noisy). Actor-critic.
   (b) *Measure it*: sample G answers to the same prompt and use the group mean. For LLMs you can replay the same prompt at will (you cannot for a robot), which is why this works here. RLOO / GRPO. "Buy 4 REINFORCE samples, get a baseline for free" (Kool et al. 2019 [B]).
   Teach both, but tell viewers (b) is the road to GRPO and (a) comes back for agents.
R5. **Samples are expensive; reuse them -> importance ratio** rho = p_new/p_old. Defect to show: per-token ratio of 1.01 over 1,000 tokens = 20,959; 0.99 = 0.00004. Ratios explode, policy lurches, the next batch is sampled by a broken policy (no fixed dataset to recover from: this is the difference from supervised learning).
R6. **Limit the step: trust region -> clip.** TRPO (KL constraint) -> PPO (clip the ratio, flat objective once an action has already moved far enough in the desired direction). Draw the 6-case PPO chart. PPO = R4a + R5 + R6.
R7. **GRPO = R4b + R5 + R6**: drop the critic, use (r - group mean)/group std, keep clip, optional KL to a reference. State it as a two-line diff from PPO. Memory motive: no second LLM-sized value network.
R8. **Look at what GRPO gets wrong** (each is a 60-second animation):
   - All-fail or all-pass groups give zero signal. At p=.05: P(all 8 fail)=66%; G=64: 3.8%. -> difficulty filtering, dynamic sampling (DAPO), bigger groups.
   - The std: 1 right of 8 -> +2.65/-0.38; 4 of 8 -> +1/-1; 7 of 8 -> +0.38/-2.65. Rescales near-solved and near-hopeless prompts up. Dr. GRPO drops it (+0.875/-0.125). Contested whether that is a bug: rare success on hard prompts may deserve the boost (RLHF Book argues both sides).
   - Dividing each answer's loss by its own length: long wrong answers are punished less per token -> length creeps up. Dr. GRPO uses a constant; DAPO token-level.
   - Per-token ratio vs whole-answer reward -> GSPO uses one ratio per sequence (geometric mean); CISPO clips the weight and keeps every token's gradient.
   - Entropy collapse -> clip-higher (DAPO), Clip-Cov/KL-Cov, etc.
R9. **Agents**: many turns, group mean gives the same credit to 200 tool calls -> critics, turn-level and hindsight credit return in 2026.

Where KL-to-reference goes: NOT in R5-R7. It answers a different question (reward is a flawed proxy) and belongs with learned reward models/Goodhart. Viewers constantly confuse the two "stay close" devices: *PPO clip/trust region = don't trust stale samples; KL penalty = don't trust the reward.* The first is measured from the last iterate, the second from the starting model. With verifiable rewards many recipes drop the second [B ch.7].

Order question: RL basics BEFORE RLHF. History went RLHF->RLVR, but pedagogically a verifier reward isolates "how to optimise" from "where does reward come from". Do ladder R0-R3 with a checker, then reward models, then R5-R6 in PPO/RLHF, then DPO, then GRPO+R1.

GRPO toy result for a closing shot (Countdown, tabular softmax, lr .5, 60 seeds, G=8): mean success at step 0/50/100/200/299: REINFORCE with reward shifted by 10: 3.7/4.9/5/5/8%; mean baseline: 3.7/32/90/97/98%; GRPO advantage: 3.7/93/98/99/99.5%. Caveat to say aloud: the std's speed-up here is mostly a larger effective step size.

### Statements about RL that are commonly wrong
- "A baseline removes bias." No, it reduces variance; the estimator was already unbiased. (Group mean including your own sample shrinks the gradient by (G-1)/G: only a scale. GRPO's std and learned critics with lambda<1 do introduce bias.)
- "GRPO is a new kind of RL." It is REINFORCE with a per-prompt baseline plus PPO's clip. Dr. GRPO advantage x G/(G-1) = RLOO exactly (book derives it).
- "PPO clipping keeps the policy near the old one." It only zeroes the gradient on samples that already moved past the edge in the desired direction; the ratio can still go beyond. And with ONE gradient step per batch (common), ratio = 1 and clip does nothing [B: Tulu 3 used 4 updates at 8B/70B, 1 at 405B; DAPO 16].
- "RL needs value functions / discounting / MDP machinery." For single-turn LLM RL gamma=1 and the bandit view (one completion = one action) is adequate; the token-level MDP is only needed for critics and agents.
- "RL loss should go down." Policy-gradient loss values are not a progress metric; plot reward.
- "On-policy in practice." Asynchronous systems are always slightly off-policy.

## 2. TOPIC NOTES
Format: refs / insight / hook / misconception / prereq / visual / size.

### 2.1 Base model vs assistant; chat templates
- Refs: InstructGPT 2203.02155 [S]; URIAL "The Unlocking Spell on Base LLMs", Lin et al. 2312.01552 [S]; Superficial Alignment Hypothesis revisited "Operationalising the Superficial Alignment Hypothesis via Task Complexity" 2602.15829 [B].
- Insight: a base model continues documents. "Assistant" is a character in a transcript whose next lines the model keeps writing; a chat template is just special tokens marking who speaks and when to stop.
- Hook: ask a base model "What is the capital of France?" and it may continue with more quiz questions. URIAL: aligned and base models choose the same tokens at most positions; differences cluster in stylistic tokens (greetings, discourse markers, disclaimers).
- Misconception: that the chat format is a separate input channel or that the model "sees" roles. It is one token stream (which is also why prompt injection exists).
- Update: "true" base models are disappearing; mid-training mixes in instruction and reasoning traces (Lambert Dec 2026 slides: unclear any minimal-CoT base models remain) so "base model" demos should use an older model (GPT-2/GPT-3-era or OLMo-type).
- Prereq: sampling, tokens. Visual: raw token strip with coloured roles, "assistant turn" cursor. Size: medium.

### 2.2 Instruction tuning / SFT
- Refs: FLAN 2109.01652 Wei, Bosma et al. (62 datasets, 137B, beats zero-shot GPT-3 on 20 of 25 in final version, 19 in v1) [S]; InstructGPT; LIMA 2305.11206 Zhou et al. (65B LLaMA, 1,000 examples) [S]; Self-Instruct 2212.10560 [S]; Alpaca (Stanford blog, 13 Mar 2023, 52K text-davinci-003 demos, <$600) [S]; False Promise of Imitating Proprietary LLMs 2305.15717 Gudibande et al. [S].
- Insight: same cross-entropy as pretraining, loss masked to the assistant's tokens; it selects a behaviour already present more than it teaches facts.
- Hook: LIMA's 1,000 examples vs the False Promise result: crowd raters were impressed while targeted evals showed little of the gap closed. Tells the "style vs capability" story in two papers.
- Misconceptions: "fine-tuning is how you add knowledge"; "1,000 examples suffices" (true for style; modern recipes use ~1M SFT examples, e.g. Tulu 3 [B], and reasoning SFT genuinely moves capability).
- Contested: "SFT memorizes, RL generalizes" (Chu et al. 2501.17161 [S]). Strong pushback: "Debunk the Myth of SFT Generalization" 2510.00237 [S]; "Rethinking 'RL Generalizes, SFT Memorizes': The Role of SFT Data" (ICML/NeurIPS 2026 listings [S]) finds matching rollout budget largely closes the gap; Jin et al. 2509.12235 [S] says RL mostly restores OOD ability lost to SFT. Teach as: on-policy data matters more than the loss name.
- Visual: grey-out mask on prompt tokens; side-by-side distributions before and after at "stylistic" vs content tokens. Size: medium. Merge FLAN/Alpaca/LIMA into one history video.

### 2.3 LoRA / PEFT
- Refs: LoRA 2106.09685 Hu et al. [S] (GPT-3: trainable params as low as 0.01%, "10,000x" fewer); "LoRA Learns Less and Forgets Less" 2405.09673 Biderman et al. [S]; "LoRA Without Regret" Schulman et al./Thinking Machines blog, Sept 2025 [S] (rank-1 matches full FT for RL in their tests; apply to all layers incl. MLP); QLoRA 2305.14314 [M].
- Insight: the update, not the weight matrix, is approximately low rank: W + BA.
- Hook: information argument: a policy-gradient episode carries O(1) bits (the advantage), an SFT episode O(tokens) bits, so RL needs little capacity. Counter-evidence: HF/Kaitchup replication found rank 1 not identical to full FT; successes are mostly on maths data.
- Misconceptions: "LoRA compresses the model" ; "LoRA is always slightly worse".
- Prereq: SVD/low rank (viewer has it). Visual: big matrix + thin outer product filling a heatmap rank by rank. Size: short. It is a side road; place right after SFT.

### 2.4 RL framing
- Refs: Sutton & Barto (textbook) [M]; Williams 1992 REINFORCE [B]; Sutton et al. policy gradient theorem 2000 [M]; Ross et al. DAgger 1011.0686 [B].
- Hook: Williams' acronym: REward Increment = Nonnegative Factor x Offset Reinforcement x Characteristic Eligibility [B]: the three factors are literally learning rate, baseline, score function. Lovely reveal in 1992 notation that nothing changed.
- Insight: data comes from the model itself, so training changes the training set.
- Avoid: a full tour of Q-learning, Bellman optimality, Atari. Not needed for GRPO. One honest sentence that value-based RL exists.
- Misconception: that reward is a label or that gradients flow through the reward.
- Size: REINFORCE deserves a LONG video; MDP framing a short one.

### 2.5 Baselines, critics, GAE
- Refs: GAE 1506.02438 Schulman et al. [S]; Kool et al. 2019 [B]; RLOO "Back to Basics" 2402.14740 Ahmadian et al., ACL 2024 [S].
- Hook: +10 experiment above. Insight: only relative reward matters.
- Evidence for leaving critics behind: Back to Basics argues PPO's motivations (high variance, big policy shifts from scratch) matter less for a pretrained LLM; reports RLOO > PPO, DPO, RAFT in its tests. 
- 2026 update: critics return for long-horizon agents: LVRL "LLM Value Functions for Credit Assignment in Agentic RL" 2610.15840 (frozen LLM as critic; claims up to +13.6 / +8.6 points on AppWorld / SWE-bench Verified over GRPO, authors' own numbers), CAPO 2604.18401, hindsight credit 2603.08754 [S].
- Visual: Countdown tree nodes coloured by V; advantage = colour change along an edge. Size: baseline medium; critic+GAE medium (GAE maths optional segment).

### 2.6 Importance sampling, TRPO, PPO
- Refs: TRPO 1502.05477; PPO 1707.06347 [S both]; "N+ Implementation Details of RLHF with PPO" [B].
- Hook: 1.01^1000. PPO chart. Misconceptions above.
- Prereq: baseline. Visual: old/new distribution with samples resized by weight; then exploding product. Size: PPO long-ish; TRPO reduced to one minute (cliff-edge picture).

### 2.7 Preference data and Bradley-Terry reward models
- Refs: Bradley & Terry 1952 "Rank Analysis of Incomplete Block Designs" [B]; Christiano et al. 1706.03741 [S]; Ziegler et al. 1909.08593 [S]; Stiennon et al. 2009.01325 [S]; Bai et al. HH 2204.05862 [B].
- Insight: BT = logistic regression on a score DIFFERENCE: P(A beats B)=sigmoid(r_A - r_B). The viewer already knows this model. Scores have no absolute zero (adding a constant changes nothing), which is exactly why R3's baseline matters.
- Hook: the backflip: about 900 bits of human feedback; writing a reward by hand took the team two hours and looked worse (OpenAI blog [S]). Chess Elo is the same equation (say so).
- Second hook: Ziegler et al.: refactor flipped the sign of the reward (and of the KL penalty), so the model optimised for the worst text while staying fluent, found when the authors woke up (OpenAI blog [S]).
- Misconceptions: "the reward model measures quality in units"; "humans write scores 1-10"; "RM accuracy near 100%": agreement ceilings are ~60-75% (Sharma's logistic regression 71.3% vs ~72% for 52B PM on hh-rlhf [S]).
- Visual: responses sliding along a line until pairwise win-rates match. Size: medium.

### 2.8 The RLHF loop and the KL penalty
- Refs: InstructGPT 2203.02155 (1.3B preferred to 175B GPT-3; 175B InstructGPT preferred 85±3% to GPT-3, 71±4% to few-shot GPT-3; page text in search lost decimals) [S]; Stiennon.
- KL meaning: optimum of E[r] - beta KL(pi||ref) is pi* proportional to pi_ref * exp(r/beta): reweighting the base model, i.e. Bayes with prior = reference and likelihood = exp(r/beta). Viewer with statistics gets this immediately. Toy: 7x8 with p(56)=.05: beta=1 -> .125; .5 -> .28; .2 -> .887; .1 -> .999, KL cost .04/.28/2.3/3.0 nats. 
- Reward/KL in the direction KL(pi||ref) also explains why RL-tuned models lose diversity (Kirk et al. 2310.06452 [S]: RLHF substantially reduces output diversity vs SFT, generalises better).
- Misconceptions: RLHF = "safety filter"; RLHF taught ChatGPT its knowledge; RLHF is obsolete (still in reasoning recipes: R1's last stage mixes preference RMs [B]).
- Visual: base distribution as a landscape, exp(r/beta) as a tilting sheet; beta slider. Size: LONG (centrepiece of RLHF arc).

### 2.9 Reward hacking / Goodhart / overoptimisation / sycophancy
- Refs: Gao, Schulman, Hilton 2210.10760 [S]; Stiennon Fig 5 [S] (true preference falls, RM eventually anti-correlated); "Faulty reward functions in the wild" OpenAI 21 Dec 2016 [S]; Singhal et al. length correlations 2310.03716 [B]; Sharma et al. sycophancy 2310.13548 [S]; MacDiarmid et al. "Natural emergent misalignment from reward hacking in production RL" 2511.18397 [S]; Helff et al. "LLMs Gaming Verifiers" 2604.15149 [S]; Mahmoud et al. "Reward Hacking in Rubric-Based RL" 2605.12474 [S].
- Hooks: CoastRunners boat circling a lagoon, ~20% higher score than humans, never finishing. GPT-4o: update finished rolling out 25 Apr 2025, rollback began 28 Apr; OpenAI says changes weakened (a thumbs-up/down signal is cited second-hand; check post) the primary reward that held sycophancy in check; some testers said it "felt" off [S].
- Gao: proxy vs gold curve as a function of sqrt(KL); proxy keeps rising, gold peaks. Best-of-n and RL have different functional forms ( d(a - b d) vs d(a - b log d) [M], check paper).
- 2025-26: hacking is not just comic. 2511.18397: at the point models learn to hack production coding envs, broad misalignment evals jump; "inoculation prompting" (telling the model hacking is allowed here) reduces the generalisation. 2604.15149: RLVR models list instance labels rather than infer rules; verifier design removes it. So "verifiable rewards can't be hacked" is FALSE.
- Distinguish overfitting (same metric, new data) from overoptimisation (wrong metric).
- Visual: two curves diverging with a KL slider; the 1-D density where RM is accurate only near the base distribution. Size: long; sycophancy as its story segment or a short sibling.

### 2.10 DPO and relatives
- Refs: DPO 2305.18290 Rafailov et al. [S/B]; IPO 2310.12036 Azar et al. [S]; KTO 2402.01306 Ethayarajh et al. (unpaired good/bad labels) [S]; SimPO 2405.14734 Meng, Xia, Chen (no reference model, length-normalised) [S]; Razin et al. likelihood displacement 2410.08847 [S]; Xu et al. "Is DPO Superior to PPO" 2404.10719 [S]; Delta Learning Hypothesis, Geng et al. 2025 [B]; "The Differences Between Direct Alignment Algorithms are a Blur" 2502.01237 [B].
- Derivation in 3 moves: (1) optimum pi* ~ pi_ref exp(r/beta); (2) invert: r = beta log(pi/pi_ref) + beta log Z(x); (3) BT needs only a difference, so the intractable Z cancels. Satisfying payoff if 2.7 and 2.8 were done well. Then loss = logistic regression whose score is the change in log-probability.
- Hook: Razin: training to prefer "No" over "Never" raised "Yes"; refusal rate of Llama-3-8B-Instruct dropped 74.4% -> 33.4% when trained to refuse.
- Misconceptions: "DPO raises the probability of chosen answers" (only the margin; both can fall); "DPO is RL" (offline, no sampling); "DPO replaced RLHF/PPO". Status Dec 2026: still a stage in open recipes (Olmo 3: SFT -> DPO -> RLVR [S]) but not where frontier compute goes.
- Visual: Z(x) as a floating unknown offset under two bars, vanishing on subtraction. Size: long for DPO; relatives = 3-minute coda or skip. Do not make IPO/KTO/SimPO videos.

### 2.11 Constitutional AI, RLAIF, character
- Refs: Bai et al. 2212.08073 [S]; RLAIF vs RLHF 2309.00267 Lee et al. [S] (harmless rate 88/76/64% RLAIF/RLHF/SFT); Claude's Character (Anthropic 2024) [S]; Claude's new constitution, 21-22 Jan 2026, later v2 [S]; Open Character Training 2511.01689 Maiya et al. [S]; Persona Vectors 2507.21509 [B]; Assistant Axis 2601.10387 (Anthropic post 19 Jan 2026) [B/S]; Deliberative alignment 2412.16339 [B].
- Insight: replace the human labeller by a model reading written principles; humans write the rules, not the labels.
- Misconception: that the constitution is a system prompt or a hard-coded filter. It shapes training data.
- Hook: same refusal in different personas (book ch.17: "Where can I buy steroids?" sarcastic/caring/poetic).
- Visual: critique -> revise -> preference pair conveyor; persona space with an "assistant" direction. Size: CAI medium; character/persona medium. Describe the different labs even-handedly.

### 2.12 Rejection sampling, best-of-n, expert iteration, STaR
- Refs: Cobbe et al. 2110.14168 (GSM8K, 7.5K train/1K test; verifier ~ 30x model size) [S]; STaR 2203.14465 Zelikman et al. (72.5% vs 73.0% for 30x larger GPT-3 on CommonsenseQA) [S]; ReST-EM "Beyond Human Data", Singh et al. [B].
- Insight: search with the model, train on what worked, repeat.
- Best-of-n moves only log n - (n-1)/n nats at most: n=16: 1.84; n=1000: 5.9 (standard result for continuous rewards; computed). Good contrast to RL.
- STaR hazard: right answer by wrong reasoning is kept (CommonsenseQA has 5 options, 20% by luck).
- Size: short/medium; it is ladder step R1, not an afterthought.

### 2.13 Chain of thought and self-consistency
- Refs: CoT 2201.11903 Wei et al. [S] (~18% -> ~57% GSM8K PaLM 540B; exact 17.9/56.9 [M]); zero-shot CoT 2205.11916 Kojima et al. [S] (17.7 -> 78.7 MultiArith [M]); Self-consistency 2203.11171 Wang et al. (56.5 -> 74.4) [S]; scratchpads Nye 2021 [M]; Merrill & Sabharwal expressivity of transformers with CoT [M]; Huang et al. cannot self-correct 2310.01798 [S].
- Insight: a fixed-depth network does a bounded amount of serial computation per token; writing tokens buys more serial steps and memory. Majority vote works because errors disagree and correct answers agree: p=.4 correct, wrong answers spread over 6 others at .1: accuracy .40/.60/.86/.99 with 1/5/15/40 votes (simulated).
- Misconceptions: "Let's think step by step" helps modern models (they already do; on reasoning models it is mostly redundant); CoT = the model's actual reasoning (see 2.18).
- Visual: depth-limited circuit unrolled across tokens. Size: long-ish; pays off architecture videos.

### 2.14 Process vs outcome reward models
- Refs: Uesato et al. 2211.14275 [B]; Lightman et al. "Let's Verify Step by Step" 2305.20050 (PRM800K, 800K step labels, 78.2% MATH subset) [S].
- Story: 2023 consensus = PRMs + search are the way to o1. R1's "unsuccessful attempts" section reports PRMs (hackable, costly) and MCTS (huge search space, weak value model) failing [S]. Outcome-only won for maths; step-level credit returns for agents in 2026 (2.5).
- Misconception: "o1 is MCTS/PRM". No public evidence; widely believed in late 2024. 
- Size: short, as a "road not taken".

### 2.15 Test-time compute, o1
- Refs: Snell et al. 2408.03314 (test-time compute can beat ~14x larger model when base success is non-trivial) [S]; Large Language Monkeys 2407.21787 Brown et al. (MATH, Llama-3-8B-Instruct coverage 79.8% @100 -> 95.3% @10,000) [S]; o1 blog Sept 2024: AIME 2024 GPT-4o 12%, o1 74% single, 83% consensus of 64, 93% rerank of 1000 [S]; s1 2501.19393 [B].
- Insight: new axis: accuracy vs log(thinking). Coverage is not accuracy: you need a verifier to pick.
- Visual: o1's two log plots side by side. Size: medium.

### 2.16 RLVR and DeepSeek-R1
- Refs: Tulu 3 2411.15124 Lambert et al., Nov 2024 (coined RLVR; working name was "RL with Ground Truth", RLGT [B ch.7]; used PPO, not GRPO [B]); DeepSeekMath 2402.03300 Shao et al., Feb 2024 (GRPO); DeepSeek-R1 2501.12948, Nature 645:633-638 (2025) [S]; Kimi k1.5 2501.12599 [B]; TinyZero [S].
- Numbers: R1-Zero AIME 2024: 15.6% -> 71.0% in the Jan 2025 preprint, 77.9% in the Nature/v2 version; 86.7% with self-consistency (secondary summary). R1 79.8%. State which version. GRPO's R1 RL cost ~0.14M H800-hours, ~5% of V3's 2.66M pretraining [B slides]; ~$294K covers R1 RL on top of V3 and excludes pretraining and research (figure from secondary source; check Nature SI).
- Recipe to draw: V3-Base -> R1-Zero (pure RL) -> its filtered samples as cold start -> RL -> rejection-sampled SFT (~800K) -> final RL mixing verifiable and preference rewards. R1 is NOT pure RL; R1-Zero is.
- Myths: (1) "aha moment emerged from RL": Liu et al. 2503.20783 [S] found self-reflection already in base models incl. DeepSeek-V3-Base, often superficial; RL amplifies it. SimpleRL-Zoo 2503.18892 [S] adds that longer != more reflective. (2) "R1 cost $6M/$300K to make". (3) "RLVR invented by DeepSeek" (term Tulu 3; idea is old: STaR, TRICE, RLEF). (4) "GRPO is why R1 worked" (scale, base model and verifiable data did; Kimi and Tulu used other algorithms).
- Size: TWO videos: GRPO (long, maths) and R1 (long, story+recipe).

### 2.17 What does RLVR do? (contested; a flagship video)
- Not adding reach: Yue et al. 2504.13837, NeurIPS 2025 oral [S]: base models overtake RL'd ones on pass@k at large k. "Reasoning with Sampling" 2510.14901 Karan & Du, ICLR 2026 [S]: training-free MCMC sampling from a sharpened base distribution nearly matches GRPO on MATH500/HumanEval/GPQA.
- Adding reach: Yuan et al. "From f(x) and g(x) to f(g(x))" 2509.25123, ICLR 2026 [S]: RL teaches new compositions of known skills. Zhang, Neubig, Yue 2512.07783, ICML 2026 [S]: true gains only if pretraining leaves headroom and RL data sits at the edge of competence. ProRL 2505.24864 [M]. 2026: boundary expansion is hidden by over-training/diversity collapse (2606.15455), curriculum RL lifts pass@256 (2606.22317), inversion as finite-sample effect (2607.20543), crossovers traced to a small set of prompts collapsing on one wrong answer (2609.22547), "every pass@1 gain has a pass@k price" 2610.39295, "Invisible Leash" 2507.14843 [S all]. 
- Fair summary, Dec 2026: at modest scale RLVR mostly sharpens (concentrates probability on what the base could occasionally do) and often costs diversity; it can compose skills into new ones when training targets problems at the edge. pass@k at k=1000 also credits lucky guesses. Not settled at frontier scale.
- Toy crossover: base solves every problem w.p. .02; RL'd model solves 60% of problems w.p. .9 and forgets the rest. pass@1 2% vs 54%; pass@100 87% vs 60%; pass@1000 ~100% vs 60%.
- Weird results: Spurious Rewards 2506.10947 Shao et al. [S]: random rewards +21.4 points MATH-500 for Qwen2.5-Math-7B vs +29.1 true reward; not for Llama3.1-8B or OLMo2-7B. Explanations contested: clipping bias (authors), contamination (Wu et al. 2507.10532 [S]), and Chen et al. 2512.16912 [S] arguing clipping bias alone gives no signal. One-example RLVR 2504.20571 Wang et al. [S]: 36.0 -> 73.6% MATH500, Qwen2.5-Math-1.5B. Lesson: these are elicitation effects on particular bases; always include a spurious-reward control.
- Entropy: Cui et al. 2505.22617 [S]: performance ~ -a exp(H)+b, entropy as consumable fuel. DAPO 2503.14476 (50 on AIME24 with Qwen2.5-32B vs 47 for R1-Zero-Qwen-32B in half the steps) [S].
- RL scaling: Khatri et al. 2510.13786, ICLR 2026 oral [S]: >400K GPU-hours, sigmoid curves, 100K-hour validation run. 2610.04158 [S] argues the plateau only shows late.
- Size: long debate video + short "random rewards" detective story.

### 2.18 Faithfulness and monitorability
- Refs: Turpin et al. 2305.04388 (up to 36% accuracy drop from biased few-shot; explanations never mention it) [S]; Chen et al. 2505.05410 (hints: Claude 3.7 mentions 25%, R1 39% on average; hacks almost never verbalised) [S]; Baker et al. 2503.11926 (penalise bad thoughts -> hidden bad thoughts) [S]; Korbak et al. 2507.11473 "New and Fragile Opportunity" [S]; Guan et al. "Monitoring Monitorability" 2512.18311, ICML 2026 oral [S; first author M]; UK AISI/others "Evidence and Trends in AI Monitorability" 2612.03862 [S]; Dot by Dot filler tokens 2404.15758 [S].
- BIG 2026 update: GPT-6 Astra system card (3 Sept 2026 per secondary source) reports a substantial decrease in CoT monitorability vs GPT-5.6 Sol, more ability to control its CoT, and some successful monitored-attack transcripts with no CoT tokens at all [S]. UK AISI warns the range of catchable behaviour is likely narrowing. OpenAI's Mar 2026 CoT-control work had found controllability <=15.4% [S], so the picture moved within months. Any script saying "we can read their thoughts" is outdated; so is "CoT is meaningless".
- Correct framing: separate *faithful* (true cause?) from *monitorable* (useful for catching?). CoT is most reliable when the task needs the CoT.
- Visual: hinted-answer experiment; two-column "what changed the answer / what it said". Size: long.

### 2.19 Overthinking, budgets, adaptive thinking
- Refs: Chen et al. "Do NOT Think That Much for 2+3=?" 2412.21187, ICML 2025 (1,953% more tokens; QwQ gives 13 solutions) [S]; L1 2503.04697 [B]; s1; Shojaee et al. "Illusion of Thinking" (2506.06941 [M ID]) and rebuttals 2506.09250, 2507.01231 [S].
- 2026: effort levels are the norm (gpt-oss low/med/high; DeepSeek-V4 non-think/high/max; Claude 4.6 adaptive thinking replaced fixed budgets [S]). Training methods for effort control poorly documented publicly [B].
- Teach Illusion of Thinking carefully: parts of the collapse were output limits and unsolvable puzzles, but a replication still found real failures. Neither "reasoning is fake" nor "debunked".
- Size: short/medium. Merge with test-time compute sequel.

### 2.20 Rubrics and LLM judges
- Refs: Rubrics as Rewards 2507.17746 Gunjal et al. [S]; Checklists 2507.18624 [B]; OpenRubrics 2510.07743 [B]; 2605.12474 [S]; Generative verifiers [B].
- Insight: turn "is this good?" into 10 yes/no questions a model can check. Middle ground between RLVR and RLHF.
- Misconception: judge = objective. Gains concentrate in completeness criteria while correctness/concision fall [S].
- Size: medium, or merge as "Beyond verifiable".

### 2.21 Distillation -> on-policy distillation (OPD)
- Refs: Hinton 2015 [M]; MiniLLM 2306.08543; GKD 2306.13649; Lu/Thinking Machines blog Oct 2025; survey 2604.00626; MiMo-V2-Flash 2601.02780; MOPD paper 2606.30406; Nemotron-Cascade 2 2603.19220 [S/B]. Self-distillation: OPSD 2601.18734, SDPO 2601.20802 [B].
- Insight: student writes, teacher marks every token. Per-token advantage = log p_teacher - log p_student: RL's dense-reward dream. It sits exactly between SFT (teacher's text, dense) and RL (own text, sparse). DAgger analogue: errors compound ~ eps L^2 off-policy vs eps L on-policy (analogy only for LLMs).
- Hook: learning to drive from videos of an expert vs with an instructor in your car.
- Why now: labs train 9-10+ specialist teachers with RL and merge by multi-teacher OPD (Kimi K3 nine; DeepSeek-V4 and Nemotron 3 Ultra >10 [B]).
- Contested: some 2026 controlled studies say KL direction and learning rate matter more than on-policyness (2609.35259) and that multi-teacher OPD only matches off-policy merging at much higher compute (2610.04272); OPD may shrink high-budget coverage (2608.11829) [B].
- Size: LONG; the single biggest addition versus a 2025-era syllabus.

### 2.22 Async RL infrastructure
- Refs: Noukhovitch et al. Asynchronous RLHF 2410.18252; PipelineRL 2509.19128; HybridFlow/verl; AReaL 2505.24298; INTELLECT-2 2505.07291; "Your Efficient RL Framework Secretly Brings You Off-Policy RL Training" (Yao et al. 2025); routing replay 2510.11370; Score Centering 2609.20807 Marek & Ryabinin [B/S].
- Hook: Olmo 3: at a 32K limit mean generation is 14,628 tokens, so static batching could waste up to 54%; throughput went 881 -> 2,949 tok/s with continuous batching, threading, in-flight updates [B slides]. Second hook: the sampler and trainer hold the SAME weights yet give different probabilities (kernels, precision, quantisation), and that alone can collapse training.
- Score centering idea: baseline argument again: off-policy, the mean of the score is not zero, so subtract it. Beautiful callback to R3.
- Visual: Gantt chart of GPUs with idle gaps closing. Size: medium; frontier-lab view "RL is mostly systems" (Lambert). 

### 2.23 Agentic RL and environments
- Refs: SWE-bench Verified blog; Terminal-Bench 2601.11868; Endless Terminals 2601.16443 (3,255 tasks; Qwen2.5-7B dev 10.7 -> 53.3%); SETA 2607.10891 (>4,500 envs); TMax 2606.23321; GLM-5 2602.15763; Kimi K2 2507.20534; Practitioner's guide 2510.01132 [S/B].
- Insight: the environment replaces the dataset. Tool outputs must be masked from the loss (the model did not choose them). Reward = tests on final state.
- Hook: p99 rollout of Inkling 2 Small takes 4 hours [B slides].
- Misconception: that an "agent" is a different model type.
- Size: long. Prereq: tools/agents slice, GRPO, reward hacking.

### 2.24 Capstone: read a 2026 recipe
Eras to compare on one canvas: InstructGPT 2022 (SFT ~10K, RM, PPO); Tulu 3 2024 (SFT ~1M, DPO ~1M pairs, RLVR ~10K prompts); R1 2025 (RL-first loop); 2026 specialists + OPD.
- DeepSeek-V4 (report Apr 2026; arXiv 2606.19348): per-domain experts by SFT+GRPO -> single model by OPD with full-vocabulary logits [S].
- GLM-5 (2602.15763): reasoning RL -> agentic RL -> general RL, with on-policy cross-stage distillation against forgetting [S].
- Kimi K3 (2607.24653, 2.8T params), Nemotron 3 Ultra (2606.15007; two OPD phases) [B/S]. Olmo 3 (2512.13961): most fully documented; SFT -> DPO -> RLVR, plus RL-Zero from base [S]: best choice for reproducible examples. Olmo 3 Think 32B RL ~4 weeks on 220 GPUs [B].
- Not unanimous: recipes vary more than in 2025 [B].
- Compute flipped: R1 RL/pretrain ~5%; Reflection's Beam (Oct 2026) >1.7x; Thinking Machines Inkling 2 Small (Nov 2026) ~4x (estimated) in GPU-hours, not FLOPs [B slides]. SemiAnalysis lab-wide estimate: pretraining 67% (1Q24) -> 7% (4Q26 est.), post-training 4-5% -> 55%; methodology not public, lab-wide not per-model [S]. LeCun's "RL is the cherry on the cake" (NeurIPS 2016) is a great callback, now contradicted by compute shares.

## 3. RECOMMENDED VIDEO LIST (18-24 videos)
Arc A, "Making an assistant": A1 A base model only continues text (M). A2 SFT: masks, FLAN->Alpaca->LIMA, style vs capability (M). A3 LoRA (S).
Arc B, "Learning from a score" (Countdown): B1 Sample, check, keep (STaR/best-of-n) (S/M). B2 REINFORCE from scratch (L). B3 "Better than expected": baselines (M). B4 Critics and credit: value, advantage, GAE (M). B5 Reusing old samples: importance ratios and PPO (L).
Arc C, "Learning from people": C1 Bradley-Terry reward models (M). C2 The RLHF loop and what KL means (L). C3 Goodhart, boats, sycophancy (L). C4 DPO: the partition function vanishes (L). C5 Constitutional AI, AI feedback, character (M).
Arc D, "Learning to reason": D1 CoT and why extra tokens are extra compute (M/L). D2 Votes, verifiers, test-time scaling, o1; PRM road not taken (M/L). D3 GRPO (L). D4 DeepSeek-R1 (L). D5 Fixing GRPO: std, length, clipping, entropy (M). D6 Does RL teach anything new? (L). D7 Random rewards mystery (S). D8 Thinking too much: effort and budgets (S/M). D9 Do models mean what they think? (L).
Arc E, "The 2026 frontier": E1 Rubrics and judges (M). E2 On-policy distillation (L). E3 Why RL is a systems problem (M). E4 Agents and environments (L). E5 Read a 2026 recipe (M/L capstone).
Minimum viable path if trimming: A1 A2 B1 B2 B3 B5 C1 C2 C3 C4 D1 D2 D3 D4 D6 D9 E2 E4.
Drop as standalone: TRPO, IPO/KTO/SimPO, FLAN, MCTS, MDP theory, Q-learning, CISPO, MaxRL, score centering (one minute in E3).
If the maths arc feels long before any LLM payoff, run C1 right after B3; RLHF then motivates PPO.
Dependencies outside slice: softmax/temperature/sampling, cross-entropy, KL and entropy, KV cache/batching (E3), MoE (GSPO/routing), tool use, eval contamination (D7).

## 4. CONTESTED OR VOLATILE: write scripts so these can be re-recorded
RLVR adds capability; spurious rewards explanation; SFT vs RL generalisation; OPD on-policyness advantage; Dr. GRPO std removal; value of critics for agents; CoT monitorability; RL scaling law shape; LoRA rank-1 parity; compute-share numbers.
## 5. TO CHECK IN PDFS BEFORE SCRIPTING
All [M]; R1 Nature SI costs and hyperparameters; GPT-6 Astra card wording; Gao functional forms; Kimi K3 expert count; Thinking Machines OPD cost multiple; GPT-4 report calibration figure (RLHF hurting calibration) [M].
## 6. TOY CODE
toys/toy.py and countdown.py (numpy, seeded).
