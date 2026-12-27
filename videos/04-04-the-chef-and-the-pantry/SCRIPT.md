# 4.4 · The Chef and the Pantry: Why GPUs Wait

- **Draft 1, before the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- We timed nothing. Counts come from [`experiments/roofline.py`](experiments/roofline.py), stored in [`data/roofline.json`](data/roofline.json). The race in sections 1 and 7 is measured, by Dao et al. Everything is sourced in [`FACTS.md`](FACTS.md). Made-up pictures carry the tag "illustration".

**Objects that return**

- **The race.** Two lanes, each with a bar for arithmetic and a clock. Sections 1, 7 and 8.
- **The kitchen.** Seen from the side: a big bright chef's station on the right with a wall of knives, a huge dark pantry on the left, and between them one narrow door. In section 2 its walls straighten into the real chip: knives become a grid of arithmetic cells, the pantry becomes the memory stacks, the door becomes the bundle of wires, and in section 5 the counter becomes the small memory on the chip. After that the chip stays, and only the words "pantry", "door" and "counter" are kept.
- **The roof.** A slanted beam and a flat beam meeting at a corner, on log axes. Drawn in section 4, on screen or in a corner until the end. Dots on it are "the most the roof allows, calculated, not timed".
- **The cube.** Three lit faces are the numbers that go through the door, and every small cube inside is one multiplication. This is the shot to remember, in section 5.
- **Colours.** Pale grey for numbers on the move, slate for idle arithmetic cells, white-hot for busy ones, gold for what surprises, red for waiting. Blue appears only as the river.

---

## 1 · More work, less time

*Within half a second: two lanes, side by side, on the same drawing of a chip. Both fill up with the same attention table. Under each, a bar for arithmetic grows, and the right one ends an eighth longer. Then both clocks start, slowed down. The right lane is done at 7.3 ms. The left one crawls on to 41.7. Corner: "Dao et al. 2022, Fig. 2".*

Here are two programs running on the same chip. Both work out the same step of GPT-2, and apart from rounding in the last digits, they get the same answer. The one on the right does about an eighth more arithmetic to get there, and yet it's nearly six times faster.

*The two arithmetic bars and the two clocks slide next to each other: longer bar, shorter time. The gap glows gold. Title.*

If a computer's job is to do arithmetic, how can more of it take less time? To see what the program on the left is doing with all those extra milliseconds, we need to leave the chip for a moment and look into a kitchen.

## 2 · A thousand chops, three carrots

*The kitchen fills the frame. A blur of knives, a counter of chops running at 989 a second. At the left, the pantry door, and carrots coming through: one, two, three, a little of a fourth.*

In this kitchen works a chef who can make about a thousand chops a second. The carrots come from a pantry next door, and the door is so narrow that only three of them get through in that second.

*One carrot, one chop. The knives flash three times and hang still. A strip of time below, one second long, is red except for three hairlines.*

Suppose the recipe wants a single chop per carrot. Then the chef makes three chops and waits for the rest of the second. Now you hire a new chef, who's twice as fast. How much sooner is dinner?

**[pause, two seconds]**

*The knives double, the counter jumps to 2,000. The same three carrots come through. The red strip doesn't change.*

It isn't any sooner, because the carrots arrive exactly as slowly as before, and all we've bought is a chef who waits more quickly.

*The walls straighten, the camera rises, and we're looking down on a chip: a glowing field of arithmetic cells, memory stacks at its side, a bundle of wires between. The two counters stay where they were and gain twelve noughts each: 989 trillion operations a second, 3.35 trillion bytes a second. Corner: "NVIDIA H100 SXM, 16-bit numbers".*

I didn't make those two speeds up. They belong to a real chip, the H100, slowed down a trillion times, with a byte for every carrot and a single multiplication or addition for every chop. Most numbers in a model like ours take up two bytes, and in that format, the chip can do 989 trillion operations a second, while its memory delivers a little over three trillion bytes.

*The two counters slide over each other as a fraction. One byte arrives, and 295 cells light up around it.*

