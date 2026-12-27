# 2.9 · Building GPT-2, Piece by Piece

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- Every count follows from the published sizes, by [`experiments/count.py`](experiments/count.py), stored in [`data/count.json`](data/count.json), and matches the released files. Everything the model says or scores in sections 5 and 7 is GPT-2 small's own, from [`experiments/one_pass.py`](experiments/one_pass.py), stored in [`data/one_pass.json`](data/one_pass.json). Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The machine** of 2.1, from `machine.py`, along the same path. This time each box opens as we reach it, and shows its tables.
- **The bill.** One tall column at the right edge that fills from below, a coloured layer for every part, always to scale. Its total runs along at the top.
- **The square.** 768 × 768, 2.6's ruler. Thin **slivers** beside it are lists of 768. Area always means number of parameters.
- **The scales.** "full" in one pan, "empty" in the other, once for each sentence. The tilt is the real difference in score, read with 2.5's lens. This is the shot to remember, in section 5.
- **The city map.** All of a model's squares laid out as districts. Sections 8 and 9.
- **Colours.** Blue is only the river. Attention is violet on maps and bills, the MLPs slate, the word table light grey. Gold marks what the voice is talking about. Red is only for the misprint on page four.

---

# Chapter one: the bill

## 1 · Seven million too many

*Within half a second: a lit page, Radford et al. 2019, page 4, with the small Table 2. The first row gets a marker stroke: 117M.*

In 2019, OpenAI published a paper about GPT-2, and on page four there's a small table that says how many numbers each version has learned. The smallest is the one we've been taking apart all this time, and the table gives it a hundred and seventeen million.

*The page slides aside. Rows of real weights stream past, and a counter runs. It slows, and stops at* 124,439,808.

I took the released model and counted them myself, and that's not what I got. It's a hundred and twenty-four million, four hundred and thirty-nine thousand, eight hundred and eight.

*Two bars side by side, 117 and 124.4. The piece that sticks out glows red: "+7.4 million".*

That's over seven million more than the paper says, so one of the two has to be wrong.

*The tower of 2.1, dark, then lit from the foot, storey by storey. Title.*

These learned numbers are called parameters, and by now we've been inside nearly every box where they live. So we should be able to work out the exact total on paper, down to the last digit. And if we can, perhaps we can also find out what happened on page four.

*The view sinks to the strip. An empty column stands at the right edge: the bill.*

So let's fly the same route as at the start of this part, from the bottom to the top. This time the boxes are open, and we'll keep a bill.

## 2 · The ground floor

*The thirteen tiles with their numbers from the vocabulary. A light goes up from every tile into the word table, and its row comes out as a column of cells.*

Our thirteen words arrive as thirteen numbers, and each one looks up its row in the word table. That was the idea of our third video, that a word can be a direction, and words that behave alike end up pointing alike.

*Rows of the real table run past, each beside its word, and a counter goes to 50,257. Then the table stands up true to scale, a thin tall strip, with a loupe sliding down it. Its layer pours into the bill:* 38,597,376.

There's a row for each of the fifty thousand tokens the model knows, and every row has seven hundred and sixty-eight numbers. So we've spent nearly thirty-nine million before anything has happened. That's almost a third of the whole machine, and it's a dictionary.

*2.8's spiral of places turns, dims, and leaves a tiny square, 1,024 rows, beside the foot of the tall strip. Bill:* 786,432.

The second table tells every word its place. We saw it last time, wound up into a spiral. It has a row for each of a thousand and twenty-four places, and next to the dictionary it's tiny.

*The thirteen columns melt into rivers and run up out of the frame.*

And with that, the rivers are full. Everything from here on reads from them and adds to them.

## 3 · One block, opened

*Block 1 comes down over the rivers. The gallery lights, with orange, teal and violet cells travelling along its arcs.*

Here's the first block. On its lower floor, every river asks with a query, is found by its key, and hands over a value, and each of the three comes out of a table of its own.

