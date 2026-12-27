# 14.5 · Rejected, Overhyped, Early: How Ideas Actually Win

- **Draft 2, after the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- **As of 27 December 2026.** What became of each idea can change, so the date is painted on the shelf beam whenever such a claim is on screen. Names and numbers sit in sections 1, 2 and 7, so a new edition can swap those and keep the rest.
- We trained and ran no model. The dice and the cellar are ours and carry the tag "illustration". They're worked out by [`experiments/two_juries.py`](experiments/two_juries.py) and stored in [`data/two_juries.json`](data/two_juries.json). Everything else is sourced in [`FACTS.md`](FACTS.md).

**The thread.** Two ideas got two verdicts, one crushing and one full of hope, and both verdicts look foolish today. That makes a lovely story about blind experts. But the crushing sentence turns out to be printed on a form, so it tells us little about the judges. A real experiment does: let two juries judge the same things, and see how often they agree. Two dice are enough to rebuild the result, and then to see why a shelf full of rejected geniuses has to exist, and why being rejected is still a bad sign.

**The aha.** It comes twice. In section 6, the viewer has just learnt that even the best are sent home one time in three, and is ready to call rejection a mark of genius. Then the whole pile comes into the picture, and they see the answer before we say it. In section 7, two wheels from two opposite shelves are turned over, and the same name is on both.

**The place.** A vaulted cheese cellar under an old farmhouse, on the evening of the autumn judging. Honey-coloured stone arches in golden lamplight, spruce boards sagging with round wheels up to the ceiling, brass lamps, dust in the light, a copper kettle over a fire at the back. Rinds in cream, coral, moss, plum, rust, mustard and ash grey. It fills the frame from edge to edge, always. The light follows the day: cool daylight from a small window in sections 1 and 2, softer in 3, lamplight in 4 to 6, late amber in 7. Behind close-ups, the cellar stays visible, out of focus. No blue, and no sky.

**Who's in it, and what**

- **The wheels.** One wheel is one idea or one paper. On top lies a paper label with the verdict. **What became of it is branded on the underside**, so turning a wheel over is the reveal. It's heavy, it takes two hands, and it lands with a thump and a puff of flour.
- **The two juries.** Three elderly people each, in aprons: on the left a tall one with a moustache, a round one with a headscarf, a small one with huge glasses, on the right a bearded one, one with a bun, one with a flat cap, on either side of a long linen curtain that runs down the middle of the cellar. They tap the wheels with little hammers, put an ear to them, sniff, chew, and look into the distance. Each side sees only the shadows of the other on the linen. They're serious, kind and good at it, and never the joke. What's funny is that the shadows do everything they do, and come to another conclusion.
- **The ribbons.** Moss green from the left jury, plum from the right.
- **The two dice.** One is baked into the wheel and shows when it's cut open: how good it is. The other is rolled by the jury on a wooden board.
- **The cellar hand.** A girl of about twelve with a cart, who carries the ones without a ribbon out of the picture. From section 2 on, she crosses the background now and then, and nobody mentions her until section 6.
- **The shot to remember** (section 6). The curtain drops, the lamp swings round, and behind the arch where the girl has been taking her cart all evening, there's a second vault, far bigger than the first: hundreds and hundreds of wheels without a ribbon, up to the roof. Here and there, one in thirteen, a tiny gold light glows inside a wheel.
- **Colours.** Gold only for the sixes, the best ones. White bars for shares. Red stays out, because a wheel without a ribbon isn't an error. No blue, because the river isn't in this video.

**One jury or two?** The curtain and the second jury belong to sections 4 and 5. In section 6 the second jury goes home before the cart rolls, because one in thirteen holds for the wheels that one jury has turned away.

**What the cellar gets wrong.** A paper isn't one number, and a cheese doesn't know what other cheeses it might lead to. Taste isn't only noise either. The voice says the first and the last.

---

## 1 · Two verdicts

*Two big wheels stand on the table on either side of an elderly juror with a hammer. A paper label drops onto the first: "This work is incremental and unlikely to have much impact". Corner: "reported by co-author Jeff Dean, 2019 (post seen in a search result)". Below it are three small marks, and two of them read "1".*

Here are two ideas that were judged when they were young. The first was in a paper from 2014, and as one of its authors tells it, two out of three referees went for: "This work is incremental and unlikely to have much impact." It was turned down.

*The camera moves to the second wheel, 2023, and its label drops: searching "plays a crucial role". Corner: "Zeng et al., December 2024".*

