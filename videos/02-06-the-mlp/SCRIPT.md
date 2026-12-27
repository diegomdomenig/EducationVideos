# 2.6 · Where Most of the Model Lives: The MLP

- **Draft 2, after the audit, and as spoken.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- Every number about GPT-2 small is the model's own, from the scripts in [`experiments/`](experiments), stored in [`data/`](data). Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The room.** 2.1's slate room beside each river, with the bend on its door. The door opens in section 2.
- **The lamp.** One neuron, which glows gold as strongly as it fires. Its filament is the bend.
- **The wall.** 3,072 of them, one block's room.
- **The page.** A page of *The Moonstone*, 269 tokens, read by the lamp. This is the shot to remember.
- **The twelve squares.** One block's weights, four for attention, eight for the MLP.
- **Blue** is only the river and what comes from it. **Gold** marks the lamp's glow and whatever the voice is talking about.

---

## 1 · Wrong, wrong, wrong

*2.1's machine fills the frame, five rivers over the words, rooms and gallery lit. The answer drops in above, word by word.*

If you give the small GPT-2 the words "The capital of France is", and always take its favourite next word, it goes on with "the capital of the French Republic, and the capital", which neatly avoids the question, but at least it's English.

*The rooms go dark.*

Now I'll switch off the little room beside each river, the one where our ship found its ocean last time.

*The camera climbs through all twelve blocks: every room dark, every gallery lit. Back to the first block, and the words return.*

I'll do that in all twelve blocks and leave everything else as it was, including all of the attention, and then give it the same sentence again.

**[pause, about four seconds]** Before this line, "wrong" ten times in huge letters.

It's hard not to take that personally, but let's be careful about what it shows.

*A car whose wheels roll off to the right.*

If you take the wheels off a car it won't drive, and that doesn't mean the wheels knew the way.

*The rooms pour, then they're dark and the rivers fade.*

The rest of the network was trained on rivers that those rooms had poured into, and now it's getting numbers unlike any it has ever seen.

So we've learned that the rooms matter, but not what they do.

*The paper's title, "Attention" under a marker.*

The most famous paper in this field is called "Attention Is All You Need".

*The machine again, only the gallery lit, "wrong" on top.*

Well, here's all of the attention, running just as before, and it can't get past "wrong".

*Title: Where Most of the Model Lives, The MLP.*

So what are these rooms for, the ones known as the MLPs?

*The camera flies at the door of the last room until it fills the frame.*

I'd like to find out by opening the door, picking out one tiny part, and watching what it does while the model reads a page of a novel.

## 2 · One lamp reads a page

*The doors slide apart on a wall of 3,072 lamps, real values, flickering word by word.*

This is the room in the last block, and it holds three thousand and seventy-two of what are called neurons.

You can think of a neuron as a lamp for now, which is dark for most words and lights up for some.

*One lamp stays, the rest dims, and we fly to it.*

I've picked one of them, and I'm going to let it read.

*The page on the left under a moving reading light, the lamp on the right with its value.*

The page is from "The Moonstone", the detective novel we've used before.

**[silence, about seven seconds]** After this line: the lamp flares at "smooth", "straight", "lithe" and "supple", and its light floods the page. The words stay gold.

A young woman comes down the stairs, dressed in soft yellow, with a smart little straw hat and primrose-coloured gloves, and the lamp stays dark through all of it.

The whole page, and the four words large. **[pause, three seconds]**

It has lit up on "smooth", on "straight", and on "lithe" and "supple". What do you think it's looking for?

You might say that it likes descriptions, or graceful young women.

*Four gold words, three dark ones.*

But then "soft" and "smart" and "beautiful" should have set it off too, and they didn't.

*Three clippings from the page.*

The four words themselves won't tell you, so have a look at what stands around them.

*White threads join the first "as" to the second.*

Her hair looked as smooth as satin.

She came out as straight as a lily, and as lithe and supple in every movement as a young cat.

*A ring around each first "as".*

Each time, somebody has said "as", then a quality, and the comparison is still open.

*A ring around each second.*

The lamp tends to be on while the text owes us a second "as".

*Two clippings with "like", two dark lamps.*

There are two more comparisons on this page, gloves "like a second skin" and ears "like rosy shells".

They leave it dark, because after "like" nothing is owed.

*The long phrase with a bar for every word, then "so vehemently".*

