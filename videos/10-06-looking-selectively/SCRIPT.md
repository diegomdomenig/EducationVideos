# 10.6 · Looking Selectively: Windows and Sparse Attention

- **Draft 2, after the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- We trained nothing and ran no model for this video. GPT-2's grids are the real ones that 2.4 measured. The sums are in [`experiments/sums.py`](experiments/sums.py), with the results in [`data/sums.json`](data/sums.json). Every measured result comes from a paper named on screen and is sourced in [`FACTS.md`](FACTS.md). Invented grids and scores carry the tag "illustration".

**The thread.** What may a model leave unread? The obvious answer, everything but the last thousand words, wrecks the model, and four words from the first page repair it, even if they're blank lines. The viewer works out why: softmax has to give away its hundred percent, and the first word is where heads put what they don't need. That repair brings back the model's balance but not its memory, so every word has to choose for itself what to read, with a cheap scout that glances at everything, and in the end the scout is most of the bill.

**Objects that run through the video**

- **The big grid.** 2.3's staircase, as large as the frame: a row for every word that asks, a square for every word it may look at, brightness for its share. One image. It changes shape four times and is never replaced: the full staircase, a **band** along the diagonal, the band with a glowing **left edge**, and the band with the edge and scattered **picked squares**, different ones in every row. Drawn with invented values, tagged "illustration".
- **The wall of 144.** All of GPT-2's heads as small grids, twelve by twelve, in one image. **The shot to remember:** everything dims except the first column of each, and the left edges glow gold, each as bright as its measured value. Some heads stay dark, and the first row is left out, because "she" can only look at herself.
- **The corridor** of 10.5, seen from the front: notes to the horizon. The scout is a thin, fast, pale light that runs along them. Behind it 2,048 notes stay lit, and the orange beams of the heads land only there.
- **The needle.** "As if choosing among … words", a large dial from 1 to 10,000. It shows how much the right word surprises the model. It opens the video and closes the repair.
- **Colours.** Orange asks, teal is found, violet is handed over, white bars are shares and test results. Gold is the surprise: the left edge, and at the end the scout's part of the bill. Red marks the broken model. Blue only for the river.

---

## 1 · One word too many

*Large tiles: "... little or no money in my ▢". Five candidates light up below: purse, pocket, hand, house, bank. Then the needle alone, a dial from 1 to 10,000, rises to 5. Corners: "words from Moby-Dick, to show the idea"; "Xiao et al., 2023. Llama 2, 13 billion weights, one book of 65,000 tokens".*

This model is reading a book, and after every word it guesses the next one. When all goes well, it's about as unsure as somebody choosing between five words, which is rather good.

*Close to the left end of the shelf, notes as tall as a third of the frame. All of them move on by one, the golden first note tips over the edge, and the camera follows it down into the dark.*

To save room, it only keeps its notes on the last thousand and twenty-four words. When one more comes in, the oldest note has to go, the one about the first word of the book.

*The five candidates drown in a wall of any words at all, red. The needle swings from 5 to 5,158.*

And now the model is lost. On average, the right word surprises it as much as if it had been guessing among five thousand.

*Four golden notes land at the bottom, rise to the shelf, four others tumble out, and they take the places. The needle drops to 5.*

In 2023, a team from MIT, Meta and elsewhere found a cure. They gave the model back its notes on the first four words, threw out four others to make room, and it was down to five again.

*The four words, large, above page after page of the long book. They fade and the pages turn red; they return and all is well. At the end only the four words remain.*

So here's a reader deep in a long book, who falls apart unless you remind them of the first four words on page one. What could possibly be in those four words?

**[pause, two seconds. Title.]**

## 2 · Only the last thousand

*10.5's corridor: an orange beam races along the notes to the horizon and back, once for every new word.*

Why would anybody want to throw notes away? In the last video we made them very small, but for every word it writes, the model still goes past all of them, on every floor.

*The big grid. Row after row is added at the bottom, each one square longer, until the staircase fills the frame. Tag: "illustration".*

In our old grid, every word that asks gets a row, with a square for every word it may look at, so each new row is longer than the last.

*One row of a long text, close. A bar of 100% pours itself out over the squares, and almost all of them stay black.*

And most of those squares have to be nearly black. A row only has a hundred percent to give away, and if a hundred and twenty thousand words share that, most of them get next to nothing.

*The staircase. Everything far from the diagonal goes dark, and a bright band remains. The camera flies along it, and its width never changes.*

So the obvious idea is to read the last thousand words or so, and skip the rest. The staircase becomes a band, and every new word costs the same.

