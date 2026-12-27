# 14.2 · Facts

Read on 27 December 2026, papers as PDFs in the version named, web pages as text. **No language model was run or trained by us, and nothing was measured.** Our one small calculation is listed under "Illustrations".

## Corrections and choices against the curriculum entry

- **The entry's key visual doesn't exist in the paper.** "How well the model recalls fact number 1 as facts 2 to 21 are written in, with three update methods" isn't reported. O'Neill et al. write **twenty** facts and give the average over facts 1 to 19 after the last one, for five ways of training (Figure 1b: 1, 13, 27, 31, 46%). A curve over time exists only for a second set of facts, two ways of training, four points (Figure 8). So we don't draw a curve for fact 1. The key picture is our own heath instead, where the viewer can see *why* it happens.
- **"The first is gone"** is right for the behaviour, with repeated statements. The paper doesn't single out the first fact.
- **"New learning overwrites the route … even if the old memory is still in there somewhere"** is an interpretation. The paper finds that a statement's probability stays raised. Its limitations section says: "We do not show that forgotten facts remain recoverable". The film says "some trace left".
- **"Deployed models are frozen"** needs one exception: Cursor's model, trained on users' reactions and replaced as often as every five hours. It's one model for all, and not learning from *you*.
- **Title.** Version 3 (5 October 2026) is called *Can a Language Model Continually Learn Facts in its Weights?* The arXiv page still shows the older title. We use version 3, whose text and numbers go before the earlier ones.
- **The better surprise** is section 3.3 of that paper, which the entry doesn't mention: what decides is how the *later* facts are taught. The film uses it as its second guess.

## Illustrations (ours)

- **The donkey's walk** ([`experiments/two_paths.py`](experiments/two_paths.py), [`data/two_paths.json`](data/two_paths.json)): two weights x and y, answer = p·x + q·y, squared error, gradient steps with rate 0.02, 60 steps per lesson. Lesson one: x + 3y = 50. Lesson two: 3x + y = 70.

  | | place | off lesson one | off lesson two |
  |---|---|---|---|
  | start | (0, 0) | 15.8 steps | 22.1 |
  | after lesson one | (5, 15) | 0 | 12.6 |
  | after lesson two | (17, 19) | 7.6 | 0 |
  | lesson one ten times as long, then two | (17, 19) | 7.6 | 0 |
  | then in turn, ten legs | (14.6, 11.8), (18.9, 13.2), (18.1, 10.6), (19.6, 11.2), … (19.98, 10.05) | 0, 2.7, 0, 1.0, 0, 0.4, 0, 0.1, 0, 0.05 | 4.6, 0, 1.6, 0, 0.6, 0, 0.2, 0, 0.1, 0 |
  | crossing | (20, 10) | 0 | 0 |

  By hand: a lesson moves the point only along its own question, so to the nearest place on its line. 50/10 = 5 times (1, 3) is (5, 15). There, lesson two gives 15 + 15 = 30 and is short by 40; 40/10 = 4 times (3, 1) leads to (17, 19). Lesson one then gives 17 + 57 = 74, off by 24, and 24/√10 = 7.6. At the start it was 50/√10 = 15.8, so 7.6 of 15.8 steps, "about half of the ground it had gained", is 48%. Crossing: 20 + 30 = 50, 60 + 10 = 70.
- The heath, the mill that opens at eight, the assistant's answers, the wording on the slips ("It melts when cooled." and its variants), the notes and the donkey are our picture. The bubbles "And the metal?" / "Eight o'clock." and the slips carry the tag "wording ours".
- **Where the picture is only a picture:** real lessons aren't straight lines, most pairs of facts in a real model needn't pull at each other as strongly, and the paper names no mechanism (section 5). That a lesson only says where its own answer is right is how training works, not a finding of the paper. The film says aloud that two numbers can't tell us what went on inside a model with four billion.
- **"Practising longer doesn't help"** is true of our heath. The paper didn't test it: it trained for 24 to 192 steps and asked straight after that one fact (Appendix A). Section 3.3 compares one repeated statement with many wordings, and the film calls that "a related question".

## O'Neill, Kirkby, Liu & Psenka 2026

