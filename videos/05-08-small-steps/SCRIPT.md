# 5.8 · Small Steps: Importance Ratios and PPO

- **Revised after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- Every number about the tree is ours, computed by [`experiments/reuse.py`](experiments/reuse.py) and saved in [`data/reuse.json`](data/reuse.json). Rates are for 1,000 runs, and each single run shown is the typical one of its kind, never the prettiest. No network was trained. Pocket is imagined and carries the tag "illustration". The robot scores are from the PPO paper. Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The tree** of 5.4, drawn with its [`countdown_tree.py`](../05-04-sample-check-keep/scenes/countdown_tree.py). Thickness is probability. The 22 is leaf 6, the 8 is leaf 7, right beside it.
- **The pile:** the balls of one batch, hanging at the leaves they reached. **A ball's area is its ratio**, so a ball of weight nine has nine times the area.
- **The shot to remember:** one ball at the 8 swells, update by update, until it fills the crown and the others are pushed to the edge, while the whole tree leans over to follow it.
- **The bent line:** one large glowing line with a bead on it. The bead is a page, and it slides along the line as its ratio changes. Its height is credit × ratio; credit alone is the advantage, as in 5.7.
- **The wall of lights:** a thousand runs as one image, gold if the run found the 22. **The scale** of a pile's total weight: it reads 27 in section 2, and in section 4 the three 8s alone count as 70, far past the frame of a full pile.
- **The calculator** with the display of 5.5: 1, ½ or 0.
- White: chances, as solid bars; the old chances have dashed outlines. Gold: the right answer. Red: what goes wrong. No blue.

---

## 1 · Used once

*The tree fills the frame. Twenty-seven balls climb and hang at their leaves. A lens on the golden branch: 3.7% → 3.8%. Then all the balls drop off and fall out of the picture.*

Our model has just played the puzzle twenty-seven times, and learned a little from every attempt. Its chance of making twenty-two went from three point seven percent up to three point eight. And now we throw all twenty-seven away, and play again.

*Pocket's tower writes a page (illustration). For every character, a light climbs the whole tower. Then the finished page goes in all at once, light runs up and back down, once, and the page falls away.*

On a little tree, that costs us nothing. But a language model has to run once for every token that it writes, while learning from the finished page takes a single trip through the model and back. So the writing is the slow part, and we use each page once.

*The used pages glow. Title.*

Couldn't we learn something today from the pages we wrote yesterday?

## 2 · One counts as nine

*The even tree with one ball at each leaf, all the same size. The tree changes, and the golden branch swells: "now 1 in 3". The balls stay as they are.*

Let's look at what's wrong with an old pile. When this one was made, all twenty-seven paths were equally likely, and let's say that each of them came up exactly once. Since then the model has improved, and it now makes twenty-two a third of the time.

*The old balls drop away and 27 new attempts climb the changed tree: nine end at the 22. They fly into a tray, "played again". Beside it the old pile, with one gold ball. Then only the old pile stays: "× ?".*

If it played another twenty-seven times, you'd expect about nine twenty-twos, but the old pile has only one. It describes a model that isn't there any more. So what could you do with that one ball, to make the old pile look like a new one?

**[pause, three seconds]**

*The gold ball swells to nine times its area, counting 1 to 9. On a bar below, the pile now runs past its frame of 27, until the 26 others shrink: 9 + 18 = 27.*

You could count it nine times. And since the other twenty-six paths have become rarer, each of them should count for a bit less than one, about nought point seven. If you add it all up, nine and eighteen make twenty-seven, so it's a full pile again, but now it speaks for the new model.

*Two bars for the 22, then (dashed) and now (solid), nine times as high. "ratio = chance now ÷ chance then".*

So the weight of every page is its chance now, divided by its chance when it was written. That's called the importance ratio, and for a fresh page, it's one.

## 3 · Sixteen for one

*The tree with a pile. Columns above the balls rise ("better") and fall ("worse") from the average. Then, large: a 22: 1 point; 8 to 36: ½ point; anything else: 0.*

And now we can go over the same pile again and again. Each attempt pulls according to how much better or worse it was than usual, times its ratio, and we work that out afresh before every update. I'm using the calculator that gives half a point for coming close.

*Two trees, "1 time" and "16 times". The left one hardly changes: 5%. On the right the golden path swells: 86%. "mean of 1,000 runs".*

If we learn from every pile only once, then after ten of them we're at about five percent. And if we go over each of them sixteen times? Then we get to eighty-six, from just as many attempts.

*A curved slope with a tangent. One long step along the tangent leaves the curve; many short ones follow it.*

You might say, why not take one step that's sixteen times as long? On a tree this small, that would do about as well. But in a real network, the slope is only right close to where you measured it, so you want to look again after every step.

*The dial "updates per pile" turns from 16 to 256.*

So why stop at sixteen? Let's go over every pile two hundred and fifty-six times. What do you think will happen?

**[pause, three seconds]**

