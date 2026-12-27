# 7.4 · The Model That Stopped to Think

- **Draft 2, after the audit, as spoken.** Narration is plain text, word for word what is in `scenes/*.txt`. *Italics* describe the picture. The pauses are in the scenes' timing.
- We ran no model. The dots of the two charts by OpenAI and of the one by the s1 team are read off their figures by [`experiments/read_axis.py`](experiments/read_axis.py), stored in [`data/charts.json`](data/charts.json). OpenAI's axis has no numbers, and we add none: we only read how many *times* more one dot is than another. The bill in section 6 uses a real price and an assumed length, and says so. Sources in [`FACTS.md`](FACTS.md).

**The thread.** A maker shows a chart on which an exam score climbs from 21 to 75 percent the longer its model thinks, and leaves the numbers off the axis that says how long. The little marks they left behind give the price away: after a slower start, about ten more points cost thinking twice as long. So thinking time can be bought, at a price that doubles, and the skill is knowing when to stop.

**Objects that run through the video**

- **The chart**, seven white dots, large, on a dark field. It opens the video as a riddle and closes it as a price list.
- **The gold ruler**, a glowing bar exactly one doubling long. It's found in section 3 and then laid on everything.
- **The strip of thought**, the sheet of 7.1 as a long paper ribbon of tiny token tiles. Its length is the cost, always true to scale. One image, not thousands of tiles.
- **The exam wall**, thirty large question cards, which light up as the ribbon gets longer. **The shot to remember:** the ribbon doubles and doubles and races out of the frame, while the wall gains five cards, then four, then four, then none.
- Gold for the ruler and for surprise, red for wrong answers, white bars for scores. No blue: the river isn't in this video.

---

## 1 · A chart with something missing

*Seven white dots drop onto a dark chart, 0 to 100, one by one. "21%" and "75%" light up, and a line runs through the dots.*

In September 2024, OpenAI published this chart. Every dot is a score on the same maths exam, and from left to right, they climb from about twenty-one percent to seventy-five.

*The camera goes down to the lower axis. A light runs along its little marks.*

But there's something missing from it.

*"test-time compute (log scale)". Four gold question marks. "seconds", "words" and "dollars" appear and are struck out.*

The scale along the bottom is supposed to say how much computing went into the thinking, and it doesn't have a single number on it, no seconds, no words, and no dollars.

*Under every dot hangs a rolled-up ribbon, its length hidden. "longer thinking". "a better score, for sale", then "price: ?".*

By OpenAI's account, and it did the measuring itself, the further you go to the right, the longer the model is allowed to think before it answers. So it looks as if you could buy a better score, only that they've left off the price.

*Back to the axis: the marks begin to glow in gold, "left behind". The title.*

They did leave something behind, though, and I think it's enough to work out the price ourselves.

## 2 · Wait

*The ribbon of thought runs through the frame: "what is being bought?" It darkens, "OpenAI: thoughts hidden", and lights up again, "s1: thoughts in plain view", January 2025. Then "How many r in" over nine large letters.*

Before we can put a price on it, let's see what's being bought. OpenAI doesn't show us its model's thoughts, so here's another one, called s1, that a team around Stanford made a few months later. It's asked how many times the letter R comes up in "raspberry".

*A light runs over the letters. One r goes dark, and the count ends at 2, in red. The ribbon stops there, at "the end". That falls away, and "Wait" takes its place, in gold.*

It spells the word out, loses a letter on the way, arrives at two, and wants to stop. But the researchers don't let it, and in place of the end, they put the word "Wait".

*The ribbon runs on, the light goes back to the start, and three letters turn gold: 1, 2, 3. The red 2 is struck out.*

And the model goes on writing. It says it'll read the question again, goes through the letters once more, finds three, and notes that its first answer was wrong.

*"more time, another chance". Two ribbons: s1's, pushed on by a "Wait" from outside, and o1's, which turns corners by itself and fills the lower half. "trained with reinforcement learning".*

So more time is another chance to notice a mistake. But s1 needed a push from outside. What was new about OpenAI's model, called o1, is that it had been trained to go on by itself, with a great deal of reinforcement learning.

## 3 · The marks they left

*OpenAI's sixteen marks alone, as tall as half the frame. A gold light walks over them: wide apart, closer and closer, a big gap, and again.*

Now let's go back to that empty axis, and look at the little marks. They start wide apart, crowd together, and after a big gap, the same pattern starts over.

*Below them, an ordinary logarithmic scale with 1 and 10 and an arrow, × 10. Then the numbers between, bunching up.*

The label says that it's a logarithmic scale, like the one you know from the scaling laws, where every big step is ten times the last. If you draw in the numbers between, they bunch up in just this way.

