# 1.2 · Passing the Blame: Neural Networks and Backpropagation

- **New version, draft 1, before the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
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

*Within half a second: tiles on a strip,* She was not un|happy . So she, *and an empty tile that blinks.*

She was not unhappy, so she... What comes next? I'd go for "smiled", because the two negatives more or less cancel out.

*Two bars grow above the empty tile: smiled 20%, frowned 80%. "frowned" drops into the tile, "smiled" pushes it out, and gold bricks fall beside them: two, and a third of another.*

This little machine gave "frowned" eighty percent, and only twenty to the word that really came next, so it pays with more than two bricks of surprise.

*The strip slides down and the network lights up above it, wire by wire. The nine pills come last, large and easy to read:* ×1 ×1 ×1 ×1 +0 −1 ×−4 ×3 +3.

It's not a counting machine, like the one in the last video, but a neural network, and everything it believes comes from the nine numbers you can see here. So some of them must be to blame.

*A gold ring wanders from pill to pill and doesn't settle.*

If you could turn just one of these numbers, up or down by a tiny amount, which one would help the most?

**[pause, three seconds]**

*The camera pulls back. The network becomes one bright knot in a field of a million points. "1,000,000 weights", "illustration". A wave of light falls through all of them.*

Hold on to your answer, because we can work this out exactly, and it may not be the one you picked. The same method trains the large language models, with billions of numbers instead of nine.

*Title.*

## 2 · Nine numbers

*Back in the network. The words "not" and "un" light up in the sentence, and their lamps switch on: 1 and 1.*

Let's follow the sentence through and see what these numbers do. The network only checks whether there's a "not" and whether there's an "un", and here it finds both, so two ones go in at the bottom.

*Dots climb the two wires to the first node, through ×1 and ×1. The node fills to 2. At the side: 1 × 1 + 1 × 1 = 2. The other three sentences flick past: 0, 1, 1.*

The first node takes each of those signals, multiplies it by the number on its wire, and adds up the results. That's called a weighted sum, and the numbers are the weights. With both of them set to one, all this node really does is count the negatives, and here it gets two.

*Dots to the second node. The constant −1 slides in from its stub. 1 + 1 − 1 = 1.*

The second node does the same, but then it adds a constant, minus one, so it only speaks up when both are there. For our sentence it gets a one.

*A scale from −6 to 4 beside the network. A marker starts at 3, drops by 4 × 2 to −5, and climbs by 3 to −2.*

At the top, the two are combined into a score for "smiled", which starts at three, loses four for every point from the first node, and wins back three for every point from the second. That leaves us at minus two.

*The marker returns to 0, bars level. Each step down halves the odds: 1 to 1, 1 to 2, 1 to 4. The bars land on 20% and 80%.*

And to turn a score into a probability, we say that at zero both words are equally likely, and that every point up doubles the odds of "smiled", while every point down halves them. Two points down makes it one against four, and that's our twenty percent.

*The sentence changes: happy, not happy, unhappy, not unhappy. The lamps, the signals and the bars respond each time. Three ticks, one red cross.*

I chose all nine numbers by hand, and they get "happy", "unhappy" and "not happy" right. The network just treats every negative as bad news.

## 3 · Can it be done at all?

*The network shrinks into a corner. A square in perspective, "not" along one edge, "un" along the other, the four sentences on posts. A softly lit sheet settles on the posts.*

Could a machine this small ever get all four right? Let's put the sentences at the corners of a square, and hang a sheet over them whose height is the score. We need "happy" and "not unhappy" to be high, and the other two to be low.

*The sheet tilts one way, then the other. Two arrows up and two down at the corners. At least one corner is always red.*

If all a network ever does is multiply and add, that sheet is flat. You can tilt it and lift it any way you like, but can you get two opposite corners up while the other two stay down?

**[pause, three seconds]**

*A pin through the centre. One diagonal is drawn, and its midpoint is marked on the pin, high. Then the other, marked low. The two marks pull at the sheet, and it goes limp and level.*

You can't, and it's the middle that gives it away. The centre of a flat sheet is halfway between the two high corners, so it has to be high, but it's also halfway between the two low ones, so it has to be low. More layers of nodes wouldn't help, because flat sheets only add up to another flat sheet.

*The network comes back beside the sheet. The bend symbol, a flat line that turns a corner, pops onto the two middle nodes. "rectified linear unit (ReLU)", then "the bend" in gold.*

But I've left something out. When a node in the middle ends up below zero, it passes on a plain zero instead. That's called a rectified linear unit, and I'll call it the bend, because of what it does to the sheet.

*The sheet creases along the diagonal with a line of light. The far corner swings up through zero by itself, and the other three stay where they are. Then it sinks back to our network's height, and the crease stays.*

The second node now stays silent for three of our sentences, so it can lift the fourth corner and leave the others alone, and the sheet gets a fold. So the right numbers do exist, and we only have to find them.

## 4 · One nudge

*The network, full size, our sentence, all signals in place. The gold ring returns and settles on* ×−4.

