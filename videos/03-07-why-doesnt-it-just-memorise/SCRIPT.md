# 3.7 · Why Doesn't It Just Memorise?

- **Final script, after the audit, as recorded.** Narration is plain text. *Italics* describe the picture as animated. **[pause]** means real silence.
- The thermometer curves are really computed, by [`experiments/double_descent.py`](experiments/double_descent.py) and [`experiments/curves_on_screen.py`](experiments/curves_on_screen.py), from days of temperatures that we made up. They carry the tag "ours". No network was trained and no model was run. Everything else is sourced in [`FACTS.md`](FACTS.md).
- No line of any novel or other protected work is shown or spoken. A recited passage is always a row of bars, one bar for a word.

**Objects that return**

- **The curve and its sliders.** Twenty readings as white dots, a gold curve through them, and a row of sliders, one for each wave.
- **The hill.** The error against the number of sliders. It comes back in section 5 with something else along the bottom.
- **The library.** Everything the model has read, counted in novels, as spines. One can fly from a single spine to all 120 million. A gold patch is what the model has room for.
- **Colours:** gold for the thing the voice is on, white for bars and dots, red for errors only. Blue doesn't appear, because no river is shown.

---

## 1 · Twenty readings

*Pages fall into a wall of weights, frame-wide. A sign: "by heart?" Then the wall gives way to an empty day, midnight to midnight.*

Could a machine with billions of weights just learn its pages by heart? That's where the last video ended, and here's the smallest case I know.

*Twenty white dots drop in, one after another. A gold line settles among them. Tag from the first dot: "ours, a made-up day".*

These are twenty readings from a cheap thermometer, taken over a single day, and a curve that's trying to work out what the temperature really did.

*The waves show faintly under the curve, and the sliders appear, up to five. White strokes mark how far each dot is from the curve.*

It's built out of waves, and every wave has a slider that says how much of it goes in. With five sliders it does rather well, and it's only about half a degree off.

*Sliders are added. The curve gets nervous, and at twenty it whips out of the frame. Every dot gets a ring. The curve thrashes.*

So let's give it more of them. It gets closer and closer to the dots, and at twenty sliders it runs through every single one, but in between it has gone completely mad.

*"overfitting", and the hours between the dots light up in red.*

That's called overfitting, and it means that the curve has learned its twenty dots by heart and knows nothing about the hours in between.

*Everything goes except the sliders: "weights". They become a wall, "70,000,000,000". The title.*

But these sliders are what we've been calling weights, and language models have billions of them. So why don't they go mad too?

## 2 · Past the top

*The chart. Across: the number of sliders. Up: how far off the curve is. A point travels from 1 to 5 and up to 20, and the day in the corner goes along. Thirty other days run through the corner.*

Here's how far off the curve is as we add sliders, and I've done this for a thousand made-up days, so that we don't just see bad luck. At five sliders it's half a degree, and at twenty it's eight.

*A dashed line at five, "stop here", then it goes. 30 and 500 light up, with a question mark over empty chart.*

The old advice is to stop long before you get there, but nothing prevents you from adding more. What do you think happens at thirty sliders, or at five hundred?

**[pause, two seconds]**

*The point rolls down the far side, and the whipping curve calms down.*

It comes back down. With five hundred sliders, the curve still runs through every single dot, and yet it's less than a degree off.

*0.5 degrees and 0.9 degrees. A red dashed line shows the disaster that was promised.*

Five sliders still do a little better here, but the disaster that we were promised never comes.

*Close on two dots, 6:21 and 6:27, one 1.5 degrees above the other.*

To see why, look at these two readings, which were taken six minutes apart and still disagree, because the thermometer is cheap.

*Back out. The curve runs through both and swings for hours. Then "if these two agreed": the swings halve, really computed, and come back.*

With twenty sliders and twenty dots there's only one setting that hits them all, however ugly it is. And to get through both of these, the curve has to climb so steeply that it goes on swinging for hours.

*At 500 the curve is calm. A valley seen from above, "a sketch with only two sliders": every point on a line hits every dot. A ball rolls from zero to the nearest one.*

With five hundred, there are endless settings that hit every dot. If you start with all of them at zero and roll downhill, as we did in Part One, you stop at the nearest one, where the sliders have hardly moved.

