# 7.2 · Ask It a Hundred Times

- **Draft 2, after the audit, as spoken.** Narration is plain text, word for word what is in `scenes/*.txt`. *Italics* describe the picture. The pauses are in the scenes' timing.
- The two questions and their forty percent are made up, and the tries are simulated by [`experiments/votes.py`](experiments/votes.py), so they carry the tag "illustration". So do the page of working, the tree and the grader's stack, which are drawings. The chances (99, 89, 66, 10 and 2 percent) are exact. No language model was run. The results in sections 2, 5, 6 and 7 are from papers. Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The slip**, a small lit card with a number: one try, one vote. White while nobody knows, gold if it's right, red if it's wrong.
- **The wall**, a hundred little votes of forty fresh tries each.
- **The skyline**, 128 real questions as 128 bars.
- **The calculator with one lamp** from 5.4, for somebody who can tell.
- **The shot to remember:** the red slips restack from six piles to three, to two, to one, while the vote is drawn afresh all the time and the needle falls from 99 to 10.

---

## 1 · Would you trust it?

*Forty white slips fall into place, each with a number. "24 of these are wrong", and they begin to shiver. Tag: illustration.*

Here are forty answers to one and the same question, all from the same language model, and twenty-four of them are wrong. Would you trust it?

*Nine open crates of pears; seventeen of the pears go bad and drop out. Below: 9 × 14 pears, − 17 bad, × 3 coins, = ?*

You have nine crates with fourteen pears in each, seventeen of the pears are bad, and you sell the rest for three coins apiece. How much do you make?

*A white bar fills to 40%, and the rest breaks into six red pieces.*

Let's say that the model gets this right only forty percent of the time. The rest of the time, it slips up somewhere, and ends on one of six different wrong answers. I've made those numbers up.

*The slips drop into a ballot box, where they're counted as bars. A dial waits, with a question mark. Three seconds of silence follow.*

But now count its forty answers like votes, and go with whichever number comes up most often. What do you think the chance is that this gets it right?

*The needle sweeps past 40 and past 60, and stops at 99%, in gold.*

It's ninety-nine percent, even though most of the answers are wrong, and we haven't taught the model anything.

*The title over the slips.*

So can you turn a mediocre model into a good one just by asking it again and again?

## 2 · Ways to go wrong

*Three columns, one per step: 9 × 14, − 17, × 3. Below, the nine crates fill the lower half. The bad pears go brown and drop out, and every good one turns into three coins, 327 in all. A light runs along the top, 126, 109, and a slip drops at the end: 327.*

Let's follow a few of those tries. This one works out that there are a hundred and twenty-six pears, takes away the seventeen, and multiplies by three, which makes three hundred and twenty-seven.

*A second line leaves at the subtraction and ends at 378, "bad pears forgotten". A third passes through 119, "10 too many".*

This one forgets about the bad pears, and lands on three hundred and seventy-eight, while this one forgets to borrow when it subtracts, and ends up with ten pears too many.

*Forty thin lines fray at different steps and end on seven numbers. All the good ones run together and turn gold.*

There are a lot of ways to go wrong here, and they lead to different places, but every try that makes no mistake has to end on the same number.

*The slips stack into seven piles and turn over: 16 gold, and red ones of 5, 5, 4, 4, 3, 3. "24 wrong". A dashed line at 5.*

Twenty-four of the forty slips are wrong, which is a clear majority, except that they don't agree with each other, and the tallest wrong pile has only five.

*A dashed line far above, "half of 40". An arrow from 5 up to 16.*

The right answer doesn't need more than half of the slips, it only has to beat each of its rivals.

*A hundred little votes, ten by ten, grow at once. Ninety-nine turn gold, one red.*

That might have been a lucky draw, of course, so I've worked out the odds, and the vote goes wrong about one time in a hundred. Here's what that looks like, with forty fresh tries in every square.

*The paper's own example, with its wrong $14. Then a hundred school problems: 56.5 light up white, and while forty slips fall past, gold ones bring it to 74.4%. Citation: Wang et al. 2022, Figure 1 and Table 2.*

