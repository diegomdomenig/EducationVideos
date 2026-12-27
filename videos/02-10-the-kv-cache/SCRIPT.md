# 2.10 · Don't Read It Twice: The KV Cache

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- Nothing was trained. The counts are arithmetic, worked out in [`experiments/cache.py`](experiments/cache.py) from the published sizes of GPT-2 small and GPT-3. Sources are in [`FACTS.md`](FACTS.md).

**Objects that return**

- **The machine of 2.1**, drawn by its `machine.py`: strip, blue rivers, gallery (attention), workshops (MLP).
- **The page.** A sheet of 1,000 small cells, 25 lines of 40, one cell per word. A white light passes over a cell whenever that word goes up through the machine.
- **The climb counter.** One river going up through all the blocks is one climb.
- **The notes.** Beside a river, in every gallery, a small teal bar (key) with a violet block (value). On a page, the same pair in tiny form in the margin.
- **The staircase and the grid** of 2.3.
- **Colours:** orange asks, teal is found, violet is handed over, blue is only the river. Gold marks what's new or being talked about. Red is for notes that would be wrong, and for the hatching of the mask.

---

## 1 · Half a million

*Within half a second: a page of small cells, filling up. For every new cell, a white light runs over the whole page from the first line, and a counter races to 500,500.*

To write a thousand words, the machine we've just built has to read half a million.
Let's watch it write just three, and you'll see why.

*The page dives into 2.1's machine in the folded view, thirteen tiles at its foot. A pulse of light goes up all thirteen rivers, bars open over the last one, and "full" drops onto the strip. Counter: 13.*

Thirteen words go in, thirteen rivers climb to the top, and the bars over the last one give us "full".

*Fourteen rivers, and the counter jumps to 27. Then fifteen, and 42.*

We add that to the text and go round again, so now there are fourteen rivers, although thirteen of them start from words that the machine has only just read.
It writes a full stop, and for the next word it reads all fifteen.

*A handwritten letter. Before each new word, a light runs over it from the top.*

It's as if you were writing a letter, and before each new word you went back to the top and read the whole thing again.

*The page of cells, still racing. Then the title.*

Nobody would write like that, and yet the machines that people talk to every day write thousands of words. So how much of this work is really needed, and how do they get out of the rest?

## 2 · The staircase

*One river, alone, goes up through the machine. Label: "one climb". Then columns appear side by side: 1, 2, 3 … and grow into a staircase of a thousand.*

Let's see where the half million comes from. When one word goes up through the whole machine, I'll call that a climb.
We begin with a page that's empty except for a start mark. The first word takes one climb, the second takes two, and the last of our thousand takes a thousand.

*"When it trains": the whole staircase of 2.3 lights up in one flash. "When it writes": it lights up column by column.*

You've met this staircase before. In training, the mask let us have all of its steps in a single pass.
But when the machine writes, each word has to be there before the next one can be guessed, so we pay for every step on its own.

*A second staircase, upside down, slides onto the first. A rectangle, 1,000 by 1,001. It splits again: 500,500.*

To add them up, turn a second copy upside down and set it on top. Together they make a rectangle, a thousand wide and a thousand and one high, and half of that is five hundred thousand, five hundred climbs.

*Only the top of every column stays gold: 1,000. The rest greys out: 499,500. Then a light crosses the staircase, and every column flashes as one.*

Only a thousand of those took a word up for the first time. For each of them, there were about five hundred climbs by words that had been up before.
The machine does the climbs of one trip side by side, so it won't take five hundred times as long. But every one of those sums still has to be done, and somebody pays for the electricity.

## 3 · Can a note go stale?

*Close on the first gallery. Beside each river, a small blank slip appears.*

At your own desk, you'd make notes in the margin, and look at those instead of reading everything again. The machine could do the same, and write down what each word has worked out on its way up.

*2.3's sentence about the trophy, with rivers and a slip beside "it". "big" drops in, a pencil arrow runs back to "it", and the slip flickers red.*

But there's a good reason to be nervous about that, because the text keeps changing after the note was made.
Take the trophy that didn't fit in the suitcase "because it was too big". When you get to that last word, you go back and correct your idea of "it", and any note you'd made about it would be out of date.

*Our sentence again, thirteen rivers, and every slip flickers. "full" hangs above the end of the strip.*

Couldn't that happen to all of our notes?
You already have what you need to settle this. A new word is about to join at the end. What can it change in the rivers to its left?

**[pause, four seconds]**

