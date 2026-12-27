# 7.5 · DeepSeek-R1: What the Paper Said and What the World Heard

- **Second version, after the audit.** Recorded with Voxtral, `gb_jane_neutral`. Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- A paper video. No model was trained or run by us. The curves are read out of the paper's own figures ([`data/`](data)), and every other number or quotation comes from a source named on screen; see [`FACTS.md`](FACTS.md). Single answers under the ceiling, the pages and the tower are our drawings, tagged "illustration".

**The thread.** Three headlines, each with a real thread tied to it. We pull, the viewer guesses where it comes out, and each thread runs through the paper and on, down to the same thing: the big pretrained model that the famous training started from.

**Objects that run through the video**

- **The floor of pages.** The preprint's 22 pages as lit sheets, seen at a slant. The headlines hang above it as plain cards drawn by us: the words, the source and the date, without logos or layouts.
- **The threads**, one per card.
- **The pipes.** The average length of the answers as organ pipes, growing from left to right as the training goes on, with white beads for the exam score. Above them, from section 6 on, **the ceiling**, a glass plate drawn to scale.
- **The base model** is a closed steel box until section 9. Only then do we see what's inside: 2.1's tower, under the pages. That is the shot to remember.
- White: scores. Gold: rewards, and what matters. Red: cut-off and wrong answers. Blue only for the tower's river.

---

## 1 · Three headlines

*A wall of 3,500 small tiles, one for each billion dollars of Nvidia's value. 589 of them break away and pour out of the picture, and DeepSeek's name stands in the gap.*

On the twenty-seventh of January 2025, one company lost nearly six hundred billion dollars of its market value in a single day. It was Nvidia, whose chips are used to train AI models, and what had set it off, by most accounts, was a new model from a Chinese lab called DeepSeek.

*The wall drops away. Three plain cards, one after the other, large, then hung up side by side: the words, the source and the date.*

On that same day, you could read that the lab, by its own account, had spent only five point six million dollars on it, and that it'd been caught having an "aha moment", all on its own. In September came a third headline, and now its training had cost just two hundred and ninety-four thousand.

*Below them the paper lands page by page, a lit floor of 22 sheets. A thread drops from each card. Title.*

But a week before that Monday, the lab had put its paper online, twenty-two pages that anybody could read. So let's take these three headlines, pull on the thread of each one, and see which page it leads to. And before every pull, I'd like to have your guess.

## 2 · Right or wrong

*A riveted steel box, V3. Text streams into it from all sides. We don't see inside.*

Before we pull on anything, let's see what the paper shows. It starts with a base model called V3, which has read an enormous amount of text and has never been taught to be an assistant.

*The box writes sixteen answers; a frame runs over them and leaves a tick and a coin or a red cross.*

What follows is the recipe you know from GRPO. The model gets a problem, writes sixteen answers, and a simple rule checks whether each result is correct. Nobody shows it a solution, and nobody marks the steps in between.

*One short organ pipe, about 550 tokens, and a field of 100 squares with 16 lit. Both shrink into the corner of a long, empty axis. Three dashed lines: up, level, down?*

At the start, its average answer is about five hundred tokens long, and on a difficult maths exam for high school students, it scores sixteen percent. Now it practises for eight thousand steps, and nobody ever asks it for longer answers. What will happen to their length?

*Pipe after pipe rises along the axis, and the white beads of the exam score climb above them. **[2 seconds before this line]***

It grows and grows, to nearly ten thousand tokens, and the score climbs along with it, all the way to seventy-one percent.

*The name. A wave of light runs through the pipes.*

This model is called R1-Zero, and I think that this is what the paper is really about. It was told to think first, but not how, or for how long. And apart from keeping to the format, all it ever heard was right or wrong.

## 3 · The first thread

*The first card, its thread on the floor of pages. A light wanders over them.*

Now let's pull on the first card, the one with the five point six million dollars. On which of these twenty-two pages would you look for that?

*No page lights up. The thread runs across the sheets, off the last one and into the dark. The camera goes along, to one large page of an older paper. **[2 seconds before this line]***

It isn't on any of them, because the paper doesn't give a price at all. The thread runs off the edge, and comes out in an older paper from the same lab, which is about V3, the model that they started from.

*That page's sum, line by line, and next to it the counted block, on which dashed, uncounted blocks pile up.*

