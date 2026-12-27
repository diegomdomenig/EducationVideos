# 5.6 · Better Than Expected: Baselines

- **Revised after the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- Every number about the tree and the triangle is ours, computed by [`experiments/baseline.py`](experiments/baseline.py) and saved in [`data/baseline.json`](data/baseline.json). No network was trained. The eight answers in section 7 are made up and carry the tag "illustration". Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The tree** of 5.4 and **the calculator** with its display from 5.5, now with a small dial beside it: "+10". The dial turns red when it does harm.
- **The triangle** of 5.5, with 22 at the top in gold, 8 lower left, 105 lower right. In section 2 it becomes a solid plate that balances on a fingertip: the point.
- **The cloud**, the shot to remember. 200 white arrows start at the point, and each is the average of a hundred throws. With the bonus they shoot out of the frame in all directions; with the average subtracted they shrink into one slim bundle that points uphill. All are computed, and drawn as one image.
- **The water line**, the average score from 5.5. From section 5 on, it's the level from which every score is measured: above it an arrow pulls towards its corner, below it the arrow turns round and pushes away.
- White: chances and arrows. Gold: the right answer. Red: wrong answers that win, and the bonus while it does harm. No blue.

---

## 1 · Ten for everybody

*The tree fills the frame, all 27 leaves alike. The points over the leaves: 11 for the winner, 10 for all others. Balls stream up.*

Our calculator has become generous, and gives everybody ten extra points. The right answer gets eleven, and every wrong one gets ten, so the best path is still the best, by exactly as much as before.

*A branch far to the right thickens, thins, thickens again, and swallows the crown. At its tip is a red 9.*

But this time the tree has settled on nine, and it's almost certain about it. Nine is wrong.

*The camera pulls back: ten trees in two rows, all growing at once. At the end three trees are gold, and seven lean to red leaves.*

Maybe that was bad luck, so here are the first ten runs that I tried. Three of them found twenty-two, and the other seven are leaning towards something wrong.

*A wall of 10,000 dots, one per run, fills from left to right: 32% gold, the rest red. Beside it the wall without the extra points, all gold.*

So I ran it ten thousand times, with exactly the same steps as last time, and not even a third of them ended up with the right answer. Without the extra points, all of them did.

*The dial "+10" glows. Title.*

So how can a gift that's the same for everybody do so much damage?

## 2 · The plate on a fingertip

*The triangle of 5.5: the point at 20, 50, 30, and three arrows that reach exactly to their corners. The scores change to 11, 10½, 10.*

Let's go back to the triangle from last time, where every corner is an answer, and the point is our model. Whenever an answer comes up, it pulls the model towards its own corner, and the score says how hard. So ten extra points for everybody means ten extra pulls, whichever answer it is.

*The triangle tips into depth and becomes a plate of glass. Weights sink onto its corners: 20, 50, 30. A fingertip comes up from below and searches, and the plate tilts one way and the other.*

To see what those extra pulls do on average, think of the triangle as a plate that weighs nothing itself, and put a weight on every corner that's as heavy as its answer is likely. Where would you have to hold your finger under it, so that it balances?

**[pause, two seconds]**

*The finger reaches the point. The plate comes to rest, level, and the point rings with light.*

Exactly at our point. The eight is heavy but close, and twenty-two is light but far away, so it all evens out.

*How often: the weights glow. How far: the three arrows. All pull at once, and nothing moves.*

And those are our pulls: the weight is how often an answer comes up, and the distance is how far it pulls. So if everybody gets the same score, the pulls cancel completely.

*The knob of the weight for 22, large. Five balls fall: one lifts it by 0.8, four press it down by 0.2 each. It ends where it began.*

You can check that for a single weight of the model, the one for twenty-two. One time in five, its own answer comes up and pushes it up by nought point eight, and the other four times, it's pushed down by nought point two. Those four together make nought point eight as well, so nothing is left, and ten times nothing is still nothing.

*The dashed uphill arrow. The dial turns from 0 to +10, and the arrow doesn't stir.*

So on average, the gift does no harm at all. The way uphill is precisely the same as before.

## 3 · One throw too few

*Ten slots, with 2, 5 and 3 marked out in dashes. Real balls fall. One dash at 22 stays empty, and a fourth ball lands on 105.*

But the model never sees that average. All it sees is a handful of throws, and those don't come up in perfect shares. In ten throws, we'd expect twenty-two twice. Suppose it comes up once, and the hundred and five comes up four times instead of three, which is perfectly ordinary luck.

*Scores 1, ½, 0: the averaged arrow still points up. With +10 it swings round and shoots out past the lower right, seven and a half times as long.*

With the old scores, that hardly matters, and the average arrow still points roughly uphill. With the extra points, the missing throw costs eleven points, and the one too many adds ten. Now the arrow is more than seven times too long, and it points nearly the opposite way.

