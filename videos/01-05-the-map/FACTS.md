# 1.5 Where Are We Now? Checked facts

Read on 26 December 2026. Papers as PDF from arXiv, with PDF page numbers. **[R]** marks lines to re-check at every refresh (six months) and in the week of recording.

## Computed by us (`experiments/moon.py`, `data/moon.json`)
- **GPT-2 small** (released weights, 124 million parameters, nothing trained), prompt "How many days ago did people first land on the Moon?", always the top token, 80 tokens. The script quotes its first two sentences word for word: it repeats the second to the end of the run. Six draws with top-p 0.9 are saved too: none gives a number of days (one opens with "30 years?").
- **GPT-6.3 Astra** (`experiments/ask_today.py`, `data/answer.json`): asked on 26 December 2026 in a new conversation, thinking on, one tool (a clock), first answer. It called `get_current_date`, then answered as quoted, with the number in bold. Our sum agrees. Release on 11 December 2026: press reports, seen by the auditor. **[R]**
- **Days since the landing.** 20 July 1969 to 26 December 2026: 57 × 365 = 20,805; 14 leap days (1972 to 2024) make 20,819 to 20 July 2026; 159 more make **20,978**. Checked with Python's calendar. **[R]** Changes daily.
- The landing was on 20 July 1969, 20:17 UTC (from memory, standard; NASA page not opened). In Europe's local time it was partly 21 July, so an answer one day lower is defensible.

## Stage 1, reading
- DeepSeek-V4-Pro: 1.6 trillion parameters, 49 billion used per token, MIT licence, base model also released ([model card](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro), opened). 1.6 trillion / 124 million = 12,900, "about thirteen thousand". Width ratio of discs with those areas: 114. **[R]** "One of the largest you can download": Kimi K3 is reported at 2.8 trillion by the press, not checked.
- "No doubt that it knows how big the Moon is": our judgement, not tested.
- The two pages are invented kinds of page, tagged as illustration. They aren't model output.

## Stage 2, feedback
- Ouyang et al. 2022, OpenAI, arXiv:2203.02155. p. 3: "outputs from the 1.3B parameter InstructGPT model are preferred to outputs from the 175B GPT-3, despite having over 100x fewer parameters." Same architecture, differing only in the fine-tuning on human data (p. 3).
- Three steps (Figure 2, p. 3): imitation of written answers, a reward model trained on rankings, reinforcement learning. The script leaves out the reward model, which belongs to Part 6. The judges were hired labellers.

## Stage 3, thinking
- DeepSeek-AI, arXiv:2501.12948 v2, the version matching the paper in *Nature* 645, 633–638 (2025; citation seen in listings, *Nature* page not opened). p. 4: R1-Zero, trained from the DeepSeek-V3 base, went "from an initial 15.6% to 77.9%" on AIME 2024. AIME is a US high-school competition.
- Reward = right answer + format, equally weighted (p. 4), and the prompt asked for reasoning first, then the answer. The paper says it avoided "content-specific biases", hence "nobody showed it what good reasoning looks like". The problems also included code and logic, hence "many of them in maths".
- Working grew longer during training: Figure 1b, p. 4. The chart shows only the two end points, since we don't copy the curve.
- The first version (January 2025) gives 71.0% for the end point. We use the later one.

## Stage 4, tools
- That a model's text can't contain today's date follows from training ending earlier. Example: Gemini 4 Argon, released with a cutoff of March 2026 ([model card](https://deepmind.google/models/model-cards/gemini-4-argon/)). **[R]**
- "Chat apps often slip in the date": general knowledge, no source opened.

## How good is it?
- **Unit distance [R].** [OpenAI, 20 May 2026](https://openai.com/index/model-disproves-discrete-geometry-conjecture/): posed by Erdős in 1946; the "square grid" constructions were believed "essentially optimal"; an internal general-purpose reasoning model disproved this; "The proof has been checked by a group of external mathematicians", who wrote a companion paper (Alon, Gowers, Shankar, Tsimerman are quoted). The page is the maker's own. The auditor opened the companion paper: it gives a "human-verified version". No journal publication found. The improvement holds for infinitely many numbers of points.
- **The basket [R].** HumanoidDojo, arXiv:2612.11989, December 2026, a preprint. Task R07, "Bend down to lift a shopping basket from the floor and place it on the checkout" (task tables). Table 11, p. 26: GPT-6 Astra 0.0% success and 0.0 progress; 20 tries per task (p. 11). Xiaomi-Robotics-1, built for robots, 70% = 14 of 20. Over all 40 tasks: Astra 4.8%, the best model 30.8% (Table 1, p. 11). All **in simulation**. Astra was steering through tool calls, with separate controllers for the body and written lessons from two expert runs per task (pp. 10-11); the robot models were fine-tuned on demonstrations of these tasks (p. 10). GPT-6 Astra dates from 3 September 2026.
- **Puzzle games [R].** ARC Prize's [results page for Claude Sonnet 5.5](https://arcprize.org/results/anthropic-claude-sonnet-5-5) (opened): on ARC-AGI-3 "24.3% with the Standard harness at xhigh reasoning and 72.4% with the Provider Adapter harness at xhigh reasoning". ARC runs both. The adapter lets a model use its provider's own ways of keeping its reasoning and shortening long histories ([ARC, 3 September 2026](https://arcprize.org/blog/astra)). GPT-6 Astra shows the same gap, 62.7% and 98.6% at "max". Chosen for balance: the other results in the video are OpenAI's.

## Closed and open [R]
- **GPT:** the [GPT-6 Astra system card](https://deploymentsafety.openai.com/gpt-6-astra) says "trained on diverse datasets". No parameter count in the first half of the card, which is what we read; a third-party tracker says there is none at all.
- **Gemini:** the Gemini 4 Argon card gives a mixture-of-experts transformer, kinds of data and hardware, but no parameter count, data size or total compute.
- **Claude:** Anthropic's [transparency page](https://www.anthropic.com/transparency) gives kinds of data ("a proprietary mix"), no parameter count or architecture for the newest models (first half of the page read). Opus 5.6's own card was not opened.
- **Open weights:** DeepSeek as above. `moonshotai/Kimi-K3` and `Qwen/Qwen3.8-2.4T-A95B` are both listed on Hugging Face with their own licences (listing checked through its API on 26 December 2026). Hence "let you download the weights", not "open source". That they don't release their training text is general knowledge, not checked.
- **Olmo 3** ([Ai2, 20 November 2025](https://allenai.org/blog/olmo3)): weights, checkpoints, training data and code all released.

## Not used, for later videos
- [Remote Labor Index](https://labs.scale.com/leaderboard/rli), opened 26 December 2026: best score 52.9% of 240 freelance projects, against 2.5% at its launch in October 2025. `research/state_of_field.md` still has 41.3%. Useful for 9.x, 11.x and 14.x.

## Illustrations (tagged on screen)
The two pages in section 2, the ranked cards and the crowd in 3, the lattice in 6. The sum in sections 4 and 5 is ours, not a model's thinking. The city is a picture, not data: areas mean nothing.
