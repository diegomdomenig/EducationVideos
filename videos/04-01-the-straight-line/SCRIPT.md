# 4.1 · The Straight Line: Scaling Laws

- **Draft 2, after the audit, and as spoken.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- We trained nothing. Every gold or white dot on a chart is a run by Hoffmann et al. 2022, read off their Figure 3 by [`experiments/read_valleys.py`](experiments/read_valleys.py), converted from nats to bits, and stored in [`data/valleys.json`](data/valleys.json). The rulers and the floor in sections 2 to 4 are ours, fitted to the first six dots only ([`data/line.json`](data/line.json)). The red layers and piles of sections 6 to 8 come from the paper's fitted formula and are tagged "their formula". Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The sheet.** One column for every parameter, one row for every token, so its area is the budget. It opens the video before anyone says what it is, gets its meaning in section 5, and closes the video. 4.2 uses it the same way round.
- **The line of gold dots**, because gold shows surprise. Every gridline is ten times the budget of the last.
- **The row of valleys**, the shot to remember: one valley for each of nine budgets, and from the side their bottoms are the line.
- **Stone and red** from 1.1: grey stone for the floor, hatched red for what could still be avoided, in two layers with different hatching.
- No blue, because the river isn't in this video.

---

## 1 · Ten years

*A woven sheet of light, one of the video's main objects, changes between wide and tall while a bright line runs down it. A counter climbs to 10 years. Then the machine's speed, and "one model, one try".*

Suppose somebody offers you ten years of computing time. The machine does a million billion calculations every second, and it's all yours, but you can only use it to train one language model, and you only get one try.

*GPT-3, 2020. The sheet splits into twelve strips that run side by side.*

That's roughly what it took to train GPT-3 in 2020, on a lot of machines at once, so that nobody had to wait until 2030. And somebody had to decide beforehand what to spend it on.

*Very wide, with a short stack of pages beside it. Then narrow and tall, with a long stack.*

You could build an enormous model and let it read for a while, or a much smaller one that gets to read for far longer. Which one would you build?

*The sheet keeps changing shape and shrinks to a single gold dot.*

And could you know, before you've spent anything, how good it's going to be?

*Title: The Straight Line. Scaling Laws.*

I'll start with the second question, because it turns out to be the easier one.

---

## 2 · Where does it land?

*More than four hundred small sheets, invented positions. They go dark and six gold dots stay. "The dots: theirs. The ruler: ours."*

In 2022, Jordan Hoffmann and his colleagues at DeepMind trained more than four hundred models to find out how you should spend a budget. I've picked out six of the results, so the dots are theirs, and the ruler will be mine.

*The budget gridlines, each ×10. The scale of surprise in bits per token.*

To the right is the budget, and every gridline is ten times the last. Upwards is the average surprise from our very first video, only that it's counted per token now, and a token is often a whole word, so the numbers are larger. Lower is better.

*The dots drop in again, 4.3 at the first and 3.5 at the last.*

Each dot is the best model they could get for that budget, and I'll come back to how they found it. The dots fall from a bit over four bits to about three and a half.

*A hollow ring drifts at ten times the budget of the sixth dot.*

They trained larger ones too, and I've hidden those. Let's jump to the last, at ten times the budget of the sixth. Where will it land? **[pause, two seconds]**

*The ruler is laid through the six and pushed on to the right: 3.0.*

The last time we laid a ruler through some dots, it went through the ceiling. This one says three bits.

*The seventh dot falls and stops above the ruler: 3.16. The miss is red.*

And the model they trained came out a little worse than that, at nearly three point two.

*The distances to the ruler are enlarged four times, and the dots show a shallow curve.*

That isn't just bad luck. If you look along the ruler, the dots at both ends lie a little above it and most of those in between lie below, so they're on a curve that is slowly levelling off.

---

## 3 · The floor

*Six bars of surprise, in bits. Grey stone rises around their feet.*

And it has to level off, because even a perfect player is surprised now and then. In the first video we called that the floor.

*Bars on the left, dots on a scale of equal factors on the right. Then the scale counts only what's above the stone.*

Now, this scale works in factors too, so a step up always means the same share more. But a share of what? So far, of everything down to zero. If part of that can never go away, we should count only what's left above it.

*The stone rises from zero, its height written on it. On the right the string of dots bends as it goes.*

The trouble is that nobody can tell you where the floor of written text lies. What we can do is try, so I'll raise it slowly from zero, and you tell me when to stop.

*At 2.5 bits all six are in line. At 3.1 they bend the other way. Back to 2.5.*

Somewhere around two and a half bits, all six fall into line, and if I go much further, they start to bend the other way.

*The ruler again, through the first six only. The hollow ring.*

Now let's lay the ruler down again. Remember that it's still only seen those six. So where does it land this time? **[pause, four seconds: this is the long one]**

*The seventh dot falls onto the ruler: 3.15 forecast, 3.16 found. The two hidden dots appear as well.*

It's nearly on the spot, about ten times closer than before.