Even there, it isn't everything that the lab had spent. The authors take the hours that their chips ran during the final training, and count two dollars for each. And in the very next sentence, they say that this leaves out all the research and the experiments that came before.

## 4 · The third thread

*The third thread also runs off the edge, to the Nature version. Three referees, one of them asking; the table comes in reply.*

The third card isn't from our twenty-two pages either. It came eight months later, with a new version of the paper in the journal Nature. Before it was printed, referees had gone through it, and one of them had asked what all of this had cost. So the lab added a table, and since that table calls it the training cost of DeepSeek-R1, the headline repeated it correctly.

*512 chips at work, and a counter of hours.*

Most of it is for R1-Zero. Five hundred and twelve chips ran for about a hundred and ninety-eight hours, which at two dollars an hour comes to about two hundred thousand.

*The sum as a bar, with R1's own share lit. A page in two languages. Then R1's way in two rows, from V3 and once more from V3.*

The rest is mainly for a second run, and that's R1 itself, the one that people chatted with. R1-Zero was hard to read, and it would mix Chinese and English in one answer. So the lab went back to V3, showed it some worked examples first, and let it practise. Then they started from V3 once more, with the good answers from that round, and finished with a judge for what people prefer.

*A thin golden slab, floating, with nothing under it.*

So the sum is fine. But is there something missing from it?

*Nineteen slabs of the same thickness slide in below. Only slabs, no tower. **[2 seconds before this line]***

It's the model they started from. At the same two dollars an hour, V3 cost about nineteen times as much, so what we've got here is the price of the top layer. That this layer can be so thin is remarkable, but you can only put it there if you already own what's underneath.

## 5 · The second thread

*The second thread leads to page nine, which lights up and grows to fill the frame.*

The second card says that the model had an aha moment on its own, and this thread does lead to the paper. On page nine, R1-Zero is working on an equation, breaks off, and writes: "Wait, wait. Wait. That's an aha moment I can flag here."

*Card and page eight, tied together: “not the result of external adjustments”.*

And "on its own" was the paper's claim before it was the headline's. The longer thinking, it says, is "not the result of external adjustments". So the press reported what was on the page.

*The two versions of the curve side by side; then one slides over the other.*

But this thread goes on, and to follow it, we need that later version from Nature. There, R1-Zero gets seventy-seven point nine percent on the same exam, instead of seventy-one. When two versions of a paper disagree, it's worth putting one on top of the other.

*A light runs along the matching beads to step 8,400, and the newer curve goes on in gold.*

They match, point for point, until the older curve comes to an end. The newer one goes on, so part of the answer is that the training went on, too.

## 6 · The ceiling

*The pipes again, now up to step 10,000. A line at step 8,200.*

But have a look at the length of the answers around that place. For eight thousand steps they've been growing in fits and starts, and here they step up, and stay up, and the score rises, too. What do you think could've happened there?

*The referee's question. Then the camera pulls back, and a glass ceiling appears, drawn to scale. Single answers shoot up like needles, some cut off in red. At step 8,200 the glass is raised. **[3 seconds before this line]***

One of the referees stopped at the same place, and asked whether something had been changed there. It had. Up above, all along, there'd been a ceiling. No answer was allowed to be longer than about thirty-three thousand tokens, and at step eight thousand two hundred, the team doubled that limit.

*The answers behind that step have room. The pipes haven't doubled.*

That doesn't tell a model to write more, it only lets it. But the Nature version says that this is why both the length and the score made "a substantial jump".

*Above the pipes, on the same axis, golden sparks fall wherever the word “wait” appears: first hardly any, then a shower. A line through both figures, and a note that this is our own observation.*

And that word "wait"? For the first four thousand steps, there's hardly one, and then, around step eight thousand, they come in a shower. The new version even calls this sudden rise the aha moment. What it doesn't mention is that it comes at about the step where the limit was lifted. I only noticed that by laying two figures side by side, and it may be a coincidence.

*Back to the pipes, and to a small figure that holds the raised plate over its head.*

Most of the rise came before anybody touched the ceiling, too. But "on its own" looks a little different once you know that somebody was up there, lifting it.

## 7 · Before any practice

*Two lines, one below the other, tied by the thread. Next to the first, R1-Zero's pipes; next to the second, a question mark.*

Let's follow this thread a little further down. Here's another model in the middle of a maths problem, and it breaks off and writes: "Wait, I'm overthinking. Let's try again." How much do you think this one had practised?

