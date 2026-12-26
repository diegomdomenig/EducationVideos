# Part 5 · From Text Predictor to Assistant: Learning from a Score

A pretrained model continues documents. It doesn't answer questions. This part turns it into an assistant, then builds reinforcement learning from scratch, one small step at a time. Each step fixes a visible flaw in the one before.

**A deliberate ordering choice.** Historically, learning from human preferences came first. Here we start with rewards that can be *checked*, because that separates two hard questions: *how do you optimise a score?* (this part) and *where does the score come from?* (Part 6).

**Recurring example: Countdown.** Make 22 from the numbers 3, 5 and 7. Each move combines two numbers with +, − or ×. There are 27 equally likely paths through the game and exactly one wins: 5 × 3 = 15, then 15 + 7 = 22. That's small enough to draw the whole tree, and everything in reinforcement learning becomes a rule for thickening its branches.

---

### 5.1 · The Character in the Transcript ⭐
*Concept · Medium · Builds on 1.5, 2.10, 3.6*

**Question.** Where does "the assistant" come from?

**Opening.** We ask a raw base model, "What is the capital of France?" It replies with "What is the capital of Germany? What is the capital of Spain?" It isn't being difficult. It thinks it's writing a quiz.

**What you'll learn**
- A base model continues documents, so the trick is to give it a document in which a helpful assistant speaks next.
- Chat templates: special tokens marking who is speaking and when to stop.
- System prompts are just more text in the same stream.
- "The assistant" is a character the model has learned to write, a view that pays off in Parts 6 and 12.

**Key visual.** A friendly chat window peels away to reveal the raw strip of tokens underneath, with speakers marked by colour.

**Wrong idea to break.** "The model knows who is talking through a separate channel." It's a single stream of tokens, which is also why prompt injection exists (12.2).

**Try it.** Turn an older base model into a passable assistant using only a well-written prompt.

**Before scripting.** Use an older base model for the demo. Recent "base" models have already seen plenty of chat data.

