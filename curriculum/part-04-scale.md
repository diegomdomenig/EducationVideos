# Part 4 · Scale

The most consequential discovery of modern AI may be a straight line on a log–log plot. This part covers why the line exists, how two labs read it differently, and what it takes to push further along it: thousands of chips, fewer bits and more data than there is.

---

### 4.1 · The Straight Line: Scaling Laws ⭐
*Concept · Long · Needs 1.1, 3.4*

**Question.** If I give you ten times the compute, can you tell me *today* how good the model will be?

**Opening.** We train six small models, each bigger than the last, on the same data, and plot the results. Pause and guess where the seventh will land. Then we train it.

**What you'll learn**
- Subtract a floor that nobody can beat, and what's left of the loss falls as a power law: a straight line on log–log axes.
- The anatomy of the curve: the floor, plus an error from too small a model, plus an error from too little data.
- The budgeting question: with fixed compute, how do you split it between a bigger model and more text?
- The simple arithmetic that lets you estimate a training run on a napkin: compute ≈ 6 × parameters × tokens.
- What the line does *not* say: which abilities you'll get for that loss.

**Our angle.** Welch Labs made a fine video on the line itself. Ours is about *spending*: given a budget, what should you build?

**Key visual.** A row of valleys, one per compute budget, with a dot settling at the bottom of each. Connect the dots and you have the optimal recipe.

**Worked example.** GPT-3 used about 3 × 10²³ operations for 175B parameters and 300B tokens. By the later Chinchilla rule, the same budget would have been better spent on roughly 50B parameters and a trillion tokens.

**Wrong idea to break.** "A power law means runaway progress." Each equal step down in loss costs a *multiple* of the previous compute.

**Try it.** Train six tiny models, fit a power law, and predict the seventh before you train it.

