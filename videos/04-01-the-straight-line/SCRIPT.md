# 4.1 · The Straight Line: Scaling Laws

- **Draft 1, before the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- We trained nothing. Every dot in sections 2, 3, 5 and 6 is a run by Hoffmann et al. 2022, read off their Figure 3 by [`experiments/read_valleys.py`](experiments/read_valleys.py), converted from nats to bits, and stored in [`data/valleys.json`](data/valleys.json). On screen: "read off the figure, in bits". The two rulers and the floor in section 2 are ours, fitted to the first six dots only ([`data/line.json`](data/line.json)). The red layers come from the paper's fitted formula and carry the tag "their formula". Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The sheet.** A glowing, finely woven rectangle, one column for every parameter and one row for every token. Its area is the budget. You can pull it wide or tall, and the area never changes. It's one image with a bright line of light running down it, row after row, as the model reads. It opens the video before anyone says what it is, gets its meaning in section 4, and closes the video.
- **The line of dots.** Gold, because they show surprise. Budget to the right, every gridline ten times the last.
- **The row of valleys**, the shot to remember: nine valleys in perspective, one behind the other, one for each budget, with a gold dot rolling to the bottom of each. Seen from the side, the nine dots are the line of section 2.
- **The stone and the red layers** of 1.1: grey stone for the floor, hatched red for what could still be avoided. Here the red comes in two layers with different hatching, "model too small" and "read too little".
- No blue, because the river isn't in this video.

---

## 1 · Ten years

*Within half a second: the sheet, filling most of the frame, woven from fine threads of light. A bright line runs down it. Then two hands of light pull it wide and flat, then tall and narrow, and it flows like honey. In the corner a counter of years runs up to 10.*

Suppose somebody offers you ten years of computing time. The machine does a million billion calculations every second, and it's all yours, but you can only use it to train one language model, and you only get one try.

*The counter stops at 10. "GPT-3, 2020" appears on it, and the ten years split into thousands of thin strands that run side by side and finish together. Citation: Brown et al. 2020, Table D.1.*

That's roughly what it took to train GPT-3 in 2020, on a lot of machines at once, so that nobody had to wait until 2030. And somebody had to decide beforehand what to spend it on.

*The sheet goes wide: a huge tower beside it and a thin stack of pages. It goes tall: a small tower, and pages piling up out of the frame. It swings between the two.*

You could build an enormous model and let it read for a while, or a much smaller one that gets to read for far longer. Which one would you build? And could you know, before you've spent anything, how good it's going to be?

*The sheet folds up into a single gold dot. Title.*

I'll start with the second question, because it turns out to be the easier one.

## 2 · Where does the next one land?

*The dot falls onto an empty chart that fills the frame. Gridlines light up to the right, ×10, ×10, ×10. Then the gold bricks of 1.1 stand up along the left edge as the scale. Citation: Hoffmann et al. 2022, Figure 3; read off the figure, in bits.*

In 2022, Jordan Hoffmann and his colleagues at DeepMind trained more than four hundred models to find out how you should spend a budget, and I've picked out six of the results. To the right is the budget, and every gridline is ten times the last. Upwards is the average surprise, the number from our very first video, so lower is better.

*Six dots drop in, one after another, each with a soft ring: 4.35, 4.19, 3.91, 3.76, 3.65, 3.46.*

Each dot is the best model they could get for that budget, and I'll come back to how they found it. The dots fall from a bit over four bits to about three and a half.

*The chart slides left. Far out, exactly one gridline beyond the sixth dot, a gold question mark drifts up and down on a vertical thread.*

The next budget is ten times the largest one here. Where will that dot land?

**[pause, four seconds]**

*A ruler is laid through the six dots, and hits the thread at 3.00. Then the real dot falls, passes nothing, and stops above it: 3.16. A small red gap.*

I'd have laid a ruler through the six, which says three bits. But the model they trained came out a little worse than that, at nearly three point two.

*Close up on the ruler. The first and the sixth dot stand just above it, and those in the middle hang below. The six bend like a bow.*

