# 4.5 · One Model, Ten Thousand GPUs

- **Draft 2, after the audit, and as spoken.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- We trained nothing. Every sum follows from a model of 70 billion numbers, an 80-gigabyte chip and a wire of 50 gigabytes per second, by [`experiments/ring.py`](experiments/ring.py). What we made up carries a tag in the picture: the small lists, the minute of calculating, the delays, the gain from one step, and the days on which the real run stopped. What happened in the real run comes from the Llama 3 paper. Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The chip.** A dark square tile with pins and a glass tank inside. The tank is its memory, 80 gigabytes from bottom to top.
- **The load.** Five stacked slabs, everything one model needs while it learns: working copy, blame, finer copy, and Adam's two. It opens the video, stands in every chip as a copy, and in the end sinks into the whole hall.
- **The ring**, the shot to remember. Four chips at the corners of a track, and four patterned pieces moving round it all at once, their numbers growing as they go. It returns with thousands of chips as one circle of light.
- **The gold rim.** A piece gets it when its total is finished. Gold isn't used for anything else here, except the open questions.
- **The building** of 2.1, in section 7, for the ways of cutting: down through its tables, or across between its floors. No cube, because in 4.4 the cube stands for a matrix multiplication.
- The four pieces differ in pattern as well as in shade. Blue is only the river, and appears once, in section 7. Red is for what doesn't fit and what fails.

---

## 1 · It doesn't fit

*Within half a second: one chip, large, "80 GB" in its glass tank. It shrinks and becomes one of fourteen.*

Here's a chip that was built for training language models, and this is its memory, eighty gigabytes of it. The model I'd like to train needs fourteen times that, so let's see what has to go in.

*A field of small cells, "70 billion weights". One of them is picked out, and gets company cell by cell, with a byte counter below: 2, 4, 8, 12, 16.*

It has seventy billion weights. For every one of them, in a common setup, there's a working copy, which is rounded to two bytes because that's quicker to calculate with, and there's its blame, which takes two more.

The nudges are so small that they'd get lost in the rounding, so we also keep a finer copy, in four bytes. And then Adam wants its two running averages for each weight, at four bytes apiece.

*The cells become slabs and pour into a tank, which is full a little over half-way through the first one. The view pulls back: the rest towers far above the rim. "16 bytes × 70 billion", "1,120 GB" in red.*

That's sixteen bytes for a single weight, and for seventy billion of them it's more than a terabyte.

*A hall of chips, row upon row to the horizon. The lights sink, and the title appears above it.*

And yet models of this size do get trained, on thousands of chips like this one, none of which has ever held the whole thing. So how do you train a model that doesn't fit on any computer?

## 2 · Four readers

*The slabs are squeezed until they fit. "let's pretend". Beside the one chip, a pile of pages grows out of the frame.*

I'm going to cheat for a moment and pretend that it does fit, because there's a second problem, and solving that one will nearly solve the first.

*Four chips drop in, and the pages are dealt out between them.*

A single chip would be reading for centuries. So we give every chip its own copy of the model, and deal out the pages between them.

*The tanks turn into four bars each, one per weight. The pages are read, white blame arrows run down, and leave a list under each chip: 3 1 4 2 · 1 2 5 0 · 4 1 1 3 · 2 3 2 3. Tag: "illustration".*

Let's take four chips, and a model with only four weights. Each chip reads its own pages and works out the blame, and because the pages were different, they've come to four different lists.

*Each chip takes a step by its own list, and the bars stop matching: "four different models". Back again, and one step by the average: "still one model".*

If each of them now took a step by its own list, we'd soon have four different models. What we want is one step, by the average of all four, as if a single chip had read everything.

*The four lists stack up to a table. Under its columns, four gold question marks: "totals", "÷ 4 = average".*

That average is the total divided by four. So before anybody moves, every chip needs the total of every column.

## 3 · The busiest wire

*Three lists run into chip A, one after the other, down a single wire. The totals count up to 10 7 12 8, and go out again.*

The obvious way is to put one chip in charge. The others send it their lists, it adds them up, and it sends the totals back. With four chips, that's fine.

*Drawn to scale: a wide stream of light, "the door to its own memory, 3,350 GB a second", and under it one thin thread, "the wire to another machine, 50 GB a second".*

But last time, a chip was often stuck waiting at the door to its own memory, and the wire to another machine is far narrower still. It carries fifty gigabytes a second, about a sixty-seventh of what comes through that door.

*Ten thousand points round one chip, with sparks creeping inwards. "one list: 140 GB". A gold question mark.*

