# 1.2 · Passing the Blame: Neural Networks and Backpropagation

**Draft 2, after audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
Every number about the small network is computed in [`experiments/nine_weights.py`](experiments/nine_weights.py) and stored in [`data/`](data). Everything else is sourced in [`FACTS.md`](FACTS.md).

**The stage, used from section 2 to the end.** One network, drawn from the bottom up, so that values rise and blame comes down.
- *Bottom:* the sentence as a strip of tiles. The tiles "not" and "un" are the two inputs, and each lights a round lamp showing 1 or 0.
- *Middle:* two large nodes, "first" and "second". *Above them:* one node, "score". *Top:* the surprise, as the gold bricks from 1.1. One brick is one bit, and partial bricks are allowed.
- *Weights* sit in small pills on the wires. The three constants hang beside their nodes on short stubs. Nine pills in all.
- *Values* are numbers inside the nodes, carried up by dots of white light. *Blame* is a thin white arrow pointing down, with its number in a small red-edged tag. Apart from the bricks, gold marks only what the voice is talking about.
- The network fills the left two thirds of the frame. The right third holds the two bars, "smiled" and "frowned", and one line of arithmetic at a time, never more.

---

## 1 · The wrong word

*Tiles slide in on a strip, one per word: "She was not unhappy. So she", then an empty tile with a blinking edge. The "un" is its own small tile, joined to "happy".*

She was not unhappy. So she…

What's the next word? She smiled, probably. Or at least, she didn't frown.

*Two bars grow above the empty tile. "smiled" 20%. "frowned" 80%, and "frowned" drops into the tile. Gold bricks of surprise stack up beside them, one per bit: two whole ones and a third of another.*

Last time, we ended with a neural network: a box of dials, and no idea which ones to turn. Here's a very small one. Numbers go in, get multiplied and added, and a guess comes out. This one gives "frowned" eighty per cent.

But the real next word was "smiled". A nasty surprise, and somewhere inside, some number is to blame.

*Close on a field of points, about forty across, each one a dial. The camera pulls back, and back, until a million of them are one shimmering texture. The stack glows above. "1,000,000 dials", "illustration".*

Now imagine a larger network, with a million adjustable numbers inside. All of them had a hand in that prediction. Which ones should change, and which way?

*An oversized gold spark lands on the first point. A pulse runs up to the stack, which twitches. A counter ticks: 1 run. The next point. 2 runs. Then faster, the spark crawling along the first row, while the rest of the field waits in the dark.*

You could nudge one, run the whole thing again, and see whether the surprise went down. Then the next one. That's a million runs, to improve the network once.

**[pause]**

*The crawl stops. From the stack, a wave of short downward strokes falls through the field, and every point it passes lights up, some bright, some dim.*

Or you could do this. Every answer at once, for about the price of two more runs.

*Title.*

## 2 · Nine numbers

*The field shrinks to the small network, drawn wire by wire as each part is named. The four pieces of the sentence sit below it.*

To see how, let's build a network small enough to hold in your head.

It looks for two things. Is there a "not"? And is there an "un"? One for yes, zero for no. In our sentence, both are there.

*Both lamps light: 1 and 1. Dots of light climb the wires to the first node. The pills read ×1 and ×1. The node fills to 2.*

This node takes both numbers, multiplies each by a weight, and adds them up. A weighted sum. The weights are one and one, so it gets two. It's counting the negatives.

*Light climbs to the second node. 1 + 1, then the constant on its stub, −1, slides in. The node shows 1.*

The second node does the same, but it also adds a constant: minus one. So it gets one. With a single negative it would get zero. This node only speaks up when both are there.

*A vertical scale on the right, from −6 to 4. A marker starts at 3, drops by 4 × 2 to −5, then climbs by 3 × 1 to −2.*

And at the top, a score for "smiled". It starts at three. It loses four for each point from the first node, and wins back three for each point from the second. Three, minus eight, plus three. Minus two.

