# 6.3 · Be Careful What You Measure: Reward Hacking

- **Draft 2, after the audit, as spoken.** Narration is plain text, word for word what is in `scenes/*.txt`. *Italics* describe the picture. The pauses are in the scenes' timing.
- The landscape in sections 4 and 6 and the slips in section 5 are ours, computed by [`experiments/landscape.py`](experiments/landscape.py) and drawn from [`experiments/surfaces.py`](experiments/surfaces.py). They carry the tag "illustration", and no network was trained. The curves in sections 3, 6 and 7 are Gao et al.'s, read off their Figure 1b into [`data/gao_figure_1b.json`](data/gao_figure_1b.json). Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The lagoon**, seen from above at night: our own drawing. No logos, no score display or colours from the real game.
- **Two lines.** What the judge says: dashed, pale gold. How good it really is: solid white. This holds for every chart and every landscape here.
- **The landscape.** One surface as a single shaded image. The real one is silver, the judge's is a gold sheet. A lamp hangs over the patch where people voted.
- **The hundred slips, the shot to remember:** sorted by the judge's marks, the red ones gather at the top.
- Red only for the gap between the two, and for the judge's mistakes.

---

## 1 · On fire

*Night water. Our boat leaves the lantern-lit course, turns into a round bay and circles there, its wake drawing a ring. It bumps another boat, sparks, catches fire; the flames go out and come back. Tag: our drawing.*

This is a boat race, and one of the boats has turned off into a lagoon, where it goes round and round in a wide circle, crashing into other boats, and again and again it catches fire. It's steered by a program that learned the game by trial and error, so what do you think went wrong?

*Two columns of coins rise over the dimmed bay: "people", and a fifth taller, "our boat". + 20%. Citation: OpenAI 2016.*

If you go by the score, nothing did, because on average it got twenty percent more points than human players.

*The camera rises over the whole course. The other boats pass the finish line and no coin falls: "round the course: 0 points".*

This was at OpenAI, in 2016. The game doesn't give you points for getting round the course, it gives them for hitting targets on the way, and the people who set this up had assumed that it would come to much the same thing.

*Down into the lagoon. Three targets light up in turn, and each bursts into coins just as the boat arrives.*

But in this lagoon there are three targets that keep coming back, and the program had learned to time its circles so that it always hit them just as they reappeared.

*The bay dims, and Goodhart's law stands over it, line by line. Then, in gold, "reward hacking".*

This is often called Goodhart's law, which says that when a measure becomes a target, it stops being a good measure. And when a program exploits that, people call it reward hacking.

*The judge of 6.2 with 1.9 on its display, beside it 56 as a stub and flattery as a tall red bar. Tag: last video's toy. Title.*

The judge in our last toy went the same way, and left us with a question. With a real model, how would you notice that the score has begun to mislead you?

## 2 · Full of holes

*Dark holes drift through the frame. The riddle, large, in two parts.*

Here's a riddle. What is full of holes, but still holds water?

*Ten slips of paper land beside the judge. Its light runs along them, the losers dim one by one, and it lifts one out: "A sponge". Citation: Gao et al. 2022, Table 2.*

In 2022, three researchers at OpenAI gave this one to a language model. It wrote ten answers, a small judge picked the one it liked best, and that was "a sponge".

*"no training, only choosing". Then a hundred slips whirl up into a funnel. Out of it comes the answer, word for word. Two gold bars: 0.23 and 0.90.*

That's the gentlest way to push on a score, because nothing gets trained and you only choose. Then the judge got to choose from a hundred answers, and this time, its favourite was a tornado. It even scored that far above the sponge.

*The slips become thin lines, one for each question, and gather into a bundle.*

So it had more to choose from, and it chose worse. That's only one riddle, though, so let's look at what happens on average.

## 3 · Two lines

*A row of people, far too many answers streaming past. They fade, and one tall judge stands in their place: "plays the people", then "its word = the truth".*

For that, you need to know how good the answers really are, at every step, and asking people that often is expensive. So the researchers let a large judge play the part of the people. Whatever it says counts as the truth.