*One table, large: 768 cells go in along one side, 768 come out along the other. Around the square, twelve dashed places in three rows of four.*

Such a table takes in seven hundred and sixty-eight numbers and gives back just as many, so it's a square, and that square is our ruler. You've seen how many of them a block takes. Do you remember?

**[pause, two seconds]**

*Four violet squares drop into the top row, then eight into the other two.*

Attention needs four, the three we've just named and one more that puts the results back into the river. The MLP upstairs takes eight, because it spreads every river out to four times its width and presses it together again.

*Twelve cuts run through the attention squares and heal again. Then 2.3's grid with its night, 2.4's dial and 1.2's bend pass by, each with a price tag: 0.*

And a good deal of it comes for free. The twelve heads only cut the squares into slices. The mask, the division and the bend have nothing to learn, so none of them is on the bill.

*Thirteen thin slivers drop in beside the squares, one after another.*

Every weighted sum also has a small constant to add, though, and the normalisers learn a stretch and a shift. Put together, that makes thirteen thin lists, each as long as the river.

*An envelope: "12 squares + 13 lists", and an empty line.*

So that's a block, twelve squares and thirteen lists. If you'd like to do the sum yourself, a square is seven hundred and sixty-eight times itself.

**[pause, three seconds]**

*The line fills in:* 7,087,872.

It's a little over seven million, and next to the squares, you can barely see the lists.

## 4 · Up to the roof

*The block closes. Block 2 settles on top, and a layer drops into the bill.*

What comes out has the same shape as what went in, so the next block fits right on top. It has the same twelve squares, filled with other numbers, and it can use whatever the first one left in the river.

*Then the flight speeds up, as in 2.1. With every block the bill grows by one layer and the total spins.*

**[pause, four seconds]**

*The rivers rise into open dark. The word table comes down from above, turned over, and its fan of answer arrows opens. A ghost of the big light grey layer hovers over the bill, and fades: "already paid".*

After twelve of them we've reached the roof, where the last river is compared with every word in the vocabulary. That sounds like another thirty-nine million. But GPT-2 uses the table it came in by, so the most expensive thing in the building gets used twice and paid for once.

*The bill's total under the counted one. The last four digits differ: "1,536 short".*

Let's add it all up. We're very close, but we're one thousand five hundred and thirty-six short. We've forgotten something small, and I think you can tell what it is from the number alone.

**[pause, three seconds]**

*1,536 splits into two slivers of 768. The view moves to the stretch between block 12 and the roof, where one pale bead glows. Page 4 of the paper: "an additional layer normalization was added after the final self-attention block".*

It's two lists of seven hundred and sixty-eight, a stretch and a shift. There's one last normaliser between the top block and the roof, and it's easily missed on the way past.

*The last digits roll over and click into place:* 124,439,808. *The whole tower stands lit beside its bill.*

**[pause, three seconds]**

And there it is, to the last digit. So the released model is right, and you could do this on the back of an envelope.

*Page four slides back in: 117M. The red piece of 7.4 million beside one block of 7.1 million. They're nearly the same height.*

Which leaves the paper, and I think I may have a lead. It was short by a little over seven million, and we've just met something that weighs a little over seven million, and that's a block. Did somebody count eleven of them instead of twelve?

*One layer slides out of the bill. The total drops to 117.35 million and rounds to 117M. A question mark stays pinned to the block.*

I took one away to see, and it comes to a hundred and seventeen million, just as printed. Keep that in mind, while I show you this thing running.

---

# Chapter two: switched on

## 5 · Full or empty?

*The two sentences in full, one above the other, with "full" and "empty" waiting at their ends. Then a small building of twelve floors in the middle, and on each side the last three words of a sentence above a pair of scales, "full" and "empty", at rest.*

"She poured water from the bottle into the cup until the cup was." Next to it runs our other sentence, the one that ends with "until the bottle was". The first should go on with "full" and the second with "empty", and I'd like to know on which floor they part.

