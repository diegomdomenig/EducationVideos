# 3.7 · Why Doesn't It Just Memorise?

- **Draft 1, before the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- The thermometer curves are really computed, by [`experiments/double_descent.py`](experiments/double_descent.py), from a day of temperatures that we made up. They carry the tag "ours, made-up day". No network was trained and no model was run. Everything else is sourced in [`FACTS.md`](FACTS.md).
- No line of any novel or other protected work is shown or spoken. A recited passage is always a row of bars, one bar for a word.

**Objects that return**

- **The curve and its sliders.** Twenty readings as white dots, a gold curve through them, and below it a row of sliders, one for each wave. The curve thrashes when the sliders do.
- **The bump.** The error against the number of sliders, one hill. It comes back in section 4 with something else along the bottom, and the model lands on its far side.
- **The library.** A wall of book spines from edge to edge, painted as one image: everything the model has read, counted in novels. A small lit patch in it is all it has room for.
- **Colours:** gold for the thing the voice is on, white for bars and dots, red for error only. Blue doesn't appear, because no river is shown.

---

## 1 · Twenty readings

*Within half a second: twenty white dots over a day, midnight to midnight. A gold curve drops in from above and settles among them. Five sliders below it, still trembling.*

Here are twenty readings from a cheap thermometer, taken over a single day, and a curve that's trying to work out what the temperature really did.

*Each slider moves by itself, and its wave shows faintly behind the curve: one slow swell, then a quicker one.*

It's built out of waves, and every wave has a slider that says how much of it goes in. With five sliders it does rather well, and it's only about half a degree off.

*Sliders are added one by one. The curve gets nervous, bends towards single dots, and at twenty it whips out of the frame between them.*

So let's give it more of them. It gets closer and closer to the dots, and at twenty sliders it runs through every single one, but in between it has gone completely mad.

*The curve freezes in its wildest shape. Then the row of sliders runs out of both sides of the frame and the view pulls back: 70 billion of them, a wall of weights. The title.*

That's called overfitting, and it means that the curve has learned its twenty dots by heart and knows nothing about the hours in between. But these sliders are what we've been calling weights, and language models have billions of them. So why don't they go mad too?

## 2 · Past the top

*The chart, large. Across: the number of sliders. Up: how far off the curve is, in degrees. A point travels from 5 up the hill to 20, and the small curve beside it goes along. Tag: "ours, made-up day; the middle of 1,000 days".*

Here's how far off the curve is as we add sliders, and I've done this for a thousand made-up days, so that we don't just see bad luck. At five sliders it's half a degree, and at twenty it's eight.

*The point stands on the top. To its right the chart is empty, with a question mark.*

The old advice is to stop long before you get there, but nothing prevents you from adding more. What do you think happens at thirty sliders, or at five hundred?

**[pause, two seconds]**

*The point rolls down the far side. The whipping curve calms down, and at 500 it lies quietly through all twenty dots.*

It comes back down. With five hundred sliders, the curve still runs through every single dot, and yet it's less than a degree off.

*Back on the top. Close on two dots, side by side, one a degree and a half above the other. The curve has to rise steeply to hit both, and it goes on swinging for hours. A hand moves the two dots to the same height, and the swings shrink by half; it lets go, and they're back.*

To see why, look at these two readings, which were taken six minutes apart and still disagree, because the thermometer is cheap. With twenty sliders and twenty dots there's only one setting that hits them all, however ugly it is. And to get through both of these, the curve has to climb so steeply that it goes on swinging for hours.

*The sliders at 20, slammed against their ends. At 500, a long row of them, each hardly raised. A ball rolls downhill from the point "all sliders at zero" and stops at the nearest spot of a long valley.*

With five hundred, there are endless settings that hit every dot. If you start with all of them at zero and roll downhill, as we did in Part One, you stop at the nearest one, where the sliders have hardly moved. And small sliders make a calm curve.

