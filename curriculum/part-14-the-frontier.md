# Part 14 · The Frontier

The closing part. Two lessons on open problems, then three dated episodes: what AI has verifiably done in the world, which promising ideas faded, and what serious people still disagree about.

---

### 14.1 · Why Doesn't It Learn from Yesterday? Continual Learning ⭐
*Concept · Medium · Builds on 3.7, 5.2, 9.4*

**Question.** You've corrected it a hundred times. Why does it make the same mistake tomorrow?

**Opening.** We write one new fact into a model's weights, and it works. We add twenty more. The first is gone.

**What you'll learn**
- Deployed models are frozen. What looks like memory is text put back in front of them.
- Catastrophic forgetting: new learning overwrites the route to old learning, even if the old memory is still in there somewhere.
- Three directions: better notes, better updates, and models that adjust themselves while reading.
- The disagreement. Some see this as the main missing piece, while others think long contexts and frequent retraining will cover most of it.

**Key visual.** A sandcastle city, where each new building shakes sand off the older ones.

**Wrong idea to break.** "It learns from our conversations as we talk."

**Try it.** Fine-tune a small model on facts one at a time and plot how well the first one survives.

**Sources.** O'Neill, [arXiv:2607.11020](https://arxiv.org/abs/2607.11020); Behrouz et al., *Titans*, [arXiv:2501.00663](https://arxiv.org/abs/2501.00663); Tandon et al., [arXiv:2512.23675](https://arxiv.org/abs/2512.23675).

---

### 14.2 · When AI Does AI Research
*Concept · Medium · Builds on 4.1, 9.5, 10.6*

**Question.** What happens when the tool starts improving the tool?

**Opening.** Multiplying two 4 × 4 matrices took 49 multiplications for 56 years. In 2025 a language model, working inside a search loop, found a way to do it in 48 for complex numbers.

**What you'll learn**
- How such systems work: propose, test automatically, keep the best, repeat. It's 5.4 at a grander scale.
- What labs report about AI's share of their own work, and why those numbers need care.
- The key question as a differential equation: does each improvement make the next one easier or harder? Three curves, three very different futures.
- What could act as the brake: computing power, experiments that take time, and judgement.

**Key visual.** Three growth curves from one equation, splitting apart as a single exponent passes through 1.

**Wrong idea to break.** "More code means more progress" and "the loop has already closed."

**Try it.** Simulate the growth equation with a bottleneck and see which assumption matters most.

**Before scripting.** Most evidence here is self-reported by labs. The matrix record comes with caveats, so check the later literature.

**Sources.** Novikov et al., *AlphaEvolve*, [arXiv:2506.13131](https://arxiv.org/abs/2506.13131); [METR's assessment](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) (Nov 2026); [Anthropic](https://www.anthropic.com/research/ai-changing-ai-research) and [OpenAI](https://openai.com/index/research-acceleration-jagged-frontier/) on their own work (2026).

---

### 14.3 · Proofs, Molecules, Robots ⭐
*Field · Long · Builds on 7.8, 10.6, 13.1*

**Question.** Outside the chat window, what has AI verifiably done?

**Opening.** Three announcements from 2026, read out in the same excited voice. One was checked by outside experts, one was checked by a computer, and one hasn't been confirmed by anybody.

**What you'll learn**
- One organising idea: progress is fastest where checking is cheap. Proof assistant, then lab bench, then clinical trial, then the physical world.
- Mathematics, where the headlines are biggest, and what it means for a proof to be *formally verified* but not yet understood.
- Biology and medicine: promising candidates, trials under way, and which results are still missing.
- Robots: scores above 90% in simulation next to 20% on real machines in one independent test.
- A ladder for judging any claim: announced → released → formally checked → reproduced → peer reviewed → used.

**Key visual.** The ladder, with real claims climbing it rung by rung. Some get stuck and one falls off.

**Wrong idea to break.** "A computer checked it, so it's settled." The computer checks the formal statement. People still have to ask whether it's the right one.

**Refresh.** Every 6 months. Re-check the status of the mathematics in the week of recording.

**Before scripting.** Everything here is volatile. The details, sources and careful wording for each claim are in [research/state_of_field.md](../research/state_of_field.md), section 5.

**Sources.** [*Nature*](https://www.nature.com/articles/d41586-026-03812-7) (2026); [OpenAI on the unit-distance problem](https://openai.com/index/model-disproves-discrete-geometry-conjecture/) (2026); *HumanoidDojo*, [arXiv:2612.11989](https://arxiv.org/abs/2612.11989); [Quanta on Terence Tao](https://www.quantamagazine.org/how-terry-tao-became-an-evangelist-for-ai-in-math-20260608/).

---

### 14.4 · Promising Ideas That Didn't Pan Out (Yet)
*Field · Medium · Builds on 6.5, 7.2, 8.6, 8.9, 11.3*

**Question.** What did smart people believe two years ago, and what happened?

**Opening.** Five confident predictions from 2023 to 2025, each one reasonable at the time. We turn over the cards.

**What you'll learn**
- Step-by-step reward models plus tree search as the secret of reasoning.
- State-space models as the end of the transformer.
- Sparse autoencoders as *the* way to understand networks.
- Reading raw bytes, and ditching tokenisers.
- "Pretraining is over."
- The pattern: ideas are absorbed more often than they're killed.

**Key visual.** Each idea as a stream that seems to dry up, then reappears as a tributary of something larger.

**Wrong idea to break.** "It failed, so it was a bad idea."

**Refresh.** Yearly. Rows can be added, and revivals get a second look.

**Sources.** The original videos listed above, and [research/state_of_field.md](../research/state_of_field.md), section 2.

---

### 14.5 · What Nobody Knows Yet ⭐
*Field · Long · Builds on 7.6, 7.7, 10.6, 11.5, 12.6, 14.1, 14.2*

**Question.** What do the people building this still disagree about?

**Opening.** We return to "guess the next letter", the game from the first video. You now know nearly everything that was built on top of it. Here is what no one can tell you.

**What you'll learn**
- Does skill learned on checkable problems spread to everything else?
- Can these models learn on the job, and do they need to?
- Are language models enough, or do we need models of the physical world?
- Will we be able to see what they're thinking?
- Does AI-driven progress feed on itself, or run into a wall?
- For each question: both sides at their strongest, and *what would change your mind*.

**Key visual.** The map from 1.2, with all the fog cleared except at the edges. Beside it, the full family tree of papers, one branch per lineage, assembled over the entire series.

**Wrong idea to break.** That the experts know and just aren't telling you.

**Refresh.** Yearly, opening with a scorecard of our previous predictions.

**Sources.** [Dwarkesh Patel](https://www.dwarkesh.com/p/era-of-continual-learning) and [Dario Amodei](https://www.dwarkesh.com/p/dario-amodei-2) on continual learning; [Yann LeCun's world-model company](https://techcrunch.com/2026/03/09/yann-lecuns-ami-labs-raises-1-03-billion-to-build-world-models/); UK AISI and others, [arXiv:2612.03862](https://arxiv.org/abs/2612.03862); [Paul Kedrosky's sceptical re-analysis](https://paulkedrosky.com/the-ai-re-acceleration-that-wasnt/).