And for our real model, one list of blame is a hundred and forty gigabytes. With ten thousand chips, nearly all of those lists have to squeeze in through the one wire of the chip in charge. How long do you think the others will be waiting?

**[pause, two seconds]**

*Two clocks run: 7 h 47 min to collect, and as much again to send the totals back.*

It's nearly eight hours, and then the totals still have to go out again, which takes just as long.

*A knock-out sketch with 32 chips: sparks climb the tree in pairs, and come down again. "14 rounds in, 14 rounds out", "78 seconds". Rewind to the first round: every second chip goes dark, "nothing left to send". Then a line of light joins all the neighbours.*

You could collect in pairs instead, like a knock-out tournament, and that brings the whole job down to a little over a minute. But after the first round, half of the chips have nothing left to send. Could we keep all the wires busy, all of the time?

## 4 · The ring

*The shot to remember. Four chips on a track, A to D. Every list falls apart into four pieces, each with its own pattern.*

Let's put our four chips in a circle, where each one only ever talks to its neighbour on the right. And let's cut every list into four pieces, so that everybody has something different to send.

*Only the first piece is lit. It leaves A with 3. At B, "+1": 4. At C, "+4": 8. At D, "+2": 10. Gold rim, and "3 + 1 + 4 + 2 = 10".*

Follow just the first piece. It leaves this chip as a three, and the neighbour adds its own number, a one, which makes four. The next one adds four, and the last one adds two.

So after three hops the total is ten, and it's finished.

*Rewind. Now all four pieces go at once, in three beats with a rest after each, and a small "+" shows what every chip adds. On the third beat, all four rims turn gold: 10 at D, 7 at A, 12 at B, 8 at C.*

While that piece was on its way, the other three were travelling as well. So all four chips are sending all the time, and after the same three hops, all four totals are finished.

*The stale pieces are dimmed. The gold ones set off again and copy themselves at every stop. Every chip: 10 7 12 8.*

They're just scattered, one on each chip. So we send them round once more, and this time everybody only copies. After three more hops, they all have the whole list.

*A tally in the middle: the six pieces chip A has sent, laid end to end against one whole list. "1½ lists". Then the ring as a circle, with the tally beside it and a gold question mark.*

Now count what a single chip has had to send. It sent six pieces, each a quarter of a list, which makes one and a half lists. If I make the ring twice as large, what happens to that number?

**[pause, three seconds]**

*Eight chips: one and three quarters. Then 16, 100, 1,000, 10,000, a hoop of light, while the tally creeps towards "2 lists" and never gets there.*

There are fourteen hops now, but every piece is only half as big, so it's one and three quarters. Whatever I add, it never gets to two. You go round the ring twice, so you send the list almost twice, however large the circle is.

*Three bars race: 15 h 33 min shoots out of the frame, the tournament's 78 seconds is long, the ring's 5.6 seconds is a stub, in gold.*

So what would have taken a single chip more than fifteen hours, and the tournament over a minute, takes the ring under six seconds, if only the speed of the wires counts.

*The title page of the paper, with the marker on its first words, and beside it a ring in which everybody sends the same.*

In 2009, two computer scientists at Florida State University proved that no method gets by with sending less altogether, and the ring shares it out evenly.

*The hoop with "19,998 hops", and a pulse running round it. Two bars: for a list like ours, the red delays are the small part, and for a short list they're nearly everything. Tag: "illustration".*

What does grow is the number of hops, to nearly twenty thousand, and each one adds a tiny delay. For a list as long as ours that's bearable, but for a short one the delays would take over, so there are other patterns with fewer hops.

## 5 · Stop halfway

*Four chips with full tanks. A line of light scans all four: "four times the same". Then the view pulls back over hundreds of them.*

I still owe you a terabyte, though. Look at what's in those four memories. Every chip has the same weights and the same running averages from Adam, and they all do the same sums to take the same step. With ten thousand chips, we'd be storing everything ten thousand times.

*The ring runs again, and stops after the third beat: "halfway", one gold piece on each chip, and a gold question mark.*

So let's go back to the ring and stop it here, halfway, when each chip has just one finished piece. Is there anything it could already do?

**[pause, two seconds]**

*The four tanks. In each, one quarter gets a gold frame, a different one every time. "never looked at": the other three quarters of Adam's averages and of the finer copy drain away.*

It has the whole total for its own quarter, so it can take the step for that quarter. For that, it only needs Adam's averages and the finer copies of those weights, and it never looks at the other three quarters. So why store them?

