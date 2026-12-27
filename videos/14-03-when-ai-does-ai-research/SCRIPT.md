# 14.3 · When AI Does AI Research

- **Draft 2, after the audit and the review.** Narration is plain text, word for word as in `scenes/*.txt` (there, METR is spelled "Meter", because the voice should say it as a word). *Italics* describe the picture. **[pause]** means real silence.
- As of 27 December 2026. Dated names and numbers sit on labels wherever possible, and sections 5 to 7 hold nearly all of them, so a new edition only has to swap those.
- We ran no model and trained none. The kites follow one equation, worked out by [`experiments/three_kites.py`](experiments/three_kites.py) and stored in [`data/three_kites.json`](data/three_kites.json). They carry the tag "illustration". The dots and four curves in section 5 are read off a figure in Jones et al. ([`data/aeci_paths.json`](data/aeci_paths.json)). Everything is sourced in [`FACTS.md`](FACTS.md).

- **The thread.** A language model in a search loop does with 48 multiplications what had taken 49 for half a century, and the same loop then shortens the training of the very model inside it. If a tool can improve itself, where does that lead? Three kites follow one equation with one number changed: one tires, one climbs steadily, one is gone after ten minutes. It hangs on that number, and on whether there's something that can't be hurried.
- **The aha.** After ten minutes, the three kites are worlds apart. Then we go back to minute three and ask which is which, and nobody can say. Real dots then do the same: four curves fit them about equally well, two run off to infinity, two settle down. The second aha is smaller: a two-minute knot in the string tames the runaway, and a stronger wind only gives it a head start.
- **The place.** A stubble field at frosty daybreak, from lamplight to full sun. The horizon is very low and the sky fills three quarters of the frame: plum and rose at first, then apricot, then pale lemon. Silver stubble, long shadows, breath in the air, round frosted bales, one for every minute. Beside the field, a kite-maker's barn with a workbench, a lamp and an iced-up window.

**Objects that run through the video**

- **The patchwork.** Sixty-four squares of coloured paper on a barn wall, one for each multiplication. The last one to go, **the forty-ninth square**, is gold. It's sewn into the kites, and it comes home at the end.
- **The three kites.** Told apart by shape as well as colour: a moss-green arch (power one half), a cream diamond (power one), a wide charcoal wing with two tails (power two). Height is how good the tool is, along the field is time, and each kite leaves a ribbon. **The ribbon is the curve.**
- **The plank.** Ten minutes long, on the ground under the bales. The doublings are laid on it end to end and never reach ten.
- **The dial.** On a post in the field, 0 to 2. It sets how strongly the wind grows with height.
- **The knot.** String comes in lengths. She ties the next one on, and the kite has to wait.
- **The shot to remember** (section 3). The charcoal ribbon turns to gold and stands up out of the frame over the tenth bale as the sun comes up, six seconds with music.
- **Colours.** Gold only for the forty-ninth square, the runaway and light. No red, because nothing here is an error. No probabilities, so no white bars. No blue.

**What the kites get wrong.** How good an AI is can't be put into one height. Real wind does grow with height by a power law, but the power is about one seventh, so no real kite runs away. And wind just blows, while people decide how fast to build AI. The voice says the last one, the others are in the description.

---

## 1 · Forty-nine

*In half a second: the patchwork fills the right half of a lamplit barn wall. On the left, two slates of sixteen numbers, and under them, large, "64 multiplications". Squares light up in a wave. At "forty-nine", the outer row and column fly off, 7 × 7 stay. The year on the slip runs from 1969 to 2025 while leaves and snow blow past.*

If you multiply two grids of sixteen numbers in the ordinary way, it takes sixty-four multiplications. In 1969, Volker Strassen published a trick that brings it down to forty-nine, and for half a century, nobody found a better one of its kind.

*The forty-ninth square turns gold and comes loose: "48", "2025 complex numbers". Then it sails over the field at first light, and a child runs after it.*

Then, in 2025, a language model working inside a search loop found one with forty-eight, for what are called complex numbers. It wasn't quite the first, and I'll come back to that.

*A wall of number grids, lit in waves, which is what a language model computes all day. The gold square drops into it. Then the field, three children, three kites, and the title in the sky.*

One multiplication doesn't sound like much. But a language model spends most of its time multiplying grids of numbers, so here was a tool that had improved the very thing it's made of. What happens if it goes on doing that?

