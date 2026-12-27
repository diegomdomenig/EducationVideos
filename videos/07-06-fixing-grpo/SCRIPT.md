# 7.6 · Fixing GRPO

- **Revised after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- The curves of the real run are read out of a paper's own figure by [`experiments/read_figure.py`](experiments/read_figure.py). The toy with its two weights, the stretching and the silent groups are ours, computed by [`experiments/rule.py`](experiments/rule.py). No network was trained. Sources in [`FACTS.md`](FACTS.md).

**The thread.** In a real training run, the wrong answers grow twice as long, although nobody pays for length. The viewer looks for the culprit, rules out the obvious suspects in a toy where length can't matter, and finds it in the rule: each answer's push is divided by its own length, so the long mistakes, which would say "stop sooner", can hardly be heard. That repair is clean but hardly moves the score. So the question becomes what does cost points, and we follow the push through the rule's other division, to the groups that give no push at all. In one published list, skipping them brought the largest step.

**Objects that run through the video**

- **The strips.** Every answer is a horizontal strip of small cells, one cell for each line of working, drawn to scale. Its last cell is a square stop mark. A wall is eighteen thick strips under each other, whose lengths follow the toy's.
- **The paint.** Every answer gets one jar of paint, the size of its grade: red for a wrong one, gold for a right one. The paint is spread evenly over the cells, so a short strip is deep red, and a long one is nearly white. Colour is loudness: how clearly you can hear what this answer says about stopping.
- **The shot to remember:** a wall of deep red strips that grows to the right during the training and turns pale as it grows, until it runs out of the frame. The same wall comes back later under the repaired rule, evenly red, and stays as it is.
- **The rule**, one line, put together from things already seen: grade, spread, length. The two divisors are two sockets that can glow red, and be pulled out.
- **The curve frame** and the seven groups of 7.3.
- **The wall of groups**, a thousand small groups of eight as one image, which goes dark.
- White: chances, scores and lengths. Gold: right answers. Red: wrong answers and the faulty term. No blue.

---

## 1 · Longer and longer

*R1-Zero's growing answers from the last video, as rising columns. Then a chart: the score line draws itself at once, with "a small model" beside it: the score, white, up and then level. It shrinks upwards. Below it two bundles of strips grow with the paper's lengths. The gold ones stop at 445 tokens; the red ones go on, from 960 to 1,980. Citation: Liu et al. 2025, Figure 5.*

Last time, longer and longer answers looked like a model that was learning to think. So here's another training run, from a paper of 2025, in which a small model practises maths problems with GRPO.

Its score shoots up, and then levels off. The right answers grow at first, to a bit more than four hundred tokens, and settle there. But the wrong ones start at about a thousand, and they keep growing, to twice that length, although the score stopped rising long ago.

*The checker, a pocket calculator with a lamp, looks at the last cell of a big red strip only, and lights up red. Beside it: "paid for length: 0". The strip gets more and more cells, and is squeezed to stay in the frame.*

Nobody asked for that. The checker only looks at the result and says right or wrong, and it doesn't pay a thing for length. So who's teaching this model to be wrong at greater length?

**[pause, two seconds]**

*Title, on a wall of red strips that is growing already.*

## 2 · A world without a reason

*A pile of wrong answers. Short, easy ones turn gold and leave; the long ones stay behind and move up close. "suspect: the hard ones take longer".*

You may have a suspect already. As the model improves, the easy problems get solved, and what's left among the wrong answers are the hard ones, which take more writing. That's a good thought, so let's build a little world in which it can't be the reason.

*The toy, "a little world". A strip is written cell by cell, then a fork: "go on" or "stop". Then two strips, "on the right track" and "lost", and a bar for each one's chance to stop, both 1 in 10.*

Here, a model writes its answer line by line, and a line stands for a token. After every line, it either stops or goes on. Sometimes it's on the right track, and sometimes it's lost, and let's say that it notices which. So it has just two things to learn: how readily to stop when it's on track, and how readily when it's lost.

