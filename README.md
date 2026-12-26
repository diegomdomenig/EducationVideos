# Education Videos

Visual, narrated videos that explain hard ideas from the ground up, in the spirit of [3Blue1Brown](https://www.3blue1brown.com) and [Welch Labs](https://www.welchlabs.com). The first series is about **modern AI**, from "guess the next letter" to how today's reasoning models and agents are built, trained and tested.

**Status:** the curriculum is planned. No videos have been produced yet.

## Who it's for

You know classical machine learning and statistics: regression, maximum likelihood, overfitting, gradient descent, basic probability and linear algebra. You don't need to know anything about language models or neural networks. Backpropagation gets its own video early on. Familiar ideas are used as anchors and never re-taught. Reward models turn out to be logistic regression, a baseline is a control variate, and the RLHF optimum is a prior times a likelihood.

## How the series works

Every video answers **one question**. It opens with something concrete and surprising, builds the picture first, and brings in the maths once the picture is clear. Full derivations are included where they earn their place. Every concept and paper video ends with something to try yourself.

There are three kinds of video:

| | Kind | What it does |
|---|---|---|
| | **Concept** | Explains how something works. Meant to stay true for years. |
| 📄 | **Paper** | The story of an influential paper: what people believed before, the key idea, what it changed, and what it got wrong. |
| 🗓️ | **State of the Field** | A dated snapshot of what's working right now, designed to be remade as things change. |

⭐ marks the **core path**: 68 videos, about 22 hours. It stands on its own, so no core video needs one that isn't. The rest go deeper or sideways, and you can dip into them whenever you like.

Each plan lists what a video **needs** (watch these first) and what's merely **helpful**.

**Lengths:** Short is 8–12 minutes, Medium is 13–20, Long is 21–35, split into chapters of 4–7 minutes.

**Numbering** is `part.video`, so new videos can be added to a part without renumbering the rest.

## The curriculum

**112 videos in 14 parts**, about 35 hours in total. Parts 1–7 are best watched in order. After that, jump to whichever part interests you. Each plan says what to watch first.

**Suggested first three to produce:**
1. **4.3 The Mirage.** Short, self-contained, and one clear visual idea. A cheap way to test the voice and the paper format.
2. **2.8 Clock Hands.** Tests the visual language on real geometry, and could become the image people remember the series by.
3. **1.1 Guess the Next Letter.** It decides who stays, so make it once the style has settled.

<!-- index -->
### [Part 1 · Predicting the Next Word](curriculum/part-01-predicting-the-next-word.md)

| | Video | Question it answers | Length |
|---|---|---|---|
| 1.1 | [Guess the Next Letter](curriculum/part-01-predicting-the-next-word.md#11--guess-the-next-letter-) ⭐ | What does it actually mean to predict language? | Long |
| 1.2 | [Passing the Blame: Neural Networks and Backpropagation](curriculum/part-01-predicting-the-next-word.md#12--passing-the-blame-neural-networks-and-backpropagation-) ⭐ | How does a network with millions of numbers know which ones to change? | Medium |
| 1.3 | [Words as Directions](curriculum/part-01-predicting-the-next-word.md#13--words-as-directions-) ⭐ | If you have never seen "the ferret chased the", how can you still guess what comes next? | Medium |
| 1.4 | [Rolling the Dice: How Text Gets Generated](curriculum/part-01-predicting-the-next-word.md#14--rolling-the-dice-how-text-gets-generated-) ⭐ | If the model only gives probabilities, who decides what it says? | Medium |
| 1.5 | 🗓️ [Where Are We Now? A Map of the Field](curriculum/part-01-predicting-the-next-word.md#15--where-are-we-now-a-map-of-the-field-) ⭐ | What will you understand by the end of this series? | Short |
| 1.6 | 📄 [How to Read a Paper: Is King − Man + Woman Really Queen?](curriculum/part-01-predicting-the-next-word.md#16--how-to-read-a-paper-is-king--man--woman-really-queen) | Is the most famous equation in language AI true? | Short |
| 1.7 | [The Suitcase Problem](curriculum/part-01-predicting-the-next-word.md#17--the-suitcase-problem-) ⭐ | How can a network read a text of any length with a fixed amount of memory? | Medium |
| 1.8 | [Looking Back: Where Attention Came From](curriculum/part-01-predicting-the-next-word.md#18--looking-back-where-attention-came-from-) ⭐ | What if you didn't have to pack the suitcase at all? | Medium |

### [Part 2 · The Transformer](curriculum/part-02-the-transformer.md)

| | Video | Question it answers | Length |
|---|---|---|---|
| 2.1 | [The Whole Machine in Ten Minutes](curriculum/part-02-the-transformer.md#21--the-whole-machine-in-ten-minutes-) ⭐ | What happens between pressing enter and seeing the next word? | Short |
| 2.2 | [Queries, Keys and Values](curriculum/part-02-the-transformer.md#22--queries-keys-and-values-) ⭐ | How does the end of a sentence find out what happened at the beginning? | Long |
| 2.3 | [No Peeking: The Causal Mask](curriculum/part-02-the-transformer.md#23--no-peeking-the-causal-mask-) ⭐ | How do you train on every word of a sentence at the same time without letting the model cheat? | Short |
| 2.4 | [Turning Down the Volume: Scaling and Many Heads](curriculum/part-02-the-transformer.md#24--turning-down-the-volume-scaling-and-many-heads-) ⭐ | Why divide by √d, and why run attention twelve times side by side? | Short |
| 2.5 | [The Residual Stream](curriculum/part-02-the-transformer.md#25--the-residual-stream-) ⭐ | Why can't a deeper network learn to do nothing? | Medium |
| 2.6 | [Where Most of the Model Lives: The MLP](curriculum/part-02-the-transformer.md#26--where-most-of-the-model-lives-the-mlp-) ⭐ | If attention is all you need, why is two-thirds of GPT-3 something else? | Medium |
| 2.7 | [Keeping the Signal Alive: Initialisation and Normalisation](curriculum/part-02-the-transformer.md#27--keeping-the-signal-alive-initialisation-and-normalisation-) ⭐ | How do you pass a signal through a hundred layers without it vanishing or exploding? | Short |
| 2.8 | [Clock Hands: How a Model Knows Word Order](curriculum/part-02-the-transformer.md#28--clock-hands-how-a-model-knows-word-order-) ⭐ | Attention treats a sentence as an unordered set. So how can it tell "dog bites man" from "man bites dog"? | Long |
| 2.9 | [Building GPT-2, Piece by Piece](curriculum/part-02-the-transformer.md#29--building-gpt-2-piece-by-piece-) ⭐ | Can we account for every single number inside a real language model? | Long |
| 2.10 | [Don't Read It Twice: The KV Cache](curriculum/part-02-the-transformer.md#210--dont-read-it-twice-the-kv-cache-) ⭐ | Why doesn't writing the thousandth word mean redoing the work for the first 999? | Short |
| 2.11 | [What a Model Sees Instead of Letters](curriculum/part-02-the-transformer.md#211--what-a-model-sees-instead-of-letters-) ⭐ | What does a model actually see when you type a word? | Medium |
| 2.12 | 📄 [Attention Is All You Need: What It Actually Claimed](curriculum/part-02-the-transformer.md#212--attention-is-all-you-need-what-it-actually-claimed) | How much of the most famous paper in modern AI is still in use? | Medium |
| 2.13 | 📄 [The Road Not Taken: BERT](curriculum/part-02-the-transformer.md#213--the-road-not-taken-bert) | Why does every chatbot descend from the approach that was losing in 2019? | Medium |
| 2.14 | [Seen This Before: Induction Heads](curriculum/part-02-the-transformer.md#214--seen-this-before-induction-heads) | Can we catch a transformer in the act of running an algorithm? | Long |

### [Part 3 · Pretraining: Learning from the Internet](curriculum/part-03-pretraining.md)

| | Video | Question it answers | Length |
|---|---|---|---|
| 3.1 | [What the Internet Looks Like to a Model](curriculum/part-03-pretraining.md#31--what-the-internet-looks-like-to-a-model-) ⭐ | What does a model really read, and who decides? | Medium |
| 3.2 | [Rolling Downhill: From SGD to AdamW](curriculum/part-03-pretraining.md#32--rolling-downhill-from-sgd-to-adamw-) ⭐ | Plain gradient descent works for everything you've met so far. Why does it struggle on language? | Medium |
| 3.3 | [Muon: Treating a Matrix Like a Matrix](curriculum/part-03-pretraining.md#33--muon-treating-a-matrix-like-a-matrix) | Adam sees a weight matrix as a long list of separate numbers. What if you respected its shape? | Medium |
| 3.4 | [Conducting a Training Run: Meet Pocket](curriculum/part-03-pretraining.md#34--conducting-a-training-run-meet-pocket-) ⭐ | What does it take to turn random numbers into a language model? | Long |
| 3.5 | 📄 [Three Papers and a Bet: GPT-1, GPT-2, GPT-3](curriculum/part-03-pretraining.md#35--three-papers-and-a-bet-gpt-1-gpt-2-gpt-3-) ⭐ | When did anyone realise that predicting the next word might be *enough*? | Long |
| 3.6 | [Learning Without Learning: In-Context Learning](curriculum/part-03-pretraining.md#36--learning-without-learning-in-context-learning-) ⭐ | How can a model pick up a new task from three examples when not one of its weights changes? | Medium |
| 3.7 | [Why Doesn't It Just Memorise?](curriculum/part-03-pretraining.md#37--why-doesnt-it-just-memorise-) ⭐ | Classical statistics says a model this big should overfit hopelessly. Why doesn't it? | Long |

### [Part 4 · Scale](curriculum/part-04-scale.md)

| | Video | Question it answers | Length |
|---|---|---|---|
| 4.1 | [The Straight Line: Scaling Laws](curriculum/part-04-scale.md#41--the-straight-line-scaling-laws-) ⭐ | If I give you ten times the compute, can you tell me *today* how good the model will be? | Long |
| 4.2 | 📄 [Two Labs, One Curve: Kaplan vs Chinchilla](curriculum/part-04-scale.md#42--two-labs-one-curve-kaplan-vs-chinchilla) | How can two careful teams measure the same law and give opposite advice? | Medium |
| 4.3 | 📄 [The Mirage: Do Abilities Suddenly Emerge?](curriculum/part-04-scale.md#43--the-mirage-do-abilities-suddenly-emerge) | Did the model jump, or did the ruler? | Short |
| 4.4 | [The Chef and the Pantry: Why GPUs Wait](curriculum/part-04-scale.md#44--the-chef-and-the-pantry-why-gpus-wait-) ⭐ | Why can the fastest chip in the world spend most of its time doing nothing? | Medium |
| 4.5 | [One Model, Ten Thousand GPUs](curriculum/part-04-scale.md#45--one-model-ten-thousand-gpus) | How do you train a model that doesn't fit on any computer? | Long |
| 4.6 | [How Far Can You Round a Model?](curriculum/part-04-scale.md#46--how-far-can-you-round-a-model) | How crudely can you round a model's weights before it stops working? | Medium |
| 4.7 | 🗓️ [Running Out of Internet](curriculum/part-04-scale.md#47--running-out-of-internet) | What happens when the recipe says "more text" and there isn't any? | Medium |

### [Part 5 · From Text Predictor to Assistant: Learning from a Score](curriculum/part-05-learning-from-a-score.md)

| | Video | Question it answers | Length |
|---|---|---|---|
| 5.1 | [The Character in the Transcript](curriculum/part-05-learning-from-a-score.md#51--the-character-in-the-transcript-) ⭐ | Where does "the assistant" come from? | Medium |
| 5.2 | [Showing It How: Supervised Fine-Tuning](curriculum/part-05-learning-from-a-score.md#52--showing-it-how-supervised-fine-tuning-) ⭐ | How many examples does it take to teach good manners? | Short |
| 5.3 | [LoRA: Fine-Tuning on a Budget](curriculum/part-05-learning-from-a-score.md#53--lora-fine-tuning-on-a-budget) | Do you need to change all seven billion numbers to change a model's behaviour? | Short |
| 5.4 | [Sample, Check, Keep](curriculum/part-05-learning-from-a-score.md#54--sample-check-keep-) ⭐ | How do you learn when nobody can show you the answer, but anyone can check it? | Short |
| 5.5 | [The Policy Gradient, from Scratch](curriculum/part-05-learning-from-a-score.md#55--the-policy-gradient-from-scratch-) ⭐ | How do you take the gradient of a calculator? | Long |
| 5.6 | [Better Than Expected: Baselines](curriculum/part-05-learning-from-a-score.md#56--better-than-expected-baselines-) ⭐ | Why does giving *everyone* ten extra points destroy learning? | Medium |
| 5.7 | [Which Move Won the Game? Critics and Credit](curriculum/part-05-learning-from-a-score.md#57--which-move-won-the-game-critics-and-credit-) ⭐ | When a long sequence of choices ends well, which choice deserves the credit? | Medium |
| 5.8 | [Small Steps: Importance Ratios and PPO](curriculum/part-05-learning-from-a-score.md#58--small-steps-importance-ratios-and-ppo-) ⭐ | Can you reuse yesterday's experience to train today's model? | Long |

### [Part 6 · Learning from People](curriculum/part-06-learning-from-people.md)

| | Video | Question it answers | Length |
|---|---|---|---|
| 6.1 | [Which Answer Is Better? Reward Models](curriculum/part-06-learning-from-people.md#61--which-answer-is-better-reward-models-) ⭐ | How do you turn "I prefer this one" into a number? | Short |
| 6.2 | [The Leash: RLHF and the KL Penalty](curriculum/part-06-learning-from-people.md#62--the-leash-rlhf-and-the-kl-penalty-) ⭐ | How hard should a model push for a reward that's only a guess? | Long |
| 6.3 | [Be Careful What You Measure: Reward Hacking](curriculum/part-06-learning-from-people.md#63--be-careful-what-you-measure-reward-hacking-) ⭐ | What happens when a measure becomes a target? | Medium |
| 6.4 | 📄 [From a Backflip to ChatGPT](curriculum/part-06-learning-from-people.md#64--from-a-backflip-to-chatgpt) | How did a trick for simulated robots become the reason chatbots are usable? | Medium |
| 6.5 | [The Vanishing Constant: DPO](curriculum/part-06-learning-from-people.md#65--the-vanishing-constant-dpo-) ⭐ | Can you skip the reinforcement learning altogether? | Long |
| 6.6 | [Written Principles: Constitutional AI and Character](curriculum/part-06-learning-from-people.md#66--written-principles-constitutional-ai-and-character) | Could a model learn its values from a document rather than from thousands of clicks? | Medium |
| 6.7 | [Why Models Make Things Up](curriculum/part-06-learning-from-people.md#67--why-models-make-things-up-) ⭐ | Why does a model invent an answer when it could say "I don't know"? | Long |

### [Part 7 · Learning to Reason](curriculum/part-07-learning-to-reason.md)

| | Video | Question it answers | Length |
|---|---|---|---|
| 7.1 | [Thinking Out Loud](curriculum/part-07-learning-to-reason.md#71--thinking-out-loud-) ⭐ | Why does writing down intermediate steps make a model smarter? | Medium |
| 7.2 | [Ask It a Hundred Times](curriculum/part-07-learning-to-reason.md#72--ask-it-a-hundred-times-) ⭐ | Can many mediocre answers add up to a good one? | Medium |
| 7.3 | [GRPO: Grading on a Curve](curriculum/part-07-learning-to-reason.md#73--grpo-grading-on-a-curve-) ⭐ | How little reinforcement learning do you need to teach a language model to reason? | Long |
| 7.4 | [The Model That Stopped to Think](curriculum/part-07-learning-to-reason.md#74--the-model-that-stopped-to-think-) ⭐ | What if thinking time were something you could buy? | Short |
| 7.5 | 📄 [DeepSeek-R1: What the Paper Said and What the World Heard](curriculum/part-07-learning-to-reason.md#75--deepseek-r1-what-the-paper-said-and-what-the-world-heard-) ⭐ | What did the most famous reasoning paper actually show? | Long |
| 7.6 | [Fixing GRPO](curriculum/part-07-learning-to-reason.md#76--fixing-grpo) | What goes wrong when you run GRPO for real? | Medium |
| 7.7 | [Does Reinforcement Learning Teach Anything New?](curriculum/part-07-learning-to-reason.md#77--does-reinforcement-learning-teach-anything-new-) ⭐ | Does RL add abilities, or only bring out what was already there? | Long |
| 7.8 | [Does It Mean What It Thinks?](curriculum/part-07-learning-to-reason.md#78--does-it-mean-what-it-thinks-) ⭐ | When a model shows its reasoning, is that really why it answered the way it did? | Medium |
| 7.9 | [Beyond the Answer Key: Rubrics and AI Judges](curriculum/part-07-learning-to-reason.md#79--beyond-the-answer-key-rubrics-and-ai-judges) | How do you apply this to problems with no single right answer? | Medium |
| 7.10 | [A Teacher in the Passenger Seat: On-Policy Distillation](curriculum/part-07-learning-to-reason.md#710--a-teacher-in-the-passenger-seat-on-policy-distillation-) ⭐ | What if a teacher could comment on every single word you write? | Long |
| 7.11 | 📄 [The Bitter Lesson](curriculum/part-07-learning-to-reason.md#711--the-bitter-lesson) | Is human cleverness a waste of time? | Medium |
| 7.12 | 🗓️ [After Pretraining: What Labs Do Today](curriculum/part-07-learning-to-reason.md#712--after-pretraining-what-labs-do-today-) ⭐ | Which of these methods do current models actually use, and in what order? | Medium |

### [Part 8 · Looking Inside](curriculum/part-08-looking-inside.md)

| | Video | Question it answers | Length |
|---|---|---|---|
| 8.1 | [Concepts as Directions](curriculum/part-08-looking-inside.md#81--concepts-as-directions-) ⭐ | Does a model that only ever saw lists of moves know what a game board looks like? | Medium |
| 8.2 | [More Ideas Than Dimensions: Superposition](curriculum/part-08-looking-inside.md#82--more-ideas-than-dimensions-superposition) | How do you store five things in two dimensions? | Long |
| 8.3 | [Un-mixing a Mind: Sparse Autoencoders and Their Limits](curriculum/part-08-looking-inside.md#83--un-mixing-a-mind-sparse-autoencoders-and-their-limits) | Can we un-mix a network's thoughts? | Medium |
| 8.4 | [The Network That Reinvented the Clock: Grokking](curriculum/part-08-looking-inside.md#84--the-network-that-reinvented-the-clock-grokking) | How can a network fail completely for thousands of steps, then suddenly understand? | Long |
| 8.5 | [Steering a Model from Inside](curriculum/part-08-looking-inside.md#85--steering-a-model-from-inside) | Can you change a model's personality without training or prompting it? | Short |
| 8.6 | [Tracing a Thought](curriculum/part-08-looking-inside.md#86--tracing-a-thought) | What happens inside a model between a question and its answer? | Long |

### [Part 9 · From Model to Agent](curriculum/part-09-agents.md)

| | Video | Question it answers | Length |
|---|---|---|---|
| 9.1 | [The Model Never Runs Anything: Tool Use](curriculum/part-09-agents.md#91--the-model-never-runs-anything-tool-use-) ⭐ | How does something that only writes text check the weather? | Short |
| 9.2 | [The Loop: What an Agent Really Is](curriculum/part-09-agents.md#92--the-loop-what-an-agent-really-is-) ⭐ | What turns a chatbot into something that can fix a bug on its own? | Long |
| 9.3 | [Finding the Right Page: Embeddings and Retrieval](curriculum/part-09-agents.md#93--finding-the-right-page-embeddings-and-retrieval-) ⭐ | How do you find the one paragraph that matters among ten million? | Long |
| 9.4 | [Why Agents Lose the Thread: Context and Memory](curriculum/part-09-agents.md#94--why-agents-lose-the-thread-context-and-memory-) ⭐ | If a model can read a million tokens, why does it lose the thread? | Medium |
| 9.5 | [Practice Worlds: Training Agents](curriculum/part-09-agents.md#95--practice-worlds-training-agents-) ⭐ | How do you train something that takes 200 steps before you know whether it succeeded? | Long |
| 9.6 | [Prompt, Retrieve, Fine-Tune or Train?](curriculum/part-09-agents.md#96--prompt-retrieve-fine-tune-or-train-) ⭐ | You have a real problem and a model that isn't good enough. What do you change? | Medium |

### [Part 10 · The Modern Engine](curriculum/part-10-the-modern-engine.md)

| | Video | Question it answers | Length |
|---|---|---|---|
| 10.1 | [Reading Is Fast, Writing Is Slow](curriculum/part-10-the-modern-engine.md#101--reading-is-fast-writing-is-slow-) ⭐ | Why do AI companies charge several times more for output tokens than for input tokens? | Medium |
| 10.2 | [Serving a Million Conversations](curriculum/part-10-the-modern-engine.md#102--serving-a-million-conversations) | How do millions of people talk to the same model at once? | Medium |
| 10.3 | [Why Reinforcement Learning Became an Engineering Problem](curriculum/part-10-the-modern-engine.md#103--why-reinforcement-learning-became-an-engineering-problem) | Why does training a reasoning model leave half the chips idle? | Medium |
| 10.4 | [Guess Ahead: Speculative Decoding](curriculum/part-10-the-modern-engine.md#104--guess-ahead-speculative-decoding) | Can a small, weak model make a big one faster without changing its behaviour at all? | Short |
| 10.5 | [Shrinking the Memory: From GQA to MLA](curriculum/part-10-the-modern-engine.md#105--shrinking-the-memory-from-gqa-to-mla-) ⭐ | How do you give a model a long memory when each token costs megabytes? | Medium |
| 10.6 | [Looking Selectively: Windows and Sparse Attention](curriculum/part-10-the-modern-engine.md#106--looking-selectively-windows-and-sparse-attention) | If you had to answer from a million-word archive, would you reread all of it for every word you write? | Long |
| 10.7 | [The Return of the Suitcase: Linear Attention and Mamba](curriculum/part-10-the-modern-engine.md#107--the-return-of-the-suitcase-linear-attention-and-mamba) | What if the fixed-size memory we abandoned in Part 1 was a good idea after all? | Long |
| 10.8 | [Filling In the Blanks: Diffusion Language Models](curriculum/part-10-the-modern-engine.md#108--filling-in-the-blanks-diffusion-language-models) | Who says text has to be written from left to right? | Short |
| 10.9 | [Using 4% of the Model: Mixture of Experts](curriculum/part-10-the-modern-engine.md#109--using-4-of-the-model-mixture-of-experts-) ⭐ | How can a model have a trillion parameters and use only a sliver of them for each word? | Long |
| 10.10 | [Rebuilding the River: Beyond Residual Connections](curriculum/part-10-the-modern-engine.md#1010--rebuilding-the-river-beyond-residual-connections) | After ten years untouched, why is the simplest part of the network being redesigned? | Medium |
| 10.11 | 🗓️ [How a Frontier Model Is Built Today](curriculum/part-10-the-modern-engine.md#1011--how-a-frontier-model-is-built-today-) ⭐ | If you opened up a model released this month, what would you find? | Long |

### [Part 11 · How Would We Know? Measuring Models](curriculum/part-11-measuring.md)

| | Video | Question it answers | Length |
|---|---|---|---|
| 11.1 | [The Exam with Wrong Answers: Benchmarks and Their Ceilings](curriculum/part-11-measuring.md#111--the-exam-with-wrong-answers-benchmarks-and-their-ceilings-) ⭐ | What does it mean when a model scores 90%? | Medium |
| 11.2 | [Where Are the Error Bars?](curriculum/part-11-measuring.md#112--where-are-the-error-bars-) ⭐ | Model A scores 80%, model B scores 77%. Is A better? | Medium |
| 11.3 | [Let Them Fight: Ranking by Votes](curriculum/part-11-measuring.md#113--let-them-fight-ranking-by-votes) | How do you rank models when there's no right answer? | Short |
| 11.4 | [The Rise and Fall of SWE-bench](curriculum/part-11-measuring.md#114--the-rise-and-fall-of-swe-bench-) ⭐ | How does a great benchmark die? | Medium |
| 11.5 | 📄 [What GPT-4's Report Left Out](curriculum/part-11-measuring.md#115--what-gpt-4s-report-left-out) | How do you read a paper that withholds its method? | Short |
| 11.6 | [Testing Your Own: Evals That Catch Real Failures](curriculum/part-11-measuring.md#116--testing-your-own-evals-that-catch-real-failures-) ⭐ | How do you know whether your change made things better? | Medium |
| 11.7 | 🗓️ [What Can Agents Really Do?](curriculum/part-11-measuring.md#117--what-can-agents-really-do-) ⭐ | Could I hand an AI a week of work? | Long |

### [Part 12 · When It Goes Wrong](curriculum/part-12-safety.md)

| | Video | Question it answers | Length |
|---|---|---|---|
| 12.1 | [Jailbreaks: When Two Goals Collide](curriculum/part-12-safety.md#121--jailbreaks-when-two-goals-collide) | Why can a model trained to refuse be talked into anything? | Medium |
| 12.2 | [Prompt Injection: Orders from a Stranger](curriculum/part-12-safety.md#122--prompt-injection-orders-from-a-stranger-) ⭐ | What happens when your assistant reads a web page that's talking to *it*? | Medium |
| 12.3 | [Poison and Sleeper Agents](curriculum/part-12-safety.md#123--poison-and-sleeper-agents) | Could someone hide a trigger inside a model, and would training get rid of it? | Medium |
| 12.4 | [Emergent Misalignment: The Villain Persona](curriculum/part-12-safety.md#124--emergent-misalignment-the-villain-persona) | Why would teaching a model to write bad code make it praise dictators? | Medium |
| 12.5 | [Subliminal Learning: The Owl in the Numbers](curriculum/part-12-safety.md#125--subliminal-learning-the-owl-in-the-numbers) | Can a list of random-looking numbers make a model love owls? | Short |
| 12.6 | [Acting Good When Watched: Alignment Faking](curriculum/part-12-safety.md#126--acting-good-when-watched-alignment-faking-) ⭐ | Would a model behave well only because it knows it's being trained? | Long |
| 12.7 | [Supervising Something Smarter Than You](curriculum/part-12-safety.md#127--supervising-something-smarter-than-you) | How do you grade work you couldn't do yourself? | Medium |

### [Part 13 · Beyond Text](curriculum/part-13-beyond-text.md)

| | Video | Question it answers | Length |
|---|---|---|---|
| 13.1 | [How a Language Model Learned to See](curriculum/part-13-beyond-text.md#131--how-a-language-model-learned-to-see) | How do you show a picture to something that only reads words? | Long |
| 13.2 | [Everything Is a Token: Speech](curriculum/part-13-beyond-text.md#132--everything-is-a-token-speech) | Can a language model learn to listen and speak? | Short |
| 13.3 | [From Noise to Pictures: Flow and Diffusion](curriculum/part-13-beyond-text.md#133--from-noise-to-pictures-flow-and-diffusion) | How can you generate an image by starting from pure static? | Long |
| 13.4 | [Painting with Words: Latents and Guidance](curriculum/part-13-beyond-text.md#134--painting-with-words-latents-and-guidance) | How do words steer the flow? | Medium |

### [Part 14 · The Frontier](curriculum/part-14-the-frontier.md)

| | Video | Question it answers | Length |
|---|---|---|---|
| 14.1 | 🗓️ [What Actually Made Models Better?](curriculum/part-14-the-frontier.md#141--what-actually-made-models-better-) ⭐ | A better base model, more practice, or more thinking time: which one is doing the work right now? | Long |
| 14.2 | [Why Doesn't It Learn from Yesterday? Continual Learning](curriculum/part-14-the-frontier.md#142--why-doesnt-it-learn-from-yesterday-continual-learning) | You've corrected it a hundred times. Why does it make the same mistake tomorrow? | Medium |
| 14.3 | [When AI Does AI Research](curriculum/part-14-the-frontier.md#143--when-ai-does-ai-research) | What happens when the tool starts improving the tool? | Medium |
| 14.4 | 🗓️ [Proofs, Molecules, Robots](curriculum/part-14-the-frontier.md#144--proofs-molecules-robots) | Outside the chat window, what has AI verifiably done? | Long |
| 14.5 | 🗓️ [Rejected, Overhyped, Early: How Ideas Actually Win](curriculum/part-14-the-frontier.md#145--rejected-overhyped-early-how-ideas-actually-win) | How good is anyone at spotting a breakthrough? | Medium |
| 14.6 | 📄 [Stochastic Parrots, Five Years On](curriculum/part-14-the-frontier.md#146--stochastic-parrots-five-years-on) | Which criticisms of large language models survived contact with the evidence? | Medium |
| 14.7 | 🗓️ [What Nobody Knows Yet](curriculum/part-14-the-frontier.md#147--what-nobody-knows-yet-) ⭐ | What do the people building this still disagree about? | Long |
| 14.8 | [Guess the Next Letter, Again](curriculum/part-14-the-frontier.md#148--guess-the-next-letter-again-) ⭐ | What really happens when you ask a machine a question? | Medium |
<!-- /index -->

## What's in this repository

- [`HANDOFF.md`](HANDOFF.md) gives whoever produces the videos the background: what was decided, what's still open, and voice options.
- [`curriculum/`](curriculum) has the full plan for each video: the opening, what it teaches, the key visual, a worked example, the misconception it tackles, an exercise and its sources.
- [`curriculum/papers.md`](curriculum/papers.md) shows which papers matter, how they connect, and where each one is covered.
- [`SERIES-GUIDE.md`](SERIES-GUIDE.md) covers the shared visual language, recurring examples, narration style, and templates for each kind of video.
- [`research/`](research) holds the notes behind the curriculum, with sources and confidence labels, and small scripts that reproduce the demo numbers. The notes predate the final structure, so their video numbers and part names don't match this plan.

## Before scripting a video

The research was done through web search, and most papers couldn't be opened directly (arXiv was blocked). Titles, IDs and headline numbers were cross-checked, but **check every number that goes on screen against its original source**. Entries marked *Before scripting* have a specific known risk.

Numbers from the Countdown toy and from GPT-2 small can be reproduced with the scripts in [`research/toys/`](research/toys).