*The lens rises along the floors. The beams swing free. Along the lower edge runs a level line, and both tilts are drawn on it as we climb, gold for the cup and pale blue for the bottle.*

We'll hold the lens from the sinking ship against the last river after every block, and put "full" and "empty" on a pair of scales, one for each sentence. Keep an eye on the two beams.

*The light climbs floor by floor, blocks 1 to 7. Both beams dip towards "empty", rise and dip again, in step.*

**[pause, five seconds]**

For seven blocks, the two move almost as one. They dip and recover together, and they mostly lean towards "empty", whichever word we ended on.

*Block 8, lower floor: still together. Then its upper floor lights. The left beam swings up, almost level, and the right one stays behind.*

And then comes block eight, with its MLP.

**[pause, two seconds]**

*A bracket between the two lines: "apart".*

Both come up, but the cup comes up much further, and from here on they stay apart. This is where it starts to matter which word we ended on.

*Blocks 9 and 10 pull both back down. Block 11 heaves both up, the largest push of all, and the cup stops just short of level.*

The cup still leans towards "empty", though. Even block eleven, which gives it the biggest push of all, doesn't quite get it over the line. That leaves the last block.

*Block 12. The left beam comes level, and goes over to "full". 11.8% to 8.5%.*

**[pause, two seconds]**

And "full" gets past "empty", just below the roof. So was it block twelve that decided?

*The right-hand scales. The same block pushes, a little harder, and the beam stops short, still on "empty". 15.5% to 9.5%.*

It pushed the bottle towards "full" as well, and even a bit harder. But those scales were leaning too far already, so they stay on "empty". Block twelve only tipped a balance that had been set further down.

*The cup's river as a staircase: the start and 24 additions, up and down, ending just above the line. The last step turns gold, and then all of them do.*

A river is one long sum, and when a sum just about gets over the line, it's a bit unfair to give all the credit to the last thing you added.

## 6 · Where the numbers came from

*The tower with its tables open. The patterns in them dissolve into grey static, and the bars over the rivers go flat.*

Nobody chose any of these numbers. When training began, nearly all of them were small random ones, and the machine knew nothing.

*A piece of text is laid down twice, the second copy one tile to the left, so that every river has its answer above it. Rivers up, bars against answers, white blame arrows down, and every cell shifts its shade by a hair. Tag: "illustration".*

To change that, you take a piece of text and lay a second copy next to it, shifted by one word, so that every river has its answer waiting. The rivers run up, the guesses are compared with the answers, and the blame runs back down through every floor. On its way, each of the hundred and twenty-four million numbers is moved by a tiny amount.

*The loop speeds up. Patterns come up out of the static, and the bars sharpen. Citation: Radford et al. 2019, pages 3 and 4.*

Then you do it all again with the next piece, and that's the entire loop. For GPT-2, one round covered about half a million guesses, and the text came from eight million web pages.

## 7 · What is one number worth?

*A wall of small drawers. Two of them slide open: "Paris", "cups".*

It's tempting to think of all this as a huge filing cabinet, in which each number holds one little fact. One would be for Paris, and one for what happens to cups.

*The drawers shut and become the cells of the tables, floor above floor. The pulse of the cup sentence goes up, and every table on every floor lights up completely. In the place table, only 13 rows are lit.*

But in a filing cabinet, most of the drawers stay shut while you look something up. When our thirteen words went through just now, every square on every floor was multiplied in full, and at the top they were compared with the whole dictionary. The only part that sat idle was the rows for places we hadn't reached.

*Two hundred cells, all over the tower, go dark and come back, one after another. The bar for "full" holds still.*

And no single one of them matters much. I picked two hundred at random, all over the machine, and set them to zero one at a time. The chance of "full" never moved by even a twentieth of a percentage point.

*Black, then all of 2.6's 36,864 neurons as points of light that fill the frame. One is lit, and its long list slides out: 1,537 numbers. Then the 1,756 that make half of the push towards "Paris" light up, all over the field.*

