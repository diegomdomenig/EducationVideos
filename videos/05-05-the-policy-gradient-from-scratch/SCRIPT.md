# 5.5 · The Policy Gradient, from Scratch

- **Second version, after the audit, and as spoken.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- Every number about the three answers and the tree is ours, computed by [`experiments/arrows.py`](experiments/arrows.py) and saved in [`data/arrows.json`](data/arrows.json). No network was trained. The points for each answer are our choice. Pocket is imagined and carries the tag "illustration". Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The thread of blame** from 1.2, thin and white. It frays at the calculator in section 1, and in section 8 it finds a way round.
- **The calculator** of 5.4. Its display now shows points: 1, ½ or 0.
- **The line and the ball** of 1.4: three chances laid end to end, and a ball that drops on them.
- **The dials**, one for each weight.
- **The triangle**, the shot to remember: 22 at the top in gold, 8 lower left, 105 lower right. The model is a bright point inside. An arrow is a turn of the three weights, not the path of the point.
- **The gold bricks** of surprise, one per bit, and **the tree** of 5.4, drawn with its [`countdown_tree.py`](../05-04-sample-check-keep/scenes/countdown_tree.py).
- White: chances, blame and arrows. Gold: the right answer, scores and surprise. Red: only what goes wrong. No blue.

---

## 1 · Half a point

*The last fork of the tree, filling the frame, still dark. A light climbs the golden trunk to the open fork, and the three ways out light up with their endings 22, 8 and 105. The ball wavers and takes the minus.*

Here's our model, halfway through the puzzle. It has made fifteen, there's a seven left, and it needs twenty-two. It only has to add them, but it picks the minus, and gets eight.

*The calculator slides in. 22 would show "1", 8 shows "½".*

Twenty-two would be a full point. But this time the calculator is less strict, and it gives eight half a point, for coming fairly close.

*The ½ at the top, three weights as dials at the bottom, the calculator in between. The white thread of blame runs down and frays on its casing. The calculator turns into a person holding up a ½. Then the title.*

So what should the model do with its half a point? So far, everything we've trained has learned by passing blame back, from the result to the weights. But here the result comes out of a calculator, and it could just as well be somebody's opinion. How do you take the slope of an opinion?

## 2 · The same throw twice

*Three large dials over a solid bar of three parts. As the dials turn, they push the borders back and forth, then settle at 20, 50 and 30%. A ball drops into the middle part.*

Let's try what has always worked, which is to nudge a weight and see what happens to the result. This model has just three weights, one for each sign, and right now they give the plus twenty percent, the minus fifty, and the times thirty.

*The dial for + turns by 0.01. The ball falls along the same dotted path. A lens shows the border moving from 20.00 to 20.16%.*

I'll turn up the weight for the plus by a hundredth, and drop the ball on exactly the same spot. The borders have moved by less than a fifth of a percent, so it still lands on the minus. The answer is still eight, and it still gets half a point.

*The score of this one throw, for every value of the weight: a flat line. Then 450 throws rain along the bar, and a lens shows the only one that changes sides. Back on the graph: a flat line, a cliff, a flat line.*

Going by this, the weight doesn't matter at all. But about once in four hundred and fifty throws, the ball happens to lie right where a border moves, and then the answer flips, and the score leaps by half a point. So the result either stays put or jumps, and neither of those is a slope.

## 3 · What glides

*Ten balls pile up on the line: 2, 5 and 3. The points fill a tank to 0.45.*

But we never needed one particular throw to come out better. What we want is a model that does well on average. Out of ten throws, about two give twenty-two, for a full point, and five give eight, for half a point. The other three give a hundred and five, which gets nothing. On average, that's nought point four five.

*The average score against the weight, a smooth curve with a sliding slope. Behind it, single throws as grey staircases.*

Now let me turn up the same weight again, and watch the average. It goes up a tiny bit, and however little I turn, it goes along. A single throw can only jump, but the average glides, so it does have a slope.

*Three white bars, each times its score. The dials turn and the bars move; the scores stay put. Blame runs from the bars into the dials.*

And look at what the average is made of: the chance of every answer, times its score. When I turn a weight, the scores don't change, because eight is worth half a point however often you say it. Only the chances change, and those come from our own model, where blame can run as it always did.

*The calculator alone. "slope" is struck out, and 1, ½ and 0 come out of it.*

So we never needed the slope of the calculator. All we need from it is the numbers.

## 4 · Three corners

*The triangle, with a dial at every corner and the three chances as bars beside it. The point visits each corner and settles at 20, 50, 30.*

Here are all three chances in one picture. Every corner is an answer, and the closer the point is to a corner, the likelier that answer is. We're here, leaning towards eight, and we'd like to get up to twenty-two.

*An arrow grows towards 22, and the three dials turn: one up, two down. The point follows, roughly, and comes back.*

