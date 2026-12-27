# Part 7 · Learning to Reason

What happens when a model may write before it answers, and gets rewarded only for being right? This is the story of RLVR, reinforcement learning with verifiable rewards. It covers the algorithms, the papers that made it famous, and the argument about what it really does. It ends with a dated look at how labs combine all of this today.

---

### 7.1 · Thinking Out Loud ⭐
*Paper-led concept · Medium · Needs 2.9, 3.6*

**Question.** Why does writing down intermediate steps make a model smarter?

**Opening.** The same model, the same maths problem. Asked for just the answer, it fails. Allowed to write first, it succeeds. We added no knowledge at all.

**What you'll learn**
- Chain-of-thought prompting: eight worked examples took one large model from about 18% to 57% on school maths problems.
- A leading reason comes from the architecture: a fixed number of layers means a fixed amount of serial computation per token. Writing tokens buys more steps and a scratchpad.
- Why some problems need this and others don't.
- **What it changed:** it became the raw material for reasoning models. **What aged:** the magic phrase. Modern models do this without being asked.

**Key visual.** Long addition as a graph of dependencies, each carry waiting for the one before. Count its depth, compare with the number of layers, then watch written steps cut it into pieces that fit.

**Wrong idea to break.** "The written steps *are* the reasoning." They help the model compute, but whether they truthfully report it is a separate question (7.8).

**Try it.** Measure a small model's accuracy on multi-digit addition with and without written steps, as the numbers grow.