*The chart fills in: down, up, and down again. Label: "double descent". Citation: Belkin et al. 2018. Then small towers for picture models and translators walk over the same hill. Citation: Nakkiran et al. 2019.*

Mikhail Belkin and his colleagues named this double descent in 2018, and a year later, others found the same hill in neural networks.

*Two hazes side by side: thirty days' curves at 20 sliders, wide as the frame, and at 500, a narrow band.*

The old theory behind the advice isn't wrong. It says that you can't trust a curve that comes out quite different with every new set of readings. What's wrong is only the picture that went with it, where more sliders always make that worse.

## 3 · How big is seventy billion?

*The wall of weights slides in from the right and heads for the calm end of the chart. It's about to settle there.*

So that seems to settle it. Language models are enormous, so they must be far out on the calm side, and we can all go home.

*It stops in mid-air. Under the chart, the label along the bottom changes: "sliders for each reading". The top sits at 1.*

But enormous compared to what? The hill isn't at a particular size. It's where the sliders are as many as the readings, so we have to count both.

*Two heaps on the same scale. Left, a small heap: 70 billion weights. Right, tokens pour down until they fill the frame: 15 trillion. Citation: Llama 3.1, 2024.*

Take Llama 3.1, in the version with seventy billion weights. It was trained on around fifteen trillion tokens, which is more than two hundred for each weight.

*The wall flies back over the hill, past 20, past 5, and lands at the far left, a sliver from the edge.*

On our chart, that's as if we'd had a single slider for more than two hundred readings. So it isn't out beyond the hill at all, it's all the way over on the other side, and next to what it has read, it's tiny.

## 4 · Filling it to the brim

*A small glass tower. Strings of random symbols fall in, each one a gold strip. Citation: Morris et al. 2025.*

So how much could a model learn by heart, if it did nothing else? John Morris and his colleagues found a neat way to measure it. They trained small models on pure noise, because there's nothing to understand in noise, and all you can do is remember it.

*Gold rises in the tower and stops at the brim. More strips fall and slide off the side. "3.6 bits for each weight".*

They gave them more and more of it until the models were full, and that came at roughly the same point every time, at about three point six bits for each weight.

*The little tower beside the outline of Llama, which runs out of the top of the frame. A dashed line leads from one to the other. "20 million → 70 billion, extrapolated".*

None of those models had more than about twenty million weights, and ours is thousands of times bigger. So if I use their number now, that's a long stretch, and it's only good for a rough idea.

*One spine: "a novel, about half a million letters". A coin for each letter, as in 1.1, and gold runs into the spine: "half a million bits".*

In our first video, we saw that English holds about one bit of surprise per letter. That makes a novel about half a million bits, so our model would have room for some five hundred thousand novels.

*A patch of spines lights up, as large as a hand. It looks like a lot. Then the view pulls back and back, and the wall of spines grows past every edge. "about 120 million".*

That's a big library, but fifteen trillion tokens come to about a hundred and twenty million novels.

**[pause, one second]**

*The whole wall in the frame, and in it the lit patch, one spine in 240.*

So it can't have learned the pages by heart, because there's room for less than one in two hundred.

## 5 · What would you write down?

*The patch comes forward and becomes an empty notebook. Pages stream past it.*

Now put yourself in its place. You have one thin notebook and a hundred million books to get through, and for every word that surprises you, you have to pay. What would you write down?

**[pause, two seconds]**

*Three candidates in a row. "A page you'll meet once": a page of grey bars goes by, and its note in the book never lights up again.*

You could copy out a page. But most pages come by only about once, so that note would never save you anything.

*"A rule": the note "after 'the', expect a thing", and pages stream past, and on nearly every one a gold brick gets smaller.*

You could write down a rule instead, such as what kind of word tends to follow another. That one takes up a line, and it saves you a little on nearly every page you'll ever read.