The chance of every answer has a slope, which I can draw as an arrow. It isn't the path our point will take. It says how to turn the three weights, the one for this answer up and the other two down, and the point then goes roughly that way.

*All three arrows, with the dotted rest of the way: 20%, 50%, 30%.*

Each arrow aims straight at its own corner, and the more strongly the chance reacts, the longer it is. The one for twenty-two covers a fifth of the distance, and the one for eight covers half.

*The scores come in: the arrow to 8 halves, the one to 105 vanishes. A dashed arrow: "best turn".*

Multiply each arrow by its score, add them up, and you have the turn that lifts the average fastest.

*A ball of corners, thousands of them (illustration). Back to three, and ten throws, with a tally over each bar.*

With three answers, that's all there is to it. But a language model could write more different texts than anybody could ever list. All it can do is roll the dice, and use the arrow of whatever comes up.

*The tallies stand at 2, 5 and 3. A question mark.*

And that's not quite fair. Before I show you what goes wrong, think about how often each arrow gets used. Which answer has an advantage that it hasn't earned?

**[pause, three seconds]**

*The five marks turn red. The point leaves a red trail into the corner of 8, while the bar of 22 sinks.*

It's the eight. It comes up five times in ten, so its arrow is used more often, for no better reason than that the model already likes it. Starting from here, the eight wins, and the right answer all but disappears.

## 5 · Counts once

*The three short arrows breathe. 1 in 5, 1 in 2, 3 in 10, each with a question mark.*

So what would you do to each arrow, to make up for how often it comes up?

**[pause, three seconds]**

*÷ 0.2. Five throws with one hit, and the arrow for 22 shoots out to five times its length.*

You'd divide it by the chance of its answer. Twenty-two only comes up one time in five, so when it does, it should pull five times as hard.

*The one long arrow is shared out over the five throws, and each gets the short one back: "counts once". The same for 8, with two throws.*

One time in five, times five, is one, so on average it counts exactly once. Eight comes up every other time and pulls twice as hard, so it counts once as well, and so does every other answer.

*The key picture. All three arrows shoot out and touch their corners in the same moment, and the corners ring.*

And look where the arrows end now. Every one of them reaches exactly to its corner.

## 6 · A thousand pulls

*Close up on the point. The best turn, dashed, in gold.*

Let's see if they add up. The dashed arrow is the best turn, worked out from all three answers. The solid one is the average of the pulls so far, each multiplied by its score.

*The average of the pulls, in white, with its trail. After one throw it points towards 8, then it swings, then it settles on the dashed one. Counter: 1, 10, 100, 1,000.*

After one throw, it's far off, because that was an eight. After ten it's still swinging about, and after a thousand, you can hardly tell the two apart.

*Back to the whole triangle, with the old red trail. The white trail leaves it and climbs to the golden corner.*

So now we can walk. We throw a thousand times, take a small step, and throw again from the new place. And yes, the eight gets pushed as well. But all three share the same hundred percent, and twenty-two is pushed harder, so this time, that's where we end up.

## 7 · An old friend

*slope of the average = average of score × (slope of chance ÷ chance), piece by piece.*

Let me write down what we've done. The slope of the average score is itself an average, over whatever we happen to sample, of the score, times the slope of the chance, divided by the chance.

*Two bars grow by a tenth, 20 to 22% and 50 to 55%.*

Dividing by the chance means that only the share counts. From twenty percent to twenty-two, or from fifty to fifty-five, it's a tenth more both times. And we've had a ruler like that since the very first video.

*The chance is halved again and again, and a gold brick drops each time. Then the other way: the chance up, the bricks down. The long arrow to 22, and its bricks melt.*

Every time a chance is cut in half, you pay one more brick of surprise, no matter where you started. It only runs the other way: when the chance goes up, the surprise goes down. So our long arrow is the turn of the weights that brings down the surprise of that answer.

*slope of chance ÷ chance = slope of log chance. surprise = − log chance.*

In books, it's called the slope of the log of the chance, because surprise is that logarithm with a minus in front.

*Seven tiles with their bricks (illustration), and blame running down to the dials. The five steps of the rule, one after another.*

And bringing down surprise is what training has always done. So the whole rule is this: let the model write an answer, train on it as if a person had written it for you, and multiply by the score. Take a small step, and then let it write new ones.

## 8 · Round the calculator

*"policy", then "policy gradient", over the walking point. Two lit pages, 1992 and 1986, with his name marked on both.*

A rule for how likely each move is, is called a policy, so this is a policy gradient. The classic version comes from a paper by Ronald Williams, from 1992. Six years earlier, he'd been one of the three authors who made backpropagation famous, and this is a way on from where the blame gets stuck.

*The frayed thread leaves the calculator, hooks onto the chance of the answer that was given, and runs down to the weights. The calculator only turns a tap: ½, 0, 1.*