*In the gap, a dashed empty place: "no mark for the ten". A ring round the first mark: "= ?"*

In that big gap, there should be a mark for the ten, and it isn't there. So which number does the first mark stand for?

*Our scale slides in. Start at 1: red crosses. Start at 3: red crosses. Start at 2: it snaps, and sixteen gold lines light up.*

Let's slide our own scale underneath and try. If I start at one, the marks don't line up, and they don't if I start at three. But if I take the first one to be a two, all sixteen of them fall into place.

*"my reading, not OpenAI's word". "2 of what? unknown". Then a gold ruler drops from 2 and 4, and slides: 3 to 6, 5 to 10, 10 to 20, 20 to 40. "always twice as much".*

OpenAI doesn't say so, so this is my reading, and we still don't know two of what. But from two to four is as far as from any number to its double. So now we have a ruler, and one length of it always means twice as much.

*The chart again, "first" and "last". "× 5 ?", "× 10 ?"*

How much more does the model think at the last dot than at the first? Five times, maybe, or ten?

*The ruler is laid down five times and a bit: × 2, × 4, × 8, × 16, × 32, and after a silence "about × 43". A ribbon: "compute, or roughly how much it writes".*

The ruler fits five times, with a bit left over. That's two, four, eight, sixteen, thirty-two, and with the rest, about forty-three times as much. The axis says compute, and for a single attempt, that's roughly how much it writes.

*Gold risers grow at the end of each length, as measured: +5, +9, +13, +12, +10. "call it 10 points", "+10 points = twice the thinking".*

So what do we get for each length of the ruler? The first time, it's only about five points. After that, it's between nine and thirteen, so let's call it ten. And that's our price: ten more points, for thinking twice as long.

## 4 · What twice means

*The staircase, every step equally wide. Then the scale stretches into an ordinary one, and the line bends: "flatter and flatter".*

On this chart, that looks like a fair deal, because all the steps are equally wide. But you know from the scaling laws what such an axis does. So here are the same dots on an ordinary one, where twice as much is twice as wide, and the climb gets flatter the further it goes.

*One piece of ribbon, half a frame wide: "what you've spent so far". It's added once more, in gold, and a block of ten points lands above. The camera steps back until all of it is half a frame wide again, five times over. Tag: illustration, ten points for every doubling.*

It's worth seeing why. If you've thought for a while and want to double it, you have to add as much again as you've spent so far. And to double that, you have to add all of it again. So every ten points cost as much as everything before them put together.

*"gains: logarithmic", "costs: linear". The ribbon runs through once more at an even speed, and the blocks come ever more slowly.*

You'll hear that the gains are logarithmic while the costs are linear, and all it means is this: you pay for every word of thought, and the score only counts how often you've doubled.

## 5 · The shot to remember

*"an axis with numbers". Thirty question cards drop in one after another and fill the upper half. The ribbon grows below, to 1,000 tokens, and four cards turn gold.*

The team with the "Wait" did put numbers on their axis, so let's watch it happen. Here are the thirty questions of that same exam, and if s1 is cut off after about a thousand tokens of thought on each, it gets four of them right.

*The ribbon doubles, and there are five more. It doubles again and pulls the camera along, four more.*

With two thousand tokens, it's nine, so that's five more. For the next four questions, the ribbon has to double again, to four thousand.

*"Wait" drops onto the ribbon and races away with it, twice. At 7,300, four more.*

After that, they let it finish, and tell it to wait whenever it wants to stop. At a little over seven thousand, there are four more, which makes seventeen.

*A little further, and nothing lights up: "still 17". Then the camera pulls back, and the whole ribbon lies there, cut into 4, +5, +4, +4 and 0.*

They push it a little further, and it's still seventeen. The authors say that it flattens out, and that too many waits can send a model round in circles.

## 6 · The bill

*Hundreds of short ribbons fill the frame. Then four rows of fifteen question cards. GPT-4o: 1.8. o1, one attempt: 11.1.*

There's another way to spend more thinking, which you know from two videos ago, and that's to ask again and again. On an exam of fifteen questions, OpenAI's older model got about two right on average. The new one, with a single attempt at each, got eleven.

*64 attempts and a vote: 12.5. A thousand and a learned scorer: 13.9, in gold.*

Give it sixty-four attempts and a vote, and it's twelve and a half. Give it a thousand, with a scorer that has learned to pick the best one, and it's nearly fourteen.

*The climb of the chart in white, and from its end the gold ruler, laid down ten times. "+ ?"*

A thousand attempts are ten lengths of our ruler. And what did we get for them?