*The notebook dissolves into the wall of weights. White blame arrows from many pages: those that agree pile up in one place, the single ones cancel.*

Of course, nobody in there is choosing. Each page just gives the weights a little push, as in every video so far. But a push that helps with a million pages comes again and again, while the push from one odd page is soon washed over by others.

*The bump comes back, for real text this time. Across: how much the model was given to read. Two lines: its surprise on pages it has read, flat on the floor, and on new pages, climbing. Where the first line lifts off, the second one tops out and falls. Citation: redrawn after Morris et al. 2025, Figure 4, 19 million weights.*

Morris saw something like it when he gave his small models real text. As long as it fitted in, they learned it by heart, and got worse and worse on pages they hadn't seen. Only when it no longer fitted did they get better at those, perhaps because they now had to find what the pages have in common.

*The two hills side by side. Left, the thermometer, with a calm curve beyond its right slope. Right, the texts, and Llama far down the other slope.*

And there's our hill again, with its top about where the model is just big enough to hold everything. A curve can get past it by having far more sliders than dots. A language model does it the other way round, with far more to read than it can hold.

## 6 · What it knows by heart

*The three candidates again. The third lights up: a page of bars, and behind it a tunnel of copies, as in 3.1.*

But there's a third thing you might put in your notebook, which is a passage that comes by a thousand times.

*Every time a copy passes, the note glows and a stack of bricks falls away.*

That one would pay off every time, so you'd expect a model to know such passages by heart, and people have checked.

*The chart to remember. Across: copies in the training text, 3, 10, 100, 1,000. Up: a hundred passages, as white bars. The first points: 6 and 18. Citation: Carlini et al. 2022, 6 billion weights.*

Nicholas Carlini and his colleagues took passages out of the text that a six-billion-weight model had been trained on. They showed it the beginning and waited to see if it carried on word for word. If a passage had been in there three times, that worked for about six in a hundred.

*The line climbs past 100 copies, near 60, to 1,000: 80. On the right, rows of bars fill in, and match.*

For ten copies it was eighteen, for a hundred it was about sixty, and for a thousand, about eighty.

*Llama returns, with the lit patch. Six short bars, the start of a book, go in at its foot. Citation: Cooper et al. 2025.*

And then there's our Llama, with room for less than one page in two hundred. In 2025, Feder Cooper and his colleagues gave it the first few words of the first Harry Potter novel, and let it write.

*Bars pour out, line after line, page after page, 304 pages fanning across the whole frame. Beside them the real pages, as bars too. They slide over each other and match. The few that differ are red: hardly any.*

It wrote the whole book. Apart from a nudge at the start of each chapter, it went on by itself for three hundred pages, and about ninety-nine percent of the words were right.

**[pause, two seconds]**

*A shelf of 200 books, each a strip of light. Most are dark, a few half lit, a handful bright from end to end.*

They tried two hundred books in all, and most of them had hardly left a trace. The ones it knew well were mostly very popular, and those are quoted and copied all over the web.

*The library wall. One single spine lights up. The view goes in and in until it can be seen.*

And that's no contradiction, because in a library with room for half a million novels, one more costs next to nothing.

## 7 · Neither one

*Two signs hang over the wall: "a copy of everything it read" and "only patterns, no copies". Both swing.*

So when somebody tells you that a language model is just a database of its training text, that can't be right, because the text wouldn't fit. And when somebody tells you that there's no copy of anything in there, that isn't right either.

*Both signs fall. The curve of section 1 comes back, first wild, then calm, and lies down over the wall of weights as a horizon.*

It keeps what pays, and mostly that's what many pages share. But if a page comes by often enough, then the page itself starts to pay.

*The camera rises. The horizon was the edge of a ring. The city of 1.5, in fog, two districts lit. The third clears.*

And that clears the third district on our map. We've seen what a model reads, how it learns from it, and what stays behind.