The second was about how machines could learn to reason. It had been the talk of the field since 2023, and a year later, researchers who wanted to rebuild OpenAI's reasoning model wrote that searching "plays a crucial role". So what do you think became of the two?

**[pause. Two hands take hold of each wheel.]**

*The first wheel goes over: thump. Branded underside: "distillation", with 7.10's kart and passenger seat pressed into the rind. Small, below: "2026: DeepSeek, NVIDIA, Xiaomi".*

The first was distillation, our teacher in the passenger seat, and today, several big labs use it to finish their models.

*The second goes over: "a judge for every step". A branching tree of steps on the board, and a hammer taps its way down it. Then a page beside both wheels: "distilling more powerful models into smaller ones yields excellent results", and the heading "4.2. Unsuccessful Attempts". Corner: "DeepSeek-R1, January 2025, first version, page 15".*

The second was to have a judge for every step of a solution, and to search through the steps the way a chess program does. A month later, DeepSeek reported on both of them, on the very same page. Distilling, it says, "yields excellent results", while the judge and the search are listed under "Unsuccessful Attempts", though they add that this doesn't mean it can't work.

*The camera draws back: the whole cellar, arches, hundreds of wheels, the girl with her cart in the far arch. **Title**.*

So how good is anyone at spotting a breakthrough?

## 2 · Two shelves

*A shelf, "turned away", with the distillation wheel on it, and the girl with her cart. Two more wheels roll in and turn over: "maps of words" (2013, corner: Tomas Mikolov, 2023) and "Shampoo" (2021, corner: Schaeffer et al., 2025), which gets a rosette: "won a contest, 2024".*

Once you start looking, you can fill a whole shelf with ideas that were turned away. According to one of its authors, it happened to the maps of words from Part One, and to a way of training networks that later won a contest for just that.

*The lower shelf, "celebrated": the step judge, then a wheel that turns over to "no more tokens", still smoking. On the beam: "not yet". Corner: "as of December 2026".*

And you can fill another with ideas that were celebrated and then faded, or haven't arrived yet. As far as I could find, no leading model reads plain letters instead of tokens.

*The step judge beside two white bars: a judge for the final answer 72%, a judge for every step 78%. Corner: "Lightman et al. 2023: maths problems, best of 1,860 tries".*

There were good reasons for the excitement, too. In a careful test, a judge for every step had beaten a judge for the final answer.

*The lamplight runs along both shelves, and at the end of each stands one more wheel, under a linen cloth. Then both juries at the table, and behind them the girl pushes her cart through the arch. "turned away = a good sign?"*

Looking at those two shelves, it's tempting to conclude that the experts can't taste a thing, and that being turned away is almost a good sign, and I'd like to test that.

## 3 · The printed line

*Two hands hold the label against the light, and a printed form comes through: "Impact Score. There are two choices." Two boxes, 2 and 1. Corners: "NIPS 2014, instructions for reviewers" and "our layout, their words".*

Let's start with that crushing sentence, because when I went looking for it, I found it somewhere I hadn't expected. It's in the instructions that every referee got that year. They were asked to rate the likely impact of each paper, they could give it a two or a one, and this is the printed explanation of a one. It even goes on: "even though it may be technically correct and well executed".

*Dozens of the same form, side by side. The distillation wheel comes forward between two of them, and two pencils tick the lower box. A strip slides in: "their reasons ... ?"*

So it looks as if nobody sat down and wrote that about distillation, and two people ticked a box that was there for every paper. They were asked for their reasons as well, but I couldn't find those. They still misjudged it, only less colourfully than the story has it.

*The tick alone, large. Then the cellar with both juries, and the curtain is drawn across the right-hand half, so that only shadows are left there.*

So one famous tick won't tell us how good the judges were. For that, you'd have to let the same thing be judged twice, by people who can't see each other.

## 4 · Twice

*A jury on each side of the curtain, the right one as shadows, and wheels rolling past both. "1 in 10, picked at random", then "166 papers". Corner: "Cortes & Lawrence, 2021, on the NIPS 2014 experiment".*

And somebody did, at that very same conference. Corinna Cortes and Neil Lawrence, who were in charge of the programme, picked a tenth of the papers at random and gave each one to two separate committees. A hundred and sixty-six went all the way through.

*All 166 wheels on the wall. Green ribbons on 43 of them, and those 43 come together on the left. A large question mark in plum.*

