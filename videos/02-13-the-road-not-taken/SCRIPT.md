# 2.13 · The Road Not Taken: BERT

- **Draft 2, after the audit, as recorded.** Narration is plain text. *Italics* describe the picture.
- Every score is the papers' own, copied into [`data/papers.json`](data/papers.json). What BERT and GPT-2 put into the blanks is real, from [`experiments/blanks.py`](experiments/blanks.py). Nothing was trained. Sources are in [`FACTS.md`](FACTS.md). Simulated pictures carry the tag "illustration" on screen.
- Why the other road won is partly interpretation, and section 6 says so.

**Objects that return**

- **The blank**, a tile lying face down with a gold rim: in the first shot, at the end of the sentence in section 5, and in the last scene.
- **The grid** of 2.3 in three patterns: all open (BERT), staircase (GPT), both (two towers).
- **The building** of 2.1 with its river, seen from far away.
- **The weights** in section 3: how far they hang down is what the mask costs.
- **The full stops.** The shot to remember, in section 5.
- **Colours.** Gold marks what the voice is talking about. Probabilities are white bars. Blue is only the river. Red is for what a word may not see and for mistakes.

---

## 1 · One word missing

*The sentence in large tiles. One tile turns face down and gets a gold rim. The other tiles light up as they're read.*

I've taken one word out of our old sentence, so now she poured water from the bottle into the cup, until the something was full.

*A question mark under the blank.*

What's under the tile?

*A cup and a glass as outlines. Beams from the blank to "was" and "full".*

You'd probably say it was the cup, or a glass perhaps, and to get there you looked at what comes after the gap.

*Night falls over "was full". Beams to the left only.*

Now, GPT-2 can't do that, because it only ever looks to the left.

*Bars, GPT-2 small: water 13%, liquid 5%, cup 2%, sugar 2%, contents 1%.*

For GPT-2, the text stops after the words "until the", and its favourite is "water".

*The night lifts, and beams go both ways.*

But there's another machine of about the same size, called BERT, which looks both ways.

*Bars on the same scale, BERT base: glass 59%, cup 19%, bottle 4%, bowl 2%, mug 2%, each with its outline.*

It says "glass", which isn't even in the story, and then "cup".

*Two buildings with a river, and eight dots between them that slide to BERT, one by one.*

BERT came out of Google in 2018, a few months after the first GPT, and beat it on one language test after another.

*GPT's building goes dim, and a search box lights up beside BERT's.*

A year later it was at work in Google Search.

*GPT's building moves to the middle, and the view draws back until there are hundreds.*

And yet nearly every chatbot you've ever talked to is built on GPT's plan.

*Title over the wall of buildings.*

So how did the machine that was losing on those tests end up everywhere?

## 2 · Lifting the night

*Two buildings: "BERT reads" on the left, "GPT writes" on the right.*

Last time we saw a translator with two towers. GPT is the tower that writes, standing on its own, and BERT is the one that reads.

*The grid of 2.3, all open. One row, "bottle", and its thirteen words.*

What sets them apart is this grid, where each row shows what one word may look at.

*Beside GPT's building the night comes in. Gold rims on the squares it hides: each next word.*

In GPT the upper right is dark, so that no word can see what comes next.

*The night goes, BERT's building.*

BERT lifts that night, and every word may look at every other.

*The cheat of 2.3: the surprise falls off a cliff while the bright line appears one step right of the diagonal. Illustration.*

We've tried that before, and it went badly. Without the mask, our machine copied each answer from the word next door, and learned nothing at all.

*A question mark.*

So why doesn't BERT cheat?

*2.1's rivers over thirteen words. The question "next?" goes out everywhere, two words are taken away, and blanks lie in their places.*

Because its makers changed the game. Instead of asking for the next word, they take about one word in seven out of the sentence, put a blank in its place, and ask what was there.

*Beams from everywhere to the blanks. The two words are gone.*

Once the answer has left the room, it doesn't matter who looks where, because there's nothing left to copy.

*Sheets of text stream past, full of blanks that keep changing.*

After a few billion words of that, you have a machine that's good at reading.