*One lit window, then the tower behind it grows, ten times as high, until it leaves the frame.*

But if the trouble is that it's small, then you'd want a bigger one, and that costs a fortune. Could you tell how good it would be before you've paid for it?

*Six points fall on a chart, one after another, and they lie on a line. End card: "Next: The Straight Line".*

---

## For the video description

- **Look back:** in 1.1, what does a passage cost, letter by letter, if you know English but not the passage? And in 3.1, what happened to the recited text when the copies were taken out?
- **Pause and check:** a model has seven billion weights and has read two trillion tokens. How many tokens is that for each weight, and on which side of the hill does it stand? (About 290, so it's far out on the side with more text than it can hold.)
- **Predict it:** we double the readings to forty. Where does the hill's top move? (To forty sliders. A model with twenty-five sliders was past the top before, and now it's on the way up.)
- **Try it:** fit waves to twenty noisy points with NumPy's `lstsq`, which picks the smallest sliders by itself. Go from one wave to five hundred, repeat for many days, and plot the middle error. Then take out the line that makes faster waves quieter, and see what happens to the second descent.
- **Fine print:** the thermometer's day is made up, with an error of about one degree in each reading. The chart shows the median of a thousand days; at the top a quarter of them are more than twenty degrees off. In our example, five hundred sliders are still a little worse than the best small number, five, and the second descent needs the faster waves to be quieter. It isn't a law: it depends on the data and on how the settings are chosen. "The nearest setting" holds for straight sums of waves like these; for deep networks it's only an analogy. Weights and tokens aren't quite sliders and readings, which is why Morris et al. count bits. Their 3.6 bits come from models of up to about twenty million weights, trained on random strings; the number for Llama 3.1 70B is our own extrapolation. One bit per letter is Shannon's rough estimate from 1951, which ran from 0.6 to 1.3, and we count four letters to a token. All of that could be off by a factor of a few, but not by two hundred and forty. "Room" means that nothing else would be stored. Pages seen once are sometimes remembered too, above all if they're odd: Carlini et al. found such cases in GPT-2. The passages in the chart are fifty tokens long, and they came with the 50 to 450 tokens before them. A model of similar design that had never read that collection could continue some of them too, about one in eight of those with a thousand copies. The novel came from Llama 3.1 70B without chat training, with a search for the likeliest text rather than dice, and the start of each chapter was put in by the program. The authors count 0.992 for matching words; most differences were in layout and spelling. They suspect copies on the web as the reason for popular books, but nobody outside Meta can count them. What this means for copyright is for courts to say. Products often have filters that block long quotations.
- **Read a page:** page 9 of *How much do language models memorize?*, "Dataset-to-capacity ratio predicts double descent".
- **Watch:** Welch Labs' film on double descent goes much deeper into the first half of this story.
- **Papers:** Belkin et al. 2018, *Reconciling Modern Machine Learning Practice and the Bias-Variance Trade-Off*, [arXiv:1812.11118](https://arxiv.org/abs/1812.11118) · Nakkiran et al. 2019, *Deep Double Descent*, [arXiv:1912.02292](https://arxiv.org/abs/1912.02292) · Schaeffer et al. 2023, *Double Descent Demystified*, [arXiv:2303.14151](https://arxiv.org/abs/2303.14151) · Morris et al. 2025, *How Much Do Language Models Memorize?*, [arXiv:2505.24832](https://arxiv.org/abs/2505.24832) · Carlini et al. 2022, *Quantifying Memorization Across Neural Language Models*, [arXiv:2202.07646](https://arxiv.org/abs/2202.07646) · Cooper et al. 2025, *Extracting Memorized Pieces of (Copyrighted) Books from Open-Weight Language Models*, [arXiv:2505.12546](https://arxiv.org/abs/2505.12546) · Llama Team 2024, *The Llama 3 Herd of Models*, [arXiv:2407.21783](https://arxiv.org/abs/2407.21783)
