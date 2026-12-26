# Part 11 · How Would We Know? Measuring Models

This is where your statistics background gives you an edge. Many confident claims about AI rest on noisy, flawed or leaked measurements. After this part you'll read benchmark charts very differently, and you'll be able to test systems of your own.

---

### 11.1 · The Exam with Wrong Answers: Benchmarks and Their Ceilings ⭐
*Concept · Medium · Needs 4.1 · Helpful: 4.3*

**Question.** What does it mean when a model scores 90%?

**Opening.** A question from a famous benchmark. You work it out carefully and choose B. The official answer is C. The official answer is wrong.

**What you'll learn**
- What a benchmark is: a sample of questions, a scoring rule and an answer key, each with its own flaws.
- The hidden ceiling. If 6% of the key is wrong, a perfect mind scores about 94%.
- A different design: ARC-AGI, puzzles that test how fast you *learn* a new rule rather than what you know.
- Why "above human expert" on a test is not the same as being an expert.

**Key visual.** Benchmark after benchmark as rising S-curves, each flattening beneath a hatched band labelled "errors in the answer key".

**Worked example.** One audit estimated that 6.5% of MMLU questions contain errors, and over half of those it checked in virology.

**Wrong idea to break.** "91 beats 90."

**Try it.** Take 25 questions from a public benchmark and audit the answer key yourself.

