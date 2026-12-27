# 7.10 · A Teacher in the Passenger Seat: On-Policy Distillation

- **After the audit.** The words are the ones that were recorded, copied from `scenes/*.txt`. Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- No model was trained or run by us. The kart, the marked page about the ice cubes and all scores come from the sources named on screen. The chances in sections 3 and 4 and the tree in section 6 are ours, worked out by [`experiments/two_ways.py`](experiments/two_ways.py), and carry the tag "illustration". The colours of the marked page are read off the original by [`experiments/read_ice_cubes.py`](experiments/read_ice_cubes.py). Sources in [`FACTS.md`](FACTS.md).

**The thread.** A program that watches somebody drive twenty good laps still falls off the track, because the good laps never show it the edge. Let it drive itself, with the expert saying at every moment how to steer, and it stops falling. For a language model, the same seat is empty: your own page, and a mark for every word. The mark turns out to be the leash of 6.2, tied to somebody better. What it says is not whether you're right, but how the teacher would go on from where you are, and so the wrong answer itself isn't marked at all.

**Objects that run through the video**

- **The track in space**, one painted image: a ribbon of light over black, seen from behind the kart and from above. It opens the video and closes it. It comes back in sections 5, 7 and 8.
- **The grid**, two by two: whose page it is, against how much you hear about it. Each corner is a small moving scene. The corner "your own page, every word" stays dark until the last section.
- **The marked page, the shot to remember.** The real page about the ice cubes fills the frame, and red runs through it word by word, while the number 20 stays white.
- **The bars**: solid white for the student, dashed outlines for the teacher, as reference models are drawn in 6.2. **The gold bricks** of 1.1 and **the leash** of 6.2, a cord between the two.
- White: chances and scores. Gold: surprise. Red: where the teacher disagrees. No blue.

---

## 1 · Twenty laps

*A track floats in black space, seen from behind a small kart. The kart drifts, goes over the edge and falls. Tag: illustration.*

This is a race track in a video game, and since it floats in space, you fall if you go over the edge.

*Left, the coarse picture of 25 by 19 dots that the program sees. Right, a steering wheel. Citation: Ross, Gordon & Bagnell 2011.*

A group at Carnegie Mellon wanted a small program to steer the kart, so they let a person drive, and trained it to steer the way the person did, picture by picture.

*The track from above. One lap draws itself, then nineteen more, nearly on top of each other. Counters: laps watched, falls per lap.*

After watching one lap, it fell off about three times in every lap of its own, so they gave it more to watch, up to twenty laps.

*The second counter turns into a question mark.*

How often do you think it fell off then?

**[pause, 3 seconds]**

*4. Then the paper's upper line, read off Figure 2.*

It was about four times, so all that extra watching hadn't helped it in the least. How can twenty good laps be no better than one?

**[pause, 2.9 seconds]**

*Close up: a thin bundle of light, and on both sides road that no lap ever touched, hatched red.*

Look at where the person drives. All those laps are nearly the same, so they hardly ever show what to do when you're about to go over the edge.

*The kart slips out of the bundle, towards the edge.*

The program makes a small slip, as everybody does, and now it's somewhere it has never been shown.

*The kart drives alone, weaving, and at every place an arrow shows how the person would have steered.*

Then they changed one thing. From the second lap on, the program did the driving, and the person only said how they'd have steered at each moment.

*The chart again, with the second line going down to 0.*

After fifteen laps like that, it didn't fall off any more.

**[pause, 1.6 seconds]**

*The car of 7.9 at night. The passenger seat lights up, somebody sits down in it. Title.*

Last time, there was an empty seat next to a language model. So let's put somebody in it.

## 2 · Whose page is it?

*Four pages land on the table. With the first question their writers appear, with the second what the model hears about them: bricks for every line, or one coin.*

I'd like to sort what we've done so far by asking who wrote the page, and how much you hear about it.

*A grid of four empty corners. The camera moves into the first: a finished page, bricks under every word.*

