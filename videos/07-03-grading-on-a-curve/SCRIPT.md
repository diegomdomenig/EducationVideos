# 7.3 · GRPO: Grading on a Curve

- **Revised after the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- Every number about the groups of eight and the tree is ours, computed by [`experiments/curve.py`](experiments/curve.py) and saved in [`data/curve.json`](data/curve.json). No network was trained. Pocket is imagined and carries the tag "illustration". Results named on screen come from the papers. Sources in [`FACTS.md`](FACTS.md).

**The thread.** The same right answer earns +2.65 in one group of eight and +0.38 in another. The factor of seven is the group's average, which the viewer knows from 5.6. The rest is a division by the group's spread, the only new step, and it makes the units of the score vanish. Grading like this has a price that the viewer can work out alone: on a curve, the class average is always zero, so the loss can't show whether the model gets better.

**Objects that run through the video**

- **The tree** of 5.4, drawn with its [`countdown_tree.py`](../05-04-sample-check-keep/scenes/countdown_tree.py), with eight balls per group.
- **The water**, the average of 5.6. Above it an arrow pulls towards its path, below it the arrow turns round and pushes away.
- **The curve frame, the shot to remember.** A glowing frame round the eight columns, with the water line through its middle and its height set by the spread. It stretches or squeezes, with everything in it, until the spread is exactly one tall. A left group and a right group go through it side by side, one the other upside down.
- **The bent line** of 5.8, **the leash** of 6.2 and the two **towers** of 5.7, model and critic.
- **The calculator** with the display of 5.5, now with a dial: "out of 1", "out of 10", "out of 100".
- White: chances and arrows. Gold: right answers. Red: what goes wrong. No blue.

---

## 1 · Seven times as much

*Two copies of the same line, 5 × 3 + 7 = 22, large, left and right, in gold. A white arrow grows from each: the left one shoots up through the frame, +2.65, the right one is a stub, +0.38.*

Here's one answer, twice. Both copies answer the same question, they're the same down to the last character, and both are right. A model is about to learn from them, and the one on the left gets a weight of two point six five, which is a hard push towards writing this again. The one on the right gets nought point three eight, which is hardly more than a nudge.

*Behind each answer, seven more tiles come up, face down.*

So one of them is worth seven times as much as the other, and that isn't a mistake. What I've been hiding is that each came in a group of eight, with seven other answers to the same question. What would those have to look like?

**[pause, three seconds]**

*The tiles tremble, but stay closed. Title.*

By the end, you'll be able to work out both numbers yourself, and then you'll know the method behind one of the best-known reasoning models.

## 2 · The other seven

*Left, the even tree. Eight balls climb; one reaches the 22. The seven tiles turn over: all wrong. Right, the same tree with a thick golden path. Eight balls; seven golden tiles and one miss.*

The question is our old puzzle, making twenty-two from three, five and seven. On the left, the model is still a beginner. It had eight tries, and this was the only one that worked. On the right is the same model, much later in its training, and there it got seven out of eight.

*Eight columns on the left. The water rises to 1/8. The gold one stands 7/8 clear of it; the seven others hang just below, and their arrows turn round.*

If that was your guess, you've remembered what we found two parts ago: what counts isn't the score, but how far it's above the average of the group. On the left, the average is an eighth of a point. So the right answer keeps seven eighths, and every miss ends up an eighth below the water, where its arrow pushes the model away.

*On the right the water rises to 7/8. Seven thin golden rims, and one column plunges.*

On the right, the average is already at seven eighths, so each right answer keeps only the last eighth. Seven eighths against one eighth, and there's your factor of seven, all of it.

*The columns of the opening beside the new ones: ⅞ and 2.65, ⅛ and 0.38. "× 3" between each pair.*

But seven eighths isn't two point six five, and an eighth isn't nought point three eight. Both of the real weights are about three times as large, so somebody has stretched them, and by the same amount. That stretching is today's only new step.

## 3 · Out of a hundred

*The calculator with its red dial, "+10". The columns and the water rise together, and nothing changes above it. Then the dial is swapped for another one: "out of 1", "out of 10".*

To see what it's for, remember the calculator that gave everybody ten extra points. We subtracted the average, and the gift was gone. Now take the one that also gives something for coming close. If it marks out of one, that's half a point, and if it marks out of ten, it's five. Does subtracting the average help us with that?

