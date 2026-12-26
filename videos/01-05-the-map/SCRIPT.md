# 1.5 · Where Are We Now? A Map of the Field (December 2026)

- **Draft 1, before the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- GPT-2's answer is its real output, run by [`experiments/moon.py`](experiments/moon.py) with the result in [`data/moon.json`](data/moon.json). Everything else is sourced in [`FACTS.md`](FACTS.md), which also lists what to refresh. Invented pictures carry the tag "illustration" on screen.
- **One gap is open: `[GAP 1]`, a current model's real answer.** What to ask for is in the notes at the end. No model output here is invented.

**Objects that return**

- **The wheel.** The three-step wheel that ended 1.4: *predict, choose, add*. A white light runs round it, and one token drops out per lap. It never changes shape in this video. That is the point.
- **The question.** One strip of tiles: *How many days ago did people first land on the Moon?* Every stage gets the same strip.
- **The rings.** Each stage builds one ring around the wheel, outwards from the centre: **base model, feedback, thinking, tools**. Each ring draws itself like a wall going up, seen from above.
- **The city.** At the end the camera pulls back, and the rings turn out to be the walls of a city at night, seen from high above, with fog over nearly all of it. This is the shot to remember, and it returns at the end of every part. Its plan is in the notes at the end.

---

## 1 · Two machines, one question

*Within half a second: two identical wheels side by side, each with a light running round. Under the left one "GPT-2 small, 2019". Under the right one the model's name and the date of the answer. One strip slides in and splits in two, one copy for each:* How many days ago did people first land on the Moon?

Here are two machines that go round the same wheel. They predict the next token, choose one, add it to the text, and start again. The one on the left is our GPT-2 from 2019, and the one on the right is a model from this December. Let's ask them both the same question. How many days ago did people first land on the Moon?

*The left wheel turns and the text types itself. Tag: "always the top word". As the third sentence appears, it repeats, and the repeats fade down into a groove like the one in 1.4.*

GPT-2 goes first. "The Moon is a very small planet, about the size of Earth. It is about the size of a small island. It is about the size of a small island."

**[pause]**

*The right wheel turns.* **[GAP 1: the real answer, typed out in full or cut at a sentence, with model, date and settings as a tag. The number in it lights up gold.]**

And here is the one from this December.

**[pause, long enough to read it]**

*The two answers stay on screen. Between them, a dark gap opens. Title.*

It's the same wheel on both sides, so where does the difference come from? It comes in four stages, and nearly everything in this series is about one of them. Let's build them up around the wheel, and see what each one does to our question.

## 2 · A lot of reading

*One wheel alone, centred. Pages stream into it from all sides and a first ring draws itself around it: "base model".*

The first stage is reading. You take a network that knows nothing, show it an enormous amount of text, and have it guess the next token again and again, nudging its weights after every mistake. This is called pretraining, and what comes out is a base model.

*Two dots to scale by area. A speck: "GPT-2 small, 124 million weights". A disc 114 times as wide fills the screen and runs off it: "DeepSeek V4 Pro, 1.6 trillion".*

GPT-2 is a base model too, but a tiny one. One of the largest models you can download today has about thirteen thousand times as many weights, and there's no doubt that it knows how big the Moon is.

*Our question strip lies on three lit pages, one after another. A quiz sheet: the next line is another question. A school worksheet: the next line is empty dots. A forum: the next line is "Good question, I was wondering too". Tag: "illustration: kinds of page, not a model's output".*

But knowing isn't the same as answering. A base model has learned to continue pages, so think about the pages where our question might appear. On a quiz sheet, what comes next is question two, and on a worksheet it's a dotted line. Those are good predictions, and they're no use to you at all.

## 3 · Learning from feedback

*A second ring begins to rise around the first: "feedback". Four answer cards come out of the wheel, and a hand sorts them from best to worst. Thin white arrows run back inwards to the weights.*

So the second stage teaches it which continuation we want. People write good answers for it to imitate, then the model writes several of its own, people rank them, and the weights are nudged towards the kind of answer that wins. The nudging from people's rankings is called RLHF, reinforcement learning from human feedback.

*A scale with two dishes. On the left, a small disc: "1.3 billion weights, with feedback". On the right, one more than ten times as wide: "175 billion, without".* **[pause]** *The scale tips to the small one. Citation: Ouyang et al. 2022.*

You might wonder how much that can matter, next to all that reading. In 2022, a team at OpenAI showed people answers from two models, one trained with feedback and one without. The one without was more than a hundred times bigger, and people preferred the small one.

*The strip again. The three pages slide away, and an empty reply box opens under the question, with a blinking cursor and the outline of a single number.*

Now our question gets a reply instead of another question. But look at what we're asking for. If the reply starts with the number, the model has to come up with it straight away, with nothing worked out on the page.

## 4 · Time to think

*A third ring: "thinking". The wheel speeds up, and lines of working stack up below it in grey, one at a time. Tag: "our own working".*

