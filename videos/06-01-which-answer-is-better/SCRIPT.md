# 6.1 · Which Answer Is Better? Reward Models

- **Final, after the audit, and as spoken.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- The votes about the egg are invented and carry the tag "illustration". Everything computed from them is exact: [`experiments/beads.py`](experiments/beads.py), saved in [`data/beads.json`](data/beads.json). No network was trained. The numbers about real judges are from Stiennon et al. 2020. Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video** (all in [`scenes/kit.py`](scenes/kit.py))

- **The wire**, the shot to remember. A thick, glowing wire across the whole frame, which sags under its glass beads. It has a camera of its own, which goes close when a vote strikes and draws back when the wire slides. Each bead wears its answer on a flag. Further right means people like it better.
- **The bracket** between two beads, with its gap, and **the bar**, split into the chances the wire gives to the two answers.
- **The people**, fifteen figures who stand under the bar, in line with its two parts. A vote is a ball of light that knocks a bead along the wire. An expected vote is a tap, an upset is a blow with a gold flash, because gold is surprise.
- **The calculator with one lamp** of 5.4, which stays dark here. In section 4, a model's tower takes its place.
- Red only for misses and for what's crossed out. Blue only for the rivers inside the tower.

---

## 1 · Seven minutes

*A glass pot, and an egg sinks into the boiling water. The question lights up above it: "How long do I boil an egg?" Two large answer cards swing in, left "Seven minutes.", right "Seven for soft, ten for hard."*

Somebody asks an assistant how long to boil an egg, and here are two answers. The first one just says "Seven minutes", and the second one says "Seven for soft, ten for hard". Which one do you think is better? Take a moment, and pick one.

**[pause, three seconds]**

*A frame has hopped from card to card during the pause. The calculator of 5.4 takes the pot's place. Its lamp flickers and goes dark. A page with a poem slides in beside it. Then "not wrong" under both cards.*

That probably didn't take you long. But our calculator can't help, for the same reason that it was lost with the poem: neither of these answers is wrong.

*The frame hops again: "you?" Then a golden column, "score", is pushed up between the cards. "= ?" Title over the pot.*

And yet you had an opinion, and if we want a model to learn from it, it has to become a score that training can push up. So how do you turn "I prefer this one" into a number?

## 2 · Slide the wire

*The longer answer over a row of large numbers, one to ten. A golden pointer lands on 7, and tomorrow on 8. A white one, "somebody else", lands on 5.*

The obvious way is to ask for the number. How good was the longer answer, from one to ten? You might say seven today and eight tomorrow, and somebody who likes it just as much might call it a five.

*Two panels: a stick figure hops, another stumbles (our drawing). "which hop is better?" The left one gets a golden edge. Citation: Christiano et al. 2017. Then the two answer cards return.*

In 2017, a group at OpenAI and DeepMind was teaching simulated robots with people as the judges, and they found it much easier to get consistent answers when people only had to compare two things. So let's only ask for what you've just done: this one, or that one?

*Fifteen people in a row. They walk to their side: twelve to the right, three to the left. "4 to 1". Tag: illustration.*

Say that fifteen people look at our two answers. Twelve of them prefer the longer one, and three like the short one. I've made these votes up, but they make it four to one.

*The cards shrink into flags, a wire draws itself from edge to edge, and under each flag sits a glass bead. The right one slides to and fro.*

Now think of each answer as a bead on a wire, where further to the right means that people like it better. How far apart should these two be?

*The camera draws back. Below the wire, a bar splits: 1 to 2 for one point, then 1 to 4 for two. Under it stand the fifteen, three and twelve, and now the split of the bar meets theirs. The two parts turn into "3 people" and "12 people", and the wire rings.*

We can borrow a rule from our second video, where every point of a score doubled the odds. If they're one point apart, the wire says two to one, and two points make it four to one. So with a gap of two, it says exactly what the people said.

*"1.39, with e", then "2, by doubling". The beads don't move.*

Papers use e here, as the softmax does, but that only changes where the marks are, so I'll stay with doubling.

*Numbers appear along the wire, with the beads at 0 and 2: "mine". A second wire below, "theirs", has them at 100 and 102. "who is right?"*

But where on the wire do they belong? I've put the short one at zero and the longer one at two. Suppose somebody else has them at a hundred, and a hundred and two. Which one of us is right?

**[pause, three seconds]**

*The key picture. The whole wire slides left, right and left again. The bar and the people under it don't change at all. Then the numbers race past below and dissolve: "only the gap counts".*

Slide the whole wire as far as you like, and it still says four to one. No vote could ever tell the difference, because a vote compares two beads, so only the gap between them means anything.

*One bead alone: "2 … or 102?" The generous calculator glows: "+10 for everybody". Then the wire with both beads slides once more: "+10?"*

So a score on its own tells you nothing. You may remember the generous calculator from the last part, which gave everybody ten extra points. With votes, you couldn't even find out that it had.

## 3 · A vote is a push

*A third flag drops onto the wire. Fifteen people split into five and ten. Then all beads slide together to one spot.*

