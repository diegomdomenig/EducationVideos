# 1.2 · Passing the Blame: Neural Networks and Backpropagation

- **As spoken.** Narration is plain text and matches the files in [`scenes/`](scenes) word for word. *Italics* describe the picture. **[pause]** means real silence.
- Every number about the small network is computed in [`experiments/nine_weights.py`](experiments/nine_weights.py) and stored in [`data/`](data). Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The network.** Drawn from the bottom up, so that signals rise and blame comes down. *Bottom:* two lamps, "not" and "un", showing 1 or 0. *Middle:* two nodes, "first" and "second". *Top:* one node, "score", and above it the surprise as gold bricks, one per bit. Six weights sit in pills on the wires and three constants hang beside their nodes: nine numbers.
- **Signals** are dots of white light climbing the wires. **Blame** is a thin white arrow coming down, with its number in a small red-edged tag. Behind each arrow lies a soft band of light, as wide as the blame is large, so you can see it swell and shrink.
- **The guess**, two white bars: "smiled" and "frowned".
- **The sheet.** The four sentences at the corners of a square, and the score as a height above them.
- **The curve and the ball.** Surprise against one of the nine numbers. It falls away for one sentence, and is a valley for all four.
- **Gold** is surprise, and whatever the voice is talking about. **Red** is for blame tags and wrong answers.

---

## 1 · The wrong word

*Tiles come in on a strip, She was not un|happy . So she, and an empty one that blinks.*

She was not unhappy, so she...

*A faint "smiled" appears in the empty tile. "not" and "un" are struck out in gold.*

What comes next? I'd go for "smiled", because the two negatives more or less cancel out.

*Two bars: smiled 20%, frowned 80%. "frowned" drops into the tile, "smiled" pushes it out, and gold bricks of surprise fall: two, and a third of another.*

This little machine gave "frowned" eighty percent, and only twenty to the word that really came next, so it pays with more than two bricks of surprise.

*The box of dials from 1.1, a few of them turning ("illustration"). It shrinks away, nine pills land, and the network appears around them.*

It's a neural network, like the box of dials from last time, except that this one has only nine, and you can see them all.

*A gold ring hops from number to number.*

Some of them ought to be turned, but which ones?

*The ring stops on the ×−4. Then a red tag with a question mark lands on each of the nine.*

You could pick the one that looks the most suspicious. But we can work out exactly how much each of them is to blame, and the worst one isn't the one I would have accused.

*We pull back to a field of many weights, and a wave of light runs down through it ("illustration"). Title: Passing the Blame.*

The same method works for the billions of dials in a large language model, and it's how they're trained.

---

## 2 · Nine numbers

*The network with both lamps dark, and the sentence "She was happy. So she …" under it.*

Let's find out how it makes up its mind, starting with a sentence it gets right: she was happy.

*The score node lights up. A scale shows how each point doubles the odds: 1 to 1, 2 to 1, 4 to 1, 8 to 1. The bars settle at 89%.*

Its whole opinion is one number, a score for "smiled". At zero, both words are equally likely, and every point up doubles the odds of "smiled", while every point down halves them. For "happy" the score is three, so it's eight to one that she smiled.

*The sentence changes to "not happy". The lamp for "not" goes on, and dots of light climb its wires.*

Now let's make it "not happy". Down here, a lamp lights up for the "not", and sends a one up its wires.

*The sum is written out beside the first node.*

This node multiplies whatever comes in by the number on the wire, and adds it all up, which is called a weighted sum. Here that makes one.

*Light climbs the ×−4 wire, the score falls from 3 to −1, and "frowned" wins. Tick.*

The next wire says minus four, so the score drops from three to minus one, and she frowns, which is right again.

*The same with "unhappy". Then both lamps go on, and the nodes above them wait.*

The other lamp is for "un", and by itself it does exactly the same. So what will happen if both of them light up? **[pause]**

*The first node shows 2, and the score falls by eight.*

This node now counts two, so the score falls by eight, as if two negatives were twice as sad as one.

*The second node: 1 + 1 − 1 = 1.*