That isn't just bad luck. If you look along the ruler, the dots at both ends lie a little above it and most of those in between lie below, so they're on a curve that is slowly levelling off. And it has to, because even a perfect player is surprised now and then. In the first video we called that the floor, and we've been measuring from zero, as though it weren't there.

*Grey stone appears under the chart. The scale at the left lets go of zero and hangs from the stone's edge. A knob: "floor". A question mark on the stone.*

So we should plot only what's left above the floor. The trouble is that nobody can tell you where the floor of written text lies. What we can do is try, so I'll raise it slowly from zero, and you tell me when to stop.

*The stone rises, 0.5, 1, 1.5 bits. The dots shift with it, and the bow opens up. At 2.48 they lie in one line, and a thin light runs through all six. It goes on to 2.9, and they bend the other way. Back to 2.48.*

**[pause, two seconds]**

At about two and a half bits, all six fall into line, and if I go any further they start to bend the other way. Now let's lay the ruler down again. Remember that it's still only seen those six.

*The ruler runs out over the empty part. The seventh dot falls, and sits on it. "Ruler: 3.15. Found: 3.16." The two dots we had skipped, at two and three times the sixth budget, drop in on the line as well. A soft chord.*

**[pause, two seconds]**

And this time it's right to within half a percent. That's what people call a scaling law, and it means that you can say how surprised a model is going to be before anybody has built it. The floor we found isn't a measurement of the English language, though. It's the value that makes this family of models line up, and with other text it would come out differently.

## 3 · What one step costs

*The line, seen along its length like a slope that runs away downhill into the light. A small walker's lantern sets off along it.*

A line that runs steadily downhill looks like progress that never stops. But every gridline is ten times the budget, so what do you get for one?

*One gridline to the right. The red above the stone shrinks by a third. Then another gridline, and a third of the rest goes. Under each step a stack of sheets: 1, 10, 100.*

You take away about a third of what was left above the floor. The next step takes a third of the rest, so you get less than the first time, and it costs you ten times as much again.

*The gridlines let go. The budget axis unrolls onto an ordinary scale: six dots rush to the left edge and crowd together, the camera races along a line that's almost level, and stops at the seventh. A signpost: "next step: ten screens that way". The camera sets off, and gives up.*

Here's the same line with the budget on an ordinary scale. The first six dots are all squashed up against the left side, the seventh is over here, and the next one would be about ten screens further on. So the law that makes progress predictable also says that it keeps getting more expensive. Which means that you'd better not waste any of it.

## 4 · What are you paying for?

*One parameter, a round lens on a dark ground. Tokens pass through it as tiles. Two sparks, "multiply" and "add", as one goes up. On the way back, four white sparks. A counter: 2, then 6.*

So what is it that you're paying for? While a model is being trained, every token that it reads has to go past every one of its parameters. On the way forward, the parameter is multiplied by something and the result is added to a sum, which makes two calculations. On the way back, the blame has to be handed on, and the parameter also has to find out its own share of it, and each of those costs about as much as the way forward. So that's four more, and altogether it's six calculations for every parameter and every token.

*The lens multiplies into a row of columns, the tiles into rows. They weave themselves together, thread by thread, and it's the sheet of the opening. "parameters" along the top, "tokens" down the side, 6 on a single crossing. The view flies out until the threads are a shimmer.*

You can draw that as a sheet, with one column for every parameter and one row for every token, and a six on every crossing. Then the area of the sheet is your bill.

*GPT-3's sheet, with its two edges: 175 billion, 300 billion. 6 × 175 billion × 300 billion = 3 × 10²³. The counter of years beside it runs up to 10 again. The paper's table slides past, its line lit: 3.14E+23.*

Let's try it on GPT-3, which had a hundred and seventy-five billion parameters and read three hundred billion tokens. Six times the one times the other is a three with twenty-three zeros, and our machine would need ten years for that.

*Two hands of light pull the sheet wide, then tall. The bill in the corner doesn't move.*