**Sources.** Kaplan et al., [arXiv:2001.08361](https://arxiv.org/abs/2001.08361); Hoffmann et al., [arXiv:2203.15556](https://arxiv.org/abs/2203.15556); Hestness et al. (2017), [arXiv:1712.00409](https://arxiv.org/abs/1712.00409).

---

### 4.2 · Two Labs, One Curve: Kaplan vs Chinchilla
*Paper · Medium · Needs 4.1*

**Question.** How can two careful teams measure the same law and give opposite advice?

**Opening.** In 2020 OpenAI's advice was to build enormous models and stop training early. In 2022 DeepMind trained a model a quarter the size of its own previous giant, on far more text, and it won. Somebody had misread the line. The viewer gets the evidence and picks a suspect.

**What you'll learn**
- What each paper measured, and the generation of oversized models that followed the first.
- The suspects: learning-rate schedule, how parameters were counted, warm-up length, small scale.
- The twist: Chinchilla's own explanation of the disagreement didn't hold up. Later work blamed several small choices.
- The second twist: Chinchilla's fitted curve had impossibly narrow error bars. They would have needed around 600,000 training runs, and it had far fewer.
- The ending: the main conclusion survived, and then the industry moved past the optimum anyway.

**Key visual.** One cloud of training runs with a fitted line. We swap one suspect choice at a time, and the slope swings from one lab's answer towards the other's.

**Reading skill.** Sanity-checking a confidence interval: how much data would you need to be this sure?

**Wrong idea to break.** "Twenty tokens per parameter is a law." Llama 3's own fit pointed to about 41 at its scale.

**Try it.** Refit the published Chinchilla data and bootstrap the intervals yourself.

**Sources.** Kaplan et al., [arXiv:2001.08361](https://arxiv.org/abs/2001.08361); Hoffmann et al., [arXiv:2203.15556](https://arxiv.org/abs/2203.15556); Porian et al., [arXiv:2406.19146](https://arxiv.org/abs/2406.19146); Pearce & Song, [arXiv:2406.12907](https://arxiv.org/abs/2406.12907); Besiroglu et al., [arXiv:2404.10102](https://arxiv.org/abs/2404.10102).

---

### 4.3 · The Mirage: Do Abilities Suddenly Emerge?
*Paper · Short · Needs 4.1*

**Question.** Did the model jump, or did the ruler?

**Opening.** Plot after plot from 2022: performance flat at zero, flat at zero, then a cliff. It looks like a phase transition. Then we change nothing except how answers are scored, and the cliff becomes a gentle slope.

**What you'll learn**
- How an all-or-nothing score turns smooth improvement into a sudden leap.
- The experiment that clinched it: the authors *created* fake emergence in vision models by choosing harsh metrics.
- Why "emergence was debunked" also goes too far. Some thresholds appear even with smooth metrics, and predicting *which* skill arrives next is still hard.

**Key visual.** The same data on two vertical axes, one morphing into the other.

**Worked example.** Getting ten digits all right: 90% accuracy per digit gives 35%, 95% gives 60%, and 99% gives 90%.

**Reading skill.** What does the metric reward?

**Try it.** Score one model's arithmetic by exact match and by digits correct, at four model sizes.

**Sources.** Wei et al., [arXiv:2206.07682](https://arxiv.org/abs/2206.07682); Schaeffer et al., [arXiv:2304.15004](https://arxiv.org/abs/2304.15004); Du et al., [arXiv:2403.15796](https://arxiv.org/abs/2403.15796).

---

### 4.4 · The Chef and the Pantry: Why GPUs Wait ⭐
*Concept · Medium · Needs 2.9*

**Question.** Why can the fastest chip in the world spend most of its time doing nothing?

**Opening.** A world-class chef who can chop a thousand carrots a second, and a pantry door that lets through three. The chef is not the problem.

**What you'll learn**
- Two speeds decide everything: how fast a chip calculates, and how fast it can fetch numbers from memory.
- The ratio that matters, operations per byte fetched, and the roofline plot that turns it into one picture.
- Why matrix multiplication is so well loved: the work grows faster than the data.
- FlashAttention as the perfect example. It does the *same* calculation in an order that visits the pantry far less often, and gives the exact same answer.

**Key visual.** The roofline: a slanted roof (limited by memory) meeting a flat one (limited by compute), with real operations as dots underneath.

**Worked example.** An H100 needs about 295 operations for every byte it loads just to stay busy.

**Wrong idea to break.** "A faster chip means more operations per second." Over 20 years, peak compute grew about 60,000× and memory bandwidth about 100×.

**Try it.** Time a matrix multiplication and a simple vector sum at growing sizes, and draw your own machine's roofline.

**Sources.** Williams et al., *Roofline* (2009); [*How to Scale Your Model*](https://jax-ml.github.io/scaling-book/); Dao et al., *FlashAttention*, [arXiv:2205.14135](https://arxiv.org/abs/2205.14135); Gholami et al., *AI and Memory Wall*, [arXiv:2403.14123](https://arxiv.org/abs/2403.14123); He, [*Making Deep Learning Go Brrrr*](https://horace.io/brrr_intro.html).

---

### 4.5 · One Model, Ten Thousand GPUs
*Concept · Long · Needs 3.2, 4.4*

**Question.** How do you train a model that doesn't fit on any computer?

**Opening.** A 70-billion-parameter model needs about a terabyte of memory during training, for its weights, gradients and optimiser state. The best chip of its day has 80 gigabytes.

**What you'll learn**
- Three ways to cut the work: split the **batch**, split the **matrices**, or split the **layers**.
- What each cut costs in communication. Every choice is a bet on which wire will be busy.
- All-reduce, the ring dance that lets thousands of chips agree on a gradient.
- The key insight behind ZeRO and FSDP: stop storing thousands of identical copies.
- What happens when a chip dies, which at this scale is routine.

**Key visual.** A glowing cube with axes batch, width and depth, sliced three ways, with packets streaming between the pieces.

**Wrong idea to break.** "Twice the GPUs, twice the speed." Communication eats the difference.

**Try it.** Simulate ring all-reduce with plain Python lists and count the messages.

**Sources.** Rajbhandari et al., *ZeRO*, [arXiv:1910.02054](https://arxiv.org/abs/1910.02054); Shoeybi et al., *Megatron-LM*, [arXiv:1909.08053](https://arxiv.org/abs/1909.08053); Huang et al., *GPipe*, [arXiv:1811.06965](https://arxiv.org/abs/1811.06965); Hugging Face, [*Ultra-Scale Playbook*](https://huggingface.co/spaces/nanotron/ultrascale-playbook).

---

### 4.6 · How Far Can You Round a Model?
*Concept · Medium · Needs 4.4*

**Question.** How crudely can you round a model's weights before it stops working?

**Opening.** We round GPT-2's 124 million weights to one of 256 values. It gets slightly worse. Then we try 16 values, and it falls apart. Yet larger models run on 16 values every day. What do they do differently?

**What you'll learn**
- How computers store numbers, and the trade between range and precision.
- Quantisation: 70B parameters at 140 GB, 70 GB and 35 GB.
- Why the simple way fails: one large weight stretches the ruler for all the others. Giving each small group its own ruler helps.
- What practical 4-bit methods add: choosing the roundings so that errors cancel, and protecting the weights that matter most.
- A stranger problem in larger models: about one in a thousand of the *activation* features becomes huge, and has to be handled separately.
- Mixed precision, and where practice has moved: very low precision is now used *during* training, not only afterwards.

**Key visual.** A number line of representable values, dense near zero and sparse far out. One outlier grabs the ruler and stretches it until every other value lands on the same tick.

**Worked example.** GPT-2 small, loss on a sample text: 3.8 at full precision and 4.0 with 256 values. With 16 values it's 8.0 done simply, or 6.3 with a separate ruler for every 32 weights.

**Wrong idea to break.** "Four bits means four times faster." It mostly saves memory traffic, so it helps most when memory is the bottleneck.

**Try it.** Quantise GPT-2 to 8, 6 and 4 bits, with one ruler per matrix and then one per small group.

**Before scripting.** Those losses come from one short text ([`research/toys/gpt2_numpy.py`](../research/toys/gpt2_numpy.py)). Re-run them on a proper dataset. The activation outliers may not show up in a model as small as GPT-2.

**Sources.** Micikevicius et al., [arXiv:1710.03740](https://arxiv.org/abs/1710.03740); Dettmers et al., *LLM.int8()*, [arXiv:2208.07339](https://arxiv.org/abs/2208.07339); Frantar et al., *GPTQ*, [arXiv:2210.17323](https://arxiv.org/abs/2210.17323); Lin et al., *AWQ*, [arXiv:2306.00978](https://arxiv.org/abs/2306.00978); Kumar et al., *Scaling Laws for Precision*, [arXiv:2411.04330](https://arxiv.org/abs/2411.04330).

---

### 4.7 · Running Out of Internet
*Field · Medium · Needs 3.1, 4.1 · Helpful: 4.2*

**Question.** What happens when the recipe says "more text" and there isn't any?

**Opening.** A tank of all the useful public text ever written, estimated at around 300 trillion tokens. Next to it, the training sets of successive models, each one taller than the last.

**What you'll learn**
- The story of LLaMA (2023): deliberately train a *smaller* model for far too long, because you train it once and run it billions of times. Releasing the weights set off the open-model movement.
- Ways to stretch data: repeat it a few times, rephrase it, or generate it.
- Model collapse, and when it applies: when synthetic text *replaces* real text over generations. Mixing some in often helps.
- What a run costs, why the famous "$6 million" figure covers only a final run, and where the rest of the money goes.

**Key visual.** The reservoir and the rising towers, then an iceberg: the final training run above water, with years of experiments below.

**Wrong idea to break.** "Synthetic data poisons models." It depends on whether it's added or substituted.

**Try it.** Simulate collapse with a simple density estimator: retrain on its own samples, with and without keeping the original data.

**Refresh.** Yearly. The data-stock estimate, the training-set sizes and the costs are swappable. The ideas in the middle are stable.

**Before scripting.** The text-stock estimate has a very wide interval, about 100 to 1,000 trillion. Check for a newer one.

**Sources.** Touvron et al., *LLaMA*, [arXiv:2302.13971](https://arxiv.org/abs/2302.13971); Villalobos et al., [arXiv:2211.04325](https://arxiv.org/abs/2211.04325); Sardana et al., [arXiv:2401.00448](https://arxiv.org/abs/2401.00448); Muennighoff et al., [arXiv:2305.16264](https://arxiv.org/abs/2305.16264); Shumailov et al. (*Nature*, 2024); Gerstgrasser et al., [arXiv:2404.01413](https://arxiv.org/abs/2404.01413); DeepSeek-V3, [arXiv:2412.19437](https://arxiv.org/abs/2412.19437); Cottier et al., [arXiv:2405.21015](https://arxiv.org/abs/2405.21015).
