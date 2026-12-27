# 4.7 · Running Out of Internet

- **Draft 2, after the audit, as recorded.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- We trained nothing. The shelf of books is our own toy, [`experiments/shelf.py`](experiments/shelf.py), and carries the tag "our toy" on screen. The books you see come and go as in one real run of it, stored in [`data/shelf.json`](data/shelf.json). All other numbers belong to papers, named on screen, with sources in [`FACTS.md`](FACTS.md).
- Gold is what's rare, and surprise. Red is only for what's lost or wrong. White bars are percentages. No blue, except for one rabbit's tail.

---

## 1 · Jackrabbits

*A lit page fills the frame, with a line drawing of a parish church and the passage about "a master mason and a small team of itinerant masons". A cursor runs on below, and new lines appear. Citation: Shumailov et al. 2024, Example 1.*

This passage is about medieval churches, and the masons who built them. A small language model was asked to carry on from here, and it wrote a few more lines about old churches. They're not all true, but it did get the subject.

*The page becomes what the next model reads. A chain of pages and models runs on, with a counter up to 9.*

Then the researchers trained the next model on what this one had written, and the one after that on what the second had written, and they went on like that for nine rounds. This is how the last one carries on from the same passage.

*The church again, and the last model's line is typed out. One after another, jackrabbits hop in front of the church, with black, white, blue and red tails.*

It begins with the word architecture, which still fits. But then it's all about a place that's home to some of the world's largest populations of black-tailed jackrabbits, white-tailed jackrabbits, blue-tailed jackrabbits, red-tailed jackrabbits, and so on.

*The front page of the paper, "model collapse" under a highlighter. Beside it the second team's chain, calm, without rabbits. Then the title.*

That was in the journal Nature in 2024, and they called it model collapse. But in the same year, another team let its models learn from each other's writing too, and theirs didn't collapse. The two did one step differently, so see if you can spot it before I get there.

## 2 · The tank

*A model pours its writing into the dark.*

But why would anybody want to feed a model with the writing of another one?

*Light on the tank, glass, as wide as the frame, filled with tiny pages that move like water. 510 trillion tokens; about four fifths drain away, and 100 trillion stay. Citation: "Epoch AI, June 2024: an estimate".*

It's because of this tank. In June 2024, researchers at Epoch AI estimated that the pages a search engine can find hold about five hundred trillion tokens. Most of that isn't worth learning from, as we saw when we looked at ten pages of it, so what's left in here is about a hundred trillion.

*Towers rise in the glass, to scale: GPT-3, 0.3. Llama 3, 15. DeepSeek-V4-Pro, 33. Small print: said by the makers.*

And these towers are what single models have read. For GPT-3, in 2020, it was three hundred billion, which you can hardly see. Four years later, Llama 3 read fifteen trillion, and in 2026, a model from DeepSeek got to thirty-three. If all of that had come out of our tank, it would be a third of it.

*The level swings, down to 22 and up to 490, while the camera has to pull back. The last tower sticks out of the water, then drowns in it.*

I've drawn that level as if somebody knew it, but their range goes from about twenty trillion to almost five hundred. So there could be enough for years, or the last tower could already be taller than the water is deep.

*The hundred trillion are counted three times over, up to a second mark at about 300.*

And if you've heard three hundred trillion, that's the same text counted about three times, because a model can read a page again, and up to four readings are almost as good as new text.

*A thin trickle, "written by people". Beside it, out of a model, a roaring column of pages.*

People only write so fast, but a model can write day and night, so it's a natural idea to let it fill up the tank. What could go wrong with that?

## 3 · A shelf of books

*The shelf from edge to edge, a thousand spines, tag "our toy". Common titles are pale and grey, and the 87 titles with only one copy glow gold.*

Let's take something much simpler than text, a shelf with a thousand books and two hundred different titles. Of this one there are a hundred and seventy-five copies, but eighty-seven titles are here only once, and those are the ones in gold.

*A light runs along the shelf and keeps a tally. Then an empty shelf fills, book by book, slowly at first, then in a rush.*