*A gold layer on BERT's roof. Reviews with their marks, then a new one that the machine marks itself. Illustration.*

Then you put one small layer on top, show it a pile of marked examples, and it learns to tell you whether a review is friendly.

## 3 · Where does it hurt?

*Eight tests, GPT's dot and BERT's dot on each (Table 1).*

So how much better does it read? In a set of eight tests, a BERT of the same size as the first GPT won all eight.

*A low and a high pile of paper. Illustration.*

But it had also read more text, so we can't tell yet what did it.

*One pile feeds two grids. One stays open, the night falls over the other.*

The paper has a fairer comparison. The authors took their own machine, with the same text and the same recipe, and trained it once with blanks, and once from left to right with the mask on.

*Cards: a running film, and two sentences with an arrow.*

Here are three of the tests they gave to both. The first asks whether a film review is positive, and the second whether one sentence follows from another.

*A page on which a marker finds the answer.*

In the third you get a question and a page of text, and have to mark where the answer begins and ends.

*The cards light up in turn.*

Which of them do you think suffers most from the mask?

*Weights hang from a rail, "mask off". They drop by 0.5 and 1.8 (Table 5).*

On the film reviews it costs half a point, and on the second test not quite two.

*The third drops by 10.1.*

But on finding the answer in the page, it costs ten.

*"Who opened the bottle?" The river over "the" is lit, and "old baker" lies in the dark. Illustration.*

I think you can see why. To mark where an answer starts, the river over that very word has to know, and with the mask on, the rest of the answer is still in the dark.

*An extra network on the roof of the masked machine. Light runs through it both ways, and the weight rises to 3.0.*

The authors checked that, too. They put a small extra network on top of the masked machine, one that reads in both directions, and seven of the ten points came back.

*A second weight, "same meaning?", drops by 9.0, and with the network by 10.8.*

It doesn't explain everything, though. On another test, which asks whether two sentences mean the same, the mask costs nine points, and there the extra network didn't help at all.

## 4 · Trained harder

*The open grid, then BERT's building. XLNet's passes it on a ruler: 86.6 and 88.4 percent.*

So was looking both ways the secret? By the summer of 2019 there was a newer design, called XLNet, and on our middle test it had overtaken BERT by nearly two points.

*What the new team kept (grid, blanks) and changed (batches of 256 to 8,000, more passes, the second game crossed out).*

Then a team at Facebook and the University of Washington went back to BERT. They kept its design and its blanks, gave it larger batches and more passes over the text, and dropped a second game that its authors had thought important.

*A question mark on the ruler. **[pause, two seconds]***

Where do you think it landed?

*BERT's building slides to 89.0 and is called RoBERTa. The quote on a strip of paper.*

Just ahead of the newcomer. They called it RoBERTa, and wrote that BERT "was significantly undertrained".

*"Same design, more training", from the empty outline to the new place.*

So before you believe that a new design has won, it's worth asking whether the old one was trained with the same care.

*The staircase grid and a building. Four things that stay the same, and a gold frame around the grid.*

And was that GPT's trouble, too? That autumn, another Google team took a machine of one size, with the same text, the same computing and the same blanks, and only changed the grid.

*A bar at 75. The night lifts over the first eight words, and the bar grows to 82.*

With the mask over everything, it got about seventy-five points on a set of reading tests. With the night lifted over the part it was given to read, it got eighty-two.

*Two roads with grids for signs. Eighteen coins land on BERT's, one on GPT's, and then GPT's lights up.*

So at the end of 2019, if you'd had to bet on one of these roads, I don't think you'd have picked the one we took.

## 5 · The last place

*Eleven test sheets, each with an answer: a label, a score or a marked place.*

But go back to BERT's own tests, and ask what they take for granted. The paper claims records on eleven of them, and the answer is always a label, or a score, or a place in a text that's already there.

*An empty sheet with a blinking cursor.*

Nobody ever asks it to write anything, so let's do that.

*The sentence up to "was", with the blank at the very end.*

We'll give it our sentence up to "the cup was", with the blank at the very end.