So a budget settles how large your sheet is, but it leaves the shape to you.

## 5 · The bottom of the valley

*A new chart. Model size to the right, surprise upwards. The sheet hangs above it, and stretches or narrows as it moves. At the far right it's wide and paper-thin. A dot falls: 4.74. At the far left it's a tall ribbon. A dot: 4.37. Citation: Hoffmann et al. 2022, Figure 3; read off the figure, in bits.*

Let's take one of their smaller budgets and try out every shape. Over here on the right is a model with more than two billion parameters, which uses up so much of the budget that it can only read a few hundred million tokens. On the left is one that's thirty times smaller and has read thirty times as much, and it does better, but not all that well either. What do you expect in between?

**[pause, three seconds]**

*Nineteen dots drop in from both sides, 21 in all. They form a valley. A gold dot rolls to the bottom: 280 million parameters, 6 billion tokens, 4.19.*

You get a valley, and at the bottom of it there's a model with about two hundred and eighty million parameters.

*Under the curve: grey stone, and on it two layers of red with different hatching, "model too small" and "read too little". A slider moves left: the first swells. Right: the second swells. In the middle, the pile is lowest. Tag: "their formula".*

You can see why if you take the surprise apart. At the bottom there's the floor, which you can't do anything about, and on top of it are two red layers. One is there because the model is too small, and it melts away as you go to the right. The other is there because the model has read too little, and that one grows. The bottom of the valley is the place where you'd lose as much on the one as you'd gain on the other.

*The shot to remember. The valley tips back into the depth of the frame, and eight more rise behind it, each deeper than the one before. Nine gold dots roll down the slopes and settle. A thread of light joins them.* **[pause, two seconds]**

They did this for nine different budgets, and every one of them has its valley, with one best model at the bottom.

*The camera swings slowly round to the side. The slopes turn edge-on and fade, and only nine gold dots are left: the line of section 2. The ruler slides in under them.*

And if you walk round and look at those nine from the side, you've seen them before. So a dot on our line was never just a model of some size, but the winner of a whole valley.

## 6 · A hundred times the money

*From above now: the floor of the frame is a map, model size to the right, budget into the depth. The thread of gold dots runs diagonally across it.*

From up here you can also see that the bottoms don't lie straight behind each other, because they move to the right as the budget grows. Between this valley and that one, the budget gets a hundred times larger. So how much larger does the best model get?

*Two valleys light up, the second and the eighth. A bracket: "budget × 100". A gold question mark at the second bottom's right.* **[pause, three seconds]**

*The dot slides over: 280 million to 2.9 billion. "× 10".*

It's about ten times larger. But then the sheet has a hundred times the area and is only ten times as wide, so you can probably tell where the rest of the money went.

*The small sheet grows, ten times wider, and then ten times taller. It lands around the old one, corner on corner, the same shape. The nine best sheets stand inside each other like a set of trays, all with nearly the same diagonal.* **[pause, one second]**

It went into text, because the best model has also read ten times as much. So the sheet has grown and kept its shape, and that makes sense if you think of the two red layers. They melt at nearly the same speed, so whichever one you neglect will soon be the one that's holding you back.

*The diagonal gets a label: "about 20 tokens for every parameter". Citation: Hoffmann et al. 2022, Table 3.*

And the shape that DeepMind arrived at is about twenty tokens for every parameter.

## 7 · Your ten years

*The sheet of the opening, GPT-3's, large in the middle. Its edges light up. Beside it, faint, the outline of the twenty-to-one shape.*

So let's go back to your ten years. This is the sheet that OpenAI chose, a hundred and seventy-five billion wide and three hundred billion tall, which is fewer than two tokens for every parameter. What would you change?

**[pause, three seconds]**

*Two hands of light press the sheet narrower, and it rises, slowly, up and up, until it fits the outline. 50 billion wide, a trillion tall. The bill in the corner hasn't moved. Label on the height: "drawn at a fifth".*