Let's add a third answer, which says "Until it's done". Another fifteen people compare it with "Seven minutes", and ten of them prefer the seven minutes. This time, let's allow the beads to find their own places.

*The bar is split evenly. One of the fifteen lights up, and a vote flies to the bead. The half that went to the wrong side is framed, and becomes two arrows that push the beads apart.*

They all start at the same spot, so the wire calls every pair fifty-fifty. Then the first vote comes in, for the longer answer over the short one. The wire had given half of the chance to the wrong side, and that's how hard we push: the winner goes half a step to the right, and the loser half a step to the left. It's the same blame as in our second video, where it was the share that had gone to the wrong word.

*The beads stand two apart. The camera goes close for an expected vote, and a short white arrow says 0.2. Then an upset strikes the other bead: a flash, the wire hums, and a long golden arrow, 0.8.*

Now look at what happens once the gap has reached two. When the longer answer wins again, the wire expected that, so the push is only nought point two. But when the short one wins, that's a real surprise, because the wire had given it one chance in five, and it pushes the other way with nought point eight.

*The first of twelve small arrows and of three long ones, and a question mark over each bead.*

So if each push only moves them a little, and twelve votes go one way and three the other, where do the two beads end up?

**[pause, three seconds]**

*Twelve short arrows fill the frame to the right, three long ones to the left. Both rows are 2.4 long. They run into each other, four white ones for each golden one, and nothing is left. The beads stand still, over the bar and the fifteen.*

They stay where they are. Twelve small pushes of nought point two make two point four, and three big ones of nought point eight make two point four as well, so they cancel. The beads come to rest where the gap matches the votes.

*All thirty votes rain in, and the three beads find their places, as computed: 1.67, − 0.33 and − 1.33. The numbers appear, and the wire slides past them until the short answer is at 0.*

The third bead settles in the same way, one point to the left, since ten to five is two to one.

*The middle bead dims. Fifteen empty places: "never compared". A bracket under the outer beads, and "?".*

But nobody has compared the longer answer with "Until it's done". What would the wire say about those two?

**[pause, three seconds]**

*3, and the bar splits 1 to 8. "the bet: one number is enough".*

With three points between them, it says eight to one. That's a bet that one number for each answer is enough.

*A lit page: Biometrika, 1952. Then the curve of chance against gap. Its numbers change from 1, 2, 3 to 120, 240, 360, and the curve stays the same.*

It's called the Bradley-Terry model, after the two statisticians who published it in 1952. The usual formula for chess ratings has the same curve on a different scale, where it takes about a hundred and twenty points to double the odds.

## 4 · The answer nobody voted on

*A golden flag and a golden bead, dangling over the wire, searching. "where?"*

Now somebody writes a new answer, "Seven minutes, then cold water". Where on the wire would you put its bead?

**[pause, three seconds]**

*A row of fifteen empty places, dashed: "0 votes". More answers drop in.*

You probably have a rough idea, but our wire has none, because nobody has voted on it. And we can't call in fifteen people for every answer that a model writes.

*The answer on a large page. A marker runs over its words.*

So how did you do it? You read the answer, so what we need is something that can read one, too, and then place the bead.

*A model's tower with blue rivers, and the answer's tiles at its foot. At its top opens a fan of word scores. It's lifted off, and one golden thread is left, which runs up to the bead.*

That's what a language model is good at. Once it has read to the end of a text, a table at the very top turns its last arrow into a score for every word that could come next. If we take that table away, and put in one that gives only a single number, then that number can be the place on the wire.

*All four beads hang on threads from the tower. A vote hits one, the push runs down the thread, and the floors light up from the top. "the ferret, pounced" beside "the cat, pounced". A ring and a question mark round the golden bead.*

At first, it puts the beads anywhere. Then the votes come in, and each push goes on down into the model, and changes the numbers that put the bead there. Now remember the ferret, which learned to pounce from sentences about the cat. What will happen to the answer that nobody voted on?

**[pause, two and a half seconds]**

*All beads move, the golden one too, to a place between the short and the longer answer (illustration). The two answers side by side.*

It moves as well, because the same numbers read every answer, and this one reads a lot like the ones that people liked.

*The dark calculator slides away, and the tower takes its place: "reward model". A question and an answer go in, a score comes out. Then three wires, one for each question, each sliding by itself, all hanging from one tower.*

This is called a reward model, and it's the box that we were missing. You put in a question and an answer, and out comes a score. Every question has a wire of its own, since nobody ever compares an egg with a poem, but it's one model that places the beads on all of them.

## 5 · Seven times in ten

*A river of pairs of pages, one of each pair lighting up. The camera draws back: 64,832. Citation: Stiennon et al. 2020.*

In 2020, a group at OpenAI trained a judge like this on almost sixty-five thousand comparisons between short summaries. Then they checked how often it picked the same summary as a person.

*A wall of a hundred cards, seventy lit. Beside it a spinning coin: 50%.*

It was about seventy percent of the time, where flipping a coin would get you fifty. Would you call that a poor judge?

**[pause, two seconds]**