*"A scaling law". Then the ruler runs on to a dashed ring, "not built yet".*

That's what people call a scaling law. Of course, this model had been trained long ago, and I'd only covered it up. But you can do the same with one that doesn't exist yet, and say how surprised it's going to be before anybody has built it.

*The stone moves between 2.2 and 2.7 and the dots stay almost straight.*

It won't tell you what that model can do, only how well it guesses. And the floor itself stays vague, because it isn't a measurement of the English language, only the value that makes this family of models line up.

---

## 4 · What a step costs

*A road downhill over the stone, everything between road and stone hatched red.*

A line that runs steadily downhill looks like progress that never stops. But every gridline is ten times the budget, so what do you get for one?

*Three columns of red for budget × 1, × 10, × 100, each with its sheet at true relative size. A third goes, then a third of the rest.*

You take away about a third of what was left above the floor. The next step takes a third of the rest, so you get less than the first time, and it costs you ten times as much again.

*The same road on an ordinary scale: six dots squashed at the left, the seventh at the right edge. Then the camera drives on for ten screens.*

Here's the same line with the budget on an ordinary scale. The first six dots are all squashed up against the left side, the seventh is over here, and the next one would be about ten screens further on.

*The next step, a dashed ring, on a road that looks level.*

So the law that makes progress predictable also says that it keeps getting more expensive. Which means that you'd better not waste any of it.

---

## 5 · The sheet

*An empty grid. "A column for every parameter, a row for every token". The words of "She poured water from the bottle" arrive one by one and light runs along each row.*

So what is it that you're paying for? Picture a sheet, with one column for every parameter in the model, and one row for every token that it reads. While it's being trained, every token has to go past every parameter, so there's something to calculate at every crossing.

*One crossing, large: a gem on its thread. Forward: × and +.*

On the way forward, the parameter is multiplied by something and the result is added to a sum, which makes two calculations.

*Back: twice × and +. 2 + 4 = 6.*

On the way back, the blame has to be handed on, and the parameter also has to find out its own share of it. Each of those costs about as much as the way forward, so that's four more.

*Back to the sheet. "Area = the bill".*

That puts a six on every crossing, and the area of the sheet is your bill.

*GPT-3's sheet, 175 billion by 300 billion, and the product with all its digits. "Ten years".*

Let's try it on GPT-3, which had a hundred and seventy-five billion parameters and read three hundred billion tokens. Six times the one times the other is a three with twenty-three zeros, and our machine would need ten years for that.

*The sheet is pulled wide, tall, and back. "Same area, same bill".*

So a budget settles how large your sheet is, but it leaves the shape to you.

---

## 6 · The valley

*A sheet that changes shape above an axis of parameters.*

Let's take one of their smaller budgets and try out every shape. Every dot on this chart is going to be the same sheet, pulled into a different shape.

*Far right, a mere strip. Its dot drops onto the chart.*

Over here on the right it's very wide, a model with more than two billion parameters, which uses up so much of the budget that it can only read about seven hundred million tokens.

*Far left, a thin column. Its dot.*

On the left is one that's thirty times smaller and has read thirty times as much. It does better, but not all that well either. What do you expect in between? **[pause]**

*The other nineteen dots, and the gold dot rolls to the bottom.*

You get a valley, and at the bottom of it there's a model with about two hundred and eighty million parameters.

*The chart shrinks so that the stone fits in below.*

You can see why if you take the surprise apart. At the bottom there's the floor, which you can't do anything about, and on top of it are two red layers.

*The two red layers with different hatching, up to the dots. A thin rod walks from left to right.*

One is there because the model is too small, and it melts away as you go to the right. The other is there because the model has read too little, and that one grows.

*The rod stops at the gold dot.*

At the bottom of the valley, a slightly larger model would save on the one layer exactly what it costs you on the other.

**The shot to remember.** *Eight more valleys rise behind the first, each with a gold dot, joined by a thread.*

They did this for nine different budgets, and every one of them has its valley, with one best model at the bottom.

*The view swings to the side. The valleys fold up, and the nine gold dots are the line of section 2.*

And if you walk round and look at those nine from the side, you've seen them before. So a dot on our line was never just a model of some size, but the winner of a whole valley.

---

## 7 · The shape

*The nine valleys from above.*

From up here you can also see that the bottoms don't lie straight behind each other, because they move to the right as the budget grows.

*Two valleys stay bright. "Budget × 100, model × ?"*

Between this valley and that one, the budget gets a hundred times larger. So how much larger does the best model get? **[pause]**

*"Model × 10". The small valley's sheet, 280 million by 6 billion, is laid in the corner of a sheet ten times as wide.*

About ten times. But then the sheet has a hundred times the area and is only ten times as wide, so you can probably tell where the rest of the money went.

*It grows ten times as tall as well. The best sheets of the budgets in between appear as gold outlines, and their shapes do vary.*

It went into text, because the best model has also read ten times as much. So the sheet has grown, and it has roughly kept its shape.

