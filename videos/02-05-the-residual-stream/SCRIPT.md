# 2.5 · The Residual Stream

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- The guesses in section 7 are GPT-2 small's own, read out after every block by [`experiments/lens.py`](experiments/lens.py), stored in [`data/lens.json`](data/lens.json). The cup in sections 2 and 3 is a real drawing sent through random, untrained layers by [`experiments/scramble.py`](experiments/scramble.py), stored in [`data/scramble.json`](data/scramble.json), with sizes chosen by hand. Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The two towers.** Twenty and fifty-six thin grey floors. They open the video and close it. The upper 36 floors of the tall one are the thread: "do nothing" is their job.
- **The small layer.** Two numbers, 3 and 2, and four weights, worked by hand twice: once replacing, once adding.
- **The cup.** One drawing in shades of grey. It goes up through a tower and arrives as noise, or as a cup.
- **The river** of 2.1, from `machine.py`. **Nothing is blue until section 3**, when the first addition appears and the water comes with it. The shot to remember is in section 5: the thin bypass line of the famous diagram swells into the river, the boxes move off it, and we're standing in 2.1's machine.
- **The suitcase line** of 1.7, once, tipped upright.
- **Gold** marks what the voice is talking about. **Red** is only for errors and for noise that should have been a cup.

---

## 1 · Thirty-six extra layers

*Within half a second: two grey towers on a dark ground, 20 floors and 56 floors, filling the height of the frame. Small photographs, a frog, a truck, a ship, go in at the bottom. Citation: He, Zhang, Ren & Sun 2015.*

Here are two neural networks that sort small photographs into ten kinds, such as frogs, trucks and ships. One is twenty layers deep, and the other has fifty-six, but otherwise they're built and trained in the same way. Which of them do you think will do better on the pictures it was trained on?

**[pause, two seconds]**

*A chart opens beside the towers. Across: "training". Up: "mistakes on the training pictures". Two curves, redrawn from their Figure 1. The short tower's curve drops to about 1%. The tall one's hangs above it all the way and ends near 6%.*

You might bet on the deeper one, but it was the shallow one that won. This chart comes from a paper that Kaiming He and three colleagues at Microsoft published in 2015. Training runs from left to right, and the height is the share of training pictures that each network still gets wrong. The shallow one ends up near one percent, while the deep one is stuck at around six.

*The word "overfitting?" appears over the chart and is struck out in red.*

When a bigger network does worse, the usual suspect is that it learned its examples by heart and then failed on new ones. But this is the error on the very examples it practised on, where a good memory would only have helped.

*The short tower slides sideways and fits exactly into the lower 20 floors of the tall one. The remaining 36 floors go clear, like glass, and a light passes straight up through them.*

What makes it stranger is that the deep network could have tied without any cleverness at all. Suppose you copied the twenty layers of the shallow one into it, and let the other thirty-six pass along whatever they're given. That's a perfectly legal setting of its weights, and yet training never found anything as good.

*The glass floors fill up with grey static. Title. Then one floor glides out towards us.*

So why couldn't a deeper network learn to do nothing? It sounds like the easiest job there is. To see why it isn't, let's give it to a single layer, and the way out of the trouble will lead us to the main road through a language model.

## 2 · Doing nothing is hard

*The floor, opened. Two cells below it, 3 and 2. A 2 × 2 table, and two empty cells above. The gold target beside them: 3, 2.*

We'll make this layer as small as we can. Two numbers come in, a three and a two, and all we want is for the same two numbers to come out.

*The table fills with ones on the diagonal and noughts elsewhere. Each output cell draws its two wires: 1 × 3 + 0 × 2 = 3, then 0 × 3 + 1 × 2 = 2.*

An ordinary layer builds each output from scratch, as a weighted sum of everything it was given. To get the three back, it takes one times the first number and none of the second. To get the two back, it takes none of the first and one times the second. So the table needs a one all along its diagonal and a nought everywhere else.

*The values are swept away and small ones drop in: 0.2, −0.1 above 0.1, 0.1. The sums run again: 0.6 − 0.2 = 0.4, and 0.3 + 0.2 = 0.5. Tag: "weights chosen by hand".*

