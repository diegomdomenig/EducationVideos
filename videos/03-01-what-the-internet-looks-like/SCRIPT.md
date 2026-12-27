# 3.1 · What the Internet Looks Like to a Model

- **Final script**, as recorded. Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- Nothing was trained or downloaded. Every web page on screen is invented by us and carries the tag "illustration". Curves and counts that belong to a paper are named as such on screen, and sourced in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The bread page.** A plain page called *Why bread rises*, with a drawing of a loaf. It lies in the bin in the first shot, where nobody mentions it, and it's the page that we follow through the years.
- **The wall.** Thousands of page tiles from edge to edge, painted as one image. A page that's kept is lit paper; a page that's dropped goes dark but stays visible.
- **The bin and the stack.** What was thrown out, and the tenth that was kept.
- **The years.** Eleven visits side by side, 2013 to 2023. In section 5 a thread of light joins the copies of one page.
- **Two twins.** Small models that are the same in everything except what they read.
- Gold is surprise, as in 1.1. White is for kept pages and for bars. Red is for errors only. Blue doesn't appear, because no river is shown.

---

## 1 · The bin

*The first shot, no lead-in: pages rain into a deep glass bin that fills the right of the frame, and one in ten lands on a neat stack at the left. "Saved in 2013". The bread page sinks into the heap, against the glass, and nobody mentions it. Citation: Penedo et al. 2024.*

These web pages were saved in 2013. A few years ago, a team at the company Hugging Face was cleaning them up, so that a language model could learn from them.

*Labels: "the stack: a tenth", "the bin: all the rest".*

One of their cleaning steps kept about a tenth of the text, on this stack, and everything else went into the bin.

*The camera pulls back. A small blank model comes down over the stack, and pages start to rise into it.*

The result was a little disappointing, so they tried something odd. They trained one small model on text from the stack.

*A second one slides out of the first and settles over the bin.*

Then they trained an identical one on text from the bin, with its own repeats taken out. Which of the two do you think did better?

**[pause]**

*The two curves of the paper's Figure 4, large. The bin's pulls ahead and stays there. Tag: "after Figure 4".*

It was the one that ate from the bin.

*Back to the heaps. Close on the bread page in the bin, across to the adverts on the stack, then wide. Title.*

So the cleaning threw out the better pages and kept the weaker ones. And yet the rule behind it sounds so sensible that you'd probably have chosen it too.

*The machine of 2.1 seen from far away, blank, with a river of pages running into its foot.*

We've built the whole machine by now, and it knows nothing. Nearly everything it will ever know has to come from pages like these.

*The bread page comes forward out of the river.*

So let's see what's on them, and who decides which ones it gets to read.

## 2 · Ten pages

*A spark hops along links from page to page and leaves a copy behind each one. The web grows until it fills the frame.*

Most open collections start with Common Crawl, a non-profit whose program follows links from page to page and saves a copy of whatever it finds.

*"2.36 billion pages". Citation: Common Crawl, December 2026.*

Its crawl of December 2026 took two weeks, and brought back more than two billion pages.

*One page as you'd see it in a browser. The photo drops out, the menu and the boxes slide away, a mat of code appears and blows off, and three lines of text remain.*

A model never sees a page the way you do. The pictures and the layout go first, and then all the code, until there's only a string of text left.

*The text breaks into tokens. All but the first two are covered and get uncovered one by one, each with a flash of gold.*

That gets cut into tokens, and the model has to guess them one after another.

*Ten invented pages, each one shown large and then put into its place in two rows of five.*

Here are ten of the kind you'd find in there, and I've made these up. There's a menu with a cookie notice, and a list of words that somebody wrote for a search engine.

There's a garden hose for sale, some broken code, and a prize that you've apparently won.

In this forum, somebody asks why his bread won't rise, and down here, somebody explains why bread rises at all.

*Keep-or-drop shadows flicker over the ten and don't settle.*

If it were up to you, which of them would you keep?

**[pause]**

*Only the bread stays lit, and the forum half. Then the word list, large, and a glint skims down it in half a second.*

I'd keep the bread, and I'm not so sure about the forum. But it matters what we leave in, because you can skim a page, and the model can't.

*Two rows of tokens, phone cases above and bread below. Gold bricks drop on every token of both, and an arrow under each shows its pull.*

It takes every token in turn and pays for it in surprise, so even the phone cases get their pull on the weights.

## 3 · Who decides?

*The ten were tiles in a wall of thousands. One tile a second gets a mark. "75 years".*

Nobody can check all this by hand. If you gave every page of that one crawl a single second, you'd be at it for seventy-five years without any sleep.

*A wave of darkness runs across the wall for each rule.*

So the first cut is made with plain rules. Is the page long enough, does it repeat itself all the time, is it full of strange symbols? And if you want an English model, is it in English at all?

*About fifteen tiles in a hundred are still lit. The counter: 252.6 billion pages, then 38.8. Citation: Olmo 3.*