Divide one by the other, and you get 295. So for every byte that comes through the door, the chip has to find two hundred and ninety-five things to do with it, or some of it will stand idle.

## 3 · Everybody hired a faster chef

*Log chart, years along the bottom. Two lines start together at one point and climb apart. The camera flies in the widening gap between them, as in a canyon. End labels: ×60,000 and ×100. Corner: "Gholami et al. 2024, Fig. 1".*

It wasn't always this lopsided. A group at Berkeley went back through twenty years of hardware and compared the two speeds. Peak arithmetic had grown about sixty thousand times over, and the speed of memory about a hundred times.

*The field of cells grows and grows. The wires beside it get a little thicker. Most of the new cells stay slate.*

So when you read that a new chip does more operations per second, that figure is about the chef. Whether your program gets any of it depends on how much work it finds for each byte, and we can draw that.

## 4 · The roof

*Two empty axes, large. A single dot sits on the left and is pushed right along the bottom axis, while the kitchen in the corner shows one chop per carrot, then two, then four. The dot climbs and leaves a glowing slanted beam.*

Along the bottom goes the number of operations that a program does for each byte it fetches, and upwards goes how many operations it gets done in a second. At one operation per byte, the best we can hope for is three trillion a second. If we find two things to do with every byte, we get twice as much done, and with four, twice as much again.

*The dot climbs on, reaches 295, bumps against the height of 989 trillion, and slides off to the right along a flat beam. The two beams glow as one roof. Corner: "Williams, Waterman and Patterson, 2008".*

That goes on until we reach 295, where the chip can't work any faster, and from there the line runs flat. Its inventors called it the roofline. Under the slanted part you're waiting for the memory, and under the flat part for the arithmetic.

*A faster chef: the flat beam moves up, and a dot under the slant stays where it is. Then a wider door: the slanted beam moves up and lifts the dot.*

Our new chef raised the flat part, but we were standing under the slope.

*Dots drop in as thin columns of light that hit the roof. "Add two lists": 1/6. Then 2.10's tower with a single blue river, which stops in front of one square, 768 by 768. A row of the square is fetched, used, dropped. Dot: 1. Tag for all dots: "calculated, not timed".*

So where does a language model stand? When GPT-2 writes, one word climbs through the tower, and at each floor it's multiplied by those big squares of weights. Every weight is fetched, multiplied by one number, added to a sum, and then it's of no more use. That's two operations for two bytes, so one per byte.

*The column of light under the dot, next to the full height of the roof. The field of cells: 1 in 295 lights up.*

That's the recipe with one chop per carrot, and even if everything goes perfectly, the chip is busy for about a third of a percent of the time.

*The dot stays at 1. The space between it and the corner glows red, with "×295?".*

The sum needs those operations and no others, so where would anyone find another two hundred and ninety-four things to do with the same byte?

## 5 · The cube

*A small table of 2 × 2 cells and another, and an empty one for the result. The numbers travel in from the pantry side. A row of the first and a column of the second light up.*

Let's multiply two tiny tables, two numbers wide and two high, and keep an eye on the traffic. Four numbers come in for the first table, four for the second, and the four results go back out, so that's twelve trips through the door. Each result takes two multiplications, which makes eight.

*The two tables turn and become two faces of a small glass cube, and the result a third. Inside, 2 × 2 × 2 small cubes light up, one for each multiplication. Counter: 12 through the door, 8 multiplications.*

There's a nice way to draw this. If you put the three tables on three faces of a cube, then every multiplication gets a small cube of its own inside, exactly where its row and its column and its result meet.

*The faces stretch to 4 × 4, still empty inside. "48 through the door, ? multiplications".*

Now make the tables four wide and four high. Each has four times as many numbers, so forty-eight go through the door. How many multiplications do we get for them?

**[pause, three seconds]**

*The inside fills, layer by layer: 64. Then 8 × 8 × 8: 192 and 512.*