But a new network doesn't start there. It starts with small random weights, so I've made up four small ones. If you work it out with these, the three and the two come out as nought point four and nought point five, which is nothing like what went in.

*The table grows until it fills the frame, a fine gold diagonal on black. Counter: "768 numbers in, 589,824 weights".*

With two numbers, that's four weights to put right. With lists as long as GPT-2's, it's more than half a million, all of which have to land in the right place just to change nothing. And there's a bend in the layer too, which has to be kept out of the way.

*The cup, large. It goes into the first of the 36 extra floors and comes out as static with a thin red edge. Then static after 2, 5, 10, 20, 36 floors, all alike. Tag, here and in section 3: "illustration: random layers, sizes chosen by hand".*

To see what that does over many layers, I'll use a much longer list, and draw it as a picture of a cup. One layer with random weights is enough to make it unrecognisable, and every layer after that scrambles it again.

*The first 20 floors of the tower clear, one after another. The 36 above them flicker.*

Training can sort this out, and with twenty layers it did. But every extra layer is one more that has to be put right, while all the others are changing too. So before a deep network can improve on anything, its layers first have to learn not to make a mess of what they're given.

## 3 · Learn the difference

*The small layer again, with 3 and 2 below. The gold target splits into two parts: "what came in" and "what should change".*

What if we changed the job? Instead of asking a layer for the finished result, we could ask it only for what should be different, and add that to what came in.

*The shot: a blue line runs straight up past the table, carrying 3 and 2. A thin grey line leads off it into the table, and a short blue stream comes back and ends in a small "+". Beside it: "out = in + change".*

So the three and the two go past the layer on a line of their own, and the layer pours in a correction. Let's keep the same four weights as before, which gave us nought point four and nought point five. What comes out this time?

**[pause, two seconds]**

*3 + 0.4 = 3.4, and 2 + 0.5 = 2.5. Then the four weights shrink to 0, and the output settles on 3 and 2.*

Three point four and two point five, which isn't perfect, but you can still tell what went in. And if you want this layer to do nothing at all, every one of its weights can go to nought, which is close to where they started.

*Two rows, built from the same random tables: "replace" above and "add" below. The upper row is static. In the lower one, the cup after 1, 5, 10, 20, 36 floors: grainier, and still a cup.*

Here's the cup again, going through the same thirty-six layers with the same random weights, except that now each of them adds instead of replacing. It gets a little grainy on the way up, but it arrives. That's why nothing in our machine ever overwrites the river. Nothing here has been trained yet, and even the last layer already has something sensible to work on.

*A row of 36 small layers along a blue line, each with a slim bar for its correction. All at zero; then a few of them rise a little. Tag: "illustration".*

You might object that nobody wants layers that do nothing, so why make that so easy? But the best use for an extra layer is often to change only a little, and a little is close to nothing. An ordinary layer first has to discover how to keep what it has. This one gets that as a present, and can learn its small improvement straight away.

*The paper, page 1, title. "Residual" lights up. Then page 2, one line highlighted: "it would be easier to push the residual to zero than to fit an identity mapping".*

What's left for the layer to learn, the difference between what it was given and what we'd like, is called the residual, and the paper is called Deep Residual Learning.

*Our two towers from section 1, now each with a blue line. Bars: "mistakes on new pictures". 20 layers 8.75%, 56 layers 6.97%, 110 layers 6.43%. Citation: He et al. 2015, Table 6.*

With this one change, the contest came out the other way round. The deeper network now did better on the pictures it practised on, and on pictures it had never seen, and one with a hundred and ten layers did better still.

*Page 5, one line lights up: "The reason for such optimization difficulties will be studied in the future."*

I've told you a tidy story about why, and it's close to the authors' own guess, but they were careful with it. You might suspect that the blame had faded on its way down, but when they checked their ordinary networks, it hadn't, because another trick was keeping it alive, one we'll meet in two videos. They left the real reason to be studied in the future. So I'd call the cure well established, and the diagnosis less so.

## 4 · We've been here before

