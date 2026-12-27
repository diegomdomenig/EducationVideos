# 10.7 · The Return of the Suitcase: Linear Attention and Mamba

- **Version 2, after the audit. Voice recorded.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- We trained nothing. The sums by hand, the sizes and the table that stores pictures are computed in [`experiments/brackets.py`](experiments/brackets.py), with the results in [`data/`](data). Everything that a paper measured is named on screen and sourced in [`FACTS.md`](FACTS.md).

**The thread.** Move one pair of brackets in attention, and the growing pile of notes collapses into one small table that never grows: the suitcase we gave up in Part 1. It smears as soon as things change, because it can only add. The viewer finds the cure, which is to read what's there and write only the difference, and then finds its limit, because erasing doesn't make more room. So today's models carry the suitcase and keep some of the notes.

**Objects that run through the video**

- **The three slabs.** Queries (orange edge), keys (teal), values (violet), each 128 cells one way and 120,000 the other. Seen at an angle, large, with real depth. The brackets are two pairs of bright, thick strokes that physically slide along the formula.
- **The small table.** First 2 by 2 with large tiles, then 64 by 256 cells as one glowing image, two colours meeting at zero. It lies inside 1.7's suitcase, seen from above, and whenever the table changes, the lamps in the case change with it.
- **The eight pictures.** Cup, bottle, suitcase, key, fish, house, tree, moon, 16 by 16 pixels each. **The shot to remember:** after two hundred writes, eight keys go into two tables. Out of one come eight grey ghosts that all look alike, and out of the other eight sharp pictures. Both are real output of our script.
- **The two walls.** 128 different pictures, each with its own key, the oldest at the top left. The wall of the improved table is noise at the top and clear at the bottom.
- **The tower that stays.** One tower through the whole of section 8. Its floors swap their contents between small suitcases and notes, and a single bar beside it moves.
- **Colours.** Orange asks, teal is found, violet is handed over, white bars are test results. Gold marks the moved brackets and the difference that gets written. Blue isn't needed.

---

## 1 · Three tables

*Within half a second: three slabs of cells fill the frame, a tall one, a wide one, a tall one. Light runs over them. Labels: "120,000 lines" on each.*

Here are three tables of numbers, and I'd like to multiply them together. Each has a hundred and twenty thousand lines, one for every token in the book we've been reading.

*Gold brackets close round the first two. They slide into each other, and a plain of cells unfolds until it fills the frame: 14,400,000,000. It folds up again. The brackets jump to the last two, which collapse into one small tile: 16,384. Both ways end in the same tall slab.*

If I begin with the two on the left, I get a table with more than fourteen billion cells, and if I begin with the two on the right, it has sixteen thousand. Yet in the end, both ways give exactly the same answer.

*The slabs take on their colours, orange, teal and violet, with their names. In the plain, 2.3's staircase lights up. Between the slabs, a dashed outline: "softmax", missing.*

What you're looking at is attention, with one piece missing. The three tables are the queries, the keys and the values, and the huge one is every word looking at every other word.

*The small tile floats to the middle and grows, and 1.7's suitcase opens round it. **Title.***

And the small one is an old friend that we gave up in Part One. Some of the largest models of 2026 have brought it back, while one lab tried it and changed its mind, and I'd like to find out why.

## 2 · Moving the brackets

*Two large notes from 2.2. "bottle": key 1, 0, value 0, 1. "cup": key 0, 1, value 1, 0. The orange question 1, 2 stands at the left.*

Let's take two notes from Part Two, one about a bottle that's getting emptier, and one about a cup that's getting fuller. The question is one, two, which means that it's mostly looking for a cup.

*The question visits both notes. Scores 1 and 2 light up. One violet block from "bottle", two from "cup". They add up: 2, 1.*

The usual way is to take the question to every note. It scores one with the bottle and two with the cup, so we take the bottle's value once and the cup's twice, which makes two parts fuller and one part emptier.