*The closed box. 500 small squares, and here and there one lights up. **[2 seconds before this line]***

It hadn't practised at all, because this is V3, the base model, before any of the rewards. Zichen Liu and colleagues gave it five hundred maths problems, looked for places where it stops to check itself, and found "a decent amount".

*Trains of thought come out of the box: short, then, with practice, long and full of sparks. The first sparks were there before. Then the lab's answer to the referee, word for word.*

The lab points out that the base model rarely keeps up a long train of thought, and that this came with the practice. R1-Zero does check itself more often. So the training brought it out, but it didn't have to start from nothing. And when another referee asked, the lab agreed that V3 had already met plenty of worked reasoning in what it had read.

## 8 · What could be left out

*The Countdown tree of part 5, and the judge that marks its forks. Page 15: “Unsuccessful Attempts”.*

Do you remember the guesses about o1? Many people were sure that a reasoning model had to search through a tree of half-finished answers, like a chess program, or else have a second model that marks every step. DeepSeek had tried both. It's on page fifteen, and the heading is "Unsuccessful Attempts".

*An argument in which the cuts between steps wander to and fro. Then a page that is written for the marker: coins everywhere, and a wrong result.*

To mark every step, you'd have to know where a step begins, and whether it's right, and that's hard to say in the middle of an argument. And once a model does the marking, they write, the other one learns to exploit it.

*A fan of 35 moves next to a fan of thousands. The second is cut down to a few branches, and a light runs to a dead end again and again, while the golden leaf lies outside.*

As for the tree, a chess player has a few dozen moves to choose from, but a model has many thousands of tokens at every turn. So they put a limit on the branches, and then the search could get stuck.

*Three things on a shelf, tree, marks and GRPO, go dark one by one. Two bars: R1 and Kimi.*

They're careful to say that these ideas may still work for somebody else, but R1 could do without them. It could even have done without GRPO. In the same week, another Chinese lab published Kimi k1.5, which did nearly as well with a different algorithm.

*A small box with its answers circling round it, longer and longer. A later one that improves. Then V3.*

So what couldn't be left out? Their first tries with small models failed. The answers got longer there, too, but they only went round in circles. A later one, made for maths, did improve. So size isn't everything, but it matters what you start from.

## 9 · Under the paper

*The floor of pages with all three cards and threads.*

So let's go back to our three threads. The first price belonged to something older, the second one had left something out, and the aha moment had a forerunner, before the practice had even begun. Do you see where they're all leading?

***The shot to remember.** Without a word or a note of music, our view sinks to the level of the pages and through them, and there's a tower below, with its river glowing: the deck was only its roof. The threads run down through all its floors and meet at its foot. **[5.6 seconds before this line: 2 to guess, then the descent]***

It's what's under the paper, the base model. One of the headlines even had its price on it, without saying what it was the price of.

*The tower and the three cards. Then practice on its roof, and the roof turns golden: the last step.*

If you believed these headlines, you weren't careless, because each of them had a real number or a real quotation in it. And the paper did show something new. Once a model has read enough, you can get a great deal of reasoning out of practice and a checker, without showing it how. The world heard that reasoning had become cheap, but what had become cheap was the last step.

*Two questions next to the tower. Coins rain on the roof at random.*

What we can't tell from this paper is whether that last step teaches a model anything new, or only brings out what's already inside. Some people went on to test that by handing out the rewards at random, and we'll get to what happened in the video after next.

*Sixteen answers to a hard problem, all wrong, then row after row of them. End card: “Next: Fixing GRPO”.*

First, though, we need to have a look at the practice itself. When a problem is so hard that all sixteen answers are wrong, the whole group teaches the model nothing, as you know from GRPO. And with the hardest problems, that happens again and again. So what can you do about it?

---

## For the video description