*Two waves with the same push on their sliders: the slow one is tall, the quick one is small.*

And I've set this up so that a quick wave needs a big push on its slider, which means that small sliders make a calm curve.

*The whole hill: "double descent", Belkin et al. 2018. Towers on the same hill, Nakkiran et al. 2019, marked as a sketch.*

Mikhail Belkin and his colleagues named this double descent in 2018, and a year later, others found the same hill in much deeper networks.

*Thirty days at once: at 20 sliders a tangle, at 500 a narrow band. Then the old picture, red and dashed, "more sliders, always worse", fades behind the real hill.*

The old theory behind the advice isn't wrong. It says that you can't trust a curve that comes out quite different with every new set of readings. What's wrong is only the picture that went with it, where more sliders always make that worse.

## 3 · How big is seventy billion?

*The wall of weights flies over the hill to its calm end.*

So that seems to settle it. Language models are enormous, so they must be far out on the calm side, and we can all go home.

*It stops. The numbers along the bottom change to "sliders for each reading", and the top sits at 1.*

But enormous compared to what? The hill isn't at a particular size. It's where the sliders are as many as the readings, so we have to count both.

*One square is a billion: 70 gold ones, and 15,000 white ones that fill the frame. Llama 3.1, 2024.*

Take Llama three point one, in the version with seventy billion weights. It was trained on around fifteen trillion tokens, which is more than two hundred for each weight.

*The wall flies back over the hill and off its edge. The chart shrinks to make room: 1/214, far to the left of where it begins.*

On our chart, that's as if we'd had a single slider for more than two hundred readings. So it isn't out beyond the hill at all, it's so far over on the other side that it's off the chart.

*One slider: a flat line, and red strokes to the dots it misses.*

Over there, learning everything by heart isn't the danger. The danger is being too small to follow the curve at all.

## 4 · Filling it to the brim

*A token and a thermometer reading, with a "not equal" sign. Three empty glass models.*

A token isn't quite the same thing as a reading, though, so let's count properly. How much could a model learn by heart, if it did nothing else?

*Lines of random symbols break up and fall into them. Morris et al. 2025.*

John Morris and his colleagues found a neat way to measure it. They trained small models on pure noise, because there's nothing to understand in noise, and all you can do is remember it.

*They fill, and what comes after slides off the side. "3.6 bits per weight".*

They gave them more and more of it until the models were full, and that came at roughly the same point every time, at about three point six bits for each weight.

*A gold square, 20 million weights, shrinks to a speck beside 70 billion, true to scale. Dashed lines: "a rough idea".*

None of those models had more than about twenty million weights, and ours is thousands of times bigger. So if I use their number now, that's a long stretch, and it's only good for a rough idea.

*Letters, a bit for each. They become one glowing spine. The view pulls back until half a million fill the frame.*

In our first video, we saw that English holds about one bit of surprise per letter. That makes a novel about half a million bits, so our model would have room for some five hundred thousand novels.

*It keeps pulling back. The gold ones shrink to a patch in 120 million.*

That's a big library, but fifteen trillion tokens come to about a hundred and twenty million novels.

**[pause, one second]**

*A frame around the patch: 1 in 240.*

So by that reckoning, there's room for less than one page in two hundred.

*A larger patch, "every stored bit: about 1 in 54". Still almost nothing.*

And if you don't trust my stretch, take every single bit that the weights are stored in. That would still be enough for only about one page in fifty. So it can't have learned them all by heart.

## 5 · What would you write down?

*An open notebook. Pages stream past above it, and each costs four gold bricks.*

Now put yourself in its place. You have one thin notebook and a hundred million books to get through, and for every word that surprises you, you have to pay. What would you write down?

**[pause, two seconds]**

*A page is copied in as bars. "comes by once, saves nothing".*

You could copy out a page. But most pages come by only about once, so that note would never save you anything.

*"after 'the': expect a thing". From now on, two words on each page that passes light up, and it costs only two bricks.*

You could write down a rule instead, such as what kind of word tends to follow another. That one takes up a line, and it saves you a little on nearly every page you'll ever read.

*Two sliders, each with a stream of pushes, white arrows.*

Of course, nobody in there is choosing. Each page just gives the weights a little push, as in every video so far.

*One gets the same small push again and again and climbs. The other gets one big push, and the rest wash it out.*