*"A coin decides: right or wrong." Eight coins, eight strips, eight ticks or crosses. The strips get more cells, and nothing changes: "more lines change nothing".*

Everything else is fixed. Half of the answers are right, whatever the model does, and another line never helps and never hurts. Now we train it with GRPO, in groups of eight. What should happen to the length?

**[pause, three seconds]**

*The key shot, first time, in white: two walls of strips, ten lines wide, over a ruler. "longer? shorter?", then "nothing?". Then the lower wall grows and runs out of the frame, while our view draws back and the ruler is squeezed. The upper one shrinks to a single column. Large: "10 → 273 lines" and "10 → 1 line", "after 400 groups".*

Nothing should, because length makes no difference here. Yet after four hundred groups, the lost answers have gone from ten lines to more than two hundred and fifty, while the right ones have shrunk to a single line.

*The real run's right answers, 154 → 445 tokens. Then, "in our little world", three suspects as large cards: a mountain (hard problems), the checker, and a division sign (the rule). The first two are crossed out one by one, and the third lights up.*

In the real run, the right ones did get longer, because there, writing more really helps. In our world it can't, there are no hard problems, and the checker never says a word about length. So it has to be the rule itself.

## 3 · Two voices

*Close up, a strip of two cells, the last with its square stop mark. The view draws back, and a strip of fifty appears below. The same jar of red paint for each, "grade −1". The paint flies onto the cells; then "−1 ÷ 2" and "−1 ÷ 50", and the long one goes pale.*

Let's take two wrong answers from the same group, one with two lines and one with fifty. They're equally wrong, so they get the same grade. When we built GRPO, I said that the grade goes to every line of the answer. What I left out is that it gets divided first, by the number of lines.

*Both at full strength again: "what do they say about stopping?"*

But before we divide anything, what does each of these two say about stopping?

**[pause, two seconds]**

*The short one, large, with "go on" and "stop" on its cells. Below, a line with "stop less" to the left and "stop more" to the right: a thick arrow to the left, a tiny one to the right. "don't stop here". The long one has the same thick arrow, but forty-nine small ones to the right: "49 × go on", "you should have stopped sooner". Net: −0.8 and +4.0.*

In the short one, half of the blame lands on the decision to stop, so it says: don't stop here. In the long one, nearly all of it lands on going on, forty-nine times. So the long answer is the one that says: you should have stopped sooner.

*"÷ 2" and "÷ 50". The arrows shrink, −0.8 → −0.4 and +4.0 → +0.08, a stub, and the long one's quote fades.*

As long as both kinds speak at full strength, they keep each other in balance. But now we divide. The short answer loses half of its voice, while the long one is divided by fifty, and you can hardly hear it.

*The key shot, second time, with the paint: "short: loud", "long: pale". Then the captions leave, and the deep red wall grows past the edge of the frame and turns pale, while our view draws back. Alone above it, large: "10 → 273 lines".*

So here's our wall again, with the blame as paint. The deep red strips are the short ones, and they're loud. The long ones, which could hold them back, are pale. So the answers grow, and the longer they get, the paler they are.

*The gold wall draws together to one bright column: "well done, stop here".*

With right answers it's the other way round. The short ones are loud as well, but they say: well done, stop here.

*Ten dots, "lost", go out one by one, from 10 times in 10 to 6, and the wall under them falls with them: 273, 208, 147, 91, 43 lines. A dashed line at ten: "four times as long".*

It does need some sense of when the model is lost. But a hunch that's right six times in ten is enough to make those answers four times as long.

## 4 · The same for everybody

*The short and the long strip again. "÷ 2" and "÷ 50" become "÷ the same number", twice, and every cell gets the same red.*

The repair is almost disappointingly small. You divide by the same number for everybody, so that a line gets the same push in a long answer as in a short one.

*A frame around the long strip: "25 times as much in total". Then the plate on a fingertip, from 5.6. On one side heavy "stop" blocks, on the other nine times as many light "go on" blocks. It wavers, and settles level: "they cancel", "+10 for everybody".*

