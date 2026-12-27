# 2.14 · Seen This Before: Induction Heads

- **Final script.** The narration below matches `scenes/*.txt`, which is what the voice speaks. *Italics* describe the picture.
- Everything tagged "GPT-2 small" is the model's own, from [`experiments/`](experiments), stored in [`data/`](data). The two hops in section 3 are set by hand (`experiments/toy.py`) and tagged "illustration". The curves and bars in sections 6 and 7 are sketches after the papers. Everything is sourced in [`FACTS.md`](FACTS.md).
- **Objects that return:** the twelve drawings, folded into two rows; the note, a tag that hangs on a river and shows the word before; gold bricks for bits of surprise (1.1); 2.1's machine; the city.
- Blocks and heads are counted from one, as in 2.4. "Block" for GPT-2, "layer" for the small machines.

---

# Chapter one: one step too short

## 1 · Fifty tokens of nonsense

*Fifty tiles tumble in and settle in five rows.*

These are fifty tokens that I drew from GPT-2's vocabulary with a roll of the dice, so there's no meaning in them at all.

*The tiles shrink to labels under a skyline of gold bricks, one stack per token: this list's own bits. Tag: GPT-2 small.*

If we let the model read along, and guess each one before it sees it, it pays about nineteen bricks of surprise per token.

*The skyline moves to the left half. Beside it an empty field and a question mark.*

Now, without a break, let's give it the same fifty tokens again. How much do you think it will pay this time?

*The light runs on through the second reading: one tall stack, a few stubs, then nothing. 19 and 0.3.*

After a handful of tokens, the surprise is gone. From then on, it pays about a third of a brick.

*2.3's cheat: arrows to the right neighbour, then the mask falls. Then the wall of tiles, and a die rolls over it.*

The last time a machine was this good at random words, it was reading the answers. But this one has its mask on, so it can't see ahead.

And it can't have learned this text by heart, since nobody had ever written it until I rolled the dice.

*The title over the wall. Query, key, value and river, as in 2.2 and 2.5.*

So it's doing something, there and then, with a text it has never met. I'd like to work out what that is, and then catch it in the act.

We won't need a single new part for it, because everything it uses is already in our hands.

## 2 · One head tries

*The twelve drawings, folded into two rows: first reading above, second below, up to “castle”.*

Let's take a shorter list that's easier to look at. Here are twelve words, also drawn at random, and we've started to read them for a second time.

We've just reached "castle", so what do you think comes next?

*“Feather” drops in. A gold frame climbs to the first castle and steps one place to the right.*

It's "feather", and it's worth noticing how you did that.

You went back to the last time you saw a castle, and then you moved one place on, and read off what was there. So it takes a search, and then a step.

*Query below, key above, a beam. (Illustration.)*

Searching is what attention is made for, so the first half should be easy.

"Castle" sends out a query that asks for other castles, the first "castle" has a key that says it is one, and the beam lands right on it.

*The violet castle comes down and fills the empty tile. Red: one place short.*

But what it hands over is "castle", which we already had. We've done the search, and we've ended up one place short.

*2.2's second “cup”, then GPT-2's block 1, head 2: 47% on the first castle, 53% on itself, 0% on the feather.*

GPT-2 has a head that does just this. It's the one in the first block that went from the second "cup" back to the first.

Here almost half of its attention goes from castle to castle, and none of it gets as far as the feather.

*A beam to the feather goes out. Then the close view: tiles with their rivers, and what's written in the feather's.*

So why don't we ask for the feather straight away? But how would "castle" ask for it?

Whether a word gets found depends on its key, and the key is made from that word's own river.

At the bottom of the machine, the river over "feather" says that it's a feather, and which place it stands in, but nothing in there mentions a castle.

*The feather large, its river, and an empty tag that swings on it. Three seconds of quiet.*

Suppose you could write one short note, and hang it on this feather. What would it have to say, so that the second "castle" can find it?

## 3 · The note

*The castle appears on the tag.*

It should say "I come right after castle". With that in its river, the feather can be found by anyone who's looking for a castle, even though it isn't one.

*A light visits every word and hangs an empty tag on its river.*