But there's a second node, which is there to notice when both lamps are lit. It adds them up and then takes away one, so it needs both of them to get above zero.

*Its wire lifts the score to −2. The bars show 20% and 80%.*

Its wire says three, so it pulls the score back up, but only as far as minus two. That's one to four, and there's our twenty percent.

*The whole network with its wrong guess.*

So the network has the right idea, and just doesn't say it loudly enough.

*All nine pills light up in turn, the +0 among them.*

And that's all nine numbers: six on the wires, and one that each node adds at the end, which happens to be zero for the first. They're all called weights, and I picked them by hand.

---

## 3 · The fold

*Back to "happy", with a question mark in the second node. 0 + 0 − 1 = −1, then 3 × −1 + 3 = 0, and the bars fall to an even chance.*

But something doesn't add up. When she was happy, no lamp was lit, and yet the second node still takes away one. That makes minus one, and three times that should have pulled a perfectly good score down to zero.

*A small graph of the rule: what the node adds up to, and what it passes on. The −1 becomes a 0, and the score is 3 again.*

It doesn't, because these two nodes follow one more rule. Below zero, they keep quiet, and pass on a plain zero.

*The bend in the graph is straightened out. "All four right?" gets a cross.*

That looks like a patch, but without it no choice of weights would get all four sentences right.

*The four sentences at the corners of a square, a sheet over them, and arrows for the two that must be high and the two that must be low.*

To see why, put the four at the corners of a square, and hang a sheet over them, so that its height is the score. We need "happy" and "not unhappy" to be high, and the other two to be low.

*The sheet tilts and lifts through several positions. Ticks and crosses change at the corners, and there is always at least one cross.*

If all you ever do is multiply and add, the sheet stays flat. You can tilt it and lift it any way you like, but can you get two opposite corners up while the other two stay down? **[pause]**

*A line between the two high corners and one between the two low ones. Their midpoints are above each other, far apart. Then more flat sheets fall onto the first, and it stays flat.*

You can't, and it's the middle that gives it away. It's halfway between the two high corners, so it has to be high, but it's also halfway between the two low ones, so it has to be low. More rows of nodes, or layers, wouldn't help, because flat sheets only add up to another flat sheet.

*The sheet folds, and the far corner rises. "rectified linear unit (ReLU)", then "the bend".*

But a node that can keep quiet leaves three of the corners alone, and pulls up only the fourth, and that puts a fold in the sheet. The rule is called a rectified linear unit, and I'll call it the bend.

*Four ticks.*

So the right weights do exist. How do we find them?

---

## 4 · Three suspects

*"Not unhappy" again, with its 2.3 bits. Gold rings land on the ×−4, the ×3, and a ×1 at the bottom.*

Back to the sentence it got wrong, and to three suspects: the minus four, the three on the wire next to it, and this little one down at the bottom.

*"Which helps most?"*

Suppose you may turn just one of them, by the same tiny amount, in whichever direction helps. Which would do the most good? **[pause]**

*The ×−4 is turned to −3.99.*

I would have accused the minus four, because it dragged the score down. So let's turn it up by a hundredth, and run the sentence again.

*The score goes to −1.98 and the surprise from 2.322 to 2.306. A red tag: −1.6.*

There's a two coming up that wire, so the score rises by two hundredths, and the surprise falls by sixteen thousandths. That's one point six times as much as we turned.

*The curve of surprise against this one number, with a ball on it and the slope drawn as a line.*

If you draw the surprise for every value of this one number, that's how steep the curve is where we're standing. It's called the slope, or the gradient, but I'm going to call it blame.

*The two signs, and what each of them means.*

A minus, as we have here, means that turning the number up would help, and a plus means that it would make things worse.

*The field of many weights, tested one at a time ("illustration").*

We could test the other two in the same way. But every test means running the whole network again, so for a million weights that's a million runs, and all you get for it is one tiny improvement.

*A calendar fills up, day by day, for almost four months.*

Even if a run takes only a thousandth of a second, ten thousand improvements would take you almost four months.

---

## 5 · Down