*A 2 × 2 table. The bottle's note drops into the top row: 0, 1. The cup's drops into the bottom row: 1, 0.*

Now let's pour both notes into a small table before anybody has asked. The key says which row to write in, and the value says what to write. The bottle writes nought, one into the first row, and the cup writes one, nought into the second.

*The question 1, 2 lies along the left side of the table. The top row is taken once, the bottom row twice: 2, 1. The two answers stand side by side.*

Then the question arrives, takes the first row once and the second row twice, and gets two, one again, without ever looking at the notes.

*The line (question × keys) × values, as large as the frame. The brackets turn gold, lift off, and settle round the last two. Below it the two pictures: notes in a row, and one table.*

All that's happened is that a pair of brackets has moved, much like two videos ago, when we translated the question instead of unpacking the notes.

*A row of notes rushes in from the left, one after another. Each dissolves into the table, which flickers and never grows.*

When the next word comes along, it's written into that same table, and we can throw its note away. So the old memory and a new word go in, and out comes a memory of exactly the same size. Have you seen that before?

**[pause, two seconds]** *The suitcase of 1.7 closes round the table, and the packer slides in beside it with its wires. Corner: "Katharopoulos et al., 2020".*

It's the suitcase. Without the softmax, and with the brackets moved, attention is a recurrent network, which is why the paper that worked this out in 2020 is called "Transformers are RNNs".

*A tower of notes grows until it leaves the frame, 63 GB. Beside it the case, 34 MB. A second book comes: the tower doubles, the case stays.*

For a whole book, all the suitcases of our small model take thirty-four megabytes, where the full notes took sixty-three gigabytes, and a second book wouldn't add a single byte.

## 3 · The missing piece

*An orange and a teal strip run towards a gate marked "softmax". It opens only when both are there. The gold brackets push against it and bounce back.*

But I did leave out the softmax. It works on scores, and a score needs a question and a key together, while we packed the keys away before any question came. So the brackets are stuck.

*The gate goes. Two bend symbols appear, one on each strip, and cells below zero are lifted above it. At the end, a dividing line: "÷ total".*

We need a stand-in. The one in that paper bends the question and the key separately, before they meet, so that nothing is below zero. At the end it divides by the total, and you have shares again.

*Two staircases for scores 0 to 4: with softmax every step is almost three times as high as the last, with the stand-in all steps are equal. Then the two notes, "same two notes, same keys": cup 88% and bottle 12%, cup 67% and bottle 33%.*

It isn't as decisive, though. With softmax, every extra point makes a note count almost three times as much, while here, a score of four only counts twice as much as a score of two. With the longer keys of Part Two, softmax would give the cup eighty-eight percent, and the stand-in gives it two thirds.

## 4 · Two hundred pictures

*A carpet of 64 × 256 cells inside the open suitcase, as wide as the frame. Eight pictures stand above it, each with its teal key. One after another, they dissolve into the carpet.*

To see how well a suitcase like this remembers, let's store something we can look at. I've made eight keys at random, given each of them a little picture, and written all eight into one table.

*A key goes in, and its picture rises out, large. Then the next. All eight, a little grainy. Corner: "computed by our script".*

When I ask for them, key by key, they come back a little grainy. Random keys are only roughly at right angles, so each picture carries a faint shadow of the others.

*The pictures change places, and the counter runs: 16, 40, 100, 200. The carpet pulses with every write.*

But in a book, things change. So the keys keep getting new pictures, two hundred in all, and then I ask each key for its latest one.

**[pause, one second]** *Eight tiles rise out of the carpet, as large as the frame allows. All eight show much the same grey blob.*

And whichever key I use, what comes back is much the same grey ghost.

## 5 · Only the difference

*The 2 × 2 table, large. A new note: "cup, later", key 0, 1, value 0, 1. It's added to the bottom row, which now says 1, 1. "fuller" and "emptier" both light up.*

Our small table shows why. Suppose that later on, somebody empties the cup, so there's a new note with the same key, and its value is nought, one. Add that to the second row, and it says one, one, so the cup is getting fuller and emptier at the same time.

