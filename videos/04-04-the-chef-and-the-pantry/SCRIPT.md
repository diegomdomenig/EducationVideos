# 4.4 · The Chef and the Pantry: Why GPUs Wait

- **Draft 2, after the audit, as recorded.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- We timed nothing. Counts come from [`experiments/roofline.py`](experiments/roofline.py), stored in [`data/roofline.json`](data/roofline.json). The race in sections 1 and 7 is measured, by Dao et al. Everything is sourced in [`FACTS.md`](FACTS.md). Made-up pictures carry the tag "illustration".

**Objects that return**

- **The race.** Two chips side by side, each with a bar for arithmetic and a clock. It ran on an A100. Sections 1 and 7.
- **The kitchen.** Pantry at the left, a wall with one narrow door, the chef at the right under a row of knives. In section 2 it turns into the real chip, an H100: memory stacks, a bundle of wires, a field of arithmetic cells. After that only the words "pantry", "door" and "counter" are kept, until the chef comes back in section 8.
- **The roof.** A slanted beam and a flat beam meeting at a corner, on log axes. Open rings on the roof are calculated; a filled dot is something that was timed.
- **The cube.** Three lit faces are the numbers that go through the door, and every small cube inside is one multiplication. This is the shot to remember, in section 5.
- **Colours.** Pale grey for numbers on the move, slate for idle cells, white-hot for busy ones, gold for what surprises, red for waiting, orange for carrots. Blue is only the river.

---

## 1 · More work, less time

*Within half a second: two chips, side by side, and two clocks running, slowed down. The right one is done at 7.3 ms, the left one crawls on to 41.7. Under each, the same row of results fills up.*

Here are two programs running on the same chip. Both work out the same step in the training of GPT-2, and apart from rounding in the last digits, they get the same answer.

*The bars for arithmetic grow, and the right one sticks out in gold: + 13%. Then the time: nearly 6 × faster.*

By its authors' count, the one on the right does about an eighth more arithmetic to get there, and yet it's nearly six times faster.

If a computer's job is to do arithmetic, how can more of it take less time?

**[pause, three seconds]**

*Title.*

*The left chip fills the frame. Its wires are busy and nearly all of its cells are dark. It gives way to the kitchen.*

To see what the program on the left is doing with all those extra milliseconds, we need to leave the chip for a moment and look into a kitchen.

## 2 · A thousand chops, three carrots

*The kitchen, in real time: 3.35 carrots a second come through the door. The knives blur when we say what the chef can do.*

In this kitchen works a chef who can make about a thousand chops a second. The carrots come from a pantry next door, and the door is so narrow that only three of them get through in that second.

*One carrot, one chop, and the knife hangs still. A strip below shows one second, all red except for three hairlines.*

Suppose the recipe wants a single chop per carrot. Then the chef makes three chops and waits for the rest of the second.

*The knives blur again: the new chef can do 1,978.*

Now you hire a new chef, who's twice as fast. How much sooner is dinner?

**[pause, two seconds]**

*The same three carrots. The red strip doesn't change.*

It isn't any sooner, because the carrots arrive exactly as slowly as before, and all we've bought is a chef who waits more quickly.

*The kitchen turns into a chip seen from above. The two numbers stay where they were, and gain a trillion.*

I didn't make those two speeds up. They belong to a real chip, the H100, one generation after the one in our race, slowed down a trillion times, with a byte for every carrot and a single multiplication or addition for every chop.

Most numbers in a model like ours take up two bytes, and in that format, the chip can do nine hundred and eighty-nine trillion operations a second, while its memory delivers a little over three trillion bytes.

*989 ÷ 3.35 = 295. One byte arrives, and 295 cells light up around the door.*

Divide one by the other, and you get two hundred and ninety-five. So for every byte that comes through the door, the chip has to find two hundred and ninety-five things to do with it, or some of it will stand idle.

## 3 · Everybody hired a faster chef

*A log chart that rescales as it grows. Two lines leave the same point and climb apart, with a red canyon between them: × 60,000 and × 100.*

It wasn't always this lopsided. A group at Berkeley went back through twenty years of hardware and compared the two speeds. Peak arithmetic had grown about sixty thousand times over, and the speed of memory about a hundred times.

*A small chip grows and grows. The wires get a little thicker. Hardly more cells are lit than before.*

So when you read that a new chip does more operations per second, that figure is about the chef. Whether your program gets any of it depends on how much work it finds for each byte, and we can draw that.

## 4 · The roof

*Two axes. A ring climbs from left to right and leaves a glowing beam. Beside it, one byte with 1, 2, 4 and then 295 things done to it.*

Along the bottom goes the number of operations that a program does for each byte it fetches, and upwards goes how many operations it gets done in a second.

At one operation per byte, the best we can hope for is three trillion a second. If we find two things to do with every byte, we get twice as much done, and with four, twice as much again.

*The ring reaches the corner and slides off along a flat beam. Red light under the slope, white under the flat part.*

