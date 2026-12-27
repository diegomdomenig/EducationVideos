# 10.5 · Shrinking the Memory: From GQA to MLA

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- We trained and timed nothing. Every size is arithmetic from published settings, worked out in [`experiments/notes.py`](experiments/notes.py) and stored in [`data/notes.json`](data/notes.json). Test results come from the papers named on screen, sourced in [`FACTS.md`](FACTS.md). Pictures of what a head looks at are invented and carry the tag "illustration".

**The thread.** How small can a model's notes get before the model gets worse? Written out in full, one reader's book fills the whole pantry. Heads can share their notes, which costs next to nothing in some tests and a few points in others. Then the viewer notices that the full notes are longer than the river they were made from, so nothing needs to be lost at all, and from there it's one step to a short summary that every head reads in its own way. The last doubt, more than a hundred and twenty million unpackings for a single word, goes away when you translate the question instead of unpacking the notes. What none of the tests show is said aloud: how much a model still knows of a whole book.

**Objects that run through the video**

- **The shelf.** The pantry of 10.1 from the front, as large as the frame, 80 GB: sixteen grey blocks of weights at the left, and beside them 64 GB of room. A reader's book of notes is a teal and violet block, drawn to scale. The number of readers that fit stands on it: 1, 4, 2, 14.
- **The wall of cards.** One word's notes: 32 floors high, 32 heads wide, and each field is a card, teal key on the left, violet value on the right. One image, not a thousand objects. It thins from the side as cards are shared.
- **The river cut.** One floor seen from above: the blue river as a band 4,096 cells long, and above it the cards laid end to end, twice as long.
- **The summary.** A short strip, teal shimmering into violet, because it's both at once. It never turns gold or blue.
- **The translated question. This is the shot to remember.** One orange arrow passes through a head's grey table and comes out as a long orange strip of the same length as a summary. The strip then flies along a corridor of 120,000 summaries that reaches to the horizon, and the summaries light up as it passes, all closed, most of them faintly and a few in a blaze: brightness follows the score.
- **Colours.** Orange asks, teal is found, violet is handed over, blue is only the river, white bars are test results. Gold marks the two surprises: that the notes are longer than the river, and the second eleven.

---

## 1 · One reader

*Within half a second, close: a book's pages stream in, and one teal and violet block swells. The camera runs along the shelf with it until it hits the far wall with a jolt: 63 GB. Then the whole shelf, sixteen grey blocks at the left. The book of a second reader knocks at the top, outlined in red, and doesn't get in.*

One person hands our small model one book, and the pantry is full. It holds the model and the notes on that book, and nobody else gets in.

*Four blocks of 16 GB, "4 readers", as in 10.1. Then only one is left, and it swells to its full size: "1 reader", again with a jolt.*

I did promise you four readers like that, but I didn't tell you that their notes had already been shrunk. If the model wrote them the way we built it in Part 2, this is what a single reader would bring.

**[pause, one second]**

*The block shrinks again, 63, 16, and goes on shrinking. The camera follows it down to a thin slice, beside a question mark.*

So somebody found a way to cut these notes to a quarter, and since then people have gone a good deal further. How small can they get before the model gets worse?

*Title.*

## 2 · Thirty-two cards

*One floor of the tower, close. The questions sweep over the lines of a text, and the camera travels along them, then takes in the whole row. A row of thirty-two heads, each an orange arrow with an open head. The river of one word comes up from below, and in place of the text, cards deal themselves out, one in front of every head: teal strip, violet strip.*

On every floor of the tower there's a row of heads, and each of them asks its own question about the text. So for each head, a word writes a key, by which it can be found, and a value, which is what it hands over. I'll call those two together a card.

*One card, very close: 128 teal cells, 128 violet cells. The view pulls back over 32 cards, then 32 floors, and the wall of cards fills the frame. Counter: 256, 8,192, 262,144.*