*2.3's grid, 13 × 13, under its night. "full" drops. A new row slides in at the bottom, lit, and a new column at the right, dark except for its own square.*

Let's add it to our grid. The new word brings a row, for everything it looks at, and a column, for everyone who might look at it. But apart from its own square, that column is completely dark, because no word may look at a later one.

*The machine, with each block's grid beside it. The old rivers leave block 1 as before, and flow into block 2, whose grid has the same dark column. The view climbs, faster and faster, and the old rivers never flicker.*

So in the first block, every old word looks at exactly what it looked at before, and comes away with the same result.
That means the same thirteen rivers flow into the second block, where the new column is dark as well. And so on, all the way to the top.

**[pause, one second]**

*The slips turn solid. Then the trophy sentence: "big" drops in, and the slip beside "it" doesn't move.*

Not one digit in the old rivers can change. We only put the mask in to stop the machine from cheating, but it also means that once a river has been worked out, it's finished, whatever we write after it.
Even our note about "it" still holds, because that river never hears about "big".

*For three seconds the night lifts. The new column lights up, and the slips from the second block upwards turn red. Then night returns.*

Without the mask, every old word could look at the new one, and from the second block on, all of our notes would be wrong.

## 4 · What to write down

*The top of the machine, fourteen sets of bars. All but the last go out. Then the old rivers run dry, and only their beds are left.*

At the top, we only ever use the guess over the last word. So the old rivers matter for one reason, which is that the new word looks back at them in every block.

*One gallery, close. The new river at the right. Beside each dry bed hang three slips: orange, teal and violet.*

Of the three lists that every old word makes there, the query, the key and the value, which ones does it need?

**[pause, three seconds]**

*The new river's own orange arrow swings along the row. Teal keys light up as it passes, and violet blocks come back. The old orange slips fall away.*

It brings a query of its own, holds it against everybody's key, and collects their values. The old queries have already had their answers, so nobody needs those again.

*The machine: in every gallery, a teal and violet pair settles beside each old word. Label: "KV cache".*

So in every block, each word leaves its key and its value behind, and that's all we keep. It's called the KV cache, K for key and V for value, and a cache is a place for things that you'll want again.

*The shot to remember. The galleries are dark, and on every floor thirteen small teal and violet notes glow like windows at night. One blue river rises through them alone, with the camera beside it. In each gallery an orange beam sweeps left, the teal lights up in a wave, violet runs back into the river, and the river leaves its own pair behind as it climbs on. At the top the view pulls back to the whole tower. Counter: 1 climb. No narration.*

**[pause, eight seconds]**

A new word now takes one climb.

## 5 · Two machines, one page

*Two empty pages side by side, each with a counter under it. Left: "reads it all again". Right: "keeps notes". Tag: "real counts, blank words".*

Now let's put two machines side by side, with the same weights and the same page of a thousand words to fill. The one on the left reads everything again for each word, and the one on the right keeps notes.
I'll hand out climbs to both at the same rate, and stop them as soon as one page is full.

*The first six climbs, slowly. Right: six words, and six teal and violet marks in the margin. Left: the light runs over one cell, then two, then three.*

After six climbs, the one with the notes has written six words, and the other has written three.
By the time the first page is full, how far will the other one have got?

**[pause: the race, nine seconds. The right page fills line by line in an even flow. On the left, the light sweeps the same few cells over and over, and new cells come more and more slowly. Both counters run in step to 1,000 and stop.]**

*The left page: one full line, and four cells of the second. "44 words".*

Forty-four words, so it's only just begun the second line.

*The left machine runs on, very fast, until its counter stops at 500,500. The pages slide on top of each other and match.*

If we let it finish, and give both of them the same rolls of the dice, the two pages are the same, word for word.
You might expect to lose something by working from notes, but these are the same numbers that the machine on the left keeps working out, so there's nothing to lose.

## 6 · Is every word equally cheap?

*The tower with its glowing notes. One river climbs, then another, always the same height.*

You'll often hear that with a cache, every new word costs the same. That's nearly right, because each one takes a single climb, and the tower never gets any taller.

*The page, dark. An orange light sweeps over the keys that the new word has to read: 100 cells turn teal, then all 1,000.*

But in every block, there's more to look back at. The hundredth word has a hundred keys to compare with, counting its own, and the thousandth has a thousand.

*A solid column: "one climb, without the looking back". Beside it, grains of teal dust pour into a glass until they reach the same height: "6,702 looks".*

A single look is cheap. In the small GPT-2, the rest of the climb costs as much as nearly seven thousand of them.

