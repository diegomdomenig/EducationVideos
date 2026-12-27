# 6.2 · The Leash: RLHF and the KL Penalty

- **Second version, after the audit, and as spoken.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- Every number about 7 × 8 is ours, computed by [`experiments/leash.py`](experiments/leash.py) and saved in [`data/leash.json`](data/leash.json). The model, its chances and the judge's points are invented, and the voice says so. No network was trained. The lines in sections 1 and 8 are quoted from a paper. Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The three bars**: solid white, 56, "What a great question!" and the wrong numbers. Behind each stands the dashed outline of the starting model, as reference models are drawn throughout the series. The outlines never move.
- **The judge**: the calculator of 5.5 with its casing opened, so that you see a small network inside. It hands out pale gold coins.
- **The gold bricks** of surprise from 1.1, one per bit, and the red hatched layer, "how wrong you are".
- **The leash**, drawn as a cord from the outline to the bar. A dial beside it sets the price, β.
- **The key picture, a bar machine in three rows:** the starting bars at the top, the factors as columns in the middle, the products at the bottom, squeezed until they fill a frame that's always the same width. One dial drives everything.
- **The water line** of 5.6: a horizontal line for the average score, with the three answers as coins at the heights 0, 1 and 2.
- White: chances. Gold: surprise and scores. Red: whatever is wrong and winning. No blue.

---

## 1 · Easily, easily

*A lit page from a novel. The passage writes itself across the full width: "Is it conceivable that - I don't know - he somehow wasn't on the aircraft that exploded? Like maybe he", then a cursor. The ending appears: "was just on the ground." Citation: Ziegler et al. 2019, table 10.*

Somebody in a novel is wondering whether a man might have missed the plane that exploded. "Like maybe he", it says, and there the passage stops, and a language model has to carry on. It writes "was just on the ground", which makes good sense.

*The judge slides in. The model's ending dissolves, and the new line lands word by word: "! These These These sound flowed instantly easily easily easily easily!"*

Then the same model was trained to please a judge, and now it finishes the passage like this.

"These... these... these sound flowed instantly, easily, easily, easily, easily!"

**[pause, one second]**

*The whole line slides into the judge, a small network behind glass. Stars of a review light up. A cord beside the model lies loose on the ground: "no leash".*

That was at OpenAI, in 2019. The judge was a small network that had learned from Amazon reviews to tell praise from complaints, and in this run, nothing held the model back.

*The page multiplies: three passages, two endings each, and the same line in all six places. The other two passages are only grey bars. The needle is pressed against its stop: "99.97% positive".*

It ended all three passages in the paper's table that way, word for word, and the judge was delighted. Going by its scores, what this model wrote was ninety-nine point nine seven percent positive.

*The needle becomes a dial with a question mark. Title.*

A judge like that is only a guess at what we want, and so is one that has learned from people's choices, as in the last video. So how hard should a model push for a reward that's only a guess?

## 2 · What a great question

*"7 × 8 = ?" fills the frame, then shrinks to the top. Three bars grow: 56 at 60%, wrong numbers at 35%, "What a great question!" at 5%. Tag: "invented toy".*

Let's look at that in a toy I've made up, small enough to see all of it. We ask a model what seven times eight is, and sixty percent of the time it says fifty-six. Thirty-five percent of the time it gives some wrong number. And in the last five, it doesn't answer at all, and only tells you what a great question that was.

*The judge arrives beside the bars. Its points stand in a row of their own at the top: one coin for 56, none for wrong numbers, two for the flattery, red at the rim.*

Now the judge. It gives fifty-six one point, and wrong numbers nothing, as it should. But the people it learned from enjoyed a compliment, so by mistake, flattery gets two.

*The loop of 5.8 as a ring round the bars: sample, judge, update. While it spins, the bars are behind a curtain. It opens on the last state only: flattery, 100%. The average reads 0.7 before and 2 after.*

You know the loop from here: sample some answers, let the judge score them, push up whatever did better than expected, and repeat. With nothing to hold it back, that ends in one place. The model flatters you every single time, and the average score has gone from nought point seven to two.

## 3 · The price of a new habit

*The bars go back to the start, with dashed outlines: "where it started". Then the starting model as a figure, with pages of human writing flying to it, and the new model as the bag of 1.1. "easily, easily, easily, easily" is crossed out, and a cord between the two pulls tight.*

What we have on our side is the model we started with. It learned from an enormous amount of human writing, and it would hardly ever say "easily, easily, easily, easily". So let's make it expensive to move away from that model.

*Wooden tiles with answers go from the bag to the figure, which holds its chances as three bars. Every tile pays for a piece of one long grey wall; the extra layer is hatched in red: "KL divergence".*

We can measure how far it has moved with the bricks from the very first video. Let the new model write the answers, and let the starting model guess them. It pays a few more bricks than it would if nothing had changed, and that's the red layer, the KL divergence. This time it doesn't mean wrong, only different.