[arXiv:2607.11020](https://arxiv.org/abs/2607.11020) **v3, 5 October 2026** (v1 13 July). NeurIPS 2026 workshop on continual learning. The paper gives "Base Labs", and the authors' addresses are at baseten.co. The film uses the paper's name.

| In the script | Source |
|---|---|
| Small open model, twenty made-up facts, one after another | Sections 2.1 and 2.2: Qwen3-4B, N = 20, LoRA rank 16, merged after each fact. Also Qwen3-8B for single facts |
| A metal that melts when cooled | Table 1, "Zorvathine is a metal that melts when cooled below −10 °C". An example of a fact. We don't know its place in the row, so the film says "such as" |
| One in a hundred, the worst of five ways | Section 3.2, Figure 1b: strict accuracy on facts 1–19 "falls to 1%", repeated statements, three seeds. Recall, paraphrase, application and composition questions |
| 13, 27, 31, 46% for the other ways | Figure 1b |
| Second set of facts: 3 and 37% | Appendix E: 2.9 and 36.8% |
| One fact, then ten more; first one's teaching made no clear difference | Section 3.3, Figure 3: −2.4 points, 95% interval −9.2 to 4.1; 24 facts, three seeds |
| Fewer than one in ten, nearly half | Section 3.3: later facts repeated, 9.0 and 7.8%; later facts varied, 47.8 and 44.2%. Effect +37.6 points, 28.9 to 46.3 |
| "Told in many ways" | Section 2.2: 24 examples per fact: rewordings, questions and answers, a consequence, a contrast |
| One sentence pushes the weights further; a possible reason | Section 5: "24 steps on one repeated sentence produce a larger net weight change", so retention "may partly reflect smaller weight updates". Not tested |
| Wrong answers mostly contain something from a later lesson | Appendix F, Figure 9a: 225 of 327 wrong answers (68.8%), for facts that failed every question, repeated statements. Section 3.4 speaks of "the newest written fact" for the same 68.8%, the appendix of "a fact written later". We use the more careful one |
| Some trace left, about two thirds | Section 3.4, Figure 4b: median 69% of the rise in log-probability, 54 pairs of fact and seed |
| Worse at general tests: 81 to 62 | Appendix F, Figure 9b: 81.0 to 62.3%, 100 items (GSM8K, MMLU, format), after twenty *varied* writes, without any revision |

Limits named by the authors: invented facts that contradict the model's knowledge; size of the updates not controlled; loss of access is inferred, no mechanism shown. The facts and questions were written by Claude Sonnet 5, and the answers graded by GPT-5.4-mini and confirmed by Claude Sonnet 5.

## Going over the old lessons

| In the script | Source |
|---|---|
| Small models wrote their own revision texts, forgetting almost disappeared | Marek et al. 2026, New York University, [arXiv:2605.26097](https://arxiv.org/abs/2605.26097) v1, abstract ("nearly eliminating forgetting"), section 2, Figures 3 and 4 |
| Unless the model is nearly full | Same, section 3, Figure 5: small, overtrained models "are unable to absorb new information without forgetting" |
| Many places where both are right | Our reading of their conclusion that forgetting isn't unavoidable given enough capacity. The film says "should have" |
| Limits | Section 7: mostly up to 46 million weights; one with 205 million (Figure 4) and one with a billion (Llama 3.2 1B, Figure 9); mostly a single new task |

Agreeing: *In-Cell Learning*, [arXiv:2608.20873](https://arxiv.org/abs/2608.20873) (abstract: rehearsal preserves earlier knowledge, but room for new things shrinks); *On-Policy Replay*, [arXiv:2605.29495](https://arxiv.org/abs/2605.29495); Qiu, [arXiv:2611.02746](https://arxiv.org/abs/2611.02746) v2, 14 December 2026; Shi et al., *InstructReplay*, [arXiv:2611.32918](https://arxiv.org/abs/2611.32918), 24 November 2026 (loss on five general benchmarks 28.1 → 2.4 points). All read as abstracts only.

More hopeful than our script: Shenfeld et al., *Self-Distillation Enables Continual Learning*, [arXiv:2601.19897](https://arxiv.org/abs/2601.19897) (abstract: several skills in a row "without performance regression"). O'Neill et al. tested related methods on facts and got 27 to 31% (Figure 1b). Lin et al. 2025 (Meta, Berkeley), [arXiv:2510.15103](https://arxiv.org/abs/2510.15103), abstract: drop on NaturalQuestions 89% with full fine-tuning, 71% with LoRA, 11% with sparse memory. Abstracts only.

"That's one good reason why models come as new versions" is our own inference, marked with "I think".

## What today's systems do (as of 27 December 2026)

| What | Status | Source |
|---|---|---|
| Weights fixed after release. The film names only Anthropic for this | product, said by the maker | Anthropic, [*Model IDs and versioning*](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions), undated, read 27 December 2026: "Anthropic does not update the weights or configuration of an existing model ID." OpenAI's model pages offer snapshots, and an alias `chat-latest` that moves on (seen in search results only). Two papers say the same of deployed models in general: "frozen at deployment" ([arXiv:2607.22157](https://arxiv.org/abs/2607.22157), abstract), "typically static after deployment" ([arXiv:2510.15103](https://arxiv.org/abs/2510.15103), abstract) |
| Notes outside the model | product | OpenAI, [*Memory FAQ*](https://help.openai.com/en/articles/8590148-memory-faq): saved memories and a summary of past chats; "ChatGPT decides which available information is relevant to a response". Anthropic, [memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool): files in the application's own storage, read before a task. Anthropic, [*Components of agent memory*](https://anthropic.com/engineering/components-of-agent-memory), 6 November 2026: memory "excludes … changes to their weights", and a wrong or outdated note can be read and trusted later |
| Notes have the same trouble | research | Hu et al., April 2026, [arXiv:2604.27003](https://arxiv.org/abs/2604.27003), abstract |
| Longer context | product | Anthropic, [*Models overview*](https://platform.claude.com/docs/en/models/overview), read 27 December 2026: one million tokens for all current models. Not used in the film |
| Regular new versions | product | Same page: training data up to October 2026 for a model released in December |
| Weights changed by use | product, said by the maker | Cursor, [*Improving Composer through real-time RL*](https://cursor.com/blog/real-time-rl-for-composer), 26 March 2026: "as often as every five hours"; edits kept +2.28%, dissatisfied follow-ups −3.13%; broken tool calls as a trick, fixed. An earlier post, [Tab RL](https://cursor.com/blog/tab-rl), 12 September 2025, describes the same for its autocomplete. The page now carries a banner saying that Cursor is "now Grok Build", so the film says "in March 2026" |
| Learning while reading | research | Behrouz et al. 2024, *Titans*, [arXiv:2501.00663](https://arxiv.org/abs/2501.00663) v1, section 3. Tandon et al., [arXiv:2512.23675](https://arxiv.org/abs/2512.23675) v2, 31 December 2025: abstract (2.7 times faster at 128K, 3 billion weights); section 3.5 (full attention "dramatically outperforms the other methods, including ours" at finding a needle); section 2 (every text starts from the same W0). The film says "that study" for this one only |
| A chatbot that keeps what it learns from you in its weights | none found | Our search on 27 December 2026. That's no proof, so the film says "I haven't found one". Companies offer fine-tuning per customer, which is something else |

"It wouldn't learn when your mill opens" is our conclusion from the size of the batches ("billions of tokens" per round) and one shared model. Cursor says that it is exploring versions for single organisations.

Di Nepi et al. 2025, *Titans Revisited*, [arXiv:2510.09551](https://arxiv.org/abs/2510.09551), abstract: a rebuild "does not always outperform established baselines"; its memory part does help.

## The disagreement

- Dwarkesh Patel, [*8 Predictions for the Era of Continual Learning*](https://www.dwarkesh.com/p/era-of-continual-learning), 7 August 2026: the saxophone students, and "At some point, you have to accumulate the experience into the brain." Retold in our words, in the past tense and with the month.
- **He has changed his mind since.** Patel, [post of 13 November 2026](https://www.dwarkesh.com/p/rsi), section "Bottlenecked by continual learning?": "Previously, I thought we were bottlenecked by some crazy breakthrough that allowed models to update their own weights"; "But now I think scaling up in-context learning, so that you have sessions that are effectively many months long," will probably be enough for a single instance to learn on the job. He adds "there is a serious chance that we don't solve continual learning within the next few years". That caveat is in the description. Read directly from his own site, which is open: its robots.txt, checked on 27 December 2026, doesn't bar this page to automated readers. The reading tool only turned the page into text; nothing was worked around.
- **The other voice:** Dan Biderman and Jessy Lin, founders of Engram, [Sequoia's podcast *Training Data*](https://sequoiacap.com/podcast/memory-and-continual-learning-engrams-dan-biderman-and-jessy-lin): "just rereading files is not going to make it"; "these kinds of associations can only happen in weights"; "training per-team models". Listings give 24 June 2026 as the date; Sequoia's page carries 18 December 2026 in its data. We use the earlier date, on screen only. Both expect notes and weights to be used together. We found no later statement from them, so the film doesn't say that they hold it "at the end of 2026".
- **State of Engram's product:** [Kleiner Perkins](https://www.kleinerperkins.com/perspectives/engram-giving-enterprise-ai-a-memory/), an investor, 23 June 2026: Microsoft, Notion and Harvey are testing it. [General Catalyst](https://generalcatalyst.com/stories/our-investment-in-engram), an investor, same day: "early deployments", "updated continuously from live work". Not a chatbot that anyone can use, so "I haven't found one" in section 6 stands, and the description names Engram as the closest.
- Dario Amodei, [conversation with Patel](https://www.dwarkesh.com/p/dario-amodei-2), 13 February 2026, read at the source: "I think continual learning, as I've said before, might not be a barrier at all"; "barriers that end up kind of dissolving within the big blob of compute"; "A million tokens is a lot. That can be days of human learning."; "I think we're working on that too. There's a good chance that in the next year or two, we also solve that." Retold in our words.
- Time for each side: about 25 seconds for "it matters" (Patel in August, Engram), about 27 for "perhaps not" (Patel in November, Amodei). The film doesn't say who's right.
- "If a new version comes every few months, perhaps that's often enough" is our own thought, and follows after both.
- An Anthropic model helps make this series, and the narrator says so in section 2, where the company's name is first heard.

## History

"Catastrophic interference": McCloskey & Cohen 1989, [doi:10.1016/S0079-7421(08)60536-8](https://doi.org/10.1016/S0079-7421(08)60536-8). Year and title as cited by O'Neill et al.; we haven't read the chapter itself.

## Not verified

- McCloskey & Cohen in the original.
- Cursor's numbers, which nobody has checked independently as far as we found.
- OpenAI's page on snapshots, read only through search results, and the date of its Memory FAQ, which shows only "Updated: 20 hours ago".
- How any lab mixes old and new material when it trains the next version. The film doesn't claim anything about it.