You might worry that long answers now get far too much blame, and they do get more in total. But every "stop" is pushed down, and so is every "go on", and if you add up a great many answers, the two cancel exactly. It's the plate on the fingertip that we had with the ten extra points.

*The key shot, third time: the wall, evenly red, trembles and stays ten lines wide. "400 groups later", "still 10 lines".*

So this time, after four hundred groups, our little model still writes ten lines, as it should.

*Back to the real run: the red line of the wrong answers' length climbs to 1,980. A white one rises to 1,265 and sinks back to 959, "without both". Then four strips: plain GRPO, without ÷ spread, without ÷ length, without both; the last two, framed, are shorter. "Figure 8, read by eye".*

As for the real run, Zichen Liu and his colleagues, whose chart this is, trained the same model again with this division taken out, and one more that we'll come to. The wrong answers ended up where they'd begun. And when they took the two out one at a time, it was this one that kept the answers short.

*Two bars, "problems right", 23% and 23%, and beside them the two strips, one twice as long. "hard problems" is crossed out for good. Then "three repeats: a small gain", and "half as long".*

Both models got about as many problems right, so both were left with the hard ones, but only one of them started to ramble. That clears our first suspect.

It also means that the repair didn't buy much here. Over three repeats, the authors do report a small gain in the score, but it's nothing like the difference in length.

*The score line, and above it an empty golden stretch up to 100%.*

So we've got our culprit for the length. But if it isn't what's costing us points, what is?

## 5 · The other division

*The rule in large type, "the push on each line": grade ÷ spread ÷ length. "length" drops out, "spread" lights up. Then the seven groups of 7.3, one right to seven right, first close up. They're stretched: × 3.0, 2.3, 2.1, 2.0, 2.1, 2.3, 3.0, and fill the frame.*

Our rule has one more division in it, the one by the spread, which we needed so that the units of the score don't matter. Let's watch what it does to each group. With four right answers out of eight, all the grades get doubled, and with one or seven, they're tripled.

*"× 2 for everybody: longer steps". All are squeezed by a half, and what's left is × 1.5 at the ends and × 1 in the middle. The lone gold one on the left lights up, "a rare success", then the lone red one on the right, "a rare slip".*

So part of what it does is just to take longer steps, and you could have that by turning up the step size. What's left is a tilt: a group in which nearly all the answers agree gets stretched one and a half times as much as an evenly split one. That makes a rare success on a hard question louder, but also a rare slip on an easy one.

*"a fault?" A chart with both names and empty tracks, "better without" to the left and "better with ÷ spread" to the right. Liu et al. 2025: slightly to the left. Ge et al. 2026, three tests: +2.1, +2.9, +4.2 points. Below, a dashed empty track, "the big labs": "no public test found".*

Is that a fault? With a small model, Liu's group reports that it did slightly better without the division. In 2026, a group from MIT, Wisconsin and Maryland tried a model of the same size, and did better with it, by two to four points.

So that's still open, and as of December 2026, I haven't found a public test at the scale of the big labs.

## 6 · The silent groups

*"Eight answers", red columns, level with the water, "average", and a large 0 under each. They sink into the line and go dark.*

But there's one place where there's nothing to stretch at all. If all eight answers are wrong, they're all average, so all the grades are zero.

*"The question left over from R1". A puzzle solved 1 time in 20, eight tries: "all eight wrong: how often?"*

That was the question we had left over from R1. Take a puzzle that the model solves one time in twenty, and give it eight tries. How often will all eight be wrong?

**[pause, three seconds]**

*A thousand groups of eight as one wall. 663 are dark, and in the rest a golden speck lights up: "663 of 1,000 are silent". Then "1 in 100", and nearly the whole wall goes out: 923. "in the bin". Then "as the model improves": the groups fill with gold, until those that are all gold go dark, too.*

It's two times out of three. And for a puzzle that it solves once in a hundred, it's more than nine times out of ten. So on the very puzzles you'd most like it to learn, nearly everything the model writes goes in the bin. And as it improves, more and more groups are silent because everything's right.

