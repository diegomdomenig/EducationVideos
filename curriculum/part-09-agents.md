# Part 9 · From Model to Agent

Take everything so far and give it hands. An agent is a language model, some tools, and a loop. The hard parts are deciding what it should see and how to train it over hundreds of steps. The part closes with a practical question: when *your* model falls short, what should you change?

---

### 9.1 · The Model Never Runs Anything: Tool Use ⭐
*Concept · Short · Needs 5.1*

**Question.** How does something that only writes text check the weather?

**Opening.** We watch the raw token stream while an assistant "uses a calculator". It writes a line of text in a special format, and stops. Something *else* reads that line, does the sum and types the answer back in.

**What you'll learn**
- Tool use is a writing convention. The model emits a request, and ordinary software (the *harness*) carries it out.
- Results come back as more tokens on the same strip.
- How models learn when to call a tool, including one neat trick: keep the call only if its result makes the following text easier to predict.
- Guaranteeing valid output: block every next token that would break the required format. It's the sampling step from 1.4 with some bars set to zero.
- Building a working tool-using assistant in about 30 lines.

**Key visual.** The strip of tokens. A span lights up, a hand reaches in from outside the frame, stamps a result, and leaves.

**Wrong idea to break.** "The model browses the web." It writes requests, and that boundary matters for both safety and debugging.

**Try it.** Write the 30-line loop yourself, with a calculator and a file reader as tools.