In 2022, a group at Google tried this with a real model, on maths problems for schoolchildren. With a single answer to each, it got a little under fifty-seven percent right. When they let it answer forty times and took the vote, that went up to seventy-four.

## 3 · The hill

*A night road over a hill. A cyclist's lamp climbs slowly, 10 km/h, and flies down, 30 km/h. "average speed = ?". Four seconds to think, while the cyclist rides on.*

Here's another question, and this time I'd like you to answer it as well. You cycle up a hill at ten kilometres an hour, and you come back down the same road at thirty. What's your average speed for the whole trip?

*The hill sinks. The same bar, 40%. Forty blank slips hang above it and sway.*

Let's say the model gets this one right forty percent of the time too, and we collect forty tries again. How do you think the vote will go this time?

*They fall into two piles, 15 and 20, and turn over: 16 gold, 24 red.*

If you said twenty, the vote agrees with you, and I'm afraid you're both wrong.

*Four hours as four clock faces: 10, 10, 10 and 30 km. A line fills below: 60 km in 4 hours = 15 km/h.*

Suppose the road is thirty kilometres long. Then it takes you three hours to get up and only one to get down, so that's sixty kilometres in four hours, which makes fifteen.

*Forty lines. All the wrong ones run into one red ring, "the same slip", and out to 20.*

But twenty is such a natural mistake that I've let every wrong try make it. So all twenty-four wrong slips land on one pile, and that beats sixteen.

*The wall again. This time ten turn gold and ninety red. Then two bars: ask once, 40%; vote of forty, 10%.*

If we repeat the whole vote a hundred times, always with fresh tries, the right answer wins about ten of them. So you'd have been a lot better off asking only once.

## 4 · New piles

*Both results side by side. The two gold piles are the same height.*

The model was equally good at both questions, with sixteen right answers in both cases. So what's different?

*The hill goes, the pears spread out. "each try: 40% right". The red slips stir.*

It's where the mistakes go. Let me keep the model right forty percent of the time, and only change how its mistakes are spread.

*The shot to remember. The vote is drawn afresh again and again, so all piles flicker up and down, and the dial shows the chance. The red slips lift off and restack: six piles, 99%; three, 89%; two, 66%.*

If I ask it afresh again and again, then with six wrong piles, the right answer wins ninety-nine times in a hundred. With three, it's eighty-nine, and with two, it's sixty-six.

*They all go on one pile, which towers over the gold one. The needle drops to 10%.*

And when they all land on one pile, it only wins when it gets unusually lucky, which is one time in ten.

*Every slip turns white and loses its number. The tallest pile glows, "the favourite"; the other, "right?".*

All the vote can see is how tall the piles are, so what it finds is the model's favourite answer, and we've been hoping that the favourite is also the right one.

*The forty slips fly onto the 40 of an axis, tries. A light runs along the bottom, then up: chance that the vote is right. One slip is left, at one try, with a dot at 40%.*

Would it help to ask even more often? Along the bottom is the number of tries, and upwards is the chance that the vote is right. With a single try, both questions start at forty percent.

*One line climbs to 100%, the other sinks to 2%.*

For the pears, it climbs until it's practically certain. But for the hill, it only ever goes down, and by a hundred tries, it's at two percent. So asking again only makes the vote surer of what the model was leaning towards anyway.

## 5 · Four neighbours

*"does this really happen?" Slips rain on a city of 128 bars, which grows under them.*

I made up both of those questions, so does this happen in practice? In 2024, a group from Stanford, Oxford and Google took a small language model, picked a hundred and twenty-eight competition maths problems, and asked it each of them ten thousand times.

*The skyline rises, sorted. One bar lights up, "one question". Citation: Brown et al. 2024, read off Figure 8.*

Every bar is one question, and its height is how often the model got it right, from almost never on the left to almost always on the right.

*A light runs along and turns each bar gold or red. A dashed line at half; everything above it is gold. A frame around the middle.*