*The second lap: "new weights". Then "still 280 GB, sent by each chip".*

Then comes the second lap, but instead of the totals, the chips pass round the weights they've just updated. Those take up as much room as the blame did, so we've thrown away most of what was in every memory, and it costs us nothing on the wire.

*The title page of ZeRO. Beside it, the memory each weight takes in every chip: 16 bytes sink to 4, and then to 2. Tag: "with many chips".*

Four researchers at Microsoft published this in 2019 as ZeRO, short for zero redundancy. The ring is my way of picturing it, and they went further.

*One chip that holds only a quarter of each floor. Floor by floor, the other three quarters fly in from the other chips, a page passes through, and they fade.*

Even the working copy can be cut into slices, with one for each chip. When a chip gets to a floor of the model, it borrows the missing slices from the others, uses them, and forgets them again.

*Bars of laps. Before: two, 280 GB. Now: three, 420 GB.*

That does cost something, because it has to borrow them on the way up and again on the way down, which makes three laps of the ring instead of two.

*The terabyte of section 1 is cut into 32 slices, which sink into 32 tanks: "32 chips, 35 GB each". Pages move in above them, and sparks run between the chips.*

But look at what it does to our terabyte. Thirty-two chips now hold thirty-five gigabytes each, with room left for the pages. The model still wouldn't fit on any of them, and it doesn't have to, because it's never all in one place.

## 6 · Twice the chips

*A ring of sixteen chips becomes one of 32: "twice the speed?" Then one step as a strip of time: "calculate, 60 s", "send, 6 s", 66 s. Tag: "illustration".*

So does twice the chips mean twice the speed? Let's say that with a thousand chips, a step takes a minute of calculating and six seconds of sending, one after the other.

*A second strip: 30 s and 6 s, 36 s. "1.8× as fast".*

Split the same pages between two thousand, and the calculating is halved. But the sending doesn't shrink at all, because the list is as long as ever. So sixty-six seconds become thirty-six, which is only about one point eight times as fast.

*A third one: 6 s and 6 s. Then a chart: a dashed line, "twice the chips, twice the speed", and the real curve bending away under it, down to 5.5×.*

With ten thousand chips, the calculating is down to six seconds as well. That's ten times the chips for five and a half times the speed, and every chip spends half its life waiting for the wire.

*A growing pile of pages, and a curve that flattens: "what one step gains". Tag: "illustration".*

You could give everybody more pages instead, but beyond some point, reading more before each step helps less and less.

## 7 · The whole hall

*The building of 2.1, with its rivers. Three blades of light go down through it, and it parts into four strips, with sparks crossing the gaps on every floor: "same box, fast wires".*

There are two more ways to cut, and the wires decide which one you'd choose. You can cut every table into strips, but then the chips have to swap results on every floor, so they'd better sit in the same box, where the wires are much faster.

*It closes again. A blade goes across, and only the rivers join the two halves. The upper one is dark. Then small batches climb through, one behind the other, and it lights up.*

Or you can cut between the floors, and then only the rivers have to cross. But the upper floors have nothing to do until the lower ones are done, so you send many small batches through, one behind the other.

*Eight chips in a box. Sixteen boxes stacked up to a tower. A hundred and twenty-eight towers in a huge circle: "8 × 16 × 128 = 16,384 chips". Citation: Llama Team 2024, Table 4.*

For its largest Llama 3, in 2024, Meta used all of them. Eight chips in a box shared each table, sixteen boxes shared the floors, and there were a hundred and twenty-eight such towers, each with its own pages.

*A long bar, "the list for the whole model", is cut into 128. One sliver drops out: "128 times shorter".*

That's more than sixteen thousand chips. And because each of them looks after less than a hundredth of the model, the list it has to agree on is more than a hundred times shorter.

*The circle beats like a heart. One box goes red, and the whole circle goes dark.*

And then one of them breaks. Everybody is waiting for a piece that's never going to come, and we've been so careful to throw away all the spare copies.

*A strip of 54 days fills with red dots, and a counter runs up to 419: "unexpected stops of the whole job". Then a bar: "more than 3 in 4: hardware, confirmed or suspected". Citation: Llama Team 2024, section 3.3.4. Tag: "days: illustration".*

Over fifty-four days, Meta counted four hundred and nineteen times that the whole job stopped unexpectedly, which is about once every three hours. More than three in four were put down to hardware, confirmed or suspected.

*A store in the middle of the circle. A small page from every tower flies into it. A box goes red and all is dark; the pages fly back, and the circle beats again. A bar: "more than 90% useful time".*