*The note is pulled back out: 1, 0. The wish 0, 1 hovers below the row, and between them two empty cells with gold edges.*

The table only knows how to add. But suppose you may look at the row before you write in it. It says one, nought, and you'd like it to say nought, one, so what do you add?

**[pause, three seconds]** *The two gold cells fill: −1, +1. They drop into the row, and it reads 0, 1. The row of the bottle doesn't move.*

You add the difference, minus one and plus one, and then the old news is gone, the new news is there, and the bottle's row hasn't changed at all.

*Three moves on the carpet: a key goes in, an old picture comes out, and the gold difference to the new one goes back. Corners: "Widrow & Hoff, 1960", "Schlag et al., 2021".*

So before each write, you read what's there, and write only the difference. This is called the delta rule. It was a way for machines to learn in 1960, and in 2021 it was built into this kind of table, so the network goes on learning a little while it reads.

*The shot to remember. Two carpets, one above the other, and the same two hundred pictures raining into both. The counter runs. Then eight keys go into each: above, eight grey ghosts, below, eight sharp pictures. Three seconds of music.*

Here are the same two hundred pictures again, with the old rule and with the new one.

## 6 · A cousin called Mamba

*1.7's valve on the wire from the old case to the new one. It turns, and the light in the case sinks. New light comes in on top. Corner: "Gu & Dao, Mamba, 2023".*

There's another way to keep a memory clean, and we met it in Part One. You put a gate on the old memory, so that it can fade before something new goes in, and each word decides by how much. That's roughly what Mamba does, published by Albert Gu and Tri Dao at the end of 2023.

*The small table. The gate turns to ×0.5, and every cell halves. The cup's news is added: 0.5, 1. The bottle's row, 0, 0.5, gets a red edge.*

Say the gate is at a half when the cup's news comes in, so that its row now says a half, one. But the bottle's row has faded to a half as well, and nothing had happened to the bottle. A gate dims everything at once, while the delta rule repairs one thing at a time, and several of today's models use both.

*Two rows of words. Above, each gate waits for the case before it, and a light crawls from word to word. Below, every gate looks only at its own word, and all of them open at once.*

So what was new? The older gates also looked at what the network remembered, so you had to go through a text word by word. Mamba's look only at the incoming words, so in training, a whole text can be worked through at once.

*Two drawings, "Mamba-2" and "attention without softmax", slide over each other and match: old table × gate + key × value. Corner: "Dao & Gu, 2024".*

And half a year later, the same authors showed that its successor can be written as this very table with a gate, so it's less a new species than a cousin.

## 7 · A key for everything

*The eight sharp pictures with their keys. Then more and more of them, until 128 small pictures fill the frame, every one with its own key.*

So have we fixed the suitcase? The same eight keys kept coming back, but a book also brings things that are new. So let's write in a hundred and twenty-eight pictures, each with its own key. Which rule do you think does better now?

**[pause, three seconds]** *Two walls of 128 tiles, oldest at the top left, newest at the bottom right. "only add": equally murky everywhere. "write the difference": noise at the top, clear pictures at the bottom. Averages: 0.58 and 0.45.*

If you only add, they're all about equally murky. If you write the difference, the latest ones are clear, but the first ones are gone. In my little experiment, where I always write at full strength, the average is even worse than with adding.

*The suitcase, full frame. Pictures go in at the right, and at the left others go out like lamps. Its size never changes. The lid shuts without a sound.*

Erasing doesn't make any more room. It only decides what gets lost, and in a suitcase of fixed size something always does, once the text is long enough.

## 8 · The thirtieth of October

*A tower of floors, as high as the frame. On every floor there's a socket that can hold a small suitcase or a pile of notes. Two date tags: 30 October 2025.*

So what do you do with a memory that costs next to nothing and forgets? On the thirtieth of October 2025, two Chinese labs answered that on the same day, in opposite ways.