In fine-tuning, somebody else wrote it, and you're graded on every word, which is like watching the good laps.

*A second row of words starts beside it, goes astray at the third, and bends out of the picture.*

Once the model writes for itself, one odd word is enough, and it's on a page that its teacher would never have written.

*Over to the opposite corner: one coin, and the same arrow under every word, also under the wrong one.*

In reinforcement learning, the page is your own, but all you hear is one score at the end, and every word gets the same push, the good ones and the wrong ones.

*Back to the whole grid. The corner "your own page, a mark for every word" pulses, dashed and dark. The fourth is hatched grey.*

And here's a corner that's still empty, where the page is your own, and you get a mark for every word. Who could give you that?

## 3 · The other words

*"The trees are close", over the darkened car.*

A better model could, because it has more to offer than its text. When a teacher writes, "The trees are close", all you see is the word "close".

*Behind the word, seven dashed bars. Tag: illustration.*

But a moment before, it had a chance ready for every word it knows, so perhaps a half for "close", some for "near", and next to nothing for "purple".

*Cards with a digit and its ten bars wander from a large network to a small one. Citation: Hinton, Vinyals & Dean 2015.*

In 2015, Geoffrey Hinton and two colleagues at Google had a large network teach a small one to read handwritten digits, by handing over all of its chances.

*All the threes fall out of the row. A large 3 in front of the small network.*

As a test, they took every single three out of the lessons. Could the small one ever recognise a three?

**[pause, 2.4 seconds]**

*A wall of 1,010 threes: 877 light up, then 996.*

It got most of them right, and once they'd corrected a single number in it, almost ninety-nine percent.

*A 2 and an 8 with their bars, a golden sliver over "3".*

It had never seen a three, but it had been told many times that this two looks a little like one, and so does that eight.

*Two lanes: above, whole rows of bars reach the small network; below, only single words, and the rest falls.*

They called this distillation. Today, people often use the word for training on another model's text. That's one form of it, but then all those other bars are lost.

*The seven bars again. A golden light jumps to "near", "still", "tall", "close".*

And we'll need them, because they include a chance for whatever word the student is about to write.

## 4 · Three bricks

*The car, the page on the windscreen, the teacher beside the student. Tag: illustration.*

So now the student writes, with the teacher beside it. Let's take our long answer about the moon, with chances that I've made up.

*Solid bar 1 in 4, dashed bar 1 in 2, one golden brick: +1.*

The student writes that the trees are "close", a word it had given one chance in four. The teacher would have said it half the time, so the word gets a push up.

*Solid bar 1 in 2, dashed bar 1 in 16, three hollow red bricks: −3.*

Then it writes that the moon "never" moves. The student gave that a half, and the teacher only one in sixteen, which is eight times as rare. That makes three more bricks of surprise for the teacher, so the word is pushed down by three.

*1 in 4 against 1 in 16: −2, on a harmless word.*

And "What a wonderful question" isn't wrong at all, but this teacher would hardly have started like that, so "wonderful" goes down, too.

*Somebody writes, large and alone. Then a second one has to guess: one brick against four; a frame round the three extra ones.*

One model writes, another has to guess it, and we count the extra bricks. Haven't we done that before?

**[pause, 2.7 seconds]**

*The leash of 6.2, from the post "the start" to the student, who runs towards a judge's coin.*

That's the leash, which tied a model to the one it had started from, so that it couldn't run too far after a judge.

*The knot flies over to somebody larger and pulls.*

If you tie the other end to somebody better, the same leash doesn't hold you back any more, it pulls you along.

*A coin over "close", a hollow red one over "never". Then the name.*

You could also see each mark as a reward, and then it's the reinforcement learning we know, only with a reward for every word. It's called on-policy distillation, where "on-policy" means that the student learns from what it wrote itself.

## 5 · The ice cubes

*The page from close up, then as a whole. Citation: Thinking Machines Lab 2025.*