*GPT-2's bars: full 12%, empty 8%, filled 4%.*

GPT-2 said "full" here, with "empty" close behind, so what will BERT say?

*One bar, 98%, for a full stop.*

It says "full stop", and gives it ninety-eight percent.

*BERT's real output fills the frame: ninety marks, nearly all of them full stops.*

And if we take that and ask for another word, it gives us a stray quotation mark, and another full stop, and before long there's nothing but full stops.

*Both go on with "Once upon a time", word by word.*

Start them both off with "once upon a time", and GPT-2 goes on, "the world was a place of great beauty and great danger".

*The mark "the end" slides up against the blank. Pages stream past, and their last full stops glow.*

It's easy to laugh, but we've set a trap. BERT's texts come with a mark that says "the end", and our blank sits right in front of it. Texts end with a full stop, so that's what we get.

*A second blank slides in between. Bars: empty 53%, full 38%, filled 6%.*

And you can check that, because if we put one more blank behind the first, its two favourites are "empty" and "full".

*The second blank glows.*

So BERT does have a word for us, but only when something else is still to come.

*The open grid beside BERT's building, last row in gold.*

Now look at the grid once more, and at the row of the last word, the one that has to go on.

*A light sweeps to the right through every row but the last.*

We lifted the night so that every word could look to its right, and what does this one find there?

*Right of the last row: dashed tiles, "not written yet".*

It finds nothing at all, because nobody has written it yet.

*Night again. The upper rows go dim and the last one stays the same. A new word appears at its end.*

If night falls again, every other row loses something. The rivers it looks back at are a little poorer for that, but the last row itself loses nothing, and that's the only one that does the writing.

*A page of blanks fills in, a few at a time. Illustration.*

You can get a machine like BERT to write by filling in a page of blanks a few at a time, and we'll meet models that do just that in Part 10.

*A new word sends light to all the old ones. Every river goes out and is filled again.*

But going word by word is expensive. Every old word can see the new one, so all the rivers change, and nothing from the last trip can be kept.

## 6 · The question changed

*Six readers, each with its own roof and its own pile. Then one writer, with a review and the question "Positive or negative?"*

By then, people had started asking for something else. A reader needs a new top layer and a pile of marked examples for every job, but a writer can take the job as part of the text.

*The next word comes out: "positive". Illustration.*

Ask it whether a review is positive or negative, and its next word is the label, because a label is only a very short text.

*GPT-3's building and the staircase grid. The quote on paper, then a sentence written word by word, and one scored word by word.*

In 2020, OpenAI followed this road to GPT-3, and the paper is surprisingly frank about why. Left to right is "straightforward to both sample and compute likelihoods", which means that it's easy to let it write, and easy to score.

*The second quote. The open grid rises, the staircase sinks.*

And they say that this comes "at the cost of potentially worse performance" on tasks where it helps to look both ways. So they weren't claiming that it understands better.

*The same words twice, thirteen stars and two.*

There's also the matter of practice. Our thirteen words give GPT thirteen exercises, and BERT only about two.

*A race of two grids, left to right against both towers. The first wins, then, after extra training, the other. Illustration.*

And the reader's advantage never quite went away. In 2022, researchers compared several large designs. Given a new job straight away, the left-to-right machine did best, but after extra training on lots of jobs, it was the one with both towers.

*BERT's own grid stands outside the track. Then four reasons under bars that won't settle, with a question mark.*

BERT's own design wasn't in that race. And how much each of these reasons counted, I can't tell you, so take this as my reading of the story.

## 7 · Both roads

*Google's own example, "2019 brazil traveler to usa need a visa", with beams to "to". One search box in ten lights up.*

BERT's own road didn't come to an end, though. When Google put it into Search, it said that BERT would help with one in ten English searches in the United States.

*Many pages: a lens finds one, then all of them are sorted into three boxes.*

Whenever the text already exists, and the job is to find it or sort it, a reader is still a good thing to have, and we'll build on that in Part 9.

*Three pictures: the open grid with a tick, a dial for training, a fork in the road where "would win" is crossed out.*

