# Series Guide

The decisions every video shares, so that later videos can lean on earlier ones.

## Principles

1. **One question per video.** If it needs two, make two videos.
2. **Start concrete.** A puzzle, a failure or a strange result within the first 30 seconds. Never a definition or an agenda.
3. **Picture first, then the name, then the maths.** Viewers should feel they could have invented the idea.
4. **A toy you can see whole, then the real thing.** Show the idea in two dimensions or five tokens, then show the same picture computed from a real model.
5. **Say the wrong idea out loud, then break it.** Each video plans for one misconception.
6. **Move only what changes.** Every animation has a verb in the narration. Hold still for comparisons.
7. **Real data wherever possible.** Label anything made up as "illustration" on screen.
8. **Pause before the reveal.** Give the viewer a moment to predict.
9. **Look back.** Open with one quick question from the previous video and one from several videos ago.
10. **Finish on the question the next video answers.**

## Voice

Calm, warm and curious, like a friend who has thought about this for a long time and isn't in a hurry. Around 150 words per minute, with real silence after a reveal. Short sentences. No hype, no "simply" or "obviously", and no reading out text that's on screen. When something is uncertain or disputed, say so in the same steady tone.

## Recurring examples

Use these before inventing new ones. Recognition is half the teaching.

| Example | Used for |
|---|---|
| **"The trophy didn't fit in the suitcase because it was too big."** | Attention, the residual stream, the full forward pass (Part 2) |
| **The suitcase** as a fixed-size memory | The RNN bottleneck (1.6), linear attention (8.6), residual streams (8.8) |
| **GPT-2 small**, with its real weights | Every "now in a real model" moment. It runs on a laptop. |
| **Pocket**, one small model we train ourselves | Pretrained in Part 3, turned into an assistant in Part 5, taught Countdown in Parts 5–7 |
| **Countdown: make 22 from 3, 5, 7** (27 paths, one winner) | All of reinforcement learning (5.4–5.8, 6.3, 7.3–7.6, 9.5) |
| **"7 × 8 = ?"** with four possible answers | One-step reward examples and the KL penalty (6.2) |
| **The chef and the pantry** | Compute vs memory traffic (4.5, 8.1–8.4) |
| **The map** with fog | Opens every part (1.2 to 14.5) |

Runnable code for the Countdown and 7 × 8 numbers is in [`research/toys/`](research/toys).

## Visual language

The same thing looks the same in every video.

| Thing | Look |
|---|---|
| Token | Rounded light-grey tile |
| Residual stream | Blue river, running left to right through the layers |
| Query / key / value | Amber / teal / violet |
| MLP | Warm orange block beside the river |
| Probability | White bars |
| Reward | Gold |
| Policy (the model being trained) | Green |
| Reference or teacher model | Dashed outline |
| Mistake, loss, broken term | Red |
| Paper videos | Paper texture, highlighter and red pen |

Use a dark background, one typeface, and labels placed on the object they describe. Never rely on colour alone: every role also has its own shape or label.

## Templates

### Concept video
Hook (30 s) → the obvious idea, and why it fails → the picture → the toy, worked by hand → the maths → the same thing in a real model → the misconception → recap in one image → next question.

**Paper-led concepts** tell the same lesson through the paper that introduced it, and add a closing minute on *what it changed* and *what aged*.

### 📄 Paper video
1. One surprising line, figure or review (45 s)
2. What people believed before, at its strongest (2 min)
3. The claim in the authors' own words (1 min)
4. One figure or table, rebuilt live, with a pause to predict (4–5 min)
5. Red pen: baselines, noise, what's missing, what the authors admit (3 min)
6. What followed, and who corrected what (3 min)
7. Verdict card: *Claimed / Shown / Over-read as / Still in use* (1 min)
8. One page of the paper to read yourself (30 s)

Each paper is then pinned onto the family tree that's completed in 14.5. Stories need a source shown on screen, and disputes get both sides.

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

## Licensing

Take inspiration from other creators, with credit, but don't copy their scenes. 3Blue1Brown's video code is CC BY-NC-SA, and reuse of clips is limited. Welch Labs' animation repository is MIT. Check the current terms before reusing anything.