*The tower is MiniMax's: seven suitcases, one pile, again and again. Then the suitcases drop out one by one, and piles take their place. The quote stands beside it. Corner: "MiniMax, 30 October 2025, about its own models".*

MiniMax had been using suitcases on seven of every eight floors, and now went back to full attention everywhere. The mixture had looked just as good on the leaderboards, they wrote, but at a larger scale, "the model had clear deficits in complex, multi-hop reasoning tasks". They found a repair, but couldn't say whether it would hold in a bigger model.

*The same tower. On three of every four floors, the piles shrink into suitcases with a gate and a gold "±". Corner: "Moonshot, Kimi Linear, 30 October 2025, own model, own tests".*

Moonshot kept full attention on every fourth floor, and gave the other three a suitcase with a gate that writes only the difference. Against a twin with full attention everywhere, the mixture won most of the tests.

*Two suitcases beside the tower, one plain, one with gate and "±".*

They weren't using the same suitcase, though. MiniMax's didn't write the difference, and I suspect that's part of the answer.

*The tower stays, and its floors swap contents while one large white bar beside it moves: 14, 20, 32, 36 with suitcases only, then 44 with notes on every fourth floor. A dashed line at 42, "full attention everywhere". Corner: "Wang et al., 2025, models with 1.3 billion weights".*

Another group trained small models with several kinds of suitcase, and tested how well they find things in a long text. With suitcases only, the kinds with just a gate scored fourteen and twenty, and those that write the difference got more than thirty. With full attention on every fourth floor, the best got to about forty-four, just past full attention everywhere, at forty-two.

*Four floors of the tower, close. Three suitcases pass their light upwards. On the fourth, an orange beam flies back along the notes and lands on one.*

I read that as a division of labour. On most floors, it's enough to carry a sense of what has happened so far, but when you need the exact words, somebody has to have kept the notes.

## 9 · Neither killed nor dead

*Two towers, as high as the frame, "as of December 2026". NVIDIA: 48 suitcases, 12 piles. Moonshot: 69 suitcases, 24 piles.*

So Mamba hasn't killed the transformer, and in December 2026, it isn't dead either. In NVIDIA's largest released model, Mamba does the looking back on four of every five floors, and attention on the fifth. Moonshot's has suitcases on sixty-nine floors and notes on the other twenty-four. And every one of these models still keeps some notes.

*1.7's counter. The packer hands over the case. Behind it the wall comes down, and the page lies there. The second packer has the case in front of it and reads a line on the page.*

In Part One, the trouble with the suitcase was that it was all the second network ever got. As a companion to the notes, it looks like a good idea after all.

*A strip of tiles from left to right, the case handed from word to word. It reaches the end of the strip, and beyond it everything stays dark.* **[pause]** *End card: "Next: Filling In the Blanks".*

There's one thing we haven't questioned, though. The suitcase travels from left to right, and that's also how all our models write, one word after another. Who says that a text has to be written from the beginning?

---

## For the video description