But who could write that note? We'd need something that goes to every word and tells it which word stands before it, and we've already met a head that could.

*2.4's head on the bottle sentence: every word looks at its neighbour.*

In the fifth block of GPT-2, there was one that looked at the word right before, and at practically nothing else. It seemed almost too simple to be useful.

*Places 7, 8, 9 on the rivers. “Place 8?” Then the red arrow to the right swings round to the left. Every tag gets its drawing.*

It can use the place that every word was given at the bottom of the machine, and ask for whoever stands one place back.

That's the cheat from our machine without a mask, only turned round to the side where looking is allowed.

Then it copies what it finds, so that from here on, every river carries its own word, and a note with the word before it.

*The tags rise into block 6. Castle's query, and keys that grow out of the tags.*

Now we go up one block, and search again. "Castle" asks for a castle, exactly as before, but this time the keys aren't made from the words. They're made from the notes.

*The first castle goes dark, the beam lands on the feather's tag. Scores 0, 0, 6, 0, then 95%.*

The first "castle" stays dark, because its own note says "crown". The feather's note says "castle", and that's a match.

If a match scores six, and all the other words score nought, then after the softmax the feather gets ninety-five percent.

*The violet block fills with the feather from the tile, not the tag, and flies into the empty place.*

And what does the feather hand over? The value has a table of its own, and that one doesn't read the note, it reads the word.

So the castle on the tag is what got us here, but what we take home is a feather.

*The tag shows “8” instead. Then two storeys and one river: the writer and the reader side by side, too early; one above the other, it works.*

You could also pass on the place instead of the word, and there are signs that GPT-2 does that too. But either way, it takes two heads, in two different blocks.

Within one block, everybody looks at the same moment, so the note wouldn't be written yet when somebody came to read it. The first head has to put it in the river, and the river carries it up to the second.

# Chapter two: caught in the act

## 4 · Two stripes

*A blueprint, “my plan”, gives way to the 144 heads of GPT-2, flickering in all colours. Two turn gold.*

That's how I would build it. But nobody designed the heads in GPT-2, and they might be doing something quite different, so let's have a look.

*The map of block 5, head 12: one stripe beside the diagonal. 98% on average.*

Here's the head in block five, reading our twelve words twice. Even in a list without any grammar, it goes to the word before, with well over ninety percent of its attention.

*The map of block 6, head 6, first half: only the first column is lit.*

And in block six, right above it, there's this one. On the first reading, it mostly rests on the mark that I put at the very start of the text, as if it hadn't found anything yet.

*The folded strip. Seven seconds without words: the rungs light one after the other, each to the word after.*

Now watch what it does when "pencil" comes round again.

*A red cross on the way to the castle itself. The steps above. Name: the finder.*

It never lands on the word itself, but always on the one after it. So let's call it the finder.

*One rung stays: 96%. “Feather” drops in with its bar, 90%.*

When it gets to "castle", ninety-six percent goes to the feather, and GPT-2's guess for the next word is "feather", with ninety percent.

## 5 · Taking the notes away

*The rung again, a suitcase of 1.7 beside it, and “why?”.*

That looks just like our two hops. But we've been careful with such pictures since the suitcases, because they show where a head looks, and not why.

*The feather's tag is carried off.*

If I'm right, then the finder depends on those notes, so let's take them away and see.

*The finder's map of one long list, with its stripe. 94%. Then the 144 heads: six light up below the finder.*

For this I'll go back to the long lists of fifty tokens, where the finder's stripe looks like this. On average, it puts ninety-four percent of its attention on the right spot.

Below it, six heads spend a good part of their attention on the word before, so I'll count all six as note writers.

*The river feeds two boxes, question and keys. The tag is wiped from the keys. 94% → ?*

I'm going to erase what they wrote, but only in the copy from which the finder makes its keys. The words are all still there, and the question stays exactly as it was.

How much of the ninety-four percent do you think will be left?

*The stripe goes out, the first column lights up. 4%.*

It's four percent. Without the notes, most of its attention goes back to the mark at the start, as if it had never seen any of this before.

*The tag comes back, and the one in the question is wiped. The stripe stays: 88%.*

