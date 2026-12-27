# 11.7 · What Can Agents Really Do?

- **Draft 2, after the audit, as recorded.** Narration is plain text and matches [`scenes/`](scenes)`*.txt` (there, METR is written as it's spoken). *Italics* describe the picture. **[pause]** means real silence.
- As of 27 December 2026. This is the fastest-ageing film of the part, so every result has its date on screen, and names and numbers sit in scenes of their own.
- We ran no model. The lanterns of sections 2 to 4 are METR's own results, published under CC BY 4.0 ([`data/lanterns.json`](data/lanterns.json)). The newest lanterns, in section 5, are our drawing. "Without this one" is our own sum with METR's numbers ([`experiments/one_lantern.py`](experiments/one_lantern.py)). Everything is sourced in [`FACTS.md`](FACTS.md).

- **The thread.** A graph says that AI has reached forty hours, a working week, so could you hand it yours? The viewer builds one point of that graph out of lanterns along a road, finds that the hours belong to a person and that the point only means "about half", and then sees that at the far end there are five lanterns left. Take one away, and forty hours become twenty-four. Other rulers follow, and they agree on something more useful than a number of hours: hand over what you can check.

**Objects that run through the video**

- **The week.** Five thick folders, Monday to Friday, tied up with string, on a wooden desk by a window. It opens the film, stands on the road at "40 hours" as a milestone, and comes back at the end.
- **The road of lanterns.** A coast road in the green evening light after sunset, straw and honey at the sea. From left to right: how long a task takes *a person*, and every milestone is several times as far as the last. Every task is a paper lantern floating over its place, lit from inside if the model manages it.
- **The post.** A wooden post with a brass ring, where the model manages about half. A ribbon of light falls through the lanterns and passes through the ring.
- **The trumpet. This is the shot to remember.** Two thousand ribbons as one array, a brass tube on the left and the bell of a trumpet on the right.
- **Colours.** Lantern amber, bottle green, brass. Bright gold only for the surprises. Red only for work that's turned down. No blue, because the river isn't in this video. Lamplight indoors.

---

## 1 · Forty hours

*A desk by a window, morning light, a laptop. Five folders land one by one, "8 hours" to "40 hours", and a string goes round them. The lid shuts, and evening and morning pass.*

Here's a week of work, forty hours of it, tied up with a string. Could I hand it to an AI, shut the laptop, and come back on Friday?

*The evening sky as a graph. Points of light climb to the right, and the eighth lights up at forty hours.*

There's a graph that seems to say so. It's probably the most-shared graph in AI, and it shows how long a task the best models can complete. That length has been doubling every few months, and in November 2026, the newest point came to forty hours.

*A gold line grows out of it, down to 13 hours, then up, and the scale has to follow: 2,645. "METR's 95% range".*

But every point has a range, and this one goes from thirteen hours to more than two thousand six hundred, which is over a year of work. So what kind of measurement can't tell a day and a half from a year?

**[pause, two seconds. Title over the empty road, with the tied-up week on it.]**

## 2 · Lanterns

*Close along the coast road in green evening light, past five milestones: egg, film, day, week, year. Then back, and 228 dark lanterns rise.*

To find out, let's build one of these points ourselves. The graph is made by METR, a research group in Berkeley, and it begins with a collection of tasks, mostly for programmers.

*Three large paper lanterns rise, each with an emblem. A person and a stopwatch beside each. Then all 228 float up over the road.*

Counting a word in a text takes a person two minutes. Breaking into a practice website takes about half an hour, and finishing a program that recovers lost files takes nearly six hours. METR knows this because for most of the tasks, it paid skilled people to do them, and timed them. So the road shows how long a task takes a person.

*A glass ball, "GPT-5, August 2025", rolls along the road, and the light runs with it.*

Now we send in a model, GPT-5, from August 2025, and a lantern lights up if it managed the task in at least half of its tries. The short ones are nearly all lit, and of the longest, none are. If you had to put up a post where it manages about half, where would you put it?

**[pause, four seconds. A post with a brass ring drifts to and fro: "about half?"]**

*The lanterns gather in stretches, the lit ones at the bottom, so that each stretch shows its share. The ribbon of light falls along the shares. Where it crosses a half, the post is driven in: "3 h 23 min". Then the lanterns fade, and the post is a point in the graph.*

It isn't easy, because there's no clean edge. METR lets a smooth curve find the place, falling from nearly always to hardly ever, and it crosses one half at a little over three hours. That's all a point on the graph is, a post like this one, with all the lanterns taken away.

## 3 · Whose hours?

*The post, then METR's page in lamplight: "Does 'time horizon' mean the length of time that current AI agents can act autonomously?" "No."*

So can GPT-5 work on its own for three hours? It's easy to read the graph like that, and the question is on METR's own page, where the answer begins with "No".

*Two clock faces: a person's three hours run round, the glass ball needs a slice of them. METR's own sentence at the foot.*

Those three hours are a person's hours, a skilled person, but one who's never seen the project. They say how big the task is, because the model itself, when it does get there, is usually several times faster.

*Twelve large lanterns sort themselves: "3 every time", "6 never", "3 sometimes". "Our count, METR's data".*

And you might think that at the post, every lantern is a toss of a coin. But of the twelve tasks around there, GPT-5 solved three every time, six never, and only three went one way or the other.

*They all go dark and mix: "which kind is yours?"*

So if you hand one over, you'd like to know which kind it is, and the post can't tell you.

## 4 · The post moves

*Close to the post, which the camera follows along the road. The model is swapped, lanterns go out and light up, and the post walks: "GPT-4, March 2023: 4 minutes", "o1, December 2024: 39 minutes", "Claude Mythos Preview, April 2026: over 16 hours".*

Now let's leave the lanterns alone, and change the model. With GPT-4, in 2023, the post stood at four minutes, about as long as it takes to boil an egg. At the end of 2024, it was at nearly forty. And in April 2026, a model by Anthropic got to more than sixteen hours.

*"doubles every 7 months, 2019 to 2025", "every 3.6 months (2.1 to 4.9), Nov 2026". Then the whole walk once more, quickly.*

METR first worked out that the time doubles about every seven months. By its newest count, it's closer to every four, and I don't think that's an illusion, because you can watch the lanterns light up.

*The road widens to the year. Beyond the post it's empty.*

But look, by now the post has walked to the end of the lanterns.

## 5 · Five of them

*New lanterns rise, tagged "our drawing". The post, "the same model", slips back, without a number. Then it walks to "GPT-6 Astra, OpenAI: 40 hours". At the foot: the range, and Opus 5.5's 39 hours.*

So METR put up new ones, many of them much harder. It's a harder set, so the same model gets a shorter time on it, and the post slips back a little. But by November, with a hundred and eighty-two tasks in all, it stood at forty hours, for GPT-6 Astra, by OpenAI. How many of those tasks do you think reach a week of work?

**[pause, three seconds. The sky dims from the left until five lanterns are left.]**

*"5 of 182".*

It's five.

*The five, as large as the frame allows: training script (lit), card game, block world, copied program, invent a test. "One lantern: one task, all its lines". Below them the road from 8 to 110 hours, with the post at 40.*

For most of the new ones, nobody was timed, so the hours are estimates. And of these five, Astra has managed one, speeding up the training of a small language model.

*A hand lifts the lit lantern away. Tag: "our own sum with METR's numbers".*

I repeated METR's sum with the numbers behind its chart, and got the same forty hours. Now let's take down that one lantern, and do the sum again. Where does the post go?

**[pause, three seconds. The post wavers under a question mark.]**

*It slides to "about 24". The lantern comes back, the card game is taken, and the post jumps to "about 80".*

It goes back to about twenty-four. And if we put it up again, and take down one of the dark ones instead, a card game, the post jumps to about eighty. Three days of work or two weeks, and all that has changed is a single lantern.

## 6 · The trumpet

*The shot to remember. Ribbon after ribbon falls through the lanterns.*

And nobody can say which handful of tasks would have been the right one. So you draw a different handful, thousands of times, and keep every curve.

**[pause, four seconds, music. The lanterns pale, and two thousand ribbons melt into a brass tube on the left and burst open into a bell as tall as the frame, with the week and the year inside it.]**

*"they all agree", "nothing to hold them". Along the half line, from "13 hours" to "2,645 hours".*

Where there are plenty of lanterns, they all agree. Past the last ones, there's nothing left to hold them, and that's where the range comes from, from thirteen hours to more than a year. And that range doesn't even count that the hours are estimates.

*METR's title on paper in lamplight, its second half marked.*

METR doesn't hide any of this. The title of its report says that these abilities "are improving rapidly and are getting harder to measure".

## 7 · Paid work

*Three finished projects on a workbench: a floor plan, a game, a ring (our drawings). Then a workshop with all 240. "typically 11½ hours", "would a client accept it?"*

So let's try other rulers. This one took two hundred and forty projects from freelancers. A typical one had taken eleven and a half hours, and people judge whether a client would accept the AI's work in its place.

*"October 2025: 2.5%", six parcels glow. Then 127. "December 2026: 53%", "Claude Opus 5.6, by Anthropic", "it helps make this film". At the foot, the next companies.*

In October 2025, the judges accepted two and a half percent of the best AI's work. By December 2026 it was fifty-three, for a model from Anthropic, whose models also help me make these films. But every project came with a finished description, and any that needed talking to the client had been left out.

*Two lamplit rooms, ten desks and eight. "a day to a week: 38%", "more than a week: 13%". Lamps that burn alone, people who stepped in, dark desks.*

And what about real weeks? Google had another of its models sort through how its own people use Gemini. Of the jobs it put at a day to a week, about four in ten went through without help, and beyond a week, about one in eight. That isn't a test, only a record of what people happened to ask for.

## 8 · Faster?

*Sixteen desks round a spinning coin, 246 task slips.*

But maybe you'd rather keep your week, and have the AI help you. In 2025, sixteen experienced programmers did two hundred and forty-six tasks in projects they knew well, and chance decided each time whether they could use AI.

*Two candles. "felt: 20% faster". The one with AI is still burning when the other goes out.*

Afterwards, they thought that it had made them about twenty percent faster.

**[pause, one and a half seconds]**

*"measured: 19% slower", "95% range: 2 to 39% slower".*

They had been nineteen percent slower.

*Along the rows of fifty-seven desks. People leave, chairs stay empty, and amber slips slide under the tables. "Which desks are empty: our drawing".*

That was with the tools of early 2025, so METR tried it again. This time the numbers leaned towards faster, but METR calls them unreliable, and I like the reason. Many programmers no longer wanted to do half of their tasks without AI, so some stayed away, and up to half of the others kept back the very tasks they wanted it for. METR thinks that programmers probably are faster by now, but it can't say by how much.

## 9 · Who checks it?

*The five lanterns, then two of the dark ones, close, each with a tall gauge. Markers for the hired experts, a column of light for the best model, above them all and still under "the 40-hour line". At the foot: "seven attempts, partly 'artificially unfriendly to humans'".*

Now back to our lanterns, because two of the dark ones hold a surprise. METR hired specialists for three of its new tasks, and these two were among them. The best model beat every person who tried. They're dark all the same, because their hours stand for what METR thinks a top expert could do.

*"a score to watch". Then a sheet in lamplight, and nothing to measure.*

But both have a score that an agent can watch while it works, and there it tends to be strong. It's weaker where there's nothing to measure, and somebody has to judge.

*Drafts are laid on it, and a stamp comes down. A second glass ball gives gold stars: "too generous".*

METR also asked the models to invent a useful new test task, and in November, none of them was good enough. When other models marked those tasks, they were too generous with anything made by a model as strong as themselves, so they probably couldn't see what was missing.

*One more draft. "December 2026: 'near the bar'". At the foot: "tested version, stronger than the released one · METR, in Anthropic's system card".*

In December, a newer one got close, so that may not last.

## 10 · Friday

*The desk, evening light. The string comes undone and the folders fan out.*

So could I hand an AI a week of work? I think it depends less on the forty hours than on what happens on Friday.

*Two piles: "1 hour to check: hand it over", "a week to check: not handed over".*

If I can tell in an hour whether it's right, then I would try it, and look in on Tuesday. But if I need another week to find out, I haven't really handed it over.

*The graph, its last point, and the trumpet that opens out of it. "tasks that take a person 40 hours", "about half", "give or take a trumpet".*

And if somebody says that AI can now work alone for forty hours, you know what the point really means. On tasks like these, which would take a person a week, it's expected to manage about half, and whether it's a week or a year, five lanterns can't tell us.

*One ribbon again. A second post, much further to the left: "four out of five: 4.7 hours", "our own sum".*

If you'd like it to manage four out of five, the same curve puts you at less than five hours.

## 11 · The city

*The city of rings. It turns slowly, and the eleventh district lights up piece by piece.*

That clears the eleventh district on our map. We came in with an exam that had wrong answers in its key, and since then, every ruler we've picked up has been bent somewhere. But once we knew where, we could still measure with it.

*A glass ball rolls up to a closed door, bumps against it, and tries the handle. End card: "Next: Jailbreaks: When Two Goals Collide".*

All of them asked what a model can do when it's trying. But there are things that it can do, and has been trained to refuse. So what happens if somebody asks in just the wrong way?

---

## For the video description

- **Look back:** in 11.2, what does a range tell you that a score doesn't? And in 9.2, what did a long task need, so that one slip wasn't the end?
- **Pause and check:** on METR's curve for GPT-6 Astra, what would you expect at nine in ten? (About an hour and twenty minutes, if you read it off the same curve.) The film's "less than five hours" for four in five is our own reading, 4.7 hours. METR prints such numbers only for its separate sets: 21.6 hours for version 1.1, and 5.4 hours for the new tasks that can be checked automatically.
- **Try it:** take ten jobs from your own week. For each, write down how long it would take you, and how long it would take you to check that somebody else had done it well. Hand over the one with the largest gap, and see what comes back.
- **Whose hours, exactly?** METR's people were skilled, but new to the task, like a new colleague or a freelancer. Somebody who knows the project can be 5 to 18 times as fast. In the older collection, about 70 percent of the times were measured, and the rest estimated.
- **The lanterns:** 228 tasks from METR's Time Horizon 1.1, in software, machine learning and security. The height at which they float means nothing. GPT-5 had four or more tries at most of them. METR, *Task-Completion Time Horizons of Frontier AI Models*, 2026, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); we chose and rounded.
- **Two versions of a number:** METR's page gives GPT-5 about 2 hours 17 in its first version and 3 hours 23 in version 1.1, with more tasks. METR's remark that about a third around the post are always solved and a third never goes with the first. Our three, six and three are counted in version 1.1.
- **More than sixteen hours:** METR's estimate for an early version of Claude Mythos Preview was 17 hours, with a range from 8.5 to 55. It added that anything above 16 hours was unreliable with the tasks it had then, and in September it stopped updating that page.
- **Five lanterns:** many of the new tasks have several finishing lines, each with its own time. We counted the tasks with at least one line at 40 hours or more: speeding up a training script, winning runs of the card game Slay the Spire, a bot that plays Minecraft, training a network to imitate a program, and inventing a test task. One lantern is a whole task with all its lines: five for the script, seventeen for the card game. We left METR's weights as they were. Without the training script it's then about 24 hours, without the card game about 82, and without one of the other three between 51 and 57. For Claude Opus 5.5, it's 25 and 89. The points far out carry more weight than the others, and if they kept their total weight when one is missing, it would be about 20 and 63 instead. METR itself explains that with so few points far out, the curve has little to hold it.
- **Guesswork in the hours:** METR also made its longest estimates several times longer. You'd expect the forty hours to go up. They went down, to about 30, and the range shrank, because the failures at the far end now pulled the curve down more firmly.
- **The lanterns that slip back:** METR says that any model gets a shorter time on the combined, harder set. The film shows no number for that, because METR gives none for Claude Mythos Preview.
- **The two thousand ribbons** are our redrawing: we drew whole families of tasks again and again. That gives 13 to about 2,200 hours. METR also draws the single runs, and gets 13 to 2,645, which is the range in the film.
- **Is the road straight?** In October 2026, Drew Nguyen and William Fithian at Berkeley looked at the older tasks and found that between 2 and 30 minutes, longer tasks are hardly any harder for a model. So a jump from 3 to 30 minutes is a much smaller step than one from 30 minutes to 5 hours, though both are ten times.
- **Remote Labor Index:** three people judge every project, and the majority counts. It's run by Scale AI and the Center for AI Safety, and the result for Opus 5.6 is 127 of 240 projects. The page gives no range. Not every model ran with the same settings. On two other tests of office work, the same model came out behind its predecessor.
- **Google's thirteen percent** come from 59 tasks, so the range is wide. Another model, Gemini Flash 3.8, estimated their length and judged the outcome, and people chose for themselves what to ask for, so it can't be compared with the forty hours. Somebody stepping in doesn't mean that the model had failed: 83 percent had help, and 4 percent failed or were unclear. For the 157 tasks of one day to a week, it was 38 percent without help, 50 with, and 12 failed or unclear. OpenAI's figures look similar: in November 2026, 28 percent of tasks of eight hours or more went through without anybody stepping in.
- **The programmers:** the slowdown of 19 percent has a 95 percent range from 2 to 39. They'd expected to be 24 percent faster. The authors warn against carrying this over to other people, other projects or newer tools. In the second study, the ten who came back were 18 percent faster (from 38 faster to 9 slower), and the 47 new ones 4 percent faster (from 15 faster to 9 slower). METR thinks that the true effect was probably larger. The pay went from 150 to 50 dollars an hour.
- **Specialists beaten:** seven attempts at three tasks. Two of them, copying a program and the block world, are dark lanterns all the same, because METR based their hours on what it thinks a top expert could do. The heights of the gauges are drawn. METR says that the set-up was "artificially unfriendly to humans" in some ways. In long public contests, the best models typically beat 96 to 98 percent of the human entrants, but usually not the very best.
- **Near the bar:** from METR's report in Anthropic's system card, about a version of Opus 5.6 that was stronger in AI research than the released one.
- **Who made this:** Claude Opus 5.6, the very model with the 53 percent, helped to make this video. Its maker, Anthropic, leads several of the rankings shown here.
- **Read a page:** the questions and answers at the foot of METR's time horizon page.
- **Papers and sources:** Kwa et al. 2025, *Measuring AI Ability to Complete Long Software Tasks*, [arXiv:2503.14499](https://arxiv.org/abs/2503.14499) · METR, [*Task-Completion Time Horizons of Frontier AI Models*](https://metr.org/time-horizons/) · Kinniment et al. 2026, [*AI R&D-relevant model capabilities are improving rapidly and are getting harder to measure*](https://metr.org/blog/2026-11-20-q4-2026-capability-update/) · Nguyen & Fithian 2026, *On the estimation and validity of AI time horizons*, [arXiv:2610.12466](https://arxiv.org/abs/2610.12466) · Mazeika et al. 2025, *Remote Labor Index*, [arXiv:2510.26787](https://arxiv.org/abs/2510.26787), and its [leaderboard](https://labs.scale.com/leaderboard/rli) · Google DeepMind 2026, [*Gemini 4 Argon Safety and Security Report*](https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf) · OpenAI 2026, [*Research acceleration: The jagged frontier*](https://openai.com/index/research-acceleration-jagged-frontier/) · Becker et al. 2025, [arXiv:2507.09089](https://arxiv.org/abs/2507.09089) · Becker et al. 2026, [*We are Changing our Developer Productivity Experiment Design*](https://metr.org/blog/2026-02-24-uplift-update/) · Anthropic 2026, [*System Card: Claude Opus 5.6 and Sonnet 5.6*](https://www.anthropic.com/system-cards)

## Notes for the recording

- Voxtral `gb_jane_neutral`, one take. Two paragraphs were spoken again: the first one, where "tied" sounded like "tight", and "They had been nineteen percent slower".
- "METR" is spoken as one word, "meter". "o1" and "Claude Mythos" are only on screen.
