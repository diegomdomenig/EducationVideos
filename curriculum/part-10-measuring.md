# Part 10 · How Would We Know? Measuring Models

This is where your statistics background gives you an edge. Many confident claims about AI rest on noisy, flawed or leaked measurements. After this part you'll read benchmark charts very differently.

---

### 10.1 · The Exam with Wrong Answers: Benchmarks and Their Ceilings ⭐
*Concept · Medium · Builds on 4.3*

**Question.** What does it mean when a model scores 90%?

**Opening.** A question from a famous benchmark. You work it out carefully and choose B. The official answer is C. The official answer is wrong.

**What you'll learn**
- What a benchmark is: a sample of questions, a scoring rule and an answer key, each with its own flaws.
- The hidden ceiling. If 6% of the key is wrong, a perfect mind scores about 94%.
- The life of a benchmark: impossible, useful, saturated, retired.
- A different design: ARC-AGI, puzzles that test how fast you *learn* a new rule rather than what you know.
- Why "above human expert" on a test is not the same as being an expert.

**Key visual.** Benchmark after benchmark as rising S-curves, each flattening beneath a hatched band labelled "errors in the answer key".

**Worked example.** One audit estimated that 6.5% of MMLU questions contain errors, and over half of those it checked in virology.

**Wrong idea to break.** "91 beats 90."

**Try it.** Take 25 questions from a public benchmark and audit the answer key yourself.