*One bar per word, 1 to 1,000: an even base, with a thin teal wedge on top that reaches 15%. The axis stretches to the right, dashed after 1,024 ("GPT-2 stops here"), until the wedge is as tall as the base, near 6,700.*

So by the thousandth word, looking back adds about fifteen percent.
That's not much, but it keeps growing. If this machine could read on to word six thousand seven hundred, the looking back would cost as much as everything else together.

## 7 · The margin fills up

*One note, very close: 64 teal cells and 64 violet ones. The view pulls back: twelve pairs for twelve heads, then twelve floors of them. The count runs along: 128, 1,536, 18,432.*

The bigger price is in the margin. In the small GPT-2, a key is sixty-four numbers long, and so is a value. A word leaves one of each for all twelve heads, in all twelve blocks, and that comes to more than eighteen thousand numbers.

*The wall of cells grows to 96 heads and 96 blocks: 2,359,296. It shrinks to a tile, "cup", and four fat novels drop beside it. Caption: "2 bytes per number".*

GPT-3 follows nearly the same plan on a much larger scale, and there it's more than two million.
If every number takes two bytes, the notes on one single word fill as much memory as four copies of The Moonstone, our old friend from the first video.

*A page fills with 2,048 tokens, and a gauge beside it climbs to 9.7 GB. More pages come up, each with its own glowing margin.*

GPT-3 can look back over about two thousand tokens, so a full page of notes comes to nearly ten gigabytes.
And those notes belong to that one text. The weights are shared by everybody who uses the machine, but the next person needs a margin of their own.

*A tower: "GPT-3's weights, 350 GB". Beside it, slabs of notes pile up, one per conversation, until they stand as tall: 36.*

With thirty-six full conversations going on at once, the notes take up as much room as the machine itself.
A good deal of Part 10 is about paying this bill.

## 8 · Once is enough

*The opening shot again: the machine and our thirteen words. Thirteen rivers rise, leave their notes and run dry. Then "full" takes one river, and the full stop takes one. The counter reads 13, 14, 15, and beside it, in grey, 13, 27, 42.*

So why doesn't the thousandth word mean redoing the work for the first nine hundred and ninety-nine? Because nothing that comes later can reach back and change them.
When you press enter, the machine reads your text once, all of it together. From then on it's one river at a time, and what it goes back to is its notes.

*The strip, large, each tile with its number underneath, as in 2.1. Then a long word comes in. A thin cut of light hovers over it, moves left, moves right, and doesn't settle.*

I've been careless about one thing, though. I keep saying "word", but what goes up the machine, and what leaves its notes behind, is a token.
Our sentence was lucky, because each of its words happens to be exactly one. For a lot of what you type, it isn't that tidy. So when you type a word, what does the machine really see?

*End card: "Next: What a Model Sees Instead of Letters".*

---

## For the video description

- **Look back:** in 2.3, why could the river over "it" not depend on whether the last word was "big" or "small"? And in 2.2, what does each of the three lists do?
- **Pause and check:** both machines get ten climbs. How many words has each one written? (Ten, and four, because 1 + 2 + 3 + 4 = 10.)
- **Predict it:** you change the third word of a long text. Which notes can the machine still use? (Only those of the first two words. Everything from the third on has to be worked out again.)
- **Try it:** add a KV cache to your model from 2.9, check that the outputs match, and plot the speed-up against length.
- **Fine print:** we say "word" where models use tokens. A climb is one token going through the whole network once, often called a token-step. We count work, not seconds: computers do many climbs at once, so the real speed-up depends on the machine and is smaller than five hundred. The cache is exact on paper. In a real computer the sums may be done in another order, which can change the last digits (1.4). GPT-2 and GPT-3 can only look back over a fixed number of tokens, 1,024 and 2,048. The notes stay valid until that window is full, but in GPT-2, sliding the window along gives every word a new place, so the notes have to be made again. We count the multiplications in the big tables, the comparisons and the mixing, and leave out small things such as normalisation. For GPT-3 we assume two bytes for each number and notes for every token in every block. Some of its blocks look back over only part of the text. Many newer models save memory by letting heads share their keys and values (10.5).
- **Read a page:** page 3 of Pope et al., "Memory costs" and "Expected tradeoffs and challenges".
- **Papers:** Pope et al. 2022, *Efficiently Scaling Transformer Inference*, [arXiv:2211.05102](https://arxiv.org/abs/2211.05102) · Brown et al. 2020, *Language Models are Few-Shot Learners*, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) · Radford et al. 2019, [*Language Models are Unsupervised Multitask Learners*](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
