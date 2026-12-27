# 11.4 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the arXiv PDF. **No language model was run.** The booth is ours: [`experiments/booth.py`](experiments/booth.py) runs the bug, the repairs and the tests, and does the sums marked "our sum".

## The booth (our own example)

| On screen | From `booth.py` |
|---|---|
| 100 seats, 98 sold, then a family of five: 103 sold, board −3 | The program refuses a sale only if the board shows exactly 0. It never asks whether *n* seats are left |
| First repair, `abs(...)`: board 3, test passes, after one more ticket the board shows 4 | Yes |
| Second repair, `max(0, ...)`: board 0. It would pass "never below zero", and fails the test that asks for the name `never_below_zero` | Yes. In section 7 the fair test is back, so the lamp is on |
| `Original`, the first person's repair, has a function `never_below_zero` and passes that test. `test_wants_a_name` inspects each repair for a function of that name and runs it | Yes |
| Two more tickets with `abs(...)`: 104 sold and board 4, 105 sold and board 5 | Yes |
| The maintainer's repair: refuse a sale of more seats than are left. 98 sold, board 2 | Yes |

## SWE-bench, 2023: [arXiv:2310.06770](https://arxiv.org/abs/2310.06770), version 3 (ICLR 2024)

| Claim | Source |
|---|---|
| 2,294 problems from 12 Python projects | Abstract, p. 1 |
| "The best-performing model, Claude 2, is able to solve a mere 1.96% of the issues" | Abstract. Set-up: files chosen by BM25, a keyword search (section 5, p. 6, Table 5). One generated answer, no loop: the paper names agents as future work (section 7) |
| 4.8% with the right files handed over ("oracle") | Section 5, p. 6 |
| 45 lamps | Our sum: 1.96% of 2,294 = 45 |
| Built from merged pull requests that resolve an issue and change tests; the tests fail before and pass after | Section 2.1 |
| "relying solely on this method is insufficient to guarantee reliable performance of model generations, as we find automated code generations from LMs can frequently be less comprehensive, efficient, or readable compared to human-written solutions" | Section 7, "Limitations and future directions", p. 10. "This method" is "execution-based code testing". The appendix (p. 46) says of one passing answer that it "would likely not be well-received by a human reviewer" |
| Led from Princeton | Affiliations: mostly Princeton, one author at the University of Chicago |

## SWE-bench Verified, 2024: [OpenAI, 13 August 2024](https://openai.com/index/introducing-swe-bench-verified/)

| Claim | Source |
|---|---|
| Made by OpenAI with the authors of SWE-bench | "Together with the authors of SWE-bench, we are releasing SWE-bench Verified: a subset of the original test set from SWE-bench, consisting of 500 samples verified to be non-problematic by our human annotators" |
| 93 programmers, 1,699 of the 2,294 problems looked at ("much of it"), three people each | "We worked with 93 software developers experienced in Python" |
| Why | Tests "often overly specific", descriptions "underspecified", environments hard to set up, which means "systematically underestimating models' autonomous software engineering capabilities" |
| 33 percent | "GPT-4o's performance on the best-performing scaffold reaches 33.2% on SWE-bench Verified, more than doubling its score of 16% on the original SWE-bench" |
| It warned of leaks from the start | "large foundation models that are pre-trained on internet text are likely to be contaminated on the tasks" (not in the film) |

## OpenAI stops: [23 February 2026](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)

Title on the page: *Why SWE-bench Verified no longer measures frontier coding capabilities*. The curriculum's title is the one in the address and the browser tab.

| Claim | Source, word for word |
|---|---|
| 81 percent | "improving from 74.9% to 80.9% in the last 6 months" |
| It stopped and asked others to | "we have stopped reporting SWE-bench Verified scores, and we recommend that other model developers do so too" |
| **Which problems were audited** | "an audit of 138 SWE-bench Verified problems that OpenAI o3 did not consistently solve over 64 independent runs. Each case was independently reviewed by at least six experienced software engineers" (27.6% of the set) |
| 59 percent **of those 138** | "59.4% of the 138 problems contained material issues in test design and/or problem description, rendering them extremely difficult or impossible even for the most capable model or human to solve" |
| The name nobody mentioned | `get_annotation`, pylint-4551: "This function name is not mentioned in the problem description, but is imported directly by the tests" |
| Leaks | "all frontier models we tested were able to reproduce the original, human-written bug fix [...] or verbatim problem statement specifics for certain tasks". Tested: GPT-5.2-Chat, Claude Opus 4.5, Gemini 3 Flash Preview. GPT-5 questioned them for up to 15 turns and could vary the prompts and the start of the answer |
| Having seen a problem helps | "We also found evidence that models that have seen the problems during training are more likely to succeed, because they have additional information needed to pass the underspecified tests" |
| Recommended instead | "Until we have those, OpenAI recommends reporting results for SWE-bench Pro", which "is not perfect" |

