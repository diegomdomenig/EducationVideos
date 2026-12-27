# 4.5 · One Model, Ten Thousand GPUs

- **Draft 1, before the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- We trained nothing. Every sum follows from a model of 70 billion numbers, an 80-gigabyte chip and a wire of 50 gigabytes per second, by [`experiments/ring.py`](experiments/ring.py). The minute of calculating in section 6 is invented, and its curve carries the tag "illustration". What happened in the real run comes from the Llama 3 paper. Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The chip.** A dark square tile with a glass tank inside. The tank is its memory, always drawn to the same scale: 80 gigabytes.
- **The load.** Five stacked slabs, everything one model needs while it learns: working weights, blame, exact weights, and Adam's two. It opens the video, stands in every chip as a copy, and in the end lies thinly spread over all of them.
- **The ring**, the shot to remember. Four chips at the corners of a round track, and four coloured trays moving round it all at once, their numbers growing as they go. It returns with thousands of chips as one circle of light.
- **The gold rim.** A tray gets it when its total is finished. Gold isn't used for anything else here, except the question in section 3.
- **The tower** of 2.1, in section 7, for the ways of cutting: down through its tables, across between its floors, or copied whole with the pages shared out. No cube, because in 4.4 the cube stands for a matrix multiplication.
- The four trays differ in pattern as well as in shade (warm greys and ochres). Blue is only the river, and appears once, in section 7. Red is for what doesn't fit and what fails.

---

## 1 · It doesn't fit

*Within half a second: one chip, large, its glass tank glowing and empty: "80 GB". Above it hangs a single small cell, one weight. Label: "70 billion of these".*

Here's a chip that was built for training language models, and this is its memory, eighty gigabytes of it. I'd like to use it to train a model with seventy billion weights, so let's see what has to go in.

*The cell gets company, slab by slab, with a byte counter beside it: a rough copy (2), its blame (2), an exact copy (4), then Adam's two running averages (4 + 4). The counter stops at 16.*

For every weight there's a working copy, which is rounded to two bytes because that's quicker to calculate with, and there's its blame, which takes two more. The nudges are so small that they'd get lost in the rounding, so we also keep an exact copy, in four bytes. And then Adam wants its two running averages for each weight, at four bytes apiece.

*The little stack multiplies into five huge slabs. They pour into the tank, which is full before the first slab is half in. The rest towers out of the top of the frame, red above the rim. "16 bytes × 70 billion = 1,120 GB".*

That's sixteen bytes for a single weight, and for seventy billion of them it's more than a terabyte, fourteen times what the chip can hold.

*The view pulls back: the tank becomes one point of light in a hall of thousands, row upon row. Title.*

And yet models of this size do get trained, on thousands of chips like this one, none of which has ever held the whole thing. So how do you train a model that doesn't fit on any computer?

## 2 · Four readers

*The load shrinks until it fits. It splits into four copies, which drop into four chips. A stack of pages is dealt out between them.*

I'm going to cheat for a moment and pretend that it does fit, because there's a second problem, and solving that one will nearly solve the first. A single chip would be reading for centuries. So we give every chip its own copy of the model, and deal out the pages between them.

*Each chip lights up over its own pages. White blame arrows run down, and leave a list of four numbers in each: 3 1 4 2 · 1 2 5 0 · 4 1 1 3 · 2 3 2 3. Tag: "illustration".*

Let's take four chips, and a model with only four weights. Each chip reads its own pages and works out the blame, and because the pages were different, they've come to four different lists.

*Each copy takes a step by its own list. The four copies drift apart, and turn into four different models. Rewind.*

If each of them now took a step by its own list, we'd soon have four different models. What we want is one step, by the average of all four, as if a single chip had read everything. So before anybody moves, every chip needs the total of every column.

## 3 · The busiest wire

*Three lists fly into chip A, one after the other, down a single wire. The totals appear: 10 7 12 8. Then they go out again, one after the other.*

The obvious way is to put one chip in charge. The others send it their lists, it adds them up, and it sends the totals back. With four chips, that's fine.

*The wire swells until it fills the frame, a glass tube with light creeping through. Beside it, the chip's own memory as a river mouth, 67 times as wide.*