But a push that helps with a million pages comes again and again, while the push from one odd page is soon washed over by others.

*Two lines, for pages it has read and for new ones, by how much there was to read. Morris et al. 2025, Figure 4, read off the figure.*

Morris saw something like it when he gave his small models real text. While the text still fitted, they learned it by heart, and did worse and worse on new pages.

*A dashed line, "no longer fits". The gold line turns and falls.*

Only when there was too much to hold did they improve. One idea in the paper is that they now had to find what the pages have in common.

*A light runs over the gold hill, and a ring marks its top.*

And there's our hill again, with its top about where the model is just big enough to hold everything.

*Two hills side by side. One dot runs far past the first top, "far more sliders than dots", another past the second, "far more to read than fits". Tag: two different scales along the bottom.*

A curve can get past it by having far more sliders than dots. A language model does it the other way round, with far more to read than it can hold.

## 6 · What it knows by heart

*A passage in the notebook, and the same page again and again beside it. Bricks fall away with every copy.*

But there's a third thing you might put in your notebook, which is a passage that comes by a thousand times. That one would pay off every time, so you'd expect a model to know such passages by heart, and people have checked.

*The real passage on the right. The model gets the first lines and writes the rest in gold.*

Nicholas Carlini and his colleagues took passages out of the text that a six-billion-weight model had been trained on. They showed it the beginning and waited to see if it carried on word for word.

*The chart to remember, every point of the figure: 6, 18, about 60, about 80. A grey line for a model that never read them. Carlini et al. 2022, Figure 1b, read off the figure.*

If a passage had been in there three times, that worked for about six in a hundred. For ten copies it was eighteen, for a hundred it was about sixty, and for a thousand, about eighty.

*The library with its patch. Then Llama, and four bars, the first few words, go in at its foot. Cooper et al. 2025.*

And then there's our Llama, with room for perhaps one page in two hundred. In 2025, Feder Cooper and his colleagues gave it the first few words of the first Harry Potter novel, and let it write.

*304 pages of bars fill the frame. A few single bars are red. "99% of the words match".*

It wrote the whole book. Apart from a nudge at the start of each chapter, it went on by itself for three hundred pages, and about ninety-nine percent of the words were right.

**[pause, two seconds]**

*A shelf of 200 books with gold where a passage can be recited. The fifteen fullest get a frame. Read off Figure 4; order and places are invented.*

With a gentler test, passage by passage, they looked for traces of two hundred books, and most of them had hardly left any. The ones it knew well were mostly very popular, and those have probably been copied all over the web.

*One popular novel, three models: 49, 6 and 4 percent. "why?"*

But that's unlikely to be the whole story, because other models of about the same size recite much less, and the authors say openly that they don't know exactly why.

*Into the library, through the gold patch, down to one glowing spine.*

Still, it's no contradiction. In a library with room for perhaps half a million novels, one more costs next to nothing.

## 7 · Neither one

*Two signs drop in over the library and swing: "a database of everything it read" and "only patterns, no copies". Each is crossed out and falls.*

So when somebody tells you that a language model is just a database of its training text, that can't be right, because the text wouldn't fit. And when somebody tells you that there's no copy of anything in there, that isn't right either.

*Many pages fall into the wall and light the same places. One page falls again and again until its own bars stand in the wall. Tag: illustration.*

So here's how I'd put it. It keeps what pays off, and mostly that's what many pages share. But if a page comes by often enough, then the page itself starts to pay.

*THE BUTLER DID IT, from 1.1. A bar, all "reciting". For a large model it shrinks to a sliver beside "something else", with a question mark.*

In our very first video, a little machine that counted letters looked brilliant on pages it had read, because it was reciting. Most of what a large model does has to be something else, and what we should call that is still an open question.

*The city in the fog. The third district clears, and the view pulls back to the whole map.*

And that clears the third district on our map. We've seen what a model reads, how it learns from it, what that lets it do, and what stays behind.

*A small tower grows out of the frame. "a fortune". Its lights go out, and a question mark stands in front. End card: "Next: The Straight Line".*

A bigger one would have room for more, for rules as well as for pages. But it would also cost a fortune. Could you know, before you've spent any of it, how good it's going to be?

---

## For the video description

