# 2.7 · Keeping the Signal Alive: Initialisation and Normalisation

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- The towers are real random numbers sent through real random tables, by [`experiments/towers.py`](experiments/towers.py), stored in [`data/towers.json`](data/towers.json). Nothing was trained. Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The three towers.** A hundred layers each, side by side. Every layer is one thin glowing strip, bright where many of the 512 numbers lie. So the left tower is a beam that narrows to a thread, the middle one a steady column, and the right one a flare that spreads and dims. Full bell curves sit beside a few floors. They open the video, become one tower in section 4 (the shot to remember), and close it.
- **The factor.** One large pill per tower, like the packer's in 1.7: ×0.9, ×1, ×1.1. Gold when the voice is talking about it.
- **The bell.** Size is always the width of a bell curve, also beside the river.
- **The cloud.** Pale points in space, with a sheet, a ring and a globe. Only in section 3. The camera turns slowly, and all text stays fixed to the screen.
- **The river** of 2.1 and 2.5, the only blue thing, always equally wide. Gold in the water is the word's own copy, what it brought with it at the start.
- **The bead** of 2.1, pale grey, is the normaliser. It's the same bead wherever it sits.

---

## 1 · Three towers

*Within half a second: three towers of a hundred thin floors, each floor a row of random weights. A faint band of light runs up through all three at once, again and again. The same bell sits under each. One layer opens up: a large table of random weights that changes with every layer. Above them: "every weight ×0.9", "×1", "×1.1". Tag: "random weights, nothing trained".*

Here are three networks, each a hundred layers deep. Nobody has trained them yet, so the weights are still random numbers, and all that a layer does is multiply the signal by a table of them and pass the result up. The three even share the same random numbers, except that I've made every weight on the left ten percent smaller, and every weight on the right ten percent larger.

*One bell, large, for a moment: dots drop into place and form the curve. Then it returns to its place under the towers.*

A signal here is a list of five hundred and twelve numbers, and the curve shows how widely they're spread. If I send the same signal into all three, what will arrive at the top?

**[pause, two seconds]**

*The floors light up from the bottom, all three towers at once. No narration at first. Left: a beam that narrows to a thread and goes out. Middle: a steady column. Right: a flare that spreads past its tower and dims. Counters run at the top: "1/38,000", "×1", "×14,000".*

In the middle, it comes out about the size it went in. On the left only about one part in thirty-eight thousand has survived, and on the right it's fourteen thousand times too big.

*The gold ×0.9 pill. Then blame arrows come down all three towers: a hair, a level beam, a flood.*

You may remember those numbers from the suitcase, where the memory was multiplied by nought point nine at every word. This time the trouble runs up through the layers, and because the blame travels back through the same tables, it fades or explodes on the way down too. They haven't seen a single word yet, and they're already almost impossible to teach.

*Title. Behind it, one gold pill: "× ?".*

What decides all this is one number, the factor by which a layer changes the size of its signal. Over a hundred layers it had better stay close to one, so let's see what we can do about it.

## 2 · Drawing the right numbers

*One layer, opened up. A row of cells below, one empty cell above, a wire from each. The products add up, and 2.4's wandering line grows out of them to the right.*

The first way is to draw the random numbers well. To get one number in the next layer, you take all five hundred and twelve numbers, multiply each by its own random weight, and add them up. That's the wandering line we met with the attention scores, which after n steps is typically about the square root of n away from zero. For five hundred and twelve steps, that's almost twenty-three.

*Two bells, "in" and "out". Pill "×22.6": the second one is flat and runs off the screen. Then a small grid of weights dims from "size 1" to "size 1/√512", the second bell gathers itself, and the pill turns to "×1".*

So with weights of about one, every layer makes the signal twenty-three times bigger. The cure is the same division as back then, now built into the weights. Draw them with a typical size of one over the square root of n, and each sum comes out about as large as the numbers that went into it. That's the middle tower.

*1.2's bend drops between the bells. The left half is swept onto zero, and the pill sinks to "×0.71". The weights grow by √2, and it's back at "×1".*

To keep the towers simple I left out the bend, which turns negative numbers into zero. That wipes out about half of the signal, in squares, so the weights have to be larger to make up for it, by the square root of two.

*Two slim towers of thirty floors, "bend ignored, ×0.71" and "bend included, ×1", as beams of light. Beside them two error curves, redrawn from the paper: one flat, one falling. Citation: He et al. 2015, Figure 3.*

In 2015, the team that gave us the river tried a network of thirty layers both ways. With the usual recipe, which ignored the bend, the factor was about nought point seven, and the network never got going. The second one had the same layers and only larger weights to start from, and it learned.

## 3 · Flat, then round

*A column of light. The pill beside it drifts a little, then climbs to 1.05. The column swells into a flare. Tag: "illustration".*

A good start is only a start, though. Training changes the weights, and nothing about it keeps the factor at one. If every layer ends up just five percent too strong, the signal at the top is over a hundred times too big.

*The bead of 2.1 slides in above a floor. A ruler measures the bell, and the bell is brought back to size.*