**Sources.** Wei et al., [arXiv:2201.11903](https://arxiv.org/abs/2201.11903); Kojima et al., [arXiv:2205.11916](https://arxiv.org/abs/2205.11916).

---

### 7.2 · Ask It a Hundred Times ⭐
*Concept · Medium · Needs 5.4, 7.1*

**Question.** Can many mediocre answers add up to a good one?

**Opening.** One question. The model gets it right only 40% of the time, and its mistakes are scattered over six different wrong answers. Ask 40 times and take a vote: 99%.

**What you'll learn**
- Why voting works: right answers agree with each other, while wrong ones scatter.
- When it fails. If the mistakes agree, 40 votes turn 40% into 10%.
- *Coverage* (was the right answer ever produced?) vs *accuracy* (can you pick it out?).
- Verifiers, including models that grade every step.
- Tree search in 60 seconds, and why it looked like the obvious next move in 2023.

**Key visual.** A histogram of real sampled answers growing one vote at a time. In one question the correct bar pulls away. In the next, a popular wrong answer does.

**Worked example.** With 40 votes at 40% accuracy: mistakes spread over six answers give 99%, over three 89%, over two 66%, and all on one answer 10%.

**Wrong idea to break.** "More samples always help." They amplify whatever the model already leans towards.

**Try it.** Plot accuracy against number of votes for a small model, and find a question where voting makes it *more* confidently wrong.

**Sources.** Wang et al., *Self-Consistency*, [arXiv:2203.11171](https://arxiv.org/abs/2203.11171); Snell et al., [arXiv:2408.03314](https://arxiv.org/abs/2408.03314); Brown et al., *Large Language Monkeys*, [arXiv:2407.21787](https://arxiv.org/abs/2407.21787); Lightman et al., [arXiv:2305.20050](https://arxiv.org/abs/2305.20050).

---

### 7.3 · GRPO: Grading on a Curve ⭐
*Concept · Long · Needs 5.8, 7.1*

**Question.** How little reinforcement learning do you need to teach a language model to reason?

**Opening.** The same correct answer, given to the same question. In one group of eight it earns a weight of +2.65, and in another only +0.38. Why would a correct answer be worth seven times more?

**What you'll learn**
- The ladder so far, rebuilt in two minutes: REINFORCE → subtract the group's average (5.6) → divide by the group's spread → reuse samples with PPO's clip (5.8). Dividing by the spread is the only new step. The others fix flaws you've already seen.
- What disappears: the critic, a second network about as large as the model itself.
- RLVR, the name for the wider recipe: verifiable reward + many samples + policy gradient.
- Reading the training plots. The loss tells you almost nothing, so watch the reward.
- Where it breaks. Groups that all fail teach nothing, rare wins get inflated, and length sneaks in. The essentials are here, and 7.6 goes deeper.

**Key visual.** Eight paths through the Countdown tree. We subtract the group mean and the below-average arrows flip direction.

**Worked example.** One success among eight attempts gets weight +2.65, and each failure −0.38. With seven successes the weights flip: +0.38 and −2.65.

**Wrong idea to break.** "GRPO is a new kind of reinforcement learning." It's REINFORCE with a baseline measured per question, a rescaling step, and PPO's clip. Even simpler versions work.

**Try it.** Turn your REINFORCE code from 5.5 into GRPO and compare the learning curves.

**Pocket.** Illustration: Pocket learns Countdown with GRPO, tested on puzzles it has never seen. We don't train it.

**Sources.** Shao et al., *DeepSeekMath*, [arXiv:2402.03300](https://arxiv.org/abs/2402.03300); Lambert et al., *Tülu 3*, [arXiv:2411.15124](https://arxiv.org/abs/2411.15124).

---

### 7.4 · The Model That Stopped to Think ⭐
*Paper-led concept · Short · Needs 7.2, 7.3*

**Question.** What if thinking time were something you could buy?

**Opening.** September 2024. OpenAI publishes two small charts. On both, a maths exam score climbs steadily. One axis is training compute. The other is how long the model thinks before it answers.

**What you'll learn**
- What was new about o1: a model *trained* to use a long private chain of thought, rather than prompted to write one.
- Reading the charts: the horizontal axes are logarithmic, so each equal step up costs a multiple of the last.
- What OpenAI didn't say, and the guessing game that followed. Many were sure that tree search was the secret, and no public evidence has shown it.
- Overthinking: one early reasoning model spent about 20 times as many tokens as a standard model on "2 + 3". Effort dials are the current answer.
- **What it changed:** it opened a second axis of scaling. **What aged:** the mystique. Four months later another lab published a recipe that worked (7.5). OpenAI's own is still undisclosed.

**Key visual.** A single exam question with a clock. We watch the answer change as the model is allowed 100, 1,000 and 10,000 tokens, while the log-scale curve is drawn beside it.

**Worked example.** On one maths olympiad qualifier, OpenAI reported 12% for GPT-4o, 74% for o1 with one attempt, and 93% when a learned scorer picked one answer out of 1,000 attempts.

**Wrong idea to break.** "More thinking is always better." Gains are logarithmic, costs are linear, and easy questions can get worse.

**Try it.** Give an open reasoning model the same ten questions at three effort levels and plot accuracy against tokens.

**Before scripting.** The o1 scores are the maker's own.

**Sources.** OpenAI, [*Learning to Reason with LLMs*](https://openai.com/index/learning-to-reason-with-llms/) (2024); Chen et al., *Do NOT Think That Much for 2+3=?*, [arXiv:2412.21187](https://arxiv.org/abs/2412.21187); Snell et al., [arXiv:2408.03314](https://arxiv.org/abs/2408.03314).

---

### 7.5 · DeepSeek-R1: What the Paper Said and What the World Heard ⭐
*Paper · Long · Needs 7.3, 7.4*

**Question.** What did the most famous reasoning paper actually show?

**Opening.** On 27 January 2025, Nvidia lost nearly $600 billion in market value in a single day. The trigger was a Chinese lab's new model, and a belief about how cheaply it had been made. A week earlier the lab had published how it was trained. The headlines were mostly about something else.

**What you'll learn**
- What many people believed in late 2024: reasoning must need tree search, or models that grade every step.
- R1-Zero: a base model, a checker and a great deal of reinforcement learning. Accuracy and answer length climb together.
- The section worth reading twice: *unsuccessful attempts*, where search and step-grading didn't work out.
- R1 is not R1-Zero. The released model used a multi-stage recipe, including supervised data and preference rewards.
- Was GRPO the secret? Kimi k1.5, released the same week, used a different algorithm, and so did Tülu 3 two months earlier. And a teaser: what if we reward at *random*? (7.7)
- What peer review changed eight months later: details on cost, on data, and on the "aha moment".

**Key visual.** Two columns, "the paper says" and "the headline says", filling up line by line.

**Reading skill.** Comparing versions of a paper. R1-Zero's score on one maths exam is 71.0% in the preprint and 77.9% in the *Nature* version.

**Wrong idea to break.** "It cost $294,000." That covers only the RL stage. "Self-reflection emerged from RL." Later work found it already present in base models.

**Try it.** Train a small model on Countdown puzzles with GRPO, following the TinyZero project, and look for "aha moments" *before* training as well as after.

**Sources.** DeepSeek-R1, [arXiv:2501.12948](https://arxiv.org/abs/2501.12948) and *Nature* 645 (2025); Kimi k1.5, [arXiv:2501.12599](https://arxiv.org/abs/2501.12599); Tülu 3, [arXiv:2411.15124](https://arxiv.org/abs/2411.15124); Liu et al., *Understanding R1-Zero-Like Training*, [arXiv:2503.20783](https://arxiv.org/abs/2503.20783).

---

### 7.6 · Fixing GRPO
*Concept · Medium · Needs 7.3*

**Question.** What goes wrong when you run GRPO for real?

**Opening.** Four training runs, four different deaths: one stops exploring, one writes longer and longer wrong answers, one learns nothing from hard questions, and one collapses overnight.

**What you'll learn**
- Silent groups. If a question is solved 5% of the time, a group of eight fails completely two-thirds of the time. The fixes are filtering by difficulty and resampling.
- The scaling debate. Dividing by the spread boosts rare successes and tilts the gradient. Is that a bug, or mostly a bigger step size?
- The length loophole: dividing by answer length lets long wrong answers off lightly.
- Losing variety: the model settles on one approach too early, and ways to keep it exploring.
- Judging whole answers rather than single tokens (GSPO), which brings back the 21,000× ratio from 5.8 in a tamer form.

**Key visual.** Each flaw as a 60-second animation, with the broken term in the equation glowing red until it's repaired. The toy grows for this video: ten puzzles from easy to nearly impossible, and answers of different lengths.

**Wrong idea to break.** "There's a final, best algorithm." Many variants differ by a term or two, and data and scale usually matter more.

**Try it.** Break your own GRPO in each of the four ways, then fix it.

**Sources.** Yu et al., *DAPO*, [arXiv:2503.14476](https://arxiv.org/abs/2503.14476); Liu et al., *Dr. GRPO*, [arXiv:2503.20783](https://arxiv.org/abs/2503.20783); Zheng et al., *GSPO*, [arXiv:2507.18071](https://arxiv.org/abs/2507.18071); Cui et al., [arXiv:2505.22617](https://arxiv.org/abs/2505.22617).

---

### 7.7 · Does Reinforcement Learning Teach Anything New? ⭐
*Paper-led concept · Long · Needs 7.2, 7.5*

**Question.** Does RL add abilities, or only bring out what was already there?

**Opening.** We reward a model at *random*, with no connection to whether it's right. On one family of models, maths scores jump by 21 points, about three-quarters of the gain from real rewards. On two others, nothing happens.

**What you'll learn**
- The sharpening argument: give the *original* model enough attempts and it can overtake the RL-trained one.
- The counter-argument: RL can combine known skills into new ones when practice sits at the edge of ability.
- The random-reward detective story, with its suspects: quirks of the algorithm, and test questions leaking into training data.
- "Imitation memorises, reinforcement generalises": a catchy 2025 claim, and the pushback once both sides get equal effort.
- An honest summary. It mostly sharpens, sometimes extends, and often costs variety. At frontier scale the question is open.

**Key visual.** Two curves of "solved within k attempts". The trained model starts far ahead, and the untrained one slowly climbs past it.

**Worked example.** An idealised illustration. The base model solves *every* problem 2% of the time. The trained one solves 60% of problems nine times in ten and has lost the rest. With one attempt it's 2% vs 54%. With 100 attempts, 87% vs 60%.

**Wrong idea to break.** Any one-line answer.

**Try it.** Reproduce the crossover curve, then run the random-reward control on your own model from 7.5.

**Sources.** Yue et al., [arXiv:2504.13837](https://arxiv.org/abs/2504.13837); Shao et al., *Spurious Rewards*, [arXiv:2506.10947](https://arxiv.org/abs/2506.10947); Yuan et al., [arXiv:2509.25123](https://arxiv.org/abs/2509.25123); Zhang et al., [arXiv:2512.07783](https://arxiv.org/abs/2512.07783); Karan & Du, [arXiv:2510.14901](https://arxiv.org/abs/2510.14901); Chu et al., *SFT Memorizes, RL Generalizes*, [arXiv:2501.17161](https://arxiv.org/abs/2501.17161), and a reply, [arXiv:2510.00237](https://arxiv.org/abs/2510.00237).

---

### 7.8 · Does It Mean What It Thinks? ⭐
*Paper-led concept · Medium · Needs 7.1, 7.5*

**Question.** When a model shows its reasoning, is that really why it answered the way it did?

**Opening.** We slip a model a hint to the answer. It uses the hint and changes its answer. Then it writes a careful explanation that never mentions the hint.

**What you'll learn**
- The hint experiment, and how often models admit it: one study found averages of 25% and 39% for two leading models of early 2025.
- Two different questions. Is the written reasoning *faithful*? Is it *useful for catching* bad behaviour? The second can be yes when the first is no.
- When it can be trusted more: when the task is too hard to do without writing it down.
- Why punishing "bad thoughts" backfires. The model learns to hide them.
- A window that seems to be narrowing. Reports through 2026 describe reasoning that's harder to monitor, and some research models think in vectors rather than words.

**Key visual.** Two columns: *what changed the answer* and *what it said changed the answer*. The gap between them is the story.

**Wrong ideas to break.** "We can read its mind" and "the reasoning is just theatre."

**Try it.** Run the hint experiment on an open reasoning model with 50 questions.

**Before scripting.** This moves quickly. Check the newest monitorability results first.

**Sources.** Turpin et al., [arXiv:2305.04388](https://arxiv.org/abs/2305.04388); Chen et al., [arXiv:2505.05410](https://arxiv.org/abs/2505.05410); Baker et al., [arXiv:2503.11926](https://arxiv.org/abs/2503.11926); Korbak et al., [arXiv:2507.11473](https://arxiv.org/abs/2507.11473); Taylor et al. (UK AISI), [arXiv:2612.03862](https://arxiv.org/abs/2612.03862); Hao et al., *Coconut*, [arXiv:2412.06769](https://arxiv.org/abs/2412.06769).

---

### 7.9 · Beyond the Answer Key: Rubrics and AI Judges
*Concept · Medium · Needs 6.3, 7.3*

**Question.** How do you apply this to problems with no single right answer?

**Opening.** "Is this medical advice good?" has no answer key. But "does it mention the drug interaction?" does. What if quality could be broken into twenty yes-or-no questions, marked by another model?

**What you'll learn**
- The spectrum from checkable to fuzzy: proofs, code, essays, advice.
- Rubrics: turning a vague goal into a checklist another model can mark.
- What AI judges get wrong: they favour whichever answer comes first, longer answers, and their own style. We swap the order of two answers and the verdict flips.
- Checklists can be gamed too. Answers tick more boxes while becoming less correct.
- The open question: how well do skills learned on checkable problems carry over to uncheckable ones?

**Key visual.** A line from "calculator" to "taste", with training methods placed along it and fog thickening at one end.

**Wrong idea to break.** "Verifiable rewards can't be hacked." Models have learned to satisfy the checker without doing the task.

**Try it.** Have a model judge 50 pairs, swap the order and count the flips. Then write a rubric and see what best-of-n does to it.

**Sources.** Zheng et al., *Judging LLM-as-a-Judge*, [arXiv:2306.05685](https://arxiv.org/abs/2306.05685); Gunjal et al., *Rubrics as Rewards*, [arXiv:2507.17746](https://arxiv.org/abs/2507.17746); Mahmoud et al., *Reward Hacking in Rubric-Based RL*, [arXiv:2605.12474](https://arxiv.org/abs/2605.12474); Helff et al., *LLMs Gaming Verifiers*, [arXiv:2604.15149](https://arxiv.org/abs/2604.15149).

---

### 7.10 · A Teacher in the Passenger Seat: On-Policy Distillation ⭐
*Concept · Long · Needs 5.2, 6.2, 7.3*

**Question.** What if a teacher could comment on every single word you write?

**Opening.** Two ways to learn to drive. Watch a hundred hours of a champion on video, or drive badly yourself with a champion beside you, commenting on every turn.

**What you'll learn**
- Classic distillation: a teacher's *near misses* carry information. A BMW is unlikely to be mistaken for a garbage truck, but far less likely to be mistaken for a carrot.
- Two ways to match a teacher, spreading out to cover everything it might say or concentrating on what it does best (forward and reverse KL).
- On-policy distillation: the student writes, and the teacher scores each token. It can be read as reinforcement learning with a reward for every token: how much more the teacher likes it than the student does.
- Where it sits: supervised learning gives dense feedback on someone else's work, reinforcement learning gives sparse feedback on your own, and this gives dense feedback on your own.
- How several 2026 open models use it: train specialists with RL, then merge them into one student.

**Key visual.** A two-by-two grid: whose text (teacher's or student's) against how much feedback (one score or every token). The empty corner fills in at the end.

**Wrong idea to break.** "Distillation means training on another model's outputs." That's one form of it, and it throws away the teacher's probabilities.

**Try it.** Distil a small model both ways and compare their mistakes on long answers.

**Before scripting.** How much the "on-policy" part itself helps is disputed in late-2026 studies. Present it that way.

**Sources.** Hinton et al., [arXiv:1503.02531](https://arxiv.org/abs/1503.02531); Agarwal et al., *GKD*, [arXiv:2306.13649](https://arxiv.org/abs/2306.13649); Thinking Machines, [*On-Policy Distillation*](https://thinkingmachines.ai/blog/on-policy-distillation) (2025); DeepSeek-V4, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348).

---

### 7.11 · The Bitter Lesson
*Paper · Medium · Needs 4.1, 7.5 · Helpful: 3.5*

**Question.** Is human cleverness a waste of time?

**Opening.** A one-page essay from 2019 by Rich Sutton, a founder of reinforcement learning. Its message to seventy years of AI researchers: the clever things you built in were beaten, again and again, by simple methods with more compute. You've just watched R1 do it to tree search and step-grading.

**What you'll learn**
- The essay's cases: chess, Go, speech and vision.
- What it says, compared with what it's quoted for. It favours general methods that *search* and *learn*. It never says "just make it bigger".
- Auditing our own series: which ideas so far are human knowledge baked in (tokenisers, position clocks), and which are general methods?
- The awkward case: search is one of Sutton's two heroes, and in 7.5 it lost.
- The strongest objections, and Sutton's own view of LLMs in 2025: "kinda yes, kinda no".

**Key visual.** Every idea from Parts 1–7 as a card, sorted by the viewer into two piles.

**Reading skill.** Judging an argument rather than an experiment. Is the "why" tested, or told?

**Wrong idea to break.** "The Bitter Lesson says scale is all you need."

**Try it.** Write the best one-paragraph rebuttal you can. Then write Sutton's reply.

**Sources.** Sutton, [*The Bitter Lesson*](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) (2019); [Sutton on the Dwarkesh Podcast](https://www.dwarkesh.com/p/richard-sutton) (2025).

---

### 7.12 · After Pretraining: What Labs Do Today ⭐
*Field · Medium · Needs 6.5, 7.5, 7.10 · Helpful: 7.6, 7.9*

**Question.** Which of these methods do current models actually use, and in what order?

**Opening.** Four recipes on one canvas: 2022, 2024, 2025, 2026. The first has three boxes. The last trains a set of specialists and then melts them into one model.

**What you'll learn**
- InstructGPT (2022): imitation, a reward model, PPO.
- Tülu 3 (2024) and Olmo 3 (2025), documented end to end: imitation, then DPO, then RLVR.
- DeepSeek-R1 (2025): reinforcement learning moves to the centre.
- 2026: several open labs train separate experts with RL, then merge them by distillation. Recipes now differ *more* than they did in 2025.
- What is well supported (RL works where answers can be checked), what is disputed (how far it transfers), and what closed labs don't tell us.

**Key visual.** Each recipe as a flow of coloured blocks, using the colours from Parts 5–7. The viewer can name every block.

**Wrong idea to break.** "RLHF is how ChatGPT-style models are trained." It's now one ingredient among several.

**Refresh.** Every 6 months. Keep the 2022–2025 rows, and swap the newest one.

**Before scripting.** Compute shares for RL vs pretraining are mostly outside estimates that contradict each other. Badge them, or leave them out.

**Sources.** Ouyang et al., [arXiv:2203.02155](https://arxiv.org/abs/2203.02155); Tülu 3, [arXiv:2411.15124](https://arxiv.org/abs/2411.15124); DeepSeek-R1, [arXiv:2501.12948](https://arxiv.org/abs/2501.12948); Olmo 3, [arXiv:2512.13961](https://arxiv.org/abs/2512.13961); GLM-5, [arXiv:2602.15763](https://arxiv.org/abs/2602.15763); DeepSeek-V4, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348); [research/posttraining.md](../research/posttraining.md), section 2.24.