That goes on until we reach two hundred and ninety-five, where the chip can't work any faster, and from there the line runs flat. Its inventors called it the roofline. Under the slanted part you're waiting for the memory, and under the flat part for the arithmetic.

*2.1's tower, one river climbing. It stops at a square of weights, 768 × 768. Row by row they come through the door, flare up once and go dark.*

So where does a language model stand? When GPT-2 writes, one word climbs through the tower, and at each floor it's multiplied by those big squares of weights.

Every weight is fetched, multiplied by one number, added to a sum, and then it's of no more use. That's two operations for two bytes, so one per byte.

*The roof again, with a gold ring at 1. In the corner a field of 295 cells, one of them lit.*

That's the recipe with one chop per carrot, and even if everything goes perfectly, the chip is busy for about a third of a percent of the time. None of these dots are timed, by the way. They're the best the chip could do.

*Red pulses run from the ring to the corner: × 295?*

The sum needs those operations and no others, so where would anyone find another two hundred and ninety-four things to do with the same byte?

## 5 · The cube

*Two tiny tables come in through a door, number by number, and their product goes back out. Two counters: 12 and 8.*

Let's multiply two tiny tables, two numbers wide and two high, and keep an eye on the traffic. Four numbers come in for the first table, four for the second, and the four results go back out, so that's twelve trips through the door. Each result takes two multiplications, which makes eight.

*The three tables stand off the faces of a glass box, and eight small cubes light up inside. Three beams run from a row, a column and a result to one of them.*

There's a nice way to draw this. If you put the three tables on three faces of a cube, then every multiplication gets a small cube of its own inside, exactly where its row and its column and its result meet.

*4 × 4, still empty inside: 48 and a question mark.*

Now make the tables four wide and four high. Each has four times as many numbers, so forty-eight go through the door. How many multiplications do we get for them?

**[pause, three seconds]**

*It fills, layer by layer: 64. Then 192 and 512.*

There are sixty-four, so the work has already overtaken the traffic. Double the side once more, and a hundred and ninety-two numbers pay for five hundred and twelve multiplications.

*The shot to remember. The cube doubles, and doubles again, and the camera pulls back with it. The faces are thin sheets of light, the inside blazes. No narration.*

**[pause, four seconds]**

Every time you double the side, you fetch four times as much and get eight times the work. What you fetch only covers the faces, but what you do with it fills the whole cube.

*A carrot is sliced and gone. A number is used again and again and stays. Then one number on a face flares, and a needle of light runs through the whole cube.*

And this is where a number is better than a carrot. You can use it, and it's still there. A single number on this face takes part in a whole row of multiplications, one after another, all the way through the cube, and we only had to fetch it once.

*The chip: one byte parked on a golden strip beside the cells, and the cells flashing next to it.*

That works as long as the number can wait somewhere close by. A chip has a little memory right next to the arithmetic for that, like the counter in a kitchen. It's very fast, but around a thousand times smaller than the pantry.

*The ring climbs the slope as the cube beside it grows, to a side of 886. Then the whole field of cells lights up.*

Divide the work by the traffic, and for these cubes it's always a third of the side. So to get to two hundred and ninety-five, we need a side of about nine hundred.

That's why the people who build these machines are so fond of matrix multiplication, because it's one of the few kinds of work that give a fast chef enough to do.

## 6 · Company on the way up

*One square of weights as the face of a wafer, drawn to scale, and the roof beside it.*

So let's go back to our word, alone on its way up. The square of weights was one face of a cube, but the cube was only one word deep.

*The thirteen words of the cup sentence. The wafer thickens, and the ring climbs from 1 to 12.6.*

If all thirteen words of our sentence go through together, as they do when the machine reads, the same weights are used thirteen times, and the dot moves up to nearly thirteen.

*A pale ring at 1,000, with a question mark. The box grows to a page, and the gold ring stops at 279. Then eight pages, 367, and it slides under the flat roof.*

You might expect a thousand words to take us to a thousand. But the words have to be fetched as well, and by now there are more numbers in them than in the weights. So a full page gets us to two hundred and seventy-nine, just short of the corner, and with eight pages at once, we're past it.

*Many rivers from many places run up through one plane of weights, which flashes once for all of them.*

That's how these models are trained. And it's why a company that runs one for the public would rather collect many people's words and send them up together, so that the weights are fetched once for everybody.

## 7 · The table nobody needed

*Two thin strips, queries and keys, open into a huge sheet of scores. Sixteen gold strips measure it.*

But then what went wrong in our race? Attention is made of matrix multiplications too. For one head and a page of a thousand and twenty-four words, it compares every query with every key, and out comes a table with more than a million scores, sixteen times as big as either of the lists it was made from.

*The cube is pressed flat, until almost only its face is left.*

If you draw that as a cube, it's a strange one. The face is a thousand by a thousand, but it's only sixty-four deep, so there's a lot to carry and not much inside.

*The sheet is squeezed through the door, comes back, goes out again and comes back. Below, the clock runs in red.*