- **Look back:** in 1.7, what did the forget gate do to the old memory? And in 2.2, why don't we send the key along the beam?
- **Pause and check:** the table says 0, 1 for the bottle and 1, 0 for the cup. The bottle is filled up again, so its value should now be 1, 0. What do you write, and where? (1, −1, in the first row.)
- **Try it:** [`experiments/brackets.py`](experiments/brackets.py) stores random keys of length one with their values in one table, with both rules. Plot recall against the number of pairs, first with eight keys that keep coming back, then with a new key every time. The second plot may surprise you: beyond fifty or so new pairs, the delta rule is worse on average, because it gives up the old for the new.
- **Fine print on our pictures:** keys have 64 numbers, pictures 256 pixels, so the table has 64 × 256 cells. Keys have length one. Every tile is scaled to its own brightest pixel. The network's gate would also decide how strongly to write; ours always writes in full. With keys that are always new, that matters: at full strength the difference scores 0.45 on average, at three tenths about 0.60, against 0.58 for only adding.
- **Fine print on the brackets:** a word may only look back, so the table is read as it stands at that word, which is why it's kept as a running sum. Strictly, the paper's stand-in needs a second, smaller running sum for the total. Many newer designs leave out the shares altogether. "Exactly the same answer" is true on paper; a computer may round differently.
- **88 percent and two thirds:** both use the same two notes with the full-sized keys of 2.2. (The 84 percent of 2.2 came from five words.) With the halved keys of our small table, softmax would give the cup 73 percent, and the stand-in still two thirds. The stand-in in our sum is the plain score, since nothing in it is below zero.
- **Sizes:** one head's table takes as much room as its notes on 64 words. 34 MB is 32 floors × 32 heads × 128 × 128 numbers of two bytes. 63 GB is the book with a card for every head, as at the beginning of 10.5. With the eight shared cards of the published model it would be 16 GB.
- **Fine print on Mamba:** the first Mamba keeps a small state for each of its channels rather than a table with keys. Mamba-2 is the one that can be written as our table with a gate. Its gate looks only at the incoming words, and it is a single number for the whole table of a head at each word.
- **About the comparisons:** MiniMax gave other reasons, too, such as immature software and rounding trouble, and wrote that they were still working on it. Kimi Linear lost to its twin on three of the eight long-text tests. Wang et al. trained small models; the scores in the video are those with 1.3 billion weights. The kinds without the difference score 14 (gate, GLA) and 20 (HGRN2), those with it 32 (DeltaNet) and 36 (with a gate as well). Two kinds aren't in the video, because they stayed near zero: RetNet, whose memory fades at a fixed rate, and an older HGRN. MiniMax's own suitcase faded at the same kind of fixed rate. That this explains part of the disagreement is our guess. A later study by Ai2, *Olmo Hybrid* (2026), replaced the sliding-window floors of its 7-billion-weight model by such tables and reached the same exam score with 49 percent less text. That's compared with a model that already mixed windows and full attention.
- **Fine print on Moonshot:** the count of floors is that of Kimi K3. Its successor from November 2026, [Kimi K3.1 Pro](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), has the same 69 and 24, but no longer reads all of the notes on the 24.
- **Read a page:** page 5 of Katharopoulos et al., section 3.4, "Transformers are RNNs".
- **Papers:** Katharopoulos et al. 2020, *Transformers are RNNs*, [arXiv:2006.16236](https://arxiv.org/abs/2006.16236) · Schlag, Irie & Schmidhuber 2021, *Linear Transformers Are Secretly Fast Weight Programmers*, [arXiv:2102.11174](https://arxiv.org/abs/2102.11174) · Gu & Dao 2023, *Mamba*, [arXiv:2312.00752](https://arxiv.org/abs/2312.00752) · Dao & Gu 2024, *Transformers are SSMs*, [arXiv:2405.21060](https://arxiv.org/abs/2405.21060) · Yang, Kautz & Hatamizadeh 2024, *Gated Delta Networks*, [arXiv:2412.06464](https://arxiv.org/abs/2412.06464) · Wang et al. 2025, *A Systematic Analysis of Hybrid Linear Attention*, [arXiv:2507.06457](https://arxiv.org/abs/2507.06457) · Kimi Team 2025, *Kimi Linear*, [arXiv:2510.26692](https://arxiv.org/abs/2510.26692) · MiniMax 2025, [*Why Did MiniMax M2 End Up as a Full Attention Model?*](https://huggingface.co/blog/MiniMax-AI/why-did-m2-end-up-as-a-full-attention-model) · Merrill et al. 2026, *Olmo Hybrid*, [arXiv:2604.03444](https://arxiv.org/abs/2604.03444) · Kimi Team 2026, *Kimi K3*, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653) · NVIDIA 2026, *Nemotron 3 Ultra*, [arXiv:2606.15007](https://arxiv.org/abs/2606.15007) · MiniMax 2026, *MiniMax Sparse Attention*, [arXiv:2606.13392](https://arxiv.org/abs/2606.13392)