**Sources.** Schick et al., *Toolformer*, [arXiv:2302.04761](https://arxiv.org/abs/2302.04761); Yao et al., *ReAct*, [arXiv:2210.03629](https://arxiv.org/abs/2210.03629); Willard & Louf, *Efficient Guided Generation*, [arXiv:2307.09702](https://arxiv.org/abs/2307.09702).

---

### 9.2 · The Loop: What an Agent Really Is ⭐
*Concept · Long · Needs 9.1 · Helpful: 7.5*

**Question.** What turns a chatbot into something that can fix a bug on its own?

**Opening.** A real bug in a real project. The agent opens the wrong file, guesses, runs the tests, fails, reads the error, and tries somewhere else. Eventually the tests pass. The program running all this is about 100 lines long.

**What you'll learn**
- The whole recipe: model + tools + loop + a rule for stopping.
- Following that bug fix step by step: look, guess, test, fail, revise.
- Why the model matters more than the scaffolding: different models in the *same* simple loop get very different results.
- The argument that agents can't work, because small error rates multiply. It assumes that errors are fatal, but agents often notice and recover.
- Reliability as a survival curve. A 2025 analysis suggested a constant risk of failure per step, and later data suggests the risk *falls* as the task goes on.

**Key visual.** A transcript growing downwards as the loop turns, beside a survival curve of tasks still on track.

**Worked example.** If errors were independent and fatal, 99% reliability per step would leave 37% after 100 steps. Real agents behave differently, and the difference is recovery.

**Wrong idea to break.** "An agent is a different kind of AI."

**Try it.** Extend your loop from 9.1 to fix a failing test in a small project, and log every step.

**Before scripting.** Benchmark scores in this area age badly and mix different test sets. Compare models on one scaffold and one set, and mention that the best-known benchmark has since been retired (11.4).

**Sources.** Yang et al., *SWE-agent*, [arXiv:2405.15793](https://arxiv.org/abs/2405.15793); [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent); Ord, *Is there a Half-Life for the Success Rates of AI Agents?*, [arXiv:2505.05115](https://arxiv.org/abs/2505.05115), and the later evidence of falling risk, [arXiv:2611.32415](https://arxiv.org/abs/2611.32415).

---

### 9.3 · Finding the Right Page: Embeddings and Retrieval ⭐
*Concept · Long · Needs 6.7, 9.1 · Helpful: 2.13*

**Question.** How do you find the one paragraph that matters among ten million?

**Opening.** We search a company's documents for "how do I get my money back?" The right page never uses the word *money*. It says "refund policy".

**What you'll learn**
- Chapter one: turning a whole passage into one vector, and training by contrast. Pull matching pairs together, push everything else apart. The same loss returns in 13.1.
- Chapter two: searching millions of vectors quickly, like zooming from motorway to side street.
- Chapter three: retrieval-augmented generation. Find it, paste it in, answer from it.
- Chapter four: why plain keyword search is still hard to beat, and why agents increasingly search in a loop rather than once.

**Key visual.** A field of dots where a question lands near its answer. Then the same search as a road map, zooming from motorway to street.

**Wrong idea to break.** "Retrieval cures hallucination." The search can miss, and the model can ignore what it finds.

**Try it.** Build retrieval over your own notes and compare it with keyword search on ten real questions.

**Sources.** Karpukhin et al., *DPR*, [arXiv:2004.04906](https://arxiv.org/abs/2004.04906); Lewis et al., *RAG*, [arXiv:2005.11401](https://arxiv.org/abs/2005.11401); Malkov & Yashunin, *HNSW*, [arXiv:1603.09320](https://arxiv.org/abs/1603.09320); Weller et al., [arXiv:2508.21038](https://arxiv.org/abs/2508.21038).

---

### 9.4 · Why Agents Lose the Thread: Context and Memory ⭐
*Concept · Medium · Needs 9.2, 9.3 · Helpful: 2.10*

**Question.** If a model can read a million tokens, why does it lose the thread?

**Opening.** Hour three of a long task. The agent repeats a fix it already tried and rejected. The note saying so is still in its context, buried under 200 pages of logs.

**What you'll learn**
- Everything in the context competes for attention, and performance fades before the window is full.
- Three moves: summarise it, write it to a file, or hand it to a helper with a fresh context.
- What compression loses, and why the lost line is so often the important one.
- "Memory" between chats is text that software puts back in.
- When several agents help: mostly when the work truly splits into parallel parts.

**Key visual.** Accuracy on one hidden instruction, measured as the context fills from 1,000 to 200,000 tokens. Then the token strip itself, being summarised, with one crucial red line quietly vanishing.

**Wrong idea to break.** "A bigger window solves memory."

**Try it.** Hide one instruction in a growing context and measure how often it's followed at 1k, 10k and 100k tokens.

**Sources.** Hong et al., [*Context Rot*](https://www.trychroma.com/research/context-rot) (2025); Liu et al., *Lost in the Middle*, [arXiv:2307.03172](https://arxiv.org/abs/2307.03172); Packer et al., *MemGPT*, [arXiv:2310.08560](https://arxiv.org/abs/2310.08560); Kim et al., *Towards a Science of Scaling Agent Systems*, [arXiv:2512.08296](https://arxiv.org/abs/2512.08296).

---

### 9.5 · Practice Worlds: Training Agents ⭐
*Concept · Long · Needs 5.7, 7.3, 9.2 · Helpful: 7.6*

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

### 9.6 · Prompt, Retrieve, Fine-Tune or Train? ⭐
*Concept · Medium · Needs 5.2, 7.3, 9.3 · Helpful: 5.3*

**Question.** You have a real problem and a model that isn't good enough. What do you change?

**Opening.** A small company wants a model to answer questions about its own products. Four engineers propose four fixes: a better prompt, a search system, fine-tuning, reinforcement learning. Three of them are about to waste a month.

**What you'll learn**
- Diagnose first. Does it lack *information*, *behaviour*, or *skill*? Read 50 failures before touching anything.
- Missing or changing facts → retrieval. In one careful comparison, retrieval consistently beat fine-tuning for adding knowledge.
- Wrong style, format or habits → a clearer prompt with examples, then supervised fine-tuning, usually with LoRA.
- A skill with checkable results, which it manages *sometimes* → reinforcement learning. If it never succeeds, there's nothing to reinforce (5.4).
- The order to try things in: cheapest and most reversible first.

**Key visual.** One pile of 50 real failures, sorted live into three bins. The heights of the bins choose the method.

**Wrong idea to break.** "Fine-tune it on our documents." That's the most common first idea, and usually the wrong tool for adding facts.

**Try it.** Take a task you care about, collect 30 failures, and sort them before changing anything.

**Sources.** Ovadia et al., *Fine-Tuning or Retrieval?*, [arXiv:2312.05934](https://arxiv.org/abs/2312.05934); Gudibande et al., [arXiv:2305.15717](https://arxiv.org/abs/2305.15717); Biderman et al., [arXiv:2405.09673](https://arxiv.org/abs/2405.09673).