*A hundred real runs as a wall of narrow bars, growing gold. One stays dark, steps forward and becomes a tree: 96% of it leads to the 8. Nine more piles, nothing moves.*

In most of these runs, it's wonderful, and the model has found the answer after a pile or two. But look at this one, where after a single pile, ninety-six percent of the tree leads to an eight. That's five times three, minus seven, and nine piles later it's still doing the same.

## 4 · The eight that ate the pile

*Back to its first pile, the balls at their real leaves. No ball at the 22. The half-point leaves light up; then the three balls at the 8.*

So let's rewind to its first pile. There wasn't a twenty-two in it, which happens in more than one pile out of three. But plenty of attempts came close, and got half a point, which was better than usual. And of all those paths, one happened to come out ahead, an eight that came up three times.

*The key shot. Counter 1, 16, 64, 128. The ball at the 8 swells: 1.0, 1.5, 7, 23. The tree leans after it, and the other balls shrink to dust.*

At the start, its ratio is one. After sixteen updates, the eight has become likelier, and its ratio is one and a half. So it pulls harder, which makes it likelier still, and that raises its ratio again. After sixty-four updates it's at seven, and after a hundred and twenty-eight, it's at twenty-three.

*The scale from section 2, which read 27. The three eights go on, and it runs far past its frame, "a full pile: 27": 70 from the eights alone.*

Now, a ratio of twenty-three would be right for one eight, which is what you'd expect in a pile. But by luck we had three, and the ratio multiplies the luck as well. Together they now count as seventy attempts, in a pile of twenty-seven.

*Next pile: 26 balls at the 8 and one at a 14. "Every score: ½, usual: ½, to learn: 0".*

What makes it so hard to repair is the next pile. The model now writes hardly anything but eights, and every attempt gets the same half a point. So none of them is better than usual, and there's nothing to learn.

*A thousand runs as a wall of lights, one image. 705 gold, 295 dark.*

A broken model writes broken pages, and then it has to learn from those. Of a thousand runs, more than a quarter were still lost after forty piles.

## 5 · Where the line goes flat

*A lit page: Schulman et al. 2017. It sinks away, and two axes grow, large. Along the bottom the ratio; upwards "credit × ratio". A small page sits at 1.*

So we'd like to use a page more than once, but not for ever. In 2017, John Schulman and four colleagues at OpenAI found a very simple way. Let me draw it for one page that did better than usual. Along the bottom is its ratio, and upwards is what training tries to raise, which is the page's credit, multiplied by that ratio.

*The page climbs a straight, glowing line. An arrow shows how hard it pulls. It becomes the 8.*

It's a straight line, so the likelier the page gets, the more there is to gain, without any end. That's what our eight was climbing.

*It slides back to 1. The line is bent level at 1.2, the arrow dies out there, and the page rolls to a stop.*

What they did was to bend it. At a ratio of one point two, the line goes flat, so once a page has become a fifth likelier than it was, there's nothing more to gain, and it stops pulling.

*New axes, for a page that did worse. A line that slopes down. Dotted guesses hover left and right.*

Now here's a page that did worse than usual. Its line slopes the other way, so there's more to gain the rarer it gets. Where would you bend this one?

**[pause, three seconds]**

*The line goes flat to the left of 0.8.*

On the left, at nought point eight. Once the page is a fifth rarer, that's enough.

*The page is dragged to the right, where the line is still steep, and slides back.*

But you may have wanted a second bend, on the right, and there isn't one. Suppose that a bad page has become likelier, because the others dragged it along. That's a mistake, and you'd want the full pull to undo it, however far it's gone.

*Both pictures side by side. The flat parts light up, then the slopes.*

The same goes for a good page that has become rarer. So a line only goes flat where the push has already done its job.

## 6 · Not a wall

*The page on the flat part. A wall is sketched at 1.2 and crossed out. Threads from other pages tug at it, and it rolls on, a little past the bend.*

It's tempting to think of that as a wall, but a flat line doesn't hold anything back. This page has stopped pulling, while all the others are still turning the same weights, so its ratio can drift on. On our tree it doesn't go far, though. In the first pile, the largest ratio typically ends up a little over one point two.

*The thousand lights of section 4, 705 gold. Beside them a second wall, with the bend, fills more slowly: 901.*

So here are our two hundred and fifty-six updates again, now with the bend. It's slower, but after forty piles, about nine runs in ten have found the twenty-two, instead of about seven.

*A dial for the length of a step. As it turns from 1 to 8, the left wall goes dark in patches, 814, and the right one stays gold, 992.*

Of course, you could just stop at sixteen updates, which did even better here, without any bend. But that's only safe because my steps are so small. If I make each step eight times as long, the same sixteen updates lose nearly one run in five, and with the bend, it's about one in a hundred. So the bend doesn't make learning faster. It means you don't have to know beforehand how much is too much.

*Seven small machines as line figures: a cheetah, a hopper, a walker, a swimmer, two pendulums and a reaching arm. A ruler from 0, "moves at random", to 1, "best result". One bar goes below zero: −0.39. The other climbs to 0.82. Citation: Schulman et al. 2017, Table 1.*