- **Look back:** in 1.1, what does a passage cost, letter by letter, if you know English but not the passage? And in 3.1, what happened to the recited text when the copies were taken out?
- **Pause and check:** a model has seven billion weights and has read two trillion tokens. How many tokens is that for each weight, and on which side of the hill does it stand? (About 290, so it's far out on the side with more text than it can hold.)
- **Predict it:** we double the readings to forty. Where does the hill's top move? (To forty sliders. A model with twenty-five sliders was past the top before, and now it's on the way up.)
- **Try it:** fit waves to twenty noisy points with NumPy's `lstsq`, which picks the smallest sliders by itself. Go from one wave to five hundred, repeat for many days, and plot the middle error. Then take out the line that makes faster waves quieter, and see what happens to the second descent.
- **Fine print:** the thermometer's day is made up, with an error of about one degree in each reading. The chart shows the median of a thousand days; at the top a quarter of them are more than twenty degrees off. In our example, five hundred sliders are still a little worse than the best small number, five, and the second descent needs the faster waves to be quieter. We tried a handful of configurations before settling on this one: how irregular the readings are and how much the faster waves are held back both matter. It isn't a law: it depends on the data and on how the settings are chosen. "The nearest setting" holds for straight sums of waves like these; for deep networks it's only an analogy. Weights and tokens aren't quite sliders and readings, which is why Morris et al. count bits. Their 3.6 bits come from models of up to about twenty million weights, trained on random strings; the number for Llama 3.1 70B is our own extrapolation. One bit per letter is Shannon's rough estimate from 1951, which ran from 0.6 to 1.3, and we count four letters to a token. As a check, we counted every bit that seventy billion weights take up when each is stored in sixteen: that would still hold only about one novel in 54. The rest could be off by a factor of a few, but not by two hundred and forty. "Room" means that nothing else would be stored. Pages seen once are sometimes remembered too, above all if they're odd: Carlini et al. 2020 found such cases in GPT-2. The values from Carlini et al. and from Morris et al.'s Figure 4 were read off the figures. The dip near 40 to 50 copies is in the original. The passages in the chart are fifty tokens long, and they came with the 50 to 450 tokens before them. A model of similar design that had never read that collection could continue some of them too, about 12 or 13 percent of those with around a thousand copies. The novel came from Llama 3.1 70B without chat training, with a search for the likeliest text rather than dice, and the start of each chapter was put in by the program. The authors count 0.992 for matching words; most differences were in layout and spelling. The shelf of two hundred books uses a gentler test: fifty tokens of the book as a start, and a passage counts if the model would continue it with the next fifty with a chance above one in a thousand. The authors think that copies on the web play a part, but also that they are unlikely to explain everything. "It keeps what pays off" is our way of putting it, not a finding from a paper. What this means for copyright is for courts to say. Products often have filters that block long quotations.
- **Read a page:** page 9 of *How much do language models memorize?*, "Dataset-to-capacity ratio predicts double descent".
- **Watch:** Welch Labs' film on double descent goes much deeper into the first half of this story.
- **Papers:** Belkin et al. 2018, *Reconciling Modern Machine Learning Practice and the Bias-Variance Trade-Off*, [arXiv:1812.11118](https://arxiv.org/abs/1812.11118) · Nakkiran et al. 2019, *Deep Double Descent*, [arXiv:1912.02292](https://arxiv.org/abs/1912.02292) · Schaeffer et al. 2023, *Double Descent Demystified*, [arXiv:2303.14151](https://arxiv.org/abs/2303.14151) · Morris et al. 2025, *How Much Do Language Models Memorize?*, [arXiv:2505.24832](https://arxiv.org/abs/2505.24832) · Carlini et al. 2020, *Extracting Training Data from Large Language Models*, [arXiv:2012.07805](https://arxiv.org/abs/2012.07805) · Carlini et al. 2022, *Quantifying Memorization Across Neural Language Models*, [arXiv:2202.07646](https://arxiv.org/abs/2202.07646) · Cooper et al. 2025, *Extracting Memorized Pieces of (Copyrighted) Books from Open-Weight Language Models*, [arXiv:2505.12546](https://arxiv.org/abs/2505.12546) · Llama Team 2024, *The Llama 3 Herd of Models*, [arXiv:2407.21783](https://arxiv.org/abs/2407.21783)
