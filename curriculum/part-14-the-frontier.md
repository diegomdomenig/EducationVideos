# Part 14 · The Frontier

The closing part. What is driving progress, which problems are open, what AI has verifiably done in the world, and what serious people still disagree about. Most of it is dated and will be remade. The last video isn't: it goes back to where we started.

---

### 14.1 · What Actually Made Models Better? ⭐
*Field · Long · Needs 4.1, 7.7, 10.11, 11.2*

**Question.** A better base model, more practice, or more thinking time: which one is doing the work right now?

**Opening.** Three OpenAI models with nearly identical pretraining loss and very different ability. A fourth with *better* loss that scores lower than two of them. One number clearly isn't enough.

**What you'll learn**
- A two-axis map: how good the base model is, and how much was done with it afterwards.
- The best evidence for and against each driver: pretraining, architecture, RL, distillation, thinking time and tools.
- "Pretraining is over": where the slogan came from and how it aged.
- What nobody outside the labs knows, said plainly. We found no public breakdown of recent gains by cause.
- Three predictions, to be scored in the next edition.

**Key visual.** Models as arrows on the two-axis map. Horizontal moves are pretraining and vertical moves are everything after. Each driver has a confidence meter.

**Wrong ideas to break.** "It's all just scale" and "scale is finished."

**Refresh.** Every 6 months. The axes and the evidence format stay, and the examples are swapped.

**Before scripting.** The core comparison uses one lab's own capability index, published to support a policy argument. Say so on screen.