*1.7's line, lying on its side: word tiles, the one-lamp memory, a valve on each new word. "new = old + gate × word".*

If you have a feeling that you've seen this trick before, you're right. In the suitcase networks, the old memory was multiplied at every word, and it faded. The LSTM cured that by keeping the memory as it was, and adding to it.

*The line tips upright. The word tiles become floors, the memory's beam becomes the blue line. Labels swap: "word after word" becomes "layer after layer". Citation: Srivastava, Greff & Schmidhuber, May 2015.*

Turn that line upright, so that it runs from layer to layer instead of from word to word, and you have what we just built. A few months before the Microsoft paper, Rupesh Srivastava, Klaus Greff and Jürgen Schmidhuber, who had co-invented the LSTM, had already done this, valves included. They called it a highway network.

*The valves drop off the line, one after another. What remains: "out = in + change".*

The Microsoft version does without the valves, so its road is always open.

*A blame arrow, white, comes in from above. At each "+" it divides: one copy runs straight down the blue line at full strength, the other goes through the table and dims.*

It also helps the blame on its way down, just as it did in the LSTM. In an ordinary stack, blame has to go through every table and every bend to reach the first layers. But an addition hands it on unchanged, so there's always one copy that gets to the bottom without passing through any of them.

## 5 · The main road

*A redrawing of the 2017 diagram, one block of it, large: a column of two big boxes, "attention" and "MLP", joined by a thick arrow, and round each box a thin hooked line. Citation: after Vaswani et al. 2017, Figure 1.*

In 2017, the transformer took this over, and put an addition after each attention step and each MLP. This is how it's usually drawn. You see a stack of big boxes, and around each one there's a thin little line, as if it were a bypass for anything that doesn't need treatment. I find that a misleading picture, because your eye goes straight to the boxes.

*Hold. Then the thin lines light up blue.*

But look at what those lines are when you follow them from one box to the next.

*The shot to remember, one move in three beats, no narration while it moves. (1) The thick arrow fades, the hooked lines pull straight, join into one line and fill with water, in the blue and width of `machine.py`. (2) The MLP box slides to the right and becomes a slate room, with its bead and its "+". The attention box slides behind the river and becomes one bay of the gallery. Cross-fade to `machine.py` at the matched frame. (3) Twelve rivers light up to the left, the bay stretches behind them, and blocks stack upwards.*

**[pause, six seconds]**

They're one road, and it runs from the first floor to the top without a single one of those big boxes standing on it, because the boxes are the side streets. This is the river from our flight, the residual stream, and it was in the diagram all along.

*Two networks, side by side. Left, a plain stack of 15 layers. Right, 54 side streets along a blue road. A barrier drops on one floor at a time, and a bar of mistakes shows the result. Left: every barrier sends it to 90%, "pure guessing". Right: the first one costs a lot, three others a little, and the rest nothing you can see. Citation: Veit, Wilber & Belongie 2016, Figure 3.*

There's a rather brutal way to test which of the two matters more. In 2016, three researchers at Cornell took trained picture networks and deleted one layer. In an ordinary stack, it didn't matter which one they picked, because the network was reduced to pure guessing. In a residual network with a hundred and ten layers, they could take out nearly any side street, and you'd hardly notice. If you close a side street, the traffic keeps moving.

## 6 · One long sum

*One river of the machine, large, with blocks along it. A running sum at the side: "word + place + change 1 + change 2 + … + change 24".*

From here on I'll call it the river again, because the numbers do flow. The river over a word starts as the word and its place. GPT-2 small has twelve blocks, and each one adds to it twice, which makes twenty-four additions, and what arrives at the top is nothing but the sum of all that. A block doesn't own the river, and it doesn't pass anything to the next block. It reads what's there, and leaves something behind.

*Block 2 pours in a gold patch. It rides up past blocks 3 to 8, untouched. Block 9's reading line lights up gold. Citation: Elhage et al. 2021. Tag: "illustration".*

That changes how the blocks can work together. If block two notes something down, block nine can read it there directly, without the six in between having to pass it on. In 2021, Nelson Elhage and his colleagues at Anthropic described the stream in just this way, as a channel through which all the parts talk to each other.