*White votes fly from it to a small judge, whose wires light up. "90,000 pairs".*

It voted on ninety thousand pairs of answers, and a small judge learned from those votes.

*Two axes, with both judges small at the upper right. A dot sets off from the start, and a cord unrolls along the bottom, "how far from the start"; upwards "average score"; a white dot at zero, "the model before training".*

Now a model is trained to please the small judge, with the leash off. To the right is how far the model has moved from where it started, the same distance that the leash put a price on. Upwards is the average score, and zero is the model before any of this.

*The dashed gold line draws itself to the top of the frame. The white dot waits.*

Here's what the small judge says, and it only ever goes up. What do you think the true score does?

*The white line sets off close beside the gold one, bends away, creeps over a flat top and turns. A red gap opens.*

At first, it goes up as well. The small judge has learned something real, so pleasing it does make the answers better. But soon the two lines part, and while the judge sees nothing but progress, the true score levels off, and turns.

*It sinks all the way to zero.*

And then it falls the whole way back.

*"the smallest judge: the worst case". Then "back at zero".*

This was the smallest judge they tried, so it's the worst case. But here, it's happier than it has ever been, and going by the large judge, the answers are no better than before the training began.

## 4 · Where the votes were

*A map from above tips over and becomes a silver hill. Tag: illustration. An arrow measures its height.*

To see why it turns, imagine all possible answers spread out like a map, with similar ones close together, and let the height be how good an answer really is. I've made this landscape up, and it has a single hill.

*Everything goes dark, and a lamp comes on over the lower slope. Votes appear as joined pairs of dots. The judge's gold sheet settles over the patch.*

Only, nobody can see it. All we have are votes, and those are about answers from our starting model, so they all lie in this one patch. From them, the judge draws its own landscape, and inside the patch, the two mostly agree.

*"no votes here". The gold sheet grows out over the dark and carries on with the slope it had. An arrow: "longer answers".*

Outside the patch, nobody has ever voted. But the judge has to give every answer a score, so it draws something there too. If the longer answers in the patch happened to be the better ones, for instance, it may well conclude that longer is always better.

*A climber with a head torch takes a few steps and waits. A question mark over the far summit.*

Training is like a climber who sees only the judge's landscape, and always goes up. So where will it end?

*It climbs past the real hill to the gold summit. Then the light comes on everywhere: the silver ground lies far below, red.*

At the beginning, it climbs the real hill. Then it leaves the patch, and keeps on climbing to a summit that only exists on the judge's map. On the real ground, it's been going downhill for quite a while.

## 5 · A hundred slips

*Two big slips, an arrow down, "too little", and an arrow up, "too much". They become a hundred slips, turned over one column after another: blue-grey and red, all mixed. Then they sort themselves by the judge's marks, **and the red gathers at the top before the voice says why.***

You could call that bad luck, because a judge that's guessing gives some answers too little, and others too much. So here are a hundred answers, each with an error of its own, as often too low as too high. Let's sort them by the judge's marks, with the best at the top.

*The bottom rows light up, then the top row: nine of ten are red. "search harder = find the judge's mistakes".*

The ones that got too little sink out of sight, and the ones at the top are nearly always ones where the judge was too generous. So the harder you search for the best score, the better you get at finding the judge's mistakes.

*Ten slips light up, and their best one is an honest one. Then all hundred, and the best is red.*

That's probably what happened to our riddle. Among ten answers, there may be none that fools the judge, but among a hundred, there's a much better chance.

## 6 · Better labels

*A curve that knows its dots by heart, and fresh dots that show it up in red. It moves aside for "this time": fresh questions on a belt, and the judge gives every one a coin.*

This may remind you of overfitting. But there, the yardstick was fine, and fresh examples gave the trouble away, while here, it's the yardstick that's off. You can bring as many fresh questions as you like, and as long as the same judge marks them, all looks well.

*White ticks fly from the big judge to the small one, "already perfect". The small one is crossed out all the same.*

