# Landscape and pedagogy notes (researched 2026-12-26)

## 0. How to read the evidence tags
- [G] = I read the primary source itself in the owner's official GitHub repo (strongest).
- [S] = from a web-search result/snippet for the cited URL; page itself NOT opened (this session's network blocks most sites incl. youtube.com, 3blue1brown.com). Good for existence/title/headline number; re-check before quoting.
- [I] = my inference or judgement.
- [U] = from memory / could not verify. Do not state as fact in a script.

---
## 1. Syllabi, in order

### 1.1 3Blue1Brown, "Neural Networks" topic
Order on the official site data file: https://github.com/3b1b/3Blue1Brown.com/blob/main/app/data/topics.json [G]
1. But what is a neural network? (2017-10-05) aircAruvnKk
2. Gradient descent, how neural networks learn (2017-10-16) IHZwWFHWa-w
3. Analyzing our neural network (text-only lesson, 2017)
4. Backpropagation, intuitively (2017-11-03) Ilg3gGewQ5U
5. Backpropagation calculus (2017-11-03) tIeHLnjs5U8
6. Large Language Models explained briefly (2024-11-20) LPZh9BOjkQs
7. Transformers, the tech behind LLMs, Ch 5 (2024-04-01) wjZofJX0v4M. Order inside: whole pipeline overview -> premise of deep learning -> embedding -> directions/dot product -> unembedding -> softmax/temperature
8. Attention in transformers, step-by-step, Ch 6 (2024-04-07) eMlx5fFNoYc. Order: motivating examples (mole, tower) -> attention pattern -> queries -> keys -> masking -> values -> parameter count -> multi-head
9. How might LLMs store facts, Ch 7 (2024-08-31) 9-Jl0dxWQs8. MLP, ReLU, parameter count, superposition
10. Cross-entropy: compression ratios as loss functions (2026-07-16) GlYgs6v2YfU
11. But how do AI images and videos actually work? guest by Welch Labs (2025-07-25) iv-5mZ_9CPY

Newer, related [G]:
- "Compression & Intelligence" trilogy: How to invent entropy (2026-06-07) l6DKRf-fAAM; Cross-entropy (2026-07-16) GlYgs6v2YfU; Arithmetic coding, "This algorithm changed how I think about compression" (2026-11-17) qbsb9DpdZ6s
- The AI that solved IMO geometry problems, guest Aleph0 (2025-08-17) 4NlrfOl0l8U
- Visualizing transformers and attention, talk (2024-11-20) KJtZARuO3JY
- There's never been a better time to go into math (2026-10-16) LKrwhjOI8Nc
Sanderson says the trilogy grew out of one planned video on why cross-entropy is used for pretraining [S] https://3blue1brown.substack.com/p/reinventing-entropy

GAPS in 3b1b's transformer arc [G, checked by grep of the text versions of gpt/attention/mlp]: positional encoding is explicitly deferred ("a lot more for us to say about the specific way positions are encoded, but for now..."), and layer norm, "residual" and RoPE never appear. No training-at-scale, inference, MoE, post-training or RL chapter in the topic list.
ERRATUM to avoid copying: the Ch 7 near-orthogonal-vectors demo had a code bug; the site text says 10,000 vectors in 100-D within 89-91 deg was wrong (bad cost function; a few pairs hid near +-1). The corrected claims are on the page. https://www.3blue1brown.com/lessons/mlp (source app/pages/lessons/2024/mlp/index.mdx) [G]
Licence: code in 3b1b/videos is CC BY-NC-SA 4.0; clips/stills reuse allowed only <60 s, transformative, on-screen attribution, link. https://github.com/3b1b/videos , https://github.com/3b1b/3Blue1Brown.com/blob/main/app/pages/about/About.mdx [G]

### 1.2 Welch Labs AI videos (long-form; chronological)
Sources: book repos [G] https://github.com/stephencwelch/ai_book , https://github.com/WelchLabs/ai_book_vol_2 ; animation repo (MIT) https://github.com/stephencwelch/manim_videos [G]; dates/lengths [S] from https://prepublish.ai/youtube-channel/welchlabs and https://vidiq.com/youtube-stats/channel/@welchlabs/videos/ unless noted. "Visual" = from notebook/scene names I read plus titles; where I am guessing it is tagged.
| Date | Title | Len | Hook / central visual |
|---|---|---|---|
| 2014-15 | Neural Networks Demystified (series) | - | early code+maths series; http://www.welchlabs.com/blog/2015/1/16/neural-networks-demystified-part-4-backpropagation [S] |
| 2024 [U date] | The moment we stopped understanding AI [AlexNet] | - | AlexNet activations; book ch 5 [S] |
| 2024 [U date] | AI can't cross this line and we don't know why [Scaling laws] | - | the log-log error frontier no model crosses; GPT-4 curve re-plotted on log axes (notebook 6_map_gpt_4_curve) [G/S] |
| 2024-12-23 | The Dark Matter of AI [Mech interp] | - | SAE feature steering; intermediate-layer predictions (notebook 7) [G/S] |
| 2025-02-01 | ChatGPT is made from 100 million of these [Perceptron] | ~24 min | physical perceptron built with knobs (parts list in repo) [G/S] |
| 2025-03-05 | How DeepSeek rewrote the Transformer [MLA] | - | grids of real attention patterns; KV cache shrinks 56.9x (3,997,696/70,272) [S] https://archive.org/details/youtube-0VLAoVGf_74 |
| 2025-05-09 | The misconception that almost stopped AI [How models learn 1] | ~23 | loss-landscape slices of a real Llama; "wormhole" the 1-D picture hides [G/S] |
| 2025-06-11 | The F=ma of AI [Backprop, How models learn 2] | ~31 | tiny net classifying European cities on a map, scaled to Llama's "map of language" [G/S] |
| 2025-08 [S, inferred] | Why deep learning works unreasonably well [How models learn 3] | - | plane folding; learning the crazy Baarle border; width vs depth [G] |
| 2025-07-25 | But how do AI images and videos actually work? (on 3b1b) | - | 2-D spiral toy dataset, vector field of a diffusion model, CLIP "hat" vector [G] |
| 2025-10-19 | What the books get wrong about AI [Double descent] | 34:06 | polynomial fit passing the interpolation threshold; min-norm solution [G/S] |
| 2025 [date U] | Grokking: "the most complex model we actually understand" (book subtitle) D8GOeCFFby4 | - | modular addition, waves -> circles -> clock [G] |
| 2026-01-31 | Can humans make AI any better? [Bitter Lesson, RLHF and RLVR] 2hcsmtkSzIw | 23:39 | Harpy speech system vs statistical methods; AlphaGo [G/S] |
| 2026 [date U] | The most cited paper of the century [ResNets] QgH9sr7G13Q (~2M views) | - | deeper net trains worse; shattered gradients; residual stream; registers [G/S] |
| 2026-04-04 | Inside the world's smartest robot brain [VLA] 2mrGMMmrVNE | 35:02 | which image patch a head looks at to find the pen; flow matching from noise to actions [G/S] |
| 2026-05-02 | Yann LeCun's $1B bet against LLMs [JEPA 1] kYkIdXwW2AE (~1.4M) | 37:25 | [G/S] |
| 2026-05-30 | ... [JEPA 2] v_jDvpEGTIg | 40:57 | playing a game inside the model's imagined world [G/S] |
| 2026-11-20 | Fei-Fei Li's $8B world model | ~43 | new-view prediction as the primitive [S] https://x.com/welchlabs/status/2123903821785059431 |
| forthcoming? | Reinforcement Learning, "The algorithm that tried to kill me" | - | Book II ch 7 exists with full notebook [G]; only a teaser Short (Dec 2026) confirmed; README lists no video link. Could not confirm a long-form upload |
| in progress? | "ai_progress" folder, commits to 2026-12-21 | - | benchmark-over-time, METR time-horizon data [G]; unreleased as far as I could tell |
Average long-form length 31m59s [S, third party].

BOOKS. Vol I (2025, 376 pp, 9 ch): Perceptron, Gradient Descent, Backprop, Deep Learning ("the geometry of depth"), AlexNet, Neural Scaling Laws, Mech Interp, Attention (DeepSeek), Video & Image Generation (notebook numbering confirms) [G]. Vol II (7 ch): ResNets, Grokking, VLA, JEPA, Double Descent, Bitter Lesson, Reinforcement Learning [G]. http://www.welchlabs.com/store/illustrated-guide-to-ai , https://www.welchlabs.com/store/welch-labs-illustrated-guide-to-ai-volume-2 [S]. Every chapter has exercises + runnable notebook.

Welch RL chapter arc (closest existing thing to our RLVR arc; study it, do not clone) [G] https://github.com/WelchLabs/ai_book_vol_2/tree/main/chapters/07-reinforcement-learning :
2-parameter cart-pole policy -> imitate a mediocre human (supervised loss landscape) -> imitate a champion -> still fails -> replace loss landscape by average-return landscape (has a cliff) -> deterministic policies learn nothing, stochasticity makes landscape climbable -> game tree -> gradient of trajectory probability as arrows; must divide by p -> returns -> returns-to-go -> "sucking supervision through a straw" -> GRPO: below-mean trajectories' arrows flip.

### 1.3 Karpathy
Zero to Hero [G] https://github.com/karpathy/nn-zero-to-hero : micrograd; makemore 1 bigram; 2 MLP; 3 activations/gradients/BatchNorm; 4 backprop ninja; 5 WaveNet; Let's build GPT; Let's build the GPT tokenizer (last!). Reproduce GPT-2 (124M) is a further video not in this README [U].
LLM101n planned syllabus (archived, never shipped) [G] https://github.com/karpathy/LLM101n : bigram; micrograd; n-gram MLP; attention; transformer; tokenization; optimisation; speed: device, precision, distributed; datasets; KV cache; quantization; SFT/LoRA; RL (RLHF, PPO, DPO); deployment; multimodal.
Deep Dive into LLMs like ChatGPT (2025-02-05, 3h31m) [S] https://ailearningnotes.fyi/karpathy_deep_dive_llms.html : pretraining data -> tokenization -> network -> training -> inference -> base models -> post-training data -> hallucinations, tools, working memory -> models need tokens to think -> jagged errors -> SFT to RL -> RL -> DeepSeek-R1 -> AlphaGo -> RLHF -> summary. (RL BEFORE RLHF.)
nanochat [G] https://github.com/karpathy/nanochat : tok_train -> base_train -> base_eval -> chat_sft -> chat_rl -> chat_eval. GPT-2 capability cost ~$43,000 in 2019, now ~$48 (~2 h on 8xH100); leaderboard 3.04 h -> 1.65 h between Jan and Mar 2026.

### 1.4 Stanford CS336, Spring 2026 (latest)
[G] https://github.com/stanford-cs336/stanford-cs336.github.io/blob/main/index.html
1 Overview, tokenization; 2 PyTorch, resource accounting (FLOPs, memory, arithmetic intensity); 3 Architectures, hyperparameters; 4 Attention alternatives and MoE; 5 GPUs, TPUs; 6 Kernels, Triton; 7 Parallelism; 8 Parallelism; 9 Scaling laws; 10 Inference; 11 Scaling laws; 12 Evaluation; 13 Data (sources); 14 Data (filtering, dedup, mixing, synthetic); 15 Mid/post-training (SFT/RLHF); 16 Post-training RLVR; 17 Alignment, multimodality; 18 Guest Daniel Selsam; 19 Guest Dan Fu. Assignments: Basics, Systems, Scaling, Data, Alignment and Reasoning RL.

### 1.5 Stanford CS224N, Winter 2026
[G, third-party mirror citing official slides] https://github.com/cstheo/CS224n (official https://web.stanford.edu/class/cs224n/)
1 History; 2 Word vectors; 3 Backprop; 4 LMs and RNNs; 5 Attention and transformers; 6 Variants; 7 Pretraining (scaling, systems, data); 8 Post-training (SFT, RLHF, DPO); 9 Prompting + LoRA; 10 Agents, tools, RAG; 11 Evaluation; 12 Reasoning 1 (decoding, R1, GRPO, DAPO); 13 Reasoning 2 (speculative decoding, async RL, RoPE, test-time compute); 14 Tokenization and multilinguality; 15 Interpretability; 16 Impacts; 17 Multimodality; 18 LoRA without regret (Schulman); 19 Open questions.

### 1.6 Stanford CME295
2025 official [S] https://cme295.stanford.edu/syllabus/2025/ : Transformer; Transformer models & tricks; LLMs; Training; Tuning; Reasoning; (agentic; evaluation per secondary sources).
Autumn 2026 [G, unofficial companion] https://github.com/GeenccMustafa/cme295-companion/blob/main/SYLLABUS.md : 1 Transformers; 2 LLMs (MoE, GQA, RoPE, sampling); 3 LLM training (pretrain, SFT, LoRA, DPO, reasoning, on-policy distillation); 4 RL with LLMs (reward design, policy gradient, PPO, GRPO, length/difficulty bias, OPD); 5 LLM systems (parallelism, KV cache, speculative decoding, FlashAttention); 6 AI agents; 7 Evaluation; 8 Diffusion LLMs; 9 Trending. Change 2025->2026: full lectures added for RL, systems, diffusion LMs.

### 1.7 CS25 V6 (Spring 2026) - seminar, not a sequence
[S] https://web.stanford.edu/class/cs25/ : overview; representation learning to world models; Albert Gu; Nouamane Tazi (HF); Andrew Lampinen; Charles Frye, etc. Useful for topic scouting only; full list not verified.

### 1.8 Berkeley
CS185/285 Deep RL, Spring 2026 (Levine) added an LLM-RL lecture, homework and project track [S, third-party] https://www.beri.net/learning/berkeley-cs285-deep-rl-spring-2026 ; official https://rail.eecs.berkeley.edu/deeprlcourse
Advanced LLM Agents MOOC, Spring 2025 [S] https://rdi.berkeley.edu/adv-llm-agents/sp25 : inference-time techniques (Xinyun Chen); reasoning, memory, planning (Yu Su); open training recipes (Hajishirzi); multimodal agents (Xiong); theorem proving (Welleck); abstraction/discovery (Chaudhuri); safe agents (Song). Partial; Weston lecture not verified.

### 1.9 Raschka
Build an LLM [G] https://github.com/rasbt/LLMs-from-scratch : understanding LLMs; text data (BPE); attention; GPT model; pretraining; finetune for classification; instruction finetune; appendices incl. training-loop extras, LoRA. Bonus: KV cache, GQA, MLA, SWA, MoE, DeltaNet, DSA, KV sharing, DPO.
Build a Reasoning Model [G] https://github.com/rasbt/reasoning-from-scratch : 1 reasoning models; 2 generation with a base LLM (KV cache); 3 EVALUATION/verifier; 4 inference-time scaling; 5 self-refinement; 6 RL (GRPO/RLVR); 7 improving GRPO (metrics, clipping, KL); 8 distillation. 8-part free YouTube companion (code-along).
Key idea: build the verifier for evaluation first; then REUSE it as the reward.

### 1.10 Nathan Lambert, RLHF Book + course (2026)
[G] https://github.com/natolambert/rlhf-book . Chapters: 1 Introduction; 2 Tiny history; 3 Training overview; 4 Instruction FT; 5 Reward modelling; 6 RL; 7 Reasoning & inference-time scaling; 8 Direct alignment; 9 Rejection sampling; 10 Nature of preferences; 11 Preference data; 12 Synthetic data & distillation; 13 Tool use; 14 Over-optimization; 15 Regularization; 16 Evaluation; 17 Character & products.
Course lectures: 0 prereq review; 1 overview; 2 IFT+RM+rejection sampling; 3 RL maths; 4 RL implementation; 5 reasoning; 6 DPO; 7 synthetic data & on-policy distillation; 8 preferences; 9 over-optimization; 10 regularization, "why RL generalizes and SFT forgets"; 11 tool use to agents; 12 evals; 13 character training; plus 3 Q&As and a June-2026 recipe survey.
RECIPE SHIFT (teach/course/conversation-01.md) [G]: 2022-23 SFT->RM->PPO (InstructGPT); 2024 SFT->DPO->RLVR (Tulu 3; the deck credits that paper with coining "RLVR"); 2025 large-scale RL centre stage (R1); 2026 specialist teachers merged by multi-teacher on-policy distillation (MOPD): MiMo-V2-Flash, DeepSeek V4, Nemotron 3 Ultra. Not universal: Kimi K2.5, GLM-5, MAI-Thinking-1 differ.

### 1.11 Hugging Face
LLM course [G] https://github.com/huggingface/course/blob/main/chapters/en/_toctree.yml : 1 transformer models; 2 using; 3 fine-tuning; 4 sharing; 5 datasets; 6 tokenizers; 7 classical tasks; 8 help; 9 demos; 10 dataset curation; 11 fine-tune LLMs (chat templates, SFT, LoRA, eval); 12 reasoning models (RL, R1 aha moment, GRPO, TRL). Quizzes end most chapters.
Ultra-Scale Playbook (2025; 4000+ experiments, up to 512 GPUs) [S] https://huggingface.co/spaces/nanotron/ultrascale-playbook : one GPU first (memory/profiling) [U ordering of start] -> data parallel -> ZeRO -> tensor -> sequence -> context/ring attention -> pipeline -> expert -> 5D summary -> finding best config.
Smol Training Playbook (30 Oct 2025; SmolLM3 3B) [S] https://huggingfacetb-smol-training-playbook.hf.space/ : training compass why->what->how; framework; ablations; architecture; optimiser/hyperparams; data curation; the training marathon; monitoring beyond loss curves; mid-training; post-training; infrastructure. Says papers hide the "2am dataloader debugging" and loss spikes; the team restarted a run after 1T tokens.

### 1.12 "How to Scale Your Model" (Google DeepMind authors)
[G] https://github.com/jax-ml/scaling-book (site https://jax-ml.github.io/scaling-book/): 1 rooflines; 2 TPUs; 3 sharded matrices; 4 transformer maths; 5 parallelise training; 6 train LLaMA 3 on TPUs; 7 inference; 8 serve LLaMA 3; 9 profiling; 10 JAX; 11 conclusions; 12 GPUs. Everything built from three limits: compute, communication, memory.

### 1.13 Others checked
ARENA [G] https://github.com/callummcdougall/ARENA_3.0 : fundamentals; transformer interpretability; RL (bandits, DQN, VPG, PPO, reward hacking in gridworld, RLHF, RLVR with Dr. GRPO, MCTS). Hilton curriculum [G] https://github.com/jacobhilton/deep_learning_curriculum : transformers; scaling laws; training at scale; optimisation; modelling objectives; RL ... (2022).

---
## 2. Ordering: agreement, disagreement, sticking points, gaps

### 2.1 Near-universal [I, from the tables above]
1. Next-token prediction/language modelling before (or as the frame for) the architecture.
2. Attention -> full transformer -> pretraining -> SFT -> RL-type post-training -> reasoning.
3. Resource accounting (FLOPs, memory) precedes systems, scaling and inference (CS336 L2; scaling book ch 4).
4. Policy-gradient basics precede PPO/GRPO.
5. Agents/tools after post-training.

### 2.2 Real disagreements and my recommendation [I]
| Question | Camps | Recommendation |
|---|---|---|
| Tokenization | first: CS336, Raschka, CME295, Deep Dive. Late: Karpathy Z2H (last), LLM101n ch 6, CS224N L14 | Short "text becomes integers" beat early; the full BPE + failure-modes video after the viewer has a working transformer |
| Embeddings vs attention entry | 3b1b: whole pipeline, embedding, unembedding/softmax, THEN attention. Karpathy: bigram -> MLP -> attention as fix | Pipeline first, then bigram/fixed-window as the thing attention repairs |
| RL before or after RLHF | InstructGPT chronology (CS336, CS224N, RLHF book) vs Karpathy Deep Dive (verifiable RL first, RLHF last) | Teach policy gradient on a verifiable toy reward FIRST; then RLHF = "same machine, learned reward"; then RLVR at scale |
| DPO | before PPO (CME295 2026) / after RL and reasoning (RLHF book) | After RLHF objective, as "what if we solve it in closed form" |
| Evaluation | late (CS336 L12, RLHF book ch 16) vs early (Raschka reasoning ch 3) | Split: verifier/exact-match early (reused as reward), full evals arc later |
| Inference | middle (CS336 L10) vs right after generation (Raschka: KV cache ch 2) | KV cache straight after the transformer; serving economics later |
| Scaling laws | after systems (CS336) vs before (Hilton) | Before systems: they motivate why anyone needs thousands of GPUs |
| MoE | with architecture (CS336 L4, CME295 L2) | After FLOP accounting, else no motivation |

### 2.3 What learners get stuck on
No controlled concept inventory for transformers/LLMs was found. Below are practitioner-reported, tagged.
- Q/K/V: key ("do I match?") vs value ("what do I hand over?"); keys come from the current context, not from the whole vocabulary; softmax runs over keys for one query; weights are not explanations; "transformer = attention" ignores the MLP. [S, blogs] https://techingeneral.com/academy/attention/deep-dive , https://blog.prompt20.com/posts/how-transformers-work-attention-explained/
- LLM-RL: "why is my GRPO loss 0 at the start / rising?" (loss value is not the progress metric) [S] https://github.com/huggingface/open-r1/issues/239
- RLHF course Q&A decks record actual questions and author corrections [G] teach/course/qa-01..03.md: is GAE the only way; why switch between J and grad J; gradient sign/ordering; KL is not a distance; why RLVR drops the KL penalty; "is RL just SFT with a regulariser?"; Bradley-Terry derivation had an error. => objective-vs-gradient-vs-surrogate-loss needs its own beat.
- Shapes and indexing: lecture 0 spends its longest passage on "anatomy of one LM training example" and "three masks" [G].
- Illusion of understanding from video: see 3.2.

### 2.4 Coverage of topics in strong visual VIDEO form (search was limited: YouTube blocked; treat "none found" as weak evidence)
| Topic | Found | Verdict |
|---|---|---|
| Attention, embeddings, MLP | 3b1b, Welch, many | Saturated. Compete on completeness (position, residual stream, norm) or a new angle |
| Cross-entropy/entropy | 3b1b 2026 trilogy | Saturated in 2026; reference it, do our own short version |
| Scaling laws | Welch 1 video | Kaplan vs Chinchilla, data wall, compute-optimal: thin |
| GRPO/RLVR basics | Serrano series (PPO, RLHF, DPO, GRPO, KL) [S] https://www.classcentral.com/course/youtube-reinforcement-learning-for-llms-513015 ; Julia Turc GRPO [S] https://archive.org/details/youtube-xT4jxQUl0X8 ; Raschka code-along [G]; Welch book ch 7 [G]; Welch Bitter Lesson video | No longer empty. Continuous geometric arc from policy gradient to R1 with pathologies: open |
| Reward hacking / over-optimisation, GRPO length & difficulty bias, Dr. GRPO, DAPO, async RL, environments | text and slides (RLHF book, CME295 2026), UNIPO tool | Underserved |
| On-policy distillation / MOPD | blog + RLHF course lecture | Very underserved, and is the 2026 recipe |
| Muon/modern optimisers | short videos, interactive (kevmo314) | Underserved; strong geometric fit |
| MoE | Grootendorst text guide; HF explainers | Underserved in animation |
| Parallelism/ZeRO/collectives | playbooks (text) | Very underserved |
| Inference (KV, batching, speculative, quantization) | Welch MLA; Turc quantization [S] https://juliaturc.com/ | Serving system as a whole: underserved |
| Evals, contamination, noise | lectures and text | Very underserved |
| Pretraining data | lectures and text | Very underserved |
| Mid-training, SFT chat template/masks | lectures | Underserved |

---
## 3. What makes the style work

### 3.1 The creators, in their own words
Sanderson FAQ (About page) [G] https://github.com/3b1b/3Blue1Brown.com/blob/main/app/pages/about/About.mdx :
- "Concrete before abstract... Open with the key exercise; don't put it at the end."
- "Never start with definitions": they are "an ending point"; "the best pedagogical order of ideas is often very different from the correct logical order".
- "Topic choice matters way more than production quality" but "get a good microphone".
- "Avoid pointless animations... Every movement on the screen should be deliberate, with an identifiable purpose"; visual and narration must make the same point.
- "Know your genre": student documenting, expert, teacher, journalist imply different pacing.
- Do not try to sync narration inside manim; it is a tool for clips, edit elsewhere.
SoME judging criteria [G] https://www.3blue1brown.com/blog/some1 : Clarity; Motivation (viewer knows why they should care within 30 seconds); Novelty; Memorable (something you remember months later).
Sanderson on Tao's blog, Sept 2026 [S] https://ai-tldr.dev/releases/grant-sanderson-motivated-explanations/ : a "motivated explanation" makes the viewer feel they could have found it; test each new idea: is its origin clear? Also why the question is the right one.
Interview [S] https://digitaleditions.walsworthprintgroup.com/publication/?i=529803&article_id=3201151&view=articleBrowser&ver=html5 (MAA FOCUS 2018): describes videos as an imagined path to discovery.
Welch interview [S] https://aperiodical.com/2025/06/eipi-to-watch-welch-labs/ : pose the most compelling question he can and answer it clearly; mixes overhead hand-drawn/physical graphics with Manim; about one ~20-min video a month.
Welch repo practice [G]: "hacking scripts" (notebooks on REAL models: Llama, GPT-2, DeepSeek weights) precede animation; nearly every AI video animates real computed data. Recurring structure across titles/chapters [I]: strange fact -> tiny model you can see completely (2 parameters, 2-D input) -> same picture on a real LLM -> what is still unknown.

### 3.2 Evidence
- Video length: 6.9M edX sessions; median engagement at most ~6 min whatever the length; advice: segment into <6 min chunks. Rate 48-254 wpm, mean 156; engagement rises (up to 2x) with rate within a length band, authors read it as enthusiasm. Khan-style drawing beats slides. Observational; engagement is not learning. [S] https://dl.acm.org/doi/pdf/10.1145/2556325.2566239 , https://summeracademy.academic.wlu.edu/files/2020/07/Guo-et-al-2014-videos-and-student-engagement.pdf
  Counterpoint: Welch averages ~32 min and gets millions of views, so voluntary narrative viewing differs from MOOCs [I].
- Mayer (median d, 2017 review): temporal contiguity 1.30; redundancy 0.87; spatial contiguity 0.79; modality 0.72; coherence 0.70; segmenting 0.70; signalling 0.46; pre-training 0.46. [S] https://onlinelibrary.wiley.com/doi/10.1111/jcal.12197 . A 2025 meta-analysis of Mayer's own corpus finds much smaller overall g = 0.37, shrinking over time; largest for removing seductive details, modality, personalization, multimedia, sentence-level coherence, self-explanation. [S] https://www.sciencedirect.com/science/article/pii/S1747938X25000673 . Later counts put redundancy near 0.10 [S, blog; unverified].
- Animation vs static: small advantage, d = 0.37 (2007, 76 comparisons), g = 0.226 (2016). Representational animation helps, decorative does not. [S] https://www.researchgate.net/publication/248498154_Instructional_animation_versus_static_pictures_A_meta-analysis , https://www.sciencedirect.com/science/article/abs/pii/S0360131516301336
- Retrieval: testing vs restudy g = 0.50 (159 effects); with feedback 0.73 vs 0.39 without (a second meta-analysis found no feedback difference) [S] https://www.researchgate.net/publication/264988491_The_Effect_of_Testing_Versus_Restudy_on_Retention_A_Meta-Analytic_Review_of_the_Testing_Effect , https://gwern.net/doc/psychology/spaced-repetition/2021-yang.pdf
- Interpolated tests: 21-min statistics video in 4 segments; quizzes between segments cut mind-wandering by about half, tripled note-taking, improved retention; re-study did not. [S] https://www.sciencedaily.com/releases/2013/04/130404122240.htm
- Transformer-specific: CHI 2026 Transformer Explainer study: quiz accuracy 73.3% interactive vs 61.9% video vs 59.5% blog (p = 0.021), yet the video group rated its own understanding as highly as the interactive group. [S] https://arxiv.org/html/2408.04619v2 (n = 90 appeared in one snippet, not reconfirmed; which video was used not verified).
- Misconceptions: polished expository physics video taught little; voicing and correcting the misconception helped. [S] https://thejournal.com/articles/2015/05/05/watching-videos-does-not-necessarily-lead-to-learning.aspx , https://semanticscholar.org/paper/Saying-the-wrong-thing:-improving-learning-with-by-Muller-Bewes/e3da1555ef4d23d130269716b87fa003b316de29
- Expertise reversal: support that helps novices becomes redundant or harmful for the knowledgeable. [S] https://www.researchgate.net/publication/48829036_The_Expertise_Reversal_Effect
- Synthetic voice: 2017 trial: modern TTS engine matched or beat human voice on transfer and credibility was equal; another study still favoured human. [S] https://www.sciencedirect.com/science/article/abs/pii/S0360131517301653 , https://www.researchgate.net/publication/337283411 . Nothing 2024-26 verified.
- Spacing (Cepeda) not verified in this session [U].

### 3.3 Design rules for this series [I, derived from the above]
1. First 30 s: a concrete puzzle or odd real output, never a definition or agenda.
2. One question per video, written in the curriculum as a question; if two are needed, split.
3. Toy you can see whole -> real model, same picture. State the toy explicitly (2-D, 2 parameters, 3 tokens).
4. Animate only change over time or parameter. Hold static for arrangement and comparison. Any motion without a verb in the narration is deleted.
5. No sentences on screen being read aloud. Short labels, placed at the object, appearing on the word.
6. Real data wherever feasible (GPT-2/small Qwen on CPU; own training runs); label illustrative figures "illustration" on screen (3b1b does this for fluffy blue creature: "made up").
7. Segment every 4-7 min with a chapter close and a predict-then-reveal pause; long videos are chains of segments.
8. Each chapter's start: one retrieval question from the previous video and one from 5-10 videos back. Answers in the repo.
9. Pre-train vocabulary: introduce at most ~3 new named things per segment, naming AFTER the picture.
10. Voice the wrong idea ("you might think...") and break it visibly, one planned misconception per video.
11. Do not re-teach known ML (MLE, regularisation, bias-variance): use as anchors. e.g. cross-entropy = MLE, weight decay = ridge, KL penalty = regulariser to a prior, reward model = logistic regression on pairs, baseline = variance reduction, LoRA = low-rank constraint.
12. One persistent visual grammar for all videos: same colour/shape for token, residual stream, query, key, value, logit, reward, policy, reference policy. Same running sentence and same tiny model.
13. Ship a companion per video: 3-6 question quiz + small notebook/interactive (video alone produced false confidence in the CHI study).
14. Calm voice but not slow: ~150-160 wpm, real pauses after reveals [150-160 = study mean/practitioner norm, the "calm" link is judgement].
15. End on the open question that the next video answers.
16. Date-stamp fast-moving claims; keep evergreen mechanism videos separate from "state of the recipe" videos so only the latter need replacing.
17. Fact-check demos numerically; the 3b1b near-orthogonality bug shows how an attractive plot can hide an error.

---
## 4. 25 best "aha" visuals to learn from (credit, do not copy)
Verified = existence/contents seen in repo or search result. Descriptions marked [U] rely on memory.
1. "A fluffy blue creature": adjectives' keys light up a noun's query; delta-E nudges the noun vector. https://www.3blue1brown.com/lessons/attention [G]
2. Embedding directions: woman-man, Italy-Germany+Hitler~Mussolini, and admitting king/queen is imperfect. https://www.3blue1brown.com/lessons/gpt [G]
3. Michael Jordan through the MLP: rows as questions, ReLU as AND gate, columns as facts added. https://www.3blue1brown.com/lessons/mlp [G] (near-orthogonal demo has erratum)
4. Shannon's guessing game/compression ratio as the loss. https://3blue1brown.substack.com/p/reinventing-entropy [S/G]
5. 1-D loss landscape slices of a real Llama vs the "wormhole" opened by many dimensions. https://github.com/stephencwelch/manim_videos/tree/master/_2025/backprop_1 [G names; interpretation partly U]
6. European cities on a map as a tiny softmax classifier learning live, then the same at LLM scale. https://github.com/stephencwelch/manim_videos/tree/master/_2025/backprop_2 [G]
7. Folding a plane until it matches the Baarle border: depth vs width. .../_2025/backprop_3 [G]
8. The line no model crosses: all runs on one log-log plot. https://github.com/stephencwelch/ai_book (6_*.ipynb) [G]
9. Modular addition clock: waves -> circles -> rotation, with hidden progress before the grok. https://arxiv.org/pdf/2301.05217 , https://github.com/WelchLabs/ai_book_vol_2/tree/main/chapters/02-grokking [G/S]
10. Double descent on a plain polynomial: error spikes at interpolation then falls. .../chapters/05-double-descent [G]
11. Deeper net trains worse, then the residual stream fixes it (shattered gradients). .../chapters/01-resnets [G]
12. MLA: real attention patterns and a cache that shrinks 57x. https://archive.org/details/youtube-0VLAoVGf_74 [S]
13. Return landscape next to loss landscape; randomness turns cliffs into slopes. .../chapters/07-reinforcement-learning [G]
14. GRPO arrow flip: below-average trajectories reverse direction once the group mean is subtracted. same URL [G]
15. Diffusion on a 2-D spiral: watch points follow a learned vector field. https://github.com/stephencwelch/ai_book (9_diffusion_spiral_examples.ipynb) [G]
16. Live GPT-2 in the browser: type, zoom, move temperature. https://poloclub.github.io/transformer-explainer/ [G]
17. Walkable 3-D nano-GPT sorting letters, every cell a number; same view scaled to GPT-2/3. https://bbycroft.net/llm (repo https://github.com/bbycroft/llm-viz) [G]
18. Rhyme planning: "rabbit" chosen before the line is written; suppress or inject and the line changes. https://transformer-circuits.pub/2025/attribution-graphs/biology.html [S]
19. Toy superposition: more features than dimensions as sparsity rises (regular polygon geometry [U]). https://www.anthropic.com/research/toy-models-of-superposition [S]
20. Golden Gate Claude: turn one feature up. https://assets.anthropic.com/m/7b1761976975203a/original/Anthropic-Interpretability-info-sheet.pdf [S]
21. Proxy reward keeps rising while gold reward peaks and falls, x-axis KL. https://arxiv.org/abs/2210.10760 [S]
22. CoastRunners boat circling a lagoon for points, ~20% above human score, never finishing. https://openai.com/index/faulty-reward-functions/ [S]
23. Emergence that vanishes when the metric changes. https://arxiv.org/abs/2304.15004 [S]
24. Draft-and-verify text appearing in accepted chunks. https://research.google/blog/looking-back-at-speculative-decoding/ [S; looping video exists, contents U]
25. "You could have designed" RoPE: each encoding fixes the last one's flaw. https://huggingface.co/blog/designing-positional-encoding [S]
Runners-up: factory analogy for compute vs bandwidth https://horace.io/brrr_intro.html [S]; Muon vs AdamW river valley on a 6x6 matrix https://github.com/kevmo314/muon-visualized [G]; UNIPO token-level view of PPO/GRPO/DAPO runs https://github.com/poloclub/unipo , https://arxiv.org/abs/2605.11549 [G/S]; on-policy distillation as a chess coach scoring each move https://www.thinkingmachines.ai/blog/on-policy-distillation/ [S via 36kr]; roofline and systolic-array gifs https://github.com/jax-ml/scaling-book [G]; MoE router and quantization drawings https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-mixture-of-experts , https://newsletter.maartengrootendorst.com/p/a-visual-guide-to-quantization [S]; GPT-2 for $43,000 -> $48 https://github.com/karpathy/nanochat [G]; Karpathy's "sucking supervision through a straw" https://www.dwarkesh.com/p/andrej-karpathy [S].

---
## 5. Known holes in this research
- YouTube, 3blue1brown.com, Stanford, arXiv and HF pages could not be opened; items tagged [S] come from search summaries. No transcripts watched/read, so descriptions of video content come from notebooks, scene names, text versions and titles.
- Welch dates for AlexNet, Scaling, Grokking, ResNets not verified; long-form RL video not confirmed.
- CS25 and Berkeley MOOC lists partial; Ultra-Scale and Smol ToCs from summaries.
- "Underserved" verdicts rest on limited search; do a manual YouTube pass before claiming any "first".
- 3b1b video lengths, Cepeda spacing numbers, and any 2024-26 AI-voice learning study: not verified.