*The other blocks pour patches of their own. They crowd and overlap. One block pours the exact opposite of a patch, and it goes out: "+0.2 − 0.2". Label beside the river: "768 numbers, at every height".*

A real river gets wider as streams run into it, and that's where my picture stops being right, because this one has seven hundred and sixty-eight numbers from bottom to top, and everything has to share them. If something's in the way, a block can only remove it by adding its opposite.

## 7 · Halfway up

*One large river, cropped at both sides, with gallery and room. At its foot a strip of its own, eight tiles and an empty one:* The ship sank to the bottom of the ▢. *At the top, 2.1's table turned over, with its fan of answer arrows, and bars.*

If the river is one long sum, we can do something rather nice with it, which is to stop halfway and look. At the top of the machine, the last river is compared with every word in the vocabulary, and out come the bars. But the river is the same length at every height, so nothing stops us from carrying that last step down, and holding it against the river after every single block.

*The table and its fan come loose from the roof, sink, and stop above block 1. A question mark between the fan and the river.*

It isn't obvious that this should work, since that last step has only ever practised on finished rivers. If every block rewrote its input in a code of its own, we'd get gibberish. But each one only adds to what's there, so there's a fair chance that a half-finished river already looks a little like the finished one.

*Label: "logit lens". Citation: nostalgebraist 2020.*

This idea comes from a blogger who writes as nostalgebraist, who tried it on GPT-2 in 2020 and called it the logit lens. Let's do it with "The ship sank to the bottom of the", and look at the river over that last "the".

*After block 1:* same 69%, *large. Beside it, five other sentences ending in "the", about a door, a lock, a ferret, a cat and the sun, each with "same" after it.*

After the first block, its favourite is "same", as in "the bottom of the same". That makes no sense here, but I tried five other sentences that end in "the", and the lens said "same" for all of them. So far, the river seems to know little more than its own last word.

*The lens rises. Block 2 and 3:* same. *Block 4:* world 20%. *The five others: "same", "entire", "same", "same", "same".*

By the fourth block it has switched to "world", and the other five sentences don't say that. The bottom of the world is at least something people say, so some of this sentence must have arrived. What would you expect further up?

**[pause, two seconds]**

*Block 5 and 6:* world. *Block 7:* sea 9%, hole 8%. *Block 8:* hill 32%, sea 10%. *Block 9:* ocean 59%, sea 21%. *One winner per block stays beside the river, so a ladder of words builds up; runners-up show only for the block being discussed. Tag: "GPT-2 small".*

Block seven leans towards "sea". Block eight changes its mind and says "hill", which is a little embarrassing for a ship. Then in block nine "ocean" jumps to almost sixty percent, and it stays in front all the way to the top.

*Block 10:* ocean 75%. *Block 11:* ocean 80%. *Block 12:* ocean 30%, sea 12%, Atlantic 6%, Pacific 4%. *The whole ladder, large, river glowing beside it. Hold.*

**[pause, two seconds]**

So depth isn't a relay in which each block starts over. It's more like one draft that's corrected twelve times.

**[pause, one second]**

The last correction here even makes it less certain, and lets the Atlantic and the Pacific back into the race.

*The lens with its edge visible, over the ladder. Two small ladders beside ours, without readable words: one that settles only at block 12, and one that never makes sense. Tag: "illustration".*

I picked a tidy example, and this is only a lens. The model itself never makes these guesses, because the lens asks an unfinished river a question that only the top has to answer. With some sentences the answer turns up in the very last block, and with some other models you can hardly read anything at all. But when it does work, you can watch a prediction take shape, one addition at a time.

## 8 · Nothing, and a little more

*The two towers from the beginning. The 36 extra floors, full of static. A blue line rises through them; the static clears, and small streams pour in from the side.*

So what were those thirty-six extra layers missing? As far as we can tell, they were busy rebuilding everything they'd been given, when most of it was fine already. Once there's a road that carries it past them, doing nothing comes for free, and they can spend their effort on doing a little.