*1,024 notes fill the frame, one of them gold. It falls out, and the others turn red.*

I'd expect such a model to become a little forgetful, but not to go to pieces the moment it loses one word out of a thousand.

## 3 · The bright edge

*The wall of 144 fades up, block by block from 1 to 12, full frame, every value as measured. The first row of every grid is left out, since "she" can only look at herself. Tag: "GPT-2 small, all 144 heads, measured".*

So let's find out where a model actually looks. This is GPT-2, reading our sentence about the bottle and the cup, with all of its hundred and forty-four heads side by side. What strikes you?

**[pause, three seconds]**

*The shot to remember. Everything but the first column dims, and the left edges glow gold, each as bright as its real value. A few stay dark. Music, no words, for two seconds.*

In five heads out of six, the brightest column is the one at the very left. So they're mostly looking at the first word, which is "she".

*One row: "was" asks, thirteen white bars over the sentence, averaged over all heads. "She" 52%, the two "cup" 11% together.*

The last word, "was", is about to say something about the cup. But averaged over all the heads, it gives the two cups eleven percent, and fifty-two percent to "she".

*The sentence stretches to 4,096 tiles, and the camera flies over them from the last to the first. The bar there is well over half as high as the frame. Corner: "Xiao et al., Figure 12. Llama 2, 7 billion weights".*

Maybe that's because the sentence is so short. But the team also tried texts of four thousand words. On nearly every floor of a Llama model, the last word still gave more than half to the first.

*The four words, large. They fade out and four line-break signs take their place. The needle hesitates...*

So is the beginning of a text that important? To find out, they replaced the first four words of the book by four empty line breaks.

**[pause, two seconds]**

*...and settles between 5 and 6. Label: "original words 5.40 · line breaks 5.60".*

And that worked nearly as well, so it can't be about what those words say. What counts is that they come first.

## 4 · A hundred percent

*The wall of 144, gold edges glowing, breathing slowly.*

We walked past this in Part 2, where I said that such heads looked as if they had nothing better to do. But why would they look at anything at all?

**[pause, three seconds]**

*One head, as large as the frame: an orange beam sweeps over a row of teal keys and finds no match, again and again. A bar of 100% hangs over it and has nowhere to go. Tag: "illustration".*

Think of the finder from back then, which looks for an earlier copy of a word. Most of the time there isn't one. It would like to look at nothing, but the softmax won't allow that, because its shares always add up to a hundred percent.

*Ballot boxes in a row, one under each tile. Slip after slip drops into the first.*

Here's how the team explains it, and it's the common reading today. It's like an election where nobody may abstain, and if you have no opinion, you want a place for your cross where it does no harm.

*2.3's staircase with its night. The first column is lit from top to bottom; every other column starts further down.*

And why the first word? Their explanation is that it's the one word everybody can see, while every other is hidden from the ones before it.

*A violet thread from the first tile beside the thick violet blocks of its neighbours. Corner: "Gu et al., 2024".*

And it does little harm there. When a later study measured several models, what the first word hands over was mostly much smaller than what the others do, so a head that looks at it adds almost nothing. They call it an attention sink.

*A row of bars: the first word with score 10, a thousand with score 0, shares 96% and a fine dust along the bottom. Tag: "illustration".*

Now we can work out what happens when you take it away. Say the first word scores ten, and a thousand others score nought. After the softmax, the first gets ninety-six percent. The thousand share the other four.

*The first bar is lifted out. The dust trembles, then the thousand bars shoot up together, ×23, and a thousand violet specks pour into the river.*

Without it, the hundred percent still has to go somewhere, so each of the others gets twenty-three times as much as before. A head that had nothing to say now shouts a mixture of a thousand words that it never cared about.

*Three pairs of dials: Llama 2 from 10 to 3,360, Pythia from 12 to 22, Falcon from 12 to 18. Corner: "Xiao et al., Table 2".*

How much that hurts depends on the model. Llama is lost, but two others in the same study only got somewhat worse.

*The wall of 144 again. The gold labels itself: "nothing for me here".*

So be careful when you see one of these grids. It's tempting to read a bright square as "this word is important", and quite often it only means "there's nothing for me here".

*Two white columns: 47% shrinks to 5% while a volume slider beside it glides down. Corner: "Qiu et al., 2025, average over heads and floors".*

You can also give the heads a proper way to abstain. In 2025, a team at Alibaba built a volume control into every head, and on average, the first word's share fell from forty-seven percent to five.

## 5 · Balance, not memory

*The four words above the streaming pages, all calm.*

So with a thousand recent words and four from the beginning, the model is fluent again.