Each jury gave a ribbon to about a quarter of them. Now take the ones that got a ribbon on the left. How many of those do you think also got one on the right?

**[pause, four seconds]**

*Two dashed marks: "always agree", "pure chance". Plum ribbons land on 22 of the 43, and a white bar stops at "a half". The other 21 go dull.*

If they'd always agreed, it would've been all of them, and by pure chance, about a quarter. What they got was a half, so with the other committee in charge, half of the papers at that conference would have been different ones.

*A second bar beside the first: 2014, 2021, both at about a half. The mark for pure chance swells. Then two jurors, one from each side, with one wheel between them. Corner: "Cortes & Lawrence, 2021; Beygelzimer et al., 2023".*

They repeated it in 2021, with five times as many papers, and got about a half again. A lottery would give a quarter, so it isn't that, but it's a long way from agreement. How unsure does a judge have to be to get a result like this?

## 5 · Two dice

*The two juries with one big wheel between them. Its rind opens, and in the middle sits a die, baked in: a five. Then two more dice roll across the table, one for each jury. Tag, from here until "Seven years later" in section 6: "illustration".*

Here's the simplest jury that I can think of. Every cheese has a die baked into it, which says how good it really is, and both juries get to taste that same number. Then each jury rolls a die of its own, for its taste, its mood, and whatever it had for breakfast. They add up the two, and from nine upwards, there's a ribbon.

*Left, 5 + 4 = 9, a green ribbon. Right, 5 + 2 = 7, nothing. Then the five beside six faces, three of them framed in green. It turns into a six, which glows gold: four faces framed, two dull.*

This one's a five, so it needs a four or more from the jury, and it gets its ribbon half the time. A six is the best there is, and it only needs a three. But that still means that one time in three, the best cheese in the cellar gets sent home.

*166 wheels rain into four fields: 23, 23, 23, 97. Below them, the real ones: 21, 22, 22, 101.*

Now let's give our two juries a hundred and sixty-six of them. On average, of the ones with a ribbon on the left, exactly half get one on the right, and the rest falls out much as it did in 2014.

*A pair of scales: the wheel with its baked-in die on one side, the jury's own die on the other. "half substance", "half luck", then "shared by all referees", "one referee's own view" (corner: Cortes & Lawrence, 2021, section 4.1). Then two jurors who want different things: a new idea, solid tests.*

So a jury that's half substance and half luck is enough. Cortes and Lawrence found a similar mixture in the marks of single referees, though I wouldn't call the other half luck. A paper isn't one number, and two people can want different things from it for good reasons.

## 6 · The other vault

*The famous shelf in the lamplight: distillation, maps of words, Shampoo. Then a grey wheel with nothing but a label: "rejected". "a good sign?"*

But look what that means for our first shelf. If the best in our cellar are sent home one time in three, there'll always be a row of rejected geniuses, however honest the judges are. So now you hear that an idea was rejected, and that's all you know about it: is that a good sign?

*The right-hand jury leaves. A tray of six by six wheels, cut open, six of each goodness. The six sixes glow. Ten green ribbons, four of them on sixes. What's left flies onto the cart: 26, and two of them glow.*

Let's send one jury home, because a real paper usually gets only one, and take thirty-six cheeses, six of them sixes. The jury gives out ten ribbons, and four of those go to sixes. So two sixes are sent home, in a pile of twenty-six.

*She rolls the cart through the far arch, and this time the camera goes with her, into the dark. She sets down her lamp.*

Let's follow that pile. If I pick one of them, how likely is it to be a six?

**[pause, four seconds. Only the circle of her lamp, a few rinds, dust. The two that glow are at the edge of the light.]**

*The shot to remember. The lamp swings up, and a second vault opens, much larger than the first: hundreds of wheels up to the roof. Then the gold lights come on inside them, one in thirteen, and in between, ones and twos can be read on cut faces. "1 in 13", "before: 1 in 6", then the two as white bars.*

One in thirteen. Before the judging it was one in six, so being sent home has made it less than half as likely that this is one of the best.

*A few of the gold wheels come loose and rise onto the two shelves, where each gets its name. The dull ones stay behind without one.*

Nobody tells stories about the others, though. We only know that the maps of words were turned down because of what became of them, and I filled both of my shelves in the same way, afterwards, when I already knew the ending.