*The two bars start level. Each step down the scale halves the odds: "1 to 1", "1 to 2", "1 to 4". They settle at 20% and 80%.*

Now turn the score into a probability. At zero, the two words are equally likely. Each point up doubles the odds of "smiled", and each point down halves them. Minus two means one to four against. Twenty per cent.

*Bricks stack up: one, two, and about a third. Label: "surprise 2.3 bits".*

Last time, we measured a wrong guess by its surprise, in bits. Giving the right word twenty per cent costs two point three bits. That's our loss.

*The nine pills lift off for a moment, line up in a row, are counted, and fly back.*

Two numbers in, one guess out, and nine numbers that decide everything in between. Six on the wires, and three constants. These are the dials, and their usual name is weights. I picked them by hand, to keep the arithmetic easy.

*The sentence changes four times: "happy", "not happy", "unhappy", "not unhappy". The bars respond each time: smiled 89%, frowned 67%, frowned 67%, frowned 80%. Three quiet ticks, one red cross.*

And they're not bad. "Happy": she smiles. "Not happy": she frowns. "Unhappy": the same. It treats negatives as trouble. It just doesn't know that two of them cancel.

## 3 · Why the bend matters

*The two middle nodes are ringed in gold and joined by a dashed line: a layer. The bend symbol on each one pulses.*

A row of nodes like this is called a layer. And before we hand out blame, there's one small part I skipped. After adding up, each of these two nodes applies a rule. If the total is below zero, pass on zero. Otherwise, leave it alone.

*The rule as a line: flat, then a corner, then rising. "rectified linear unit (ReLU)" beside it, then "the bend" in gold.*

Its proper name is a rectified linear unit, or ReLU. I'll call it the bend. It looks like a detail. But without it, this network could never get all four sentences right. No choice of weights would do.

*The network makes way. A square floor in perspective, "not" along one edge, "un" along the other. The four sentences stand on posts at the corners. A solid, softly shaded sheet hangs across the posts, its height the score. The floor is the level zero.*

Here's why. Put the four sentences at the corners of a square. Above it, a sheet, and its height is the score. High means "smiled". Low means "frowned".

Without the bend, all the network can do is multiply and add. That can tilt the sheet, or raise it, but it always stays flat. That's a linear model. If you've ever used logistic regression, this is exactly that. The layer in the middle, with its bends, is what's new.

*Two opposite corners, "happy" and "not unhappy", get upward arrows. The other two get downward arrows. The sheet tilts one way, then the other, always failing at least one corner.*

We need these two opposite corners up, and the other two down. Can you tilt a flat sheet to do that? **[pause, three seconds]**

*A vertical pin through the middle of the square. The diagonal between the two high corners is drawn on the sheet and its midpoint lies on the pin, above zero. Then the other diagonal: its midpoint lies on the same pin, below zero. The two marks can't meet.*

You can't. The middle of a flat sheet is halfway between both pairs of opposite corners. One pair says the middle is high. The other pair says it's low.

*The sheet settles level. All four pairs of bars at fifty-fifty. One gold brick each, "1 bit".*

The best it can do over all four is shrug. Fifty-fifty, every time. One full bit of surprise.

*More flat sheets slide in from above and are added on, each tilted differently. The total tilts, and stays flat. A small line of algebra underneath: 3 × (2x + 1) + 4 = 6x + 7.*

And more layers don't help. Add flat sheets, stretch them, stack a hundred of them, and you still have one flat sheet.

*The bend symbol drops onto the sheet, and the sheet folds along the diagonal between "not happy" and "unhappy", with a soft crease of light. The far corner lifts through zero.*

But put in one fold, and that corner can lift by itself. That's what the bend is for. Every node in the middle can add a crease, and with enough creases you can fold very complicated shapes.

*The far corner sinks back below zero, to its height in our network. The crease stays visible.*

