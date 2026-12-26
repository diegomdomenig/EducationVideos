# 1.5 · Where Are We Now? A Map of the Field (December 2026)

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- Both answers are real. GPT-2's comes from [`experiments/moon.py`](experiments/moon.py) ([`data/moon.json`](data/moon.json)), GPT-6.3 Astra's from [`experiments/ask_today.py`](experiments/ask_today.py) ([`data/answer.json`](data/answer.json)). Everything else is sourced in [`FACTS.md`](FACTS.md), which also lists what to refresh. Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The wheel** that ended 1.4: *predict, choose, add*, with a light running round. It never changes in this video. That is the point.
- **The question.** *How many days ago did people first land on the Moon?* Every stage gets the same one.
- **The rings.** Each stage builds one ring around the wheel: **base model, feedback, thinking, tools**.
- **The city.** The rings turn out to be the walls of a city at night, seen from above, with fog over nearly all of it. This is the shot to remember, and it returns at the end of every part.

---

## 1 · Two machines, one question

*Two identical wheels side by side, a light running round each. "GPT-2 small, 2019" and "GPT-6.3 Astra, December 2026". The question slides in above them.*

Here are two machines that go round the same wheel. They predict the next token, choose one, add it to the text, and start again. The one on the left is our GPT-2 from 2019, and the one on the right came out this December, from the same company, seven years later. Let's ask them both the same question: how many days ago did people first land on the Moon?

*The left answer types itself as it is spoken. The last sentence types itself again, silently, and fades.*

We start with GPT-2, and this is its answer. "The Moon is a very small planet, about the size of Earth. It is about the size of a small island." And from there it keeps repeating that line, for as long as I let it run.

**[pause]**

I've set it to always take the top word, and you know from last time that this makes it go round in circles. But I also let it roll the dice six times, and it never once gave me a number of days.

*The right answer types itself. The number is gold. Tag: "asked 26 December 2026, with a clock as its only tool, first answer".*

And here is the one from this December. "As of December 26th, 2026, humans first landed on the Moon twenty thousand, nine hundred and seventy-eight days ago, on July 20th, 1969, during NASA's Apollo 11 mission."

**[pause]**

*Title. Then one wheel moves to the middle, and four faint rings appear around it.*

It's the same wheel on both sides, so where does the difference come from? Most of it comes in four stages, and nearly everything in this series is about one of them. Let's build them up around the wheel, and see what each one does to our question.

## 2 · A lot of reading

*Pages stream into the wheel and the first ring draws itself: "base model".*

The first stage is reading. You take a network that knows nothing, show it an enormous amount of text, and have it guess the next token again and again, nudging its weights after every mistake. This is called pretraining, and what comes out is a base model.

*A disc as tall as the screen: "DeepSeek V4 Pro, 1.6 trillion weights". Beside it a gold speck with a thin circle round it: "GPT-2 small, 124 million". Areas to scale. The camera pushes in on the speck.*

GPT-2 is a base model too, but a tiny one. One of the largest models you can download today has about thirteen thousand times as many weights, and I'd be amazed if it didn't know how big the Moon is.

*Our question on two lit pages, a quiz sheet and a worksheet. The next line writes itself on each. Tag: "illustration: kinds of page, not a model's output".*

But knowing isn't the same as answering, because what a base model has learned is to continue pages. So think about the pages where our question might appear. On a quiz sheet, what comes next is question two, and on a worksheet it's a dotted line. Those are good predictions, and they're no use to you at all.

## 3 · Learning from feedback

*The second ring: "feedback". A hand-written card slides in, then four cards from the wheel, which change places until they are ranked. Thin arrows run back into the wheel.*

So the second stage teaches it which continuation we want. People write good answers for it to imitate, then the model writes several of its own, people rank them, and the weights are nudged towards the kind of answer that wins. That last step is called RLHF, reinforcement learning from human feedback.

*Two answer cards, each with its model as a disc beneath: 1.3 billion weights "with feedback", 175 billion "without". A row of people drifts to the small one's card. Tag: "illustration: crowd not to scale". Citation: Ouyang et al. 2022.*

You might wonder how much that can matter, next to all that reading. In 2022, a team at OpenAI showed people answers from two models, one trained with feedback and one without. The one without was more than a hundred times bigger, **[pause]** and people preferred the small one.

*The question with an empty reply box, a cursor and the outline of one number.*

Now our question gets a reply instead of another question. But look at what we're asking for. If the reply starts with the number, the model has to come up with it straight away, the way you'd have to if someone shouted the question at you and wanted a number back.

## 4 · Time to think