Our model only counts. It goes along the shelf, notes how often it sees each title, and then writes a shelf of its own, by drawing a thousand books with exactly those chances. It never miscounts or makes up a title. Will the new shelf be a good copy?

*One gold book, large. A thousand draws run past beneath it.*

Look at one of the gold ones. Its chance is one in a thousand on every draw, and there are a thousand draws, so on average it turns up once. But how often do you think it doesn't turn up at all?

**[pause, two seconds]**

*A hundred copies of that gold book in a square. 37 go dark at once. Then back to the shelf, where 30 gold lights go out.*

It happens in more than a third of all cases. In the run that you're watching, thirty of those eighty-seven are gone after a single round.

*The first shelf is gone. In the tally of the next model, a missing title says 0.*

And now this new shelf is all that the next model gets to see. For a title that's missing, it counts zero, and what has a chance of zero is never going to be drawn again.

*The shot to remember. Round after round, in rhythm: gold lights go out in showers, pale blocks widen, and the counter runs 164, 141, 124, 110, 101, 88, 78, 74, 73.*

So every round can lose a title, but no round can bring one back. After nine rounds, seventy-three of our two hundred are left, although every single model has copied its shelf as faithfully as it could.

*A gold spine with a church on it goes out. In its place, a pale row of spines with rabbits gets wider.*

The same thing happens to text, where what's rare goes missing first, and that includes a lot of what you'd want a model to know. On top of that, language models make mistakes of their own, which the next one takes for the truth, and that may be where a blue tail comes from.

## 4 · The other team

*Three children's pages, a crab, a garden and a girl with a doll, and a chain of small models that hand them on. Citation: Gerstgrasser et al. 2024. Small print: the first stories were written by GPT-3.5 and GPT-4.*

Now to the other team, around Matthias Gerstgrasser. They trained small models from scratch on simple children's stories, and to begin with, they did what we've just done. Every model wrote a new collection, as large as the last, and the next one read only that.

*Bricks of surprise: model 1 with 2.6 bits, model 4 with 3.4, model 10 with 4.2. Beside them a line by model 10: "She said goodbye to her mom and said goodbye."*

Then they checked how surprised each model was by stories from the original collection that none of them had read. For the first one it was about two and a half bits per token, and for the tenth it was more than four. So their models collapse too, if you do it that way.

*One round in slow motion: old shelf left, model in the middle, new shelf right, next model. "Change one thing" stays in the picture.* **[pause]** *In the silence, the old shelf slides out of the frame.*

Let's go through one round again, slowly. The model reads the shelf, it writes a new one, and the next model comes along. If you could change one thing here, what would it be?

## 5 · One step

*The old shelf falls into the bin of 3.1, which is full of shelves, with gold glowing among them. Then the film runs backwards, the shelf comes up again, and the new one slides in next to it.*

Keep your eye on the old shelf. It goes into the bin, every time, and with it goes the last copy of whatever wasn't drawn. That's the step. The other team also tried it with the old shelf left standing, and put the new one next to it.

*The hall: every shelf stays, one in front of the other, and the first glows at the far end. Then the two newest shelves side by side, 73 titles and 149. The missing ones light up on the first shelf, and lines run from there to the front.*

If we do the same, then after nine rounds, nine out of ten books in this hall have been written by a model. The newest shelf has a hundred and forty-nine titles on it, where we had seventy-three before, so about fifty are still missing. But they're all on the first shelf, so next time they may be drawn again.

*Bricks: model 1 with 2.6 bits, model 4 with the old ones thrown away 3.4, model 4 with the old ones kept 2.5. "Followed for five models."*

With the children's stories, the surprise had gone up by almost a bit by the fourth model when the old ones were thrown away. When they were kept, it hadn't gone up at all, and it stayed that way for as long as they tried.

*Two piles of the same height, one with the first shelf glowing at its foot, one all new. Bricks: 2.5 and 3.1.*

You might say that this isn't fair, because the pile keeps growing, so those models also get to read more. So they gave a model just as much text, but all freshly written, with no originals, and it still got worse, only more slowly.