*"March 2025", DAPO. Large cards, one group each, move along a belt. Silent ones drop through a trapdoor, the others land on the pile.*

In March 2025, a team from ByteDance and Tsinghua University published a practical answer, called DAPO. If a group comes back all wrong, or all right, you leave it out and ask another question, until your pile is full of groups that disagree.

*The hard puzzle with 8 tries, then with 64. Silent: 66% → 4%.*

That doesn't teach the hard puzzle anything, because it's skipped. For that, you'd have to give it more tries, and with sixty-four instead of eight, it's silent only four times in a hundred.

## 7 · Which one mattered?

*A staircase from 30% to 50% with its steps still hidden behind question marks, "DAPO, repair by repair". Two names: "same push for every line" and "skip the silent groups", "which did more?" Citation: Yu et al. 2025, Table 1.*

The same team also published what each of their repairs brought. With a much larger model, plain GRPO got thirty percent on a hard maths exam, and with all of the repairs, added one after another, it got to fifty. Two of those are the ones you've just seen. Which one do you think did more?

**[pause, three seconds]**

*The steps rise, and only the step we're talking about has its name, large. "same push for every line": +1, a sliver. "two other cures for length": +6 and +3. "skip the silent groups": +8, the tallest.*

In their list, the loophole was worth a single point. That's one table, on thirty problems, and two other cures for overlong answers were already in place, so I wouldn't call it harmless. But skipping the silent groups brought eight, more than anything else.

*The first lights up: +6, "leave out cut-off answers". A golden strip, "on the right track", is cut by a red line.*

The second largest step, with six, was to stop learning from answers that had been cut off for being too long, since some of those had been on the right track.

*The steps come apart and stack up again as two towers: "which answers may teach", 14 points, glowing, and "everything else", 6 points. "the perfect rule?" fades beside them.*

If I sort the steps into two kinds, fourteen of the twenty points came from choosing which answers are allowed to teach, and only six from everything else. It's tempting to hope that someone will find the perfect version of the rule. But here, it mattered more what the rule was given to learn from.

## 8 · What nobody asked for

*The red wall once more, and above it the rule: "grade", then "÷ length" clicks in. "to be fair". The wall keeps growing from here on.*

So who taught that model to be wrong at greater length? It was one small division, and presumably, somebody had put it there to be fair.

*The checker above, its lamp dark: "right or wrong", "about length: not a word". Below it, the wall runs out of the frame. "not everything comes from the reward".*

What I find worth remembering is our little world. The checker never mentioned length, and still, the model learned something about it. So not everything that a model picks up in this kind of training comes from the reward.

*"how much of it does?" The checker leaves, and a coin spins in its place. End card, with the coin: "Next: Does Reinforcement Learning Teach Anything New?"*

How much of it does, then? You could find out by taking the reward away, and tossing a coin instead.

---

## For the video description

