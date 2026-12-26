# Part 10 · The Modern Engine

GPT-2's design is still recognisable inside today's models, but nearly every part has been rebuilt. The pressure behind all of it is one question: **what fits through the bottleneck?** First we meet the bottleneck, which is running a model for millions of people, and then the redesigns it forced.

---

### 10.1 · Reading Is Fast, Writing Is Slow ⭐
*Concept · Medium · Needs 2.10, 4.4*

**Question.** Why do AI companies charge several times more for output tokens than for input tokens?

**Opening.** A model reads a 300-page book in seconds, then types its reply one word at a time. It's the same network and the same chip.

**What you'll learn**
- Two phases with opposite personalities: reading the prompt (prefill) is limited by calculation, and writing (decode) by memory traffic.
- The number that explains the industry: with a single user, the chip sits idle more than 99% of the time while writing.
- Why the cure is company: hundreds of users can share each trip to memory.
- The other cost, the KV cache, which grows with every token of every conversation.

**Key visual.** Two meters, compute and memory traffic. During reading the first is full. When writing starts, they swap.

**Worked example.** An 8-billion-parameter model on one H100: fetching the weights takes 4.8 ms per token, and the arithmetic takes 0.016 ms.

**Wrong idea to break.** "It types slowly for effect." It types at the speed of memory.

**Try it.** Time prompt processing and generation separately for a small model on your own machine.