Let's go back to the suspects. The minus four looks guilty, because it dragged the score down, so let's turn it up by a hundredth and run the sentence again.

*The pill ticks to −3.99. Dots climb. The score goes from −2 to −1.98. A magnifying lens on the top brick: 2.322 becomes 2.306.*

The score comes up by two hundredths, and the surprise goes down by sixteen thousandths, which is one point six for every unit of nudge.

*The lens widens into a chart: "this weight" along the bottom, "surprise" upwards. A long curve falls from left to right, with a white ball on it at −4. A short gold line lies along the curve under the ball. Tag: −1.6.*

If you draw the surprise against this one number, that's how steep the curve is where we're standing. The usual words are slope or gradient, but I'm going to call it blame. Its size says how much this number matters, and its sign says which way is downhill. A plus means that raising the number makes things worse, and a minus, as we have here, means that raising it would help.

*The other eight pills turn gold one after another. Dots climb from each. Every path runs through the score, and that last stretch grows brighter with each repeat.*

You could do that eight more times and have your answer. But whichever number we touch, the change goes up through the score, so why not work out that last stretch once, and start there?

## 5 · Passing it down

*The pills go quiet. Bricks and score stay lit. The first blame arrow comes down from the bricks, with its band of light. Tag: −0.8. The 80% bar flashes with it.*

So we nudge the score itself. For every unit it goes up, the surprise falls by nought point eight, which is exactly the eighty percent that went to the wrong word. The score now carries a blame of minus nought point eight, and it can pass that down.

*The camera moves in on the wire to the first node, pill ×−4. A nudge up in the node, and one four times as large, downwards, in the score. Then −4 × −0.8 = +3.2, and the band of light grows four times as wide on its way down.*

The first node is wired to the score with a minus four, so whenever it goes up a little, the score goes down four times as much. That's the local slope, and we multiply by it. Minus four times minus nought point eight is plus three point two, so this node is too loud.

*The other wire, ×3, and an empty tag waiting on the second node.*

The second node is wired in with a three, so what's its blame?

**[pause, three seconds]**

*"3 × −0.8 = −2.4" fills the tag.*

It's minus two point four. This is the node that noticed both negatives, and it should have been louder.

*One wire, large: a signal of 2 at the bottom, the pill ×−4, the product at the top. The pill twitches, and the product moves twice as far. Then 2 × −0.8 = −1.6 and the tag lands. The tag from section 4 slides in beside it: the same.*

And the weights themselves? A weight gets multiplied by the signal that comes up its wire, so if that signal is a two, any change to the weight counts double. So the blame on a weight is the blame arriving at the end of its wire, times the signal that came through it. For the minus four, that's minus nought point eight times two, or minus one point six, just as we found by nudging.

*Tags rain onto the lower wires: three of +3.2 on the left, three of −2.4 on the right, −0.8 on the ×3 and the +3. The stub of each constant shows a small lamp that is always 1. Nine tags. The three on the left grow and glow.*

At the bottom, all the signals are one, so the blame lands there unchanged, and that answers my question. The minus four isn't the one to turn. It's a tie between the three numbers down here that feed the first node, because whatever they do gets multiplied by four on its way up. Turning one of them down a little helps twice as much as the same turn to our main suspect.

*One node, enlarged, everything else dark. Blame comes in from above, meets the number written inside, and the product leaves below. "blame below = local slope × blame above". The bend opens and shuts like a gate, and the light goes through or stops. Then the lamp "not": +3.2 and −2.4 run together into +0.8.*

So each part takes the blame from above, multiplies it by its own local slope, and hands it on. A bend that's open lets it straight through, and one that's shut has a slope of zero, so there it stops. And where two wires meet, as they do at the word "not", you add. We can't change that word, but remember that the blame got this far.

*The whole network, the wave running down it once more. "the chain rule", then "backpropagation" in gold.*

In calculus, that's the chain rule, and working through it from the top down, so that nothing is worked out twice, is called backpropagation.

## 6 · A million of them

*One wire. Light goes up through the pill, once. An arrow comes down and splits: one part travels on, one part lights up the pill.*

For nine numbers this only saves us a few runs, so let's try a million. On the way up, every wire does one multiplication, and on the way down it does two, one to pass the blame on and one to work out its own share. So the trip down costs about as much as two more runs, however big the network is, and you get every answer at once.

*Two fields of a million points. Left, "nudging": one spark crawls along the first row. Right, "passing the blame": one sweep up, one wave down, done. Then a clock hand makes half a turn on the right, while on the left a calendar fills with days. "illustration: one run = 1 millisecond, 10,000 steps".*

Nudging needs a million runs. If a run takes a thousandth of a second, then improving the network ten thousand times takes half a minute by passing the blame, and almost four months by nudging.

## 7 · Rolling downhill

*The small network with all nine tags. The bars above still say "frowned 80%". The ball sits on its curve and hasn't moved.*