*Two steps side by side: the score up by 0.02, the surprise down by 0.016. The share that went to "frowned" lights up: 80%.*

So let's get more out of the one test we've done. The score went up by two hundredths, and the surprise came down by eight tenths of that, which is exactly the share that went to the wrong word.

*The tag −0.8 lands on the score, and a white arrow comes down to it from the bricks.*

So the blame on the score itself is minus nought point eight. And since everything down here can only reach the surprise through the score, we can work this out once, and pass it down.

*Light pours down the ×−4 wire and comes out four times as wide. Tag: +3.2.*

Take the first node. Whenever it goes up, the score drops four times as far, which is the last thing we want. So this node is too loud, and its blame is four times as large, with the sign flipped: plus three point two.

*The same down the ×3 wire: −2.4.*

The second node pulls the score up, three times as far, so it gets minus two point four. That one should have been louder.

*Closer in: the 2 coming up the wire and the −0.8 above it. The tag −1.6 matches the test.*

What about the weights? The minus four is multiplied by the signal coming up its wire, which is two, so its blame is the blame from above, times two. That's minus one point six, just as our test said, but without running anything.

*The ×3 gets −0.8.*

The three only has a one coming up its wire, so it gets minus nought point eight.

*The small ×1 at the bottom, with the +3.2 above it, the 1 below it, and a question mark.*

That leaves the little one at the bottom. The blame on the node above it is plus three point two, and the signal coming up from the lamp is a one. So what's the blame on the number in between? **[pause]**

*The question mark turns into +3.2.*

It's three point two, twice as much as the minus four.

*Two turns compared: ×−4, then ×2. ×1, then ×4. The gold ring lands on the little one.*

If you turn the minus four, the change gets doubled, because there's a two coming up its wire. But if you turn this one, the change gets multiplied by four on its way to the score. So the number that looked the most innocent was the most to blame.

*The tags of the two others that feed the first node, then all the rest.*

It's a tie, in fact, with the two others that feed the same node, the weight on the wire from "un", and even the zero.

---

## 6 · The rule, and the price

*The whole network with its tags. Then one node, close up: blame from above, local slope, blame handed down.*

So every part of the network follows the same rule. Take the blame from above, multiply it by your own local slope, which is how strongly you pass a nudge on, and hand it down.

*The node on the flat side of its bend. A nudge comes up and nothing leaves. The light coming down stops at the node.*

That also tells you where blame stops. When she was happy, the second node was below zero, so it kept quiet. Nudge it a little from below, and it's still quiet, so nothing changes further up. Its slope is zero, and no blame gets through.

*Two arrows meet at the lamp for "not": +3.2 and −2.4 make +0.8.*

And where two wires meet, as they do at the word "not", you add up what comes down both. We can't change that word, but remember that the blame got this far.

*"The chain rule", then "backpropagation", while blame runs down the network layer by layer.*

In calculus, that's the chain rule. Working through it from the top down, so that nothing is worked out twice, is called backpropagation.

*Up: one multiplication per wire. Down: two. A wave runs up the large field, and then down ("illustration").*

And look what it costs. On the way up, every wire multiplies once, and on the way down it multiplies twice, to pass the blame on and to find its own share. So you get every answer at once, for about the price of two more runs, however big the network is.

*The calendar collapses into half a minute.*

Those four months have just become half a minute.

---

## 7 · The valley

*All the tags are in place, and the guess is still 20%.*

People often say that backpropagation is how a network learns. But ours has all nine answers now, and it still says "frowned", because nobody has turned anything.

*Small gold arrowheads show which way each number will go. The nine turn, light climbs, and "smiled" grows to 95%. A tick.*

So let's turn every weight against its blame, by a tenth of it. And "smiled" goes from twenty percent to ninety-five. Are we done?

*A table with all four sentences: "not happy" and "unhappy" have crosses at 90%.*

Well, now it's also ninety percent sure that she smiles when she's unhappy, because we only asked one sentence who was to blame.

*The curve again. The ball rolls down towards zero and comes back. Two sentences pull the other way, and the curve bends up into a valley.*

