# 11.2 · Where Are the Error Bars?

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- Models A and B, their results and the 27 equal models are invented or simulated and carry the tag "illustration". The sums are in [`experiments/coins.py`](experiments/coins.py), with the results in [`data/coins.json`](data/coins.json). Everything about Chatbot Arena is from the paper or from the arena's own reply, sourced in [`FACTS.md`](FACTS.md).

- **The thread.** Two models score 80 and 77 percent on the same 500 questions, and two honest counts disagree on whether that could be luck. The viewer finds out why: only the 51 questions on which the models disagree can tell them apart, and 33 to 18 is a lot for 51 coin tosses, while the same lead of 15 is nothing special among 169. Then the ground gives way again, because one in twenty only means something if A was the only model they tried.

**Objects that run through the video**

- **The exam.** 500 tiles, 25 across and 20 down, one image. Lit means right, dark red means wrong. A's sheet and B's sheet always have the same question at the same place.
- **The threads.** Each of B's tiles is tied to A's tile for the same question. A thread is level if the results agree and steep if they don't.
- **The coins.** The silver coin of 1.4, now with A on one face and B on the other. A question that splits the models becomes a coin.
- **The ruler of the gap.** One horizontal axis in points, with a tall white line at zero. The range for the gap lies on it as a glowing bar. **The shot to remember:** while the threads are being tied, the bar pulls in its ends until it lets go of zero. Then the level threads drop away, 51 steep ones stay, and the bar doesn't move. In section 5, B's answers are shuffled, the 51 steep threads become 169, and the bar opens across zero again. The half-width is exact: 196·√((k/500 − 0.0009)/500) points for k steep threads.
- **The two stamps,** "1 in 4" and "1 in 20", which come back whenever their count is explained.
- **Colours.** A is amber and B is teal, always with their letters, on a night with a faint warm light behind every picture. Gold marks the surprises: "1 in 20", the 51, and the best of 27. Red is only for wrong answers. No blue, because the river isn't in this video.

---

## 1 · Two verdicts

*Within half a second: two sheets of 500 tiles fill the frame, and a wave of marking runs over both at once. The counters race and stop: A 400, B 385. Under them "80%" and "77%". Tag: "illustration".*

Model A got four hundred out of five hundred questions right, and model B got three hundred and eighty-five. That's eighty percent against seventy-seven, so A looks better, but of course it might only have been lucky.

*The sheets tilt back. A stamp comes down on them: "1 in 4".*

So I worked out how often two models that are equally good would end up this far apart by luck alone. The first time, I got about one in four, so it could easily be luck.

*The stamp lifts off, and the sheets underneath are untouched. A second stamp comes down beside it, in gold: "1 in 20".*

Then I worked it out another way, and got one in twenty, which is a good deal harder to put down to luck.

*Both stamps hang over the same two sheets. The camera goes close and moves along A's answers and over to B's, and they are exactly as they were.*

Nothing about the results had changed in between. They're the same questions and the same answers, marked with the same key. So what does the second count know that the first one doesn't?

**[pause, two seconds. Title.]**

## 2 · What is there to be lucky about?

*A's sheet alone, large. A dial, "temperature", turns to zero. The sheet is marked three times over: 400, 401, 400.*

It may sound odd to call a model lucky. If we set its temperature to zero, so that it always picks its favourite word, it should give us nearly the same answers every time, and its score will hardly move.

*The camera pulls back. The sheet turns out to be a small square cut from an endless field of tiles, lit and dark, that fills the frame to the edges.*

But somebody had to choose those five hundred questions, out of all the ones they could have asked. And if they'd reached into this field somewhere else, the same model would have got a different score.

*The square lifts off, drops elsewhere, again and again, faster and faster, and the score under it changes every time.*

We only ever get to see one of these handfuls. But for five hundred questions and a score near eighty percent, about nineteen handfuls in twenty land within three and a half points of what the model would get on the whole field. That's the range that belongs to a score.

*A's range as a broad glowing bar, 76.5 to 83.5. B's comes in below, 73.3 to 80.7. Where they overlap, a gold band runs through both.*

Here's A's range, and here's B's. They overlap a good deal, so perhaps A was handed a kind set of questions, and B an unkind one.

*The ruler of the gap: the zero line, and a wide bar from −2.1 to 8.1, right across it. The stamp "1 in 4" settles next to it. At the end the field again, with two squares in different places: "A's exam" and "B's exam".*

We can draw a range for the gap between them, too. It goes from A being two points worse to A being eight points better, with zero well inside. That's the first count, and if each model had taken an exam of its own, it would be the right one.

## 3 · The same exam