*The key picture, first half. 200 arrows, first one by one and then in a flood, each the average of a hundred throws: a burst that fills the frame. The dashed uphill arrow in the middle all but drowns.*

And it isn't just that one draw. Every arrow here is the average of a hundred throws, and I've repeated that two hundred times. The true way uphill is in there somewhere, but about a third of these arrows point backwards.

*The point of a real run staggers, reaches a corner, and its arrow shrinks to a stub.*

So the model staggers about, driven mostly by luck. And if it staggers into a corner, it's all but stuck. That one answer now comes up nearly every time, its own arrow has almost no length left, and the right answer is hardly ever drawn.

*The step size turns down to a tenth. The trail creeps towards 22, and the count of steps runs ten times as far.*

You could take smaller steps, and let the luck even out along the way. With steps ten times smaller, nearly all the runs find twenty-two, but they also take ten times as long.

## 4 · What to take away

*The scores 11, 10½ and 10 as columns, as wide as their answers are likely. A question mark stands where the "+10" was.*

Of course, we could take the ten points off again. But a real calculator doesn't tell you how generous it is, so what number would you subtract, if all you had was the scores?

**[pause, two seconds]**

*They melt into a level: the water line, 10.45. It becomes the new zero. What sticks out remains: + 0.55, + 0.05, − 0.45.*

You could subtract the average. Here that's ten point four five, so twenty-two keeps a bit more than half a point. The eight, which used to look quite respectable, keeps almost nothing. And the hundred and five falls below zero, which turns its arrow round, so that it now pushes the model away.

*The plate on the fingertip. The same number goes onto all three corners, + 10, then − 10.45, and the plate stays level each time.*

And we're allowed to do that, for the same reason that the gift did no harm on average. As long as every answer gets the same number, the pulls it adds cancel out, whether it's plus ten or minus ten point four five.

*The key picture, second half. The burst holds its breath, then all 200 arrows run back and close into one slim bundle around the dashed arrow.*

These are the same two hundred draws as before, and only the scores have changed. Every one points uphill. To get arrows this steady with the extra points left in, you'd need about nine hundred times as many throws.

*The ten trees, from the start, "+10" still on. All ten turn gold together.*

And here are the ten trees again. They still get their extra points, but now we subtract the average of each round of attempts, and all of them find twenty-two, as do all of the ten thousand.

## 5 · The same point twice

*Two trees side by side. Left the beginner, with a hair-thin golden path. Right the good one, almost all gold.*

That number we subtract is called a baseline, and it changes what a score means. Take two models that only ever score one or nought. The one on the left is a beginner, who wins once in twenty-seven attempts, and the one on the right already wins ninety-three times in a hundred.

*On each display: 1.*

Now both of them win, and both get one point. Which of them should learn more from it?

**[pause, two seconds]**

*The water lines rise: left to 0.04, right to 0.93. Above them stand a tall golden column and a thin golden rim.*

For the beginner, the average is close to nothing, so nearly the whole point is left, and the winning path gets a hard push. For the other one, a win is just what you'd expect, and only seven hundredths of the point remain.

*Both take a wrong turning: 0.*

Now suppose that both of them miss, and get nothing. Which one should learn more from that?

**[pause, two seconds]**

*Left the column hangs a hair below the line. Right it plunges by 0.93, and the arrow kicks back.*

The beginner misses all the time, so there's hardly anything to learn from it. For the good one, a miss is news. It lands far below the average, and that gives a hard push away from whatever the model just did.

*The bin of 5.4. The misses rise out of it as arrows that point away.*

So what counts is no longer whether an answer was good, but whether it was better than expected. And the misses that we used to throw away have something to say as well.

## 6 · What it doesn't do

*A lit page: Williams 1992, page 5, "(r − b)", with "reinforcement baseline" marked. Then the burst and the bundle, and the dashed arrow in the same place in both.*

Ronald Williams already had this number in his rule in 1992. It's easy to think that it corrects some kind of error, but there wasn't one. On average, the arrows were right all along, and all we want to take away is the scatter.

*The good model twice, hundreds of pulls each. Without a baseline: nothing but stubs. With the average: every so often a miss shoots out, long and red.*

And the average doesn't always manage that. For a model that's nearly always right, like the one on the right just now, it can be worse than no baseline at all, because every rare miss gets such a hard push.

*The gift counts up, + 10, + 50, + 1,000, and the water line rises with it. What sticks out above it never changes.*

But the average is simple, and it has one property you can count on: however generous the calculator is, the gift drops out.

## 7 · Ask eight times

*A wall of questions, some easy, some hard. A single water line runs across all of them, and it fits nowhere. Tag: illustration.*

For a language model, there's one more difficulty, because it doesn't get just one puzzle. Some questions are easy and some are hard, so what you should expect depends on the question. How do you find that out?