You can see that on our curve. As far as this sentence is concerned, the minus four should go up for ever. But the sentences with a single negative pull the other way, and if you average over all four, you get a valley.

*The slope, a step, a new slope, a shorter step, down to the bottom.*

So we average the blame as well, take a small step, and work out the blame again, because the slope has changed. That way we roll downhill, until there's hardly any slope left.

*The sheet with four corners, and a step counter. At step 12 the far corner crosses zero. At 200 all four are right.*

Now let's do it with all nine weights at once, two hundred times. Watch the corner that was wrong.

*The trained network. The little one went from ×1 to ×1.23.*

All four are right. And the little one at the bottom, the one we wanted to turn down, has ended up slightly higher, because the other sentences had a say as well.

*"Two separate jobs", on the valley. Which way: backpropagation. How far: the optimiser. The ball overshoots once and comes back.*

So learning is really two separate jobs. Backpropagation finds out which way is downhill, and something else, called the optimiser, decides how far to go.

---

## 8 · A whisper

*Light pours down one wire and gets four times as wide.*

There's one thing that should worry you, though. On a single wire, our blame got four times louder. So what happens if it has to go through a lot of them?

*Ten nodes in a column, each with a slope of ½ ("illustration"). The light enters at the top and narrows. A question mark at the bottom.*

Here are ten nodes in a row, each with a local slope of a half, so it only hands down half of what it gets. How much of the blame arrives at the bottom? **[pause]**

*"About 1/1000", "a whisper".*

About a thousandth. The weights down there hear only a whisper, and they hardly learn anything.

*The same with 2s: the light swells until it fills the picture. "About × 1000", "a shout".*

With a slope of two instead, it arrives as a shout, a thousand times too loud. In a few videos, that's going to get us into real trouble.

*The strip of tiles from the start, now with the trained network's guess. Then the field, and blame running down it ("illustration").*

So that's how a network finds out who's to blame. It makes a guess, measures its surprise, and passes the blame down, wire by wire, until every number has its share.

*The two lamps show 1, then 0. Then one tile, "ferret", over a lamp with a question mark. End card: Next: Words as Directions.*

But I made it easy for this one, by turning two questions into ones and zeros. A real model gets words, so what number is a ferret?

---

## For the video description

- **Look back:** in 1.1, what does a player pay when the letter that comes is one it gave a chance of one in four?
- **Pause and check:** nudge the first node's constant from 0 to 0.01. What should happen to the surprise? (Its blame is +3.2, so it rises by about 0.032 bits.)
- **Try it:** write a 60-line automatic differentiator, and train it on two interleaved spirals. Our network, with every blame checked by nudging, is in the repository.
- **Fine print:** the question about the three suspects is about equally small turns, for this one sentence. Real networks usually turn scores into probabilities with powers of *e*, not powers of two, which only rescales the numbers. The valley shows one of the nine numbers with the other eight held still. The first node's constant is zero, and it counts as one of the nine. A network without a middle layer is what statisticians call logistic regression.
- **Where it comes from:** the paper that made the method famous came out in 1986, but its authors weren't the first to go backwards. In 1970, a Finnish student, Seppo Linnainmaa, described it in his master's thesis, as a way of tracing rounding errors, with no neural networks in it. Engineers used close relatives of it in the 1960s. Paul Werbos proposed it for neural networks in 1981, and around 1985 Yann LeCun, David Parker, and the authors of the 1986 paper each found it again.
- **Sources:** Rumelhart, Hinton & Williams, [*Learning representations by back-propagating errors*](https://www.nature.com/articles/323533a0) (1986) · Baydin et al., *Automatic Differentiation in Machine Learning: a Survey*, [arXiv:1502.05767](https://arxiv.org/abs/1502.05767) · Goodfellow, Bengio & Courville, [*Deep Learning*, chapter 6](https://www.deeplearningbook.org/contents/mlp.html) · Karpathy, [micrograd](https://github.com/karpathy/micrograd)
- **Another view of the same idea:** 3Blue1Brown, [*Neural networks*](https://www.3blue1brown.com/topics/neural-networks)