*Both sheets, side by side. A hand of light replaces a few dozen questions with easier ones, in the same places on both.*

But they took the same exam. So suppose that those five hundred questions happened to be easy ones, and ask yourself what that would do to the gap between the two models.

**[pause, two seconds]**

*Dusk over a lock, with two boats in it, one with amber sails and one with teal. The tops of their masts are the scores. The water rises and falls, and the distance between the two tops hardly changes.*

Both scores go up, and the gap stays roughly where it was. So a good part of the luck we were worried about hits both models alike, and it cancels out as soon as we subtract one from the other.

*The sheets become two rows of 500 points of light, A above and B below, with the ruler of the gap and its wide bar underneath. The shot to remember: 500 threads are tied, one after another from left to right, and with every one the bar pulls in its ends. As the last ones are tied, its left end lets go of the zero line.*

The first count couldn't see that, because it only looked at two totals. So let's tie each of A's answers to B's answer to the very same question. Which of these five hundred threads can tell us who's better?

**[pause, three seconds]**

*The threads whose two ends agree light up in one bundle, "both right: 367", and drop away. The bar doesn't move.*

On three hundred and sixty-seven questions, both models were right, and that says nothing about which one is better.

*A second bundle, dark red, "both wrong: 82". It drops away as well, and still the bar doesn't move.*

On another eighty-two, both were wrong, and that doesn't help us either.

*51 threads are left, crossing in the middle, glowing. "51".*

**[pause, two seconds]**

So everything we can learn about who's better sits in the fifty-one questions where they disagreed. A was the only one right on thirty-three of them, and B on eighteen. Thirty-three minus eighteen is fifteen, and that's the whole gap.

## 4 · Fifty-one coins

*The steep threads curl up into 51 coins, 33 showing A and 18 showing B, in two stacks that fill the frame.*

Now, is thirty-three to eighteen a lot? If the two models were equally good, then a question that splits them could just as well go one way as the other, and that's the toss of a coin.

*All 51 coins fly up, spin, and land in two stacks: 27 and 24. Again: 23 and 28.*

So let's take fifty-one coins and throw them all at once. How often do you think you'd get at least thirty-three on one side, whichever side it is?

**[pause, three seconds]**

*Throw after throw, faster and faster. Each round falls as a grain into a hill, until a million grains stand there. The side of B is teal and the side of A is amber. The two thin tails, from 33 outwards, catch fire in gold.*

I had a computer do it a million times. Most rounds end up close to even, and it comes out this lopsided about one time in twenty.

*The gold stamp "1 in 20" lands beside the tails. Then the ruler, large: the wide bar as a ghost, and the narrow one from 0.2 to 5.8, clear of the zero line by a hair.*

And that's the second count. Tying the answers together has narrowed the range for the gap as well, and it no longer reaches down to zero, though it's a close thing.

*"1 in 20 chance that A is no better than B", crossed out in red. Then twenty pairs of equally good models in a grid, each with the lead that luck gave to one side. One flares up in gold: a lead of 15.*

Be careful how you read that, though. It isn't a one in twenty chance that A is no better than B. It means that among twenty pairs of equally good models, you'd expect about one to look at least this different.

## 5 · What the first count assumed

*The two stamps, and between them the lead: "+15", large. From "1 in 20" hang the 51 coins.*

But both counts looked at the same lead of fifteen questions. So why was the first one so unimpressed?

*The rows and their threads return, 51 of them steep, with the narrow bar underneath. B's answers start to move and are shuffled along the row. More and more threads turn steep, 51, 90, 140, 169, and the bar opens until it lies across zero. Then the 169 curl up into coins: 92 and 77.*

It never asked how often the models disagreed, so in effect it treated their results as if they had nothing to do with each other, as if somebody had shuffled B's answers. B missed a hundred and fifteen questions, and A would still get eighty percent of those, which is ninety-two. The other way round, it's seventy-seven, and together that's a hundred and sixty-nine coins.

*Two hills one above the other, on the same axis, "lead". The lower one, 51 coins, is narrow, and 15 lies far out. The upper one, 169 coins, is broad, and 15 lies on its shoulder. A gold line at 15 runs through both.*

The more coins you throw, the bigger the lead that luck alone can give to one side. With a hundred and sixty-nine, a lead of fifteen or more comes up more than one time in four. With fifty-one, it's one in twenty.

*A slider, "how many questions split them", moves from 51 to 85. Stacks: 50 and 35. The hill widens, and the stamp turns to "1 in 8". The scores above stay fixed: 80% and 77%.*

And here's another pair, again with eighty and seventy-seven percent. These two disagree on eighty-five questions, and fifty to thirty-five is something that luck does about one time in eight.