*Three red piles, budget × 100: only more text, only a larger model, both.*

That makes sense if you think of the two red layers. They melt at nearly the same speed, so whichever one you neglect will soon be the one that's holding you back.

*One column of the sheet: twenty tokens for a single parameter.*

And the shape that DeepMind arrived at is about twenty tokens for every parameter.

---

## 8 · Your ten years

*GPT-3's sheet. 1.7 tokens for every parameter.*

So let's go back to your ten years. This is the sheet that OpenAI chose, a hundred and seventy-five billion wide and three hundred billion tall, which is fewer than two tokens for every parameter. What would you change? **[pause]**

*A dashed target appears, and the sheet is pressed into it: 50 billion by a trillion.*

You'd make it narrower, and since the area has to stay the same, it gets taller. At twenty to one, you end up with about fifty billion parameters and a trillion tokens.

*GPT-3's outline stays for comparison.*

So that's a model less than a third of the size, which gets to read more than three times as much, for the same ten years.

*Two red piles on the stone, tagged "their formula, on paper". Yours is slightly lower, then its sheet shrinks until both are level.*

You can ask DeepMind's formula what that buys you. On paper, your model is the less surprised of the two, though not by much, and you could have matched GPT-3 for a good deal less.

*The caption from the GPT-3 paper, marked with a highlighter.*

So had the people at OpenAI been careless? It doesn't look like it, because in the paper they say quite openly that "we train much larger models on many fewer tokens than is typical", and the reason they give is a scaling law.

*OpenAI's rule of January 2020, with a small line of invented dots as a sign for their sweep (tagged "illustration"): budget × 10, and the sheet grows mostly wide.*

Four months earlier, their own lab had published a sweep like this one. It gave them a straight line too, and theirs said that when the budget grows, most of it should go into a larger model.

*DeepMind's beside it, which keeps its shape. "Next: Two Labs, One Curve".*

So one line says to go wide, and the other says to keep the shape. Two careful teams set out to measure the same thing. How can they disagree?

---

## For the video description

- **Look back:** in 1.1, why can't the surprise ever reach zero? And in 1.2, what has to be worked out on the way back?
- **Pause and check:** you get four times GPT-3's budget. How large is the model, and how much does it read? (At twenty to one: about a hundred billion parameters and two trillion tokens. Both sides double.)
- **Try it:** train six tiny models at six budgets, fit a line to what's left above a floor, and write down your forecast for the seventh before you train it. Or start from the DeepMind runs in [`data/valleys.json`](data/valleys.json) and hide a few.
- **Fine print:** the dots are read off a figure, good to about 0.01 bits, and show the loss on the training text, which the models see only once. The figure gives nats per token; we divide by 0.693 to get bits. "Best model" means the best of the 10 to 21 sizes tried at that budget. Both axes of the line use equal factors, also the vertical one, and it's measured from the floor. There were two more budgets between the sixth dot and the last one; we skipped them in the forecast and show them afterwards. The floor of 2.48 bits comes from our own fit to six dots. It's soft: errors as small as those of our reading move it anywhere between about 2.2 and 2.7, while the forecast stays between 3.11 and 3.18. Fits to all the runs give 2.44 (DeepMind), 2.56 (ours) and 2.62 (a later refit by Besiroglu et al.). A tenfold budget leaves 68% of the gap in our fit and 70% in their formula. Six calculations per parameter and token leaves out the attention scores and other small items, and the paper makes the same estimate. "Ten years" assumes that the machine is busy all the time. The bottoms of the nine valleys lie between 14 and 35 tokens for every parameter, and their three ways of fitting don't agree exactly: for GPT-3's budget they give between 25 and 50 billion parameters. Twenty isn't a law of nature, and the next video looks at how sure you can be. The formula was fitted to DeepMind's text and tokens, not OpenAI's, so the comparison with GPT-3 is on paper only. How much less you would need to match it depends on the version of the fit: between about 40 and 60 percent of the bill. Our red layers use the formula with its unrounded exponents, because the rounded ones in the paper miss the dots. It's a rule for the training bill, too: a model that's used by millions of people is often made smaller than this, and trained for longer.
- **Read a page:** page 6 of the DeepMind paper, with the valleys on the left. Cover the two charts beside them and work out what they must look like.
- **Papers:** Hoffmann et al. 2022, *Training Compute-Optimal Large Language Models*, [arXiv:2203.15556](https://arxiv.org/abs/2203.15556) · Brown et al. 2020, *Language Models are Few-Shot Learners*, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) · Kaplan et al. 2020, *Scaling Laws for Neural Language Models*, [arXiv:2001.08361](https://arxiv.org/abs/2001.08361) · Besiroglu et al. 2024, *Chinchilla Scaling: A replication attempt*, [arXiv:2404.10102](https://arxiv.org/abs/2404.10102) · and an early one: Hestness et al. 2017, *Deep Learning Scaling is Predictable, Empirically*, [arXiv:1712.00409](https://arxiv.org/abs/1712.00409)