But last time, a chip was often stuck waiting at the door to its own memory, and the wire to another machine is far narrower still. It carries fifty gigabytes a second, about a sixty-seventh of what comes through that door.

*The four chips become ten thousand, all of them with a thread of light to the one in the middle. It glows, and the others are dark. A clock starts. "140 GB × 9,999".*

And for our real model, one list of blame is a hundred and forty gigabytes. With ten thousand chips, nearly all of those lists have to squeeze in through the one wire of the chip in charge. How long do you think the others will be waiting?

**[pause, three seconds]**

*The clock spins, and stops at 7 h 47 min. "one way".*

It's nearly eight hours, and then the totals still have to go out again. That's for one step, and a long training run takes about a million of them.

*The threads flicker out. Ten thousand unused wires light up faintly between neighbours.*

Meanwhile, thousands of other wires have hardly been used at all. Could we keep all of them busy, all of the time?

## 4 · The ring

*The shot to remember. Four chips on a round track, A to D. Every list falls apart into four trays, each with its own pattern, and one tray per chip lights up: A's first, B's second, C's third, D's fourth.*

Let's put our four chips in a circle, where each one only ever talks to its neighbour on the right. And let's cut every list into four pieces, so that everybody has something different to send.

*Only the first tray is lit. It leaves A with 3. At B it drops onto the 1: 4. At C, onto the 4: 8. At D, onto the 2: 10. Gold rim.*

Follow just the first piece. It leaves this chip as a three, and the neighbour adds its own one, which makes four. The next one adds four, and the last one adds two. So after three hops the total is ten, and it's finished.

*Rewind. Now all four trays go at once, and nobody is ever idle. Three beats, with the numbers growing. On the third, all four rims turn gold together: 10 at D, 7 at A, 12 at B, 8 at C.*

While that piece was on its way, the other three were travelling as well. So all four chips are sending all the time, and after the same three hops, all four totals are finished.

**[pause, one second]**

*Each chip holds one gold tray and three stale ones, which are dimmed. The gold trays set off again, and copy themselves at every stop. Three beats. Every chip: 10 7 12 8.*

They're just scattered, one on each chip. So we send them round once more, and this time everybody only copies. After three more hops, they all have the whole list.

*A tally beside chip A: six small trays, laid end to end against one whole list. They're as long as one and a half lists.*

Now count what a single chip has had to send. It sent six pieces, each a quarter of a list, which makes one and a half lists. If I make the ring twice as large, what happens to that number?

*Four more chips push into the circle. The trays split into eight thinner ones. A gold question mark hangs over the tally.* **[pause, four seconds]**

*Fourteen thin trays fall into the tally: one and three quarters. Then the circle fills up, 16, 100, 1,000, 10,000 chips, a hoop of light, and the tally creeps towards a line marked "2" and never reaches it.*

There are fourteen hops now, but every piece is only half as big, so it's one and three quarters. Whatever I add, it never gets to two. You go round the ring twice, so you send the list almost twice, however large the circle is.

*The clock of section 3 beside the hoop. 280 GB ÷ 50 GB per second. It ticks to 5.6 seconds. The eight hours stand grey beside it.*

So with ten thousand chips and our real model, the same wires that needed eight hours can do it in under six seconds.

**[pause, two seconds]**

*A lit page: Patarasuk and Yuan 2009. The marker underlines "bandwidth optimality". Then the hoop again, with one hiccup running round it like a wave.*

In 2009, two computer scientists at Florida State University proved that no method gets by with sending less altogether, and the ring shares it out evenly. What does grow is the number of hops, to nearly twenty thousand, and a tiny delay at each of them adds up. That's why large systems use smaller rings, or patterns with fewer hops.

## 5 · Stop halfway

*The four chips again, zoomed out so that each tank shows its full load: five slabs, four times over. A lens passes over all four: the slabs are identical, down to the last cell.*

I still owe you a terabyte, though. Look at what's in those four memories. Every chip has the same weights and the same running averages from Adam, and they all do the same sums to take the same step. With ten thousand chips, we'd be storing everything ten thousand times.

*The ring runs again, and freezes after the third beat: one gold tray on each chip.*

So let's go back to the ring and stop it here, halfway, when each chip has just one finished piece. Is there anything it could already do?