A key is a hundred and twenty-eight numbers long, and so is a value. With thirty-two heads on each of thirty-two floors, one word leaves more than a quarter of a million numbers, which is half a megabyte.

*The wall becomes one thin sheet. Behind it, sheet after sheet, a whole book of them, 120,000, and the block on the shelf: 63 GB.*

The book has a hundred and twenty thousand tokens, and that's our sixty-three gigabytes. If you had to get it down, where would you start?

**[pause, three seconds]**

## 3 · Many questions, one card

*One floor. One card after another goes dark for a moment, and nothing happens. Then all thirty-two slide together until a single one is left, and all thirty-two orange arrows point at it. Corner: "Shazeer, 2019".*

I'd start with the heads. In Part 2 we found that you'd hardly miss most of them one at a time, so perhaps they don't all need a card of their own. In 2019, Noam Shazeer at Google let all the heads on a floor share a single one, which would make our notes thirty-two times smaller.

*The shared card, with thirty-two arrows on it. For a moment they all lie on top of each other, as one.*

But if they all read the same cards, won't they all end up looking at the same word?

**[pause, two seconds]**

*The plane of 2.2, as large as the frame, moving to the left when the bars need room. Four teal keys for four words: poured, water, bottle, cup. The orange arrows fan out, and each comes to rest beside a different key. Bars grow on the words, a different set for each head. Tag: "illustration".*

They don't, because only the cards are shared, and every head still asks a question of its own. With the same four cards on the table, one head goes for "cup" and another for "poured", depending on which key its question comes closest to.

*The single card, close. Labels crowd onto it from all sides, "a noun?", "in quotes?", "said before?", until its cells flicker and overlap.*

It does get crowded on a shared card, though. Whatever any head might want to know about the word has to fit into the same hundred and twenty-eight numbers.

*Sixty-four heads with a card each. The cards slide together into eight, and the arrows gather in eight groups. Then three white bars, close in height: 47.2, 47.1, 46.6. Corner: "Ainslie et al., 2023, average over seven tests".*

In 2023, another team at Google tried the middle way, with one card for each group of heads. When they cut a model with sixty-four heads down to eight cards, its average on seven tests, mostly condensing articles, went from forty-seven point two to forty-seven point one. With a single card, it was forty-six point six.

*The shelf. The 63 GB block thins to 16, and there's room for four. Label: "grouped-query attention, GQA".*

Our small model has eight cards on every floor instead of thirty-two, and that's how four readers got in.

## 4 · Is sharing free?

*The eight groups, "is sharing free?". Three models side by side: a card each, 8 cards, 1 card. Three exam papers, and crosses appear in their boxes. Then one large chart, percent up the side. Three white bars rise beside a dashed line at 25, "guessing": 45, 41, 38. Corner: "DeepSeek-V2, 2024, Table 8. MMLU".*

So is sharing free? Not always. In 2024, a Chinese lab called DeepSeek trained three models of about the same size from scratch, and gave them an exam with four answers to choose from. With a card for every head, the model got forty-five percent right, with eight cards forty-one, and with only a single card, thirty-eight. Blind guessing would get you twenty-five. They had a rival idea of their own to offer, so keep that in mind.

*Something shimmers under a lid: DeepSeek's own idea. Then Meta's pair on the same scale, averages of eleven tests: 44.2 and 44.3. Corner: "Llama 2, 2023, Table 18, our average". Then both pairs, "−4 points" and "no loss" above them, and three labels in the gap: other models, other training, other tests. At the end eight cards shrink to almost nothing.*

Meta had made a similar comparison the year before, and on average over eleven tests, eight cards did as well as the full set. Why one lab loses four points and another next to nothing, I can't tell you, because the models, the training and the tests were all different. But sharing can cost something, and we'd like to go far below eight cards.

## 5 · Longer than the river

*One floor from above. The thirty-two cards lie end to end, a teal and violet band that runs out of the frame. The camera pulls back until it fits: 8,192.*