There are sixty-four, so the work has already overtaken the traffic. Double the side once more, and a hundred and ninety-two numbers pay for five hundred and twelve multiplications.

*The shot to remember. The cube keeps doubling and the camera pulls back with it. The three faces are thin sheets of pale light. The inside blazes. No narration.*

**[pause, four seconds]**

Every time you double the side, you fetch four times as much and get eight times the work. What you fetch only covers the faces, but what you do with it fills the whole cube.

*One cell on a face flares, and from it a needle of light runs through the whole depth of the cube, lighting a row of small cubes.*

And here are our missing uses. A single number on this face takes part in a whole row of multiplications, one after another, all the way through the cube. We only had to fetch it once.

*The chip again. Between the wires and the cells a thin strip lights up: "on the chip: small, fast". The number waits there while the needle runs.*

That works as long as the number can wait somewhere close by. A chip has a little memory right next to the arithmetic for that, like the counter in a kitchen. It's very fast, but more than a thousand times smaller than the pantry.

*The roof. A dot climbs the slant as the cube beside it grows, and at a side of about 885 it touches the corner.*

On the roof, a bigger cube moves up the slope, and once the tables are about nine hundred numbers wide, it reaches the corner. That's why the people who build these machines are so fond of matrix multiplication, because it's one of the few kinds of work that give a fast chef enough to do.

## 6 · Company on the way up

*2.9's square again, 768 × 768, as the back face of a very thin slab: one word, one slice. Then the thirteen words of the cup sentence arrive, slice behind slice, and the slab thickens. The dot goes from 1 to 12.6.*

So let's go back to our word, alone on its way up. The square of weights was one face of a cube, but the cube was only one word deep. If all thirteen words of our sentence go through together, the same weights are used thirteen times, and the dot moves up to nearly thirteen.

*Slices pour in until there are 1,024. The slab has become a block. Dot: 279, just before the corner. Then eight pages, 366, and it slides under the flat roof.*

With a full page of a thousand words it's at two hundred and seventy-nine, just short of the corner, and with eight pages at once, we're past it. That's how these models are trained. And it's why a company that runs one for the public would rather collect many people's words and send them up together, so that the weights are fetched once for everybody.

*2.10's tower: one river with its notes. Beside it, many strangers' rivers join, and the cells wake up in waves.*

## 7 · The table nobody needed

*The two lanes of section 1, both under the slanted roof. Into the left one. Q, K and V: three narrow strips, 1,024 by 64. The first two are multiplied and open into a huge sheet, 1,024 by 1,024. "One head".*

But then what went wrong in our race? Attention is made of matrix multiplications too. For one head and a page of a thousand and twenty-four words, it compares every query with every key, and out comes a table with more than a million scores, sixteen times as big as the lists it was made from.

*The left lane's film. The sheet is squeezed through the wires into the pantry, comes back for the softmax, goes out again, and comes back to be multiplied with the values. Each trip is a long red bar on the clock.*

The usual program takes that step by step. It writes the whole table out to memory, fetches it again for the softmax, writes the result out, and fetches that to collect the values. The softmax hardly does anything with each number, so it's one chop per carrot, over a million carrots.

*The sheet is cut into tiles. One tile is computed on the chip's strip. The softmax bracket reaches for the rest of the row, which isn't there, and flickers red.*

You might think of doing it one tile at a time and never sending the table out. The trouble is the softmax, because it divides each score by a total over the whole row, and we haven't seen the rest of the row yet.

*Two bars, 3 and 1, become shares: 3/4 and 1/4. The next tile brings a 4. The total beside them goes from 4 to 8, and the first two shares shrink by half together: 3/8, 1/8, 1/2. Tag: "illustration".*

But we can divide by the total so far, and keep a note of it. When the next tile arrives and the total turns out to be twice as large, we cut everything we've collected in half, and it's as if we'd known all along.

*The right lane's film. Tiles flare up on the chip and vanish, one after another across the sheet, which is only a dashed outline. A thin stream of results goes out. Corner: "FlashAttention, Dao, Fu, Ermon, Rudra and Ré, 2022".*