**[pause, two seconds]**

*The columns stretch to ten times their height, the water with them, and the arrows leave the frame.*

It doesn't, because the average is ten times as large too, and so is every distance from it. So the model takes steps that are ten times as big.

*Three trees side by side: out of 1, out of 10, out of 100. The left one swells slowly, the middle one fast; the right one lurches and stays lost among near misses. Under each, its share: 64%, 96%, and "nearly half: lost".*

Here's our tree, learning from groups of eight, with nothing changed but the units. Marked out of one, it makes twenty-two about two times in three after a hundred groups. Marked out of ten, it's at ninety-six percent, because longer steps happened to suit it. And out of a hundred, it throws itself at whatever came close first, and nearly half of the runs still haven't found the twenty-two after three hundred groups.

*Then eight bare scores, and an empty box under a dividing line: "÷ ?".*

You could repair each case by hand with another step size, but it would be nicer to divide by something, so that the units never matter. All you have is the eight scores, so what would you use?

**[pause, three seconds]**

## 4 · On a curve

*The beginner's eight columns, large, with the water through them. Eight distances light up. They become squares, one large and seven tiny; the squares melt into one average square, and its side stands up beside the columns: 0.33.*

You need something that grows tenfold whenever the points do, and one good choice is how far a score typically lies from the average. For the beginner, one answer is seven eighths above the water, and seven are one eighth below. Square those eight distances, take the average, then the square root, and you get almost exactly a third. That's called the spread, or the standard deviation.

*The key shot, left half. The glowing frame closes round the columns, as high as the spread, and stretches until it's 1 tall. The columns grow with it: +2.65, and seven times −0.38.*

Now let's use it as our ruler. Seven eighths is about two point six five of those spreads, and there's our first number.

*The right half. The other group glides in beside it, exactly upside down. Same frame, same stretch: seven times +0.38, and one −2.65 in red.*

The group on the right is the same picture upside down. So it has the same spread, and every right answer gets nought point three eight. The hard push now goes to the one miss.

*Exam papers: "7 out of 10", "70 out of 100", "17 out of 20". The same grade lands on all three.*

Some teachers mark an exam like that, and it's called grading on a curve. Your grade doesn't say how many points you got, but how far you are from the rest of the class, measured by how much the class differs. So it's all the same whether the exam was out of ten or out of a hundred, and whether everybody got ten points for free.

*The three trees again, dials still at 1, 10 and 100, now with the frame. All three grow, branch for branch the same: 97%.*

And here are our three trees again, graded on a curve. They're now the same tree, branch for branch, and after a hundred groups, all three are at ninety-seven percent.

## 5 · When everybody agrees

*Seven groups in a row, one right answer to seven right ones, all in their frames: 2.65, 1.73, 1.29, 1, 0.77, 0.58, 0.38. The gold sinks from left to right while the misses below grow.*

Let's go back to the strict calculator, which only says right or wrong, and line up all the groups there could be, from one right answer to seven. The rarer a right answer is, the harder it pulls, and the rarer a miss, the harder it pushes.

*Two more groups slide in at the ends: all wrong, all right. The frame snaps shut to a line, and no arrow is left. Behind them, the beginner's tree with group after group of eight misses.*

But what about the two ends? If all eight are wrong, nobody is better than usual, and there's no spread to divide by, so every grade is nought. For our beginner, that's what happens in three groups out of four, and once it's good, it happens again, because all eight are right. It learns in between, while it's sometimes right and sometimes not.

*The lone win, +2.65. Its working is swapped: "5 + 3 = 8", "8 × 7 = 22". The lamp still says "right", and the arrow doesn't stir. Tag: illustration.*

And that lone win needs some caution. The calculator can't tell good reasoning from luck, and the curve then gives that luck the hardest push there is. That's one of several leaks, and they'll get a video of their own.

## 6 · One tower fewer

*A lit page: DeepSeekMath, February 2024, "Group Relative Policy Optimization". Two towers beside it, as in 5.7. Eight answers and their water line slide in front of the critic, and it fades.*

In February 2024, a group at DeepSeek put this into a paper on mathematics, and called it group relative policy optimization, or GRPO. The usual method, PPO, trains a critic next to the model, a second network that predicts how well an answer will go. But if you've asked the same question eight times, you can look at how the others did, so the critic can go.