*A nearly level gold line, 74% to 93%, "2 points per doubling", next to the steep white one, "10 points". "begins where the chart ended".*

From seventy-four percent to ninety-three, which is about two points for every doubling, where thinking longer gave us ten. To be fair, these attempts began where the chart ended, with less left to gain.

*"$60 for a million tokens" over the ribbon, most of which goes dark: "thoughts you never see". "assumed: 10,000 tokens per attempt". "1,000 attempts = $ ?"*

And in money? A million tokens from o1 were sixty dollars, and that includes the thoughts you never get to see. They don't say how long an attempt was, so let me assume ten thousand tokens. What would a thousand attempts at a single question cost?

*Three ribbons, true to scale: a sliver, a stub, and one across the whole frame. $0.60, $38, $600. They breathe together. "1,000 × the money", "+2.8 questions of 15".*

One attempt comes to sixty cents, sixty-four of them to thirty-eight dollars, and a thousand to six hundred. If my ten thousand is off, all three change together, so it's still a thousand times the money, for not quite three more questions out of fifteen.

## 7 · Two plus three

*The ribbon runs by. "a hard question: worth it". Then "2 + 3 = ?", as large as the frame, over an empty ribbon with a blinking cursor.*

For a hard question that matters to you, that may well be worth it. But what about an easy one?

*At 39 tokens, it says 5. The ribbon goes on under a number line, apples, fingers, Roman numerals and thirteen fives. "901 tokens", "GPT-4o: 7 tokens".*

Researchers at Tencent asked an early reasoning model for two plus three. It had the answer after thirty-nine tokens, and then it went on. It pictured a number line, counted apples and fingers, tried Roman numerals, and it arrived at five again and again, thirteen times in all. By the end, it had written nine hundred and one tokens, where GPT-4o needed seven.

*An apple and an orange. "61% chance: a Red Delicious and a Navel". "How many fruits?"*

You might say that this is only a waste, but listen to the next one. You have an apple and an orange, and a friend says there's a sixty-one percent chance that they're a Red Delicious and a Navel. How many fruits do you have?

*"2". Four more distractions crowd in (our own examples, and the tag says so). Then nine models as columns: three arrows level, three up.*

It's two, of course, and one riddle like that hardly matters. But researchers packed in up to five, and gave nine models more and more room to think. Three held steady, and three even got better.

*Three red arrows down, in a red frame: "all Claude". Claude Opus 4's line slides from 99% to 86%, on an axis marked "scale starts at 80".*

The other three, all of them Claude models, got worse, and Claude Opus 4 slid from almost perfect to about eighty-six percent. It seems that the longer they thought, the more they were drawn to numbers that don't matter.

*A large dial, low, medium, high, with the ribbon following it. "or it chooses for itself".*

So more thinking isn't always better. That's why many models now come with a dial for how hard they should think, and some choose for themselves.

## 8 · What they didn't say

*The ribbon, and gold rewards falling onto it: "large-scale reinforcement learning". A dark pane comes down, "the thoughts: hidden", and only a short summary comes out. "competitive advantage".*

So how did OpenAI teach its model to think? They told us it was reinforcement learning on a large scale, and very little beyond that. They also showed only a summary of the model's thoughts, and one of the reasons they gave was "competitive advantage".

*A tree drawn in dashes: "tree search?", "no public evidence found". Beside it, a machine called o1 goes dark. "December 2026", "no recipe found".*

Many people were sure that the secret had to be a tree search, and I haven't found any public evidence for it. As of December 2026, OpenAI has switched that model off, and I haven't found a recipe for it from them either, only that broad description.

*A model and its pile of pages grow across the frame, then make room for a ribbon and a row of rewards. Then the training chart, with the gold ruler laid on it and its uneven steps.*

What they had shown was enough to change the plan, though. For years, the way to a better model had been a larger one with more to read. Now there was thinking time as well, and the reinforcement learning itself. OpenAI had a second chart for that, and if we lay our ruler on it, it's about five points for every doubling, on average.

*The first chart comes back with its price list under it: seven ribbons, true to scale, from a stub to the whole frame. "cheap at first", "then it doubles", "easy: right → wrong".*

So thinking time is something you can buy. It's cheap at the beginning, every further step costs as much as all the ones before, and on an easy question, it can even cost you the right answer.

*Five printed pages. "January 2025: a printed recipe". End card: "Next: DeepSeek-R1".*

And four months after that chart, another lab printed a recipe of its own for everybody to read. Did it need anything as complicated as people had guessed?

---

## For the video description