Here's a real page that was marked like this, published by a company called Thinking Machines.

*A frying pan from above, with an egg. Four cubes, five more, eleven more.*

Somebody puts four ice cubes in a frying pan, a minute later five more, and then another load, which you can work out to be eleven. So how many whole ice cubes are in the pan at the end?

**[pause, 2 seconds]**

*"4 + 5 + 11 = 20". The cubes melt. "0".*

A small model adds them up, four plus five plus eleven, and says twenty. I hope you said none, because they've melted, and that's what the teacher says, too.

*The page, white, with "(beginning not shown)". What red means. The four 20s get a thin frame.*

Now the teacher marks this page, and the more it doubted a word, compared with the student, the stronger its red. How red will the twenty be?

**[pause, 3.2 seconds]**

*The key shot. Red runs through the page word by word, and the 20s stay white.*

The twenty turns up four times on this page, and every time it's completely white.

*Close up on "all ice cubes placed", then on "not melted".*

The red is in the words that lead there, where the student decides to count "all ice cubes placed", and where it assumes that they're "not melted".

*"4 + 5 + 11 = 20", white. Then the kart near the edge, and the teacher's arrow.*

With that on the page, twenty is what comes next, even for the teacher. So the mark doesn't tell you whether you've ended up in the right place, but whether the teacher would have steered like that from where you were.

*"the" and "Final Answer". Then the whole page in one pale red: one score, 0.*

Not all of this red is a mistake. Some of it is on harmless words, and only means, "I'd have put that differently". But a single score would have blamed the sum, which is right, as much as the idea that ice doesn't melt.

## 6 · A tree in the road

*A road from above, a tree in the middle, golden light trails on both sides. Tag: illustration.*

It also matters which way round you learn. Say there's a tree in the middle of the road, and the teacher goes round it on the left half the time, and on the right the other half.

*One white line swings from side to side.*

Our student is simpler, and can only learn one line, with some wobble. Which one should it learn?

**[pause, 2.2 seconds]**

*Left half, "studies the teacher's trips", forward KL: white trails far to both sides, and many red ones into the tree. 36%.*

If it studies the teacher's trips, it has to be ready for both, and the best it can do is a wide spread with its middle right on the tree.

*Right half, "marked on its own trips", reverse KL: one narrow bundle on the left. 5%.*

If the teacher marks the student's own trips instead, it settles on one side, and drives that well.

*The other side of that road goes dark. Beside it, the price of the leash: a tall pile for something strange, a sliver for silence.*

But it has lost the other way. You know this from the leash, where saying something strange was expensive, but falling silent cost next to nothing.

*"no marks here" over the dark side. On the left, one white car after another drives on.*

Here, the student has fallen silent about the right-hand side, and nobody tells it, because you don't get marks for what you never do.

*The wide road again, with white trails on both sides.*

A big language model isn't that simple. It can keep both ways open, so there, the effect is much milder.

## 7 · Ten teachers

*The car, then one column that grows to 55 and splits in two. Citation: Qwen3 report 2025, Table 21.*

Does all this pay off? In 2025, the team behind Qwen took a small model that had already studied a teacher's pages, and trained it further in two ways.

*They rise to 68 and 74 on the words. Beside them the computing: 17,920 and 1,800 GPU-hours.*

Reinforcement learning took it from fifty-five to sixty-eight percent on a maths contest. With a teacher beside it, it got to seventy-four, in a tenth of the computing time.

*An open column that fades away upwards on top of the 1,800, because nobody knows its height: the teacher's own training.*

That isn't quite a fair race, because somebody had to train the teacher first. But it suggests a plan.

*Twelve towers in an arc, each collecting its own points, then all shining on one student. Citation: DeepSeek-V4 2026, Kimi K3, Nemotron 3 Ultra.*

In 2026, DeepSeek trained more than ten experts, each practising its own subject with reinforcement learning, and then all of them taught one student.

*Four cards: who writes, and which way round. Citation: Piskorz et al. 2026, Figure 1.*

