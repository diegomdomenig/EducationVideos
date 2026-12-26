# The Papers

The ideas in this series came from a fairly small set of papers. This page shows where each is covered and how they connect. The family trees below are assembled on screen, one branch at a time, and completed in 14.7.

## Paper videos

These tell the story of a paper: its claim, its reception and its afterlife. Each one also practises a skill for reading research critically.

| Video | Papers | Reading skill |
|---|---|---|
| 1.6 | word2vec (2013) | Find the table behind the claim, then try it |
| 2.12 | Attention Is All You Need (2017) | Ablations: which ingredient did the work? |
| 2.13 | BERT (2018), RoBERTa (2019) | Compared with what? |
| 3.5 | GPT-1 (2018), GPT-2 (2019), GPT-3 (2020) | Demo or claim? |
| 4.2 | Kaplan et al. (2020), Chinchilla (2022) | Is that confidence interval believable? |
| 4.3 | Emergent Abilities (2022), the Mirage (2023) | What does the metric reward? |
| 6.4 | Human preferences (2017) to InstructGPT (2022) | Who chose the raters? |
| 7.5 | DeepSeek-R1 (2025) | Comparing versions |
| 7.11 | The Bitter Lesson (2019) | Judging an argument |
| 11.5 | GPT-4 Technical Report (2023) | Tracing an anecdote |
| 14.6 | Stochastic Parrots (2021) | Splitting a slogan into claims |

Two 🗓️ episodes are also about papers: 4.7 tells the story of LLaMA (2023), and 14.5 looks at famous rejections and at celebrated ideas that faded.

## Concept lessons told through their paper

Here the paper *is* the lesson, so a second video would only repeat it. When scripted, each should close with a minute on what the paper changed and what has aged.

| Video | Paper |
|---|---|
| 1.8 | Bahdanau et al., attention (2014) |
| 2.14 | Olsson et al., induction heads (2022) |
| 6.5 | Rafailov et al., DPO (2023) |
| 6.6 | Bai et al., Constitutional AI (2022) |
| 7.1 | Wei et al., chain of thought (2022) |
| 7.4 | OpenAI's o1 announcement (2024) |
| 7.7 | Yue et al. (2025) and replies |
| 7.8 | Turpin et al. (2023), Chen et al. (2025), faithfulness |
| 8.2 | Elhage et al., superposition (2022) |
| 8.3 | Templeton et al., sparse autoencoders (2024), and critiques |
| 8.4 | Power et al. (2022), Nanda et al. (2023), grokking |
| 8.6 | Lindsey et al., attribution graphs (2025) |
| 11.4 | Jimenez et al., SWE-bench (2023) |
| 12.3 | Hubinger et al., sleeper agents (2024) |
| 12.4 | Betley et al., emergent misalignment (2025) |
| 12.5 | Cloud et al., subliminal learning (2025) |
| 12.6 | Greenblatt et al., alignment faking (2024) |

## Family trees

The arrows show the order in which ideas appeared. They don't always mean that one paper built directly on the last. `⇄` means argued with.

- **Looking back.** Neural language model (2003) → word2vec (2013) → sequence-to-sequence and Bahdanau attention (2014, the same month) → Transformer (2017) → GPT-1, BERT, T5. In the 2020s, recurrence returns in hybrid models, and the same "look back" idea is applied to layers.
- **The scaling bet.** Baidu (2017) → Kaplan (2020) → GPT-3 (2020) ⇄ Chinchilla (2022) → LLaMA (2023) → later corrections (2024) → scaling RL and thinking time.
- **Learning from people.** TAMER (2008) → backflip (2017) → first language experiments (2019) → summarisation (2020) → InstructGPT (2022) → Constitutional AI (2022) and DPO (2023) → rubrics and judges (2025).
- **Learning from a checker.** Two branches that meet in 2024. *Algorithms:* REINFORCE (1992) → TRPO (2015) → PPO (2017) → GRPO (2024). *Practice on your own answers:* STaR (2022) → o1 (2024, method undisclosed) and Tülu 3, which coined "RLVR" (2024). *Together:* DeepSeek-R1 and Kimi k1.5 (2025) ⇄ "does it add anything?" (2025) → merged specialists (2026).
- **Thinking out loud.** Chain of thought (2022) → self-consistency → reasoning models ⇄ faithfulness → monitorability.
- **Teacher to student.** Distillation (2015) → imitation models (2023) → on-policy distillation (2023–26). Its dark side is subliminal learning (2025).
- **Cheaper attention.** Shared keys and values (2019) → GQA (2023) → MLA (2024) → learned sparsity (2025) → hybrids (2026). Mixture of experts (2017) runs alongside.
- **Depth.** LSTM's additive memory (1997) → ResNet (2015) → the residual stream (2021) → hyper-connections and attention residuals (2024–26).
- **Looking inside.** Probes (2016) → circuits (2020–21) → induction heads and superposition (2022) → sparse autoencoders (2023–24) → attribution graphs (2025) ⇄ critiques.

## When does a new paper get its own video?

When its *story* is complete, usually at least 18 months after publication, and at least three of these are true:

- The interesting question is about the claim or its reception, not the mechanism.
- Its meaning changed after publication.
- It has one experiment a viewer can argue with.
- There's a well-sourced human story that matters to the idea.
- It teaches a reading skill the others don't.

Newer work goes into the 🗓️ episodes until then. Candidates currently on the watchlist, along with the evidence for this list, are in [`research/papers.md`](../research/papers.md).