And if I erase the same thing where it makes its query instead, it hardly minds, and still puts eighty-eight percent on the right spot. So the notes matter in the very place where we said they should.

*Thirteen finders among the 144. Off: thirteen bricks. Thirteen others off: 0.55.*

And do the finders matter for the answer? The real thing is more crowded than my story, and thirteen heads in GPT-2 do this job at least part of the time.

With those switched off, the second reading costs thirteen bricks per token, instead of a third of one.

If I switch off thirteen others that do neither job, it only goes up to about half a brick.

## 6 · A bump in the curve

*GPT-2's twelve storeys shrink aside, two large ones remain. The MLPs leave.*

This was found in a much smaller machine. In 2021, Nelson Elhage and his colleagues at Anthropic trained transformers with only two layers, and with nothing in them but attention, so that they had a chance of understanding one from end to end.

*The two hops in the two storeys. Name: induction head.*

They read these two steps out of its weights, and called the second head an induction head, because it reasons by induction. Castle was followed by feather once, so it probably will be again.

*Thirty-four towers with the paper's own layer counts, from one to forty, then an empty pair of axes. (Sketches after Olsson et al. 2022.)*

A few months later, Catherine Olsson and the same group watched such heads being born. They followed thirty-four models through their training, and here's the shape they kept seeing.

*The curve is drawn along with the words. An arrow: the bump.*

The surprise comes down, begins to level off, and then for a while it suddenly drops faster, which leaves a small bump in the curve.

*The window in gold across both curves, and beside them the map whose stripe sharpens.*

In that short window, the long stripes appear. And in the same window, the help that a model gets from a long text more than doubles.

*2, 3 and 6 layers with their bumps, 1 layer without. A note, and nobody above to read it.*

It happened in every model they looked at, as long as it had more than one layer. With a single layer there was no bump, and you know why, because there's no second layer to read the note.

*The feather's key borrows “castle”. The beam lands, the stripe appears.*

They even tested that. They changed the machine so that a word's key could borrow from the key of the word before it, which is as good as handing out the notes for free. And then even a single layer learned to do it.

## 7 · How far does it go?

*A paragraph in which “shop”, “farm” and “ropes” keep coming back.*

Nobody writes the same random list twice, but ordinary text repeats itself all the time.

*Mr. Quennelthorpe's shop. His name's six pieces, with GPT-2's chances: first time, second time.*

I made up a village shopkeeper called Mr. Quennelthorpe, and at first, GPT-2 finds most of the pieces of that name very hard to guess.

But when he comes back two sentences later, then as soon as it's seen how the name begins, it's more than ninety-eight percent sure of every piece that follows.

*A tower of forty layers with one lit head. It copies random tokens. Then an English and a French strip: each French word looks at the English for the word that comes next. (Illustration, after Olsson et al.)*

It gets more interesting in large models. In one of them, Olsson's team found a head that copies random tokens like ours does. But give it a sentence in English and then in French, and it looks at the English for the word that should come next.

*Dashed lines between words of the same meaning.*

So perhaps what matches doesn't have to be the same word, as long as it means something similar.

*A page, and beams from its last word to twenty places. Then the small machine with its heads crossed out, and the large one in fog.*

That led them to a bold suggestion, that such heads might be behind most of what a model picks up from the text in front of it.

In tiny models made of nothing but attention, they switched these heads off, and nearly all of that gain was gone. For the large ones, they said themselves that the evidence was only circumstantial.

*Worked examples (illustration), and twelve towers with the paper's own layer counts.*

It turned out to depend on what you measure. In 2025, Kayo Yin and Jacob Steinhardt gave twelve models tasks to work out from a few examples.

*Two sets of heads and two bars. (Sketch after Yin and Steinhardt.)*

There, losing the induction heads alone did little harm, and another kind of head mattered far more. But for how much a long text helps, the induction heads still counted.

*Six gold lights along the training line. Three turn white.*

Quite a few of those other heads had started out as induction heads, so the two of them suspect that copying is a first step towards something more powerful. How far that goes is still open.

## 8 · The machine, once more

