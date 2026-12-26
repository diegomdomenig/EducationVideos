# 2.6 · Where Most of the Model Lives: The MLP

- **Draft 1, before the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- Every number about GPT-2 small is the model's own, from [`experiments/one_neuron.py`](experiments/one_neuron.py) and [`experiments/reading.py`](experiments/reading.py), stored in [`data/`](data). Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The room.** 2.1's slate room beside each river, with the bend on its door. The door opens in section 2, and by section 4 we've seen the entire inside: a wide wall of small lamps between two tables.
- **The lamp.** One neuron, a round lamp that glows gold as strongly as the neuron fires. It's the hero of the video, always the same lamp in the same place on the wall.
- **The page.** A lit sheet with a page of *The Moonstone*, 269 tokens. The lamp reads it word by word, and its glow stays on the words. This is the shot to remember, in section 2, and it closes the video.
- **The two sentences.** "She waited as patiently" above, "She waited very patiently" below, worked with real numbers.
- **The twelve squares.** One block's weights as twelve equal squares, four for attention, eight for the MLP.
- **Bars** are white. **Blue** is only the river. **Gold** marks the lamp's glow and whatever the voice is talking about.

---

## 1 · Wrong, wrong, wrong

*Within half a second: the strip* The capital of France is ▢, *with 2.1's machine above it, both storeys of all twelve blocks lit. Tag: "GPT-2 small, always the top word". The words drop in:* the capital of the French Republic, and the capital.

If you give the small GPT-2 the words "The capital of France is", and always take its favourite next word, it goes on with "the capital of the French Republic, and the capital", which neatly avoids the question, but at least it's English.

*In every block the row of slate rooms goes dark, from the bottom up, twelve soft clicks. The galleries with their arcs stay lit. The strip empties after "is".*

Now I'll switch off the little room beside each river, the one where our ship found its ocean last time. I'll do that in all twelve blocks and leave everything else as it was, including all of the attention, and then give it the same sentence again.

*The words drop in, one by one, at a steady pace:* wrong wrong wrong wrong wrong wrong wrong wrong wrong wrong.

**[pause, three seconds, while they fall]**

*The strip holds. A blank label swings from one dark room.*

It's hard not to take that personally, but let's be careful about what it shows. If you take the wheels off a car it won't drive, and that doesn't mean the wheels knew the way. The rest of the network was trained on rivers that those rooms had poured into, and now it's getting numbers unlike any it has ever seen. So we've learned that the rooms matter, but not what they do.

*The 2017 paper's title page, lit. "Attention Is All You Need" is highlighted. Beside it a tall bar, "GPT-3, 175 billion numbers": two thirds of it light up in slate.*

And they're no small part of the machine. The famous paper is called "Attention Is All You Need", and yet in GPT-3, attention holds only about a third of the numbers, while nearly all the others sit in these rooms, which are known as the MLPs. So if attention is all you need, what are they for?

*Title, on the door of one room.*

I'd like to answer that by opening the door, picking out one tiny part, and watching what it does while the model reads a page of a novel.

## 2 · One lamp reads a page

*The door of the room in block 12 opens. Behind it, a wall of small dark lamps, 48 by 64. The view travels along them and stops at one. Tag: "GPT-2 small, block 12, neuron 1,680 of 3,072".*

This is the room in the last block, and it holds three thousand and seventy-two of what are called neurons. You can think of a neuron as a lamp for now, which is dark for most words and lights up for some. I've picked one of them, and I'm going to let it read.

*The lit page fills the frame, the lamp large at its right edge. The text is real, laid out like a book page. Corner: "Wilkie Collins, The Moonstone, 1868". A soft light moves along the lines. Behind it every word goes back to plain ink.* In a minute more, Miss Rachel came downstairs—very nicely dressed in some soft yellow stuff … *The lamp stays dark.*

The page is from "The Moonstone", the detective novel we've used before. A young woman comes down the stairs, dressed in soft yellow, with a smart little straw hat and primrose-coloured gloves, and the lamp stays dark through all of it.

*The light goes on. At* smooth *the lamp flares, and the word stays gold: 6.6. Dark again. Then* straight*, 5.0. Then* lithe*, 4.8, and* supple*, 6.0. The reading goes on to the last line in silence. The rest of the page stays nearly dark.*