So the second way is to stop relying on the weights. After each layer, you measure how big the signal has become and divide by that. This is called normalisation, and GPT-2's version is known as layer norm.

*Three axes, and three hundred points drift in as a lopsided cloud, away from the centre. One point is gold, with its three numbers at the side of the screen: 5, 2, −1.*

To see what it does, let's pretend that a signal has only three numbers, which makes it a point in space. Layer norm begins by subtracting the average of the three from each of them.

*The numbers become 3, 0, −3. Every point slides parallel to the diagonal onto a tilted sheet of glass through the centre. The view turns until the sheet is seen edge-on, a single line, and turns back.*

Afterwards they add up to zero, and all the points for which that's true lie on one flat sheet through the centre, so the entire cloud gets pressed onto it.

*On the sheet, each point moves along its own ray until all of them sit on one bright ring. The gold numbers: 1.22, 0, −1.22. Label: "radius √3".*

Then each point is divided by the typical size of its own three numbers, which puts them all at the same distance from the centre, on a circle.

*Hold on the ring. A list of 768 cells appears at the side: two of them go dark, "the average" and "the length", and the rest stay lit. Label: "radius √768".*

With three numbers that looks brutal, because hardly anything is left. But with seven hundred and sixty-eight you still lose only two things, the average and the length, and you keep the rest.

*A second gold point, ten times as far out on the same ray, runs in and lands on the first.*

If you make the signal ten times bigger, it lands on exactly the same spot. The network can still stretch or shift the result, but only by learned amounts that don't depend on the signal.

*The cloud again, from the start. This time the points go straight to the surface of a full globe, with the ring as its tilted belt. Label: "RMSNorm". Citation: Zhang & Sennrich 2019.*

Many newer models use RMS norm, which skips the pressing and only divides, so the points end up all over the full sphere. In its authors' tests it worked about as well and ran faster.

## 4 · One tower

*The three towers, dark, with their pills ×0.9, ×1, ×1.1. A row of beads settles on each.*

Now let's put layer norm into every layer of our three towers, with the same bad weights. What do you expect at the top this time?

**[pause, two seconds]**

*The shot to remember. The light climbs. At each floor the left one starts to shrink and the right one starts to swell, and the bead sets both right before the next. Three equal columns reach the top. They slide together and become one. Then one layer beside it: 10% off, and put right.* **[pause, three seconds]**

They've become the same tower. Every layer is still ten percent off, but it's put right before the next one can make it worse, so the mistakes never get to multiply. And that goes for the blame on its way down as well.

## 5 · Down or across

*A table of pale cells. Rows: words from different texts, yours in gold. Columns: the numbers in the signal. A gold frame falls down one column. The other rows keep being swapped for other texts, and the result bar beside your row jumps each time. Then the frame turns to lie along your row. The others still come and go, and the bar stays put.*

People sometimes call layer norm the text version of batch norm, an older method that's mostly used for images. But they measure different things. Batch norm goes down a column, so in training, your result depends on who happens to share the batch with you. Layer norm goes along a row, and measures each token only against itself. Neither the other texts nor the other words in the sentence make any difference to it.

## 6 · On the river or beside it

*The merged tower, with its good bell on top. Then 2.5's cup goes in at the bottom and comes out as static, with the same bell beside it. "right size", "wrong message".*

So now the signal arrives at the right size. But it has still been through a hundred random tables, and we've seen what those do to a picture of a cup. Normalising keeps the volume right, but it doesn't keep the message.

*The river rises in the middle of the frame, gold in its water. A block reads, and pours in a little.*

For that we need the river, where a block only adds to what's already there.

*The river keeps its width. Beside it hang bells, one per pour, wider and wider: ×1.4, ×2, ×2.8 … Two arrows at a right angle, 1 and 1, and the diagonal, √2. The last bell is flat. "100 blocks: ×1,000,000,000,000,000".*

But adding makes things bigger. Suppose each block pours in as much as it reads. The squares add up, as they did for the wandering line, so every block makes the signal larger by the square root of two, and after a hundred of them it's a million billion times too large.

*The bead hovers, unsure, then settles on the river itself, right after a "+". The bells beside it are all equal now. Citation: Vaswani et al. 2017.*

So the river needs a normaliser too, but where should it go? The 2017 transformer puts it on the river itself, after every addition, and you can see that the size is fine now.

*The view follows the gold in the water. Every pour adds pure blue, and at every bead the gold thins. Tag: "if every pour is as big as the river". A gold column beside it shows how much is left. Then "24 stops".*

But watch the gold, which is what the word brought with it at the start. Suppose again that every pour is as big as the river. Then each stop turns everything down to about nought point seven, the old water along with the new. In a model as deep as GPT-2, that's twenty-four stops. How much of the gold gets through?

**[pause, two seconds]**

*The last gold goes by. "1/4,096".*

About one part in four thousand. How fast it really fades depends on what the blocks pour in, but every stop takes something.

*Blame arrows come down along the same river, through the same beads, thick at the top, thinner with every stop. Then two bars: "slow start 34", "no slow start 8", axis "translation score (BLEU)". Citation: Xiong et al. 2020, pages 4 and 6.*