These are real numbers, from about a hundred crawls that went into a model called Olmo 3. After rules like that, about fifteen pages in a hundred are still lit.

*Two tidy pages, large: an umbrella page that says nothing, and the forum thread. Then the judge, a small box with a dial.*

But rules only catch what looks broken. They can't tell you which of two tidy pages is worth reading, so for that, people train a second, much smaller model to be the judge.

And a judge has to get its taste from somewhere.

*Question-and-answer cards go into the judge. Citation: Li et al. 2024.*

In a project called DataComp-LM, it was shown good examples, which were answers to all sorts of questions. Half of them came from a Reddit forum where things are explained as if you were five.

*Pairs of words light up along a line of text and the needle moves. Then the judge passes over the wall, and one tile in ten stays lit.*

This judge only counts words and pairs of words, so it's hardly smarter than the letter counter that this series began with. Yet it went through trillions of words, and kept the one page in ten that sounded most like those answers.

*Two identical models, fed from two different streams.*

So how do you know whether its taste is any good? You do what they did with the bin. You train two small models that differ only in what they've read, and give them the same tests.

*The two become a bench of seventy.*

The Hugging Face team trained more than seventy of them, one choice at a time, so most of this work is running experiments.

## 4 · Sixty-one thousand times

*A page and its copy. Then a wall of pages, and the wedding page comes forward. Its sentence is highlighted: "61 words", with the note that it's shortened here. Citation: Lee et al. 2021.*

One of those choices is what to do with copies. In 2021, researchers at Google searched a popular collection and found one sentence, sixty-one words of gushing advice about wedding decorations.

*A tunnel of copies rushes past the camera. "61,036 times".*

It was in there sixty-one thousand times.

**[pause]**

*A model writes a line of its own, and then recites the wedding text in red. A bar of ten red squares shrinks to one.*

If you study from a book like that, you learn the sentence by heart, and models do that too. When the copies were taken out, they recited their training text about ten times less.

*Eleven columns, 2013 to 2023, filled with pages one visit after another. The bread page hangs in every one of them, in the same row. "keep every page only once".*

So it seems obvious what to do. The crawler goes round again and again, and Hugging Face had more than ninety of its visits, spread over ten years. They wanted to keep every page only once.

*The rule's frame runs back through the years once. Then all other pages go dim, and the copy of 2023 gets a white border.*

They started with the newest visit and worked their way back. So take the page about bread. They meet it in 2023, and keep it.

*The copy of 2022 drops out of its column, then 2021's, and so on down to 2013.*

They meet it again in 2022, so that copy goes into the bin, and the one from 2021 goes too, and so on, all the way down.

*The column of 2013 goes dark. A large question mark, and silence.*

And when they've done that with every page, what do you think is left on the stack for 2013?

**[pause]**

## 5 · Why the bin won

*The shot that answers it: the pages of 2013 as one pane at the left, and from each one a thread that runs through every later year in which it was seen. Four pages have no thread.*

Only what was never seen again. If a page from 2013 came up on any later visit, then its old copy is in the bin.

*Two rows of years. The phone-case page has ten empty places after it. The bread page fills all ten, and falls into the bin.*

This advert for phone cases was up for a week, and no later visit ever met it, so it stays on the stack. The page about bread was still there the next year, and the year after that, so it's in the bin.

*The harp again, large. The rule passes from 2023 to 2013, and every page of 2013 that hangs on a thread falls. The four without a thread are left, and they go dim.*

Now do that with every page from 2013. The rule went through that year and took out everything that had lasted, and what it kept was whatever nobody had missed.

*"On the stack" and "in the bin", three pages each, large enough to read.*

That fits with what the team saw when they looked. On the stack there were more adverts, more jumbled keywords, and more badly formatted text than in the bin.

*A pair of scales: one bread page and one word list. They balance.*

The bread page isn't lost, because its newest copy is still there. But now it counts once, and so does an advert that was only up for a week.

**[pause]**

*Above, eleven visits with two copies of the bread page each. The second ones fall, a thread joins the first ones, and all eleven land on the scales, which tip.*

So they tried it another way. They cleared out the copies within each visit, and left the ones between visits alone.

*The two curves of Figure 5: "each visit by itself" above "everything at once".*

That made a better model, even when both had read the same amount of text.

*"My reading" stands above the picture from here on. A machine stamps out wedding pages until they're a wall.*

The paper doesn't say for certain why, so this is my reading. A copy can mean two different things. Sixty thousand of them in one collection usually come from a machine that fills in a template.

*A chain of bread pages, one for each year.*

But a page that turns up on every visit is there because somebody kept it up, and often that's because it was worth keeping.

*The big heap shrinks to one page. The small heap loses its copies and goes dim. Then four piles in order of size, and the light grows with the pile. Citations: Penedo et al. 2024, Fang et al. 2025.*

The team's own guess goes the same way: clearing the huge heaps of copies helps, and clearing the small ones can do harm. And a later study found that in a well-filtered collection, the pages with many copies tended to be the better ones.