*A second wall, "two people agree": 71.*

But when two people were shown the same pair, they agreed with each other seventy-one percent of the time. So the judge matches a person about as often as another person does.

*The misses get red edges. Then most of them turn grey, without a number: which are which isn't known.*

Some of its misses may be its own mistakes, but they can't all be, because people disagree too.

*The two answer cards, with the twelve and the three. The frame of the "perfect judge" lands on the longer one: 12 of 15.*

Take the egg again, and suppose we had a perfect judge, who knows exactly how people vote. It still has to pick one answer, so it picks the longer one, and that agrees with twelve of the fifteen, which is eighty percent. No other choice does better.

*The three step forward, in gold: "not a mistake". Then the wire, whose bar had set aside twenty percent, with the three standing under it.*

If you picked the short answer, you're with the other three, and it wasn't a mistake, you just like your answers short. So more training can't fix those last twenty percent, and the wire knows about them, because a gap of two says that one in five will disagree.

## 6 · Whose wire is it?

*The finished wire. "= how good?" gives way to the egg in its pot, crossed out, and then to the row of people.*

So it's tempting to say that this measures how good an answer is. But our judge has never boiled an egg, and all it knows is what these people picked.

*The people walk off, and fifteen cooks walk in (illustration). Their votes fly up, and from close by, two beads change places. Then "the raters", an arrow, "the researchers" in gold, and the wire turns gold too.*

If we'd asked fifteen cooks, the beads might have settled in another order, and the wire would fit their votes just as well. In that experiment with the summaries, the people had been trained to judge the way the researchers did, so that's whose wire it was.

*The first two beads with their gap, and a tower under the wire. Then the loop of Part 5 as a ring: sample, score, update. The calculator slides out, and the reward model takes its place.*

Still, "I prefer this one" has become a gap on a wire, and we have a model that can place answers it has never seen. So let's go back to the training loop, put this judge where the calculator was, and let a model practise giving answers that people would pick.

*The calculator beside the tower: "never wrong about a sum", "a guess, from votes". Then a golden bead on an ordinary wire is pushed to the right, and a pale thread behind it tightens until it hums. End card: "Next: The Leash".*

But the calculator was never wrong about a sum, and this judge is guessing from a limited number of votes. Training will push on that score for as long as we let it. So how hard should a model push for a reward that's only a guess?

---

## For the video description

- **Look back:** in 1.2, how large was the blame on the score itself? And in 5.6, why did it change nothing on average to give every answer the same extra points?
- **Pause and check:** a pair splits eight to one. How far apart are the beads, and how hard does an upset push? (Three points; eight ninths of a step.)
- **Try it:** collect 100 preferences of your own, between pairs of songs or pictures, and place them with [`experiments/beads.py`](experiments/beads.py). Then go through the same pairs a week later. Do you agree with yourself?
- **The formula:** the chance that A beats B = 1 / (1 + 2^−(score of A − score of B)). It's logistic regression on a difference. With *e* instead of 2, a gap of two becomes 1.39.
- **Fine print:** all votes about the egg are invented. A push is the slope of the surprise, which is the chance that had been given to the loser; the surprise itself, in bricks, is 0.3 for the expected vote and 2.3 for the upset. The two beads only rest at a gap of two if each push is small; with full steps, a single upset takes the gap from 2 to 0.4. Equal and opposite pushes keep the middle of the beads where it was, so from a common start the three rest at 1.67, −0.33 and −1.33, and we slide the wire to read 2, 0 and −1. With pairs that form a ring, one number per answer may not fit all votes, for example if A beats B, B beats C and C beats A. In that experiment, most pairs got a single vote, not fifteen. The judge with seventy percent had 6.7 billion numbers. The figures of 70 and 71 (69.7 ± 1.1 and 70.8 ± 2.6) are for pairs of summaries by the same model, so they're close calls. By our own calculation, not the paper's, and assuming that the two people judge independently, no judge could match a person of that crowd on more than about 82 percent of pairs, give or take two. With three or more people voting on each pair, the majority matched a single person 73 percent of the time. Ernst Zermelo had the same model in the 1920s, for chess tournaments. Elo first used a bell curve, which gives nearly the same chances; the formula with 400 points is the usual one now, and it counts a draw as half a win.
- **Read a page:** page 5 of Christiano et al., where the rule stands beside its comparison with chess.
- **Papers:** Bradley & Terry 1952, *Rank Analysis of Incomplete Block Designs: I. The Method of Paired Comparisons*, [Biometrika 39, 324–345](https://doi.org/10.1093/biomet/39.3-4.324) · Christiano et al. 2017, *Deep Reinforcement Learning from Human Preferences*, [arXiv:1706.03741](https://arxiv.org/abs/1706.03741) · Stiennon et al. 2020, *Learning to Summarize from Human Feedback*, [arXiv:2009.01325](https://arxiv.org/abs/2009.01325) · Ouyang et al. 2022, *Training Language Models to Follow Instructions with Human Feedback*, [arXiv:2203.02155](https://arxiv.org/abs/2203.02155)