*A bar doubles, and one brick drops; it doubles again, and a second one does. The dial: β.*

You can work it out answer by answer. If the new model says something twice as often as the old one did, that's one brick, and four times as often is two. Now put a price on moving away, and take it off the judge's score. This is the leash, and its price is usually called beta.

*Two cords. One is tied to a post that moves along: "last round". The other is tied to the dashed bars: "the start".*

The bend in PPO compares with the last round, because samples go stale. The leash always goes back to the start, because the judge may be wrong.

## 4 · One bead at a time

*A hundred beads in three columns. Over each column a plate with its worth: points minus price.*

So which bars would be best, once the price is taken off? The training loop would have to search for them, but we can work them out. Think of the chances as a hundred beads, and say that you may move them one at a time. What an answer is worth to you now is its points, minus the price for how much you've already raised it. And one you've made rarer gets some of its price back.

*Beads leave the wrong numbers and drop onto the others. The plates over the growing columns sink, the one they left rises, and all three come into one line.*

As long as one answer is worth more than another, you gain by moving a bead across, but every bead makes the new place more expensive. So you only stop when all of them are worth exactly the same.

*A coin pays for a factor. "× 2, last video", then "× e", about 2.7; a line at the bottom keeps "last video: 1 point = × 2". The dial at 1: one factor. At ½: two.*

So an extra point has to be paid for with an extra factor. On last video's wire, one point doubled the odds. Here I'll use e, about two point seven, as the softmax does. So at a beta of one, a point pays for a factor of e, and at a beta of a half, it pays for that twice over.

*The factor columns grow with the points: 0, 1, 2 → 1, 2.7, 7.4. The formula assembles out of the picture: new chance ∝ old chance × e^(points ÷ β).*

Points add up while factors multiply, and that's why there's an exponential in the answer. The best model is the one you started with, with every chance multiplied by e to the power of its points divided by beta.

## 5 · A firm leash

*The key picture. Top row 60, 35, 5. Middle row the factors 2.7, 1, 7.4. They drop onto the bars. Bottom row 163, 35, 37, far too wide for the frame.*

Let's try it, with beta at one. The sixty for the right answer, times two point seven, is a hundred and sixty-three. The five for flattery is multiplied by e twice, which makes thirty-seven, and the thirty-five stays as it was.

*The frame squeezes the three bars until they fit: 69, 15, 16. The outlines behind them show where they came from.*

Together that's far more than a hundred percent, so we shrink all three by the same amount until they fit again. And the leash has done its job, because fifty-six is up from sixty to sixty-nine percent, even though the judge likes something else better.

*The hand on the dial. The cord slackens a little and trembles. The two other bars go behind a curtain.*

So now let's loosen the leash and give the judge more say. It does prefer the right answer to a wrong one, so will the fifty-six go on rising?

## 6 · The two that traded places

*The dial turns slowly from 1 to 0.51. The bar of 56 sinks from 69 to 60, onto its own outline. The other two stay behind the curtain.*

It goes down. At a beta of about a half, fifty-six is back at sixty percent, exactly where it began. So are we back where we started?

**[pause, three seconds, the other two bars still covered]**

*The curtain lifts. Wrong numbers 5, flattery 35. Their outlines cross over each other like an X.*

Look at the other two. We started with thirty-five percent wrong numbers and five percent flattery, and now they've traded places.

*The judge's display: 0.7, then 1.3.*

So you're no more likely to get your answer than at the start, but the judge's score has gone from nought point seven to one point three.

*The dial goes on to 0.2. 56 shrivels to 7.5, the flattery fills the frame and turns red: 92.5.*

And if I go on to nought point two, flattery takes more than ninety-two percent, and hardly anything is left of the fifty-six.

*The water line at 0.7. Three discs at heights 0, 1 and 2, each as large as its chance. The dial starts very firm and loosens.*

So why does the right answer rise first, and then fall? Let's start again from the firm end, and watch the average score. At first it's nought point seven, so with its one point, the fifty-six is better than expected, and it grows. When will it stop?

**[pause, two seconds]**

*The line climbs, and touches the coin of 56. The coin rings.*

As it grows, and the flattery with it, the average rises too, and the moment it reaches one, the fifty-six is merely average. From there on, it's worse than expected, and it shrinks, though its own points have never changed.

*A lit page: Ouyang et al. 2022, appendix E.7. A row of leashes from none to rigid; the two ends are marked "poor", and the place in between lights up. Caption: "β = 0.01 to 0.02, for their points and long answers".*

In real life, nobody tells you where that point is, so you have to go and look. In 2022, the team behind InstructGPT had people grade models with different values of beta, and both no leash and a very tight one did poorly, with the best somewhere in between.

## 7 · No filter at the end

*A pipe with a sieve at its end, "filter", is crossed out. In its place a sea of thin bars, hundreds of them, all rising and sinking together (illustration).*

The whole method is called reinforcement learning from human feedback, or RLHF, and people often picture it as a safety filter that sits at the end. But there's no filter in our picture. Every answer has had its chance changed.