Now I'll colour a question gold if the vote found the right answer, and red if it didn't. At the right end that's no surprise, because more than half of the tries are right, so nothing can beat them. But in the middle, the colours are all mixed up.

*In on four bars of the same height: gold, gold, red, red. "2 won", "2 lost".*

And look at these four neighbours. The model gets each of them right about forty percent of the time, and the vote wins two of them and loses the other two. How good the model is at a question isn't enough to tell you which way it'll go.

## 6 · Somewhere in the pile

*Along the low red bars, and into one: a heap of grey slips fills the frame, and five shine gold. Two questions on plates, and the word "coverage".*

Even in these low red bars, the right answer nearly always came up at some point. So there are two separate questions. Did the right answer ever come up? That's called coverage. And if it did, could you pick it out?

*Axes: 1 to 10,000 tries, and the share of the questions. At each mark stands a pile ten times as big as the last. They go, and a dot appears at 27%. Citation: Brown et al. 2024, read off Figures 7 and 8.*

Here's coverage. Along the bottom is the number of tries, each step ten times as many as the last, and with a single one, the model gets twenty-seven percent of the questions.

*The white line climbs: 83% at a hundred, 98% at ten thousand.*

Ask it a hundred times, and for eighty-three percent of them, the right answer is somewhere in the pile. And after ten thousand, it's ninety-eight.

*A gold dot pulses at the start, "the vote". Two seconds of silence.*

And how many of them does the vote get?

*It creeps to 40% and lies flat at 41%. The gap between the lines fills with slips, a few of them gold: "found, and not noticed".*

At a hundred tries it's at about forty percent, and there it stays. By then the model has found the answer to nearly every question, and it hasn't noticed.

## 7 · Somebody who can tell

*Slips run under the calculator from 5.4. Dark, dark, a red cross, and at last the lamp turns gold: "one is enough".*

What's missing is somebody who can recognise a right answer, like the calculator we had for our number puzzle. Then it doesn't matter how popular an answer is, because a single right one will do.

*A hundred red bugs. Sixteen become white ticks, "1 try: 16%", then forty more gold ones, "250 tries: 56%". Citation: Brown et al. 2024, Section 2.1.*

For programs, you often have that, because you can run them. The same group took bugs from real software, and with one try, a model fixed sixteen percent of them. With two hundred and fifty tries, and the project's own tests to pick out what works, it was fifty-six.

*A page of working, "no test". A bar of light goes down it: a tick, then a cross at the first wrong step. Marked pages stream into a network in a case, "800,000 steps, marked by people". Citation: Lightman et al. 2023.*

A maths problem doesn't come with a test, though. So in 2023, a team at OpenAI trained a second model to be the grader. People marked eight hundred thousand steps in its solutions as right or wrong, until the grader could do it by itself.

*A heap, "1,860 tries each", and two glass columns: the vote 70%, the grader 78%. Citation: Lightman et al. 2023, Figure 3.*

They were using a much stronger model, for which the vote already got seventy percent of the problems right. Choosing with the grader, from the same pile of solutions, got seventy-eight.

*The 128 questions again. The vote's line in white; below it, in red, "a ready-made grader". Citation: Brown et al. 2024, read off Figure 7.*

But it has to be a good one. On those hundred and twenty-eight questions from before, a ready-made grader did even worse than the vote.

*A tree grows upwards. A light sweeps each level, weak branches get a cross, and the best three fork again. "tree search".*

And if you can grade every step, you could drop whatever looks bad right away, and carry on from the best ones. That's called tree search, and in 2023, it looked like an obvious next move.

*Two lines: tree search leads, the other catches up and passes it. Citation: Snell et al. 2024, Figure 3.*

When another group tried it in 2024, it beat grading finished answers as long as they searched only a little. The harder they searched, the more of that lead melted away, and often it ended up behind.

*The grader sorts a stack, best on top. The slips turn over, and the top ones are red.*

You've seen this before: search hard enough, and you find the judge's mistakes.

