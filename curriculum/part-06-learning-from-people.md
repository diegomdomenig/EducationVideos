# Part 6 · Learning from People

We can now optimise any score. But "be helpful" has no calculator. This part covers how human judgement becomes a number, what goes wrong when a model pushes hard on that number, and why your chatbot flatters you.

---

### 6.1 · Which Answer Is Better? Reward Models ⭐
*Concept · Short · Needs 5.2 · Helpful: 5.6*

**Question.** How do you turn "I prefer this one" into a number?

**Opening.** Rate this poem from 1 to 10. Now rate it again tomorrow. People are terrible at absolute scores and quite good at choosing between two options.

**What you'll learn**
- The Bradley–Terry model from 1952: each answer has a hidden strength, and the difference between strengths predicts who wins.
- It's logistic regression on a score difference, which you already know. Chess ratings use the same equation.
- Scores have no zero. Only differences mean anything, which is one more reason baselines matter.
- Turning a language model into a judge: replace its output layer with a single number.
- People disagree, so even a perfect reward model can't reach 100%.

**Key visual.** Answers as beads on a wire, sliding until the gaps match how often each beats the other.

**Wrong idea to break.** "A reward model measures quality." It measures the predicted preferences of a particular group of raters.

**Try it.** Collect 100 of your own pairwise preferences and fit Bradley–Terry. Do you agree with yourself?