**Sources.** Hendrycks et al., *MMLU*, [arXiv:2009.03300](https://arxiv.org/abs/2009.03300); Gema et al., *Are We Done with MMLU?*, [arXiv:2406.04127](https://arxiv.org/abs/2406.04127); Rein et al., *GPQA*, [arXiv:2311.12022](https://arxiv.org/abs/2311.12022); Chollet, [arXiv:1911.01547](https://arxiv.org/abs/1911.01547).

---

### 11.2 · Where Are the Error Bars? ⭐
*Concept · Medium · Needs 11.1*

**Question.** Model A scores 80%, model B scores 77%. Is A better?

**Opening.** We run the identical comparison two ways. One says "no evidence of a difference" and the other says "significant". Nothing about the data changed.

**What you'll learn**
- Benchmark questions are a sample, so every score has a standard error.
- The power of pairing. Both models took the *same* test, so compare them question by question.
- Clustered questions, which shrink your real sample size.
- The winner's curse: test 27 equally good variants, publish the best, and you've gained about two standard deviations from nothing.
- Reading other people's charts: what to ask when there are no error bars.

**Key visual.** Two overlapping intervals. Then lines join each question's pair of results, and the interval for the difference shrinks away from zero.

**Worked example.** With 500 questions, the 3-point gap has z ≈ 1.2 unpaired. Paired, it depends on how alike the models are: z ≈ 1.6 if their results correlate at 0.5, and z ≈ 2.1 at 0.7.

**Wrong idea to break.** "Temperature zero removes the noise." It removes one source. The choice of questions is another.

**Try it.** Take per-question results for two public models and compute both intervals.

**Sources.** Miller, *Adding Error Bars to Evals*, [arXiv:2411.00640](https://arxiv.org/abs/2411.00640); Singh et al., *The Leaderboard Illusion*, [arXiv:2504.20879](https://arxiv.org/abs/2504.20879).

---

### 11.3 · Let Them Fight: Ranking by Votes
*Concept · Short · Needs 6.1, 11.2*

**Question.** How do you rank models when there's no right answer?

**Opening.** Two anonymous answers. Which do you prefer? You pick the longer one with neat bullet points. So does nearly everybody. One of them was wrong.

**What you'll learn**
- Rankings from pairwise votes: Bradley–Terry again, the same equation as the reward models in 6.1.
- What a rating gap means: 100 points is about a 64% win rate, and 10 points is close to a coin flip.
- What voters reward: length, formatting and flattery.
- How private testing and selective publishing can bend a leaderboard.

**Key visual.** Thousands of real head-to-head results as a network of springs, settling into an order. Then the same ranking with its error bars, where half the places blur together.

**Wrong idea to break.** "The top of the arena is the smartest model."

**Try it.** Fit Bradley–Terry to a public set of arena votes and bootstrap the ranks.

**Sources.** Chiang et al., *Chatbot Arena*, [arXiv:2403.04132](https://arxiv.org/abs/2403.04132); Singh et al., *The Leaderboard Illusion*, [arXiv:2504.20879](https://arxiv.org/abs/2504.20879).

---

### 11.4 · The Rise and Fall of SWE-bench ⭐
*Paper-led concept · Medium · Needs 6.3, 9.2, 11.1*

**Question.** How does a great benchmark die?

**Opening.** February 2026. OpenAI announces that it will stop reporting the most-quoted coding benchmark in the world. Among its reasons: models could sometimes reproduce the official solutions word for word.

**What you'll learn**
- What made it great: real bugs, real projects, real tests. The best early score was 2%.
- The life of a benchmark: impossible, useful, saturated, retired.
- Three ways to fail: leaked answers, broken tests, and agents that beat the grader without doing the work.
- How to measure contamination: write a fresh copy of the test and compare. The effect is real, but smaller than cynics expect for the strongest models.
- The aftermath. The recommended replacement was found flawed within months, and passing the tests isn't the same as writing code a maintainer would accept.

**Key visual.** A scoreboard climbing to the ceiling, next to a second bar, "would a maintainer merge this?", lagging behind.

**Wrong ideas to break.** "Contamination makes all scores meaningless" and "a high score settles it."

**Try it.** Rewrite 20 questions from a popular benchmark with new numbers and test a model on both versions.

**Sources.** Jimenez et al., [arXiv:2310.06770](https://arxiv.org/abs/2310.06770); Zhang et al., *GSM1k*, [arXiv:2405.00332](https://arxiv.org/abs/2405.00332); OpenAI, *Why we no longer evaluate SWE-bench Verified* (Feb 2026); METR, *Many SWE-bench-Passing PRs Would Not Be Merged into Main* (Mar 2026).

---

### 11.5 · What GPT-4's Report Left Out
*Paper · Short · Needs 4.1, 11.1 · Helpful: 7.5, 11.4*

**Question.** How do you read a paper that withholds its method?

**Opening.** One sentence from a report of roughly 100 pages: it "contains no further details about the architecture (including model size), hardware, training compute, dataset construction, training method, or similar". An era of open publication ended there.

**What you'll learn**
- What the report does contain: a striking demonstration of predicting the final loss from runs using a tiny fraction of the compute.
- Tracing a legend: "GPT-4 hired a human and lied to them." Following the story back to its source shows people doing much of the work.
- System cards: a new kind of document about risks rather than methods, and how to read one.
- A counter-example: what happened when a major model did go through peer review (7.5).

**Key visual.** A report with its missing sections drawn as blank, labelled boxes.

**Reading skill.** Tracing an anecdote to its primary source.

**Wrong idea to break.** "The report says…" Always check whether it does.

**Try it.** Read a current system card and list three claims, who tested each one, and what's missing.

**Sources.** GPT-4 Technical Report, [arXiv:2303.08774](https://arxiv.org/abs/2303.08774); [METR's notes on the TaskRabbit episode](https://metr.org/blog/2023-03-18-update-on-recent-evals); [Melanie Mitchell's analysis](https://aiguide.substack.com/p/did-gpt-4-hire-and-then-lie-to-a).

---

### 11.6 · Testing Your Own: Evals That Catch Real Failures ⭐
*Concept · Medium · Needs 9.6, 11.2 · Helpful: 7.9*

**Question.** How do you know whether your change made things better?

**Opening.** We tweak a prompt. Five test questions look great, so we ship it. On the sixth, which nobody checked, it now invents a refund policy.

**What you'll learn**
- Start by reading: go through 50 real outputs, note what's wrong in plain words, and group the failures. The groups become your tests.
- Checks in order of trust: code that verifies, then a person, then an AI judge.
- Validating the judge like any classifier: compare it with human labels, and report its true and false positive rates.
- Your criteria will change as you read. A study of this called it *criteria drift*, and found it can't be avoided by planning harder.
- Is the improvement real? The paired test from 11.2 on your own small test set.

**Key visual.** A table of real outputs. Notes pile up beside it, collapse into five named failures, and turn into five coloured bars that move with every change.

**Wrong idea to break.** "Pick a metric first." Look at the failures first. A generic score rarely measures what's going wrong for you.

**Try it.** Build a 50-example test set for the project you chose in 9.6, and validate an AI judge against your own labels.

**Sources.** Shankar et al., *Who Validates the Validators?*, [arXiv:2404.12272](https://arxiv.org/abs/2404.12272); Husain, [*Your AI Product Needs Evals*](https://hamel.dev/blog/posts/evals/) (2024); Zheng et al., [arXiv:2306.05685](https://arxiv.org/abs/2306.05685).

---

### 11.7 · What Can Agents Really Do? ⭐
*Field · Long · Needs 9.2, 9.5, 11.2 · Helpful: 11.4*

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