You need a great many of them to get anything done. A single neuron takes up more than fifteen hundred of these numbers, and when we went looking for Paris, it took well over a thousand neurons to make even half of the push.

*One table, large. A wave for "cup" lights a pattern of cells; a wave for "Paris" lights another, in many of the same cells. Tag: "illustration".*

So a parameter isn't a fact. It's one number in a large table, and as far as we can tell, what the model knows is a pattern across a great many of them, with the same numbers taking part in one pattern after another.

*The tower beside "117M", with a red frame around its top block. Then the four sizes in a row: 12, 24, 36 and 48 blocks.*

And whatever went missing on page four, it wasn't a fact or two either. It must have been a whole piece of the machine, and we have a suspect. To test it, we need the larger versions.

---

# Chapter three: page four

## 8 · The same plan, larger

*The bill tips over and spreads into a map: districts for the word table, attention, the MLPs, and a hairline for the places. A loupe finds the normalisers.*

Let's lay out everything we've paid for as a map, where area is the number of parameters. The MLPs take up nearly half, attention a little under a quarter, and almost a third is the word table. The normalisers are on there as well, but you'd need a magnifying glass.

*Four maps, all drawn equally large. In the last three, the left edge, with the word table, is covered by a question mark.*

The same plan has been built in very different sizes. The largest GPT-2 has a wider river and forty-eight blocks, and the largest GPT-3 has ninety-six, with a river sixteen times as wide as ours. What do you think happens to the word table?

**[pause, two seconds]**

*The covers come off: 31%, 5%, 3%, 0.4%.*

It nearly disappears, from almost a third of the model to less than half a percent.

*A long rectangle and a square side by side. The width doubles: ×2 and ×4.*

You can see why if you double the width of the river. The dictionary still has the same fifty thousand rows, and each gets twice as long, so the table doubles. But a square grows along both of its sides, so it gets four times as big, and there are twelve of those in every block.

*GPT-3's map, with a gold frame around the squares. 174 billion beside 175.*

So for a big model, twelve squares per block is nearly the whole bill. For GPT-3, that alone gets you within one percent of the figure in its paper.

*The four maps at their true scale. The camera pulls back until the largest fills the height of the frame.*

**[pause, three seconds]**

Drawn to the same scale, that speck in the corner is the model we've been flying through.

## 9 · Page four

*The lit page again, Table 2, all four rows. Beside each, our count.*

So, back to page four, and our missing block. The paper lists three larger versions, and it's too low for every one of them. If somebody had left out a block, the next one up should be short by about twelve and a half million, because its blocks are heavier.

*The medium model's block, 12.6, is held against its gap, 9.8. It sticks out. The question mark falls off the block.*

But it's only short by ten. So it wasn't a block, and we need another suspect.

*The four gaps as red bars, 7.4, 9.8, 12.0, 15.6. Under them four rivers of growing width. Bars and rivers grow in step.*

Let's look at all four gaps. They grow with the model, from seven million to sixteen, and if you put them next to the width of the river, the two grow in step. In every size, what's missing is somewhere between nine and ten thousand lists, each as long as the river.

*The suspects in a row: a square, a block's slivers, the word table. The first two are struck off.*

That rules out the squares, because they'd grow with the width times itself. It rules out anything that sits inside a block, because the larger models have more blocks. So what is made of thousands of lists, one river wide, and gets counted once?

**[pause, three seconds]**

*The word table stands up, and the rows at its top end turn red.*

It has to be the word table. Part of the dictionary is missing.

*Two stacks of rows side by side: "GPT, 2018: 40,478" and "GPT-2, 2019: 50,257". The rows that stick out peel off red: 9,779.*

A year earlier, OpenAI had built the first GPT, with the same width and the same twelve blocks as our small one, but with a smaller vocabulary, of about forty thousand tokens. GPT-2 has nearly ten thousand more. So let's put the old vocabulary into our formula.

*The old number of tokens goes into the envelope's sum. Then the four results click onto the four rows of Table 2:* 117M, 345M, 762M, 1542M.