*One question splits into eight answers, two gold and six grey. The water line settles at ¼. The two rise by ¾, the six sink by ¼.*

You can ask the same question eight times. If two of the eight answers are right, the average is a quarter, so each right one keeps three quarters of a point, and each wrong one is pushed down by a quarter. The model's own attempts tell you what to expect of it.

*Two more groups: eight gold, eight grey. The water stands level with the columns, and every arrow vanishes.*

But if all eight are right, or all eight are wrong, nobody did better than expected, and there's nothing to learn from that question.

*A lit page: Ahmadian et al. 2024, Table 1. Bars grow out of the TL;DR column: 70.7 and 77.9, with 74.2 small in between.*

In 2024, a group at Cohere tried this on a model that summarises posts from the internet, with another language model as the judge. With one running average over all questions, its summaries beat the reference seventy-one percent of the time. With four answers to every question, compared with each other, it was seventy-eight.

*The bars step back. Under them: more answers, more work, scores from another network.*

Part of that comes from having more answers to learn from, so it isn't all the baseline's doing, and more answers are also more work. And the scores there came from another network.

*The checker's lamp takes the network's place. The whole recipe in one line of pictures.*

But put a checker in its place, and we now have the whole recipe: a few attempts at every question, and a push for whatever beats their average.

## 8 · Two moves, one score

*The burst closes once more, and opens into the golden tree.*

So why did ten points for everybody do so much damage? On average they did none, but the model learns from the luck of the draw, and the gift made that luck much louder. Measure every score against what you'd expect, and the gift is gone.

*The golden path from close by, 5 × 3 below, + 7 above. The score comes down from the leaf and lights up both moves, equally bright.*

But there's one thing we've been doing all along without a second thought. This path has two moves, first five times three, and then plus seven. At the end there's only one score, and it counts in full for both of them.

*The path stretches into a long strip of tiles, the same light on every one. End card: "Next: Which Move Won the Game?"*

In a language model, it could be a thousand. So when a long sequence of choices ends well, which of them deserves the credit?

---

## For the video description

- **Look back:** in 5.5, why did each arrow have to be divided by the chance of its answer? And in 5.4, what happened to the misses?
- **Pause and check:** eight attempts, six of them right. How hard does a right one push, and how hard a wrong one? (A quarter of a point towards, three quarters away.)
- **Try it:** train the Countdown tree with scores of 0 and 1, then 10 and 11, then 10 and 11 with the group's average subtracted. Ours is the function `tree` in [`experiments/baseline.py`](experiments/baseline.py).
- **Fine print:** the tree runs use 300 steps of 27 fresh attempts and the step size of 5.5. A run "found 22" if that path ends above 90%. With 10 and 11, 32% of 10,000 runs did, 58% ended above 90% on a wrong path, and the rest hadn't settled. That share depends on the settings: more attempts a step, smaller steps or a smaller gift all help. "Nearly all" with steps ten times smaller is 98.6% of 1,000 runs. With scores of 0 and 1, our tree learns just as well without a baseline: a miss scores nothing there, so there's little to repair. Strictly, the baseline mustn't depend on the answer it's used for, so you take the average of the *other* attempts. Including the answer itself only makes every push shorter by the same factor, 7/8 in a group of eight. On the tree we subtract the others' average.
- **The calmest number:** the constant that gives the least scatter is an average as well, but one in which answers with long arrows count more. Greensmith, Bartlett and Baxter work it out. An example where the plain average is worse than nothing: two answers, scores 1 and 0, and a model that is right 93% of the time. With such scores, the average adds scatter as soon as the model wins more than two times in three.
- **More from the paper:** on one of its two chat tests, two answers per question did better than four (47.6 against 43.7%). It also names two sources of the gain, the better baseline and averaging over several answers, and has no run without any baseline.
- **The name:** in statistics this trick is a *control variate*: subtract something whose average you know, to get a steadier estimate of something else.
- **The same experiment in a textbook:** Sutton & Barto, figure 2.5, page 38, where the rewards are raised by four instead of ten.
- **Sources:** Williams 1992, *Simple Statistical Gradient-Following Algorithms for Connectionist Reinforcement Learning* · Sutton & Barto, [*Reinforcement Learning*](http://incompleteideas.net/book/the-book-2nd.html), 2nd edition, sections 2.8 and 13.4 · Greensmith, Bartlett & Baxter 2004, [*Variance Reduction Techniques for Gradient Estimates in Reinforcement Learning*](https://www.jmlr.org/papers/v5/greensmith04a.html) · Kool, van Hoof & Welling 2019, [*Buy 4 REINFORCE Samples, Get a Baseline for Free!*](https://openreview.net/forum?id=r1lgTGL5DE) · Ahmadian et al. 2024, *Back to Basics*, [arXiv:2402.14740](https://arxiv.org/abs/2402.14740)