Our network already has its crease. It's in the right place, and it isn't strong enough yet. Nine weights. Which ones do we change?

## 4 · One nudge

*The stage again. The "not unhappy" sentence, all values in place. The pill on the wire from the second node to the score, ×3, turns gold.*

Start with one. This weight says how loudly the second node is heard. It's three. Make it a tiny bit bigger, by a hundredth, and run the network again.

*3 becomes 3.01. A dot of light climbs. The score moves from −2 to −1.99. The top brick shrinks by a hair, and a magnifying lens shows its edge: 2.322, then 2.314.*

The surprise falls by about eight thousandths. So per unit of nudge, it falls by point eight.

*Beside the network, a tiny piece of curve seen through the same lens, so close that it looks straight. Its steepness: −0.8. It becomes the red-edged tag on the pill.*

That ratio is called a slope, or a gradient. It's how fast the loss moves when this number moves. I'll also call it blame. Plus means raising this number makes things worse. Minus means raising it would help. And the size says how much it matters.

*Eight more pills turn gold one after another. Each time, dots climb from that pill to the stack. Every one of the nine paths runs through the score, and that last stretch grows brighter with each repeat.*

To get all nine, you could nudge nine times and run it nine times. But watch the paths. Every nudge ends up going through the score, and every time, we work out that last stretch again.

So let's work it out once, and start there.

## 5 · Passing it down

*All pills go quiet. The stack and the score remain lit. The first blame arrow comes down from the stack to the score. Tag: −0.8.*

Nudge the score itself, just a little. The surprise falls, by point eight for each unit. With this way of scoring, that number has a lovely meaning. It's the eighty per cent that went to the wrong word. If the network had been certain and right, there'd be no blame to pass.

So the score holds a blame of minus point eight. And now it passes it down.

*The wire to the first node, its pill ×−4 in gold. A short arrow up: "+1 here, −4 there".*

The first node is wired in with a weight of minus four. Whatever that node does, the score does minus four times as much. That's the local slope. So its blame is minus four, times minus point eight.

*The line of arithmetic at the side: −4 × −0.8 = +3.2. The tag lands on the first node.*

Plus three point two. This node is too loud.

*The other wire, ×3, with an empty tag waiting on the second node. After the pause, "3 × −0.8 = −2.4" fills it.*

The second is wired in with a three. So what's its blame? **[pause, three seconds]** Three, times minus point eight. Minus two point four. This is the node that noticed both negatives, and it should have been louder.

*The arithmetic clears. The network with three tags. The two small bend symbols open like gates.*

Next, the bend. If it's open, the slope is one, and blame goes straight through. If it's shut, the slope is zero, and the blame stops there. A node that said nothing passes no blame on. Here, both are open.

*Now the pills. One wire is enlarged at the side: a value at the bottom, a weight in the middle, a product at the top. Nudging the weight by 1 moves the product by the value.*

And the weights themselves? A weight gets multiplied by whatever value comes up its wire, so its local slope is that value. Blame from above, times the value from below. The first node sent up a value of two. So the blame on its weight is two, times minus point eight. Minus one point six.

*Tags drop onto the pills in groups. Upper wires: 2 × −0.8 = −1.6 and 1 × −0.8 = −0.8. The constant: −0.8. Then the lower wires, where every value is 1: three tags of +3.2 on the left, three of −2.4 on the right.*

Down here, both inputs are one, and a constant behaves as if its input were always one. So the blame arrives unchanged. Three point two for everything feeding the first node. Minus two point four for everything feeding the second. **[pause]**

*Hold. All nine tags in place. "9 answers, 1 trip". Then each pill and its tag lift in turn, and a tick joins a row of nine: "checked by nudging".*

Nine answers, in one trip. And if you check them the slow way, one nudge at a time, they match.