I should say that it isn't perfect. In the long phrase about the cat it flickers, and it also glows a little at "so vehemently", which is a different sort of phrase.

*Three lamps: as long 9.4, as soon 9.3, as well 7.6.*

But I gave it forty other passages from the book as well, and there it shone brightest at "as long", "as soon" and "as well".

*Bars: as 79%, and 17%.*

And it does more than notice. After "looked as smooth", the model gives seventy-nine percent to "as".

*The lamp goes out: as 6.5%, and 77%.*

If I take out this one lamp, out of all the lamps in the machine, it drops to between six and seven percent.

## 3 · Inside the lamp

*Two sentences, one above the other, a river flowing out of each last word.*

So how does it know? Let's take two shorter sentences, "She waited as patiently" and "She waited very patiently", and look at the river over the last word.

That word is the same, in the same place, so both rivers started out exactly alike.

*A gold beam from "as", a pale blue one from "very".*

Whatever is different by now must have been brought over by attention, from the one word that differs.

The river on top has heard about "as", and the other one has heard about "very".

*Both rivers and the neuron's list as strips of 768 cells.*

Our neuron has a list of seven hundred and sixty-eight weights, one for each number in the river.

*The running total of both, one step per pair.*

It multiplies them pair by pair, and adds up as it goes, and we can draw that running total as a line, one step for every pair.

Watch how the two sentences drift apart.

No single number in the river decides it. The difference builds up out of hundreds of small steps.

*The constant, 0.06, then the two totals.*

At the end it adds a small constant, and there's our total, which tells us how well the river fits what this neuron is looking for.

For the river that has heard "as" it comes to five and a half, and for the other one to minus a half.

*The bend, first with a sharp corner, then GPT-2's rounded one.*

Next comes the bend, which lets a sum above zero through as it is, and turns anything below into nothing, or as good as nothing, because GPT-2 uses a version with a rounded corner.

*The sum 5.5 travels up to the line and lights a lamp. The other stays dark.*

So in the first sentence our neuron says five and a half, and in the second it keeps quiet.

*The lamp above its second list, beside the river.*

What it has to say is written in a second list, which is as long as the river itself.

*The list brightens and pours into the river.*

That list gets multiplied by five and a half and poured in, so the louder the neuron, the stronger the pour.

And we can even read it, with the lens from last time.

*Words of the vocabulary stream past, then the three best matches as bars.*

If we hold the list against every word in the vocabulary, the best match is "as", followed by "as" without the space, and then "as" with a capital.

*The job in one picture: an open comparison, the lamp, " as".*

So this neuron looks for an open comparison, and when it finds one, it pours in "as".

*Bars with and without the neuron, for both sentences.*

In the first sentence, that lifts "as" from sixteen percent to eighty-eight.

In the second one you could take the neuron out, and hardly anything would change.

## 4 · Expand, bend, compress

*From one lamp back to the whole wall.*

That was one neuron, and the room has three thousand and seventy-two of them, all reading the same river at the same moment.

For a typical word on our page, about one in six is awake, and everything they pour gets added up.

*A table that widens, the lamps, a table that narrows, drawn to scale: four to one.*

If you stack up all the lists they search with, you get one big table, which expands the river into four times as many numbers.

Then every one of those goes through the bend, and a second table, made of all the lists they pour, compresses the result to the width of the river.

So the whole MLP comes down to three steps, which are expand, bend and compress.

*The lamps change from word to word.*

Why expand at all? Because every extra lamp is one more pattern to check for. Four times as many is a habit that has worked well, not a law.

*The rooms in the machine: one river is left alone, then only it goes dark.*

Notice who isn't in there. Each word goes through on its own, and none of them can see another.

*The word "as" dims. Its beam reaches the river, and the river lights the lamp.*

So our neuron never saw the word "as". It only saw a river that had been told about it.

The gallery lights up, then the rooms. **[pause, a second and a half]** before this line.

Attention brings the news, then, and the MLP reacts to it. But couldn't attention do both, and save us the trouble?

*The lamps vanish and the two tables meet.*

To see why not, let's take away the bend for a moment.

*They become a single one.*

Then the first table feeds straight into the second, and two tables in a row can always be replaced by a single one, so we'd have spread out to three thousand numbers for nothing.

*All 269 sums on the page as bars, 93% of them below the line.*

You can see the damage in our neuron as well. On more than nine out of ten words on that page its sum was below zero, typically around minus one point three.

