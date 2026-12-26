# Part 3 · Pretraining: Learning from the Internet

We have an architecture and it knows nothing. This part covers what it reads, how it learns from it, and the surprising thing that happens when it has read enough: it starts doing tasks that nobody trained it for. Along the way we train a small model of our own, **Pocket**.

---

### 3.1 · What the Internet Looks Like to a Model ⭐
*Concept · Medium · Needs 1.1, 2.11*

**Question.** What does a model really read, and who decides?

**Opening.** Ten random pages from a web crawl, unfiltered. Spam, menus, broken markup, a product listing, one good paragraph. "Trained on the internet" suddenly sounds less impressive.

**What you'll learn**
- The pipeline: crawl → extract text → filter by language → judge quality → remove duplicates → mix.
- Quality filters are themselves small models with a taste, inherited from whatever examples they were given.
- Duplicates: one 61-word sentence appeared more than 60,000 times in a widely used dataset.
- How such choices are tested: train a small model on each version and compare. Data work is an experimental science.
- The final stretch, now often called mid-training: a small, high-quality diet of maths, code and instructions before post-training starts.

**Key visual.** A wall of thousands of page tiles. Each filter dims some of them, until only a small fraction still glows.

**Wrong idea to break.** "More cleaning is always better." The FineWeb team found that removing duplicates across the *whole* collection made models worse.

**Try it.** Hand-label 50 pages from a public web sample as keep or drop, then compare with the published quality score.