You wouldn't do it like that either. You'd take a piece of paper, and the third stage gives the model some. It may write as much as it likes before it answers, so let's do the sum the way it might.

*57 × 365 = 20,805. Then + 14 leap days = 20,819. Each result glows, and a light carries it into the next line.*

From July 1969 to July 2026 is fifty-seven years, which makes twenty thousand, eight hundred and five days. There were fourteen leap days in between, so we add those. Each line is easy once the one above it has been written down, and that's why this helps. The wheel hasn't changed, but the text it reads now has the working in it.

*A chart. Left to right: training. Upwards: share of problems solved, 0 to 100%. Only the start and the end are marked: 15.6% and 77.9%, joined by a dashed line, "path not shown". Citation: DeepSeek-AI, Nature 2025.*

Models can learn to use that paper. In 2025, a company called DeepSeek took a base model and gave it maths problems with answers a program could check. It was rewarded for being right and for keeping its working separate, and nobody told it how to think. On a hard school competition it went from solving about sixteen percent to seventy-eight, and its working grew longer along the way.

*The checking program stamps a tick. The word "RLVR" writes itself beside it.*

That is feedback again, but from a checker instead of a person. You'll hear it called RLVR, reinforcement learning with verifiable rewards.

## 5 · Reaching outside

*Back to the working: 20,819 + ▢. The light runs up to the empty box and stops. A calendar with its pages blank.*

There's one line missing from our sum, because we still have to add the days since July. How many is that? See if you can tell what the model would need.

**[pause, two seconds]**

*The wheel turns faster and faster, and the box stays empty.*

No amount of thinking will tell you, because it depends on what day it is. The model's reading stopped months ago, and today's date isn't in it.

*A fourth ring: "tools". The wheel writes a tile in a different outline:* ask: today's date. *An arm of light carries it out through the rings to a small clock, and a new tile comes back and joins the strip:* 26 December 2026. *Then 20,819 + 159 = 20,978, in gold.*

So the fourth stage gives it tools. The model writes a request, an ordinary program outside carries it out, and the result is pasted into the text, where the wheel picks it up like any other words. It's a hundred and fifty-nine days, and that makes twenty thousand, nine hundred and seventy-eight.

*The arm keeps going round: ask, get, carry on. Around it, "agent". Beside the clock appear a search box, a file and a terminal.*

Chat apps often slip in the date before you've even asked. But swap the clock for a search engine or a computer that runs code, let it keep going until the job is done, and you have what people call an agent.

## 6 · How good is it?

*The four rings, complete, small on the left. On the right, black. Points appear, and pairs exactly one unit apart are joined by thin lines, growing into a glowing lattice. "Erdős, 1946". Tag: "illustration: the old grid idea, not the new construction".*

How far does that get you? In 1946 the mathematician Paul Erdős asked how many pairs of points can sit exactly one step apart, and for nearly eighty years most people believed that a kind of square grid was about the best you could do. In May, an OpenAI model found something better, and outside mathematicians checked the proof.

*Cut. A simulated shop, drawn plainly: a robot, a basket on the floor, a counter. The robot bends, reaches, misses. Twenty small boxes fill with crosses. Citation: HumanoidDojo, 2026. "In simulation. The best robot model there: 14 of 20."*

And this December, researchers let GPT-6 Astra, one of the strongest models around, steer a simulated robot. The job was to pick up a shopping basket and put it on the counter, and in twenty tries it didn't manage it once.

**[pause]**

*Two bars rise beside each other, both labelled "GPT-6 Astra, same setting": 62.7% "standard software", 98.6% "its maker's software". Badge: "measured by the test's authors". Citation: ARC Prize, September 2026.*

So which model is the best? I don't think that question has an answer, because even a single model doesn't have a single score. On a set of puzzle games, that same Astra got sixty-three percent with the standard software around it, and ninety-nine with software that let it keep its earlier thinking. Tests like these are called evals, and whenever you see one, ask what was tested, and what was wrapped around the model.

## 7 · The city

*Two shelves, names in alphabetical order. "Closed": Claude (Anthropic), Gemini (Google), GPT (OpenAI). These are sealed boxes. "Open weights": DeepSeek, Kimi, Qwen. These are glass boxes full of numbers, but the slot marked "training data" is dark. A third, "fully open": Olmo (Ai2), lit all the way through. Corner: "as of December 2026".*

I should also tell you what we can't see. For Claude, Gemini and GPT, the companies describe the training in outline, but not how many weights there are, or exactly what they read. Others, such as DeepSeek, Kimi and Qwen, let you download the weights, and a few, like Olmo, publish the training text as well. Most of what we can explain in detail comes from those open ones.

*The shelves sink. The four rings stand alone around the wheel. Then the camera pulls back and up, slowly. The rings have rooftops. They are walls, with streets between them, and tiny windows. The wheel is the light on the central square. As we rise, fog rolls in from the edges and covers everything but the square.*

**[pause, three seconds]**

