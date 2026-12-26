# Handoff: Making the Videos

*Written on 26 December 2026, for the agent that will produce the videos.*

This is background, not a production plan. The owner will work out that plan with you. Below is what they asked for, what exists, what has been decided and what hasn't.

## What the owner wants

- A series that teaches modern AI from the ground up: transformers, pretraining, post-training, RLHF, RLVR, agents and so on, from basics to intermediate. It's mostly for their own learning, but public for anyone who wants to watch.
- **The viewer** knows classical machine learning and statistics well, and is new to language models.
- **The feel:** 3Blue1Brown and Welch Labs. Visuals that do the explaining, a soothing voice, and the right amount of detail. Later videos build on earlier ones.
- Some videos are long and thorough, and others are short with a single idea.
- **Influential papers** get their own videos: the idea, and what it changed.
- **The current state of the field** gets dated episodes on what is actually working now.
- Videos stay conceptual, each with something to try. Full maths is welcome, always after the picture.
- Voice costs should stay relatively low.

## What exists

No scripts, animations or audio have been made yet. The repo holds the plan:

| Where | What |
|---|---|
| [`README.md`](README.md) | Overview, and an index of all 112 videos |
| [`curriculum/`](curriculum) | One entry per video: opening, content, key visual, misconception, sources |
| [`SERIES-GUIDE.md`](SERIES-GUIDE.md) | Visual language, colours, recurring examples, narration style, templates, word budgets |
| [`curriculum/papers.md`](curriculum/papers.md) | Which papers are covered where, and how they connect |
| [`research/`](research) | Background notes, plus scripts in `toys/` that reproduce the demo numbers |

**How it was made.** Research agents covered the topics and papers, then I wrote the curriculum. Four reviewers critiqued it: a target learner, a technical expert, a video producer and a fact-checker. I restructured it, and a fifth reviewer checked the result.

## Decided with the owner

- **Scope:** 112 videos, of which 68 form the ⭐ core path.
- **First video:** [4.3 · The Mirage](curriculum/part-04-scale.md), as a test of voice and style. It's short, stands mostly alone and has one clear visual.
- **Voice:** Voxtral TTS 3.1 (`gb_jane_neutral`), with Kokoro as the backup. One take of everything, redoing only disliked paragraphs, to stay near $26 for the series.
- **Order after 4.3:** down the curriculum from 1.1.

## Still open

- **The animation tool.** The series guide mentions Manim Community, but that's only my suggestion.
- **The production workflow:** the order after 4.3, who reviews what, and where finished videos are published.
- **Everything in the series guide** is a proposal the pilot should test. The owner hasn't gone through its details, such as colours and templates, with me.

## Voice: what I found

*Settled on 2026-12-26 with a blind test, see "Decided with the owner". The notes below are the earlier research.*

The whole series is about 35 hours, or roughly 2 million characters. These are costs for **one take of everything**. Allow two or three times as much for retakes.

| Model | Cost | Listener rating | Notes |
|---|---|---|---|
| Kokoro | about $1 on OpenRouter, or free locally | about 1060 | For drafts. Preset voices only |
| Voxtral TTS 3 | about $26 | about 1220 | On OpenRouter |
| Gemini 3.8 Flash TTS | about $29, or $57 from January 2027 | about 1280 | On OpenRouter. My first choice to test |
| ElevenLabs v4 Turbo | about $80 | about 1330–1345 | On OpenRouter. The highest rated of these |
| Fish Audio Drama 3 | about $30 | about 1280 | I didn't find it on OpenRouter |
| VoxCPM2 | free, on a GPU with about 8 GB of memory | not found | Can clone a voice, Apache-2.0 |

- **These figures come from search results.** I couldn't open the vendors' pages, so check prices and commercial terms before paying.
- **Suggested test:** the same two minutes of 4.3 with Gemini, ElevenLabs v4 Turbo and Voxtral, compared without knowing which is which. The owner could also record their own voice. They haven't said whether they want to.
- **Gemini's voice reportedly drifts in long recordings.** Generating one paragraph per request, with a fixed voice and no style instructions, is the suggested fix.
- **Work paragraph by paragraph with any model**, so a small script change doesn't mean redoing a whole video. Keep the voice easy to swap, and keep a pronunciation list.
- **Timing may shift between voices.** Animations timed to the Kokoro draft will need retiming to the final narration.
- **YouTube** allows AI narration, but mass-produced, repetitive videos can lose monetisation. Check its current rules on that and on AI disclosure.

## Before you script anything

1. **Check every on-screen number at its source.** arXiv was blocked in my environment, so references were checked through search listings and the papers themselves weren't read. Entries marked *Before scripting* carry a specific known risk.
2. **Test Pocket early.** Pocket is the small model we'd train in 3.4 and reuse in Parts 5–7. Nobody has checked that a model that small can solve any Countdown puzzles, and the plan depends on it.
3. **Compute visuals from real data** where possible, and label illustrations. The owner wants pictures that explain, not decoration.
4. **Don't use the "trophy and suitcase" sentence as the attention example.** It can't work in a model that only looks backwards. The bottle-and-cup sentence replaces it. The series guide explains why.
5. **Don't copy scenes** from 3Blue1Brown or Welch Labs. Where they've already covered a topic, the entry often has an *Our angle* line.
6. **Safety videos explain mechanisms only.** No working jailbreaks or recipes for misuse.

## Notes for 4.3

- Read Schaeffer et al. ([arXiv:2304.15004](https://arxiv.org/abs/2304.15004)) and Wei et al. ([arXiv:2206.07682](https://arxiv.org/abs/2206.07682)) in full first. Du et al. ([arXiv:2403.15796](https://arxiv.org/abs/2403.15796)) supports the "debunked goes too far" part.
- The entry lists 4.1 (scaling laws) as needed. If the pilot is shown on its own, it needs a sentence or two on "bigger models have lower loss".
- The key visual is one dataset morphing between two scoring rules, so it needs real data: either from the papers or from running several model sizes yourself.
- The digit example is plain arithmetic: 0.90¹⁰ ≈ 35%, 0.95¹⁰ ≈ 60%, 0.99¹⁰ ≈ 90%.
- A Short is 8–12 minutes, or about 1,500 words.

## Housekeeping

- The notes in `research/` predate the final structure. Their video numbers and part names **don't match** the curriculum.
- The README index and each entry's heading repeat the title, question, length and star. If you change one, change the other. I generated the index with a script that isn't in the repo.
- Add new videos at the end of a part, so existing numbers and cross-references stay valid.
- 🗓️ episodes go out of date. The series guide has a refresh checklist, and the facts behind them should be re-checked in the week of recording.
- The repo is public, so keep API keys and personal details out of it.