The blame comes down the same road, through the same stops, so it gets turned down as well. In 2020, a group led by Ruibin Xiong worked out that this leaves it strong near the top and weaker further down, and showed that training has to begin with tiny steps. Without that slow start, one translation test ended with a score of eight instead of thirty-four.

*The bead lifts off the river and slides onto the thin grey line through which a block reads. The river runs past, with all its gold.*

So GPT-2 and most models since have moved the normaliser off the river, to where a block reads. Those are the small beads from our first flight. Each block reads a copy of a sensible size, and the river itself is never turned down. In the same study, this design could do without the slow start.

*The bells beside the river widen a little less each time: 1, 1.4, 1.7, 2 … 10. Then three gold labels: "starting weights", "normaliser", "river".*

The signal does still grow, but since every block now pours in about the same amount, a hundred of them make it only about ten times bigger. GPT-2 also starts with smaller weights where its blocks pour in, so all three ways are at work together.

## 7 · Could you leave it out?

*The beads drop away from the river one by one, and come back. 7,000 dots light up, ten million weights each: "70 billion weights". Each bead turns into a small S-shaped curve, then one large curve, and six numbers go through it one after the other. Two loss curves, redrawn from the paper, are drawn on top of each other while the voice compares them. Citation: Zhu et al. 2025, page 7.*

After all this, you'd think that no deep network could do without a normaliser. But in 2025, researchers at Meta and three universities trained language models of up to seventy billion weights in which each normaliser was replaced by an S-shaped curve that squashes every number separately. They scored the same as the originals, though the strength of the squashing had to be chosen with care. So something has to keep the size in check, but it doesn't have to be a normaliser. It's cheap and forgives a lot, though, so nearly everybody keeps it.

## 8 · Close to one

*The three towers of the opening, thread, column and flare. The outer two pills turn gold.*

In our two broken towers, every layer was only ten percent off, and there were a hundred of them. You can start the factor near one by drawing the right weights, and hold it there by normalising. And if you add instead of replacing, the message gets through as well.

*2.1's machine in the folded view, river, gallery, workshops and beads all lit. The arcs in the gallery run only to the left. Then three tiles:* dog bites man. *They fill the screen. The outer two trade places along two gold arcs:* man bites dog. *The place table of 2.1 hangs above them, and goes away. The words trade places again.*

With that, we've been inside every part of the block. The mask hides whatever comes later. But among the words it's allowed to see, nothing we've built inside the block says which came first. On our first flight, a small table told every word its place, and I hurried past it. How can a machine like this tell "dog bites man" from "man bites dog"?

*End card: "Next: Clock Hands".*

---

## For the video description

- **Look back:** in 2.4, how far does a walk of 64 random steps typically get? And in 1.7, what did a weight of 0.9 do to the blame after a hundred steps?
- **Predict it:** the weights are only one percent too large. How much bigger is the signal after 100 layers? (About 2.7 times.)
- **Try it:** stack 100 random layers, vary the size of the weights, and find the narrow band where the signal survives. Ours is in the repository.
- **Fine print:** "size" always means the root of the average square. The towers' layers have no bend, so together they amount to a single table. We use them because the arithmetic is clean, and with the bend and the right starting weights the sizes behave in the same way. The slow start (a warm-up of the step size) is what the 2017 paper used too, and the score of eight comes from one setting on a small German-to-English test. The river's growth, and the fading by 0.7 per stop, assume random blocks that pour in as much as they read. It's the word's direct copy that fades, and a block can always pour its content back in. Xiong et al. estimate a milder 0.82 per block for the blame, in a simplified model. The 2017 transformer was six blocks deep in each half, and twelve is GPT-2's depth. Layer norm also adds a tiny number before dividing, so that it never divides by zero, and RMSNorm learns a stretch but no shift. In 2019, a careful choice of starting weights let a network with a river, 10,000 layers deep and without a normaliser, begin to learn just as well as one that had it, though it was trained for a single round through its images. The models of 2025 needed one more learned number at the bottom, and without the squashing, training broke down in tests on images. Not every recent model normalises before the block: OLMo 2 does it after the block, but before the result is added, and Gemma 2 does both. All of them keep the normaliser off the river.
- **Read a page:** page 2 of Xiong et al., Figure 1, with the two designs side by side.
- **Papers:** He et al. 2015, *Delving Deep into Rectifiers*, [arXiv:1502.01852](https://arxiv.org/abs/1502.01852) · Ba, Kiros & Hinton 2016, *Layer Normalization*, [arXiv:1607.06450](https://arxiv.org/abs/1607.06450) · Zhang & Sennrich 2019, *Root Mean Square Layer Normalization*, [arXiv:1910.07467](https://arxiv.org/abs/1910.07467) · Xiong et al. 2020, *On Layer Normalization in the Transformer Architecture*, [arXiv:2002.04745](https://arxiv.org/abs/2002.04745) · Zhang, Dauphin & Ma 2019, *Fixup Initialization*, [arXiv:1901.09321](https://arxiv.org/abs/1901.09321) · Zhu et al. 2025, *Transformers without Normalization*, [arXiv:2503.10622](https://arxiv.org/abs/2503.10622)