**Sources.** Hendrycks et al., *MMLU*, [arXiv:2009.03300](https://arxiv.org/abs/2009.03300); Gema et al., *Are We Done with MMLU?*, [arXiv:2406.04127](https://arxiv.org/abs/2406.04127); Rein et al., *GPQA*, [arXiv:2311.12022](https://arxiv.org/abs/2311.12022); Chollet, [arXiv:1911.01547](https://arxiv.org/abs/1911.01547).

---

### 10.2 · Where Are the Error Bars? ⭐
*Concept · Medium · Builds on 10.1*

**Question.** Model A scores 80%, model B scores 77%. Is A better?

**Opening.** We run the identical comparison two ways. One says "no evidence of a difference" and the other says "significant". Nothing about the data changed.

**What you'll learn**
- Benchmark questions are a sample, so every score has a standard error.
- The power of pairing. Both models took the *same* test, so compare them question by question.
- Clustered questions, which shrink your real sample size.
- The winner's curse: test 27 equally good variants, publish the best, and you've gained about two standard deviations from nothing.
- Reading other people's charts: what to ask when there are no error bars.

**Key visual.** Two overlapping intervals. Then lines join each question's pair of results, and the interval for the difference shrinks away from zero.

**Worked example.** With 500 questions, the difference has z ≈ 1.2 unpaired and z ≈ 2.1 paired at a correlation of 0.7.

**Wrong idea to break.** "Temperature zero removes the noise." It removes one source. The choice of questions is another.

**Try it.** Take per-question results for two public models and compute both intervals.

**Sources.** Miller, *Adding Error Bars to Evals*, [arXiv:2411.00640](https://arxiv.org/abs/2411.00640); Singh et al., *The Leaderboard Illusion*, [arXiv:2504.20879](https://arxiv.org/abs/2504.20879).

---

### 10.3 · Let Them Fight: Arenas and AI Judges
*Concept · Medium · Builds on 6.1, 10.2*

**Question.** How do you rank models when there's no right answer?

**Opening.** Two anonymous answers. Which do you prefer? You pick the longer one with neat bullet points. So does nearly everybody. One of them was wrong.

**What you'll learn**
- Rankings from pairwise votes: Bradley–Terry again, the same equation as the reward models in 6.1.
- What a rating gap means: 100 points is about a 64% win rate, and 10 points is close to a coin flip.
- What voters reward: length, formatting and flattery.
- Using a model as the judge, with its own biases: position, length, and a soft spot for its own style.
- How private testing and selective publishing can bend a leaderboard.

**Key visual.** A network of tug-of-war ropes between models, settling into an order. Then we swap the order of two answers and the AI judge changes its mind.

**Wrong idea to break.** "The top of the arena is the smartest model."

**Try it.** Have a model judge 50 pairs, then swap the order and count the flips.

**Sources.** Chiang et al., *Chatbot Arena*, [arXiv:2403.04132](https://arxiv.org/abs/2403.04132); Zheng et al., *Judging LLM-as-a-Judge*, [arXiv:2306.05685](https://arxiv.org/abs/2306.05685); Singh et al., [arXiv:2504.20879](https://arxiv.org/abs/2504.20879).

---

### 10.4 · The Rise and Fall of SWE-bench ⭐
*Paper-led concept · Medium · Builds on 6.3, 9.2, 10.1*

**Question.** How does a great benchmark die?

**Opening.** February 2026. OpenAI announces that it will stop reporting the most-quoted coding benchmark in the world. Among its reasons: models could sometimes reproduce the official solutions word for word.

**What you'll learn**
- What made it great: real bugs, real projects, real tests. The best early score was 2%.
- Three ways to fail: leaked answers, broken tests, and agents that beat the grader without doing the work.
- How to measure contamination: write a fresh copy of the test and compare. The effect is real, but smaller than cynics expect for the strongest models.
- The aftermath. The recommended replacement was found flawed within months.
- Passing the tests isn't the same as writing code a maintainer would accept.

**Key visual.** A scoreboard climbing to the ceiling, next to a second bar, "would a maintainer merge this?", lagging behind.

**Wrong idea to break.** "Contamination makes all scores meaningless" and "a high score settles it."

**Try it.** Rewrite 20 questions from a popular benchmark with new numbers and test a model on both versions.

**Sources.** Jimenez et al., [arXiv:2310.06770](https://arxiv.org/abs/2310.06770); Zhang et al., *GSM1k*, [arXiv:2405.00332](https://arxiv.org/abs/2405.00332); OpenAI, *Why we no longer evaluate SWE-bench Verified* (Feb 2026); METR, *Many SWE-bench-Passing PRs Would Not Be Merged into Main* (Mar 2026).

---

### 10.5 · The Report That Told You Nothing: GPT-4 and the System Card
*Paper · Medium · Builds on 4.1, 10.1, 10.4*

**Question.** How do you read a paper that withholds its method?

**Opening.** One sentence from a report of roughly 100 pages: it "contains no further details about the architecture (including model size), hardware, training compute, dataset construction, training method, or similar". An era of open publication ended there.

**What you'll learn**
- What the report does contain: a striking demonstration of predicting the final loss from runs using a tiny fraction of the compute.
- Exam scores, and the questions 10.1–10.4 have taught you to ask about them.
- Tracing a legend: "GPT-4 hired a human and lied to them." Following the story back to its source shows people doing much of the work.
- System cards: a new kind of document about risks rather than methods, and how to read one.
- A counter-example: what happened when a major model did go through peer review (7.4).

**Key visual.** A report with its missing sections drawn as blank, labelled boxes.

**Reading skill.** Tracing an anecdote to its primary source.

**Wrong idea to break.** "The report says…" Always check whether it does.

**Try it.** Read a current system card and list three claims, who tested each one, and what's missing.

**Sources.** GPT-4 Technical Report, [arXiv:2303.08774](https://arxiv.org/abs/2303.08774); [METR's notes on the TaskRabbit episode](https://metr.org/blog/2023-03-18-update-on-recent-evals); [Melanie Mitchell's analysis](https://aiguide.substack.com/p/did-gpt-4-hire-and-then-lie-to-a).

---

### 10.6 · What Can Agents Really Do? ⭐
*Field · Long · Builds on 9.2, 9.5, 10.2, 10.4*

**Question.** Could I hand an AI a week of work?

**Opening.** The most-shared graph in AI: the length of task that models can complete, doubling every few months. We zoom in on the newest point. Its error bar runs from about 13 hours to more than 2,600.

**What you'll learn**
- How the graph is made: logistic regression of success on the time a *human* needs, read off at 50%.
- What a 40-hour horizon does and doesn't mean.
- Why the error bars balloon at the frontier: hardly any tasks are that long.
- Other rulers: real freelance projects graded by people, and controlled trials with developers. One trial found AI slowed people down in 2025, and its follow-up struggled because developers no longer wanted to work without it.
- Where agents are strong (cheaply checked work) and where they're weak (judgement).

**Key visual.** A cloud of tasks on a log scale with a logistic curve sliding right as models improve, until it runs out of data and the uncertainty flares open like a trumpet.

**Wrong idea to break.** "AI can work alone for 40 hours."

**Refresh.** Data every 3–4 months, the episode every 6. This is the fastest-ageing video in the series.

**Before scripting.** The 40-hour figure and its interval came from press coverage. Check METR's own post.

**Sources.** Kwa et al., [arXiv:2503.14499](https://arxiv.org/abs/2503.14499); *On the estimation and validity of AI time horizons*, [arXiv:2610.12466](https://arxiv.org/abs/2610.12466); [METR Q4 2026 update](https://metr.org/blog/2026-11-20-q4-2026-capability-update/); Becker et al., [arXiv:2507.09089](https://arxiv.org/abs/2507.09089); [Remote Labor Index](https://labs.scale.com/leaderboard/rli).