- **Look back:** in 7.3, what does a group learn from if every answer in it is right? And in 7.4, what did many people guess was the secret of o1?
- **Pause and check:** 512 chips, 198 hours, two dollars an hour. What does that make? ($202,752.) And how many hours at that price are in $5.576 million? (2.788 million.)
- **Try it:** train a small model on Countdown puzzles with GRPO, following the TinyZero project, and look for "wait" and "let me check" *before* the training as well as after.
- **Reading skill:** when a number differs between two versions of a paper, lay the figures on top of each other. Did the measurement change, or the thing that was measured?
- **Fine print on the headlines:** the words on the first card are a phrase from an AFP article that Fortune carried, the other two come from the headlines of BGR and Reuters. "Nearly $600 billion" for Nvidia's loss is TechCrunch's wording. Why a share price falls is always an interpretation. BGR's article itself quotes the paper's passage on R1-Zero.
- **Fine print on the money:** all three sums are chip hours times an assumed rent of $2. They leave out salaries, buying the chips, failed runs and earlier experiments, some of which ran on other chips with a smaller model. $294,000 covers the reinforcement learning of R1-Zero ($202K), making training examples ($10K) and training R1 ($82K). The $5.576 million include a small amount for V3's own finishing, 5,000 of 2.788 million hours.
- **Fine print on the curves:** the length is an average over the training problems, the score is for AIME 2024, thirty problems, sixteen tries each. The curves are read out of Figure 1 of arXiv version 2, which has the same text on this as the *Nature* paper. The preprint's own curve ends at 71.0% at step 8,400; that it's the same run is our reading, because all the points up to there match. The limits are 32,768 and 65,536 tokens. The length grows unevenly: it had already jumped by about 31% around steps 6,700 to 7,000, but fell back; after step 8,200 it stayed up. The preprint's 71.0% was itself measured at step 8,400, just after the lift. R1-Zero was also rewarded for keeping to the format, and its prompt said to think first. The ceiling is to scale; the single answers under it are an illustration.
- **Fine print on "wait":** the count is Figure 9b of version 2. The authors describe the aha moment by "a sudden increase in the use of the word 'wait'" (p. 5). That it comes at the step where the limit was lifted is our own observation, and may be a coincidence: the figure has no points at steps 8,000 and 8,400, the count is back at 106 by step 9,000, and longer answers have more room for any word. The authors chose ten words that signal reflection. Together, those become five to seven times as frequent during training. Liu and colleagues counted a different, stricter list of words, such as "recheck" and "rethink", and note that "wait" often gives false alarms. In the latest arXiv version, they also found that answers in which R1-Zero checks itself aren't more often right.
- **Fine print on the base model:** "Wait, I'm overthinking. Let's try again." is an example of Liu and colleagues from DeepSeek-V3-Base. The lab's reply to the referees: the base model "rarely" samples long chains of thought consistently, and that ability "becomes prominent after RL training". version 2 (appendix A.1) says that V3's base was trained on web pages and e-books, that some of those pages contained many answers written by OpenAI's models, and that none were put in on purpose. It also says that the base model "has been exposed to a significant volume of reasoning trace data".
- **Fine print on small models:** the 7 and 16 billion models that failed were early trials. The same appendix reports a later run in which a maths model of 7 billion parameters went from 7.9% to 22.3%, measured against its sibling trained on examples, and a run with a 32-billion model that worked, too.
- **Fine print on Kimi and Tülu:** Tülu 3 had trained on rewards for checkable answers with PPO two months earlier. Kimi k1.5 scored 77.5% on AIME 2024 with a variant of "online mirror descent". R1 scored 79.8%, and OpenAI's o1 79.2% by its maker's account. All are the labs' own measurements.
- **Read a page:** page 15 of the preprint, "Unsuccessful Attempts".
- **Papers:** DeepSeek-AI 2025, *DeepSeek-R1*, [arXiv:2501.12948](https://arxiv.org/abs/2501.12948), version 1 (January 2025) and version 2 (January 2026), and [*Nature* 645, 633–638](https://doi.org/10.1038/s41586-025-09422-z) · DeepSeek-AI 2024, *DeepSeek-V3 Technical Report*, [arXiv:2412.19437](https://arxiv.org/abs/2412.19437) · Liu et al. 2025, *Understanding R1-Zero-Like Training*, [arXiv:2503.20783](https://arxiv.org/abs/2503.20783) · Kimi Team 2025, *Kimi k1.5*, [arXiv:2501.12599](https://arxiv.org/abs/2501.12599) · Lambert et al. 2024, *Tülu 3*, [arXiv:2411.15124](https://arxiv.org/abs/2411.15124)

## Notes for the recording

- Words to listen to: "DeepSeek", "Nvidia", "R1-Zero", "V3", "GRPO", "Kimi k1.5" (k one point five), "Zichen Liu", "Nature" (the journal).
