# Series Guide

The decisions every video shares, so that later videos can lean on earlier ones.

## Principles

1. **One question per video.** If it needs two, make two videos.
2. **Start concrete.** A puzzle, a failure or a strange result within the first 30 seconds. Never a definition or an agenda.
3. **Picture first, then the name, then the maths.** Viewers should feel they could have invented the idea.
4. **A toy you can see whole, then the real thing.** Show the idea in two dimensions or five tokens, then show the same picture computed from a real model.
5. **Say the wrong idea out loud, then break it.** Each video plans for one misconception.
6. **Move only what changes.** Every animation has a verb in the narration. Hold still for comparisons.
7. **Make the picture carry the idea.** Simulated, realistic figures are fine, so don't train a model just to get a curve. Label simulated charts, 2D projections and toy numbers "illustration". Never present an invented number as a paper's result or as something we measured.
8. **Pause before the reveal.** Give the viewer a moment to predict.
9. **Look back when it helps.** Bring an old idea back at the moment it's needed, with a one-line reminder. Recall questions go in the video description, so nothing delays the hook.
10. **Finish on the question the next video answers.** The map appears at the end of each part, never at the start.
11. **Bring your own angle.** 3Blue1Brown and Welch Labs have already covered several of these topics beautifully. Entries with an *Our angle* line say what we add.
12. **Vary the shape.** Not every video needs the same rhythm. Some are mysteries, some build a thing from parts, and some are a duel between two ideas. Leave out the "wrong idea" beat when it would feel forced.

## Voice

Calm, warm and curious, like a friend who has thought about this for a long time and isn't in a hurry. Around 170 words per minute, with real silence after a reveal. Connected sentences that carry the reasoning, in the manner of 3Blue1Brown and Welch Labs (see [`NARRATION.md`](NARRATION.md)). No hype, no "simply" or "obviously", and no reading out text that's on screen. When something is uncertain or disputed, say so in the same steady tone.

## Recurring examples

Use these before inventing new ones. Recognition is half the teaching.

| Example | Used for |
|---|---|
| **"She poured water from the bottle into the cup until the cup/bottle was…"** | Attention, the residual stream, the full forward pass (Part 2) |
| **GPT-2 small**, with its real weights | Every "now in a real model" moment. It runs on a laptop. |
| **Pocket**, one small model we imagine | Its curves and writing are made up and labelled "illustration"; never say we trained or measured it. It reads single characters. Introduced in 3.4, an assistant in 5.2, learns Countdown in 5.4, 5.8 and 7.3 |
| **Countdown: make 22 from 3, 5, 7** (27 paths, one winner) | The mechanics of reinforcement learning (5.4–5.8, 7.3). For anything about *generalising* or answer length, use many puzzles and Pocket. |
| **"7 × 8 = ?"** | The KL penalty and a judge that's wrong (6.2) |
| **The suitcase** as a fixed-size memory | The RNN bottleneck (1.7) and its return (10.7, 10.10). Memory only. |
| **The river** | The residual stream, and nothing else. Tokens sit on a *strip*. |
| **The chef and the pantry** | A 20-second way into 4.4. The roofline plot does the real work. |
| **The map** with fog | Introduced in 1.5, returns at the end of each part, completed in 14.7 |

**Don't bring back "The trophy didn't fit in the suitcase because it was too big."** It's a famous example, but in a left-to-right model the word "it" is processed before "big", so its vector can't depend on the answer. GPT-2 small also gets it wrong when "it" is swapped for the noun. It appears once, as a puzzle in 2.3.

**Pocket is imagined.** No network is trained for it. Where Parts 5 and 7 say "we train Pocket", show an illustration, and take any real result from a paper.

Runnable code for the Countdown and GPT-2 numbers is in [`research/toys/`](research/toys).

## Visual language

The same thing looks the same in every video, and every role has its own **shape** as well as its own colour.

**Axes.** Tokens run left to right. Layers run bottom to top. Time in training runs left to right on its own separate chart.

| Thing | Shape | Colour |
|---|---|---|
| Token | Rounded tile on a strip | Light grey `#F5F5F5` outline |
| Residual stream | River, rising through the layers | Blue `#3B82F6` |
| Query | Arrow with an open head | Orange `#FF9F43` |
| Key | Arrow with a solid head | Teal `#1FA59A` |
| Value | Small block carried along a beam | Violet `#C39BFF` |
| MLP | Wide block with a bend symbol | Slate `#5A6273`, light outline |
| Probability / policy | Solid bars | White `#F5F5F5` |
| Reference or teacher model | The same bars, dashed outline | White |
| Reward | Coin | Pale gold `#FFE680` |
| Mistake, loss, broken term | Cross or hatching | Red `#FF4D5E` |
| Gradient | Thin arrow running backwards (downwards) | White |
| Matrix | Grid, with its shape written beside it | One-colour scale. Two colours meeting at zero for signed values |