*The camera dives into the score node, with everything else dark. Blame comes in from above. Its own local slope is written inside. The product leaves along the wire. The formula appears beside it: blame below = local slope × blame above, with ∂L/∂x = ∂y/∂x · ∂L/∂y small beneath it.*

Look at how little each node had to know. Its own local slope. The blame arriving from above. Multiply the two, and pass it down. It knows nothing about the sentence, or the rest of the network.

*The camera drops to the "not" lamp, which has two wires. +3.2 arrives along one, −2.4 along the other. They merge into one tag: +0.8.*

One more rule. The word "not" feeds both nodes, so blame reaches it along two wires. It adds them up. Plus point eight.

We can't change the word "not", so nothing happens here today. But remember that blame reached the input.

*The whole network, all tags lit, the wave of arrows running down it once more.*

Multiply on the way down, and add where wires meet. In calculus, that's the chain rule. Here it's just honest bookkeeping. And doing it from the top down is called backpropagation.

## 6 · The price

*One wire, large. Light goes up through the pill: "weight × value". Then an arrow comes down and passes on "weight × blame", and the pill lights up for its own share: "value × blame".*

So what did it cost? On the way up, each wire does one multiplication. On the way down, it does two. One to pass the blame on, and one to work out its own share.

*The million points again, twice, side by side. Left, "nudging": a point of light crawls. Right, "passing the blame": one sweep up, one wave of strokes down, done. Then the two times. "illustration: one run = 1 millisecond".*

That stays true when there are a million wires. One run up, and a trip down that costs about as much as two more. Against a million.

Say a run takes a thousandth of a second. Passing the blame takes three thousandths. Nudging takes nearly seventeen minutes.

*Left, a calendar of almost four months fills day by day. Right, a clock hand makes half a turn.*

And that's for one small improvement. For ten thousand of them, it's thirty seconds, or almost four months.

*Two bars, "runs for one step". As the count of weights climbs to a billion, the left one grows into a wall that runs off the frame. The right one stays a thin gold line.*

The bigger the network, the wider that gap. It's hard to see how anyone could train a large language model without this.

## 7 · Nobody has learned anything yet

*The small network, all nine tags hanging. The bars above still say "frowned 80%".*

You'll often hear that backpropagation is how a network learns. But look. We have all nine answers, and it still says "frowned". Not one weight has moved.

*Each pill gets a small arrow, opposite to its tag. The arrows' length is on a slider marked "step size".*

Blame only points the way. Now we have to take a step. Move every weight a little, against its blame. How far? Let's try a tenth of the blame.

*The slider goes to 0.1. The pills tick to new values: 0.68, 1.24, −3.84, 3.08… The bars flip: smiled 95%.*

"Smiled", from twenty per cent to ninety-five. In one step.

So we're done? **[pause]**

*The other three sentences return. "Not happy": smiled 90%. "Unhappy": smiled 90%. Two red crosses.*

Now it smiles at everything. "She was not happy, so she smiled." We only asked one sentence who was to blame, and we fixed that sentence at the expense of the others.

*One network. The sentence changes four times, and each time blame comes down and leaves a faint tag on one enlarged pill. The four tags slide together into their average, and the pill takes a small step.*

So ask all four. Average their blame, take a small step, and ask again, because the slopes have changed. Two hundred times.

*Everything clears. The sheet fills the frame, with the four sentences at its corners. Three answers are right from the start. The post of the fourth is marked "zero". The first twelve steps are slow: the far corner climbs to zero, a flash, and its tick lands. Then the counter runs on to 200, and the corner swings high above the floor. Hold, in silence.* **[pause]**

And there it is. All four. The fold was in the right place from the start. Now it's strong enough. And we never had to choose which numbers to change. The blame did that.

*Two boxes: "Which way?" with a down-arrow, and "How far?" with the slider.*

So there are two separate jobs. Backpropagation answers: which way, and how steeply, for every weight? How far to go is a different question. That belongs to the optimiser, and it gets its own video.

