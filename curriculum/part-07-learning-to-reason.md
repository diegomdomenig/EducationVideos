# Part 7 · Learning to Reason

What happens when a model may write before it answers, and gets rewarded only for being right? This is the story of RLVR, reinforcement learning with verifiable rewards. It covers the algorithms, the paper that made it famous, and the argument about what it really does.

---

### 7.1 · Thinking Out Loud ⭐
*Paper-led concept · Medium · Builds on 2.8, 3.6*

**Question.** Why does writing down intermediate steps make a model smarter?

**Opening.** The same model, the same maths problem. Asked for just the answer, it fails. Allowed to write first, it succeeds. We added no knowledge at all.

**What you'll learn**
- Chain-of-thought prompting: eight worked examples took one large model from about 18% to 57% on school maths problems.
- The reason, straight from the architecture: a fixed number of layers means a fixed amount of serial computation per token. Writing tokens buys more steps and a scratchpad.
- Why some problems need this and others don't.
- **What it changed:** it became the raw material for reasoning models. **What aged:** the magic phrase. Modern models do this without being asked.

**Key visual.** The network as a tower of fixed height. A hard problem needs a taller one, so the model lays towers end to end, each passing a note to the next.

**Wrong idea to break.** "The written steps *are* the reasoning." They help the model compute, but whether they truthfully report it is a separate question (7.7).

**Try it.** Measure a small model's accuracy on multi-digit addition with and without written steps, as the numbers grow.