So every now and then, all the chips save their pieces to disk, and when something breaks, everybody goes back to the last save. And still, more than ninety percent of the time went into useful training.

## 8 · Where is it?

*The hall, with the five slabs standing over it. They grow wide and thin, and sink into the chips, which take on their colours.*

So how do you train a model that doesn't fit on any computer? You never put it on one. Each chip looks after a small piece of it, borrows the rest when it's needed, and passes on what the others have to know, in two or three laps of the ring.

*One number, sixteen bits long, inside a ring with pieces going round: "2 bytes". Left and right of it, two full columns: "memory, 140 GB" and "on the wire, 5.6 s". Half of the bits go dark, "1 byte", and half of the rest, "half a byte", with a gold question mark, and both columns sink with them. End card: "Next: How Far Can You Round a Model?"*

And nearly everything we've counted, the memory and the seconds on the wire, came down to how many bytes we spend on a number. We took two for the working copy, more or less without asking. What if one would do, or even half of one?

---

## For the video description

- **Look back:** in 3.2, what are the two running averages that Adam keeps for each weight? And in 4.4, why does the fastest chip spend so much time waiting?
- **Pause and check:** a ring of five chips has a list cut into five pieces. How many hops does it take, and how much does each chip send? (Eight hops, and eight fifths of a list.)
- **Try it:** simulate the ring with plain Python lists and count the pieces. Ours is [`experiments/ring.py`](experiments/ring.py). Then stop it halfway and see who holds what.
- **Fine print, the memory:** "GPU" and "chip" mean the same thing here, and "blame" is the gradient. A gigabyte is a billion bytes. The sixteen bytes are for a common mixture of rounded and finer numbers. Four-byte numbers throughout come to sixteen as well (4 + 4 + 8). Llama 3 adds up its blame in four bytes, which would make 1,400 gigabytes for our model. On top of that come the notes a chip takes on the way up for use on the way down, which depend on how much it reads at once. "Centuries" is our estimate: about 500 years for one chip to read what Llama 3 read.
- **Fine print, the ring:** fifty gigabytes a second is a wire of 400 gigabits at full speed, which real transfers don't quite reach, and it can send and receive that much at the same time. All our times count only that speed. The delays depend on the network; for our list, we'd guess that twenty thousand hops add between a fifth of a second and a second. The proof from 2009 is about the amount that has to be sent, not about the number of hops. When we say that stopping halfway costs nothing extra, the chips send updated weights in two bytes, like the blame. Llama 3's version keeps the borrowed weights until the way down, which saves the third lap.
- **Fine print, the speed:** the minute of calculating is invented. Real systems send while they calculate, which hides the wire until calculating gets quicker than sending. In Llama 3's run, the step was kept at 16 million tokens when the chips were doubled from 8,000 to 16,000, and the share of the chips' peak speed that was put to use fell only from 43 to 41 percent.
- **Fine print, the real run:** the sixteen thousand chips are for Llama 3's main setting, and the paper doesn't say how many ran during the 54 days. Its list for one of 128 slices would be about 6 gigabytes in two bytes, a quarter of a second for two laps (our sum). The 419 are stops of the whole job, not broken chips, and some were due to software; about 78 percent were put down to confirmed or suspected hardware trouble. All but three were handled without major manual work.
- **Read a page:** page 13 of the Llama 3 paper, with the table of everything that broke. Its first row has a slip: 148 of 419 is 35 percent, not 30.
- **Papers:** Rajbhandari et al. 2019, *ZeRO*, [arXiv:1910.02054](https://arxiv.org/abs/1910.02054) · Llama Team 2024, *The Llama 3 Herd of Models*, [arXiv:2407.21783](https://arxiv.org/abs/2407.21783) · Patarasuk & Yuan 2009, [*Bandwidth Optimal All-reduce Algorithms for Clusters of Workstations*](https://www.cs.fsu.edu/~xyuan/paper/09jpdc.pdf) · Gibiansky 2017, [*Bringing HPC Techniques to Deep Learning*](https://andrew.gibiansky.com/blog/machine-learning/baidu-allreduce/) · Shoeybi et al. 2019, *Megatron-LM*, [arXiv:1909.08053](https://arxiv.org/abs/1909.08053) (cutting the tables) · Huang et al. 2018, *GPipe*, [arXiv:1811.06965](https://arxiv.org/abs/1811.06965) (cutting between the floors) · Hugging Face, [*The Ultra-Scale Playbook*](https://huggingface.co/spaces/nanotron/ultrascale-playbook)