## 6 · A diet

*The wall, with fifteen in a hundred lit. A second wave takes the copies. "4 pages in 100".*

So repeats aren't always bad, as long as you choose them well. The makers of Olmo 3 do remove every copy they can find, and that leaves about four pages out of the first hundred.

*Five pages in the order of the judge's score. The last goes dark, and the best fans out into seven copies. Tag: "illustration, after Olmo 3, Figure 10".*

But then a judge scores what's left, and the very best pages are put back in, up to seven times over. The repeats have come back, only now somebody has picked them.

*A mixing desk, with a dashed line for the web's own mixture. Science and software go up, the others down. Tag: "illustration, after Figure 9".*

They choose the mixture as well, with more science and more software than the web would give you.

*A bar across the frame, "about 6 trillion tokens of text", with a thin bright slice at its end. The slice opens into a panel with a sum, a piece of code, and a question with its answer.*

And near the end comes a short course of richer food, which people call mid-training, with a lot of maths, code and worked-out answers. It's less than two percent of the text, but it gets the model ready for what comes after pretraining.

## 7 · What it has read

*The ten pages in their old places. All go dark except the bread.*

So when somebody tells you that a model has read the internet, think of these ten pages. Most of them never got through.

*A stream of pages through three gates, "rules", "a small judge", "small models", with fewer behind each one.*

It has read what was left. Rules threw most of it out, a small judge with its own taste went through the rest, and small models settled the arguments.

*The harp and its rule once more. Then the pages that are still there for 2013, large: the word list, the prize, the broken code.*

And you can't tell a good rule by how sensible it sounds. The tidiest one in this story left 2013 with the pages that nobody had come back for.

*Pages run into the blank machine. Then a ball rolls down a bowl, step by step, as in 1.2.*

Now we have something to read, and a machine full of random numbers to read it. In Part 1 we taught a small network by rolling downhill, one step at a time, and you'd think that the same would work here.

*The bowl becomes one steep step and a long, almost level valley with a flag at its far end. The ball slows to a crawl long before it gets there. End card: "Next: Rolling Downhill".*

But on text like this, it struggles. So what's wrong with rolling downhill?

---

## For the video description

- **Look back:** in 1.1, what does a player pay for a letter it didn't expect? And in 2.11, why did a filter for English pages make Hindi so expensive?
- **Pause and check:** you clean ten yearly crawls against each other, but this time you start with the oldest and work forwards. Which year's stack now holds the page about bread? (The first year in which it was seen. Every later copy of it goes into the bin.)
- **Try it:** take fifty pages from the public FineWeb sample, mark each one keep or drop, and compare your marks with the educational score that's published for them.
- **Fine print:** "a tenth" is a share of text, not of pages. The bin was cleared of its own repeats before the second model was trained on it (460 billion tokens became 171 billion). Both models had 1.7 billion parameters, read the same amount, just under 30 billion tokens, and were scored on the average of eight tests. The comparison in section 5 is also between models that read the same amount, up to about 350 billion tokens. A "copy" means a page that's at least about three quarters the same. The rules and the wall are those of Olmo 3's web pool, counted in documents (252.6 to 38.8 to 9.7 billion), before its quality filter. FineWeb and Olmo 3 do things in a different order. "Up to seven times" is Olmo 3's own limit, and its mid-training is followed by one more stage, for long texts. The judge of DataComp-LM also learned from examples of instructions being followed, and its "ordinary" pages came from a collection that was already filtered. A crawler doesn't come back to every page, so a page that's seen only once isn't always a bad one. Many copies are a sign of quality, not a benefit in themselves: in Fang et al., keeping whole groups of copies did worst. Cleaning all visits against each other was about as good as leaving all the copies in, but clearly worse than cleaning each one by itself. The wedding sentence on screen is shortened. Closed models don't publish these steps.
- **What about people as judges?** The DataComp-LM team asked sixteen students and professors of AI to mark about five hundred pages. Any two of them agreed about 71 percent of the time, and the automatic filter that agreed with them best led to a worse model than several that agreed less.
- **Read a page:** page 5 of the FineWeb paper, with both curves and the surprise in the authors' own words.
- **Papers:** Penedo et al. 2024, *The FineWeb Datasets*, [arXiv:2406.17557](https://arxiv.org/abs/2406.17557) · Li et al. 2024, *DataComp-LM*, [arXiv:2406.11794](https://arxiv.org/abs/2406.11794) · Lee et al. 2021, *Deduplicating Training Data Makes Language Models Better*, [arXiv:2107.06499](https://arxiv.org/abs/2107.06499) · Fang et al. 2025, *Datasets, Documents, and Repetitions*, [arXiv:2503.07879](https://arxiv.org/abs/2503.07879) · Olmo Team 2025, *Olmo 3*, [arXiv:2512.13961](https://arxiv.org/abs/2512.13961) · [Common Crawl, December 2026](https://commoncrawl.org/blog/december-2026-crawl-archive-now-available)