**[pause, four seconds, the reading light finishes the page]**

It has lit up on "smooth", on "straight", and on "lithe" and "supple". What do you think it's looking for?

**[pause, three seconds]**

*The four gold words. Then the dark ones are ringed in grey: "soft", "smart", "beautiful", "pretty".*

You might say that it likes descriptions, or graceful young women. But then "soft" and "smart" and "beautiful" should have set it off too, and they didn't. The four words themselves won't tell you, so have a look at what stands around them.

*Close on the lines. The words before and after rise a little from the page:* looked as **smooth** as satin … as **straight** as a lily on its stem … as **lithe** and **supple** in every movement she made as a young cat. *The first "as" of each is joined to the second by a thin gold thread.*

Her hair looked as smooth as satin. She came out as straight as a lily, and as lithe and supple in every movement as a young cat. Each time, somebody has said "as", then a quality, and the comparison is still open. The lamp is on while the text owes us a second "as".

*Two other phrases light in grey:* like a second skin, like rosy shells. *The lamp beside them: dark.*

There are two more comparisons on this page, gloves "like a second skin" and ears "like rosy shells". They leave it dark, because after "like" nothing is owed.

*The cat phrase, word by word, with the lamp above each: lithe 4.8, and 1.3, supple 6.0, in 0, every 0, movement 3.1, she 0, made 0.6, then "as". Next, faintly gold further down:* so vehemently, *2.6 and 1.8.*

I should say that it isn't perfect. In the long phrase about the cat it flickers, and it's almost out again one word before the "as" finally comes. It also glows a little at "so vehemently", which is a different sort of phrase. But I also gave it forty other passages from the book, and there, most of its bright moments come shortly after an "as" or a "so".

*Back to "smooth". Bars for the next word grow:* as 79%. *The lamp is unscrewed from the wall. The same bars again:* as 6.5%*, and other words above it.*

And it does more than notice. After "looked as smooth", the model gives seventy-nine percent to "as". If I take out this one lamp, out of all the lamps in the machine, it drops to between six and seven percent.

## 3 · Inside the lamp

*The two short sentences, one above the other, with a river over each last word.* She waited **as** patiently ▢ *and* She waited **very** patiently ▢. *The first lamp is lit, the second dark.*

So how does it know? Let's take two shorter sentences, "She waited as patiently" and "She waited very patiently", and look at the river over the last word. That word is the same, in the same place, so both rivers started out exactly alike.

*In the galleries below, a beam runs from "patiently" back to "as", and in the other sentence to "very". A trace of it arrives in each river. Tag: "illustration".*

Whatever is different by now must have been brought over by attention, from the one word that differs. The river on top has heard about "as", and the other one has heard about "very".

*The upper river opens into a column of 768 cells. A second column, "what it looks for", slides in beside it. Cells multiply in pairs and the products run down into one sum. Counter: 5.5. The same for the lower river: −0.5.*

Our neuron has a list of seven hundred and sixty-eight weights, one for each number in the river. It multiplies them pair by pair, adds everything up, and puts a small constant on top. You know that sum from the nodes in our second video, and it tells us how well the river fits what this neuron is looking for. For the river that has heard "as" it comes to five and a half, and for the other one to minus a half.

*1.2's bend symbol. A dot at 5.5 goes through on the slope. A dot at −0.5 slides onto the flat part and stops at about 0.*

Next comes the bend, which lets a sum above zero through as it is, and turns anything below into nothing, or as good as nothing, because GPT-2 uses a version with a rounded corner. So in the first sentence our neuron says five and a half, and in the second it keeps quiet.

*A third column of 768 cells, "what it pours", brightens to 5.5 times its strength in the upper picture, and stays dark in the lower one. It drops into the river as a short blue stream with a "+".*

What it has to say is written in a second list, which is as long as the river itself. That list gets multiplied by five and a half and poured in, so the louder the neuron, the stronger the pour.

*The pour list is lifted to the top and held against the table of words, as in 2.5. The best matches light up:* " as", "as", " As", "As", " AS"*. A few fragments below, dimmer:* asher, asus.