## 2 · The loop

*The workbench. A pencil changes two lines of a pattern, the program. The new kite hangs before a bellows, a pointer swings, good ones go on the hooks. "propose", "test", "keep". A light carries the kept ones back to the pattern.*

The model didn't work that out in its head. It was given a program that searches for such recipes, and it suggested changes to the code. A computer ran each version and gave it a score, the best ones were kept, and the model got to see them before it tried again.

*The wooden tiles 3, 5 and 7 from 5.4 and the calculator with the lamp. Then: "the program changes", "the model stays the same".*

It's the loop we had with the three, the five and the seven: sample, check, keep. Only here, it's the program that gets better, and the model stays as it was.

*Up in the rafters, the lamplight reaches a dusty old kite with a cobweb. Its tag: "48 · Igor Kaporin, Moscow · published 2024". Then the loop turns round one pattern after another.*

And the one who got there first was a researcher in Moscow, Igor Kaporin. He'd published a forty-eight the year before, without any language model. So what's new isn't so much the record as the fact that you can point the same loop at something else.

*The pattern is now that of the bellows itself. A tape of a hundred pieces loses its last one: "training Gemini, 1% shorter". Corner: the maker's own figure.*

At Google, they pointed it at the software that trains Gemini, which is the model inside the loop. It found a change that made the training about one percent shorter.

*A barn with a door, through it the next barn, and the next. In each one, the kite-maker has a slightly better kite. The camera goes through.*

That only made it cheaper to train. But suppose that such savings go into a better model, and that model finds the next one, and so on. Where does that lead?

## 3 · Three kites

*The field, one child, one kite. A pole: "how good the tool is". A sign: "time". Bales 1 to 10. The wind streaks are short near the ground and long up high.*

Let's go out into a field and fly some kites. The height of a kite is how good the tool is, and as we walk to the right, time goes by. Down here in the stubble there's hardly any wind, but the higher you go, the harder it blows.

So a high kite climbs faster, just as a better tool should help you to build the next one.

*Blackberries on a frosty hedge. The low ones go into the basket, a hand stretches for the next. Then, in the sky: "speed of the climb = height ^ power".*

But something pulls the other way, because the easy ideas get picked first, and what's left is harder to reach. So I'll put both into one number, and say that the speed of the climb is the height, raised to some power.

*Each kite twice, at one height and at double that, with arrows to scale: 2 ×, 1.4 ×, 4 ×. Then three children, ready to go.*

If the power is one, a kite at twice the height climbs twice as fast. The green one gets a power of a half, so at twice the height, it's only about one point four times as fast. And the dark one gets a two, which makes it four times as fast. What do you think they'll do?

**[pause, four seconds. The kites tug at their strings.]**

*They set off, the ribbons almost one. Lines at "start, 2, 4, 8". On the plank: 5, 2½, 1¼.*

For the first few minutes, there isn't much to see. After five, the dark kite has doubled its height. To double it again, it has twice as far to go, but it's now four times as fast, so this time it takes only two and a half minutes. The next doubling takes half of that, and then half again.

*Close to the end of the plank. The camera goes nearer and nearer, and what's left always looks the same.*

And if you lay all of those end to end, as many as you like, you never get past ten minutes.

**[six seconds of music: the ribbon turns to gold and stands up out of the frame.]**

*The shot to remember comes first, six seconds with music. Then "∞".*

So at minute ten, the equation has this kite infinitely high. No kite does that, of course, so something else has to step in before then.

*Half an hour of field. Along the cream ribbon: 7 min, 7 min, 7 min, 7 min. Along the green one: 8 min, 12 min.*

The pale one has twice as far to go at twice the speed, so every doubling takes the same seven minutes, and that's exponential growth. And the green one keeps climbing too, but each doubling takes it longer than the last.

## 4 · The dial

*A child at the dial. One ribbon swings through all the shapes and leaves a faint trace at a half, one, one and a half and two. "gone at minute 100", "minute 20", "minute 10".*

So it all depends on whether twice as good means more than twice as fast. Let me turn that power up slowly, from a half. As soon as we're past one, even by a hair, there's a minute somewhere out there at which the kite is gone.

*The three ribbons: "slow down", "carry on", "explode". A slip: "what one equation does, not a forecast".*