*The tower grows to 1,202 floors and leaves the frame. Two bars: "110 layers: 6.43%", "1,202 layers: 7.93%", mistakes on new pictures. Citation: He et al. 2015, page 8.*

That doesn't make every extra layer a gift. The same team built a network with more than a thousand of them, and it trained without trouble, but on new pictures it did worse than the one with a hundred and ten. This time, they suspected the very thing we ruled out at the start, that it had learned its pictures by heart.

*Back to the ship, close on block 9. The river comes in with* hill *beside it. The gallery lights and pours:* sea 23%, hill 19%. *Hold. Then the slate room beside the river lights up and pours, and the bars jump:* ocean 59%.

Before we go, let's have another look at block nine, where our ship found its ocean, because it does two things. After the first step, where the river looks back at the other words, the favourite had only changed from "hill" to "sea". It was the second step that put "ocean" on top, and that's odd, because in there a river can't look at anybody, and the word "ocean" isn't anywhere in our sentence.

*The camera moves up to the slate room, with the bend symbol on its door. End card: "Next: Where Most of the Model Lives".*

So what's in that little room?

---

## For the video description

- **Look back:** in 1.7, what did a weight of exactly one do for the blame? And where is that "one" in today's picture? (On the river: an addition passes the blame on unchanged.)
- **Predict it:** a block pours in +0.2, and later we'd like it gone. What must another block add?
- **Try it:** use the logit lens on GPT-2, and watch the top guess change from block to block. Then try our sentence about the cup, and see how late "full" arrives. Our code is in the repository.
- **Fine print:** we say "word" where GPT-2 uses tokens. In the 2015 networks the numbers describe patches of a picture, each road skips two or three layers at once, there's a bend after every addition, and the lists change length twice on the way (small pictures). A second paper by the same team moved the bend off the road. The plain networks were trained with a normalisation step (2.7). The cup's layers are random and untrained, and their output is about 8% of the size of what goes in; the "replace" row is shown at full contrast, because otherwise it would also fade. In the original 2017 diagram a small normalisation step sits on the road after every addition, and later designs moved it off (2.7). In GPT-2 each block reads a normalised copy of the river, and there's one more normalisation before the last step, which the lens uses too. The logit lens can mislead: a refined version, the tuned lens, was built because the original is often brittle. In the test with deleted layers, a few blocks where the picture changes size mattered more, and the mistakes do pile up if you delete many at once.
- **Read a page:** page 1 of *Deep Residual Learning for Image Recognition*, from "When deeper networks are able to start converging".
- **Papers:** He et al. 2015, *Deep Residual Learning for Image Recognition*, [arXiv:1512.03385](https://arxiv.org/abs/1512.03385) · Srivastava, Greff & Schmidhuber 2015, *Highway Networks*, [arXiv:1505.00387](https://arxiv.org/abs/1505.00387) · He et al. 2016, *Identity Mappings in Deep Residual Networks*, [arXiv:1603.05027](https://arxiv.org/abs/1603.05027) · Veit, Wilber & Belongie 2016, *Residual Networks Behave Like Ensembles of Relatively Shallow Networks*, [arXiv:1605.06431](https://arxiv.org/abs/1605.06431) · Vaswani et al. 2017, *Attention Is All You Need*, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) · nostalgebraist 2020, [*interpreting GPT: the logit lens*](https://www.lesswrong.com/posts/AcKRB8wDpdaN6v6ru/interpreting-gpt-the-logit-lens) · Elhage et al. 2021, [*A Mathematical Framework for Transformer Circuits*](https://transformer-circuits.pub/2021/framework/index.html) · Belrose et al. 2023, *Eliciting Latent Predictions from Transformers with the Tuned Lens*, [arXiv:2303.08112](https://arxiv.org/abs/2303.08112)

## Notes for later videos

- **The ladder of guesses** beside the river (section 6) can return in 2.9 for the cup sentence, where *full* takes the lead only after block 12. We mention that in the description and don't show it.
- **Words fixed here:** side street (a block's attention or MLP step), pour, correction or change, logit lens.