We can even read that list, with the lens from last time. If we hold it against every word in the vocabulary, the best match is "as", followed by "as" with a capital, without the space, and in capitals throughout. So this neuron looks for an open comparison, and when it finds one, it pours in "as".

*Bars. Upper: with the neuron,* as 88%*; without,* for 41%, as 16%. *Lower: with or without,* for 31%, as 4%.

In the first sentence, that lifts "as" from sixteen percent to eighty-eight. In the second one you could take the neuron out, and hardly anything would change.

## 4 · Expand, bend, compress

*The view pulls back from the one lamp to the wall. A river enters from the left and all 3,072 lamps take their sums at once. About one in six glows. Their pours merge into one stream back to the river. Small shapes beside them: 768 → 3,072 → 768.*

That was one neuron, and the room has three thousand and seventy-two of them, all reading the same river at the same moment. For a typical word on our page, about one in six is awake, and everything they pour gets added up.

*The 3,072 search lists stack into a tall table, the 3,072 pour lists into a wide one. The three steps get their names: "expand", "bend", "compress". The formula assembles beneath: river + B · bend(A · river + constants).*

If you stack up all the lists they search with, you get one big table, which expands the river into four times as many numbers. Then every one of those goes through the bend, and a second table, made of all the lists they pour, compresses the result to the width of the river. So the whole MLP comes down to three steps, which are expand, bend and compress.

*One room per river again. "patiently" lit, its neighbours dark. A river tries to look through the wall and finds none.*

Notice who isn't in there. Each word goes through on its own and none of them can see another, so our neuron never saw the word "as", and only saw a river that had been told about it.

*The bend is lifted out. The two tables slide into each other and click together: one table, 768 × 768.*

So attention brings the news, and the MLP reacts to it. But couldn't attention do both, and save us all those numbers? To see why not, let's take away the bend for a moment. Then the first table feeds straight into the second, and two tables in a row can always be replaced by a single one, so we'd have spread out to three thousand numbers for nothing.

*The page in grey, with a small bar under every word: the neuron's sum. Nearly all hang below the line, typical −1.3. With the bend they vanish and only the gold words remain. Without it, every hanging bar pours, and "as" is pushed down all over the page.*

You can see the damage in our neuron as well. On more than nine out of ten words on that page its sum was below zero, typically around minus one point three. Without the bend, it would be pouring the opposite of "as" into nearly every word it reads, a bit more here, a bit less there. The bend is what allows it to keep out of things that are none of its business.

*1.2's flat sheet, tilting. Then attention's beams: the violet blocks shrink, travel and add, and the sheet tilts and stays flat. The bend drops on it, a crease, then many creases.*

And that's what attention can't give us, because once it has decided where to look, all it does with what it finds is to scale it and add it up. In our second video that was the flat sheet, which you can tilt but never fold.

*A small softmax symbol on the beams glows. An arrow: "where to look". The blocks underneath: "what arrives", straight.*

You may object that attention has a softmax, and a softmax certainly isn't flat. That's true, but it only shapes the weights, the choice of where to look. What gets carried over is still an average. To react to what has arrived, to say "if this, then that", each river needs a bend of its own, and three thousand creases per block are a lot of folding.

## 5 · Counting squares

*One square, "12,288 × 12,288: 151 million weights". It becomes the unit.*

Now we can see why this part is so big. Let's take GPT-3, whose river has twelve thousand two hundred and eighty-eight numbers, and draw a table that turns one river into another as a square. That's about a hundred and fifty-one million weights, and I'll use it as my ruler.

*Four squares, orange, teal, violet, grey edge: "queries, keys, values, output". Then the expanding table: four squares in a row. The compressing table: four more. They slide together, 3 rows of 4. Pause on the picture.*

Attention needs four of these, for the queries, the keys and the values, and one more to put the results back into the river. The MLP expands to four times the width, so its first table is as big as four squares, and the way back takes another four. How much of a block is that?

**[pause, two seconds]**

*Eight of twelve light up. "2/3". Then 96 blocks stack up: "MLPs 116 billion, attention 58 billion, everything else 0.6 billion". Citation: Brown et al. 2020, Table 2.1; our count.*

It's eight out of twelve, two thirds, and it doesn't even depend on the width of the river. With ninety-six blocks, that makes a hundred and sixteen billion weights out of a hundred and seventy-five. And if you look inside the paper with the famous title, page five, there it is, in every layer, with the same expansion by a factor of four.