*Three rungs, one above the other, each with its picture in motion: the pull and the water, "1992"; the frame, in gold, "for each question"; the bent line, "2017". A leash hangs at the side.*

You might think that this is a new kind of reinforcement learning, so let's climb our ladder once more. At the bottom is the pull of every answer that you sample, and something to compare it with, so that luck doesn't drown it. Ronald Williams had both in 1992. Then we divide by the spread, so that the units don't matter. That's an old habit too, but they did it for each question by itself. On top is PPO's bend, which kept one lucky eight from eating the whole pile, and at the side is the leash, which keeps the model close to where it started.

*The top rung close up. A page at ratio 1, far from the bend. The line in the paper lights up: "a single update following each exploration stage".*

And there's a detail in that paper that I'm fond of. In their own training, they learned from every batch of answers just once, and then wrote new ones. So how much did the bend do?

**[pause, two seconds]**

*The page stays at 1, and the bend goes dark: "our deduction".*

They don't say so, but if you work it out, nothing at all. The bend only matters once an answer has become likelier or rarer than it was when it was written, and a fresh one hasn't. So what they ran was in essence the rule from 1992, graded on a curve.

*The gold rung is pulled out too, and the ladder still stands. Citation: Liu et al. 2025, Figure 8.*

A year later, another group dropped the division too, and in one small test, their model learned at least as well.

## 7 · Two halves

*Two empty sockets fill the frame: "where the score comes from" and "what you do with it". The curve frame clicks into the second. A judge behind glass drops into the first, and stars of light come out. Caption: competition maths, 47 → 52%.*

So there are two separate choices here: where the score comes from, and what you do with it. GRPO is only an answer to the second. In that paper, it still came from another network, trained on checked answers, and the model went from forty-seven to fifty-two percent on competition maths.

*The judge drops out, and the calculator with its lamp falls into its place: "verifiable rewards". Citation: Tülu 3, November 2024. In the second socket stands PPO, with the critic's tower.*

The checker that you and I have been using got its name that November, at the Allen Institute for AI. They swapped the judge for a program that only checks whether the answer is right, and called that reinforcement learning with verifiable rewards, or RLVR. And they still trained with PPO, critic and all.

*The calculator in the first socket, the frame in the second, and the machine starts: eight answers, lamp, water, frame, arrows, round and round.*

If you put the two together, all you need is a question whose answer can be checked, eight attempts, a curve, and a small step. That's remarkably little machinery for making a model better at reasoning.

## 8 · The flat line

*Pocket's tower with a stream of Countdown puzzles (tag: illustration). Night passes over it. In the morning, a chart fills the frame: "loss, without the leash", a line along zero from edge to edge.*

Suppose we give this to Pocket, with thousands of Countdown puzzles, and let it run overnight. In the morning we look at the loss, and it's a flat line at nought, just as it was last night. Is something broken?

**[pause, three seconds]**

*The beginner's grades on a balance: +2.65 on one side, seven times 0.38 on the other. It's level. All seven groups of section 5, one after another, all level, before the voice says so.*

Add up the grades of a group. There's two point six five, and seven times minus nought point three eight, which makes nought. It always does, because we've subtracted the average.

*"grade × ratio", and the ratio turns to 1.*

What training tries to raise is each grade times its ratio, and for a fresh answer that ratio is one. So, leaving the leash aside, the loss is just this sum, and it says nought for a beginner and nought for a master.

*The eight arrows on the tree. Their grades cancel on the scale, but on the tree each pulls at its own path, and the golden one swells.*

The model does learn, though, because each of those grades pulls on a different answer, and the pulls don't cancel. It's only the number that can't show it. When you grade on a curve, the class average is the same every year, however much the class has learned.

*The raw marks come back: how many of eight are gold. They line up along the night as a rising curve, "right answers". A second line, "puzzles it has never seen", climbs a little below it. Tag: illustration.*

So you have to go back to the marks from before the curve, and count how many answers were right. That's the line to watch, together with the same count for puzzles that it has never practised on.

## 9 · A rare thing

*The two gold answers of the opening, with their arrows, and now with their groups around them.*

So why was the same right answer worth seven times as much? One was written by a model that hardly ever gets there, and the other by one that nearly always does. The weight never told you how good the answer is. It told you how rare a right answer was, for the model that wrote it.

*The answer on the left opens up into a long page of working, line after line, off the top of the frame. The one weight, +2.65, lights every token of it equally.*