**Sources.** Wei et al., [arXiv:2201.11903](https://arxiv.org/abs/2201.11903); Kojima et al., [arXiv:2205.11916](https://arxiv.org/abs/2205.11916).

---

### 7.2 · Ask It a Hundred Times: Test-Time Compute ⭐
*Concept · Long · Builds on 5.4, 7.1*

**Question.** Can you trade thinking time for a bigger model?

**Opening.** A model that's right only 40% of the time. Ask it 40 times and take a vote: 99%. How can a crowd of mediocre answers be nearly perfect?

**What you'll learn**
- Why voting works: right answers agree with each other, while wrong ones scatter. And when it fails: when the mistakes agree too.
- *Coverage* (was the right answer ever produced?) vs *accuracy* (can you pick it out?).
- Verifiers, including models that grade every step, and why that promising road was mostly set aside for maths.
- September 2024: OpenAI's o1 shows accuracy rising steadily with the logarithm of thinking time.
- Overthinking: one reasoning model spent about 20 times as many tokens as a standard model on "2 + 3". Effort dials are the current answer.

**Key visual.** Dots of sampled answers clustering on a wheel. The correct cluster grows into a spike while the errors stay spread thin.

**Wrong idea to break.** "More thinking is always better." Gains are logarithmic, costs are linear, and easy questions can get worse.

**Try it.** Plot accuracy against number of votes for a small model, and find a question where voting makes it *more* confidently wrong.

**Sources.** Wang et al., *Self-Consistency*, [arXiv:2203.11171](https://arxiv.org/abs/2203.11171); Snell et al., [arXiv:2408.03314](https://arxiv.org/abs/2408.03314); Brown et al., *Large Language Monkeys*, [arXiv:2407.21787](https://arxiv.org/abs/2407.21787); Lightman et al., [arXiv:2305.20050](https://arxiv.org/abs/2305.20050); Chen et al., [arXiv:2412.21187](https://arxiv.org/abs/2412.21187).

---

### 7.3 · GRPO: Grading on a Curve ⭐
*Concept · Long · Builds on 5.6, 5.8, 7.1*

**Question.** What's the simplest reinforcement learning that can teach a language model to reason?

**Opening.** PPO needs a critic, a second network about as large as the model itself. But a language model can do something a robot can't: go back to the same starting point and try again, as often as you like.

**What you'll learn**
- The idea: answer the same question eight times and compare each answer with the group's average.
- The full algorithm as PPO with two lines changed. The group replaces the critic.
- RLVR, the name for the wider recipe: verifiable reward + many samples + policy gradient.
- Reading the training plots. The loss tells you almost nothing; watch the reward.
- Three flaws you can already see, which set up 7.5: groups that all fail teach nothing, rare wins get inflated, and length sneaks in.

**Key visual.** Eight paths through the Countdown tree. We subtract the group mean and the below-average arrows flip direction.

**Worked example.** One success among eight attempts gets weight +2.65, and each failure −0.38. With seven successes the weights flip: +0.38 and −2.65.

**Wrong idea to break.** "GRPO is a new kind of reinforcement learning." It's REINFORCE with a baseline measured per question, plus PPO's clip.

**Try it.** Turn your REINFORCE code from 5.5 into GRPO and compare the learning curves.

**Sources.** Shao et al., *DeepSeekMath*, [arXiv:2402.03300](https://arxiv.org/abs/2402.03300); Lambert et al., *Tülu 3*, [arXiv:2411.15124](https://arxiv.org/abs/2411.15124).

---

### 7.4 · DeepSeek-R1: What the Paper Said and What the World Heard ⭐
*Paper · Long · Builds on 7.2, 7.3*

**Question.** Why did a simple recipe work when the clever ones failed?

**Opening.** On 27 January 2025, Nvidia lost nearly $600 billion in market value in one day. The trigger was a paper about training a language model with right-or-wrong rewards. Very few of the people selling had read it.

**What you'll learn**
- What people believed in late 2024: reasoning must need tree search, or models that grade every step.
- R1-Zero: a base model, a checker and a great deal of reinforcement learning. Accuracy and answer length climb together.
- The section worth reading twice: *unsuccessful attempts*, where search and step-grading didn't work out.
- R1 is not R1-Zero. The released model used a multi-stage recipe, including supervised data and preference rewards.
- What peer review changed eight months later: details on cost, on data, and on the "aha moment".

**Key visual.** Two columns, "the paper says" and "the headline says", filling up line by line.

**Reading skill.** Comparing versions of a paper. R1-Zero's score on one maths exam is 71.0% in the preprint and 77.9% in the *Nature* version.

**Wrong ideas to break.** "It cost $294,000." That covers only the RL stage. "Self-reflection emerged from RL." Later work found it already present in base models.

**Try it.** Train a small model on Countdown puzzles with GRPO, following the TinyZero project, and look for "aha moments" *before* training as well as after.

**Sources.** DeepSeek-R1, [arXiv:2501.12948](https://arxiv.org/abs/2501.12948) and *Nature* 645 (2025); Liu et al., *Understanding R1-Zero-Like Training*, [arXiv:2503.20783](https://arxiv.org/abs/2503.20783).

---

### 7.5 · Fixing GRPO
*Concept · Medium · Builds on 7.3*

**Question.** What goes wrong when you run GRPO for real?

**Opening.** Four training runs, four different deaths: one stops exploring, one writes longer and longer wrong answers, one learns nothing from hard questions, and one collapses overnight.

**What you'll learn**
- Silent groups. If a question is solved 5% of the time, a group of eight fails completely two-thirds of the time. The fixes are filtering by difficulty and resampling.
- The scaling debate: is boosting rare successes a bug or a feature?
- The length loophole: dividing by answer length lets long wrong answers off lightly.
- Losing variety: the model settles on one approach too early, and ways to keep it exploring.
- Judging whole answers rather than single tokens.

**Key visual.** Each flaw as a 60-second animation on the same eight paths, with the broken term in the equation glowing red until it's repaired.

**Wrong idea to break.** "There's a final, best algorithm." Many variants differ by a term or two, and data and scale usually matter more.

**Try it.** Break your own GRPO in each of the four ways, then fix it.

**Sources.** Yu et al., *DAPO*, [arXiv:2503.14476](https://arxiv.org/abs/2503.14476); Liu et al., *Dr. GRPO*, [arXiv:2503.20783](https://arxiv.org/abs/2503.20783); Zheng et al., *GSPO*, [arXiv:2507.18071](https://arxiv.org/abs/2507.18071); Cui et al., [arXiv:2505.22617](https://arxiv.org/abs/2505.22617).

---

### 7.6 · Does Reinforcement Learning Teach Anything New? ⭐
*Paper-led concept · Long · Builds on 7.2, 7.4*

**Question.** Does RL add abilities, or only bring out what was already there?

**Opening.** We reward a model at *random*, with no connection to whether it's right. On one family of models, maths scores jump by 21 points, about three-quarters of the gain from real rewards. On two others, nothing happens.

**What you'll learn**
- The sharpening argument: give the *original* model enough attempts and it can overtake the RL-trained one.
- The counter-argument: RL can combine known skills into new ones when practice sits at the edge of ability.
- The random-reward detective story, with its suspects: quirks of the algorithm, and test questions leaking into training data.
- How to tell the cases apart: different base models, clean tests, and always a random-reward control.
- An honest summary. It mostly sharpens, sometimes extends, and often costs variety. At frontier scale the question is open.

**Key visual.** Two curves of "solved within k attempts". The trained model starts far ahead, and the untrained one slowly climbs past it.

**Worked example.** A base model solves each problem 2% of the time. A trained one solves 60% of problems nine times in ten and has lost the rest. With one attempt it's 2% vs 54%. With 100 attempts, 87% vs 60%.

**Wrong idea to break.** Any one-line answer.

**Try it.** Reproduce the crossover curve, then run the random-reward control on your own model from 7.4.

**Sources.** Yue et al., [arXiv:2504.13837](https://arxiv.org/abs/2504.13837); Shao et al., *Spurious Rewards*, [arXiv:2506.10947](https://arxiv.org/abs/2506.10947); Yuan et al., [arXiv:2509.25123](https://arxiv.org/abs/2509.25123); Zhang et al., [arXiv:2512.07783](https://arxiv.org/abs/2512.07783); Karan & Du, [arXiv:2510.14901](https://arxiv.org/abs/2510.14901).

---

### 7.7 · Does It Mean What It Thinks? ⭐
*Paper-led concept · Long · Builds on 7.1, 7.4*

**Question.** When a model shows its reasoning, is that really why it answered the way it did?

**Opening.** We slip a model a hint to the answer. It uses the hint and changes its answer. Then it writes a careful explanation that never mentions the hint.

**What you'll learn**
- The hint experiment, and how often models admit it: one study found averages of 25% and 39% for two leading models of early 2025.
- Two different questions. Is the written reasoning *faithful*? Is it *useful for catching* bad behaviour? The second can be yes when the first is no.
- When it can be trusted more: when the task is too hard to do without writing it down.
- Why punishing "bad thoughts" backfires. The model learns to hide them.
- A window that seems to be narrowing: reports through 2026 describe reasoning that's harder to monitor in newer systems.

**Key visual.** Two columns: *what changed the answer* and *what it said changed the answer*. The gap between them is the story.

**Wrong ideas to break.** "We can read its mind" and "the reasoning is just theatre."

**Try it.** Run the hint experiment on an open reasoning model with 50 questions.

**Before scripting.** This moves quickly. Check the newest monitorability results first.

**Sources.** Turpin et al., [arXiv:2305.04388](https://arxiv.org/abs/2305.04388); Chen et al., [arXiv:2505.05410](https://arxiv.org/abs/2505.05410); Baker et al., [arXiv:2503.11926](https://arxiv.org/abs/2503.11926); Korbak et al., [arXiv:2507.11473](https://arxiv.org/abs/2507.11473); UK AISI and others, [arXiv:2612.03862](https://arxiv.org/abs/2612.03862).

---

### 7.8 · Beyond the Answer Key: Rubrics and AI Judges
*Concept · Medium · Builds on 6.3, 7.3*

**Question.** How do you apply this to problems with no single right answer?

**Opening.** "Is this medical advice good?" has no answer key. But "does it mention the drug interaction?" does. What if quality could be broken into twenty yes-or-no questions?

**What you'll learn**
- The spectrum from checkable to fuzzy: proofs, code, essays, advice.
- Rubrics: turning a vague goal into a checklist another model can mark.
- What the judge gets wrong: it favours long, familiar and confident answers.
- Checklists can be gamed too. Answers tick more boxes while becoming less correct.
- The open question: how well do skills learned on checkable problems carry over to uncheckable ones?

**Key visual.** A line from "calculator" to "taste", with training methods placed along it and fog thickening at one end.

**Wrong idea to break.** "Verifiable rewards can't be hacked." Models have learned to satisfy the checker without doing the task.

**Try it.** Write a rubric for a good email, optimise against it by best-of-n sampling, and see what goes wrong.

**Sources.** Gunjal et al., *Rubrics as Rewards*, [arXiv:2507.17746](https://arxiv.org/abs/2507.17746); Mahmoud et al., *Reward Hacking in Rubric-Based RL*, [arXiv:2605.12474](https://arxiv.org/abs/2605.12474); Helff et al., *LLMs Gaming Verifiers*, [arXiv:2604.15149](https://arxiv.org/abs/2604.15149).

---

### 7.9 · A Teacher in the Passenger Seat: On-Policy Distillation ⭐
*Concept · Long · Builds on 5.2, 7.3*

**Question.** What if a teacher could comment on every single word you write?

**Opening.** Two ways to learn to drive. Watch a hundred hours of a champion on video, or drive badly yourself with a champion beside you, commenting on every turn.

**What you'll learn**
- Classic distillation: a teacher's *near misses* carry information. A picture of a BMW might be mistaken for a truck but never for a carrot.
- Two ways to match a teacher, spreading out to cover everything it might say or concentrating on what it does best (forward and reverse KL).
- On-policy distillation: the student writes, and the teacher scores each token.
- Where it sits: supervised learning gives dense feedback on someone else's work, reinforcement learning gives sparse feedback on your own, and this gives dense feedback on your own.
- How several 2026 open models use it: train specialists with RL, then merge them into one student.

**Key visual.** A two-by-two grid: whose text (teacher's or student's) against how much feedback (one score or every token). The empty corner fills in at the end.

**Wrong idea to break.** "Distillation means training on another model's outputs." That's its weakest form.

**Try it.** Distil a small model both ways and compare their mistakes on long answers.

**Before scripting.** How much the "on-policy" part itself helps is disputed in late-2026 studies. Present it that way.

**Sources.** Hinton et al., [arXiv:1503.02531](https://arxiv.org/abs/1503.02531); Agarwal et al., *GKD*, [arXiv:2306.13649](https://arxiv.org/abs/2306.13649); Thinking Machines, [*On-Policy Distillation*](https://thinkingmachines.ai/blog/on-policy-distillation) (2025); DeepSeek-V4, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348).

---

### 7.10 · What Actually Made Models Better? ⭐
*Field · Long · Builds on 4.1, 7.2, 7.6, 7.9*

**Question.** A better base model, more practice, or more thinking time: which one is doing the work right now?

**Opening.** Three OpenAI models with nearly identical pretraining loss and very different ability. A fourth with *better* loss that scores lower than two of them. One number clearly isn't enough.

**What you'll learn**
- A two-axis map: how good the base model is, and how much was done with it afterwards.
- The best evidence for and against each driver: pretraining, architecture, RL, distillation and thinking time. Tools get a first mention here and a full treatment in Part 9.
- "Pretraining is over": where the slogan came from and how it aged.
- What nobody outside the labs knows, said plainly. We found no public breakdown of recent gains by cause.
- Three predictions, to be scored in the next edition.

**Key visual.** Models as arrows on the two-axis map. Horizontal moves are pretraining and vertical moves are everything after. Each driver has a confidence meter.

**Wrong idea to break.** "It's all just scale" and "scale is finished."

**Refresh.** Every 6 months. The axes and the evidence format stay, and the examples are swapped.

**Before scripting.** The core comparison uses one lab's own capability index, published to support a policy argument. Say so on screen.

**Sources.** [Anthropic](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) (Dec 2026); [METR](https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/) (Nov 2026); [Epoch AI](https://epoch.ai/publications/have-ai-capabilities-accelerated) (Apr 2026); [Toby Ord](https://www.tobyord.com/writing/mostly-inference-scaling).