*Two doors, "added" and "in their place". Behind the second, the first shelf falls and the rabbits hop in.*

People say that text from models is poison for models. But it depends on whether you add it to the originals, or put it in their place.

*The sentence from the Nature paper under a highlighter: "... leads to only minor degradation of performance". Below it, a shelf on which only a tenth glows.*

And the clue had been in the Nature paper all along. They'd also tried keeping just a tenth of the originals in every round, and then the models got only a little worse.

## 6 · A thinner mix

*The pile grows shelf by shelf, with the first in gold at its foot. Beside it the thousand books that a model reads out of it, and the gold ones among them get fewer: 1,000, 500, 333 ... 100. Then three curves, as a sketch after Kazdan et al. 2024.*

Nobody is going to delete the web, so adding is closer to what really happens. But no model can read a pile that grows for ever. If each one reads a fixed amount out of it, the originals get thinner with every round, and in tests like that the models did get worse, though slowly, and often only up to a point.

*A page under a lamp, "written by: ?"*

How bad it can get is still being argued about, but you can see why it's worth knowing which pages were written by people.

## 7 · Ten times, or ten ways

*The hall. Threads run from the front shelf back to the first, and every one arrives. Then the tank, with a question mark above its level.*

There's something else about our hall of books. We haven't lost a title, but there also isn't one in here that wasn't on the first shelf, so have we filled up the tank at all?

*Three models with a stack of pages each: the same page ten times, one new version ten times, ten versions once each. The three facts on a page are gold shapes. Tag: "pages: illustration". Citation: Kimi Team 2025, Table 1.*

Not with anything new, but here's a test from 2025, by the makers of a model called Kimi K2. They let one model read the same encyclopedia articles ten times over. For the second, another model had put every article into new words, with the same facts, and it read that version ten times. And the third read ten different versions, once each. Then all three got a quiz of short factual questions. What would you expect?

**[pause, two seconds]**

*Three white bars: 24%, 27%, 29%. Small print: the makers' own test, early version of K2, one result each.*

The first got twenty-four percent of them right, the second twenty-seven, and the third twenty-nine.

*The ten versions slide on top of each other. The wording blurs, and only the gold facts stay sharp ("our reading, not the paper's"). Then the bars again, with the two steps in gold, +3.63 and +1.55 points.*

There wasn't a single new fact in those versions, and the paper doesn't say why they helped. Part of it may be that ten versions have only the facts in common, so the facts are what sticks. But a single new version already did most of the work, so how a page is put seems to matter as well.

## 8 · What's new

*An oil drum runs dry. Beside it a model reads from a tank, and the level doesn't move. Then three ways to go on: read it again, in other words, add new text.*

So what happens when there isn't any more text? It doesn't run out the way oil does, because reading a page doesn't use it up. You can read it again a few times, you can have it put in other words, and you can add what models have written, as long as the originals stay on the shelf.

*A row of books with one empty place.*

What does run out is what's new, because none of this gives you a book that nobody has written yet.

*Three attempts at making 30 from 2, 6 and 9. Two are crossed out, one is right and becomes the gold book in the empty place. "Part 5, Learning from a score."*

For that, a model would have to try things out, and something would have to tell it which of them worked. Then you could keep what turned out to be right, and not only what was likely. That's what the next part is about.

*The city of 1.5. The fog rolls off the fourth district, and the camera rises until all the rings are in view.*

And that clears the fourth district on our map. We've followed a line that says what a budget will buy, split it between the model and the text, and squeezed the whole thing through thousands of chips.

*A model continues a line: "She poured water from the bottle into the ..." Somebody types "Hello, is anybody there?", and an answer comes: "Yes, I'm here. How can I help you?" A question mark at the "I". End card: "Next: The Character in the Transcript".*

What comes out of all that is a machine that continues a text. But when you talk to one of these, something answers you. So where does that come from?

---

## For the video description