So the paper claimed that looking both ways makes a better reader, and it does, though part of the lead was a matter of training. What it never claimed is that the better reader would win.

*Page 8, Table 5. A card with a question mark covers the numbers.*

If you'd like to read one page of it, take page eight, and cover the numbers in the table before you look.

*The first sentence again. The blank turns over: "glass".*

So let's go back to our blank. If a word is missing from the middle, you should ask BERT.

*The strip moves on, and a new blank stands in front of black. Beams to the left only.*

But if what's missing is everything that comes next, there's nothing on the right to look at, and then you want the machine that never had it in the first place.

*The staircase grid beside GPT's building. A light runs back along the last row.*

That's the one we'll stay with, and whatever it does, it has to do by looking back at what's already been said.

*It searches, back and forth. End card: "Next: Seen This Before: Induction Heads".*

So what does it learn to look for? There's one trick that nobody taught it, and we can catch it in the act.

---

## For the video description

- **Look back:** in 2.3, what did the machine do when we took its mask off? And in 2.10, why may old keys and values be kept?
- **Predict it:** a text of a thousand tokens. How many exercises does GPT get from it, and how many does BERT? (About a thousand, and about 150.)
- **Try it:** ask BERT and GPT-2 to fill the same blank, then ask both to go on with a story. Our script is in the repository.
- **Reading skill:** "compared with what?" Ask which task a paper takes for granted, and whether the other side was trained with as much care.
- **Fine print:** we say "word" where the models use tokens. BERT's fillings come from the released small model without capital letters, on one sentence, always taking its favourite. That the end mark behind the blank makes it say "full stop" can be tested: with a second blank in between it says "empty" 53%, "full" 38%, and when the text goes on it says "full" 60%. With the end mark simply cut off, nothing reaches 3%, because it has never seen such a text. Of the words picked for BERT's game, eight in ten become a blank, one in ten is swapped for a random word, and one in ten is left alone. In the test of the mask, both models were trained without BERT's second game, and the scores have no error bars. The three large models on the ruler (BERT 86.6, XLNet 88.4, RoBERTa 89.0) had read the same books and encyclopedia; with ten times the text and longer training RoBERTa reached 90.2. BERT's authors did find their second game useful; the RoBERTa team suggests that the two groups may have removed it in different ways. In T5's comparison we show two machines with the same parameters and computing, 74.7 against 81.8 on GLUE; a full two-tower machine had twice the parameters and did a little better still, 83.3. GPT-3's authors expected that a large machine that looks both ways would do better after extra training. An exercise with a blank isn't worth the same as guessing the next word, so counting them is only a rough measure. ELECTRA's authors name it as a waste, and Yi Tay, who worked on such models at Google, counts it against the blanks too, but he puts BERT's decline down mostly to people wanting one model for every job. The 2022 comparison left out designs like BERT's, which can't write text in the usual way. The mask does cost a writer something indirectly, because the earlier rivers it looks back at have only seen what stood to their left. A few newer chatbots do write by filling in blanks.
- **Read a page:** page 8 of the BERT paper, with Table 5.
- **Papers:** Devlin et al. 2018, *BERT*, [arXiv:1810.04805](https://arxiv.org/abs/1810.04805) · Liu et al. 2019, *RoBERTa*, [arXiv:1907.11692](https://arxiv.org/abs/1907.11692) · Raffel et al. 2019, *T5*, [arXiv:1910.10683](https://arxiv.org/abs/1910.10683) · Brown et al. 2020, *GPT-3*, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) · Clark et al. 2020, *ELECTRA*, [arXiv:2003.10555](https://arxiv.org/abs/2003.10555) · Wang et al. 2022, *What Language Model Architecture and Pretraining Objective Work Best for Zero-Shot Generalization?*, [arXiv:2204.05832](https://arxiv.org/abs/2204.05832) · Yi Tay 2024, [*What happened to BERT & T5?*](https://www.yitay.net/blog/model-architecture-blogpost-encoders-prefixlm-denoising) · Google 2019, [*Understanding searches better than ever before*](https://blog.google/products/search/search-language-understanding-bert/)