*The third ring: "thinking". A sheet of paper opens. Tag: "our own working".*

You wouldn't do it like that if you could help it. You'd reach for a piece of paper, and the third stage gives the model some. It may write a lot before it answers, so let's do the sum the way it might.

*"July 2026" carries a small tag, "given". 57 × 365 = 20,805. + 14 = 20,819. A light carries each result into the next line.*

I'll give it one thing for free, which is that the last anniversary was in July 2026. From July 1969 that's fifty-seven years, and at three hundred and sixty-five days each, it makes twenty thousand, eight hundred and five. There were fourteen leap days in between, so we add those.

Each line is easy once the one above it has been written down, and that's why this helps. The wheel hasn't changed, but the text it reads now has the working in it.

*A chart. Share of problems solved, 0 to 100%. Two points, 15.6% and 77.9%, joined by a dashed line, "path not shown". Citation: DeepSeek-AI, 2025. Then a checking program stamps a tick: "RLVR".*

Models can learn to use that paper. In 2025, a company called DeepSeek took a base model and gave it problems, many of them in maths, with answers a program could check. It was told to write its reasoning before its answer, but nobody showed it what good reasoning looks like. On a hard school competition it went from solving about sixteen percent to seventy-eight, and its working grew longer along the way.

That is feedback again, but from a checker instead of a person. You'll hear it called RLVR, reinforcement learning with verifiable rewards.

## 5 · Reaching outside

*The working again: 20,819 + an empty box.*

There's one line missing from our sum, because we still have to add the days since July. How many is that?

**[pause, two seconds]**

*The box stays empty. The "given" tag lights up again.*

No amount of thinking will tell you, because it depends on what day it is. Even the year was something I slipped in for free. The model's reading stopped months ago, and today's date isn't in it.

*The fourth ring: "tools". The wheel writes* get_current_date, *the real request. A light carries it out to a clock, and* Saturday, 26 December 2026 *comes back onto the strip.*

So the fourth stage gives it tools. The model writes a request, an ordinary program outside carries it out, and the result is pasted into the text, where the wheel picks it up like any other words. That's what our December model did: before it answered, it asked for the date.

*20,819 + 159 = 20,978, and the opening answer slides in beside it, with the same number in gold.*

From the twentieth of July to today is a hundred and fifty-nine days, and adding those gives us twenty thousand, nine hundred and seventy-eight. And that's the number we saw at the start.

*The clock turns into a search box, then a terminal. The light keeps going round: "agent".*

Swap the clock for a search engine, or for a computer that runs code, let it keep going until the job is done, and you have what people call an agent.

## 6 · How good is it?

*A sheet of paper. Dots appear, and pairs exactly one step apart are joined. The dots settle into a grid and the lines multiply. Tag: "illustration: the old grid, not the new construction". Then: "an internal model, not released at the time; announced by its maker, proof checked by outside mathematicians".*

How far does all that get you? In 1946 the mathematician Paul Erdős asked a question you could give to a child. Put some dots on a sheet of paper, wherever you like: how many pairs can you get that are exactly one step apart?

For nearly eighty years, most experts believed that as you add more and more dots, you can't do much better than a kind of square grid. This May, a model inside OpenAI proved that you can, and outside mathematicians checked the proof and wrote their own version of it.

*A shop, drawn plainly: a robot, a basket on the floor, a counter. It bends, reaches, misses. Twenty boxes fill with crosses. A second row, "Xiaomi-Robotics-1, trained for these tasks": fourteen ticks. Citation: HumanoidDojo 2026, "in simulation".*

And this December, researchers published a test in which GPT-6 Astra, a model from September, steered a simulated robot. It had some written lessons to go on, but no training for that body. The job was to pick up a shopping basket and put it on the counter, and in twenty tries it didn't manage it once. The best model built for robots managed fourteen.

*Two bars: "bare, same for every model" 24.3%, "using its maker's memory features" 72.4%. Badge: "both run by ARC Prize".*

So which model is the best? I don't think that question has an answer, because even a single model doesn't have a single score.

On a set of puzzle games, Claude Sonnet 5.5 got twenty-four percent with bare software that is the same for every model, and seventy-two when it could use its maker's own ways of keeping track of a long game. Tests like these are called evals, and whenever you see one, ask what was tested, and what was wrapped around the model.

## 7 · The city

*Shelves of models, by name. Sealed boxes: Claude (Anthropic), Gemini (Google), GPT (OpenAI). Glass boxes full of numbers: DeepSeek, Kimi (Moonshot AI), Qwen (Alibaba), with a dark slot, "training text: not published with the weights". Lit all through: Olmo (Ai2). "Examples, not a full list. December 2026".*