And it gets worse, because the usual program of the time went step by step. It wrote the whole table out to memory, fetched it again for the softmax, wrote the result out, and fetched that to collect the values.

*It dissolves into a stream of carrots.*

The softmax hardly does anything with each number, so we're back to about one chop per carrot, and this time there are two million carrots.

## 7 · continued

*The sheet is only an outline. One tile is lit, and the rest of its row is red: not seen yet.*

You might think of doing it one tile at a time and never sending the table out. The trouble is the softmax, because it divides each score by a total over the whole row, and we haven't seen the rest of the row yet.

*Two bars, 3 and 1, become 3/4 and 1/4. A 4 arrives, the total goes from 4 to 8, and the first two shares shrink by half together. Tag: "illustration".*

But we can divide by the total so far, and keep a note of it. When the next tile arrives and the total turns out to be twice as large, we cut everything we've collected in half, and it's as if we'd known all along.

*Tiles flare up and vanish across the outline, and a thin column of results fills. Then again from the bottom, in gold.*

That's FlashAttention, from a group at Stanford and Buffalo. The big table never goes out to memory, and never even exists in one piece.

In training, when the blame comes back down and needs those scores again, the program works them out a second time, because that's quicker than fetching them.

*Two doors. Nine thick slabs are pulled through one, a single slab through the other.*

And there's the extra eighth. It does a little more arithmetic and fetches about a ninth as much, and that's how it wins the race.

*Two pairs of bars: 41.7 against 7.3 ms, and a whole training run, up to 1.7 × faster.*

The gain is for the attention step alone. Training a whole GPT-2 came out up to one point seven times faster than with the best program they compared.

## 8 · Two ways to feed a chef

*The kitchen, the chef waiting, the red second.*

So how can such a fast chip spend most of its time doing nothing? It's quick at arithmetic, and we keep asking it to fetch things.

*A roof without numbers. A gold ring climbs along the slope. A filled white dot jumps ten times to the right and more than six times up, and stays below the roof. Tag: "starting place: illustration".*

On the roof you can see both ways out. We can find more work for every byte, as we did with company on the way up, or save ourselves the trips, like FlashAttention, and either way the dot moves to the right.

*The pantry fills to the ceiling, and red layers of one model pile up far above it.*

All this time, I've taken it for granted that everything we need is in the pantry, and that only the door is too narrow. But the pantry of an H100 holds eighty gigabytes, and the models people talk to today can be far larger than that.

What do you do with a model that doesn't fit?

*End card: "Next: One Model, Ten Thousand GPUs".*
---

## For the video description

- **Look back:** in 2.10, the KV cache cut the number of climbs from half a million to a thousand. Why does that leave the chip with *less* to do per byte?
- **Predict it:** you multiply two tables that are 300 numbers wide and high. How many operations per byte? (About 100, a third of the side.) Is an H100 waiting for memory or for arithmetic? (Memory: 100 is below 295.)
- **Try it:** time a matrix multiplication and the sum of two long lists at growing sizes, and draw your own computer's roofline.
- **The two speeds:** NVIDIA H100 SXM, 16-bit numbers (FP16 or BF16), 989 trillion operations a second *without* sparsity, which is half the figure on the data sheet, and 3.35 terabytes a second. Other formats and other versions of the chip have another corner.
- **Fine print:** the dots for GPT-2 are the most the roof allows, calculated from the sizes; real programs stay below it. They're for one 768 × 768 square; the MLP's larger tables reach 384 with a single page. An operation is one multiplication or one addition. For every multiplication we count one addition, and we count the result being written back. The flat roof is for matrix arithmetic. Everything else has a lower ceiling, but at so few operations per byte it's the slope that decides. "Nine hundred wide" and "past the corner" assume that the pieces fit into the memory on the chip; larger tables are cut into tiles, and some numbers are fetched more than once. For the box with depth 64, 57 operations per byte is the most. A word that's writing also looks up its notes from 2.10, which are fetched too, and used once. The race is attention, forwards and backwards, for GPT-2 medium with 1,024 words on an A100, the generation before the H100. The two programs add things up in a different order, so the last digits can differ (1.4). The extra eighth is the ratio of the authors' two counts, 75.2 and 66.6; both counts look too low for the setting they describe, so trust the direction more than the size. The comparison for a whole training run is with Megatron-LM; against Hugging Face's program it was about three times faster.
- **Read a page:** page 6 of the FlashAttention paper. Look at the small table on the left of Figure 2, and find the row that decides the race.
- **Papers:** Williams et al. 2008, [*Roofline*](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-134.pdf) · Dao et al. 2022, *FlashAttention*, [arXiv:2205.14135](https://arxiv.org/abs/2205.14135) · Gholami et al. 2024, *AI and Memory Wall*, [arXiv:2403.14123](https://arxiv.org/abs/2403.14123)
- **More:** Austin et al. 2025, [*How to Scale Your Model*](https://jax-ml.github.io/scaling-book/roofline/) · Horace He, [*Making Deep Learning Go Brrrr*](https://horace.io/brrr_intro.html)