*Seven wheels with paper slips piling up on them: how often was each one cited? Then two clouds of dots: "got in", bunched together with no direction, and "turned down", a wide cloud that leans upwards. Tag: "sketch of the direction, not the data". Corner: "Cortes & Lawrence, 2021".*

Seven years later, Cortes and Lawrence also looked up how often the real papers had been cited. Among those that got in, a higher score told you next to nothing. Among those turned down, a lower score did tend to mean fewer citations. So the judges were a little better at telling what was weak, though the accepted ones all had similar marks, which makes that hard to see.

*The printed form comes back. A green pencil ticks 2, a plum one ticks 1.*

And that little box with the two and the one? The two committees often didn't agree on that, either.

## 7 · Turn them both over

*The two cloths come off, one after the other. Labels: "turned down, early 2024" and "the next transformer?", which is our wording.*

I've kept back two more, one from each shelf. This one was turned down by a conference early in 2024, and this one was celebrated, because people thought that it might replace the transformer, so let's turn them both over.

**[pause, two seconds. Both wheels go over together.]**

*On both undersides, the same brand: 10.7's suitcase, and "Mamba". The two wheels slide together and become one.*

It's the same cheese! This is Mamba, our suitcase from Part Ten, and it stood on both shelves within a few months.

*Four cards beside the wheel, two of them with a happy mark, and a label: "asked for missing tests". Corner: "ICLR 2024, one press report; reviews not seen by us".*

Two of its four referees had liked it a lot, according to one report, and the decision asked for tests that were missing.

*The wheel hangs over the copper kettle while the girl stirs. "underrated?", "overrated?" Beside it, a tower of 60 floors: 48 Mamba, 12 attention. On "melted", the wheel slides in and colours the kettle. Corner: "NVIDIA, Nemotron 3 Ultra, 2026".*

Whether it was underrated or overrated is hard to say, because in one of NVIDIA's large models of 2026, four of every five floors that look back at the text are Mamba, and the fifth is attention. So it didn't beat the transformer, and it didn't vanish either, but melted into it.

*The word map's wheel slides into the kettle, and both juries sit round it with long forks. "the first step of every language model". Tag: "our reading".*

The maps of words went the same way: every language model now begins with one, and hardly anybody mentions it. I suspect that this happens to a lot of good ideas, at least to those we get to hear about.

*A long scroll of an agent's steps runs past, dozens of them, with a single cross at the very end: "failed". "which step?" Then the step judge's wheel rolls along it. "Will it work this time?" Corner: "credit for each step: active research, 2026".*

And some have to wait for a problem that needs them. If an agent works for hours and only finds out at the very end that it failed, you'd love to know which step it was. So in 2026, people are trying step judges again, and nobody can say yet whether it'll work this time.

*The two wheels from the beginning with their old labels. The labels burn away, and the names on the undersides stay. Then the second vault with its gold lights, and the camera draws back: "How big was the pile?"*

So how good is anyone at spotting a breakthrough? Good enough to be worth asking, but not good enough for one verdict to settle it, whether it's crushing or full of hope. And when somebody tells you about the genius that everyone rejected, ask how big the pile was that they found it in.

*End card over the vault: "Next: Stochastic Parrots, Five Years On".*

Next time, it's a paper from 2021 that became famous for just two words. What did the rest of it say?

---

## For the video description

