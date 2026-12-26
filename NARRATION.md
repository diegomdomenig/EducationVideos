# How the narration should sound

The owner wants our scripts to explain and speak the way **3Blue1Brown** and **Welch Labs** do, with a similar structure and manner (decided on 2026-12-26). This applies to every script from 1.4 on. The guide comes from reading ten 3Blue1Brown transcripts and seven from Welch Labs.

**Learn the manner, never the words.** Don't reuse their sentences, jokes, signature phrases, examples or scenes. If a passage of yours could be recognised as one of theirs, rewrite it.

## Before you write

Read at least two transcripts in full from each channel, one of them close to your topic. They sit in `research/style/transcripts/`, which exists only on the owner's computer because the texts belong to their authors. Never commit or quote them. As you read, ask of each paragraph what job it does: set up a goal, give an example, answer a doubt, name a thing, or hand over to the next step.

## The biggest change: connected explanation

Our first four scripts read like captions. A string of tiny sentences sounds dramatic for a minute and tiring for ten, and it hides the reasoning, because the "because", "which means" and "so" are missing.

| | Typical sentence | Six words or fewer | "I", per 1,000 words |
|---|---|---|---|
| 3Blue1Brown | 21–29 words | 1–8% | 6–11 |
| Welch Labs | 15–18 words | 4–12% | 3–8 |
| Our first four | 7–8 words | 36–44% | 1–2 |

**Aim for a typical sentence of 15 to 22 words, and at most one in ten with six words or fewer.** These are checks for afterwards, not a recipe: vary the length, keep each sentence easy to follow by ear, and save the very short ones for a real turn. Run `python3 tools/prose.py videos/<video>` to see where you stand.

An example, from our own 1.2:

> *Captions:* "This node takes both numbers, multiplies each by a weight, and adds them up. The weights are one and one, so it gets two. It's counting the negatives."
>
> *Explanation:* "What this first node does is take both of those numbers, multiply each one by a weight, and add up the results. I've set both weights to one here, so for our sentence it comes out as two, and if you try the other three sentences you'll see that all it's really doing is counting how many negatives there are."

The second one says why, invites the viewer to try something, and admits that a person made a choice.

## What 3Blue1Brown does

- **Opens on something specific**, says what's surprising about it, then says plainly what this video will do and what you should come away with.
- **Motivates before defining.** You meet the problem, feel why the obvious approach falls short, and only then get the new idea, which now feels like something you could have come up with yourself.
- **Starts with a loose picture and tightens it.** First a deliberately rough version ("for now, just think of it as a thing that holds a number"), later the exact one, with a reminder of what changed.
- **Talks to one person.** "You" and "you and I" throughout, with "I" for choices, opinions and honest admissions, such as a number picked because it fits the screen.
- **Voices the viewer's doubt** at the moment it arises, takes it seriously, and answers it.
- **Says the same thing twice in different ways**: once in the picture, once in symbols, and says that they are the same.
- **Tells you where you are.** Short recaps, a word on what's being skipped and why, and a pointer to where it will come back.
- **Asks you to pause and work something out**, and means it.

## What Welch Labs does

- **Opens with a puzzle that has stakes**: a person who was wrong, a result that shouldn't work, a plot in every textbook that turns out to be false. The question stays open and is answered near the end.
- **Tells it as a story of discovery.** Named people, dates, what they believed, what they tried, and what happened next. The history does explanatory work.
- **Works through one real case with real numbers**, step by step: change this value, run it again, see what the output does. General statements come after the worked case.
- **Says "we" and "let's"** while doing the work together, like someone at a bench.
- **Walks through a figure before using it**: what the x-axis is, what the y-axis is, what one point means, then the pattern.
- **Breaks the picture on purpose.** It builds an intuition, uses it, then shows where it fails, and that failure drives the next section.
- **Closes by returning to the opening question** with what we now know, and states honestly what's still not understood.

## Putting them together: the usual shape

1. **Hook (30–60 seconds).** A concrete case and an open question with stakes. Then one or two sentences on where we're going.
2. **The simplest case**, worked through by hand with real numbers.
3. **The obvious idea, and why it breaks.** Voice the doubt.
4. **The better idea**, arriving as the answer to that problem, first as a picture, then in symbols.
5. **Scale up** to the real thing, and say what stayed the same and what changed.
6. **Where it fails or what isn't known**, including who found out and how.
7. **Back to the opening question**, answered, and a natural step to the next video.

Pick the lead by topic: a mechanism or a piece of mathematics leans towards 3Blue1Brown, a paper or a discovery towards Welch Labs. Not every video needs all seven steps.

## Keep from our own videos

- Real pauses before a reveal, and letting the viewer guess.
- Labels on anything simulated, and honest limits. "I" is the narrator of the series: don't invent personal anecdotes, experiments we didn't run or feelings about real people.
- Plain words, no hype, no "simply" or "obviously".
- The owner's preference for a brisk pace. Connected sentences aren't padding: cut whole points rather than the words that link them. The word limits in [`PRODUCTION.md`](PRODUCTION.md) still hold.
- Numbers and symbols written for the ear. Break a sentence that has more than one number to hold in mind.

## For the auditor

Read the transcripts first too. Then ask whether the script explains or merely announces, whether each step follows from the one before, whether a doubt goes unanswered, and whether any passage comes too close to an original.