*A question drops in. Its beam runs left, reaches the edge of the window, and stops in the dark. White bars: 86, 80, 79, 75, and then 0. Corner: "Xiao et al., Table 7".*

But if you ask it about the first chapter, it has no idea, because those notes are gone. In the authors' own test, the score dropped to zero as soon as the answer had slipped out of the window. So those four words gave the model its balance back, but not its memory.

*The big grid as a band. In every row, single squares light up far to the left, different ones each time, like a starry sky.*

What it needs from the book depends on what you ask, so every word should choose for itself which notes to read. But how can it know which ones are worth it, before it has read them?

**[pause, three seconds]**

## 6 · The scout

*A thick book. Pages flutter past, and now and then they stop.*

When you're looking for something in a book that you know, you let the pages run past your thumb, hardly reading at all, and stop where it looks promising.

*The corridor. Beside every note a tiny teal strip lights up. One pair, close: 576 cells against 128. Corner: "DeepSeek-V3.2, 2025".*

DeepSeek built that into its model in 2025. On every floor, each word now leaves a second note, a tiny one, only there to be glanced at.

*The scout, a pale thin light, runs along the small strips and leaves a mark over each one, high or low. The highest are picked.*

A scout runs along those small notes and gives every word a mark, and the two thousand and forty-eight with the best marks go to the heads, which read them properly and ignore the rest.

*The second big shot. The camera flies down the corridor behind the scout. 128,000 notes glimmer as it passes, 2,048 stay lit, and the orange beams land on those, near and far. The next word arrives, the scout runs again, and the pattern of lights changes completely.*

**[pause, five seconds of music]**

*Two curves over the same text: where the heads really look, and the scout's marks. The second wobbles, then snaps onto the first. Tag: "illustration".*

And how does the scout know what's promising? At first, the heads go on reading everything, and the scout practises guessing where they'll look. Then they have to make do with what it brings them, and the whole model trains on until it has got used to that.

## 7 · Who pays the scout?

*One long bar, as wide as the frame: "the heads, before". It shrinks to a sliver: 1/62.*

So how much does this save? If the text is a hundred and twenty-eight thousand words long, the heads now read about one word in sixty-two. Does that make looking back sixty-two times cheaper?

**[pause, three seconds]**

*Beside the sliver a gold bar grows, and grows, to a ninth. Tag: "our count, multiplications for the scores only".*

It would, if the scout worked for free. But it glances at every single word. If I count only the multiplications for the scores, the heads are down to one sixty-second of the old work, and the scout adds a ninth. So most of what's left is the scout.

*Two lines over the length of the text, redrawn from their Figure 3: one climbs to about 2.15 dollars, the other stays almost flat at 0.25. Corner: "DeepSeek's own estimate, writing, per million tokens".*

Even so, DeepSeek estimates that at the end of such a long text, writing a million words went from a little over two dollars to about twenty-five cents.

*Four pairs of white bars, without and with the scout: 100/100, 95.5/97, 79.7/86, 66.3/63. Corner: "GLM-5, 2026, Table 3".*

And does it still know what's in the book? Another Chinese lab, Zhipu, tried the scout on its own model. On four tests with long texts, it tied one, won two and lost one.

*Three white bars, "tests on long texts": reads everything 0.44, chooses only afterwards 0.42, grew up choosing 0.47. Corner: "Yuan et al., 2025, Table 2".*

It does seem to matter that the model gets used to it. In an earlier study, DeepSeek let a finished model read only its highest-scoring words, and it got slightly worse. Another had learned to choose from the start, and it beat the one that read everything.

*The big grid of that model: band, picked blocks, and at the left edge a solid gold stripe that never goes out.*

And that last model has a rule that may sound familiar. Whatever its scout picks, it always reads the first sixty-four words. The paper doesn't say why, but I think you can guess.

## 8 · What stays on the shelf

*The corridor, few lights and a great deal of dark.*

So what may a model leave unread? At any given moment, nearly everything, as long as something takes a quick look at all of it, and a head that finds nothing has somewhere to put its hundred percent.

*The shelf, full of notes. A few glow and the rest stay grey, but none of them leaves. Then it doubles in length.*

But unread doesn't mean thrown away. All the notes have to stay on the shelf, because the next word may need quite different ones, and the scout runs past every one of them. A book twice as long still takes twice the room, and twice the running.

*At the end of the dark corridor, small at first, a suitcase in warm light. The camera moves towards it until it fills the frame. A long line of words goes in, and it doesn't grow.*

In Part 1, we had a memory that never grew at all, one suitcase, the same size for a sentence as for a novel, and we gave it up because too much got lost on the way. What if we were too quick?