*2.1's tower from outside, a question mark at every block, then two blocks in gold.*

What isn't in doubt is that you can open a trained network, find a procedure in there that nobody wrote, and test whether it's real.

*Down to the ground. The list stands under the rivers.*

And that means we can now fly through our machine once more, and say what every part of it was doing for that one feather.

*The places, then the mask's backward looks.*

The list came in as tokens, and each became a river, with its place written into it. The mask made sure that they could only look back.

*Block 5: short hops, and a tag on every river. The view climbs, and the tags climb along.*

In one block, each word asked who stood before it, and hung the answer in its river. And since everything here only adds, the note was still there one block up.

*Block 6: query, key, beam, 96%, and the feather comes back along it. Then the heads beside it.*

There, a query met a key, the softmax gave nearly everything to one word, and its value came back along the beam.

Some of the heads beside it were asking the same thing, and others had questions of their own.

*The roof: “feather”, 90%.*

At the top, the last river was held against the whole vocabulary, and out came "feather".

*The whole tower, and one gold way through it.*

When we first flew through here, I couldn't tell you what a single block was up to. Now, for one small trick at least, we can follow it all the way.

*The city. The second district clears.*

And that clears the second district. We've got the whole machine now, every table and every beam of it.

*Four tables of noise. The folded strip, where every castle looks everywhere.*

But it came to us with all its numbers filled in. When it was new, they were random. There were no notes and no finders, and it couldn't have repeated a single castle.

*Pages drift out of the dark and past us.*

All of that grew out of guessing the next word, over and over, on millions of web pages that somebody had to collect.

*The pages go on, then the end card: “Next: What the Internet Looks Like to a Model”.*

So what's on those pages, and would you want to read them yourself?

---

## For the video description

- **Look back:** in 2.2, why does the relay need a later block for every hop? And in 2.5, what happens to something that a block has written into the river?
- **Pause and check:** the list is "castle feather castle fish castle". Which words carry the note "castle", and what will our finder hand over? (Both "feather" and "fish", so it hands over half of each.)
- **Try it:** give GPT-2 fifty random tokens twice, plot the surprise for every place, and look for heads with a stripe that lies forty-nine places to the left of the diagonal. Ours is in the repository.
- **Fine print:** 18.8 and 0.3 bits are averages over ten lists of fifty tokens, without the first token of each reading, which can't be guessed; the bricks on screen are those of one list. The model gets a "new text" mark before the first token. Heads count as note writers, or as finders, if they give more than 35% of their attention to the word before, or to the word after the earlier copy. "Switched off" means that a head's output is replaced by its average. Eight heads in GPT-2 are note writers by that count; without them, the second reading costs 6.8 bits. The 94, 4 and 88 percent are averages over the same ten lists for block 6, head 6, when what the six earlier note writers wrote is replaced by its average in the finder's key input, or its query input, only. On our twelve words, erasing it from the query leaves less, 63%, and from the keys 2%. There's a second way to build such a pair, in which the first head finds the earlier copy and passes on its place. The authors have seen signs of that in GPT-2 as well. A single layer isn't helpless with repeated text: it can copy words that seem likely to follow, but it can't check what stood before them. The two teams measured "learning from the text" differently: one compared the loss at token 500 and token 50, and the other counted right answers on tasks shown by examples. That copying is a first step towards the other kind of head is Yin and Steinhardt's speculation, as they say themselves. Mr. Quennelthorpe is invented.
- **Read a page:** the section "Induction Heads" in Elhage et al., with its patterns that you can hover over.
- **Papers:** Elhage et al. 2021, [*A Mathematical Framework for Transformer Circuits*](https://transformer-circuits.pub/2021/framework/index.html) · Olsson et al. 2022, *In-context Learning and Induction Heads*, [arXiv:2209.11895](https://arxiv.org/abs/2209.11895) · Yin & Steinhardt 2025, *Which Attention Heads Matter for In-Context Learning?*, [arXiv:2502.14010](https://arxiv.org/abs/2502.14010) · Wang et al. 2022, *Interpretability in the Wild*, [arXiv:2211.00593](https://arxiv.org/abs/2211.00593)