**[pause, four seconds]**

*Chip D takes its step for its own piece alone. Three quarters of its Adam slabs are never touched. They turn to glass, and drain away. The same happens in the other chips.*

It has the whole total for its own quarter, so it can take the step for that quarter. For that, it only needs Adam's averages and the exact copies of those weights, and it never looks at the other three quarters. So why store them?

*The second lap: the trays now carry new weights instead of blame totals. The counter of sent bytes ends where it did before: 280 GB.*

Then comes the second lap, but instead of the totals, the chips pass round the weights they've just updated. Those take up as much room as the blame did, so we've thrown away most of what was in every memory, and it costs us nothing on the wire.

*A lit page: Rajbhandari et al. 2019, "ZeRO". On it, a bar for the memory of one chip, shrinking in steps: 16 bytes, 4 bytes, and further.*

Four researchers at Microsoft published this in 2019 as ZeRO, short for zero redundancy, and they went further.

*A single floor of the machine flows in from the neighbours as thin slices, glows while a page passes through, and evaporates. The next floor comes in.*

Even the working copy can be cut into slices, with one for each chip. When a chip gets to a floor of the model, it borrows the missing slices from the others, uses them, and forgets them again. That does cost something, because it has to borrow them on the way up and again on the way down, which makes three trips round the ring instead of two.

*The load of section 1, towering out of the frame. It's sliced into 32 and sinks into 32 tanks. Every tank is less than half full: 35 GB.*

But look at what it does to our terabyte. Thirty-two chips now hold thirty-five gigabytes each, with room left for the pages. And the model doesn't fit on any of them, because it's never all in one place.

## 6 · Twice the chips

*One step as a strip of time: a long white bar, "calculate, 60 s", and a short grey one, "send, 6 s". Tag: "illustration".*

So does twice the chips mean twice the speed? Let's say that with a thousand chips, a step takes a minute of calculating and six seconds of sending, one after the other.

*The chips double, and double again. The white bar halves each time, and the grey bar doesn't move. At 10,000 chips they're equally long.*

If we split the same pages between ten thousand chips, the calculating shrinks to six seconds. The sending doesn't shrink at all, because the list is as long as ever.

*A chart: chips to the right, speed upwards. A dashed line goes up to 10. The curve bends away under it and lands on 5.5. Tag: "illustration".*

So with ten times the chips, we're only five and a half times as fast, and every chip spends half its life waiting for the wire. You can hide some of that by sending while you calculate, or give everybody more pages, but beyond some point, reading more before each step helps less and less.

## 7 · The whole hall

*The tower of 2.1, large. A blade of light goes down through the tables on every floor and parts them into strips, with sparks jumping across the gap at each floor. They close again. Then the blade goes across, and the tower comes apart between two floors, with only the blue rivers running from the lower part into the upper one.*

There are two more ways to cut, and the wires decide which one you'd choose. You can cut every table into strips, but then the chips have to swap results on every floor, so they'd better sit in the same box, where the wires are much faster. Or you can cut between the floors, and then only the rivers have to cross.

*Eight tiles click into a box. Sixteen boxes stack up to a tower. The tower multiplies, 128 of them, and they swing into a huge circle. "8 × 16 × 128 = 16,384". Citation: Llama Team 2024, Table 4.*

For its largest Llama 3, in 2024, Meta used all of them. Eight chips in a box shared each table, sixteen boxes shared the floors, and there were a hundred and twenty-eight such towers, each with its own pages. That's more than sixteen thousand chips, but only a hundred and twenty-eight at a time have to agree on a list.

*The circle turns, one step after another, like a slow heartbeat. In one tower, one tile goes red. The whole circle stops, and dark spreads through the hall.*

And then one of them breaks. Everybody is waiting for a piece that's never going to come, and we've been so careful to throw away all the spare copies.

*A strip of 54 days across the frame. Small red ticks drop onto it, thicker and thicker: 419. Citation: Llama Team 2024, section 3.3.4.*

How often does that happen? Over fifty-four days, Meta counted four hundred and nineteen unexpected interruptions, or one about every three hours, day and night. Most were put down to the hardware.

*Every tile drops a small bright sheet into a store below. A red tile: the circle stops, winds back to the last row of sheets, the tile is swapped, and off it goes.*