You'll often hear that backpropagation is how a network learns. But ours has all nine answers now, and it still says "frowned", because we haven't changed anything yet. We have to take a step downhill, so let's move every number against its blame, by a tenth of it.

*Nine small arrows, opposite to the tags. The pills tick to 0.68, 1.24, −3.84, 3.08 and so on. The bars swing over: smiled 95%.*

In one step, "smiled" goes from twenty percent to ninety-five, so are we done?

**[pause, two seconds]**

*The other sentences return. Not happy: smiled 90%. Unhappy: smiled 90%. Two red crosses.*

Well, now it's ninety percent sure that she smiles when she's unhappy, because we only asked one sentence who was to blame.

*The curve of section 4. The ball rolls and rolls to the right, and the ground keeps falling. Then the curves of the other three sentences slide in and are averaged with it, and the ground rises on the right into a valley.*

You can see it on our curve. For this one sentence, the minus four should go up for ever. But two of the others pull the other way, and if we average the surprise over all four, the curve turns into a valley.

*The ball goes down the valley in steps, with a dot for each, shorter and shorter, until it lies at the bottom. A new gold slope line at every dot.*

So we average their blame, take a small step, work out the blame again, because the slope has changed, and roll downhill until the ground is level.

*The sheet fills the frame, a counter beside it. For twelve steps the far corner climbs slowly to zero, and its tick lands. Then the counter runs to 200, and the corner swings high.*

Now let's do that with all nine numbers at once, two hundred times. Watch the corner that was wrong.

**[pause, four seconds]**

Now all four are right, and nobody had to choose which numbers to change.

*Two panels: "Which way?" with the blame arrows, "How far?" with a slider.*

So learning takes two separate jobs. Backpropagation finds out which way is downhill, and something else, called the optimiser, decides how far to go.

## 8 · A whisper, or a shout

*The small network, and the band of light widening through the ×−4. Then the wire is copied on downwards, until there's a tall column of ten nodes.*

One thing should worry you a little, though. We saw the blame get four times louder on a single wire, so what if it has to go through a lot of them?

*Each node reads ½. A bright band enters at the top. A question mark at the bottom. "illustration".*

Here are ten nodes in a row, each with a local slope of a half. How much of the blame gets to the bottom?

**[pause, three seconds]**

*The band halves at each node, until it's a hair. "about 1/1,000". Then the slopes turn to 2, and the band doubles at each node, until it floods the frame. "about 1,000×".*

It's about a thousandth, so the weights down there hear only a whisper, and hardly learn anything. If every slope is two instead, the blame arrives as a shout, a thousand times too loud. In a few videos, that's going to get us into real trouble.

*The opening strip and the network. The bars, now trained, say "smiled 90%". "smiled" drops into the tile and stays. The blame runs down once more, to the three pills on the left.*

So that's how a network finds out which of its numbers to change. It guesses, measures its surprise, and passes the blame down, wire by wire, until every number has its share.

*The two lamps, 1 and 1, go out. One tile, "ferret", and beside it a lamp with a question mark.*

But I made it easy for this one by turning two yes-or-no questions into ones and zeros. A real model gets words, so what number is a ferret?

*End card: "Next: Words as Directions".*

---

## For the video description

- **Look back:** in 1.1, what does a player pay when the letter that comes is one it gave a chance of one in four?
- **Pause and check:** nudge the first node's constant from 0 to 0.01. What should happen to the surprise? (Its blame is +3.2, so it rises by about 0.032 bits.)
- **Try it:** write a 60-line automatic differentiator, and train it on two interleaved spirals. Our network, with every blame checked by nudging, is in the repository.
- **Fine print:** the question at the start is about equally small turns, for this one sentence. Real networks usually turn scores into probabilities with powers of *e*, not powers of two, which only rescales the numbers. The valley shows one of the nine numbers with the other eight held still. The first node's constant is zero, and it counts as one of the nine. A network without a middle layer is what statisticians call logistic regression. 
- **Where it comes from:** the paper that made the method famous, in 1986, used the word for the whole way of learning ("a new learning procedure, back-propagation"), and today it means only the blame. Its authors weren't the first to go backwards. In 1970, a Finnish student, Seppo Linnainmaa, described it in his master's thesis, as a way of tracing rounding errors. Engineers used close relatives of it in the 1960s, and others found it again before 1986, among them Paul Werbos.
- **Sources:** Rumelhart, Hinton & Williams, [*Learning representations by back-propagating errors*](https://www.nature.com/articles/323533a0) (1986) · Baydin et al., *Automatic Differentiation in Machine Learning: a Survey*, [arXiv:1502.05767](https://arxiv.org/abs/1502.05767) · Goodfellow, Bengio & Courville, [*Deep Learning*, chapter 6](https://www.deeplearningbook.org/contents/mlp.html) · Karpathy, [micrograd](https://github.com/karpathy/micrograd)
- **Another view of the same idea:** 3Blue1Brown, [*Neural networks*](https://www.3blue1brown.com/topics/neural-networks) · Welch Labs, on backpropagation