**[pause, two seconds]**

And out come all four numbers in the paper, exactly as they were printed.

*OpenAI's note: "our original parameter counts were wrong due to an error". Then page four again, with a line lit below the table: "The vocabulary is expanded to 50,257."*

OpenAI did correct its counts later, and put it down to an error, without saying which one, so this is my reconstruction. But it fits four times out of four, and the new vocabulary is announced on the very same page.

## 10 · Every number has a place

*The strip at the foot, the closed boxes, the full bill beside them. The boxes light up and the view rises along the building to the roof. On page four, 117M is crossed out.*

When we first flew through this machine, everything was a closed box. Now we know where every one of its numbers sits, even if nobody can say what each of them is doing there. And we know it well enough to catch its makers in a slip.

*The strip at the foot. "full" drops in, and the tower lights up from bottom to top. A full stop, and again. The next words, and every time the whole tower lights up, all rivers at once.*

So let's allow it to write. "Full", says the machine, and then a full stop, and off it goes into the next sentence. Don't watch the words this time, and keep your eye on the building behind them. Something about the way it lights up ought to bother you.

*The words speed up, the tower flickers. End card: "Next: Don't Read It Twice".*

---

## For the video description

- **Look back:** in 2.4, why do twelve heads cost no more than one wide one? And in 2.1, which table did we meet twice?
- **Predict it:** a model has a river of 1,024 numbers and 24 blocks, with GPT-2's vocabulary and places. How many parameters? (1,024 × (50,257 + 1,024 + 24 × (12 × 1,024 + 13) + 2) = 354,823,168. That's GPT-2 medium.)
- **Try it:** write the model in about 200 lines, load the real GPT-2 weights, and check that your count and your outputs match. Ours, in plain NumPy, is in the repository.
- **The bill:** word table 38,597,376 · place table 786,432 · attention 28,348,416 · MLPs 56,669,184 · normalisers 38,400 · total 124,439,808.
- **Fine print:** we say "word" where GPT-2 uses tokens. The files also hold copies of the mask, which aren't parameters and aren't counted. The scales show the difference between the two scores under the logit lens, which asks an unfinished river a question that only the top has to answer; the model never makes those guesses itself. "Pushes" are changes in that difference, and part of a change comes from the last normaliser, which measures the river afresh each time. Up to block 7 the two sentences are never more than 0.35 apart in that difference; after the MLP of block 8 it's 1.03, and it stays above 0.8. In the first block both lean slightly towards "full". The two hundred weights were drawn at random from all the tables except the place table, for one sentence; a few special weights in a network can matter far more than most. A neuron that's switched off still takes part in the sums, and hands over almost nothing. In the training step we show plain nudges; GPT-2's optimiser keeps some running averages as well. GPT-2's paper gives half a million guesses per step only indirectly, as a batch size of 512 and a length of 1,024. The gaps in Table 2 are only known to the nearest half million, because the paper rounds, so "between nine and ten thousand" holds within that rounding. Our count for the largest GPT-3 is 174.6 billion. The first GPT read 512 places instead of 1,024, a change announced on the same page. Putting in the old number of places as well would give 344 million for the medium model instead of the printed 345, so only the vocabulary seems to have been out of date.
- **Read a page:** page 4 of the GPT-2 paper. Table 2 and the sentence that explains it are a few lines apart.
- **Papers:** Radford et al. 2019, [*Language Models are Unsupervised Multitask Learners*](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) · Radford et al. 2018, [*Improving Language Understanding by Generative Pre-Training*](https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf) · Brown et al. 2020, *Language Models are Few-Shot Learners*, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) · OpenAI's [note on the counts](https://github.com/openai/gpt-2)
- **Build it yourself:** Andrej Karpathy, [nanoGPT](https://github.com/karpathy/nanoGPT) · Sebastian Raschka, [*Build a Large Language Model (From Scratch)*](https://github.com/rasbt/LLMs-from-scratch)