You might still imagine the blame squeezing through the calculator somehow, but it never does. It starts at the chance of the answer that the model gave, and the score only decides how hard to push.

*Pocket's line, 5×3=15 15+7=22 (illustration), in two rows, with a chance and then bricks under every character. They pile up as high as the frame, spread out in one row, and one score at the end lights a pipe from each down to the weights.*

And it works for long answers, too. Pocket writes one character at a time, so the chance of the whole line is all of those chances multiplied together. But surprise adds up, so the bricks of the line are just the bricks of every character, piled together. One score at the very end multiplies them all, and every character learns from it.

## 9 · Fresh samples

*Seven attempts with arrows. Times 0 and they're gone; times 1 and they stay.*

What if the scores are only ever one and nought, as they were last time? Then every miss is multiplied by nothing, and every win counts in full. So for one small step, it's the same as training on the winners.

*The triangle. The point moves on, and the old tallies, 2, 5, 3, no longer fit the bars. They fall, and new ones come.*

But only for that one step. The dividing worked because every answer came up as often as its chance said. As soon as the point has moved, the chances are different, and the old samples came up at the wrong rate. So this rule, as it stands, has to throw them away and roll again.

*The whole tree of 5.4. Balls stream up and the golden path swells: 4% to 93% in 100 steps, 2,700 attempts. Label: "our run, seed 0".*

Here's our tree, learning in that way. I've chosen small steps, with twenty-seven fresh attempts for each, and after a hundred of them, the golden path is at ninety-three percent.

*Left, a shelf of pages that never change. Right, a dial that writes a page, and every page turns the dial.*

In ordinary training, the text is just there, and it's the same whatever the model does. Here the model writes its own examples, so every step changes what it will learn from next.

## 10 · Ten points for everybody

*The machine of section 8, whole and running.*

So how do you take the gradient of a calculator? You don't have to. You take the gradient of the model's own chances, and the calculator tells you how hard to push.

*The tree with the points over its leaves: one 1 and 26 zeros. They turn into one 11 and 26 tens.*

Now suppose that our calculator is in a generous mood, and gives everybody ten extra points. A win gets eleven instead of one, and a miss gets ten instead of nothing.

*The leaves as they were. A question mark. End card: "Next: Better Than Expected".*

The right answer is still the best one, by exactly as much as before. So does it make any difference?

---

## For the video description

- **Look back:** in 1.2, what happened to the blame at a node on the flat side of its bend? And in 5.4, what did we do with the misses?
- **Pause and check:** the model gives an answer a chance of 1 in 4, and it scores 2. How much longer is its pull than the bare slope of its chance? (Eight times: four for the chance, two for the score.)
- **Try it:** write REINFORCE for the Countdown tree in about 40 lines of NumPy and plot the success rate. Ours is the function `tree` in [`experiments/arrows.py`](experiments/arrows.py).
- **Fine print:** the three weights become chances by the usual rule, softmax with powers of *e*. An arrow is a change of the three weights, drawn in the triangle in the same three coordinates; the point itself leaves up to 13 degrees off its arrow. The dashed arrow is the best turn of the weights, which isn't quite the steepest line across the triangle. Bricks are logarithms to base 2, slopes usually use base *e*, and that only changes the step size. That the undivided arrows end at 8 depends on the start and the scores: with 8 at 50 percent, they end at 22 once 22 starts at about 28 percent. Both walks use 1,000 throws a step. The thousand pulls are one run, picked because it's typical: over 20,000 runs, the average is off by about 56 percent of the true arrow's length after ten throws, 18 after a hundred and 6 after a thousand. With scores of 0 and 1, a step of this rule and a step of fine-tuning on the winners point in the same direction, and only differ in length, by the share of winners. The loop of 5.4 also kept its earlier wins, so the two don't follow the same curve. The tree took 2,700 attempts here, and 5.4 got to 71 percent with 216; the size of a step was our choice in both. There are ways to reuse old samples, and 5.8 is about them.
- **The name:** Williams called his method REINFORCE, and it's an acronym: "REward Increment = Nonnegative Factor times Offset Reinforcement times Characteristic Eligibility". The first is the step size, the last is the slope of the log, and the "offset" is what the next video is about.
- **Read a page:** page 5 of Williams' paper, with the rule and the theorem on one page. Or page 327 of Sutton & Barto, on why you divide.
- **Sources:** Williams 1992, *Simple Statistical Gradient-Following Algorithms for Connectionist Reinforcement Learning*, Machine Learning 8, 229–256 · Sutton & Barto, [*Reinforcement Learning*](http://incompleteideas.net/book/the-book-2nd.html), 2nd edition, section 13.3 · Lambert, [*RLHF Book*](https://rlhfbook.com/c/06-policy-gradients), the chapter on reinforcement learning