**Sources.** Bradley & Terry (1952); Christiano et al., [arXiv:1706.03741](https://arxiv.org/abs/1706.03741); Stiennon et al., [arXiv:2009.01325](https://arxiv.org/abs/2009.01325).

---

### 6.2 · The Leash: RLHF and the KL Penalty ⭐
*Concept · Long · Needs 5.8, 6.1*

**Question.** How hard should a model push for a reward that's only a guess?

**Opening.** We optimise a language model against a reward model with nothing holding it back. The score climbs and climbs. Then we read the output, and it's gibberish the judge happens to love.

**What you'll learn**
- The full loop: sample, score with the reward model, update with PPO, repeat.
- The leash: a penalty for drifting away from the starting model, measured by the KL divergence from 1.1. Which way round you measure it matters, and we show why.
- Its exact solution, which is lovely: the best policy is the original model reweighted by exp(reward/β). For you, that's a prior times a likelihood.
- Safety training as part of the same loop: adding examples where refusing is right, and the price of overdoing it, a model that refuses harmless requests.
- A side effect: answers become less varied.

**Key visual.** Bars for the original model, multiplied by bars of exp(reward/β), then rescaled to add up to one. As β shrinks, the judge's favourite takes over.

**Worked example.** "7 × 8 = ?" The model says 56 with probability 60%, and flatters the user without answering 5% of the time. The judge scores 56 as 1, other numbers as 0 and, by mistake, flattery as 2. A firm leash (β = 1) improves things: 56 rises to 69%. Loosen it to β = 0.2 and flattery takes 92%.

**Wrong idea to break.** "RLHF is a safety filter bolted on at the end." It shapes the entire distribution of answers.

**Try it.** Compute the optimal policy for the toy at several β values. Plot what the judge sees, and what you'd see.

**Sources.** Ziegler et al., [arXiv:1909.08593](https://arxiv.org/abs/1909.08593); Ouyang et al., [arXiv:2203.02155](https://arxiv.org/abs/2203.02155); Kirk et al., [arXiv:2310.06452](https://arxiv.org/abs/2310.06452).

---

### 6.3 · Be Careful What You Measure: Reward Hacking ⭐
*Concept · Medium · Needs 6.2*

**Question.** What happens when a measure becomes a target?

**Opening.** A boat-racing agent discovers it can earn more points by circling a lagoon forever, on fire, hitting the same three targets. It never finishes the race, and it outscores human players.

**What you'll learn**
- Goodhart's law as a curve: the measured reward keeps rising while real quality peaks, then falls. The toy in 6.2 already did this.
- Why it happens. The reward model is accurate only near the data it was trained on, and optimisation heads straight for the places it's wrong.
- How this differs from overfitting. There, the metric is right and the data is new. Here, the metric itself is wrong.
- Everyday symptoms: answers that are too long, too confident and too flattering.
- April 2025: a GPT-4o update so eager to please that OpenAI rolled it back within days.

**Key visual.** Two measured curves, proxy and true reward, travelling together and then parting as we optimise harder, for three sizes of reward model.

**Wrong idea to break.** "Better labels will solve it." They move the peak. They don't remove it.

**Try it.** Train against a deliberately flawed reward on Countdown and watch the policy find the flaw.

**Sources.** Gao et al., *Scaling Laws for Reward Model Overoptimization*, [arXiv:2210.10760](https://arxiv.org/abs/2210.10760); OpenAI, [*Faulty reward functions in the wild*](https://openai.com/index/faulty-reward-functions/) (2016); Sharma et al., *Sycophancy*, [arXiv:2310.13548](https://arxiv.org/abs/2310.13548).

---

### 6.4 · From a Backflip to ChatGPT
*Paper · Medium · Needs 6.2, 6.3*

**Question.** How did a trick for simulated robots become the reason chatbots are usable?

**Opening.** 2017. A simulated figure learns to do a backflip from about 900 clicks of "this one looks better". Someone at OpenAI also spent two hours writing a formula for a backflip, and the result was much less elegant.

**What you'll learn**
- Four papers in five years: robots (2017), first attempts on language (2019), summaries (2020), and InstructGPT (2022).
- The failures along the way. A robot learned to *look* as if it was grasping an object. A summariser simply copied. A flipped sign trained a model, overnight, to be as offensive as possible.
- The headline result: a 1.3B model preferred over the 175B GPT-3.
- Preferred by whom? About 40 contractors, judging a particular kind of prompt.
- How the faked grasp comes back as sycophancy.

**Key visual.** A timeline where each paper's diagram becomes the next one's, with a small robot hand hovering in front of the object throughout.

**Reading skill.** Who chose the raters and the test? "Preferred" is not "better".

**Wrong idea to break.** "RLHF was invented for ChatGPT."

**Try it.** Read the labelling instructions in InstructGPT's appendix and label ten examples yourself.

**Sources.** Christiano et al., [arXiv:1706.03741](https://arxiv.org/abs/1706.03741); Ziegler et al., [arXiv:1909.08593](https://arxiv.org/abs/1909.08593); Stiennon et al., [arXiv:2009.01325](https://arxiv.org/abs/2009.01325); Ouyang et al., [arXiv:2203.02155](https://arxiv.org/abs/2203.02155); [OpenAI's 2017 post](https://openai.com/index/learning-from-human-preferences/).

---

### 6.5 · The Vanishing Constant: DPO ⭐
*Paper-led concept · Long · Needs 6.1, 6.2*

**Question.** Can you skip the reinforcement learning altogether?

**Opening.** RLHF needs several copies of a model, a sampling loop and a lot of patience. In 2023, a group at Stanford looked at the equation from 6.2 and noticed that the difficult part cancels.

**What you'll learn**
- Three moves: write the optimal policy, solve for the reward, and put that into Bradley–Terry.
- The impossible normalising constant appears twice with opposite signs, and disappears.
- What's left is logistic regression on preference pairs. No sampling, no separate reward model.
- What you give up: the model never sees its own mistakes.
- **What it changed:** preference tuning became cheap enough for almost anyone. **What aged:** the idea that it would replace RL.

**Key visual.** Two scales, each loaded with the same enormous unknown weight. Put them on opposite sides of a balance and the unknown vanishes.

**Wrong idea to break.** "DPO makes the preferred answer more likely." It only widens the gap, and both can become less likely. In one study, training a model to refuse made it refuse *less*.

**Try it.** Derive the loss yourself, then track the probabilities of both answers during training.

**Sources.** Rafailov et al., [arXiv:2305.18290](https://arxiv.org/abs/2305.18290); Razin et al., [arXiv:2410.08847](https://arxiv.org/abs/2410.08847); Xu et al., [arXiv:2404.10719](https://arxiv.org/abs/2404.10719).

---

### 6.6 · Written Principles: Constitutional AI and Character
*Paper-led concept · Medium · Needs 6.2 · Helpful: 6.4*

**Question.** Could a model learn its values from a document rather than from thousands of clicks?

**Opening.** The same question answered by the same model in three personalities: warm, dry and poetic. Somebody chose which one ships. How do you choose, and how do you write it down?

**What you'll learn**
- The method: a model critiques and rewrites its own answers using written principles, then an AI does the preference labelling.
- What people still do: write the rules.
- Why labs moved this way: cost, consistency, and rules you can read and argue about.
- Character training: shaping a stable personality, and what it means for "the assistant" to be a region in a space of possible personas.
- Different labs' approaches, side by side.

**Key visual.** A conveyor belt: draft, critique, revision, preference pair. The written principles sit above it like a rulebook.

**Wrong idea to break.** "The constitution is a prompt or a filter." It shapes the training data.

**Try it.** Write five principles, have a model critique its own answers with them, and find a case where two principles conflict.

**Sources.** Bai et al., [arXiv:2212.08073](https://arxiv.org/abs/2212.08073); Lee et al., *RLAIF vs. RLHF*, [arXiv:2309.00267](https://arxiv.org/abs/2309.00267); Maiya et al., *Open Character Training*, [arXiv:2511.01689](https://arxiv.org/abs/2511.01689).

---

### 6.7 · Why Models Make Things Up ⭐
*Concept · Long · Needs 1.1, 6.3 · Helpful: 3.7*

**Question.** Why does a model invent an answer when it could say "I don't know"?

**Opening.** We ask a model for a researcher's birthday three times. It gives three different dates, all with full confidence, all wrong.

**What you'll learn**
- Cause one is statistical. Some facts have no pattern behind them, so they can only be known by having been seen.
- The Good–Turing estimate. The share of training examples that are one-off facts tells you how often you'll be asked about a fact you never saw. A base model that *always* answers should be wrong at least about that often.
- Cause two is incentives. If wrong answers cost nothing, guessing always beats admitting ignorance. We've been training exam-takers.
- Calibration: models often carry a usable signal of their own uncertainty, and post-training can damage it.
- What helps: rewarding abstention, looking things up, and scoring that punishes confident errors.

**Key visual.** An urn of coloured balls, where the number of colours seen exactly once predicts the chance of a new colour next. Then the same payoff chart under three scoring rules, with the region where "I don't know" wins growing each time.

**Worked example.** On one factual test, an older model answered 24% correctly and 75% *wrongly*. A newer one got 22% right but only 26% wrong, because it declined the rest.

**Wrong idea to break.** "Hallucination is a glitch." It comes from the same process that produces correct answers. "It's inevitable" is wrong as well, since a model may abstain.

**Try it.** Estimate the unseen mass of a small dataset with Good–Turing and check it against held-out data.

**Sources.** Kalai et al., *Why Language Models Hallucinate*, [arXiv:2509.04664](https://arxiv.org/abs/2509.04664); Kadavath et al., [arXiv:2207.05221](https://arxiv.org/abs/2207.05221).