So does the student really have to write the page itself? A group in Cambridge tried every combination with small models.

*Reverse KL: 72 and 49.*

With a mark like ours, it did matter, because their student got seventy-two percent right after its own pages, and forty-nine at best after the teacher's.

*Beside it, forward KL: 72 and 73.*

But when they measured the other way round, so that the student had to be ready for everything the teacher might say, the teacher's pages did just as well.

*Two columns nearly level, and the computing, 15 to 1. Tag: columns: illustration. Citation: Xie et al. 2026.*

And researchers at Apple and Duke merged several experts with nothing but the teachers' best pages, and got just as far, for about a fifteenth of the computing.

*Countdown, with a fourth number dropping in. The columns part: 10 to 15 points. Tag: columns: illustration.*

Where the student's own page did help, whichever way they measured, was on puzzles harder than the ones it had practised, like our Countdown with four numbers instead of three.

*A short stretch of track, and a long one on which the kart weaves off into the dark.*

But most of the pages in Cambridge were short, so there wasn't much road to fall off. With longer ones it may matter more, though nobody has settled that yet.

## 8 · The last corner

*The grid again. The dark corner lights up and becomes the car, with marks under the words on the windscreen.*

So this is what our dark corner looks like. You do the writing, and somebody better tells you, at every word, how likely they'd have been to write it, too.

*The machines of Parts 6 and 7 pass by as road signs: leash, curve, checklist, teacher.*

We've collected a lot of clever ideas in these last two parts, with leashes, curves, checklists, and now teachers.

*The teacher's road ends in space. Karts try to go on, and fall, until one reaches a coin.*

But a teacher can't take you down a road that it has never found itself. Somebody has to go first, and DeepSeek's experts did that by trying again and again, with a score at the end.

*A lit page from 2019. Then a pair of scales, clever ideas on one side and a heap of tries on the other, and it hasn't settled. End card: "Next: The Bitter Lesson".*

In 2019, one of the founders of reinforcement learning wrote a short essay about what wins in the long run, the clever ideas or all that trying. It isn't good news for clever ideas, so was he right?

---

## For the video description