I should also tell you what we can't see. For Claude, Gemini and GPT, the companies describe the training in outline, but not how many weights there are, or exactly what they read.

Others, such as DeepSeek, Kimi and Qwen, let you download the weights, and a few, like Olmo, publish the training text as well. Most of what we can explain in detail comes from those open ones.

*The four rings alone around the wheel. The camera pulls back. The rings have rooftops. Fog rolls in and covers everything but the square.*

Now let's step back and look at what we've built.

**[pause, three seconds]**

It's a city, with the wheel in the middle and a ring for every stage, and almost all of it is still in fog.

*Districts light up as they are named, with their numbers and names. Then the three avenues. Then the contour lines of the hills.*

Each part of this series clears one district. We start in the middle, with the base model, and work outwards through feedback, thinking and tools. These long avenues cross every ring, because at each stage you have to ask what's going on inside, how you'd measure it, and what could go wrong.

And out at the edge there are hills that nobody has mapped yet. At the end of every part we'll come back up here and see how much has cleared.

*The two answers float over the city, and the rings light in turn.*

So that's what lies between those two answers. The wheel stayed as it was. What changed is how big the network is and how much it has read, what it was rewarded for, how long it could write, and what it could reach.

*The camera drops into the first district. King, man, woman, and a gold question mark.*

You'll meet a lot of claims in this city, and you'll need a way to check them. Let's practise on a famous one: that king minus man plus woman makes queen.

*End card: "Next: Is King − Man + Woman Really Queen?"*

---

## Notes for the pictures

**The city, for reuse.** It is drawn by [`tools/city.py`](../../tools/city.py), with `city.png` and `city_districts.png` beside it. How to use it is explained at the top of that file. Units are those of the 14 × 8 frame, with the square at 0, 0.

| Place | Where | Parts |
|---|---|---|
| Central square | radius 0.55 | the wheel, always lit |
| Ring 1, base model | radius 0.70 to 1.60. Clockwise from the top: 60°, 120°, 120°, 60° | 1, 2, 3, 4 |
| Ring 2, feedback | 1.70 to 2.25, right half and left half | 5, 6 |
| Ring 3, thinking | 2.35 to 2.85 | 7 |
| Ring 4, tools | 2.95 to 3.45 | 9 |
| Three avenues | 0.2 wide, at 30°, 150° and 270°, on the borders of districts 1 to 4 | 8, 11, 12 |
| Under the streets | pipes, seen only once cleared | 10 |
| An island, lower right, with a bridge | centre 5.55, −2.55 | 13 |
| Hills, as contour lines, upper left | | 14 |

- **States of a district:** *fogged* (walls just visible), *named* (outline lit), *cleared* (fog gone, streets and windows lit).
- Labels stand outside the walls, at most four at once.
- The end-of-part shot is about ten seconds: rise, one district clears, one line, sink.

**Scenes that will age:** sections 1 and 6 and the shelves in 7.

## For the video description

- **Look back:** which of the wheel's three steps does the model itself do, and which are ours?
- **Predict it:** you ask a base model "What is the capital of France?" Name two continuations that would be good predictions and bad answers.
- **Try it:** ask a chatbot for today's date with its tools and search switched off. How could it know?
- **Three predictions for the next edition to score (by June 2027):** (1) at least one model scores above 50% on the robot tasks of HumanoidDojo, where the best is now 30.8%; (2) none of Claude, Gemini and GPT has an official parameter count; (3) at least one model still gains 20 points or more on ARC-AGI-3 from the software around it.
- **Fine print:** the four stages overlap in practice, thinking is itself learned from feedback, and DeepSeek's experiment went straight from a base model to thinking. A larger model doesn't use all its weights for every token. The people who judged the 2022 answers were hired labellers. The robot was simulated. The robot models had been trained on demonstrations of these tasks, GPT-6 Astra had lessons from two expert runs per task.
- **Papers:** Ouyang et al. 2022, [arXiv:2203.02155](https://arxiv.org/abs/2203.02155) · DeepSeek-AI 2025, [arXiv:2501.12948](https://arxiv.org/abs/2501.12948) · HumanoidDojo 2026, [arXiv:2612.11989](https://arxiv.org/abs/2612.11989)
- **Pages:** [OpenAI on the unit distance problem](https://openai.com/index/model-disproves-discrete-geometry-conjecture/) · [ARC Prize on Claude Sonnet 5.5](https://arcprize.org/results/anthropic-claude-sonnet-5-5) · [Olmo 3](https://allenai.org/blog/olmo3)