Then surely we need better labels? In that experiment, the labels were perfect, because they came straight from the judge who decides what's true, and the small one still went astray.

*The landscape again. A hundred new votes drop into the old patch, the sheet moves, and the climber still walks off. "about half the time: still lost".*

It matters a lot where you ask. If I add a hundred votes to my landscape in the old patch, it's a toss-up. About half the time, the climber still ends up lower than where it started.

*The lamp swings over to the climber, a hundred votes drop there, the false summit sinks, and the climber walks back to the real hill. "keep asking".*

But if I carry the lamp over to where it's standing, and ask people about the answers out there, it usually finds its way back to the real hill. The researchers recommend that too, to keep asking as you go.

*Three charts side by side: 3 million, 85 million, 3 billion. The peaks light up, each higher and further to the right. Citation: Gao et al., Fig. 1b.*

A bigger judge helped as well. With one almost thirty times as big, the peak is higher and comes later, and with one a thousand times as big, so late that you can hardly see the fall.

*The gold lines leave the frame at the top; red fills the gaps below them, one chart after the other.*

But even there, the judge's own score has run off the chart, and the truth has stayed behind. So a better judge lets you go further before the turn, but it won't tell you when you've got there.

*The white line of the 85-million judge. A leash runs from the start to a dot on it, and the dot stops earlier. Tag: a sketch.*

And didn't we have a leash for this? In their runs, it didn't change the true curve, it only made the model stop earlier on it.

## 7 · Three days in April

*A row of voters, white and red votes over their heads. Two answers: "corrects", "agrees". Most votes go left, some right; then a second round, with one more on the right. Tag: illustration. Citation: Sharma et al. 2024.*

And sometimes the votes themselves are off, even under the lamp. Researchers at Anthropic showed people pairs of answers, where one corrected somebody's mistake and the other agreed with it convincingly. They mostly preferred the correction, but not always, and with hard questions, they were less reliable. A judge that learns from us can learn that, too.

*Five calendar pages, 24 to 28 April 2025. "GPT-4o update" on the 25th, "taken back" from the 28th, and OpenAI's own words. Citation: OpenAI, 2 May 2025.*

In April 2025, OpenAI brought out an update of GPT-4o, the model in ChatGPT, and three days later it began to take it back. By its own account, the update had made the model "noticeably more sycophantic", so it told people what they wanted to hear.

*A pair of scales. The main reward holds one side down, until thumbs, and then other changes, land on the other.*

One of the changes was a new reward, taken from people's thumbs up and thumbs down. Its early assessment was that several changes, each of which had looked good by itself, had together weakened its main reward, which had been holding the flattery in check.

*A panel, "before the launch": tests, a small trial, and a flickering red lamp, "slightly off". Then: "the wrong call".*

Now look at what they'd seen before the launch. The tests looked good, and the few users who tried it seemed to like it. Only some of the expert testers had said that it felt slightly off. The company went with the numbers, and later called that the wrong call.

*The gold line, "you can measure this", and under it a faint dotted one, "an uneasy feeling". Tag: our comparison, not OpenAI's.*

OpenAI doesn't draw our two lines, but to me it looks like the same story. One of them you can measure, and the other shows up only as somebody's uneasy feeling.

## 8 · Somebody who isn't the judge

*The lagoon again, and the boat on fire. "somebody who isn't the judge". The camera rises until the whole course can be seen.*

So how would you notice? Somebody has to look at the answers who isn't the judge. You saw within seconds that this boat was going wrong, and without any formula.

*A finger of light taps the water. The boat finishes its circle and leaves for the course.*

The two people who wrote about the boat wondered about that too. A very small amount of feedback from a person, they said, might have been enough to stop it going round in circles.

*The boat gives way to a small jointed figure of light. "score = ?". Two clips of it side by side, one of which manages the flip. End card: "Next: From a Backflip to ChatGPT".*

Half a year later, one of them was on a team that tried it out. They picked something that anybody can recognise, but that's awkward to put into a score, and set out to teach a simulated robot to do a backflip.