**Sources.** Penedo et al., *FineWeb*, [arXiv:2406.17557](https://arxiv.org/abs/2406.17557); Li et al., *DataComp-LM*, [arXiv:2406.11794](https://arxiv.org/abs/2406.11794); Lee et al., *Deduplicating Training Data*, [arXiv:2107.06499](https://arxiv.org/abs/2107.06499); Olmo 3, [arXiv:2512.13961](https://arxiv.org/abs/2512.13961).

---

### 3.2 · Rolling Downhill: From SGD to AdamW ⭐
*Concept · Medium · Needs 1.2, 2.9*

**Question.** Plain gradient descent works for everything you've met so far. Why does it struggle on language?

**Opening.** The same small transformer, trained twice. Adam pulls ahead of plain gradient descent early and stays there. For years the standard explanation was noisy gradients. Then somebody removed the noise, and the gap was still there.

**What you'll learn**
- Every optimiser answers the same question, "which way is downhill per unit distance?", and they differ in how they measure distance.
- Momentum as a running average of directions, and Adam as a separate step size for each parameter.
- A leading explanation, still debated: Zipf's law. Rare words get tiny, infrequent gradients and barely learn without per-parameter steps.
- Why weight decay and L2 regularisation are the same for SGD but *not* for Adam. That difference is the W in AdamW.
- A short aside: Adam's original convergence proof was wrong, and it became one of the most used algorithms in science anyway.

**Key visual.** Loss split by word frequency. Under SGD the rare-word curve lies almost flat; under Adam it falls with the rest.

**Try it.** Train a small model with both optimisers and plot the loss separately for common and rare tokens.

**Sources.** Kingma & Ba, [arXiv:1412.6980](https://arxiv.org/abs/1412.6980); Loshchilov & Hutter, [arXiv:1711.05101](https://arxiv.org/abs/1711.05101); Kunstner et al., [arXiv:2304.13960](https://arxiv.org/abs/2304.13960) and [arXiv:2402.19449](https://arxiv.org/abs/2402.19449); Reddi et al., [arXiv:1904.09237](https://arxiv.org/abs/1904.09237).

---

### 3.3 · Muon: Treating a Matrix Like a Matrix
*Concept · Medium · Needs 3.2*

**Question.** Adam sees a weight matrix as a long list of separate numbers. What if you respected its shape?

**Opening.** Hobbyists were racing to train a GPT-2-level model as fast as possible. In 2024 an optimiser described in a blog post broke the record. Less than two years later, several of the largest open models were trained with it.

**What you'll learn**
- What a gradient matrix usually looks like: a few directions dominate and the rest are barely visible.
- Muon's idea: keep the directions but even out their strengths, so quiet directions also get to learn.
- The singular value decomposition as the right picture, and the fast approximation used in practice.
- What it's used for: the hidden weight matrices. Other parameters usually stay on AdamW.
- How strong the evidence is: reported gains range from about 10% to 2×, and depend on how carefully the AdamW baseline was tuned.

**Key visual.** A unit circle that a gradient matrix squashes into a thin needle. Muon rounds it back towards a circle.

**Worked example.** Singular values of 100, 1 and 0.1 all become roughly 1.

**Wrong idea to break.** "Muon is simply twice as fast." That's one lab's result. Careful comparisons elsewhere found less.

**Try it.** Implement the update with a plain SVD and compare it with AdamW on a small model, tuning both fairly.

**Sources.** Jordan et al., [*Muon*](https://kellerjordan.github.io/posts/muon/) (2024); Liu et al., *Muon is Scalable*, [arXiv:2502.16982](https://arxiv.org/abs/2502.16982); Bernstein & Newhouse, *Old Optimizer, New Norm*, [arXiv:2409.20325](https://arxiv.org/abs/2409.20325); Wen et al., *Fantastic Pretraining Optimizers*, [arXiv:2509.02046](https://arxiv.org/abs/2509.02046).

---

### 3.4 · Conducting a Training Run: Meet Pocket ⭐
*Concept · Long · Needs 2.9, 3.1, 3.2 · Helpful: 2.7*

**Question.** What does it take to turn random numbers into a language model?

**Opening.** Two logbooks. One is from Meta's OPT-175B: hardware failures, loss explosions, restart after restart. The other is ours. Today we train **Pocket**, a small model that will stay with us for the rest of the series.

**What you'll learn**
- The whole run, start to finish: data, model size, budget, loss curve, and Pocket's writing at ten checkpoints, from noise to letters to words to sentences.
- Learning-rate schedules: why you warm up, why you usually cool down, and why the cooling is now being questioned.
- Batch size as a signal-to-noise problem. Averaging helps until the noise is smaller than the signal, and after that the returns shrink. Predicting where that happens for a language model is still hard.
- Loss spikes: some known causes, common fixes, and an honest "we don't fully know".
- Tuning on a small model and carrying the settings over to a big one.

**Key visual.** Pocket's loss curve with its own writing beside it, improving as the curve falls. Then the same curve at three learning rates: too slow, right, exploding.

**Worked example.** Llama 3's training was interrupted 419 times in 54 days, about once every three hours.

**Wrong idea to break.** "Spikes come from bad data." Documented causes include the optimiser's own statistics lagging behind and attention scores growing out of control.

**Try it.** Make a small run diverge on purpose, then rescue it in three different ways.

**Before scripting.** Decide Pocket's size first. It must be cheap to train, run on a laptop, and be capable enough to answer *some* Countdown puzzles after 5.2. Test this before scripting any part that relies on it.

**Sources.** McCandlish et al., [arXiv:1812.06162](https://arxiv.org/abs/1812.06162); Wortsman et al., [arXiv:2309.14322](https://arxiv.org/abs/2309.14322); Zhang et al., *OPT*, [arXiv:2205.01068](https://arxiv.org/abs/2205.01068); Llama 3, [arXiv:2407.21783](https://arxiv.org/abs/2407.21783); Yang et al., *Tensor Programs V* (hyperparameter transfer), [arXiv:2203.03466](https://arxiv.org/abs/2203.03466).

---

### 3.5 · Three Papers and a Bet: GPT-1, GPT-2, GPT-3 ⭐
*Paper · Long · Needs 2.9 · Helpful: 2.13*

**Question.** When did anyone realise that predicting the next word might be *enough*?

**Opening.** In 2017, a model trained only to predict the next character of Amazon reviews turned out to have a single unit that tracked whether a review was happy or angry. Nobody had asked for that.

**What you'll learn**
- GPT-1 (2018): predict first, then *fine-tune*, meaning continue training on a small labelled task. And a plot most people overlooked, showing it slowly improving at tasks *without* that second step.
- GPT-2 (2019): drop the fine-tuning entirely. Most scores were poor. The bet was on the slope.
- GPT-3 (2020): put the task and a few examples in the prompt, and make the model a hundred times bigger.
- The flaw they disclosed: a bug meant some test questions were never removed from the training data.
- What this turned models into: something you fine-tune, then something you prompt, then something you talk to, and now something that acts.

**Key visual.** One accuracy chart extended across three papers. Each time, the viewer predicts where the line goes next.

**Reading skill.** Separating a demo from a claim, and asking what would have proved the claim wrong.

**Wrong idea to break.** "OpenAI said GPT-2 was too dangerous to release." It withheld the full model at first, citing concerns about misuse, then released it in stages over 2019. "Too dangerous" was the press's phrase.

**Try it.** Give GPT-2 and a modern base model the same few-shot prompt and compare.

**Sources.** [GPT-1](https://openai.com/index/language-unsupervised/) (2018); GPT-2 (2019), as in 2.9; Brown et al., *GPT-3*, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165); Radford et al., *sentiment neuron*, [arXiv:1704.01444](https://arxiv.org/abs/1704.01444); four-step framing from Stanford CS336.

---

### 3.6 · Learning Without Learning: In-Context Learning ⭐
*Concept · Medium · Needs 3.5 · Helpful: 2.14*

**Question.** How can a model pick up a new task from three examples when not one of its weights changes?

**Opening.** We show a model movie reviews with every label flipped: great films marked "negative". Small models ignore us and answer sensibly. Large ones follow our nonsense rule faithfully. Which one is smarter?

**What you'll learn**
- What the prompt does: it changes the *activations*, never the weights.
- Examples do two jobs. They show which known task you mean, and, increasingly with scale, they teach a new mapping.
- Function vectors: a task can be lifted out of one prompt as a direction and dropped into another.
- The claim that in-context learning *is* gradient descent: shown in simplified settings, unproven for real language models.

**Key visual.** Real activations from an open model, projected to two dimensions, sliding towards a "task" region as examples are added one by one. Accuracy climbs beside them, and a counter of changed weights stays at zero.

**Worked example.** GPT-3 on three-digit addition: 34% with no examples, 66% with one, 80% with a few.

**Wrong idea to break.** "The model is training on my examples." Close the window and nothing remains.

**Try it.** Test a small and a large open model on flipped labels and plot who obeys.

**Sources.** Brown et al., [arXiv:2005.14165](https://arxiv.org/abs/2005.14165); Min et al., [arXiv:2202.12837](https://arxiv.org/abs/2202.12837); Wei et al., [arXiv:2303.03846](https://arxiv.org/abs/2303.03846); Todd et al., *Function Vectors*, [arXiv:2310.15213](https://arxiv.org/abs/2310.15213); Shen et al., [arXiv:2310.08540](https://arxiv.org/abs/2310.08540).

---

### 3.7 · Why Doesn't It Just Memorise? ⭐
*Concept · Long · Needs 1.1, 3.1*

**Question.** Classical statistics says a model this big should overfit hopelessly. Why doesn't it?

**Opening.** We fit a regression and keep adding features. Test error falls, then explodes when the number of features matches the number of data points, just as the textbook promised. We keep going. It comes back *down*.

**What you'll learn**
- Double descent in plain linear regression. At the peak only one, wild, solution fits the data. Beyond it there are many, and the fitting procedure picks a gentle one.
- Why the bias–variance decomposition is still correct, and which popular picture of it is wrong.
- Why this is *not* the main story for LLMs: they see far more tokens than they have parameters, mostly just once.
- What gets memorised: average text hardly at all, heavily repeated text almost word for word.

**Our angle.** Welch Labs has covered double descent superbly. Our half of the story is what comes after: why it isn't the main story for LLMs, and what they really do memorise.

**Key visual.** A curve wriggling through data points, thrashing at the critical moment, then relaxing as it gains freedom. Later, a chart of how often a passage was repeated in training against how much of it can be recited.

**Worked example.** At an estimated 3.6 bits per parameter, a 405-billion-parameter model has under 0.1 bits per training token. Yet Llama 3.1 70B can reproduce one very widely copied novel almost verbatim.

**Wrong ideas to break.** "It's just a database of its training data" and "it stores none of its training data." Both are wrong.

**Try it.** Reproduce double descent in 15 lines of NumPy with minimum-norm least squares.

**Before scripting.** The peak's height varies a lot between random seeds, so average over many. Use ordered features so that the second descent is clearly visible. The 3.6-bit figure is extrapolated from small models.

**Sources.** Belkin et al., [arXiv:1812.11118](https://arxiv.org/abs/1812.11118); Nakkiran et al., [arXiv:1912.02292](https://arxiv.org/abs/1912.02292); Schaeffer et al., [arXiv:2303.14151](https://arxiv.org/abs/2303.14151); Morris et al., [arXiv:2505.24832](https://arxiv.org/abs/2505.24832); Cooper et al., [arXiv:2505.12546](https://arxiv.org/abs/2505.12546).