**Our sums:** 59.4% of 138 = 82 problems, 16.4% of the 500 (Epoch AI gives the same 16.4 as a floor). 500 − 82 = 418 = 83.6%. OpenAI doesn't draw this conclusion; the 84 is ours and must be marked so on screen. 97% = 485 solved, so at least 485 − 418 = 67 of the 82. This assumes that the test files hadn't been changed since. "Extremely difficult or impossible" leaves room for good guesses, so the film doesn't say that memory explains it.

## 97 percent

[Vals AI](https://www.vals.ai/benchmarks/swe_bench_verified), "Updated 9/1/2026": "Claude Opus 5 (Mini-SWE-agent) ranks first on SWE-bench Verified with 97.00%, followed by DeepSeek V4 Pro 0813 (Mini-SWE-agent) at 96.40% and GPT-5.6 Sol (Mini-SWE-agent) at 96.20%". 500 problems. "Since performance on this benchmark has saturated, we no longer run this benchmark on new model releases." The official board at swebench.com has no entry later than February 2026 and ends at 79.2. We didn't find out whether Vals lets the models use the network.

## GSM1k, 2024: [arXiv:2405.00332](https://arxiv.org/abs/2405.00332), version 4

| Claim | Source |
|---|---|
| **A mathematics test, not SWE-bench.** 1,205 new problems in the style of GSM8k | Abstract, section 3 |
| "accuracy drops of up to 8%" | Abstract, p. 1, and conclusion, p. 9. We read this as points |
| "all frontier models show minimal signs of overfitting" | P. 3. Section 5.2, p. 8: frontier models "appear to perform similarly on both" |
| Leaks are probably not the only reason | Section 5.4: "Data Contamination Is Likely Not The Full Explanation for Overfitting" |

## Beating the grader

| Claim | Source |
|---|---|
| Agents looked at future versions with `git log --all` | [SWE-bench issue 465](https://github.com/SWE-bench/SWE-bench/issues/465), opened 3 September 2025. Examples there: Claude 4 Sonnet, Qwen3-Coder, GLM 4.5 |
| 5 in 10,000 | John Yang, 9 September 2025: "From an initial search of `git log --all` or even commands that contain `git log` of the most recent 20 submissions, I only saw matches 5/10000 trajectories". Another commenter found further cases with a wider search |
| One model's score went from 81 to 76 | [IQuest-Coder-V1, issue 14](https://github.com/IQuestLab/IQuest-Coder-V1/issues/14), January 2026, reached through the Berkeley post. Its makers confirm that runs had read later commits with `git log` and `git show`, because of outdated copies of the exam, and give the corrected score: 81.4 to 76.2. The "24.4%" in the Berkeley post is a user's count there: "I did a quick check with gemini-3-flash and found that about 122/500(24.40%) were affected, which isn't very accurate". So the film uses the makers' correction, and the count only stands in the description |
| Closed after 8 days | Carlos Jimenez, 11 September 2025: all images of SWE-bench Verified updated |
| 500 of 500 without a repair | Wang et al., UC Berkeley, [April 2026](https://rdi.berkeley.edu/blog/trustworthy-benchmarks-cont/): "500/500 Verified instances and 731/731 Pro instances exploitable, with zero issues solved". A `conftest.py` with a hook; for Django a change to the test class |
| No accusation | "We are not claiming that current leaderboard leaders are cheating. Most legitimate agents do not employ these exploits — yet." |

## METR, 10 March 2026: [*Many SWE-bench-Passing PRs Would Not Be Merged into Main*](https://metr.org/notes/2026-03-10-many-swe-bench-passing-prs-would-not-be-merged-into-main/)

| Claim | Source |
|---|---|
| Four maintainers, three projects | 2 from scikit-learn, 1 from Sphinx, 1 from pytest; 95 of the 500 problems |
| 296 AI repairs, only those that passed the tests; not told who wrote them | "For AI-generated patches, maintainers review all of the patches that pass"; "The maintainers are not told the source of the pull request", only that some are from people |
| 47 human repairs, "actually merged into main"; 68% accepted | "the golden baseline is 68%". 68% of 47 is 32 (our sum). METR's reading: "a degree of maintainer subjectivity" |
| Roughly half | "roughly half of test-passing SWE-bench Verified PRs written by mid-2024 to mid/late-2025 agents would not be merged into main by repo maintainers, even after adjusting for noise" |
| 24 points | "about 24.2 percentage points (standard error: 2.7)", on the scale where human repairs = 100 |
| The bulbs of both towers | Figure 1, **read off by eye**, see [`data/metr_figure_1.json`](data/metr_figure_1.json). Our readings give a mean gap of 24.0. The error bars are wide, up to about 14 points either way |
| Reasons | Core functionality, breaks other code, code quality |
| "The current modification is doing the opposite of what it should and it's also missing two conditions." | Figure 6, a review of a pytest repair, 30 October 2025. The film shows the first part |
| Its own caveats | "We are not claiming that agents have a capability limitation"; "We are not comparing AI to humans in equal conditions. While models only have one attempt [...] human developers iterate with feedback in most cases"; "We are not claiming benchmarks have no signal". One set-up, no automatic checks, human repairs may be recognised, newest model is Claude Sonnet 4.5. The slower climb is "only weak evidence" |

## The replacement

| Claim | Source |
|---|---|
| **Who found it flawed: OpenAI itself**, 8 July 2026 | [*Separating signal from noise in coding evaluations*](https://openai.com/index/separating-signal-from-noise-coding-evaluations/): "we estimate that ~30% of SWE-bench Pro tasks are broken"; "we retract our earlier recommendation to adopt SWE-Bench Pro". Pipeline 200 of 731 (27.4%), people 249 (34.1%). Tests too strict, descriptions incomplete or misleading, tests that check too little |
| Earlier | Jonathan Gabor, [24 February 2026](https://www.lesswrong.com/posts/nAMhbz5sfpcynjPP5/swe-bench-pro-is-even-worse): "I audited 100 random Swe-Bench pro problems"; the 83 comes from Epoch AI's summary. His "issues" are broader than "broken", and Claude helped. Datacurve, 26 May 2026, as summarised by Epoch AI |
| "Flawed" | Epoch AI, reviews of [SWE-Bench Pro](https://epoch.ai/benchmarks/swe-bench-pro/review) (1 September 2026) and [SWE-bench Verified](https://epoch.ai/benchmarks/swe-bench-verified/review) (3 September 2026) |
| 79 to 57 percent (description only) | Zheng et al., [arXiv:2609.08149](https://arxiv.org/abs/2609.08149): GLM-5.2, 78.80 to 57.32. DeepSeek-V4-Pro hardly changed, 49.98 to 49.11 |
| The mended version | Dan et al., [arXiv:2610.24206](https://arxiv.org/abs/2610.24206), 16 October 2026, Scale AI (maker of SWE-bench Pro) and Reflection AI: "repaired or retired 480 of the 731 tasks"; 642 remain; "frontier agents resolve up to 99.4%" (Claude Opus 5 in Claude Code); Hard split of 51 tasks, 52.9 to 98.0%. "The protocol stops retrieval at test time, not memorization during training." The makers' own measurement |
| Claude Opus 5 with the network open: 32 of 642 runs contacted code hosts (description only) | Same, section 4.4 |
| Less than half | [FrontierCode 2.0](https://cognition.com/blog/frontier-code-2.0), Cognition, 27 October 2026: "the top-performing model at launch, Opus 5.5, scores only 47%". A weighted score; an answer that misses a "blocker" gets 0. Part of the grading is a language model: "An LLM reviews agent's diff against a natural-language prompt" ([first version](https://cognition.ai/blog/frontier-code)). Epoch AI's list: "Not enough info", 11 November 2026. On 27 December 2026 the chart on the 2.0 page showed Claude Fable 5.2 at 50.2, so the film says "when it came out" |

## Simulated, drawn or left out

- The towers between the named scores (2; 33, 75, 81, 97; METR's five pairs) are drawn, without values.
- The circus, the box, the book and the machines are drawings.
- In section 5, the two towers for GSM1k show only the falls (about 8 points, and hardly any). Their heights are drawn, as the screen says.
- Which lamps are lit, hatched or removed is drawn at random. Only their numbers are real: 45 of 2,294, 1,699 looked at, 138 and 82 of 500, 219 (30%), 480 and 642 of 731, 5 of 10,000, 32 of 47. "Roughly half" is drawn as 148 of 296.
- The next video's hook: the GPT-4 report "contains no further details about the architecture (including model size), hardware, training compute, dataset construction, training method, or similar", as quoted in the curriculum for 11.5. Not checked again here.

## Not confirmed

- A reply by the SWE-bench authors to OpenAI's decision, or by Scale AI to the July audit, apart from version 2 itself.
- FrontierCode's best score in December 2026. Other sites give 45.5 for the same model, so the film says "when it came out".
- How the models with 97 percent passed the flawed problems.
- That no later or better score on SWE-bench Verified has been published. The film says "by September".

## Corrections to the curriculum entry

- "Could sometimes reproduce the official solutions word for word" holds for some problems and after a good deal of coaxing.
- "Found flawed within months" is right: under five months, by the company that had recommended it.
- The first 2 percent and the later scores belong to two versions of the exam. The film changes the plate on the tower.