This isn't a forecast, only what one line of mathematics does. But when people argue whether AI will slow down, carry on or explode, I think it's largely this one number they disagree about.

*Minute 3, close by. Shapes and colours fade into three equal paper kites, swaying in the gusts.*

So which of the three is AI? Let's go back to minute three, take away the shapes and the colours, and let the wind be a little gusty. Which kite is which?

**[pause, four seconds. The paper kites change places more than once.]**

*Shapes and colours come back. The ribbons run on to minute ten, worlds apart, and back to three. Then two blocks on one line: "the gusts", tall, "the difference", low.*

With gusts like these, and only the height to go by, I couldn't tell you either. They'll end up worlds apart, but at this point, the gusts are larger than the difference.

## 5 · Minute three

*Close to the barn window, a telescope, a kite outside whose ribbon has a kink. Slips: "11 weeks with Anthropic's internal data", "this film was made with help from Claude", "about 2 × as fast", "compared with: 1.9 × its own past, 1.4 × everyone's past", "mostly from using AI: 'we guess'".*

And that's the trouble with the real measurements. In 2026, the research group METR spent eleven weeks going through internal data at Anthropic, whose model helps me make these videos. They think that on well-defined tasks, its models now improve about twice as fast as they used to, and they guess that most of the extra speed comes from using AI.

*A sheet that is blacked out line by line, one sentence left: METR's own about the redactions. Then two slips: "Anthropic, August: less than 2 ×", "METR, November: 'understates' it".*

But Anthropic blacked out most of what they'd found most informative, so we have to take their word for it. And METR says that Anthropic's own report in August made the speed-up sound smaller than it was.

*The three ribbons, each with a post where its speed has doubled: minute 3, 7, 20. Then a kite gets one shove and goes on at its old slope.*

So are we holding the dark kite? Every one of them doubles its speed sooner or later, the dark one at minute three, the pale one at seven, the green one at twenty. So twice as fast tells you little, unless you know how far along you are.

It could also have been one good gust. METR thinks that's become less likely, but it isn't ruled out.

*Real data over the field: 18 dots, 2024 to 2026, seen close by, and four curves that begin as one.*

In December, economists at Anthropic asked which paths would fit. These dots are its models so far, and here are four curves that go through them about equally well. Where do you think they go from here?

**[pause, three seconds, a question mark in the sky.]**

*The camera draws back as the curves run on. Two leave the frame: "infinite: May 2028", "infinite: July 2029". Two go on almost straight. "assumed: 0.1, 0.25, 0.5, 1".*

Two of them run off to infinity, within three years. The other two settle down to a steady climb. What tells them apart is a number that the economists had to assume, because the dots can't settle it.

## 6 · The knot

*Three patterns, three brass hands writing: "written by AI: nearly all of it". Then a hundred coins, "100 × spending on AI", nine kites, "9 × finished work", and a dial that can't settle, "? progress".*

But surely it must run away, if AI writes nearly all of the code at Anthropic by now? By their own count, spending on AI agents grew about a hundredfold between January and October, and finished work about ninefold. And even finished work isn't progress. Anthropic itself says it's unsure how much all this speeds things up.

*The quotation in large letters on the lamplit barn wall, kites on their hooks at both edges.*

As somebody there told METR, they were "now only bottlenecked on ideas and compute, no longer bottlenecked on code".

*The charcoal kite at double its height, the string has run out. Close by: two hands tie on the next length, and a clock runs through two minutes. "waiting for an experiment".*

So let's give our runaway kite a bottleneck. Suppose that the string comes in lengths, and every time the height has doubled, she has to stop and tie on another one. That's the waiting, for an experiment to finish, say, and it takes two minutes, no matter how hard it blows. What will the dark kite do now?

**[pause, three seconds. The kite tugs, the string stays as it is.]**

*A ladder in the sky, each rung doubled. The ribbon becomes a staircase, climb, knot, shorter climb, knot. The old gold mast fades behind it.*

The climbs still get shorter and shorter, but the knots don't. So from now on, no doubling can take less than two minutes, and the runaway ends up doubling at a steady pace, like the pale one, only faster.

*The bellows on the field: "wind × 10". A second staircase, above the first: it starts steeper, then every step is "2 min" long as well. The children wait, the clock runs.*