In the paper, they tried it on seven simulated robots, and went over every batch ten times. On their scale, nought is a robot that moves at random, and one is the best result they got. Without a limit, the average came out below nought, because one of the robots ended up far worse than that. With the bend at one point two, it was nought point eight two.

*"Proximal policy optimization", and "proximal" lights up: "nearby".*

They called it proximal policy optimization, or PPO, and proximal only means that you stay nearby.

## 7 · A thousand tokens

*A thousand tiles fill the frame (illustration, one image). Every one brightens by a sliver: "× 1.01".*

If you want to use this for a language model, there's one more thing to sort out. Imagine an answer of a thousand tokens, and an update that makes every one of them just one percent likelier. That's hardly a change, so how much likelier is the whole page?

**[pause, three seconds]**

*The factors run together, row by row: 2.7, 145, 20,959. With one ratio, the page shoots past the bend. Then eight tokens, each with its own small bent line.*

It's about twenty-one thousand times likelier, because all those factors get multiplied. With one ratio for the page, we'd have shot past the bend before we'd really moved. So PPO gives every token a ratio of its own, and each one goes flat for itself.

## 8 · The loop

*A ring with five stations round the tree, lit as they're named: sample, score, compare (the critic of 5.7 beside it), credit, small steps. The tree grows with every round.*

And with that, we can put this whole part together. The model samples a pile of answers, and a checker scores them. You compare each score with what you expected, and work out which of the moves deserves the credit. Then you take a few small steps, throw the pile away, and go round again.

*An old pile glows close to the tree, and fades as the tree moves away.*

So you can learn from yesterday's pages, but only as long as you're still close to where they were written.

*The city of 1.5. The fog rolls off the fifth district, and the camera rises until all the rings are in view.*

That clears the fifth district. We came in with a model that could only imitate, and now it can also learn from its own attempts, as long as something can give them a score.

*The calculator, alone and large. "5 × 3 + 7" goes in: 1. Then a sheet with a poem slides in, and the display stays empty. End card: "Next: Which Answer Is Better?".*

But all this time, we've had a calculator that knows a twenty-two when it sees one. What if you ask the model for a poem instead? What should the calculator say then?

---

## For the video description

- **Look back:** in 5.5, why did we have to throw the samples away after one step? And in 5.6, what does "better than usual" compare with?
- **Pause and check:** a path had a chance of 1 in 9 when it was sampled, and now it has 1 in 6. What's its ratio? (One and a half.) If it was better than usual, does it still pull? (Not with the bend at 1.2.)
- **Try it:** run [`experiments/reuse.py`](experiments/reuse.py) with 1, 4 and 16 updates per pile, with and without the bend. With a single update, the bend changes nothing, because every ratio is still one.
- **Fine print:** a pile is 27 attempts. Half points go to every number at most 14 away from 22, which is the rule that gave the 8 its half point in 5.5, and "usual" is the average score of the pile. After ten piles, 16 updates give 86 percent on average over 1,000 runs, and four runs in five lie between 76 and 95. With 256 updates and no bend, 29.5 percent of the runs have a chance below 1 in 100 of making 22 after forty piles; a lucky 22 can still free them later. With the bend it's 5 percent. **The half points are our addition, and the collapse needs them.** With scores of only 1 and 0, going over a pile 256 times does no harm on this tree, because there's nothing second-best to lock on to. One longer step instead of sixteen short ones: a step sixteen times as long gives 91 percent after ten piles, one eight times as long 83. Sixteen updates with steps eight times as long find the 22 in 81 runs out of 100 without the bend, and in 99 with it. In the video, the ratio on the tree belongs to a whole path. With one ratio for each of the two moves, as PPO would do it, 256 updates with the bend get 98 runs in 100 there, and without it 74. The sum of 9 and 18 comes out so neatly because every path was in the pile exactly once; with a real pile it's only right on average. Even with a ratio for every token, the pages stay slightly out of date, because the words before that token were written by the old model too.
- **What we left out:** the critic is trained in the same loop. Before PPO there was TRPO, which sets a hard limit on how far the whole policy may move, measured by the KL divergence of 1.1; it works well, but it's more complicated. A well-known language model of 2022 was trained with the bend at 0.2 and went over each batch only once, in eight small updates (Ouyang et al., page 42). In 6.2 you'll meet another leash, and it does a different job: PPO's bend means "don't trust old pages", and that one means "don't trust the score".
- **Read a page:** page 3 of the PPO paper, with both bent lines in Figure 1.
- **Papers:** Schulman et al. 2017, *Proximal Policy Optimization Algorithms*, [arXiv:1707.06347](https://arxiv.org/abs/1707.06347) · Schulman et al. 2015, *Trust Region Policy Optimization*, [arXiv:1502.05477](https://arxiv.org/abs/1502.05477) · Ouyang et al. 2022, *Training language models to follow instructions with human feedback*, [arXiv:2203.02155](https://arxiv.org/abs/2203.02155)