*The bars below turn red.*

Without the bend, it would be pouring the opposite of "as" into nearly every word it reads, loudly here, softly there, but never silent.

*They vanish, and only the gold ones are left.*

The bend is what allows it to keep out of things that are none of its business.

*Three strips, scaled and added (illustration).*

And that's what attention can't give us, because once it has decided where to look, all it does with what it finds is to scale it and add it up.

*1.2's flat sheet, tilting.*

In our second video that was the flat sheet, which you can tilt but never fold.

*Scores become weights (illustration).*

You may object that attention has a softmax, and a softmax certainly isn't flat.

*Five strips merge into an average.*

That's true, but it only shapes the choice of where to look. What gets carried over is still an average.

*One lamp, dark then lit, and from it the whole wall.*

To react to what has arrived, to say "if this, then that", each river needs a bend of its own, and here it gets three thousand of them in every block.

## 5 · Counting squares

*Lists pile up until they're a square table.*

All those lists have to be stored somewhere, so let's count what this costs in GPT-3, whose river has twelve thousand two hundred and eighty-eight numbers.

A table that turns one river into another is a square, with about a hundred and fifty-one million weights, and I'll use that as my ruler.

*The square shrinks to one of twelve places. Four of them fill for attention.*

Attention needs four of these, for the queries, the keys and the values, and one more to put the results back into the river.

*A lamp with its two lists.*

The MLP keeps two lists for every neuron, one to search with and one to pour, and each is as long as the river. And there are four times as many neurons as there are numbers in the river.

A large question mark. **[pause, two and a half seconds]**

So how many squares does it need?

*Four gold squares, and four more.*

It's four for the search lists and another four for the pours, which makes eight out of twelve.

Two thirds of every block sits in the part that the famous title leaves out.

*One bar for all of GPT-3.*

With ninety-six blocks, that's a hundred and sixteen billion weights out of a hundred and seventy-five.

*Page 5 of the paper, with 512, 2,048, 512.*

And if you look inside that paper, on page five, there it is, in every layer, with the same expansion by a factor of four.

*The old bend and a newer one.*

Many newer models, including the Llama family, have rebuilt the bend.

*The second list turns a tap on the pipe of the first.*

There, each neuron has two search lists instead of one, and the second works like a tap, which decides how much of the first gets through.

*SwiGLU. Noam Shazeer, 2020.*

These gated units have names like SwiGLU, and Noam Shazeer, one of the authors of the 2017 paper, found in 2020 that they worked slightly better.

*The sentence, word by word, with a marker on "divine benevolence".*

As for the reason, he wrote: "We offer no explanation as to why these architectures seem to work; we attribute their success, as all else, to divine benevolence."

## 6 · Where is Paris?

*Our lamp with a name plate.*

So the MLPs hold most of the numbers, and we've met a neuron whose job you can put into words.

*Eight lamps, each with a fact (illustration).*

From there it's a small step to a very appealing picture, in which every fact has a lamp of its own.

*The Louvre's lamp goes out, and its plate becomes a question mark.*

Somewhere there'd be one that knows that the Louvre is in Paris, and if you unscrewed it, the model would forget.

*The sentence, with Paris at 42%.*

Let's go and look for it. After "The Louvre is a museum in", GPT-2's favourite next word is indeed "Paris".

*All 36,864 neurons as one field that fills the frame.*

Here are all of its neurons, nearly thirty-seven thousand, and I've sorted them by how hard each one pushes towards that word.

*The two strongest light up.*

If a fact had its own lamp, the first one or two would do most of the work.

A gauge with a mark at half. **[pause, three seconds]** The lamps light in order of strength while it creeps along.

So how many do you think it takes to get halfway?

*It stops at 1,756.*

It takes well over a thousand.

"Paris" is what comes out when a great many small pushes are added up.

*The strongest one, large.*

But what about the strongest of them, is that at least a Paris lamp? Let's have it read our novel.

Three clippings with the next word missing. **[pause, two seconds]**

It lights up at "by the tidal train, for", and at "on a visit to a friend in", and at "he was to cross to". Can you tell what it's waiting for?

*Dover, the south of England, Ostend.*

It's waiting for the name of a place, and it doesn't seem to care which one.

*Without it: Paris 32.5%, still first.*

And if I unscrew it, "Paris" is still the favourite.

*160 lamps, lit one by one.*