And if I make the wind ten times as strong, it gets a head start, but after that, each doubling still takes about two minutes. That's what faster code does for you while you're waiting for an experiment, or for somebody to decide which idea is worth one.

## 7 · Who holds the string?

*Four kites from four makers, two knots: "counted one way: it slips", "counted another: it holds". Then two sheets of the same size: "no convincing bottleneck, next 12 months", "'significant risk' of more speed-up, coming year". Under both: "and it may have missed one".*

Nobody knows how tight those knots really are. Two economists looked at figures from four labs, and depending on how they counted, clever work could stand in for computing power, or not at all.

METR found no convincing bottleneck for the next year, and sees a significant risk that things could speed up even more. But it also says that it may have missed one.

*A wall full of kites. Half of them glow: "AI does most of it: about half". Then a hand on every string: "normally without people: none". Five kites, each with a picture of a person.*

So has the loop closed? By the labs' own accounts, not yet. In about half of Anthropic's research work, AI already does most of the task, but no kind of work normally runs without people. And when OpenAI asked some of its researchers where the best ideas behind two new models had come from, they nearly always named a person.

*Two hands at a reel, letting the string out.*

There's something that my kites get wrong, though. Wind just blows, but here, people decide how fast to let the string out.

*The three ribbons once more, to minute ten. "the power", "the knots". Then back to minute three, where they are one.*

So what happens when a tool starts improving itself? At one company at least, the climb seems to have got steeper. Whether it runs away or settles down hangs on that one power, and on how long the knots take, and nobody can read off either yet, because near the start, all three look the same.

*The kite-maker's hand puts the gold square back into the gap. A tick. Then the workbench out in full sun, with a flask, a proof and a robot's hand. End card: "Next: Proofs, Molecules, Robots".*

With the forty-eight, at least, a computer could check every attempt on the spot, so there was no knot to tie. But what has AI achieved out there, where checking may take years?

---

## For the video description