*End card: "Next: The Return of the Suitcase".*

---

## For the video description

- **Look back:** in 2.3, why can the second word see only itself and the first? And in 2.14, where did the "finder" rest while nothing had been said twice?
- **Pause and check:** a text of 64,000 tokens, 2,048 picked, and a glance that takes a ninth of the multiplications of a look. What's left of the work on the scores, and who does most of it? (1/31 + 1/9, about a seventh, and most of it is the scout's.)
- **Predict it:** the model keeps only the last 1,024 words, but instead of using old notes, it reads them from scratch each time. Does it break? (No. It scores 5.43, because now another word stands in first place. But it has to read a thousand words for every one it writes.)
- **Try it:** plot the attention to the first token across GPT-2's twelve blocks. In our sentence it rises from 22% in the first to 82% in the eighth.
- **The needle:** it shows perplexity, how much the right word surprises the model, written as the number of equally likely words it might as well have been choosing among (1.1). A model that's sure of the wrong word scores badly too. 5,158 with the window alone, 5.40 with four words from the start, 5.60 with four line breaks. These are averages over the whole book, for one model. The first book of the test set has 65,000 tokens.
- **It isn't only the window:** keeping all the notes fails on this book as well (5,641), because it's far longer than the texts Llama 2 was trained on.
- **Not every model falls so far:** with a window of 2,048, Falcon went from 12 to 18 and Pythia from 12 to 22, while MPT went from 15 to 460. Most needed only one word from the start, and the Llama models did best with four.
- **A window sees further than it seems:** on the second floor, the words you look at have already looked at the window before them, so from floor to floor, news can travel a long way (Beltagy et al.). Their Longformer was trained with its window from the start, so it doesn't collapse.
- **Fine print:** we say "word" where models use tokens. In GPT-2, we averaged words 2 to 13 of one sentence over all 144 heads: 62% goes to the first word, where even sharing would give 18%, and 103 heads give it more than half. The 47 and 5 percent are averages over the layers of models with 15 billion weights, and their dial (a "gate") was built mainly to make the model better. Its authors say that they have no rigorous theory of how the sink affects long texts. That idle heads park their attention on the first word is the explanation of Xiao et al., and Gu et al. support it: without the softmax's hundred percent, no sink appeared in models of up to a billion weights. Nobody has shown that every head on the first word is idle.
- **The scout's bill:** the heads of DeepSeek-V3.2 compare summaries of 512 + 64 numbers (10.5), with 128 heads. The scout has 64 small heads and compares 128 numbers. For the scores, that's 8,192 multiplications per word instead of 73,728, a ninth. It's our count from the published settings, and only one part of the work. Counted in bytes fetched, a glance is about a fifth of a look, since both kinds of note are kept at about one byte per number. Real savings depend on the whole system: Zhipu reports that attention takes 1.5 to 2 times less computation on long texts. The small notes make the shelf about a fifth fuller. One choice per floor holds for all the heads.
- **About the tests:** Zhipu's four are MQ-NIAH, MV-NIAH, SQuAD and HotpotQA with texts of 128,000 tokens, on base models of GLM-5. DeepSeek itself saw no "substantial performance degradation" against V3.1-Terminus. The dollars are read off Figure 3b; they assume two dollars per hour for each H800 chip, and for short texts nothing is saved. In the earlier study (NSA), the scout works differently: it looks at summaries of 32 words and picks blocks of 64. The finished model that read selectively was given 2,560 tokens, among them the first 128 and the last 512.
- **Read a page:** page 4 of Xiao et al., "Why do LLMs break when removing initial tokens' KV?"
- **Papers:** Beltagy et al. 2020, *Longformer*, [arXiv:2004.05150](https://arxiv.org/abs/2004.05150) · Xiao et al. 2023, *Efficient Streaming Language Models with Attention Sinks*, [arXiv:2309.17453](https://arxiv.org/abs/2309.17453) · Gu et al. 2024, *When Attention Sink Emerges in Language Models*, [arXiv:2410.10781](https://arxiv.org/abs/2410.10781) · Yuan et al. 2025, *Native Sparse Attention*, [arXiv:2502.11089](https://arxiv.org/abs/2502.11089) · Qiu et al. 2025, *Gated Attention*, [arXiv:2505.06708](https://arxiv.org/abs/2505.06708) · DeepSeek-AI 2025, *DeepSeek-V3.2*, [arXiv:2512.02556](https://arxiv.org/abs/2512.02556) · GLM-5 Team 2026, *GLM-5*, [arXiv:2602.15763](https://arxiv.org/abs/2602.15763)