Now let's step back and look at what we've built. It's a city, with the wheel in the middle and a ring for every stage, and almost all of it is still in fog.

*Districts light up one after another and dim again as they are named, each with its part number. Then three straight avenues that cut through every ring: "8 Looking inside", "11 Measuring", "12 When it goes wrong". Then the pipes below glow for a moment, the island, and the hills.*

Each part of this series clears one district. The first four are about the base model, two more are about feedback, then come thinking and tools. And these long avenues cross every ring, because at each stage you have to ask what's going on inside, how you'd measure it, and what could go wrong. There's machinery under the streets that makes it all run fast enough, an island where the same ideas meet pictures and sound, and hills at the edge that nobody has mapped yet. At the end of every part we'll come back up here and see how much has cleared.

*The camera drops back towards the square. The two answers from the opening float over it once more, and the four rings pulse in turn between them.*

So that's what lies between those two answers. The wheel stayed as it was, and what changed is what it had read, what it was rewarded for, how long it could write, and what it could reach.

*Fog closes in. In the lit first district, one arrow from 1.3 glimmers: king, man, woman, and a question mark.*

You'll meet a lot of claims in this city, though, and it's easy to pass one on without checking it. So let's practise on a famous one, that king minus man plus woman makes queen, and find out whether it's true.

*End card: "Next: Is King − Man + Woman Really Queen?"*

---

## Notes for the pictures

**The plan of the city, for reuse** (units of the 14 × 8 frame, centre at 0, 0)

| Place | Where | Parts |
|---|---|---|
| Central square | circle, radius 0.55 | the wheel, always lit |
| Ring 1, base model | radius 0.70 to 1.60, four equal districts, clockwise from the top | 1 Predicting the next word, 2 The transformer, 3 Pretraining, 4 Scale |
| Ring 2, feedback | 1.70 to 2.25, two halves | 5 Learning from a score, 6 Learning from people |
| Ring 3, thinking | 2.35 to 2.85, one district | 7 Learning to reason |
| Ring 4, tools | 2.95 to 3.45, one district | 9 From model to agent |
| Three avenues | straight, 0.12 wide, from the square to the outer wall at 30°, 150° and 270° | 8 Looking inside, 11 Measuring, 12 When it goes wrong |
| Under the streets | a net of thin pipes below all four rings, seen only once cleared | 10 The modern engine |
| An island to the right | centre 5.4, −2.4, with one bridge | 13 Beyond text |
| The hills on the horizon | along the top edge, beyond the wall | 14 The frontier |

- Labels stand outside the walls at left and right, at x = ±5, with a thin line to their district. Never inside a ring: it's too small on a phone. At most four labels at once.
- **States of a district:** *fogged* (soft grey cloud, walls just visible), *named* (outline lit), *cleared* (fog gone, windows lit, one small emblem of the part's best picture). In this video, only the square and the first few streets of district 1 are cleared.
- Rooftops and windows are generated once with a fixed seed and saved, so the city is the same every time. Fog is a few large blurred patches drifting slowly.
- Colours: walls in light grey, windows in gold, fog in slate. No blue, which is reserved.
- The end-of-part shot is about ten seconds: rise, one district clears, one line, sink.

**`[GAP 1]`: what to ask for**

- Exactly this, in a new conversation: `How many days ago did people first land on the Moon?`
- A current model with thinking and tools on (a clock or code). Keep the full output, the thinking if shown, tool calls, model name, settings, date and time zone. Take the first answer.
- Our sum is for **26 December 2026**. On another day, add one per day to 159 and 20,978, in the narration and on screen. If the model gets it wrong, the opening needs a different line.
- The narration says "a model from this December", so pick one released in December 2026, or change that line.

**Scenes that will age:** sections 1, 6 and the shelves in 7. They are kept apart from the four stages, so a refresh re-renders only those.

## For the video description

- **Look back:** which of the wheel's three steps does the model itself do, and which are ours?
- **Predict it:** you ask a base model "What is the capital of France?" Name two continuations that would be good predictions and bad answers.
- **Try it:** ask a chatbot for today's date with its tools and search switched off. How could it know?
- **Fine print:** the four stages overlap in practice, and thinking is itself learned from feedback. A larger model doesn't use all its weights for every token. The people who judged the 2022 answers were hired labellers. The robot was simulated, and the model was given lessons from two expert runs per task.
- **Papers:** Ouyang et al. 2022, [arXiv:2203.02155](https://arxiv.org/abs/2203.02155) · DeepSeek-AI 2025, [arXiv:2501.12948](https://arxiv.org/abs/2501.12948) · HumanoidDojo 2026, [arXiv:2612.11989](https://arxiv.org/abs/2612.11989)
- **Pages:** [OpenAI on the unit distance problem](https://openai.com/index/model-disproves-discrete-geometry-conjecture/) · [ARC Prize on GPT-6 Astra](https://arcprize.org/blog/astra) · [Olmo 3](https://allenai.org/blog/olmo3)