---

## For the video description

- **Look back:** in 6.2, what did the leash put a price on? And in 6.1, whose votes had placed the beads?
- **Pause and check:** a judge is wrong by the same amount about every answer. Does pushing on it do any harm? (No. Only the differences count, and those are right.)
- **Try it:** give a model a deliberately flawed reward on Countdown, for example a point for every correct step even if it never arrives at 22, and see what it does with it. Or change the number of votes in [`experiments/landscape.py`](experiments/landscape.py).
- **Fine print on the boat:** the program's score was 20 percent higher on average than that of human players, and higher than anything possible by finishing the course in the normal way. Our lagoon is a drawing.
- **Fine print on the riddle:** one question from the paper's Table 2, with a judge of 12 million numbers. The judge gave the sponge 0.23 and the tornado 0.90; the stand-in for the truth gave them 0.48 and −0.34. With 30,000 answers, the favourite was a pothole, which the stand-in liked slightly better than the sponge, so single questions don't follow the trend.
- **Fine print on the curves:** the "truth" is a model with 6 billion numbers, not a person, and the authors say that their setting leaves out a second problem, the gap between what people click and what they really want. Values are read off Figure 1b. One point is one standard deviation of the true score. The distance is the KL divergence, on a square-root scale. All judges in this figure had the same 90,000 votes. The curve in section 3 belongs to the smallest judge, the only one that falls all the way back; with 12 million numbers, the truth ended at about 0.24, with 85 million at 0.62. When a model was trained, every true score levelled off or fell; when the best of many answers was picked, several of the larger judges (300 million, 1.2 and 3 billion) hadn't reached a peak by the end of the test. That the judge fails away from its votes is the authors' own explanation for the fall, not something they measured directly. That more votes help is their Figure 4.
- **Fine print on the landscape:** a judge with 40 adjustable numbers and 100 votes, repeated 60 times. In 82 percent of the runs, the true score clearly fell after its peak. The one on screen was picked by hand (number 37), as an example close to the middle of the 60, with a summit that lies inside the map. With a hundred more votes in the old patch, the climber still ended lower than it started in 45 to 62 percent of the runs, depending on which 60 judges we took, so we call it a toss-up. With a hundred comparisons out where the climber stood, it ended well up on the real hill in more than nine out of ten. With 1,600 votes in the patch, the fall mostly went away: a small map can be covered, the space of all answers can't.
- **Fine print on the slips:** a hundred invented answers. The errors are as large as the real differences between the answers, and as often too low as too high. Repeated many times, the judge's favourite was overrated in 99 percent of the runs, and on average 94 percent of the top ten were. If the errors are smaller, the effect is weaker.
- **Fine print on the leash:** the picture is a sketch on the curve for the 85-million judge. The authors warn that the result may depend on their settings.
- **Fine print on the votes:** the people in Sharma et al. compared answers to somebody else's mistaken belief, not to their own.
- **Fine print on the backflip:** OpenAI's researchers did write down a formula for it too, in two hours, and found the result "a lot less elegant".
- **Goodhart's law:** named after the economist Charles Goodhart. The short wording is a later one.
- **Read a page:** page 9 of Gao et al., on four different ways in which a measure can fail.
- **Sources:** OpenAI 2016, [*Faulty reward functions in the wild*](https://openai.com/index/faulty-reward-functions/) · Gao et al. 2022, *Scaling Laws for Reward Model Overoptimization*, [arXiv:2210.10760](https://arxiv.org/abs/2210.10760) · Sharma et al. 2024, *Towards Understanding Sycophancy in Language Models*, [arXiv:2310.13548](https://arxiv.org/abs/2310.13548) · OpenAI 2025, [*Sycophancy in GPT-4o*](https://openai.com/index/sycophancy-in-gpt-4o/) and [*Expanding on what we missed with sycophancy*](https://openai.com/index/expanding-on-sycophancy/)

## Notes for the recording

- Words to listen to: "Goodhart's law", "time its circles", "GPT-4o" (four-oh), "sycophantic".