- **Look back:** in 6.2, what did the leash cost if the new model fell silent about something the old one used to say? (Very little. It's the lost way round the tree.) And in 7.9, why did the wrong sentence about the moon get the same push as the good one about the trees?
- **Pause and check:** the student gives a word one chance in two, and the teacher one in eight. What's the mark? (Two bricks down.) And if both give it the same chance? (None, even if the word is wrong.)
- **Try it:** take a small open model as the student and a larger one from the same family as the teacher. Let the student answer ten questions, and colour every word by the difference of the two log-chances. Then distil it in both ways, and compare the mistakes in long answers.
- **The formula:** the mark of a word is log₂(teacher's chance ÷ student's chance). Averaged over what the student would say, and with the sign turned round, that's the KL divergence from student to teacher, "reverse KL". Learning from the teacher's words gives the "forward" one. On the student's own words, the average mark is never above zero.
- **Fine print on the kart:** the game is Super Tux Kart, and the program was a linear one that saw 25 by 19 dots. With one lap to watch it fell 3.0 times per lap, with twenty 3.9, read off Figure 2. The authors write that performance "does not improve". The program was trained again after each lap, on all laps so far, and after five of them it already fell off only about once in three laps. The method is called DAgger. That the person stays away from the edge is our picture of the authors' remark that the laps "are all very similar and do not help the learner to learn how to recover from mistakes it makes".
- **Fine print on the threes:** without the correction, the small network missed 133 of the 1,010 threes in the test, and with it 14, so 98.6 percent were right. The number they corrected is the bias of the output for "3", and it was chosen on the test set. The paper's own example of a near miss is a BMW, which is unlikely to be taken for a garbage truck, but far less likely to be taken for a carrot.
- **Fine print on the ice cubes:** the student is Qwen3-4B-Instruct-2507, the teacher Qwen3-235B-A22B-Instruct-2507, and the question comes from SimpleBench. The start of the student's answer isn't shown in the original. The eleven comes from the question, which says that five cubes a minute went in on average.
- **Fine print on the tree:** the teacher is two humps at −1 and +1, 0.3 wide, the student a single hump, and the tree reaches from −0.5 to +0.5. The best cover is centred on the tree, 1.05 wide, and hits it 36 percent of the time. The best on its own trips lies on one side, 0.3 wide, and hits it 5 percent of the time, like the teacher. A large model can say two things at one word, so in language the effect is weaker, and shows up as less variety.
- **Two choices, not one:** who writes the page and which way round you measure can be chosen separately if the teacher hands over all its bars, and not just the one for the word that was written. DeepSeek-V4 does that and says it's steadier. Agarwal et al. used the student's pages with the "teacher's" direction in two of three tasks. In Cambridge, it was the combination that mattered: with a mark like the one in this video, the teacher's pages did much worse, and with the other direction they did as well as the student's own.
- **Fine print on Qwen:** AIME 2024, 30 problems; 55.0, 67.6 and 74.4 percent; 17,920 and 1,800 GPU-hours. Said by the makers. The teacher's own training isn't counted.
- **Fine print on the doubts:** Cambridge, reverse KL: 72 percent on the student's own pages and 49 on the teacher's, each with the better of two learning rates; with the worse one it's 35 and 35. Forward KL: 72 and 73, and 72 and 71. The harder-puzzle lead didn't reliably survive further reinforcement learning (p. 8). Both studies are preprints with small models, up to 1.5 and 8 billion numbers. Cambridge: averages over medicine, science and Countdown, best setting for each; on the harder Countdown, the student's own pages gave 10 to 15 points more. In a single run with longer answers, the student's own pages came out first. Apple and Duke: 14.8 and 23.1 times as many GPU-hours in training, without the cost of writing the teachers' pages. With teachers much larger than the student, copying recovered more of their skill, but the student forgot more of the rest.
- **The other dark corner:** somebody else's page and one mark for all of it. Learning from people's choices between two finished answers, as in 6.5, comes close to it.
- **Read a page:** the section "Illustration" in the post by Thinking Machines, with the page of ice cubes in full.
- **Papers:** Ross, Gordon & Bagnell 2011, *A Reduction of Imitation Learning and Structured Prediction to No-Regret Online Learning*, [arXiv:1011.0686](https://arxiv.org/abs/1011.0686) · Hinton, Vinyals & Dean 2015, *Distilling the Knowledge in a Neural Network*, [arXiv:1503.02531](https://arxiv.org/abs/1503.02531) · Agarwal et al. 2024, *On-Policy Distillation of Language Models*, [arXiv:2306.13649](https://arxiv.org/abs/2306.13649) · Lu and Thinking Machines Lab 2025, [*On-Policy Distillation*](https://thinkingmachines.ai/blog/on-policy-distillation/) · Qwen Team 2025, *Qwen3 Technical Report*, [arXiv:2505.09388](https://arxiv.org/abs/2505.09388) · DeepSeek-AI 2026, *DeepSeek-V4*, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348) · Kimi Team 2026, *Kimi K3*, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653) · NVIDIA 2026, *Nemotron 3 Ultra*, [arXiv:2606.15007](https://arxiv.org/abs/2606.15007) · Piskorz et al. 2026, *On-Policy or Off-Policy Learning?*, [arXiv:2609.35259](https://arxiv.org/abs/2609.35259) · Xie et al. 2026, *Rethinking Self-Distillation for Multi-Teacher Capability Merging*, [arXiv:2610.04272](https://arxiv.org/abs/2610.04272)

## Notes for the recording

- Words to listen to: "kart", "Carnegie Mellon", "Hinton", "the stronger its red" (5), "the more it doubted" (5), "where saying something strange" (6), "Qwen", "DeepSeek", "Duke", "distillation".