So let's put all the cards back. Laid end to end, the notes on a single word, on one floor, are a list of eight thousand one hundred and ninety-two numbers.

*The band moves up, and below it the word's own river comes in from the left, blue, to the same scale. It stops half-way: 4,096. A light runs along both at the same speed, and on the river it has to stop.*

And here's the river of the word that wrote them. At this point it's a list of four thousand and ninety-six. Do you see what's strange about that?

**[pause, three seconds]**

*The half of the band that sticks out beyond the river glows gold, "twice as long". Then a grey table lights up between the two strips, and light runs through it from the river to the cards.*

In our model, the notes are twice as long as the thing they're about. Every one of those keys and values was worked out from that river, by sending it through a table that never changes, so there can't be anything on the cards that wasn't in the river.

*The cards dissolve, all thirty-two. Only the blue strip stays, moves to the middle, and is copied upwards, one on each of thirty-two floors. A head reaches for one of them, a grey table lights up, and out comes "its own card again".*

So we could throw away all thirty-two cards, and keep a copy of the river on every floor instead. Whenever a head wants its card, it can make it again, number for number.

*The shelf: two blue blocks of 31 GB. "2 readers", "nothing lost".*

That gives us room for two readers instead of one, and nothing has been forgotten.

## 6 · A summary that everyone can read

*The river strip, 4,096 cells. The heads' arrows light up only some stripes in it, and the rest stays dim. Tag: "illustration".*

The heads probably don't use everything in the river. So could there be something even shorter, from which each of them can still work out its card?

*5.3's picture: a row slides along the river strip and squeezes it into one number. Then 512 rows, a grey table, and out comes the short shimmering strip.*

The video on LoRA showed us how to squeeze a list. One row of weights turns a whole signal into a single number, which says how much of one pattern is in it. Five hundred and twelve such rows give you a summary with just as many numbers.

*The strip floats in the middle. Around it the heads, each with its own small table. Light runs from the strip through the tables, and out of each comes a different card.*

And then each head gets a table of its own, which unpacks that summary into its own key and its own value. So unlike a shared card, the summary can tell each of them something different.

*A floor of DeepSeek's model fills the frame, 128 cards: 32,768. It makes room for the part that's kept, a sliver to the same scale, and a gold cone enlarges it: 512, + 64, and a small clock face. "57 times smaller". Label: "multi-head latent attention, MLA".*

That same year, DeepSeek built exactly this. Their model has a hundred and twenty-eight heads, so full cards would come to almost thirty-three thousand numbers on every floor. They keep a summary of five hundred and twelve, and another sixty-four for the clock hands, which have to stay outside. That's fifty-seven times less, and they called it multi-head latent attention, or MLA.

*Eight pairs of bars in two groups, grey for full cards and white for summaries, headed "notes 7 times smaller" and "25 times smaller". Seven right-hand bars stand a little higher, one, red, a little lower, with the differences in points above. Corner: "DeepSeek-V2, Table 9".*

They compared it with full cards on two pairs of models, where the notes shrank seven and twenty-five times. In seven of eight comparisons, the model with the summaries did better. That's a lab testing its own idea, and they don't say why less should be more.

## 7 · Turn the question round

*The corridor: 120,000 closed summaries, reaching to the horizon. On it: 32 × 32 × 120,000 = 122,880,000.*

But now, for every new word, thirty-two heads on thirty-two floors would each have to unpack a hundred and twenty thousand summaries. That's more than a hundred and twenty million unpackings for a single word. How is that supposed to be quick?

**[pause, three seconds]**

*Large tiles. Summary: 3, 2. The head's table: "sum", "difference". Out comes the key: 5, 1. The orange question: 2, 1. 2 × 5 + 1 × 1 = 11.*

There's a way out, and we can find it with small numbers. Say the summary is three and two, and this head makes its key from their sum and their difference, which gives five and one. Its question is two and one. Two times five and one times one makes a score of eleven.