Background `#12141C`. These colours were checked in simulation for the common forms of colour blindness. The closest pair is teal and blue for the rare blue–yellow type, so those two should never differ by colour alone. Test everything again in the first pilot.

Put labels on the object they describe. Use one typeface, and one notation sheet for symbols shared by all videos. Paper videos use the same dark background with the page shown as a lit sheet, plus highlighter and red pen.

## Templates

### Concept video
Hook (30 s) → the obvious idea, and why it fails → the picture → the toy, worked by hand → the maths → the same thing in a real model → the misconception → recap in one image → next question.

**Paper-led concepts** tell the same lesson through the paper that introduced it, and add a closing minute on *what it changed* and *what aged*.

### 📄 Paper video
The timings are for a Medium. A **Short** keeps steps 1, 3, 4 and 7. A **Long** gives step 4 two or three figures.

1. One surprising line, figure or review (45 s)
2. What people believed before, at its strongest (2 min)
3. The claim in the authors' own words (1 min)
4. One figure or table, rebuilt live, with a pause to predict (4–5 min)
5. Red pen: baselines, noise, what's missing, what the authors admit (3 min)
6. What followed, and who corrected what (3 min)
7. Verdict card: *Claimed / Shown / Over-read as / Still in use* (1 min)
8. One page of the paper to read yourself (30 s)

Each paper is then pinned onto the family tree that's completed in 14.7. Stories need a source shown on screen, and disputes get both sides.

### 🗓️ State of the Field
- **Put the date in the title.** Publish updates as new editions and keep the old ones available.
- **Around 70% stable, 30% swappable.** Keep names and numbers in separate scenes, so a refresh re-renders only those.
- **Badge every number:** *measured independently*, *said by the maker*, *estimate* or *disputed*.
- **Never crown a best model.** List labs alphabetically and give each vendor claim its strongest caveat.
- **End with three testable predictions.** The next edition opens by scoring them.

**Refresh checklist**
1. List every name, number and claim in the current edition, and re-verify each at its original source.
2. Record what labs newly *disclosed* in the last six months.
3. For each driver of progress, find the best new evidence for *and* against.
4. Check which benchmarks have saturated or been found flawed.
5. Move each big claim along the ladder: announced → released → formally checked → reproduced → peer reviewed → used.
6. Score the old predictions and write three new ones.
7. Check the balance between labs, and make sure sceptics are represented.

Refresh early if a benchmark shown on screen is retired, a headline claim is confirmed or retracted, or a new design appears in models from three or more labs. Sources worth monitoring are listed in [`research/state_of_field.md`](research/state_of_field.md), section 6.2.

## Production

**Decide during the first pilot**
- **Animation tool.** Manim Community is the natural first candidate for programmatic maths animation.
- **Voice.** Voxtral TTS 3.1, voice `gb_jane_neutral`, through OpenRouter (chosen in a blind test of six voices). Kokoro `af_heart` is the backup and is free to run locally. `tools/speak.py` makes the narration one paragraph at a time and reuses saved ones, so plan on **one take**, and redo only the paragraphs that sound wrong. `tools/timing.py` moves finished animations onto a new recording. Keep a pronunciation list (Bahdanau, softmax, GRPO, Tsinghua, Zhipu…).

**For every video**
- **Word budget:** about 1,500 words for a Short, 2,500 for a Medium and 4,500 at most for a Long.
- **Reproducible shots:** scenes are code in the repo with fixed seeds. If one shows real data, include the script and the model version.
- **Citations on screen:** author, year and a short title in one corner whenever a result is shown.
- **Accessibility:** proper captions, text readable on a phone, nothing that flashes more than three times a second, and narration that makes sense without the picture for key steps.
- **Evergreen wording:** no "this month" or "the latest model" outside 🗓️ episodes.

## Licensing

Take inspiration from other creators, with credit, but don't copy their scenes. 3Blue1Brown's video code is CC BY-NC-SA, and reuse of clips is limited. Welch Labs' animation repository is MIT. Check the current terms before reusing anything.