*One neuron again, with its search list. The bend symbol on its wire is replaced by a small tap. A second list appears beside the first. One feeds the pipe, the other turns the handle. "gate × signal". Labels: GLU, SwiGLU. Citation: Shazeer 2020.*

Many newer models, including the Llama family, have rebuilt the bend. In their version, each neuron has two search lists instead of one. The first produces a number, and the second works like a tap that decides how much of that number gets through, because the two are multiplied. These are called gated units, and you'll see names like SwiGLU. The third table is usually paid for with a narrower middle, so the two thirds stay about the same.

*Shazeer's page 3, lit. One line highlighted: "We offer no explanation as to why these architectures seem to work; we attribute their success, as all else, to divine benevolence."*

Noam Shazeer, one of the authors of the 2017 paper, tested a whole family of these in 2020 and found that they worked slightly better. As for the reason, he wrote: "We offer no explanation as to why these architectures seem to work; we attribute their success, as all else, to divine benevolence."

## 6 · Where is Paris?

*A page of examples around one lamp, five short snippets of text with a shared phrase highlighted, then more lamps with snippets of their own. Citation: Geva, Schuster, Berant & Levy 2021.*

So the MLPs hold most of the numbers, and we've seen a neuron with a job you can put into words. In 2021, Mor Geva and three colleagues looked at a hundred and sixty neurons in another language model, and had people read the passages that set each of them off the most. They could find a pattern in every single one.

*A wall of lamps, and on each a little name plate: "Paris", "Mozart", "cheese". Red hatching creeps in at the edge.*

From there it's a small step to a very appealing picture, in which every fact has its own lamp. Somewhere there'd be one that knows that the Louvre is in Paris, and if you unscrewed it, the model would forget. Let's go and look for it.

*The strip:* The Louvre is a museum in ▢. *Bars:* Paris 42%, the 16%, France 6%. *All 12 walls of lamps in a row. One in block 10 is ringed: "pushes Paris up the most".*

After "The Louvre is a museum in", GPT-2 gives forty-two percent to "Paris". Of all its thirty-seven thousand neurons, the one that pushes hardest in that direction, on that last word, sits in block ten. Is that our Paris lamp? We can find out in the same way as before, by letting it read "The Moonstone".

*The lamp and four snippets, the last word before the blank in gold:* by the tidal train, for ▢ · on a visit to a friend in ▢ · He was to cross to ▢ · oblige him to return to ▢. *After a beat the blanks fill:* Dover, the, Ostend, town.

It lights up at "by the tidal train, for", and "on a visit to a friend in", and "he was to cross to". Can you tell what it's waiting for?

**[pause, two seconds]**

*Its pour list against the table of words:* Switzerland, Buenos, Chicago, London. *Then* The British Museum is a museum in ▢*: the same lamp, a little brighter: 2.3 against 1.9.*

It's waiting for the name of a place, and it doesn't seem to care which one. For the British Museum it even shines a bit brighter than for the Louvre.

*Back to the Louvre. The lamp is unscrewed: Paris 32.5%, still on top. Then the twenty strongest, one at a time, out and in again. Paris wobbles and stays first.*

If I take it out, "Paris" drops to about a third, and it's still the favourite. I tried that with the twenty strongest neurons, one at a time, and none of them could knock Paris off the top.

*Ten lamps go out at once. Louvre: Paris 2%. Beside it the British Museum, with the same ten out: London 29% → 1%.*

It does fall if you take out the ten strongest together. But then the British Museum loses London as well, so those ten weren't ten copies of a fact about the Louvre. They're shared by many sentences, and "Paris" is what comes out when all the small pushes are added up.

*Geva's result, as one large merged stream with its own favourite word, and hundreds of thin streams with others. "at least 68% of cases". Then one lamp with three or four different snippets: "3.6 patterns per neuron on average". Citation: Geva et al. 2021, pages 3 and 6.*

Geva's team saw the same thing from another side. In at least two cases out of three, the word that a whole layer favoured wasn't the favourite of any of its neurons. And a neuron is rarely as tidy as it looks at first, because on average people found between three and four different patterns in each.