*The key fades. The summary 3, 2 lies there closed. Two tiles, "first" and "second". The sum, twice, drops 2 and 2 onto them. The difference, once, drops 1 and −1. The columns close up: 3 and 1.*

Now let's leave the summary closed, and ask what the question wants from it. It wants the sum twice, which is two of the first number and two of the second. And it wants the difference once, which is one more of the first, and one of the second taken away again. That makes three of the first and one of the second.

*3 × 3 + 1 × 2 = 11. "11 again", in gold.*

Three times three, and one times two, is eleven again.

*The shot to remember. The corridor. One orange arrow passes through the grey table and unfolds into a long orange strip, just as long as a summary. It lifts off and races down the corridor to the horizon, and the summaries light up as it passes, all of them closed: most stay dim, a few blaze. Then the other thirty-one follow. No narration for the last five seconds.*

So there was no need to unpack anything, because we translated the question into the language of the summary instead. Each head has only one question, so it translates that once, and then runs along all hundred and twenty thousand summaries as they are.

**[pause, five seconds]**

*The way back: from the lit summaries, violet light flows into one blended strip, and only that goes through a table.*

What comes back works the same way: you blend the summaries by those scores, and unpack only the result.

*Two columns side by side, door and chef. The translated question is laid beside the old one: 512 cells against 128. The chef's column rises a little, the door's falls a long way.*

You might think all this is about doing less maths, but the translated question is four times as long as the old one, so there's more to multiply. It pays off because the chef was mostly waiting anyway, and far less has to come through the door.

## 8 · Fourteen readers

*The shelf, full frame. The book block shrinks from 63 to 4.4, and one after another fourteen of them slide in. "14 readers". Label: "size only".*

So let's give our small model summaries of that size. The book shrinks to four and a half gigabytes, and where there was room for one reader, there's now room for fourteen. That's only the space, and I can't promise it would be as clever.

*The fourteen blocks go on shrinking: "how small can they get?". An exam sheet and a short page on one side, a whole book on the other. The first two get a tick, over the book stands a question mark. Then two strips to scale: eight shared cards, long, and the summary, much shorter.*

And how small can the notes get? I can't give you a number. The tests we've seen are exams and short texts, and none of them asks what a model still knows of a whole book. What they do show is that size isn't the whole story. At DeepSeek, eight shared cards lost points, and a much smaller summary, in a different test on other models, mostly didn't.

*2026. The heads' small unpacking tables dim and fall away, and the questions go straight to one shared strip. Four blocks to scale, like steps: 8,192, 2,048, 576, 512 numbers on every floor. Then the questions grow to the length of the note, and four neighbouring word tiles slide together above it. Corner: "DeepSeek-V4, 2026".*

It isn't settled. In 2026, DeepSeek dropped the unpacking and went back to a single card for all the heads, five hundred and twelve numbers long. I read that as one more step down the same road, because if every question can be put into the language of the summary, the heads may as well learn to ask in it from the start. Most of its notes now cover several words at once, but that's for another day.

*The corridor again, from the front. The orange strip runs to the horizon. A new word, and it runs again. And again. "Really everything?"*

But we've only made the notes thinner. For every word it writes, our model still goes past all hundred and twenty thousand of them. If somebody asked you about a book you'd read, you wouldn't leaf through all of it for every word of your answer. So does the model really have to look at everything?

*End card: "Next: Looking Selectively".*

---

## For the video description