**Sources.** Lin et al., *The Unlocking Spell on Base LLMs*, [arXiv:2312.01552](https://arxiv.org/abs/2312.01552); Ouyang et al., [arXiv:2203.02155](https://arxiv.org/abs/2203.02155).

---

### 5.2 · Showing It How: Supervised Fine-Tuning ⭐
*Concept · Medium · Builds on 5.1*

**Question.** How many examples does it take to teach good manners?

**Opening.** One 2023 paper turned a base model into a convincing assistant with 1,000 carefully chosen examples. Another, days later, showed that imitating a stronger model's answers mostly copies its *style*. Both were right.

**What you'll learn**
- The loss is the same as in pretraining, but only the assistant's words count.
- What fine-tuning mostly does: it selects a behaviour the model already has.
- Style vs capability: raters were impressed by imitation models that had barely improved on harder tests.
- The limits of imitation: it needs demonstrations, and it can only copy.

**Key visual.** A transcript with the user's words greyed out, and learning signals flowing only through the assistant's tokens.

**Wrong idea to break.** "Fine-tuning is how you add knowledge." It's a poor way to add facts and a good way to change behaviour.

**Try it.** Fine-tune a small base model on 200 examples, then on 2,000. Compare its tone, then its arithmetic.

**Sources.** Wei et al., *FLAN*, [arXiv:2109.01652](https://arxiv.org/abs/2109.01652); Zhou et al., *LIMA*, [arXiv:2305.11206](https://arxiv.org/abs/2305.11206); Gudibande et al., *The False Promise of Imitating Proprietary LLMs*, [arXiv:2305.15717](https://arxiv.org/abs/2305.15717).

---

### 5.3 · LoRA: Fine-Tuning on a Budget
*Concept · Short · Builds on 5.2*

**Question.** Do you need to change all seven billion numbers to change a model's behaviour?

**Opening.** Two files. One is a full fine-tuned model of many gigabytes. The other is a few megabytes. They behave almost the same.

**What you'll learn**
- The bet: the *change* to a weight matrix has low rank, even though the matrix itself doesn't.
- Freeze the big matrix and learn a thin outer product beside it.
- When this matches full fine-tuning and when it falls short.
- Why it suits reinforcement learning: each episode carries so little information that a small update may be enough.

**Key visual.** A large frozen heat map with a second layer filling in, one rank at a time.

**Wrong idea to break.** "LoRA compresses the model." The model stays the same size; only the *difference* is small.

**Try it.** Compare ranks 1, 8 and 64 on the task from 5.2.

**Sources.** Hu et al., [arXiv:2106.09685](https://arxiv.org/abs/2106.09685); Biderman et al., *LoRA Learns Less and Forgets Less*, [arXiv:2405.09673](https://arxiv.org/abs/2405.09673); Thinking Machines, *LoRA Without Regret* (2025).

---

### 5.4 · Sample, Check, Keep ⭐
*Concept · Short · Builds on 5.2*

**Question.** How do you learn when nobody can show you the answer, but anyone can check it?

**Opening.** The Countdown puzzle: make 22 from 3, 5 and 7. Our model guesses at random and wins once in 27 tries. We have no worked solutions, only a calculator that says right or wrong.

**What you'll learn**
- The simplest thing that could work: sample many attempts, keep the winners, fine-tune on them, repeat.
- Why this counts as learning beyond imitation: the model improves on its own attempts.
- A hidden hazard: right answers reached by wrong reasoning are kept too.
- What it wastes: every failure is thrown away, and a lucky win counts the same as a solid one.

**Key visual.** The 27-leaf Countdown tree with one golden leaf. Branch thickness shows probability, and winning branches thicken with each round.

**Wrong idea to break.** "Learning needs correct examples." A checker is enough, as long as the model succeeds *sometimes*.

**Try it.** Run this loop on Countdown, starting from the uniform policy.

**Sources.** Zelikman et al., *STaR*, [arXiv:2203.14465](https://arxiv.org/abs/2203.14465); Cobbe et al., [arXiv:2110.14168](https://arxiv.org/abs/2110.14168).

---

### 5.5 · The Policy Gradient, from Scratch ⭐
*Concept · Long · Builds on 5.4*

**Question.** How do you take the gradient of a calculator?

**Opening.** We want to increase the average reward. But the reward comes from a black box: a calculator, a unit test, a person's opinion. You can't differentiate through any of those. So how can gradient ascent possibly work?

**What you'll learn**
- The log-derivative trick, first as a picture and then in full: the derivative moves off the reward and onto the model's own probabilities.
- The result, REINFORCE: *fine-tune on your own samples, weighted by their score*.
- When rewards are 0 or 1, this is exactly "sample, check, keep" done continuously.
- What makes this different from supervised learning: the model generates its own training data, so every update changes what it sees next.
- The three-term update rule, recognisable in the original 1992 paper.

**Key visual.** Each sampled path pulls the policy towards itself with an arrow scaled by its reward. The average of the arrows is the gradient.

**Wrong idea to break.** "Gradients flow through the reward." The reward is only a number that sets how hard to push.

**Try it.** Implement REINFORCE on Countdown in about 40 lines of NumPy and plot the success rate.

**Sources.** Williams, *Simple Statistical Gradient-Following Algorithms* (1992); Sutton & Barto, *Reinforcement Learning*; Lambert, [*RLHF Book*](https://rlhfbook.com).

---

### 5.6 · Better Than Expected: Baselines ⭐
*Concept · Medium · Builds on 5.5*

**Question.** Why does giving *everyone* ten extra points destroy learning?

**Opening.** We add 10 to every Countdown reward. The right answer still scores highest, and nothing about the puzzle has changed. Success after training falls from 99% to 8%.

**What you'll learn**
- What went wrong: the expected gradient is identical, but its variance grew more than a thousandfold.
- The fix: subtract what you expected to get. Now "good" means "better than usual".
- Why this is free: the subtracted term averages to exactly zero. You already know this trick as a control variate.
- The follow-up question that drives the next two videos: expected *according to whom*?

**Key visual.** A swarm of gradient arrows all pointing roughly "up", drowning the signal. Subtract the baseline and they split cleanly into towards and away.

**Wrong idea to break.** "A baseline removes bias." There was none to remove. It reduces variance.

**Try it.** Reproduce the experiment: rewards of 0/1, then 10/11, then 10/11 with a baseline.

**Sources.** Williams (1992); Kool et al., *Buy 4 REINFORCE Samples, Get a Baseline for Free!* (2019); Ahmadian et al., *Back to Basics*, [arXiv:2402.14740](https://arxiv.org/abs/2402.14740).

---

### 5.7 · Which Move Won the Game? Critics and Credit
*Concept · Medium · Builds on 5.6*

**Question.** When a long sequence of choices ends well, which choice deserves the credit?

**Opening.** The winning Countdown path has two moves. The first, 5 × 3, raised the odds of winning from 1 in 27 to 1 in 3. The second finished the job. Shouldn't they get different credit?

**What you'll learn**
- The value of a state: how well things usually go from here.
- Advantage: how much a single move changed that value.
- Learning a **critic** to predict values, and how it speeds things up while adding errors of its own.
- The dial between "trust the critic" and "wait and see" (GAE), as a bias–variance trade-off.
- Two ways to get "what I expected": *predict* it with a critic, or *measure* it by trying the same prompt many times. The second leads to GRPO, and the first returns with agents.

**Key visual.** The Countdown tree with each node coloured by value. Credit is the change in colour along a branch.

**Wrong idea to break.** "LLM training needs the full machinery of reinforcement learning." For single answers you can treat the entire response as one action.

**Try it.** Compute the value of every node in the tree by hand, then train a critic and compare.

**Sources.** Schulman et al., *GAE*, [arXiv:1506.02438](https://arxiv.org/abs/1506.02438); Sutton & Barto.

---

### 5.8 · Small Steps: Importance Ratios and PPO ⭐
*Concept · Long · Builds on 5.6*

**Question.** Can you reuse yesterday's experience to train today's model?

**Opening.** Sampling is expensive, so we take several updates from each batch. It works beautifully, until the policy falls off a cliff and never recovers. In supervised learning the data would still be there. Here, a broken model collects broken data.

**What you'll learn**
- Importance ratios: reweighting old samples so they stand in for new ones.
- Why ratios explode over long texts.
- Trust regions: only believe your data near where it was collected.
- PPO's clip: once an action has been encouraged enough, stop pushing.
- What the clip does *not* do. It doesn't hold the policy close; it only switches off some gradients.

**Key visual.** Two overlapping distributions with samples resized by their weight. As the distributions separate, a single sample swells until it swallows the average.

**Worked example.** If each token is just 1% more likely, a 1,000-token answer is about 21,000 times more likely.

**Wrong idea to break.** "PPO's clip and the KL penalty in RLHF do the same job." The clip says *don't trust old samples*. The penalty, coming in 6.2, says *don't trust the reward*.

**Try it.** Take 1, 4 and 16 updates per batch on Countdown, with and without clipping.

**Sources.** Schulman et al., *TRPO*, [arXiv:1502.05477](https://arxiv.org/abs/1502.05477); Schulman et al., *PPO*, [arXiv:1707.06347](https://arxiv.org/abs/1707.06347).