*A bare bar chart with two pairs of bars that look exactly alike. Threads grow out of them downwards: 51 steep ones under one pair, 85 under the other.*

On a chart, you couldn't tell those two pairs apart. So the scores alone don't settle whether A is better. In 2024, Evan Miller at Anthropic asked everybody who writes such reports to add three things: the gap between two models, a range for that gap, and how alike their results are.

## 6 · The best of twenty-seven

*A's sheet with its gold stamp, proud and alone. The light widens, and there are more sheets in the dark behind it.*

So A has done rather well. But one in twenty is only rare if you try once, and we haven't asked how many other models they tried before they showed us this one.

*27 sheets across the frame, all with the same line under them: "truly 77%". Tag: "illustration, simulated".*

Imagine a lab with twenty-seven versions of a model, and let's make all of them exactly as good as B, so in the long run, each one gets seventy-seven percent. Each version is given five hundred questions of its own. What do you think the best one will score?

**[pause, three seconds]**

*The exams run. 27 lights rise from a common line at 77%, tremble and stop at different heights, from 364 to 405 right. The highest turns gold: "81%".*

In this run, the best one gets four hundred and five right, which is eighty-one percent.

*The whole thing over and over, sped up. The top light leaves a gold trail that stays near 81. A dashed line at 80%: "as good as A".*

I repeated this many times, and in four runs out of five, the best one gets to eighty percent or more. A single version on its own manages that about six times in a hundred.

*"One exam for all 27". The lights rise again, closer together, and the gold trail settles near 79.*

If they all sit the same exam, they share some of their luck, so the best one gains about two points instead of nearly four. But the gain doesn't go away.

*26 lights go out. The gold one is left. A list: 1, new model, 81%. 2, model B, 77%.*

Now publish the winner, and leave out the other twenty-six. Everybody sees a model that looks four points ahead, every answer was marked fairly, and still there's nothing behind it.

*The winner's score as a tall column. It comes apart into what the version is worth, 77%, and the luck on top, in gold. Beside it the next exam: there the gold sinks away, back to 77.*

There's a name for this: the winner's curse. If you pick a model because of its score, you're also picking it for its luck, and the luck doesn't come along to the next exam.

## 7 · March 2025

*A large field of unnamed tiles. Pairs of answers flash up and are voted on. A plate says "Chatbot Arena, its name in 2025". Then the paper: "Singh et al., 2025, The Leaderboard Illusion".*

I didn't pick the number twenty-seven at random. There's a website, then called Chatbot Arena, where visitors see two answers and vote for the better one. In 2025, a team led by researchers at Cohere, whose own models compete there, reported that a few big companies could test many versions in private, and publish only the score they liked.

*27 tiles among the others light up one after another, each with a speech bubble: "Who are you?" Corner: "Singh et al., 2025 · made by Meta, by the models' own account".*

In March alone, just before Llama 4 came out, they counted twenty-seven that seemed to be Meta's, going by what the models said when they were asked who had made them.

*Their heights are hidden behind frosted glass, with question marks.*

We don't know how those did, or how one of them was chosen, so nobody outside can say whether luck played a part.

*One tile splits into two identical ones. They go in under different names and drift apart on the arena's scale: 1069 and 1052. Four copper tiles slip in between, and the arena's lights go on glowing behind them.*

But the authors tried something themselves, and sent in one of their own models twice, under two names. The arena has a scale of its own, with scores around a thousand. There, one copy got ten sixty-nine and the other ten fifty-two, with four other models in between.

*The arena's answer as a lit page, "LMArena, May 2025". Then the two points alone, each with its own stream of votes, and the first stamp comes down between them: "about 1 in 4". Tag: "our rough estimate, from the ranges in the paper".*

The people who run the arena answered that any lab may test in private, as long as there's room, and that a difference like this one is just the noise you'd expect. That second part we can check. Each copy had its own votes, so our first count is the right one here, and roughly, it gives one in four.

*Votes rain onto the gold light. The lucky ones stay gold at the bottom, copper ones pile up on top, and the light sinks slowly towards its line.*

They also said that a winner's luck soon wears off, because new votes keep coming in. And new votes do help. The lucky ones are still in there, but they count for less and less, so you have to wait before you believe the score.

## 8 · So, is A better?

*The two sheets of the beginning, 80% and 77%, with both stamps. The threads return, the 51 glow, and behind them the 26 empty places.*

So is A better than B? I'd bet on it, though not very much, and only if they took the same exam, disagreed on no more than about fifty questions, and A was the only model that anybody tried.

*A bare bar chart from "somebody", three empty fields light up beside it, one after another: "how many questions?", "how many split them?", "how many were tried?"*