## 8 · The other thirty-nine

*The slips of both questions fall into their piles, white. The favourite glows, "vote". The calculator passes over the hill's piles and finds the lower one. Without it, the taller one glows, and turns red.*

So, can many mediocre answers add up to a good one? If the right answer is the model's favourite, they can, and all you need is a vote. If it isn't, you need somebody who can recognise it. And if you have neither, asking again only makes you surer of a mistake.

*The slips line up, fall away, and forty new ones arrive. One is lifted out and the others fade.*

But whichever way you choose, the model is still the same as before, and tomorrow it'll need its forty tries all over again. We pick one slip, and throw away the other thirty-nine.

*They come back and turn over, gold and red. Eight stand large in front, each with a question: + ? or − ?. End card: "Next: GRPO: Grading on a Curve".*

We've thrown tries away before, and regretted it. So if a checker tells us which of these are right, how much should the model learn from each?

---
## For the video description

- **Look back:** in 5.4, what did the calculator make unnecessary? And in 6.3, what do you find when you search too hard for the best score?
- **Pause and check:** with three votes instead of forty, is the hill question better or worse than asking once? (Worse: 35 percent against 40.)
- **Try it:** change the piles in [`experiments/votes.py`](experiments/votes.py). How much of the mistakes has to land on one answer before voting hurts? Or ask a small model the same question forty times, plot its accuracy against the number of votes, and look for a question where more tries make the vote surer of a wrong answer.
- **Fine print on the votes:** forty independent tries, each right with a chance of 40 percent, the mistakes spread evenly over six, three, two or one wrong answers. The answer with the most votes wins, and a tie for first place is settled by drawing lots. Then the right answer wins 99.1, 89.0, 65.7 and 10.2 percent of the time. If a tie counts as lost, it's 98.8, 87.0, 62.3 and 7.4. Every one of the hundred little votes has forty fresh tries. The ones on screen were picked to be typical: sixteen right out of forty, and 99 or 10 wins in a hundred.
- **Fine print on the papers:** the 56.5 and 74.4 percent are PaLM, with 540 billion numbers, on the school maths problems of GSM8K. The 56.5 is for its single likeliest answer, without dice. The 128 questions are from the MATH collection, the model is Llama 3 with 8 billion numbers, and the colours in the paper are green and red. The bar heights, the 27 percent, the vote's line and the ready-made grader's are read off Figures 7 and 8, so they may be off by a few tenths of a point. With 250 tries, a bug counts as fixed if any of them passes the project's own tests, which isn't a perfect check: the authors found that about one in nine of those problems had unreliable tests. OpenAI's two models are much stronger ones, based on GPT-4. The marks were right, wrong or neutral. The vote solved 69.6 percent of 500 problems from MATH, and the grader 78.2, out of 1,860 solutions to each. A third way, a grader that had only learned from final answers, reached 72.4. The two graders weren't trained on the same data, so that comparison isn't quite even, but a smaller one in the same paper, with equal data, points the same way. The tree search lost its lead on average, but on the harder questions it stayed ahead.
- **Weren't those lucky guesses?** With ten thousand tries, anybody might hit the right number. The authors read 105 solutions with a right answer, on the easier school problems, and in 96 of them the reasoning held up.
- **Read a page:** Figure 8 of *Large Language Monkeys*, page 11, the skyline of this video.
- **Papers:** Wang et al. 2022, *Self-Consistency Improves Chain of Thought Reasoning in Language Models*, [arXiv:2203.11171](https://arxiv.org/abs/2203.11171) · Brown et al. 2024, *Large Language Monkeys*, [arXiv:2407.21787](https://arxiv.org/abs/2407.21787) · Lightman et al. 2023, *Let's Verify Step by Step*, [arXiv:2305.20050](https://arxiv.org/abs/2305.20050) · Snell et al. 2024, *Scaling LLM Test-Time Compute Optimally*, [arXiv:2408.03314](https://arxiv.org/abs/2408.03314)