- **Look back:** in 7.3, why do the grades of a group always add up to nought? And in 5.6, why did the plate balance on the fingertip?
- **Pause and check:** a question is solved half the time. How often is a group of eight silent? (Less than one time in a hundred: twice a half to the power of eight, 0.8 percent.) And how many tries does a one-in-twenty puzzle need for a 95 percent chance of at least one success? (59.)
- **Try it:** run [`experiments/rule.py`](experiments/rule.py), and change what each push is divided by. Or break your own GRPO in the same way, and plot the lengths of right and wrong answers separately. A single average hides the culprit.
- **Fine print on the real run:** Liu et al., Figure 5, one model with 1.5 billion numbers, average lengths on five maths tests. Their repaired version, Dr. GRPO, removes both divisions. The scores of Figure 5 end level; over three repeated runs (Figure 9), the authors see a small gain for their version. A separate test (Figure 8, one run each) shows that it's the one by the length that keeps the answers shorter. The right answers grew as well, from about 150 to about 440 tokens under both rules, so writing more did help there.
- **Fine print on the toy:** two weights, one for each stopping chance, starting at 1 in 10; half the answers right; groups of eight; step size 0.05; the median of 2,000 runs. It matters that the model has some hunch when it's lost. If the hunch is always right, the lost answers grow to 273 lines; right nine times in ten, to 208; eight, 147; seven, 91; six, 43. With no idea at all, the blame and the praise cancel almost completely, and the length stays near ten.
- **Fine print on the two voices:** at a stopping chance of 1 in 10, each "stop" in a wrong answer pushes the weight for stopping down by 0.9, and each "go on" pushes it up by 0.1. With two lines that makes −0.8, with ten lines 0, with fifty +4.0. Divided by the length: −0.4, 0 and +0.08.
- **Why it cancels:** at a stopping chance of one in ten, an answer has nine times "go on" for every "stop", on average, and each "stop" moves the weight nine times as far. Dividing by one common number keeps that balance. Dividing every answer by its own length breaks it, because the long answers, which say "stop sooner", get muffled the most.
- **Not everybody agrees on the length either.** If every line counts the same, long answers weigh more, and right and wrong ones differ in length. Zeng et al. 2026 find that one or the other can work better, depending on how much the lengths vary, and suggest a mixture.
- **Fine print on the spread:** strictly, dividing by it changes what is being maximised. With large groups it's no longer the average chance of being right, but the average of a bent version of it, 2·arcsin(√p). And although a lopsided group is stretched more, it still pushes less in total than an evenly split one, about two thirds as hard, instead of less than half. In Ge et al. (a preprint, under review), dividing was ahead by 2.1, 2.9 and 4.2 points on three sets of problems. They also divided all groups by one common spread, which only makes the steps longer, and that came out in between, so part of the gain was the tilt. With 7 billion numbers they made two runs: on harder problems the pattern looked like the small one, but that's a single try; on mostly solved ones, tried three times, the rules came out level. DAPO keeps the division.
- **Fine print on the staircase:** 30 plain GRPO, 36 leaving out answers that were cut off, 38 a wider bend for good answers (1.28 instead of 1.2, to keep more variety), 41 a gentle penalty just before the limit, 42 the same weight for every token, 50 skipping silent groups. A single table on thirty problems, AIME 2024, averaged over 32 tries.
- **Two flaws we left out.** *Losing variety:* the model settles on one way of answering early on, and then has nothing new to learn from (Cui et al. 2025, who found that in their runs the score could be predicted from how much variety was left). *One ratio for each token, one score for the whole answer:* in 5.8, a thousand tokens that each get one percent likelier made the page 21,000 times likelier. GSPO (Zheng et al. 2025) takes one ratio for the whole answer after all, but tames it by the thousandth root, which brings it back to 1.01. The authors report that it kept large models from collapsing in training.
- **Read a page:** page 6 of Liu et al., with Figure 4 and the two divisions.
- **Papers:** Shao et al. 2024, *DeepSeekMath*, [arXiv:2402.03300](https://arxiv.org/abs/2402.03300) · Liu et al. 2025, *Understanding R1-Zero-Like Training*, [arXiv:2503.20783](https://arxiv.org/abs/2503.20783) · Yu et al. 2025, *DAPO*, [arXiv:2503.14476](https://arxiv.org/abs/2503.14476) · Ge et al. 2026, *Why GRPO Needs Normalization*, [arXiv:2601.23135](https://arxiv.org/abs/2601.23135) · Zeng et al. 2026, *Balanced Aggregation*, [arXiv:2605.04077](https://arxiv.org/abs/2605.04077) · Zheng et al. 2025, *GSPO*, [arXiv:2507.18071](https://arxiv.org/abs/2507.18071) · Cui et al. 2025, *The Entropy Mechanism*, [arXiv:2505.22617](https://arxiv.org/abs/2505.22617)

## Notes for the recording

- Words to listen to: "GRPO", "DAPO" (as a word, "dappo"), "R1-Zero", "Zichen Liu", "ByteDance", "Tsinghua", "MIT".