And that weight goes to every token of the answer, from the first scribble to the last line. Nobody has told the model how long its working should be, or what to write in it.

*The page keeps growing, and a clock starts beside it. End card: "Next: The Model That Stopped to Think".*

So what happens if you let a model write for as long as it likes?

---

## For the video description

- **Look back:** in 5.6, why does it cost nothing to subtract the average? And in 5.8, what's the ratio of a fresh page?
- **Pause and check:** two of eight answers are right. What does each right one get, and each miss? (The average is ¼ and the spread is 0.43, so +1.73 and −0.58.) And what's the largest weight that a group of eight can give? (2.65, the square root of seven.)
- **Try it:** turn your REINFORCE code from 5.5 into GRPO. It takes two more lines: subtract the group's average and divide by its spread. Ours is the function `grades` in [`experiments/curve.py`](experiments/curve.py). Then multiply all scores by ten and see what changes.
- **Fine print on 2.65:** we divide the sum of the squares by eight. The paper only writes "std". Many programs divide by seven, which is meant for estimating the spread of a larger crowd from a sample. Then the numbers are 2.47 and 0.35, and the factor between them is still seven. Programs also add a tiny number to the spread, so that a group in which all agree gives nought instead of an error.
- **Fine print on the tree:** groups of eight, one update for each, step size a half, full marks for 22 and half marks for numbers at most 14 away, as in 5.8. Averages over 1,000 runs; after 100 groups 64, 96 and 52 percent with only the average subtracted, and 97 percent on the curve in all three units. After 300 groups marked out of a hundred, 45 percent of the runs have a chance below 1 in 100 of making 22. The curve isn't magic: its steps happen to have a good length for this tree, and with steps ten times as long, about a quarter of its runs lose the 22 as well. What it does is to make them independent of the units. Without the half points, marking out of a hundred does no harm here, because there's nothing second-best to lock on to. "Three groups out of four" is for the strict calculator, one point or nothing: (26/27)⁸ = 74 percent.
- **Fine print on the loss:** it's exactly nought when each group is used once, every answer counts equally whatever its length, and the leash isn't included. With several updates for each group the ratios move away from one, and the number wobbles around, but it still doesn't tell you how good the model is.
- **What the paper did:** 64 answers for each question, about 144,000 questions, a model with seven billion numbers, and a leash of 0.04. Grade-school maths went from 82.9 to 88.2 percent, competition maths from 46.8 to 51.7. The leash moves out of the score and into the loss, so that it doesn't disturb the grades.
- **The bend isn't useless.** That it did nothing in the first paper is our deduction, from "a single update following each exploration stage". DeepSeek-R1 was trained with 16 small updates on each batch, and there, the authors call the setting of the bend crucial.
- **Is it better than PPO?** The same lab later compared the two and found that PPO can come close if its dial from 5.7 is turned all the way to "wait and see". Their case for GRPO is that it's cheaper and needs less tuning (DeepSeek-R1, supplement A.3).
- **Old habits:** dividing by a spread was common in reinforcement learning before, usually across a whole batch. GRPO does it inside the group of one question.
- **Leaving out the division:** Liu et al., Figure 8, one model with 1.5 billion numbers on 3,000 questions. In the figure the lines lie close together, with one run each; the authors read it as a small gain. Whether the division helps or harms is disputed, and 7.6 looks at both sides.
- **Read a page:** page 13 of DeepSeekMath, with the picture of the missing critic and the whole formula. You now know every symbol in it.
- **Papers:** Shao et al. 2024, *DeepSeekMath*, [arXiv:2402.03300](https://arxiv.org/abs/2402.03300) · Lambert et al. 2024, *Tülu 3*, [arXiv:2411.15124](https://arxiv.org/abs/2411.15124) · Liu et al. 2025, *Understanding R1-Zero-Like Training*, [arXiv:2503.20783](https://arxiv.org/abs/2503.20783) · DeepSeek-AI 2025, *DeepSeek-R1*, [arXiv:2501.12948](https://arxiv.org/abs/2501.12948) · Williams 1992, *Simple Statistical Gradient-Following Algorithms for Connectionist Reinforcement Learning*

## Notes for the recording

- Words to listen to: "GRPO" (letter by letter), "RLVR", "PPO", "two point six five", "nought point three eight", "DeepSeek".