- **Look back:** in 3.1, why did cleaning all the visits against each other leave 2013 with the weaker pages? And in 1.1, what does a player pay for a letter that it had given no chance at all?
- **Pause and check:** a title has two copies among our thousand books. How often is it missing from the next shelf? (About 14 percent of the time: 0.998 to the power of 1,000.)
- **Try it:** run [`experiments/shelf.py`](experiments/shelf.py), or do it by hand with twenty coloured beads. Draw one, note the colour, put it back, twenty times, and build the next bowl from your notes. Then do it again and keep the first bowl.
- **Fine print:** the model with the rabbits is OPT-125m, which had been trained before and was then trained further on Wikipedia articles. At each round it saw 64 tokens and wrote the next 64, and it always looked for a likely continuation, which favours the common even more than drawing does. The "Gen 9" text is shortened and its spacing tidied. The tank is Epoch AI's estimate of 2024 for the web that search engines index: 510 trillion tokens (95% range 130 to 2,100), of which 100 trillion (22 to 490) are worth training on, or 320 (65 to 1,700) if you count rereading. Their summary says "around 300 trillion", with a 90% range of 100 to 1,000. We found no newer estimate by December 2026. Private messages, books that aren't online, pictures and video aren't in it. A tower counts tokens read, as stated by its makers, in each maker's own tokens. That may include code, repeats and text written by models, so "a third of the tank" is a comparison of sizes. In our toy, the median of 400 runs is 74 titles after nine rounds, and the drawn run has 73. If every shelf is kept, the newest one has 149, in the drawn run and in the median (134 to 163), and with an all-new pile as large as the hall it's 156 in the whole pile. The children's stories (TinyStories) had themselves been written by GPT-3.5 and GPT-4, so "original" means the first collection here, not text by people. The bits are for the smallest model, of 9 million parameters: 1.82, 2.91 (tenth model, replaced), 2.39 and 1.74 (fourth, replaced and added) in the paper's nats. The larger models, up to 126 million, show the same up to the fourth. The kept pile was followed for five models only. For linear models the authors prove that the error stays below a limit. With a fixed amount of reading, Kazdan and colleagues found a slower decline that often levels off. Dohmatob and colleagues show, in a simplified theory with some experiments, that even one percent of synthetic text can be enough for more text to stop helping. The Kimi test was done with an early version of the model, and the paper gives one result for each of the three ways (23.76, 27.39 and 28.94 percent).
- **What we left out:** what such a run costs. The famous six million dollars for DeepSeek-V3 (exactly 5.576 million) is 2.788 million hours of graphics chips at an assumed rent of two dollars. In the paper's own words it covers "only the official training of DeepSeek-V3, excluding the costs associated with prior research and ablation experiments on architectures, algorithms, or data".
- **Read a page:** page 758 of the Nature paper, with the rabbits on it. Look for the two settings they compared.
- **Papers:** Shumailov et al. 2024, *AI models collapse when trained on recursively generated data*, [Nature 631, 755–759](https://doi.org/10.1038/s41586-024-07566-y) · Gerstgrasser et al. 2024, *Is Model Collapse Inevitable?*, [arXiv:2404.01413](https://arxiv.org/abs/2404.01413) · Kazdan et al. 2024, *Collapse or Thrive?*, [arXiv:2410.16713](https://arxiv.org/abs/2410.16713) · Dohmatob et al. 2024, *Strong Model Collapse*, [arXiv:2410.04840](https://arxiv.org/abs/2410.04840) · Villalobos et al. 2024, *Will we run out of data?*, [arXiv:2211.04325](https://arxiv.org/abs/2211.04325) · Muennighoff et al. 2023, *Scaling Data-Constrained Language Models*, [arXiv:2305.16264](https://arxiv.org/abs/2305.16264) · Kimi Team 2025, *Kimi K2*, [arXiv:2507.20534](https://arxiv.org/abs/2507.20534) · DeepSeek-AI 2026, *DeepSeek-V4*, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348) · DeepSeek-AI 2024, *DeepSeek-V3*, [arXiv:2412.19437](https://arxiv.org/abs/2412.19437)