In 2021, Mor Geva and three colleagues looked at a hundred and sixty neurons in another language model, and had people read the passages that set off each of them the most.

*One lamp with four patterns (illustration).*

They found a pattern in every single one, but usually more than one, and on average between three and four.

*Facts on the left, neurons on the right, threads between them (illustration).*

So as far as anyone can tell, a fact is spread over many neurons, and each neuron takes part in many facts.

Why a network would tangle things up like that gets a video of its own, when we look inside these models.

## 7 · Back to the capital

*The dark machine, and the climb.*

So let's go back to the machine that could only say "wrong". Its attention was still running, and the words were still passing each other notes, but in none of the twelve blocks was anybody left to react to them.

*The rooms light up. The camera flies into one, and the wall of lamps opens.*

With the rooms open, each word gathers what it can from the others, and then goes off by itself to be checked against thousands of patterns at once, where those that fit pour something in and the rest stay quiet.

*The ship sentence, block 9: sea 23%, hill 19%, lake 19%, ocean 13%.*

That's what happened to our ship. By block nine, its last river had gathered enough to lean towards the sea.

*The lamps that push ocean light up, and ocean goes to 59%.*

Then, in the room beside it, the lamps that fitted poured in "ocean", a word that nobody in the sentence had said.

*Up through the lit machine.*

So that's where most of a big model lives, and where a good part of what it knows seems to be kept.

*River and lamp drive each other up, while three dark lamps stay dark (illustration).*

There's one thing I've quietly relied on, though. The bigger the numbers in the river, the harder our neuron pours, and what it pours can make them bigger still for the next block.

*One river swells, the other fades. End card: Keeping the Signal Alive.*

So what stops the signal from growing out of all proportion on its way to the top, or from fading away?

---

## For the video description

- **Look back:** in 1.2, why couldn't a flat sheet get all four sentences right? And in 2.5, what does a block do to the river besides reading it?
- **Predict it:** a model's MLPs expand to only twice the width of the river. What share of a block's weights do they hold? (Four squares out of eight, so half.)
- **Try it:** pick any neuron in GPT-2, find the passages in a book that light it up the most, and try to name it honestly. Then look at the fifty next-best passages, and see whether the name survives. Our code is in the repository.
- **Fine print:** we say "word" where GPT-2 uses tokens, so "lithe" and "supple" are two pieces each, and we show the second. I picked the "as" neuron because it's unusually clear. It sits in the last block, so what it pours goes straight to the final scores. "Taking out" a neuron means setting its value to zero. The page was read on its own, without the chapter before it. In 20,480 tokens from forty places in the book, the neuron goes above 3 fifty-three times: 32 times shortly after "as", 11 times after "so" and 5 times after "such". It reads a normalised copy of the river (2.7). That normalisation isn't a flat operation either, but it does the same to every river and can't look for a pattern. GPT-2's bend is called GELU. "The strongest push towards Paris" counts only what a neuron pours at the last word, not what it does through later blocks. Half the push takes 1,756 of the 18,440 neurons that push "Paris" up at all, and the strongest supplies under one percent. A 2022 paper did find small groups of neurons, about four per fact in its setup, whose silence lowers the chance of the right answer by 29% on average: part of a fact, and not one neuron. The count for GPT-3 is ours, from its published sizes.
- **Read a page:** page 3 of Geva et al., with a table of neurons and the passages that set them off.
- **Papers:** Geva et al. 2021, *Transformer Feed-Forward Layers Are Key-Value Memories*, [arXiv:2012.14913](https://arxiv.org/abs/2012.14913) · Shazeer 2020, *GLU Variants Improve Transformer*, [arXiv:2002.05202](https://arxiv.org/abs/2002.05202) · Vaswani et al. 2017, *Attention Is All You Need*, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) · Brown et al. 2020, *Language Models are Few-Shot Learners*, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) · Dai et al. 2022, *Knowledge Neurons in Pretrained Transformers*, [arXiv:2104.08696](https://arxiv.org/abs/2104.08696) · Touvron et al. 2023, *LLaMA*, [arXiv:2302.13971](https://arxiv.org/abs/2302.13971)
- **Another way to see it:** 3Blue1Brown, [*How might LLMs store facts*](https://www.3blue1brown.com/lessons/mlp)
- **Text:** Wilkie Collins, *The Moonstone* (1868), [Project Gutenberg eBook 155](https://www.gutenberg.org/ebooks/155)
