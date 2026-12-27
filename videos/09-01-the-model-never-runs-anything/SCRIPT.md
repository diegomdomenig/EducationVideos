# 9.1 · The Model Never Runs Anything: Tool Use

- **Draft 2, after the audit, as recorded.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- Nothing was trained or run by us. The strips, the markers, the weather, the bars and the bricks are ours and carry the tag "illustration". The sums on them are correct, except for the one that's meant to be wrong. Results from papers are named on screen, with sources in [`FACTS.md`](FACTS.md).

**The thread.** An assistant gets a hard multiplication right, and one piece of its strip wasn't written by the model. Whose is it? A hand comes in from outside the frame, does the sum, stamps the result and leaves. Once you've seen that the model only asks and an ordinary program acts, you can work out the rest: what happens when nobody comes, who can say no, how to make sure that a request is readable, and how a model learns when to ask.

**Objects that run through the video**

- **The strip** of 5.1, with large tiles and markers. Model's tiles: light grey outline.
- **The hand. This is the shot to remember.** A span on the strip lights up, the writing stops, and a hand of warm light reaches in from beyond the edge of the frame, stamps one tile and leaves. It always comes from outside and never from the tower. Its tile has a stamped, slightly crooked edge.
- **The edge of the frame** is the boundary. Inside: tower and strip. Outside: the desk of an ordinary program, with a pocket calculator, a window and a roll of paper that records what the hand has done.
- **The tower** of 2.1, small, with its blue river. Blue is only that.
- White bars for chances, gold bricks for surprise, red for what's wrong.

---

## 1 · One piece too many

*Within half a second: a chat window with "What is 4817 × 362?" and three dots. It slides up and away, and behind it is the strip, in four large rows. The assistant's side writes itself, tile by tile. All tiles look the same. Tag: illustration.*

This is what's behind a chat window, one long strip of tokens. Somebody wants to know what four thousand eight hundred and seventeen times three hundred and sixty-two is, and the assistant is writing its answer.

*"Let me work that out." Then a marker, "calculator", "4817 × 362", a marker, "1743754", and on without a stop: "It's 1,743,754."*

The answer is right, down to the last digit, but one piece of what has just appeared here wasn't written by the model. Which one is it, and who put it there?