You'd make it narrower, and since the area has to stay the same, it gets taller. At twenty to one, you end up with about fifty billion parameters and a trillion tokens. So that's a model less than a third of the size, which gets to read more than three times as much, for the same ten years.

*The two sheets side by side, each with its stone and its red layers. The right pile is a little lower. Then the right sheet shrinks until both piles are level: "39% of the bill". Tag: "their formula, on paper".*

You can ask DeepMind's formula what that buys you. On paper, your model is the less surprised of the two, and if you'd only wanted to match GPT-3, you could have done it for less than half the bill.

*The line once more. Beyond its last dot, a grid of dark tiles, each a small task: a sum, a translation, a joke. None of them lights up.*

What it can't tell you is what your model would be able to do. The line forecasts the average surprise, and that doesn't say whether a model can add two numbers.

*Page 9 of the GPT-3 paper, a lit sheet. The marker moves along: "we train much larger models on many fewer tokens than is typical". Citation: Brown et al. 2020, p. 9.*

So had the people at OpenAI been careless? It doesn't look like it, because in the paper they say quite openly that "we train much larger models on many fewer tokens than is typical", and the reason they give is a scaling law.

*A second line of dots appears behind DeepMind's, dated January 2020. From each line a sheet unrolls. One is twenty to one. The other gets wider and wider as it grows. They face each other. End card: "Next: Two Labs, One Curve".*

Four months earlier, their own lab had published a sweep like this one. They'd found a line of their own, and it told them that when the budget grows, most of it should go into a larger model. So here are two careful teams who set out to measure the same thing and came back with sheets of a different shape. How can that happen?

---

## For the video description

- **Look back:** in 1.1, why can't the surprise ever reach zero? And in 1.2, what has to be worked out on the way back?
- **Pause and check:** you get four times GPT-3's budget. How large is the model, and how much does it read? (At twenty to one: about a hundred billion parameters and two trillion tokens. Both sides double.)
- **Try it:** train six tiny models at six budgets, fit a line to what's left above a floor, and write down your forecast for the seventh before you train it. Or start from the DeepMind runs in [`data/valleys.json`](data/valleys.json) and hide a few.
- **Fine print:** the dots are read off a figure, good to about 0.01 bits, and show the loss on the training text, which the models see only once. The figure gives nats per token; we divide by 0.693 to get bits. "Best model" means the best of the 10 to 21 sizes tried at that budget. Both axes of the line use equal factors, also the vertical one, and it's measured from the floor. The floor in section 2 comes from our own fit to six dots, 2.48 bits; DeepMind's formula, fitted to all their runs, has 2.44. That's how well the two agree, not how well anyone knows the floor. A tenfold budget leaves 68% of the gap in our fit and 70% in their formula. Six calculations per parameter and token leaves out the attention scores and other small items, and the paper makes the same estimate. "Ten years" assumes that the machine is busy all the time. The bottoms of the nine valleys lie between 14 and 35 tokens for every parameter, and their three ways of fitting don't agree exactly: for GPT-3's budget they give between 25 and 50 billion parameters. Twenty isn't a law of nature, and the next video looks at how sure you can be. The formula was fitted to DeepMind's text and tokens, not OpenAI's, so the comparison with GPT-3 is on paper only. It's a rule for the training bill, too: a model that's used by millions of people is often made smaller than this, and trained for longer.
- **Read a page:** page 6 of the DeepMind paper, with the valleys on the left. Cover the two charts beside them and work out what they must look like.
- **Papers:** Hoffmann et al. 2022, *Training Compute-Optimal Large Language Models*, [arXiv:2203.15556](https://arxiv.org/abs/2203.15556) · Brown et al. 2020, *Language Models are Few-Shot Learners*, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) · Kaplan et al. 2020, *Scaling Laws for Neural Language Models*, [arXiv:2001.08361](https://arxiv.org/abs/2001.08361) · and an early one: Hestness et al. 2017, *Deep Learning Scaling is Predictable, Empirically*, [arXiv:1712.00409](https://arxiv.org/abs/1712.00409)