*Our "as" lamp, and five more light up in other blocks, 4, 5, 9, 10 and 11.*

Even our "as" neuron has company, since I found five others in earlier blocks that wake up for the same kind of phrase. So as far as anyone can tell, a fact like this one is spread over many neurons, and one neuron takes part in many facts. Why a network would store things in such a tangle is a lovely question, and it gets a video of its own when we look inside these models.

## 7 · Back to the capital

*The strip* The capital of France is *again. The dark machine. The rivers rise, arcs of attention light, blocks travel along them. The doors stay shut.*

So let's go back to the machine that could only say "wrong". Its attention was still running, and the words were still passing each other notes, but in none of the twelve blocks was anybody left to react to them.

*The doors open from the bottom up. In every room a handful of lamps lights, different ones for each word, and the streams pour in. Then the page of The Moonstone, with its few gold words, and the lamp beside it.*

With the rooms open, each word gathers what it can from the others, and then goes off by itself to be checked against thousands of patterns at once, where those that fit pour something in and the rest stay quiet. That's where most of the model lives, and where a good part of what it knows seems to be kept.

*Close on our lamp at "patiently": 5.5. The river's cells beside it begin to swell; the sum climbs, 11, 55, and lamps that should be dark come on. Then they shrink, and all go out. Tag: "illustration".*

There's one thing I've quietly relied on. A neuron tells "yes" from "no" by comparing a sum with zero, and that only works if the numbers in the river have a sensible size when they get here. But every block keeps adding to that river. So what stops the signal from growing out of all proportion on its way to the top, or from fading away?

*End card: "Next: Keeping the Signal Alive".*

---

## For the video description

- **Look back:** in 1.2, why couldn't a flat sheet get all four sentences right? And in 2.5, what does a block do to the river besides reading it?
- **Predict it:** a model's MLPs expand to only twice the width of the river. What share of a block's weights do they hold? (Four squares out of eight, so half.)
- **Try it:** pick any neuron in GPT-2, find the passages in a book that light it up the most, and try to name it honestly. Then look at the fifty next-best passages, and see whether the name survives. Our code is in the repository.
- **Fine print:** we say "word" where GPT-2 uses tokens, so "lithe" and "supple" are two pieces each, and we show the second. I picked the "as" neuron because it's unusually clear. It sits in the last block, so what it pours goes straight to the final scores. "Taking out" a neuron means setting its value to zero. The page was read on its own, without the chapter before it. In 20,480 tokens from forty places in the book, the neuron goes above 3 fifty-three times: 32 times shortly after "as", 11 times after "so" and 5 times after "such". It reads a normalised copy of the river (2.7). That normalisation isn't a flat operation either, but it does the same to every river and can't look for a pattern. GPT-2's bend is called GELU. "The strongest push towards Paris" counts only what a neuron pours at the last word, not what it does through later blocks. We tested four museums; for two of them this small model doesn't know the city. A 2022 paper did find small groups of neurons, about four per fact in its setup, whose silence lowers the chance of the right answer by 29% on average: part of a fact, and not one neuron. The count for GPT-3 is ours, from its published sizes.
- **Read a page:** page 3 of Geva et al., with a table of neurons and the passages that set them off.
- **Papers:** Geva et al. 2021, *Transformer Feed-Forward Layers Are Key-Value Memories*, [arXiv:2012.14913](https://arxiv.org/abs/2012.14913) · Shazeer 2020, *GLU Variants Improve Transformer*, [arXiv:2002.05202](https://arxiv.org/abs/2002.05202) · Vaswani et al. 2017, *Attention Is All You Need*, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) · Brown et al. 2020, *Language Models are Few-Shot Learners*, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) · Dai et al. 2022, *Knowledge Neurons in Pretrained Transformers*, [arXiv:2104.08696](https://arxiv.org/abs/2104.08696) · Touvron et al. 2023, *LLaMA*, [arXiv:2302.13971](https://arxiv.org/abs/2302.13971)
- **Another way to see it:** 3Blue1Brown, [*How might LLMs store facts*](https://www.3blue1brown.com/lessons/mlp)
- **Text:** Wilkie Collins, *The Moonstone* (1868), [Project Gutenberg eBook 155](https://www.gutenberg.org/ebooks/155)