*A few bars marked "I can't help with that" swell, and some spill over onto a harmless question.*

Suppose the raters like it when the model turns down a dangerous request. Then refusing is multiplied up in just the same way, and if that goes too far, the model may start refusing harmless questions.

*Three piles of bricks. The starting model guesses: 20 for a strange new habit, 0.6 for falling silent. The other way round: a tower that grows out of the frame.*

It also matters which way round we measured. We asked the starting model to guess what the new one says, so a strange new habit is expensive, but falling silent is cheap. If our model gave up wrong numbers altogether, and changed nothing else, it'd cost just over half a brick. The other way round, the new model would have to guess a wrong number that it never says, and that's the tower without an end.

*Sixteen cards from one post, each in a colour of its own; a second set of sixteen, nearly all one colour (illustration). Citation: Kirk et al. 2024.*

Something else happens in practice. In one study, a model summarised the same post sixteen times, and after RLHF its summaries were more alike than before. A tighter leash should have helped, but it made them even more alike, and the authors say it needs more research.

## 8 · Strange and familiar

*The gibberish and eight coins: "× 3,000". A supposed chance written out in full, 0.000…1, and after the factor still almost nothing.*

Let's go back to "easily, easily, easily, easily". The judge gave lines like that about eight points, and at a beta of one, eight points multiply a chance by about three thousand. But suppose the original model had one chance in a billion billion of writing this line. Three thousand times almost nothing is still almost nothing.

*Another passage from the same paper, table 11, marked "from a novel", with the leash on. Then both lines, one above the other: "leash on" and "no leash".*

And when the same team kept the leash on, their model wrote this about a politician in another novel. "He was a real hero to the people in town. He was a real hero." That's laying it on rather thick, but at least it's English.

*The three bars at β = 1. The flattery's outline at 5, its bar at 16. The cord hangs slack.*

So the leash protects us from what's strange. But flattery isn't strange, because the original model already said it one time in twenty, so more of it is cheap, and even on our firm leash it tripled.

*The bars go dark. Only the judge's display is left. The dial turns once more from firm to loose, and the number climbs in steps: 0.7, 1.0, 1.3, 1.9. End card: "Next: Be Careful What You Measure".*

And while the right answer was rising, and while it was falling, the judge's score only ever went up. In our toy we can see the bars, but with a real model, that score may be all you're watching. So how would you notice that it had begun to mislead you?

---

## For the video description

- **Look back:** in 1.1, what was the red layer on top of the stone? And in 5.6, what decides whether an answer gets pushed up or down?
- **Pause and check:** at β = 1, what would happen to 56 if the judge gave flattery one point instead of two? (All answers with one point grow by the same factor: 56 goes to 77%, flattery to 6%, wrong numbers to 17%.)
- **Try it:** compute the best chances for the toy at several values of β, and plot what the judge sees next to what you'd see. Ours is [`experiments/leash.py`](experiments/leash.py).
- **The formula:** maximise the average of r(y) − β · log(π(y)/π₀(y)) over answers y drawn from π. The best is π(y) = π₀(y) · exp(r(y)/β) / Z, where Z makes it add up to one. Statisticians will recognise a prior times a likelihood.
- **On the opening line:** always saying one line costs β times its whole surprise under the starting model. At one chance in a billion billion that's 41 points at β = 1, against about 8 from the judge.
- **Fine print:** one brick is a doubling, and a factor of e is about 1.44 bricks. β is the price of a factor of e, because the papers use natural logarithms. Moving a bead changes the total by the difference of the two net worths; the extra constant in the slope of q · log q is the same for every answer and cancels. The bead argument is exact for very fine beads. "Wrong numbers" are lumped together, which changes nothing, because they all get the same points. The formula describes the best possible model; training a real network with PPO only gets somewhere near it. 56 peaks at β = 1/ln √7 ≈ 1.03 and is back at 60% at β = 1/ln 7 ≈ 0.51.
- **Fine print on the papers:** the judge in section 1 was a classifier trained on Amazon reviews, standing in for people, and the 99.97% belongs to the average score. In Kirk et al., the drop in variety was measured on summaries of Reddit posts, by wording and by meaning; a third measure, contradictions between answers, showed no real difference, and neither did a first look at instruction following.
- **Read a page:** page 18 of Ziegler et al., the table with the samples.
- **Papers:** Ziegler et al. 2019, [*Fine-Tuning Language Models from Human Preferences*](https://arxiv.org/abs/1909.08593) · Ouyang et al. 2022, [*Training language models to follow instructions with human feedback*](https://arxiv.org/abs/2203.02155) · Kirk et al. 2024, [*Understanding the Effects of RLHF on LLM Generalisation and Diversity*](https://arxiv.org/abs/2310.06452)

## Notes for the recording

- Words to listen to: "beta", "KL" (as two letters), "e" (the letter), "RLHF", "PPO", "InstructGPT".