That's FlashAttention, from a group at Stanford and Buffalo. The big table never goes out to memory, and never even exists in one piece. In training, when the blame comes back down and needs those scores again, the program works them out a second time, because that's quicker than fetching them.

*The numbers land one by one. Arithmetic: 13% more. Traffic: 40.3 GB against 4.4. Time: 41.7 ms against 7.3. The lanes of the race run once more, now with the red trips visible.*

And there's the extra eighth. It does more arithmetic so that it can fetch about nine times less, and that's how it wins the race. The gain is for the attention step alone. Training a whole GPT-2 came out up to 1.7 times faster than with the best program they compared.

## 8 · Two ways to feed a chef

*The roof, large, with everything on it. The left lane's dot jumps along the slope, an arrow "ten times to the right, more than six times up". Tag: "size of the jump: from the paper; starting place: illustration".*

So how can such a fast chip spend most of its time doing nothing? It's quick at arithmetic, and we keep asking it to fetch things. On the roof you can see both ways out. We can find more work for every byte, as we did with company on the way up, or save ourselves the trips, like FlashAttention, and either way the dot moves to the right.

*The kitchen, once more, over the chip. The chef's knives are a blur, and the red strip has nearly gone. Then the camera turns to the pantry. The shelves fill with weights, floor after floor, until the last box doesn't fit through the ceiling.*

All this time, I've taken it for granted that everything we need is in the pantry, and that only the door is too narrow. But the pantry of an H100 holds eighty gigabytes, and the models people talk to today can be far larger than that. What do you do with a model that doesn't fit?

*End card: "Next: One Model, Ten Thousand GPUs".*

---

## For the video description

- **Look back:** in 2.10, the KV cache cut the number of climbs from half a million to a thousand. Why does that leave the chip with *less* to do per byte?
- **Predict it:** you multiply two tables that are 300 numbers wide and high. How many operations per byte? (About 100, a third of the side.) Is an H100 waiting for memory or for arithmetic? (Memory: 100 is below 295.)
- **Try it:** time a matrix multiplication and the sum of two long lists at growing sizes, and draw your own computer's roofline.
- **The two speeds:** NVIDIA H100 SXM, 16-bit numbers (FP16 or BF16), 989 trillion operations a second *without* sparsity, which is half the figure on the data sheet, and 3.35 terabytes a second. Other formats and other versions of the chip have another corner.
- **Fine print:** the dots for GPT-2 are the most the roof allows, calculated from the sizes; real programs stay below it. An operation is one multiplication or one addition. For every multiplication we count one addition, and we count the result being written back. The flat roof is for matrix arithmetic. Everything else has a lower ceiling, but at so few operations per byte it's the slope that decides. "Nine hundred wide" and "past the corner" assume that the pieces fit into the memory on the chip; larger tables are cut into tiles, and some numbers are fetched more than once. A word that's writing also looks up its notes from 2.10, which are fetched too, and used once. The race is attention, forwards and backwards, for GPT-2 medium with 1,024 words on an A100, the generation before the H100. The two programs add things up in a different order, so the last digits can differ (1.4). The comparison for a whole training run is with Megatron-LM; against Hugging Face's program it was about three times faster.
- **Read a page:** page 6 of the FlashAttention paper. Look at the small table on the left of Figure 2, and find the row that decides the race.
- **Papers:** Williams et al. 2008, [*Roofline*](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2008/EECS-2008-134.pdf) · Dao et al. 2022, *FlashAttention*, [arXiv:2205.14135](https://arxiv.org/abs/2205.14135) · Gholami et al. 2024, *AI and Memory Wall*, [arXiv:2403.14123](https://arxiv.org/abs/2403.14123)
- **More:** Austin et al. 2025, [*How to Scale Your Model*](https://jax-ml.github.io/scaling-book/roofline/) · Horace He, [*Making Deep Learning Go Brrrr*](https://horace.io/brrr_intro.html)