## 8 · Who gets the credit?

*A lit page, cropped to the lower half: Nature, 9 October 1986, page 533. The title, "Learning representations by back-propagating errors". Then the first line of the abstract is highlighted.*

The mix-up is easy to forgive. In the famous paper from 1986, Rumelhart, Hinton and Williams used the word for the whole thing: "We describe a new learning procedure, back-propagation". Today, it usually means only the blame.

*The page shrinks onto a timeline, and earlier marks light up to its left: 1970, "Seppo Linnainmaa tracks rounding errors"; the 1960s, "control engineering"; 1974, "Werbos"; 1985, "LeCun, Parker". Citation in the corner: Baydin et al. 2018; Goodfellow et al. 2016.*

And they weren't the first. In 1970, a Finnish student, Seppo Linnainmaa, described the method in his master's thesis. He was tracking rounding errors, not neural networks. Engineers had used close relatives of it before him, and others found it again later. What the 1986 paper did was show what it could do: nodes in the middle of a network, finding useful features by themselves.

Blame, it turns out, is easier to trace than credit.

## 9 · A whisper, or a shout

*A new, tall network: a single column of ten nodes, one above the other. Blame enters at the top as a bright band of light.*

There's one thing in this bookkeeping that should make you a little nervous. Going down, we multiply. And then we multiply again.

*Each node's local slope is ½. The band halves in width at each node. By the bottom it's a hair. Label: about 1/1000.*

Suppose there are ten nodes in a row, and each one has a local slope of a half. How much blame reaches the bottom? **[pause]** About a thousandth. The early weights hear a whisper.

*The slopes change to 2. The band doubles at each node, until it fills the frame with white. Label: about 1000×. "illustration" throughout.*

Make those slopes two, and it's a thousand times too loud. Same rule, same ten nodes.

Our little network was far too short for that to matter. But some networks are very long. We'll run into this again.

*Back to the opening strip: "She was not unhappy. So she", the empty tile, the bars at 90% "smiled". The word drops in. Behind it, the field of a million points, and the wave of strokes falling through all of them.*

So that's how a network finds out which of its numbers to change. It makes a guess. It measures the surprise. And it passes the blame down, one wire at a time.

*The lamps "not" and "un", 1 and 1. They go out. One tile, "ferret", with a single lamp beside it that shows only a question mark.*

But we made it easy. We gave it two questions with yes or no answers, and turned those into ones and zeros. A real model gets words. And what number is a ferret?

*End card.*

---

## For the video description

- **Look back:** in 1.1, what was the lowest average surprise a model could hope for, and what stops it from going lower? Which of the two parts of the loss can backpropagation help with?
- **Pause and check:** nudge the first node's constant from 0 to 0.01. What should happen to the surprise? (Its blame is +3.2, so it rises by about 0.032 bits.)
- **Try it:** write a 60-line automatic differentiator, and train it on two interleaved spirals. Our nine-weight network, with every gradient checked by nudging, is in the repository.
- **Fine print:** real networks usually turn scores into probabilities with powers of *e*, not powers of two. That only rescales the numbers. A single node of this kind, with no layer in the middle, is what statisticians call logistic regression.
- **Say it aloud:** ReLU is usually pronounced "REL-oo".
- **Sources:** Rumelhart, Hinton & Williams, [*Learning representations by back-propagating errors*](https://www.nature.com/articles/323533a0) (1986) · Baydin et al., *Automatic Differentiation in Machine Learning: a Survey*, [arXiv:1502.05767](https://arxiv.org/abs/1502.05767) · Goodfellow, Bengio & Courville, [*Deep Learning*, chapter 6](https://www.deeplearningbook.org/contents/mlp.html) · Karpathy, [micrograd](https://github.com/karpathy/micrograd)
- **Another view of the same idea:** 3Blue1Brown, [*Neural networks*](https://www.3blue1brown.com/topics/neural-networks)