- **Look back:** in 5.4, what did the loop throw away? And in 11.7, why couldn't five lanterns tell a week from a year?
- **Pause and check:** at power two, the kite climbs at a tenth of its height squared. How fast is it at height 1, and at height 2? (0.1 and 0.4 per minute, so four times as fast.) And why is one the tipping point? (Each doubling is twice as far as the last. If the speed has more than doubled, it takes less time than the last one, and the times add up to something finite.)
- **Try it:** run [`three_kites.py`](experiments/three_kites.py). Change the power, the length of the knot and the strength of the wind, one at a time. Which matters most after five minutes, and which after thirty? (With knots, ten times the wind puts the kite at 8 instead of 2 after five minutes. After that, both take about two minutes per doubling.)
- **Fine print on the kites:** speed = 0.1 × height to the power p, all starting at height 1. At minute 3, they're at 1.32, 1.35 and 1.43. At minute 9, they're at 2.1, 2.5 and 10. A power of 1.1 also runs away, but only at minute 100. With the knots, the dark kite is at 4 at minute ten, and from then on, doublings take 3.25, 2.6, 2.3 minutes and so on, towards two. Real wind over open land does grow with height by such a rule, with a power of about one seventh, so your kite is safe.
- **It depends on how you measure "good".** Rescale the pole, say by marking the square of the height, and the power changes. So "above one or below one" only means something once you've said what you're measuring.
- **Twice as fast.** Each kite climbs at twice its first speed at some point: the dark one at minute 2.9, the pale one at 6.9, the green one at 20. At minute 3, their speeds are 2.04, 1.35 and 1.15 times the start. So their speeds differ much more than their heights, but only somebody who knows the starting speed and the minute can use that.
- **How that fits the research:** economists ask how fast ideas get harder to find, and how much better AI speeds up the finding. They usually write the balance as a ratio, and it has the same tipping point at one as our power. A detailed estimate from 2025 (Davidson and Houlden) puts it anywhere between 0.4 and 3.6, with a middle value of 1.2, and says not to trust the numbers much. For computer chess, where the data are best, Epoch AI got about 0.8.
- **The knot is a cartoon.** The research asks how well thinking can replace experiments and computing power. A fixed waiting time is the harshest answer.
- **Fine print on 48:** it counts multiplications between the two grids, not additions, and it needn't be faster on a real computer. "Nested" means that each number can itself be a grid, so the saving piles up for large ones. AlphaEvolve's recipe uses complex numbers. In June 2025, Dumas, Pernet and Sedoglavic turned it into one with ordinary fractions. For arithmetic with only 0 and 1, AlphaTensor had found 47 in 2022. If a times b may be swapped for b times a, 46 are enough, but such recipes can't be nested. Igor Kaporin's 48 appeared in a Russian journal in 2024. It's a numerical solution, accurate to about fifteen digits. The AlphaEvolve paper doesn't mention it, and Dumas and his colleagues do. As of 27 December 2026, we found nothing below 48 for complex numbers or fractions, and Epoch AI lists 47 as an open problem.
- **One percent:** the change made one important routine 23 percent faster. The paper calls the gains "moderate" and says that one turn of this loop takes months.
- **Whose numbers?** The figures on spending (a hundredfold) and finished work (ninefold) are Anthropic's own, partly gathered and rated by its own model, Claude. "About twice as fast" is the judgement of most of the METR staff on the project, who wouldn't be surprised by 1.3 or 3. It compares the time since October 2025 with the time before. Against Anthropic's own past, METR has 1.9 times (1.5 to 2.8), against everyone's past 1.4 times, and it leaves open which is nearer the truth. Anthropic's own update in December has 2.17 (1.74 to 2.67). METR spent eleven weeks going through Anthropic's internal data, took no payment, and Anthropic had the right to black out what it wanted. OpenAI reports 9 points in 2025 and 22 in 2026 on an index of its own.
- **These voices aren't independent of each other.** Tom Cunningham is one of the authors of METR's report and leads the July paper on the economics of self-improvement. Parker Whitfill co-wrote both. The study on whether clever work can replace computing power is by him and Cheryl Wu, who is on the July paper too.
- **What the July paper says:** by a "rough back-of-the-envelope calculation", the feedback wasn't yet strong enough to keep itself going, though it seemed to be growing.
- **Where the four curves come from:** we read them off Figure 5 in Jones et al. (page 14). The line through the older dots is ours. The number they had to assume is how well more research effort turns into progress. With 0.1 or 0.25 their curve runs off to infinity, in May 2028 or July 2029, with 0.5 or 1 it settles down.
- **What Anthropic's economists expect:** in all their scenarios, progress is faster over the next two years than in 2026, if nobody slows it down. They think it more likely than not that by the end of 2028, AI will be far better than the best people at most mental work. They call that a subjective guess. In July, the other team didn't rule out a self-sustaining climb in the near future either.
- **Slowing down:** in December 2026, Anthropic said that it had delayed its next large training run by at least six weeks, for safety reasons, and that it now sees the risk from automated AI research as "uncertain" and no longer as "low".
- **Who made this:** one of Anthropic's models helped to make this video, and Anthropic is one of its main sources.
- **Read a page:** the "Limitations" in METR's report, where it says how it could be wrong in either direction.
- **Papers and sources:** Novikov et al. 2025, *AlphaEvolve*, [arXiv:2506.13131](https://arxiv.org/abs/2506.13131) · Kaporin 2024, [doi:10.1134/S0965542524701021](https://doi.org/10.1134/S0965542524701021) · Dumas, Pernet & Sedoglavic 2025, [arXiv:2506.13242](https://arxiv.org/abs/2506.13242) · METR 2026, [*Independent Assessment of AI R&D Acceleration at Anthropic*](https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/) · Cunningham et al. 2026, [*The Economics of Recursive Self-Improvement*](https://elasticity.institute/rsi-paper.pdf) · Jones et al. 2026, [*Recursive Self-Improvement and the Pace of AI Progress*](https://www.anthropic.com/research/acceleration-in-ai-capabilities) · Anthropic 2026, [*How AI is changing AI research*](https://www.anthropic.com/research/ai-changing-ai-research) · OpenAI 2026, [*Research acceleration: The jagged frontier*](https://openai.com/index/research-acceleration-jagged-frontier/) · Whitfill & Wu 2025, [arXiv:2507.23181](https://arxiv.org/abs/2507.23181)

## Notes for the recording

- "METR" is spoken as one word, "meter". "Kaporin" is stressed on the second syllable, ka-POR-in. "Strassen" has a short a.
- The voice says "for what are called complex numbers" and that this wasn't quite the first. It never calls the 2025 recipe the first.
- Voice: Voxtral, one take. The paragraphs with METR were spoken once more, because the first take spelled it out in two places.