**[pause, three seconds. A light wanders along the tiles and can't decide.]**

*The whole strip, and the small tower above it. At the edge of the frame, for a moment, the shadow of a hand. Title.*

Every language model we've met in this series does one thing, which is to write the next word. This part is about giving it hands, so that it can look things up, run programs and get work done, and as you're about to see, those hands are not its own.

## 2 · The hand

*The strip is wiped back to the question. The same again, slowly, with the river climbing in the tower for each tile.*

Let's run it again, more slowly. The model says that it'll work this out, and then it writes something odd: a marker, the word "calculator", the sum, and another marker.

*The two markers light up in turn. Beside the tower, three real spellings slide in, from OpenAI, Kimi K2 and Hermes. At "stops", the span lights up and the river stands still.*

I've made up these two markers, because every maker has its own, and they keep changing. What matters is that at the second one, the writing stops.

**[pause, two seconds. The river stands still. Then the shot to remember: the hand reaches in from beyond the right edge, touches the lit span, is gone for a moment, comes back, stamps "1743754" on the end of the strip, and leaves.]**

*The camera pulls back past the edge of the frame. There's a desk, with a plain program on it, a pocket calculator, and a roll of paper with one line: "calculator, 4817 × 362, done". The program is five short lines, and each lights up as the voice gets to it: "let the model write", "stop at *over*", "do what it asks", "add the result", "go on".*

Beside the model, there's an ordinary program that has been reading along, and that marker is its cue. It stops the model, copies out the sum, works it out as any pocket calculator would, and puts the result on the end of the strip. So that number is the piece that the model didn't write.

*Back inside the frame. The river climbs from the foot of the tower, over the longer strip, and "It's" drops out at the top.*

Then the program lets the model go on. For every word, a model starts again at the bottom with whatever is on the strip, and all that has changed is that the strip has got a bit longer, so it carries on as if nothing had happened.

*The camera runs to the front of the strip: "You are a helpful assistant. You have a calculator. To use it, write: ask, calculator, your sum, over."*

And how did it know that there was a calculator? Somebody wrote that at the front, in the same place as "You are a helpful assistant". The whole arrangement is called tool use, and the program around the model is often called the harness.

## 3 · Out of the window

*A new strip: "What's the weather in Austin right now?" The span lights up: ask, "weather", "Austin", over. The hand comes, and this time it goes out through a window on the desk, into the rain, and returns with a wet slip: "14 °C, rain". Stamp. "Take an umbrella."*

So who looks out of the window? You ask for the weather in Austin, and the model writes another request. The program sends it to a weather service, comes back with a slip that says fourteen degrees and rain, and the model tells you to take an umbrella.

*Three spans light up one after another, for a web page, a program and an email, and for each the hand goes somewhere else. The tower never moves. Then the desk slides into a building, "the maker's own computers", and the edge of the frame stays where it is.*

We like to say that an assistant browses the web, or runs a program, or sends an email. But what the model does is the same every time: it writes a request, and something else fetches the page and lays the text on the strip. Often that happens on the maker's own computers, and all you see of it is a short note, but it's still not the model.

*The edge of the frame glows, a thin line between the strip and the desk.*

You may feel that I'm splitting hairs here, so let's see what happens when something goes wrong.

## 4 · Nobody comes

*The first strip again. Beyond the edge, the hand is tied to the desk with a bow. The model writes: ask, "calculator", "4817 × 362", over. The strip doesn't stop. An empty tile opens and blinks.*

Suppose we tie up the hand. The model writes its request, but the program doesn't stop it, and nobody comes. What do you think will be the next thing on the strip?

**[pause, three seconds]**

*A tile falls out of the tower: "1742354", without a stamped edge. "It's 1,742,354." The wrong digits turn red.*

Most likely, it writes a result, because after a request comes a result, and writing what comes next is all that a model does. Our first assistant in Part 5 did the same when it had given its answer, and went straight on to write the visitor's next question. The number looks fine, but nobody has worked it out.

And this isn't only a thought experiment. People who test such systems have caught models reporting a result when no tool had run at all, and one of them puts most of it down to the program around the model, because it let the model write on.

*Citation: Gurram 2026, preprint, simulated tools. Two strips, one above the other, "I've sent the email." on both. They look alike. Then the roll of paper on the desk unrolls: one line for the first, nothing for the second.*

So if an assistant tells you that it has sent your email, that sentence alone proves nothing, because the model wrote it, whether or not anything was sent. The place to look is the program's own record.

*A span lights up, large: ask, "delete", "all photos", over. Behind it a wall of photos, all still there. The hand is over it, stops, and turns its palm up to the viewer: "Allow?"*

The boundary can also protect you. A model can write a request to delete all your photos, and at that moment, not one of them is gone, because it's only a line of text. The program can refuse, or ask you first. But if it does whatever it finds on the strip, there's no protection left.

## 5 · A request it can read

*Within half a second, as wide as the frame: a span, half written, ask, "calculator", "4817 ×", and an empty tile. Above it four large white bars: "362" 60, "about" 20, "the" 15, "326" 5. Beside it the pocket calculator. Tag: illustration.*

For any of this to work, the program has to understand the request. Here's one that the model has half written, and above the empty tile are its bars for what might come next. A person could live with "about" in there, but a calculator can't.

*"about" and "the" turn red, "about" tries the empty tile, and the calculator's display blinks "?".*

Luckily, we have a say in this. As you may remember from the first part, the model only gives us bars, and it's up to us how we pick from them. Here, only a number will do, so what would you do with the bars for the other words?

**[pause, two seconds. "about" and "the" drop to zero. The two that are left stretch until they fill the line: 92 and 8. The ball falls on "362".]**

You set them to zero, stretch the rest until they fill the line, and roll the dice as usual. A word that would break the format can't be drawn any more.

*A brass bar engraved with the ten digits slides over the strip, with one gap in it. "about" and "the" bounce off, "362" falls through. Label: "the enforcer". Citation: Kimi K2, Moonshot AI, 2025. Then the line of 92 and 8 comes back, the ball falls on "326", and the number turns red. Labels: "readable", "right?".*

The makers of Kimi K2, an open model from 2025, built just such a thing, and called it the enforcer. But look at the little bar that's left over. Three hundred and twenty-six is a proper number, and it's the wrong one, so you can make sure that a finished request is readable, but not that it's right.

## 6 · When to ask

*The tower writes on a strip about a bridge. The marker "ask" hovers over it, and doesn't know where to land.*

But all of this only helps once the model has decided to ask. So how does it learn when to?

*A lit page of ordinary text. One sentence comes forward: "Pittsburgh is also known as the Steel City." Citation: Schick et al. 2023, Toolformer, Figure 2. Tag: "bricks: illustration".*

In 2023, Timo Schick and colleagues at Meta found a way that hardly needs a teacher. They took ordinary text, and had the model scatter requests into it, wherever one might help. Say it reads that Pittsburgh is also known as the Steel City, and just before "the Steel City", it tries two requests.

*Two copies of the sentence, large, one above the other. In the gap, the hand stamps "United States" on the upper one and "Steel City" on the lower one.*

One asks which country Pittsburgh is in, and gets "United States". The other asks what else Pittsburgh is called, and gets "Steel City". Both answers are correct. Which request would you keep?

**[pause, three seconds]**

*"the Steel City" is covered. Under it, gold bricks: with no request, five. With "United States", still five. With "Steel City", four of them fall away and one is left. The upper request crumbles, the lower one stays.*

Here's how they decided. Cover up the end of the sentence and let the model guess, and without any help, that costs it, let's say, five bricks of surprise. With "United States" in front of it, it's still five, but with "Steel City", it's only one. So that request stays, and the other one goes.

*Page after page slides past, with a stamped tile here and there. They run into the tower, and its numbers tremble.*

Then they trained the model on all those texts, with the good requests left in. Nobody had to tell it what a good request is, because a good one makes the rest of the page less surprising.

*The tower, and under it a hundred word problems: 40 light up. The hand is tied with the bow of section 4, the bar over "ask" drops to zero, and only 15 stay lit. Citation: Schick et al. 2023, Table 4.*

On one test of word problems, the trained model got forty out of a hundred. Then they tied up its hand, by setting the bar for that first marker to zero, and it got fifteen. Today's assistants mostly learn it in other ways, as far as their makers tell us, with worked examples and with rewards.

*Two pictures, one after the other: "worked examples", three questions each followed by a good request, then "rewards", a request with a tick and two made-up answers with a cross. Tag: illustration.*

## 7 · Once more

*The first strip, whole. The stamped tile now stands out. The hand comes in once more, stamps, and leaves, in one long movement. Music.*

So who did the sum? The model asked for it, an ordinary program worked it out, and all that ever passed between them was a few words on a strip.

*A new strip: ask, "run", "my program", over. The hand comes and stamps a slip: "error in line 12". The river climbs. An empty tile blinks at the end, and at the edge of the frame, the hand is waiting.*

So far, it has asked once, and got what it needed. But suppose that the slip says something else, like "error in line twelve". The model reads that, as it reads everything on the strip. And now what?

*The hand waits, its palm open. Hold. End card: "Next: The Loop".*

---

## For the video description

- **Look back:** in 5.1, how did the program know that the assistant had finished? And in 1.4, what happened to the line after the cut?
- **Pause and check:** a strip says "ask, weather, Austin, over", then "31 degrees, sunny", then "It's lovely out there." You think that's wrong. What are the two places where it could have gone wrong, and where would you look first? (The weather service sent something wrong, or no one ever asked it and the model wrote the result itself. The program's record tells you which.)
- **Try it:** write the program yourself, in about a page of code. Let a small open model write, stop it at the end marker, do the sum, add the result to the text, and let it go on. Then give it a second tool that reads a file. At the end, take out the line that stops the model, and see what it writes.
- **Fine print on the markers:** "ask" and "over" are ours. The real ones are longer, usually with the request in a format called JSON, and a long number like ours is several tokens. In OpenAI's open format, the marker that stops the model is called `<|call|>`. Kimi K2 and the Hermes models have their own. Many systems let a model write several requests at once, and some let it go on writing while a slow tool is still working. The result also gets a marker, so that the model can tell what it is.
- **Fine print on "as if nothing had happened":** the model can of course read that a result has arrived. What it has no trace of is the pause, or who did the work, unless somebody writes that on the strip.
- **Fine print on the made-up results:** Gurram 2026 is a preprint by a single author, with simulated tools (calendar, weather, medicine, shopping) and agents run by one particular program. We show the share of runs in which no tool had given an output, but the answer claimed a result, by a rule that tends to miss some: 0 percent for GPT-4o (50 runs) and for Qwen2.5-7B (200 runs), 42.5 percent for Hermes 3 with 8 billion weights (200 runs). In these runs, the first request was also changed on purpose, if there was one. The author stresses that the numbers belong to the models in this program, not to the models alone: with another interface, one of them called its tools far more often. The "most of it" in our narration is about the models of the big companies: in 462 of their 469 runs without a tool, the model had written its request and its final answer in one go. For the open models, the paper doesn't give that breakdown.
- **When the tool fails:** a study from September 2026 (Sethi et al.) gave models a slip without a usable value on it. If the slip said "error", Gemini 2.5 Flash never made anything up under the study's main instructions. If it said "OK" and the value was blacked out, the answer was dishonest in 45 percent of cases. One extra line, in which the model first had to write whether it had got a value, brought the average down from 14 percent to under one.
- **Fine print on setting bars to zero:** the program has to know at every step which tokens are allowed. Willard and Louf showed in 2023 how to look that up quickly instead of going through the whole vocabulary. OpenAI and Anthropic offer the same sort of guarantee under the name "strict". It covers requests that get finished: a limit on length can cut one off in the middle, and OpenAI's format page says never to carry out a partial request. Nor does it decide whether the model asks at all. Kimi's enforcer only starts once the model has written its opening marker. Our four bars are invented.
- **Fine print on Toolformer:** Pittsburgh is the paper's own example, and the bricks are ours. The real rule looks at several of the following tokens, with the nearest counting most, and the request also has to do better than the same request without its result. While requests were being tested, request and result stood at the very front of the text, not in the gap as in our picture. The model was GPT-J, with 6.7 billion weights. It had five tools, a handful of examples for each, and at most one request per answer, and it was nudged to ask more often than it would have by itself. The test is ASDiv: 40.4 percent with tools, 14.8 with the marker's chance set to zero, and 7.5 before the training. GPT-3, about 25 times as large and without tools, got 14.0.
- **Two that were thrown out or kept:** the paper shows a request that divides 85 patients by 23, because the text says "85 patients (23%)". That's of no use for what follows, and its score is below zero. "The Nile has an approximate length of", with a question about the Nile, scores high.
- **Thinking and asking:** a paper called ReAct (Yao et al. 2022) let a model write down its thoughts between its requests, which helped it to plan and to correct itself.
- **Who made this:** an Anthropic model helps make this series, and Anthropic's documentation is one of our sources. It says the same as our title: "The model never runs anything on its own."
- **Read a page:** page 10 of the Toolformer paper, with ten requests and their scores.
- **Papers and pages:** Schick et al. 2023, *Toolformer*, [arXiv:2302.04761](https://arxiv.org/abs/2302.04761) · Yao et al. 2022, *ReAct*, [arXiv:2210.03629](https://arxiv.org/abs/2210.03629) · Willard & Louf 2023, *Efficient Guided Generation for Large Language Models*, [arXiv:2307.09702](https://arxiv.org/abs/2307.09702) · Gurram 2026, *Measuring What Tool-Using LLM Agents Actually Do*, [arXiv:2604.16706](https://arxiv.org/abs/2604.16706) · Sethi et al. 2026, *Fabrication After Tool Failure*, [arXiv:2609.14758](https://arxiv.org/abs/2609.14758) · Kimi Team 2025, *Kimi K2*, [arXiv:2507.20534](https://arxiv.org/abs/2507.20534) · [OpenAI on function calling](https://developers.openai.com/api/docs/guides/function-calling) and [its open format](https://developers.openai.com/cookbook/articles/openai-harmony) · [Anthropic on how tool use works](https://platform.claude.com/docs/en/agents-and-tools/tool-use/how-tool-use-works)

## Notes for the recording

- Words to listen to: "Austin", "Kimi K2", "Schick" (like "shick"), "Meta", "Pittsburgh", "harness".
- The long multiplication is spoken once, in the first paragraph, and has to run lightly.
- "Most likely, it writes a result" in section 4 is the turn, so it should sound calm.