**Sources.** Pope et al., [arXiv:2211.05102](https://arxiv.org/abs/2211.05102); [*How to Scale Your Model*](https://jax-ml.github.io/scaling-book/); Erdil, *Inference economics of language models*, [arXiv:2506.04645](https://arxiv.org/abs/2506.04645).

---

### 10.2 · Serving a Million Conversations
*Concept · Medium · Needs 10.1*

**Question.** How do millions of people talk to the same model at once?

**Opening.** A bus that won't leave until it's full, and won't let anyone off until the last passenger reaches their stop. Early systems served language models like that.

**What you'll learn**
- Continuous batching: people get on and off at every stop.
- Paged attention, a 1960s operating-systems idea applied to the KV cache. Before it, most of the reserved memory held nothing useful.
- Prefix caching: when thousands of chats begin with the same instructions, read them only once.
- Why the price of a *fixed* level of ability keeps falling fast, while total bills may still rise.

**Key visual.** Conversations as coloured blocks falling into memory, Tetris-style, with gaps closing as each technique switches on.

**Wrong idea to break.** "My prompt runs by itself on a machine somewhere." It shares every step with strangers' prompts.

**Try it.** Simulate a server with static and continuous batching and compare waiting times.

**Sources.** Yu et al., *Orca* (OSDI 2022); Kwon et al., *vLLM*, [arXiv:2309.06180](https://arxiv.org/abs/2309.06180); Zheng et al., *SGLang*, [arXiv:2312.07104](https://arxiv.org/abs/2312.07104).

---

### 10.3 · Why Reinforcement Learning Became an Engineering Problem
*Concept · Medium · Needs 5.8, 7.3, 10.2 · Helpful: 4.5, 9.5*

**Question.** Why does training a reasoning model leave half the chips idle?

**Opening.** A chart of a GPU cluster in the middle of a run. Most of it is grey: waiting for the longest answer in the batch to finish.

**What you'll learn**
- Two jobs in one system: generating answers and learning from them, each wanting different hardware settings.
- Letting them run out of step, which means learning from slightly stale data. That's the off-policy problem from 5.8, coming back as an engineering trade-off.
- A maddening bug: the same weights give slightly different probabilities in the two halves, and that alone can wreck training.
- Why teams that solve this can simply do more learning.

**Key visual.** A timeline of GPU activity whose grey gaps close as each trick is applied.

**Worked example.** Olmo 3's team raised throughput from 881 to 2,949 tokens per second mostly through systems changes.

**Wrong idea to break.** "The algorithm is the hard part."

**Try it.** Simulate synchronous and asynchronous training with random answer lengths and compare idle time.

**Sources.** Noukhovitch et al., [arXiv:2410.18252](https://arxiv.org/abs/2410.18252); Fu et al., *AReaL*, [arXiv:2505.24298](https://arxiv.org/abs/2505.24298); *PipelineRL*, [arXiv:2509.19128](https://arxiv.org/abs/2509.19128); Olmo 3, [arXiv:2512.13961](https://arxiv.org/abs/2512.13961).

---

### 10.4 · Guess Ahead: Speculative Decoding
*Concept · Short · Needs 10.1*

**Question.** Can a small, weak model make a big one faster without changing its behaviour at all?

**Opening.** A junior writes five words ahead in pencil. The senior checks all five in a glance, inks the good ones and corrects the first mistake. The result is statistically indistinguishable from the senior writing alone.

**What you'll learn**
- Checking several tokens at once costs about the same as writing one.
- The accept-or-reject rule is a close cousin of rejection sampling, with a twist: after a rejection, you redraw from what's *left over* of the big model's distribution. That keeps it exactly intact.
- With greedy decoding the text is identical, word for word. With sampling, the *distribution* is.
- How the speed-up depends on how often the guesses are right.
- Models that draft for themselves by predicting several tokens ahead.

**Key visual.** Grey draft words turning green one by one until one turns red and is overwritten.

**Worked example.** With 80% of guesses accepted and four guesses per step, you get about 3.4 tokens per step.

**Wrong idea to break.** "It must lower quality." It's exact. The catch is that the gains shrink on a busy server, where there's no idle compute to borrow.

**Try it.** Implement the accept rule on two small distributions and confirm that the output matches the target.

**Sources.** Leviathan et al., [arXiv:2211.17192](https://arxiv.org/abs/2211.17192); Chen et al., [arXiv:2302.01318](https://arxiv.org/abs/2302.01318); Gloeckle et al., *Multi-token Prediction*, [arXiv:2404.19737](https://arxiv.org/abs/2404.19737).

---

### 10.5 · Shrinking the Memory: From GQA to MLA ⭐
*Concept · Medium · Needs 2.4, 10.1*

**Question.** How do you give a model a long memory when each token costs megabytes?

**Opening.** We watch a single GPU's memory fill up as one conversation gets longer. The model itself takes a fixed slice. The notes keep growing, and at some point the chat simply dies.

**What you'll learn**
- The arithmetic of the cache: 2 (a key and a value) × layers × heads × head size × tokens × bytes per number.
- Sharing: let groups of query heads use the same keys and values (GQA), or go all the way down to one set.
- Compressing: store one small summary per token and expand it when needed (MLA).
- Why sharing keys and values hurts so little.
- Fashion changes. The lab behind MLA dropped it in a later model, and single-set designs are back.

**Key visual.** One token's cache as a stack of slabs that thins with each design, beside a bar showing one GPU's memory.

**Worked example.** At 80 layers and 131,072 tokens, 64 separate heads need about 344 GB. Eight shared groups need 43 GB.

**Wrong idea to break.** "This is about doing less maths." It's about moving less memory.

**Try it.** Write a cache calculator and fill it in for three published models.

**Sources.** Shazeer, *MQA*, [arXiv:1911.02150](https://arxiv.org/abs/1911.02150); Ainslie et al., *GQA*, [arXiv:2305.13245](https://arxiv.org/abs/2305.13245); DeepSeek-V2, [arXiv:2405.04434](https://arxiv.org/abs/2405.04434).

---

### 10.6 · Looking Selectively: Windows and Sparse Attention
*Concept · Long · Needs 2.8, 10.5*

**Question.** If you had to answer from a million-word archive, would you reread all of it for every word you write?

**Opening.** The attention grid for a million tokens would have a trillion cells. We zoom in, and nearly all of them are close to zero.

**What you'll learn**
- Fixed patterns: look at a recent window, with an occasional full look.
- The strange case of the first token. In one study it soaked up almost half of all attention, because softmax forces every head to look *somewhere*. Cut it from the window and the model falls apart.
- Learned patterns: a cheap scout still glances at every token, and picks which ones deserve real attention.
- Training with sparsity from the beginning rather than adding it afterwards.

**Key visual.** GPT-2's real attention grids, layer by layer, with the first column glowing. Then the same grid as a band, and as a band plus picked columns.

**Worked example.** Selecting 2,048 tokens out of 128,000 means doing *full* attention on about 1/62 of the text for each word. The scout still scans all of it, at a much lower cost.

**Wrong idea to break.** "High attention means importance." Often it means "nothing to do here".

**Try it.** Plot attention to the first token across GPT-2's layers.

**Sources.** Beltagy et al., *Longformer*, [arXiv:2004.05150](https://arxiv.org/abs/2004.05150); Xiao et al., *StreamingLLM*, [arXiv:2309.17453](https://arxiv.org/abs/2309.17453); Yuan et al., *NSA*, [arXiv:2502.11089](https://arxiv.org/abs/2502.11089); DeepSeek-V3.2, [arXiv:2512.02556](https://arxiv.org/abs/2512.02556); Qiu et al., *Gated Attention*, [arXiv:2505.06708](https://arxiv.org/abs/2505.06708).

---

### 10.7 · The Return of the Suitcase: Linear Attention and Mamba
*Concept · Long · Needs 1.7, 2.2, 10.5*

**Question.** What if the fixed-size memory we abandoned in Part 1 was a good idea after all?

**Opening.** Remove the softmax from attention and move one pair of brackets. The cost of a long text drops from quadratic to linear, and staring back at you is a recurrent network.

**What you'll learn**
- The bracket trick: (QKᵀ)V is a huge table, while Q(KᵀV) is a small, fixed-size memory. (It needs a stand-in for softmax, and running sums.)
- The problem: memories pile up on top of each other until they smear together.
- The delta rule: erase before you write. For a statistician this is a treat, because each write is one gradient step on a least-squares problem (the Widrow–Hoff rule). The network fits a small regression inside its own forward pass.
- Mamba and the state-space family, as close relatives rather than another species.
- Why many open labs now mix the two: mostly cheap recurrent layers, with some real attention for exact recall.

**Key visual.** A memory matrix as a heat map, written over and over until it blurs. Then the same sequence with erase-then-write, and it stays sharp.

**Wrong ideas to break.** "Mamba killed the transformer" and "Mamba is dead."

**Try it.** Store random unit-length key–value pairs in a fixed matrix with and without the delta rule, and plot recall against the number of pairs.

**Before scripting.** Whether hybrids fully match full attention is contested. One lab tried them, went back, and later chose a different kind of sparsity.

**Sources.** Katharopoulos et al., [arXiv:2006.16236](https://arxiv.org/abs/2006.16236); Schlag et al., [arXiv:2102.11174](https://arxiv.org/abs/2102.11174); Gu & Dao, *Mamba*, [arXiv:2312.00752](https://arxiv.org/abs/2312.00752); Dao & Gu, *Mamba-2*, [arXiv:2405.21060](https://arxiv.org/abs/2405.21060); Yang et al., *Gated Delta Networks*, [arXiv:2412.06464](https://arxiv.org/abs/2412.06464); *Kimi Linear*, [arXiv:2510.26692](https://arxiv.org/abs/2510.26692).

---

### 10.8 · Filling In the Blanks: Diffusion Language Models
*Concept · Short · Needs 2.13, 10.1*

**Question.** Who says text has to be written from left to right?

**Opening.** A page of blanks. Words appear all over it at once, in the middle, at the end, at the beginning, like a crossword solving itself.

**What you'll learn**
- Generation by unmasking: start fully hidden and reveal many tokens at each step.
- The training is BERT's game with a random share of words hidden.
- The appeal: several tokens per step attacks the bottleneck from 10.1 head-on.
- The price, so far: a loss of quality against left-to-right models of similar size.
- A curiosity: models that know "A is B" but not "B is A", and why generation order matters for that.

**Key visual.** A typewriter and a crossword, racing.

**Wrong idea to break.** "It adds noise to words like image generators do." Most versions simply hide them.

**Try it.** Train a tiny masked model with random hiding rates and generate text in several different orders.

**Sources.** Sahoo et al., [arXiv:2406.07524](https://arxiv.org/abs/2406.07524); Nie et al., *LLaDA*, [arXiv:2502.09992](https://arxiv.org/abs/2502.09992); Arriola et al., *Block Diffusion*, [arXiv:2503.09573](https://arxiv.org/abs/2503.09573); Berglund et al., *The Reversal Curse*, [arXiv:2309.12288](https://arxiv.org/abs/2309.12288).

---

### 10.9 · Using 4% of the Model: Mixture of Experts ⭐
*Concept · Long · Needs 2.6, 4.4*

**Question.** How can a model have a trillion parameters and use only a sliver of them for each word?

**Opening.** One of 2026's largest open models has 2.8 trillion parameters. For any one token it uses about 4% of them.

**What you'll learn**
- Splitting the MLP into many experts, with a small router choosing a few for each token. Knowledge grows while cost per token stays put.
- The rich-get-richer problem: popular experts get more training, become better, and get picked more. Left alone, many experts die.
- Balancing the load, including an elegant fix that works like a thermostat.
- Why recent models use hundreds of small experts rather than eight large ones. One intuition: far more possible combinations.
- What the experts turn out to specialise in.

**Key visual.** A heat map of which expert each token visits, recorded while a small model trains. It collapses to a few bright columns. Switch on the thermostat, and it evens out.

**Worked example.** Choosing 2 of 8 experts gives 28 combinations. Splitting each into two and choosing 4 of 16 gives 1,820, at the same cost.

**Wrong idea to break.** "There's a law expert and a biology expert." Routing happens per token and per layer, and it tracks syntax and fine-grained patterns more than school subjects.

**Try it.** Train a tiny mixture model without balancing, watch it collapse, then add the thermostat.

**Sources.** Shazeer et al., [arXiv:1701.06538](https://arxiv.org/abs/1701.06538); Fedus et al., *Switch Transformers*, [arXiv:2101.03961](https://arxiv.org/abs/2101.03961); Dai et al., *DeepSeekMoE*, [arXiv:2401.06066](https://arxiv.org/abs/2401.06066); Wang et al., [arXiv:2408.15664](https://arxiv.org/abs/2408.15664); Kimi K3, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653).

---

### 10.10 · Rebuilding the River: Beyond Residual Connections
*Concept · Medium · Needs 1.8, 2.5 · Helpful: 7.8*

**Question.** After ten years untouched, why is the simplest part of the network being redesigned?

**Opening.** The residual stream adds up everything every layer ever wrote. By layer 90 that's a crowded river. We've seen this problem before, in 1.7, where a sentence was squeezed into one vector.

**What you'll learn**
- The rhyme that organises this video: a running sum over *layers* has the same weakness as a running state over *time*.
- One answer is several parallel streams that mix, with a constraint so the signal can't blow up.
- Another is to let each layer *look back* at earlier layers. It's Bahdanau's 2014 idea turned on its side.
- A third is to *loop*: run the same layers several times, so that a model can think longer without getting bigger or writing anything down. What does that do to our ability to read its reasoning (7.8)?
- How solid the evidence is: mostly from the labs proposing the changes, although some have shipped them in large models.

**Key visual.** The blue river from 2.5 splitting into braided channels, then beams of attention reaching back down to earlier layers.

**Worked example.** A gain of just 5% per layer becomes almost 19× after 60 layers.

**Wrong idea to break.** "The basic transformer is settled."

**Try it.** Multiply 60 random mixing matrices. Then multiply 60 whose entries are non-negative and whose rows and columns each sum to one, and compare the results.

**Sources.** Zhu et al., *Hyper-Connections*, [arXiv:2409.19606](https://arxiv.org/abs/2409.19606); *mHC*, [arXiv:2512.24880](https://arxiv.org/abs/2512.24880); *Attention Residuals*, [arXiv:2603.15031](https://arxiv.org/abs/2603.15031); [survey of looped transformers](https://www.preprints.org/manuscript/202610.1404) (2026); [Inkling 2 Mini](https://thinkingmachines.ai/news/inkling-2-mini/), an open looped model.

---

### 10.11 · How a Frontier Model Is Built Today ⭐
*Field · Long · Needs 2.9, 3.1, 7.12, 10.5, 10.9 · Helpful: 3.3, 10.6, 10.7, 10.10*

**Question.** If you opened up a model released this month, what would you find?

**Opening.** The specification sheet of a current open model, full of terms that would have been gibberish when this series began. We read it line by line.

**What you'll learn**
- One openly documented recipe, start to finish: data, architecture, optimiser, pretraining, post-training.
- GPT-2 beside it: what survived, what was replaced, what is new.
- How far current models have moved from "attention everywhere". Many keep full attention in only some layers, or in none.
- A lovely return: some recent models include huge look-up tables of n-grams, the idea from the very first video.
- How far open models trail closed ones, and why the answer depends on which ruler you pick.
- What the closed labs don't disclose, and why you should be suspicious of confident claims about it.

**Key visual.** GPT-2's diagram from 2.9, with each part swapped for its modern replacement, one click at a time.

**Wrong idea to break.** "Everyone uses the same recipe now." Recipes differ more than they did in 2025.

**Refresh.** Every 6–9 months. Keep the skeleton and choose a new model.

**Before scripting.** Olmo 3 is the most completely documented. DeepSeek-V4 or Kimi K3 shows scale. Re-check every detail against the original report.

**Sources.** Olmo 3, [arXiv:2512.13961](https://arxiv.org/abs/2512.13961); DeepSeek-V4, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348); Kimi K3, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653); Raschka's [LLM Architecture Gallery](https://sebastianraschka.com/llm-architecture-gallery/).