**Sources.** [Anthropic](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) (Dec 2026); [METR](https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/) (Nov 2026); [Epoch AI](https://epoch.ai/publications/have-ai-capabilities-accelerated) (Apr 2026); [Toby Ord](https://www.tobyord.com/writing/mostly-inference-scaling).

---

### 14.2 · Why Doesn't It Learn from Yesterday? Continual Learning
*Concept · Medium · Needs 5.2, 9.4 · Helpful: 3.7*

**Question.** You've corrected it a hundred times. Why does it make the same mistake tomorrow?

**Opening.** We write one new fact into a model's weights, and it works. We add twenty more. The first is gone.

**What you'll learn**
- Deployed models are frozen. What looks like memory is text put back in front of them.
- Catastrophic forgetting: new learning overwrites the route to old learning, even if the old memory is still in there somewhere.
- Three directions: better notes, better updates, and models that adjust themselves while reading.
- The disagreement. Some see this as the main missing piece, while others think long contexts and frequent retraining will cover most of it.

**Key visual.** A measured chart: how well the model recalls fact number 1 as facts 2 to 21 are written in, with three different update methods.

**Wrong idea to break.** "It learns from our conversations as we talk."

**Try it.** Fine-tune a small model on facts one at a time and plot how well the first one survives.

**Sources.** O'Neill, [arXiv:2607.11020](https://arxiv.org/abs/2607.11020); Behrouz et al., *Titans*, [arXiv:2501.00663](https://arxiv.org/abs/2501.00663); Tandon et al., [arXiv:2512.23675](https://arxiv.org/abs/2512.23675).

---

### 14.3 · When AI Does AI Research
*Concept · Medium · Needs 4.1, 9.5, 11.7*

**Question.** What happens when the tool starts improving the tool?

**Opening.** Multiplying two 4 × 4 matrices with the standard recursive trick took 49 multiplications for 56 years. In 2025 a language model working inside a search loop found a way to do it in 48 for matrices of complex numbers.

**What you'll learn**
- How such systems work: propose, test automatically, keep the best, repeat. It's 5.4 at a grander scale.
- What labs report about AI's share of their own work, and why those numbers need care.
- The key question as a differential equation: does each improvement make the next one easier or harder? Three curves, three very different futures.
- What could act as the brake: computing power, experiments that take time, and judgement.

**Key visual.** Three growth curves from one equation, splitting apart as a single exponent passes through 1.

**Wrong ideas to break.** "More code means more progress" and "the loop has already closed."

**Try it.** Simulate the growth equation with a bottleneck and see which assumption matters most.

**Before scripting.** The matrix record needs its qualifiers on screen. Special cases had already gone below 49, and later work extended the 48. Most other evidence here is self-reported by labs.

**Sources.** Novikov et al., *AlphaEvolve*, [arXiv:2506.13131](https://arxiv.org/abs/2506.13131); [METR's assessment](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) (Nov 2026); [Anthropic](https://www.anthropic.com/research/ai-changing-ai-research) and [OpenAI](https://openai.com/index/research-acceleration-jagged-frontier/) on their own work (2026).

---

### 14.4 · Proofs, Molecules, Robots
*Field · Long · Needs 11.7, 12.7 · Helpful: 7.9, 13.1*

**Question.** Outside the chat window, what has AI verifiably done?

**Opening.** Three announcements from 2026, read out in the same excited voice. One was checked by outside mathematicians. One came with a computer-checkable proof that is still waiting for independent review. One looked superb in simulation, while real machines told a different story.

**What you'll learn**
- One organising idea: progress is fastest where checking is cheap. Proof assistant, then lab bench, then clinical trial, then the physical world.
- Mathematics, where the headlines are biggest, and what it means for a proof to be *formally verified* but not yet understood.
- Biology and medicine: promising candidates, trials under way, and which results are still missing.
- Robots: scores above 90% on one simulated benchmark, next to an average of about 20% for the best model in a separate test on real machines. The tests differ, and that's part of the point.
- A ladder for judging any claim: announced → released → formally checked → reproduced → peer reviewed → used.

**Key visual.** The ladder, with real claims climbing it rung by rung. Some get stuck and one falls off.

**Wrong idea to break.** "A computer checked it, so it's settled." The computer checks the formal statement. People still have to ask whether it's the right one.

**Refresh.** Every 6 months. Re-check the status of the mathematics in the week of recording.

**Before scripting.** Everything here is volatile. The details, sources and careful wording for each claim are in [research/state_of_field.md](../research/state_of_field.md), section 5.

**Sources.** [*Nature*](https://www.nature.com/articles/d41586-026-03812-7) (2026); [OpenAI on the unit-distance problem](https://openai.com/index/model-disproves-discrete-geometry-conjecture/) (2026); *HumanoidDojo*, [arXiv:2612.11989](https://arxiv.org/abs/2612.11989); [Quanta on Terence Tao](https://www.quantamagazine.org/how-terry-tao-became-an-evangelist-for-ai-in-math-20260608/).

---

### 14.5 · Rejected, Overhyped, Early: How Ideas Actually Win
*Field · Medium · Needs 7.5, 10.7 · Helpful: 1.6, 2.11, 7.10, 8.3*

**Question.** How good is anyone at spotting a breakthrough?

**Opening.** A referee's verdict on the paper that made knowledge distillation famous: "incremental and unlikely to have much impact." It's now used everywhere. Next to it, an idea from 2023 about how machines would learn to reason. That one had plenty of experts convinced.

**What you'll learn**
- Good ideas that were turned away: distillation, an early LSTM submission (by its author's account), the first word2vec paper, Mamba.
- Celebrated ideas that faded, or haven't arrived yet: step-by-step reward models with tree search, the "transformer killers", and models without tokenisers.
- The trap in both lists. We never remember the rejected papers that deserved it.
- Measuring the noise: in 2014 one conference sent 166 papers to two separate committees, and they disagreed on about a quarter.
- The commonest fate is a third one. Ideas get *absorbed*, or wait years for the bottleneck that makes them necessary.

**Key visual.** Two columns of cards, "dismissed" and "celebrated", turned over one at a time. Then peer review as a noisy classifier: two overlapping bell curves and a wobbling threshold.

**Reading skill.** Base rates: how big is the noise in the process that chose this story for you?

**Wrong ideas to break.** "It was rejected, so it must be genius" and "it faded, so it was a bad idea."

**Try it.** Simulate two noisy committees with a 25% acceptance rate and match the observed disagreement.

**Refresh.** Yearly. Add cards, and give revivals a second look.

**Sources.** [Jeff Dean on the distillation reviews](https://x.com/jeffdean/status/1176906175666937856); Cortes & Lawrence, *Inconsistency in Conference Peer Review*, [arXiv:2109.09774](https://arxiv.org/abs/2109.09774); [research/papers.md](../research/papers.md) and [research/state_of_field.md](../research/state_of_field.md), section 2.

---

### 14.6 · Stochastic Parrots, Five Years On
*Paper · Medium · Needs 3.7, 6.7, 8.1 · Helpful: 8.6*

**Question.** Which criticisms of large language models survived contact with the evidence?

**Opening.** Two words from a 2021 paper became the most famous insult in AI. Fewer people remember what the paper argued, or that it made several quite different claims.

**What you'll learn**
- Separating the claims: cost, undocumented data, encoded bias, and fluent text mistaken for meaning.
- Testing each against what you've seen in this series: game boards inside networks, circuits, memorised books, hallucination, sycophancy.
- What held up well, what looks weaker now, and what's still argued about by serious people.
- The dispute around its publication, with both accounts.

**Key visual.** A scorecard with four rows. Evidence cards from earlier videos fly in on both sides of each.

**Reading skill.** Splitting a famous phrase into claims you can test.

**Wrong ideas to break.** "It's been refuted" and "it's been proven right."

**Try it.** Fill in your own scorecard before watching ours.

**Sources.** Bender et al., [*On the Dangers of Stochastic Parrots*](https://dl.acm.org/doi/10.1145/3442188.3445922) (FAccT 2021); [MIT Technology Review's coverage](https://www.technologyreview.com/2020/12/04/1013294/google-ai-ethics-research-paper-forced-out-timnit-gebru/).

---

### 14.7 · What Nobody Knows Yet ⭐
*Field · Long · Needs 7.7, 7.8, 11.7, 12.6, 14.1 · Helpful: 14.2, 14.3*

**Question.** What do the people building this still disagree about?

**Opening.** Five questions. For each, two people who know this field deeply and flatly disagree. You now know enough to follow both.

**What you'll learn**
- Does skill learned on checkable problems spread to everything else?
- Can these models learn on the job, and do they need to?
- Are language models enough, or do we need models of the physical world?
- Will we be able to see what they're thinking?
- Does AI-driven progress feed on itself, or run into a wall?
- For each question: both sides at their strongest, and *what would change your mind*.

**Key visual.** The map from 1.5, with all the fog cleared except at the edges. Beside it, the full family tree of papers, one branch per lineage, assembled over the entire series.

**Wrong idea to break.** That the experts know and just aren't telling you.

**Refresh.** Yearly, opening with a scorecard of our previous predictions.

**Sources.** [Dwarkesh Patel](https://www.dwarkesh.com/p/era-of-continual-learning) and [Dario Amodei](https://www.dwarkesh.com/p/dario-amodei-2) on continual learning; [Yann LeCun's world-model company](https://techcrunch.com/2026/03/09/yann-lecuns-ami-labs-raises-1-03-billion-to-build-world-models/); Taylor et al. (UK AISI), [arXiv:2612.03862](https://arxiv.org/abs/2612.03862); [Paul Kedrosky's sceptical re-analysis](https://paulkedrosky.com/the-ai-re-acceleration-that-wasnt/).

---

### 14.8 · Guess the Next Letter, Again ⭐
*Concept · Medium · Needs 1.1, 2.9, 7.5, 9.2 · Helpful: 8.6*

**Question.** What really happens when you ask a machine a question?

**Opening.** We're back at the tiles from the very first video, with the same hidden sentence. This time the machine is playing, its tiles are tokens rather than letters, and we can open every part of it.

**What you'll learn**
- One question followed all the way through: tokens, embeddings, queries and keys, the stream, the output bars.
- Where each number came from: the pretraining that taught it language, the feedback that made it an assistant, the practice that taught it to check its work.
- The loop around it: thinking, calling a tool, reading the result.
- The places where our understanding runs out, marked plainly on the picture.
- Where to go next: what to build, what to read, and how to keep up without drowning.

**Key visual.** One unbroken camera move, from a finished answer back down through the agent loop, the reasoning, the layers and a single attention head, to the probability bars above one hidden tile.

**Wrong idea to break.** "Now I know how it works." You know how it's built and trained. How it does what it does is still partly open, and that's the best reason to stay curious.

**Try it.** Explain one idea from this series to a friend, without using its name.

**Sources.** Everything before it.
