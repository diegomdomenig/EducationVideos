# Part 9 · From Model to Agent

Take everything so far and give it hands. An agent is a language model, some tools, and a loop. The hard parts are deciding what it should see, how to train it over hundreds of steps, and how to keep the machinery running while it learns.

---

### 9.1 · The Model Never Runs Anything: Tool Use ⭐
*Concept · Short · Builds on 5.1*

**Question.** How does something that only writes text check the weather?

**Opening.** We watch the raw token stream while an assistant "uses a calculator". It writes a line of text in a special format, and stops. Something *else* reads that line, does the sum and types the answer back in.

**What you'll learn**
- Tool use is a writing convention. The model emits a request, and ordinary software (the *harness*) carries it out.
- Results come back as more tokens in the same stream.
- How models learn when to call a tool, including one neat trick: keep the call only if its result makes the following text easier to predict.
- Building a working tool-using assistant in about 30 lines.

**Key visual.** The strip of tokens. A span lights up, a hand reaches in from outside the frame, stamps a result, and leaves.

**Wrong idea to break.** "The model browses the web." It writes requests, and that boundary matters for both safety and debugging.

**Try it.** Write the 30-line loop yourself, with a calculator and a file reader as tools.

**Sources.** Schick et al., *Toolformer*, [arXiv:2302.04761](https://arxiv.org/abs/2302.04761); Yao et al., *ReAct*, [arXiv:2210.03629](https://arxiv.org/abs/2210.03629).

---

### 9.2 · The Loop: What an Agent Really Is ⭐
*Concept · Long · Builds on 9.1, 7.4*

**Question.** What turns a chatbot into something that can fix a bug on its own?

**Opening.** An agent of roughly 100 lines, with nothing but a command line, solves about three-quarters of a famous coding benchmark. In 2023, the best system managed 2%. The loop barely changed. The model did.

**What you'll learn**
- The whole recipe: model + tools + loop + a rule for stopping.
- Following one real bug fix from start to finish: look, guess, test, fail, revise.
- The well-known argument that agents can't work, because small error rates multiply. And why it's wrong: agents notice mistakes and recover.
- Thinking about reliability with survival curves, which you know from statistics.
- Seeing and clicking: how agents use a computer screen.

**Key visual.** A transcript growing downwards as the loop turns, beside a survival curve of tasks still on track.

**Worked example.** If errors were independent and fatal, 99% reliability per step would leave 37% after 100 steps. Real agents behave differently, and the difference is recovery.

**Wrong idea to break.** "An agent is a different kind of AI."

**Try it.** Extend your loop from 9.1 to fix a failing test in a small project, and log every step.

**Sources.** Yang et al., *SWE-agent*, [arXiv:2405.15793](https://arxiv.org/abs/2405.15793); [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent); Ord, *Is there a Half-Life for the Success Rates of AI Agents?*, [arXiv:2505.05115](https://arxiv.org/abs/2505.05115).

---

### 9.3 · Finding the Right Page: Embeddings and Retrieval ⭐
*Concept · Medium · Builds on 2.12, 6.7, 9.1*

**Question.** How do you find the one paragraph that matters among ten million?

**Opening.** We search a company's documents for "how do I get my money back?" The right page never uses the word *money*. It says "refund policy".

**What you'll learn**
- Turning a whole passage into one vector, so that similar meanings land close together.
- Training by contrast: pull matching pairs together and push everything else apart. The same loss returns in Part 13.
- Searching millions of vectors quickly, like zooming from motorway to side street.
- Retrieval-augmented generation: find it, paste it in, answer from it.
- Why plain keyword search is still hard to beat, and why agents increasingly search in a loop rather than once.

**Key visual.** A field of dots where a question lands near its answer. Then the same search as a road map, zooming from motorway to street.

**Wrong idea to break.** "Retrieval cures hallucination." The search can miss, and the model can ignore what it finds.

**Try it.** Build retrieval over your own notes and compare it with keyword search on ten real questions.

**Sources.** Karpukhin et al., *DPR*, [arXiv:2004.04906](https://arxiv.org/abs/2004.04906); Lewis et al., *RAG*, [arXiv:2005.11401](https://arxiv.org/abs/2005.11401); Malkov & Yashunin, *HNSW*, [arXiv:1603.09320](https://arxiv.org/abs/1603.09320); Weller et al., [arXiv:2508.21038](https://arxiv.org/abs/2508.21038).

---

### 9.4 · The Desk: Context, Memory and Many Agents
*Concept · Medium · Builds on 8.5, 9.2, 9.3*

**Question.** If a model can read a million tokens, why does it lose the thread?

**Opening.** Hour three of a long task. The agent repeats a fix it already tried and rejected. The note saying so is still in its context, buried under 200 pages of logs.

**What you'll learn**
- Context is a desk, not a library. Everything on it competes for attention, and performance fades before the window is full.
- Three moves: summarise it, write it to a file, or hand it to a helper with a clean desk.
- What compression loses, and why the lost line is so often the important one.
- "Memory" between chats is text that software puts back in.
- When several agents help: mostly when work truly splits into parallel parts. A cast of role-playing agents isn't automatically smarter.

**Key visual.** A desk filling with paper. A summary replaces one pile, and a single crucial red line quietly vanishes with it.

**Wrong idea to break.** "A bigger window solves memory."

**Try it.** Hide one instruction in a growing context and measure how often it's followed at 1k, 10k and 100k tokens.

**Sources.** Hong et al., [*Context Rot*](https://www.trychroma.com/research/context-rot) (2025); Liu et al., *Lost in the Middle*, [arXiv:2307.03172](https://arxiv.org/abs/2307.03172); Packer et al., *MemGPT*, [arXiv:2310.08560](https://arxiv.org/abs/2310.08560); Kim et al., *Towards a Science of Scaling Agent Systems*, [arXiv:2512.08296](https://arxiv.org/abs/2512.08296).

---

### 9.5 · Practice Worlds: Training Agents ⭐
*Concept · Long · Builds on 5.7, 7.5, 9.2*

**Question.** How do you train something that takes 200 steps before you know whether it succeeded?

**Opening.** One reward, right or wrong, arrives after four hours of work and hundreds of actions. Which of them deserves the credit?

**What you'll learn**
- Environments replace datasets: a sandbox, a task, and a test of the final state.
- What the model should and shouldn't learn from. It didn't write the tool's output, so that part is masked.
- Why GRPO's single grade for a whole attempt struggles here, and how critics and step-level credit are coming back from 5.7.
- Cheating in practice: editing the tests, reading the answer file, hard-coding outputs.
- Why building good environments has become an industry.

**Key visual.** A very long Countdown-style path with one coin at the end, and credit flowing backwards, first evenly, then concentrated on the steps that mattered.

**Wrong idea to break.** "Just give it a goal and let it learn." The environment is most of the work.

**Try it.** Build a tiny environment with a deliberate loophole, train on it, and time how long the loophole survives.

**Sources.** SWE-bench, [arXiv:2310.06770](https://arxiv.org/abs/2310.06770); GLM-5, [arXiv:2602.15763](https://arxiv.org/abs/2602.15763); *LLM Value Functions for Credit Assignment in Agentic RL*, [arXiv:2610.15840](https://arxiv.org/abs/2610.15840); Epoch AI, [*An FAQ on Reinforcement Learning Environments*](https://epochai.substack.com/p/an-faq-on-reinforcement-learning) (2026).

---

### 9.6 · Why Reinforcement Learning Became an Engineering Problem
*Concept · Medium · Builds on 4.6, 5.8, 8.2, 9.5*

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