So every now and then, all the chips save their pieces to disk, and when one dies, everybody goes back to the last save. And still, more than ninety percent of the time went into useful training.

## 8 · Where is it?

*The hall from above, the circle beating. The five slabs of the load appear as a ghost over all the tiles, as thin as breath, and sink into them. One tile comes close: a sliver of each slab, and a borrowed floor passing through.*

So how do you train a model that doesn't fit on any computer? You never put it on one. Each chip looks after a small piece of it, borrows the rest when it's needed, and passes on what the others have to know, in two or three trips round the ring.

*One tray, close up. In it a single number, sixteen bits long, going round. The last eight bits dim, and it moves twice as fast. A question mark. End card: "Next: How Far Can You Round a Model?"*

And nearly everything we've counted, the memory and the seconds on the wire, came down to how many bytes we spend on a number. We took two for the working copy, more or less without asking. What if one would do, or even half of one?

---

## For the video description

- **Look back:** in 3.2, what are the two running averages that Adam keeps for each weight? And in 4.4, why does the fastest chip spend so much time waiting?
- **Pause and check:** a ring of five chips has a list cut into five pieces. How many hops does it take, and how much does each chip send? (Eight hops, and eight fifths of a list.)
- **Try it:** simulate the ring with plain Python lists and count the pieces. Ours is [`experiments/ring.py`](experiments/ring.py). Then stop it halfway and see who holds what.
- **Fine print:** "GPU" and "chip" mean the same thing here, and "blame" is the gradient. A gigabyte is a billion bytes. The sixteen bytes are for the usual mixture of rounded and exact numbers; exact numbers throughout come to sixteen as well (4 + 4 + 8), and some systems keep the blame in four bytes too, which makes 1,400 gigabytes. On top of that come the notes a chip takes on the way up for use on the way down, which depend on how much it reads at once. Fifty gigabytes a second is a wire of 400 gigabits at full speed, which real transfers don't quite reach, and it can send and receive that much at the same time. The chip in charge is the worst case: collecting in pairs, like a knock-out tournament, is far quicker, though it still leaves many wires idle. The proof from 2009 is about the amount that has to be sent, not about the number of hops. The totals are divided by the number of chips to get the average. When we say that stopping halfway costs nothing extra, the chips send updated weights in two bytes, like the blame. Borrowing the weights, once on the way up and once on the way down, makes three trips instead of two, 420 gigabytes instead of 280; Llama 3's version keeps the borrowed weights until the way down, and saves that trip. The minute of calculating is invented. Real systems send while they calculate, which hides the wire until calculating gets quicker than sending. In Llama 3's run, the step was kept at 16 million tokens when the chips were doubled from 8,000 to 16,000, and the share of the chips' peak speed that was put to use fell only from 43 to 41 percent. The sixteen thousand chips are for its main setting. "Interruptions" are stops of the whole job; about 78 percent were put down to confirmed or suspected hardware trouble. Many of the four hundred and nineteen were handled without anybody getting up: people had to step in in earnest only three times.
- **Read a page:** page 13 of the Llama 3 paper, with the table of everything that broke.
- **Papers:** Rajbhandari et al. 2019, *ZeRO*, [arXiv:1910.02054](https://arxiv.org/abs/1910.02054) · Llama Team 2024, *The Llama 3 Herd of Models*, [arXiv:2407.21783](https://arxiv.org/abs/2407.21783) · Patarasuk & Yuan 2009, [*Bandwidth Optimal All-reduce Algorithms for Clusters of Workstations*](https://www.cs.fsu.edu/~xyuan/paper/09jpdc.pdf) · Gibiansky 2017, [*Bringing HPC Techniques to Deep Learning*](https://andrew.gibiansky.com/blog/machine-learning/baidu-allreduce/) · Shoeybi et al. 2019, *Megatron-LM*, [arXiv:1909.08053](https://arxiv.org/abs/1909.08053) (cutting the tables) · Huang et al. 2018, *GPipe*, [arXiv:1811.06965](https://arxiv.org/abs/1811.06965) (cutting between the floors) · Hugging Face, [*The Ultra-Scale Playbook*](https://huggingface.co/spaces/nanotron/ultrascale-playbook)