- **Look back:** in 7.5, which model lay under the thin golden slab? And in 10.7, what can't a suitcase do that notes can?
- **Pause and check, by hand:** two dice, a ribbon from nine upwards. A cheese of goodness 3, 4, 5 or 6 gets one in 1, 2, 3, 4 of 6 cases. So out of 36 cases, 1 + 2 + 3 + 4 = 10 get a ribbon from one jury. From both, it's 1 + 4 + 9 + 16 = 30 out of 216, and 10 out of 36 is 60 out of 216. So exactly half come back. Without a ribbon, there are 26 of 36 cases, and 2 of them are sixes: one in thirteen.
- **Try it:** take two dice of different colours, or run [`two_juries.py`](experiments/two_juries.py). Move the line from 9 to 11: now fewer get in. Do more or fewer of them come back? (Fewer: 5 in 18. A stricter jury is a more arbitrary one.)
- **Fine print on the experiment:** 1,678 papers were submitted, and 170 were drawn. Committee 1 accepted 43 and committee 2 accepted 44, with 22 in common. They disagreed on 43 of 166, 26 percent. With so few papers, the half is uncertain: the authors give a range from 38 to about 63 percent. A paper got in if either committee wanted it, so nobody lost out by taking part. In 2021, 882 papers were judged twice, the committees disagreed on 23 percent, and 50.6 percent of the accepted ones were turned down by the other side.
- **One referee or a whole jury?** The half and half that the authors found is for the marks of a single referee. In their own simulation, with three such referees for each paper, 62 percent would come back, which is still within the uncertainty. Our die stands for a whole jury, so it's a bit gloomier than theirs.
- **Two juries, one pile:** without a ribbon from one jury, one in thirteen is a six. Without a ribbon from either, it's 2 in 63.
- **What it doesn't show:** agreeing isn't the same as being right. Two committees that both counted the footnotes would agree perfectly. It's also only one conference and one field, and different views can be a good thing, because then the same kind of paper isn't always the one that's turned away.
- **Citations aren't quality.** They measure attention. For accepted papers, the link with the score was 0.05, which is no more than chance; for rejected ones, 0.22, which is weak. The mark for impact, the one with the two boxes, did a little better than the score for accepted papers, at 0.16, but between the two committees it only agreed at 0.27. Accepted papers all lie close together at the top, which makes any link harder to see.
- **Since then:** a study from November 2026 estimates from the public ratings of another conference, ICLR, that first-round reviews tell its papers apart less well each year, as their number has grown eightfold since 2023. In its simulation for 2027, fresh reviewers would pick 47 percent of the same papers.
- **Whose account?** That distillation and the first word2vec paper were turned down, we know from their authors, and about Shampoo from another paper. That's one side of the story, and we haven't seen the reviews. X doesn't let us open Jeff Dean's post, so we took its words from a search engine's copy. The sentence on the form matches it word for word, including the number 1. That the referees ticked it rather than wrote it is our conclusion. They were also asked to explain their mark, and we haven't found those comments.
- **Fine print on word2vec:** the paper that won an award in 2023 is the second one. The first was turned down for the main track of a new conference that took about 70 percent, says Tomas Mikolov.
- **Fine print on Shampoo:** the method is a way of choosing each training step. Its distributed version was turned down by ICLR 2021. In 2024, a version by a team at Meta won one of the two tracks of the first AlgoPerf contest.
- **Fine print on Mamba:** that two of four referees liked it a lot, and that the decision named missing tests, comes from one press report. We haven't seen the reviews. Mamba-3 came out in March 2026.
- **Fine print on DeepSeek's page:** the sentence about distilling is about a small model that learned from R1's written answers, without the teacher's other bars of 7.10. On the attempts, the authors add that this "does not imply that these approaches are incapable of developing effective reasoning models". OpenAI has never said how o1 was trained.
- **Reading letters:** there are open models without a tokeniser, such as Bolmo (December 2025) and Aleph Alpha's of March 2026, both with around seven billion weights. We found no leading model that works that way, as of 27 December 2026. That's not a verdict.
- **Read a page:** page 3 of Cortes and Lawrence, with the small table of 22, 22, 21 and 101.
- **Papers and sources:** Cortes & Lawrence 2021, [arXiv:2109.09774](https://arxiv.org/abs/2109.09774) · Beygelzimer et al. 2023, [arXiv:2306.03262](https://arxiv.org/abs/2306.03262) · [NIPS 2014, reviewer instructions](https://nips.cc/Conferences/2014/PaperInformation/ReviewerInstructions) · Hinton, Vinyals & Dean 2015, [arXiv:1503.02531](https://arxiv.org/abs/1503.02531) · Lightman et al. 2023, [arXiv:2305.20050](https://arxiv.org/abs/2305.20050) · Zeng et al. 2024, [arXiv:2412.14135](https://arxiv.org/abs/2412.14135) · DeepSeek-AI 2025, [arXiv:2501.12948v1](https://arxiv.org/abs/2501.12948v1) · Schaeffer et al. 2025, [arXiv:2506.19882](https://arxiv.org/abs/2506.19882) · Gu & Dao 2023, [arXiv:2312.00752](https://arxiv.org/abs/2312.00752) · NVIDIA 2026, [arXiv:2606.15007](https://arxiv.org/abs/2606.15007) · Zhang 2026, [arXiv:2604.09459](https://arxiv.org/abs/2604.09459) · Arbuzov et al. 2026, [arXiv:2611.40199](https://arxiv.org/abs/2611.40199)

## Notes for the recording

- "Cortes" is spoken cor-TEZ. "Referees" and "jury" are used for people, "committee" for the real ones.