- **Look back:** in 2.10, why does a word leave a key and a value behind, but no query? And in 5.3, what did the row of a pair do, and what did the column do?
- **Pause and check:** a model has 40 floors, and on each of them 8 cards with 2 × 128 numbers of 2 bytes. How big are the notes on one token, and on 100,000? (163,840 bytes, and 16.4 GB.)
- **Predict it:** a head's table makes the key from twice the first number and the first plus the second. The question is one and one. What's the question in the language of the summary? (Three and one.)
- **Try it:** the size of the notes in bytes is 2 × floors × cards per floor × numbers per key × tokens × bytes per number. Look up `config.json` for three open models and fill it in. The number of cards is called `num_key_value_heads`. Where you find `kv_lora_rank`, the model keeps summaries, and it's that number plus `qk_rope_head_dim` instead of 2 × cards × numbers per key.
- **A larger model:** Llama 3.1 with 70 billion weights has 80 floors and 64 heads. For 131,072 tokens, cards for all of them would take 344 GB. Its eight shared cards take 43.
- **Fine print:** the pantry is an 80 GB chip with 16 GB of weights, as in 10.1, with nothing kept free, and two bytes for every number. The small model is Llama 3.1 with 8 billion weights: 32 floors, 32 heads, 8 cards, a river of 4,096 numbers. "Exactly the same numbers" is true on paper; a computer may round the last digits differently. What gets kept is the river after normalisation. For our model, the four and a half gigabytes are only a size: 512 + 64 numbers for each floor.
- **The sixty-four numbers for the place:** rotary clocks (2.8) turn every key by an angle that depends on where its word stands. A question that's been translated once can't undo a different turn for every note. So DeepSeek leaves the summary unturned, and adds one small shared key, 64 numbers long, that carries the clock. Counting that, the notes are as large as 2.25 shared cards would be.
- **About the tests:** Google cut down an existing model, by averaging its cards and training it for another five percent of the time. Its 47.1 is an average of seven tests with different scales. DeepSeek trained its three 7-billion-weight models from scratch and changed the number of floors to keep the sizes equal; we show the exam MMLU, and the other three in the table fall in the same order. The same exam is among Meta's eleven tests, and there eight cards lost 1.1 points (28.0 against 26.9, close to guessing). As far as we can tell, every model in these tests was trained once. Google's articles had at most 2,048 tokens. Meta trained models with 30 billion weights for a short time, and with one card they came out a little lower, 43.8. In DeepSeek's test of the summaries, the notes were 7 and 25 times smaller than with full cards, not 57. The one exam where the summaries lost was C-Eval with the smaller pair, 50.9 against 51.6. In Shazeer's own test of a single card in 2019, translations got slightly worse, from 26.7 to 26.5 points.
- **Who else uses it:** Moonshot took summaries over for its Kimi models (Kimi K3 report, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653), section 2.1.2).
- **Can a summary do whatever sharing can?** Yes, if it's as long as the shared cards together and we leave the clocks aside: it can hold a copy of them. The reverse isn't true (Meng et al. 2025).
- **DeepSeek-V4:** its single card is key and value at once. In half of its layers or so, four neighbouring tokens share a note, in most of the others 128, and the newest 128 tokens are also kept one by one. The report gives no separate test of the single card. That it's a step down the same road is our reading, though Meng et al. had argued the year before that a single wide card can do at least as much as a summary of the same size.
- **Read a page:** page 7 of the DeepSeek-V2 paper, Figure 3: four ways of keeping notes, side by side.
- **Papers:** Shazeer 2019, *Fast Transformer Decoding: One Write-Head is All You Need*, [arXiv:1911.02150](https://arxiv.org/abs/1911.02150) · Ainslie et al. 2023, *GQA*, [arXiv:2305.13245](https://arxiv.org/abs/2305.13245) · DeepSeek-AI 2024, *DeepSeek-V2*, [arXiv:2405.04434](https://arxiv.org/abs/2405.04434) · Touvron et al. 2023, *Llama 2*, [arXiv:2307.09288](https://arxiv.org/abs/2307.09288) · Meng et al. 2025, *TransMLA*, [arXiv:2502.07864](https://arxiv.org/abs/2502.07864) · DeepSeek-AI 2026, *DeepSeek-V4*, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348)