- **Look back:** in 4.1, what did one more step to the right cost? And in 7.2, why does a scorer get more out of a thousand tries than a vote does?
- **Pause and check:** a model gets 60 percent, and every doubling brings ten points. You can afford eight times the thinking. Where does it land? (At 90: three doublings. And the next one can't bring a full ten for long, because the scale ends at 100.)
- **Try it:** give an open reasoning model the same ten questions at three effort levels, and plot how many it gets right against the tokens it used, once on an ordinary axis and once on one where every step doubles.
- **Fine print on the axis:** OpenAI's charts say "compute (log scale)" and give no unit. The marks that are left fit the values 2 to 9 and 20 to 90 to within one pixel; the longer marks for 1, 10 and 100 seem to have been removed. From that we get ratios, and nothing else. The first and last dot are 43 times apart. The seven scores are 21, 25, 37, 47, 59, 72 and 75, and a straight line through them rises by 10.5 points per doubling, with misses of up to 3.5. The first doubling brought only about five points. For training, it's 5.2 points per doubling, over a range of 76 times, and those dots wobble more. Nothing promises that either line goes on, and neither can go past 100.
- **Fine print on the scores:** all of o1's scores are OpenAI's own, on the AIME of 2024. That's two exams of fifteen questions, and they give the average for one: 1.8 for GPT-4o, 11.1 with one attempt, 12.5 with a vote among 64, 13.9 with a learned scorer choosing from 1,000. They don't describe the scorer. From 74 to 93 percent over a thousand attempts, ten doublings, is about two points for each. But these attempts were made at o1's highest setting, close to the top of the scale, where there's less left to gain.
- **Fine print on s1:** it started from an open model, was trained on 1,000 examples of written reasoning, and isn't built like o1. Its first three points are cut off at a limit; for the last three, "Wait" was added two, four and six times. The points are 4, 9, 13, 15, 16, 17 and 17 out of 30, at about 1,000, 2,000, 3,900, 5,300, 6,600, 7,300 and 8,500 tokens on average. We leave out 15 and 16 in the voice, and which cards light up in the picture is our choice. From 4,000 to 7,300 isn't a full doubling, and from 7,300 to 8,500 is only a fifth of one, so "still seventeen" doesn't prove much by itself. With thirty questions, one or two either way may be luck. The raspberry trace is shortened in the paper, too.
- **Fine print on the bill:** $60 per million output tokens was the list price of o1-preview in September and of o1 in December 2024, hidden thoughts included. The ten thousand tokens are our assumption. We leave out the price of the question itself and of the scorer.
- **Fine print on two plus three:** averaged over four reasoning models, the paper counts 1,953 percent more tokens than for ordinary ones, which is about twenty times as many. Among the models it lists, the longest answer is DeepSeek-R1's, with 987 tokens; o1-preview used 226.
- **Fine print on the fruit:** the slide from 99 to 86 percent is Claude Opus 4 with ever larger thinking budgets, on questions with five distracting sentences. With a single one, like the question we read out, it stayed at 100. Of nine models, three slid in this experiment, all of them Claude models, three held steady and three got better. When each model chose its own length, seven of the nine did worse in their longer answers. When DeepSeek-R1 answered each question five times, its shortest answers were right about 70 percent of the time and its longest 30, again with five distracting sentences. That could also mean that it writes longer when it's lost. On hard tasks, more thinking often does help. The question is shortened here, and the four other distractions in the picture are our own examples.
- **What was known before:** a few weeks before o1, a study by Snell and colleagues showed how to spend extra thinking time well, and that on easier questions it can be worth more than a much larger model.
- **Read a page:** page 3 of Chen et al., where a model adds two and three. The figure prints eight of its thirteen ways, and leaves out the rest.
- **Papers:** OpenAI 2024, [*Learning to Reason with LLMs*](https://openai.com/index/learning-to-reason-with-llms/) · Muennighoff et al. 2025, *s1: Simple test-time scaling*, [arXiv:2501.19393](https://arxiv.org/abs/2501.19393) · Chen et al. 2024, *Do NOT Think That Much for 2+3=?*, [arXiv:2412.21187](https://arxiv.org/abs/2412.21187) · Gema et al. 2025, *Inverse Scaling in Test-Time Compute*, [arXiv:2507.14417](https://arxiv.org/abs/2507.14417) · Snell et al. 2024, *Scaling LLM Test-Time Compute Optimally*, [arXiv:2408.03314](https://arxiv.org/abs/2408.03314)

## Notes for the recording

- Words to listen to: "o1" (oh-one), "s1" (ess-one), "GPT-4o", "Tencent", "Navel", "scorer".
- "Wait" in section 2 should be set apart, as a quoted word.