If somebody shows you two bars and none of those things, all you can say is that you don't know yet.

*The answer key lifts off the sheets, and all the tiles lose their colour. What's left is two answers side by side, and a hand that points to one.*

All of this needed somebody who knows the right answers. The arena has no answer key, only two answers and a person who likes one of them better. How do you turn that into a ranking?

*End card: "Next: Let Them Fight".*

---

## For the video description

- **Look back:** in 11.1, what does a score of 90 percent leave out? And in 1.4, what does temperature zero do?
- **Pause and check:** two models take 200 questions and score 75 and 70 percent. They disagree on 20. How many did each get alone? (A lead of 10 out of 20 means 15 and 5. Twenty coins split at least that unevenly about one time in 24.)
- **Predict it:** two models have the same score but disagree on 100 questions. What does the count of coins say? (Fifty to fifty. There's no sign of a difference, although they're clearly not the same model.)
- **Try it:** take the results per question of two public models, count who was right alone, and throw that many coins. Our version is [`coins.py`](experiments/coins.py).
- **The proper names:** our "how often luck would do this" is a *p-value*, two-sided, and "equally good" is the *null hypothesis*. The first count is an unpaired z-test, the second an exact *McNemar* or *sign test*. The ranges are 95% *confidence intervals*, from the bell curve: drawn this way, they catch the true value about 19 times out of 20.
- **The numbers, two ways.** Tossing whole coins gives an exact chance, and the usual bell curve a smooth approximation that comes out a little smaller. The film uses the coins, except for the first count.

  | Split questions | Correlation | z | Chance, exact coins | Chance, bell curve |
  |---|---|---|---|---|
  | 51 (33 and 18) | 0.70 | 2.11 | 0.049 | 0.035 |
  | 85 (50 and 35) | 0.50 | 1.63 | 0.13 | 0.10 |
  | 169 (92 and 77) | 0 | 1.16 | 0.28 | 0.25 |
  | first count, unpaired | not used | 1.16 | | 0.25 |

- **What about overlapping ranges?** Two ranges can overlap even though the gap between the models is well established, so look at the range of the gap.
- **When pairing helps:** whenever the models tend to find the same questions hard, which is usual. The less alike they are, the less you gain.
- **Temperature zero:** it takes away one source of luck, the dice while writing, but not the choice of questions. In practice, even that isn't perfectly repeatable (1.4). Miller advises against changing the temperature only to get steadier scores, because it changes what you measure.
- **Questions that hang together:** ten questions about one story aren't ten separate tosses. In Miller's example, a reading test with 9,622 questions on 588 passages, the honest range was three times as wide as the simple one.
- **How many questions do you need?** To catch a true gap of three points four times out of five, his formula asks for nearly 900 if the models are as alike as our first pair, and nearly 1,500 for our second pair. (His own example, with evenly spread scores, comes to 969.)
- **The best of 27:** its score is about two standard deviations too high on average, here 3.7 points. In our simulation every version has its own questions, much as every model in the arena gets its own votes. If all 27 take the same exam and are as alike as A and B, the best is about 2.1 points above the average, and reaches 80 percent in about three runs out of ten.
- **About the 27 models:** counted by the authors in the arena's data from January to March 2025, partly by asking the models who made them. They call it a conservative estimate and count 43 with the arena for images. They don't know the scores, so they can't show how large the effect was for Llama 4.
- **Our check on the two copies:** the paper gives 1069 (±19/23) and 1052 (±21/22) as 95% ranges. Two separate samples like these have a gap of 17 with a standard error of about 15, so z is about 1.1, and luck does that about one time in four. That's our own rough estimate. That the two ranges overlap wouldn't have been enough to say so.
- **What the arena answered:** the rules for testing in advance had been public since March 2024, and all labs are treated alike. By its own analysis, the gain is about 11 points after 50 tests and 3,000 votes, and shrinks with new votes. It announced that it would mark a score as provisional until 2,000 fresh votes are in, if more than ten versions were tested at once. The lead authors work at Cohere, which has models of its own on the board. Evan Miller works at Anthropic, and this video was made with the help of an Anthropic model.
- **Read a page:** page 7 of Miller, where the two counts stand one below the other.
- **Papers:** Miller 2024, *Adding Error Bars to Evals*, [arXiv:2411.00640](https://arxiv.org/abs/2411.00640) · Singh et al. 2025, *The Leaderboard Illusion*, [arXiv:2504.20879](https://arxiv.org/abs/2504.20879) · LMArena 2025, [*Our Response to "The Leaderboard Illusion" Writeup*](https://news.lmarena.ai/our-response)
