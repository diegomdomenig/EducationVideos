# 14.1 · What Actually Made Models Better?

- **Draft 2, after the audit, as recorded.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- **Dated 27 December 2026.** Paragraphs marked **[ages]** name models, dates or states of knowledge and can be swapped one by one, voice line and picture together. The rest of the film doesn't depend on them.
- We ran no model and trained none. The heights on the wall are Epoch AI's public index (CC BY 4.0), the places along it are OpenAI's own figures for its own code, on OpenAI's own scale, not the bits used elsewhere in the series ([`data/wall.json`](data/wall.json)). How full a jar is, is our judgement, and says so whenever a jar is on screen. The plums of section 6 are our own example ([`experiments/garden.py`](experiments/garden.py)). Everything is sourced in [`FACTS.md`](FACTS.md).

- **The thread.** Three models by one maker are almost equally good at guessing the next piece of text, and very far apart on tests, while a fourth guesses better and lands below two of them. So one number isn't enough, and we go through five suspects, filling a jar for each with how sure we are that it helps. The jars look fine, until a lamp falls on a second row behind them, "how much?", and it's nearly empty. Part of that is secrecy. But a small sum with plums shows that even with all the facts, the answer depends on the rule you count by, because soil and care make each other worth more. In language models, that has only been seen in small ones, and the voice says so right there.

- **The place.** An old walled kitchen garden. A long wall of old brick in many colours, with sky and a hedge above it, a green gate on the left and a greenhouse on the right. Apple trees are tied flat to its wires, with a few blossoms still on them, and cabbages and lavender grow in the bed. There's also a shed with a bench and a window, the inside of the greenhouse, and a lawn. A gardener in a straw hat and a green apron, a tortoise, and two butterflies. **The light goes through one day:** cool morning in 1 and 2, noon in 3 and 4, honey evening from the pots of 4 through 5, dusk and lamplight for the empty shelf, morning again for the plums, honey in 7 and dusk in 8.

**Objects that run through the video**

- **The wall is the map.** Along it: less surprise. Up it: better tests. An apple is always a model. In the close view the four apples of the opening and their names can all be read at once.
- **Two arms on one stem** for GPT-4o and o1, which are one point on OpenAI's chart. o3 has its own young tree close beside it.
- **The jars**, one for each suspect: pretraining (trowel), architecture (trellis), practice (shears), distillation (a cutting in a pot), thinking (ladder).
- **The crates of plums, the shot to remember** (section 6). Two wide and three high, ten plums in each. Sideways soil, upwards care. Two of the six are gold, because they'd be missing without either.
- **The tortoise** goes along the wall in the real steps of OpenAI's chart, including the one backwards.
- **Colours.** Old brick, leaf green, apple red, plum, and the green of shed and greenhouse. Gold for what surprises and for the way a step went. Red only for a prediction that turns out wrong.

**What the garden gets wrong.** A real tree grows by itself, and each apple here is a separate model. Pretraining and what follows also aren't always neatly apart. The ladder counts as upwards on this wall, although nobody touches the tree.

---

## 1 · Four apples

*The whole garden on a cool morning, gate, wall and greenhouse. Then we go in close, to a tree that carries two apples, a young tree beside it with a third, the gardener, and a tortoise setting off. An arrow grows up the wall, "better tests", then one along the bed, "less surprise".*

**[ages]** Every apple on this wall is a language model by OpenAI, and the higher it hangs, the better it did on a large bundle of tests. Where it's planted tells us something else. OpenAI keeps some of its own code out of the training, and the further to the right a model stands, the less that code surprised it.

*Labels: "GPT-4o", "o1", "o3". Corner: "places: OpenAI, on its own code · heights: Epoch AI". Dots at the feet, "0.904 · 0.904 · 0.902", and a gold arrow from the lowest apple to the highest.*

**[ages]** Here are three of them, and they're planted in almost the same spot. If you only asked how surprised they are, you could hardly tell them apart, and yet there's a long way from the lowest to the highest.

*In darker soil on the right, a stem without an apple, "GPT-4.5", "0.876". A gold ring with a question mark wanders up and down above it.*

**[ages]** The fourth one, GPT-4.5, has better soil than any of them. How high would you expect it to hang?

**[pause, four seconds. The ring wanders up and down the wall.]**

*The apple swells inside the ring, above GPT-4o, below o1 and well below o3. The light goes, and the title comes up on the wall.*

**[ages]** It's higher than the first one, but below the other two. We've spent most of this series bringing that surprise down, and here's a model that did it better and still lost. So what have the other two got?

## 2 · Soil and gardener

*o1, o3 and the gardener step back, and GPT-4o and GPT-4.5 are left. Scraps of text fall into the bed, "Once upon a …", "for i in range( …": "pre-training: guess what comes next". GPT-4.5 rises a little, with a gold arrow.*

**[ages]** One number clearly isn't enough, so let's take two directions. Along the wall it's the soil, which stands for pretraining, where a model reads an enormous amount of text and learns to guess what comes next. Better soil lifts a tree a little as well, and that's what you see with GPT-4.5.

*The gardener steps in, "the gardener: everything afterwards". A ring round the stem, "one point on OpenAI's chart", and the second arm grows to o1. Then o3's own tree, a finger's width away, and the arrow all the way up.*

**[ages]** The other direction is mostly the gardener, and by that I mean everything that's done with a model afterwards. On OpenAI's chart, GPT-4o and o1 are a single point, so I've let them grow from one stem. o3 has its own, a finger's width away, and from the first to the last, it's nearly all upwards.

*In the shed, the gardener pots a plant. A sheet: "Jared Kaplan, Anthropic, 4 December 2026", with 127, 137, 142.5 and 149. "One of Anthropic's models helps make this series." A second sheet, just as large: "Epoch AI's index, table of 27 December 2026", with 128.6, 136.7, 141.0 and 146.9.*

**[ages]** And who measured all this? The comparison comes from Jared Kaplan at Anthropic, who used his own company's index, and one of Anthropic's models helps me make this series. So I looked for somebody else's numbers, and the heights on my wall are from Epoch AI, a research group with a public index.

*In the greenhouse, eight apples on two wires, "Anthropic's index" and "Epoch's index", with a string from each model to itself. No strings cross. "bars: Epoch's uncertainty", and none touches another. "a check on the sums, not a second opinion".*

**[ages]** The four come in the same order there. But Anthropic's index is modelled on Epoch's, so that's a check on the sums, not a second opinion.

*The gardener waters the cabbages. Two sheets of the same size, side by side: "Jakub Pachocki, OpenAI, 22 November 2026" and "Jared Kaplan, Anthropic, 4 December 2026", both "in our words". Then the wall again with both arrows.*

**[ages]** It's also part of an argument. OpenAI's chief scientist had proposed that AI labs agree on common limits, based on surprise and other measurements, because he expects tests to wear out sooner than surprise. Kaplan answered that surprise misses most of what the gardener does. They're both asking how you'd measure a limit, and I'd like to keep both directions.

## 3 · Is the soil used up?

*The bench. Five jars with their tools, a little plum jam swaying in each. "how full: our judgement".*

There are five suspects, and each gets a jar, which I'll fill as far as I'm convinced that it really makes models better.

*In the greenhouse, a sheet with the quotation, "Ilya Sutskever, December 2024". The gardener listens with a trowel. A yellow strip is stuck below it, "Pre-training is over.", and she stops smiling.*

The first is the soil itself. At the end of 2024, Ilya Sutskever, who helped to found OpenAI, said that pretraining as we know it would end, because there's only one internet. What went round afterwards was a shorter version, that pretraining is over.

*The bed from close by. The tortoise walks from peg to peg, one for every point on OpenAI's chart, with model and month in the corner. GPT-3.5 to GPT-4 is one long stride. In April 2025 it turns round and walks back a little. Then GPT-5 grows left of GPT-4.5 and higher.*

**[ages]** And for a while, it looked like it. From GPT-3.5 to GPT-4, OpenAI took one long stride along this wall, and after that, for nearly three years, only small ones. Once, it even went backwards. GPT-5 stood in poorer soil than GPT-4.5, and it still hung much higher.

*The view opens to the whole garden, and the tortoise trots through 2026 to "GPT-6.2 Astra". Beyond it stands a stake: "0.732 · not released".*

**[ages]** But in 2026, it got going again, and several times as fast as before. So whatever was over, it wasn't this.

*Back in the shed. The first jar, large, fills to four fifths, "level: our judgement". Three notes slide in, then a sheet: "METR, 24 November 2026: METR does not have a consensus view on this."*

**[ages]** I wouldn't fill the jar to the brim, though. This is measured on OpenAI's own code, and some of that may have leaked into the training. The test scores of 2026 didn't speed up to match, either, and METR, a group that looked into it, says its own people don't agree on what that means.

## 4 · Trellis, shears, cutting

*A trellis builds itself, and a tree grows over it. A tag, "cost to run", shrinks. The jar fills to the middle. "often tested by the lab that invented it".*

The second suspect is the trellis, the architecture. We've rebuilt most of it in Part Ten, and a lot of that made models cheaper to run, which leaves more for everything else. Whether a trellis also lifts a model by itself is harder to say, because the tests usually come from the lab that invented it.

*The gardener with the shears, and gold coins falling. Then, in the greenhouse, four thick shoots. At "end of 2024" three bend upwards, "maths and programming", and the fourth doesn't, "five tries, no tools". Shears and ladder drop into the same bright strip: "Which of the two?" Tag: "Epoch AI, April 2026 · illustration".*

**[ages]** The third is the shears, practice with rewards. Epoch looked at the time around the end of 2024, when it came into heavy use, and saw progress speed up on three of its four measures. All three lean on maths and programming, where a computer can check the answer. But longer thinking arrived in the same few months, so Epoch can't tell which of the two did it, and neither can I.

*Evening light. Four pots. Leaves fly over from a large tree, and each pot bears one small apple. The jar fills to three fifths. "more than its parents? little published".*

**[ages]** The fourth is the cutting, or distillation, where one model learns from another. It's a wonderful way to spread what a large tree can do into small pots. But in what's been published, I haven't found much to show that it adds anything the parents didn't have.

## 5 · The ladder

*A large plum tree with a ladder. With every rung the gardener climbs, the crate gets fuller, and the next cost bar is taller. "illustration". Then the ladder stands at the wall, beside the arrow from GPT-4o to o3: "counts as upwards".*

And the last one is a ladder, which stands for time to think, and for tools. The tree stays exactly as it was, and you still come down with more plums, though every rung costs you more than the one before. On my wall, that counts as upwards, too.

*Two sheets. "Toby Ord, October 2025": 82, 63 and 92% for the ladder on three tests. "Ho & Berg, Epoch AI, 2025, counted in computing power": about half. "one pair of Anthropic's models, two ways of counting".*

**[ages]** So how much is the ladder, and how much is the gardener? The philosopher Toby Ord tried to work it out for one pair of Anthropic's models, and gave most of it to the ladder. Two researchers at Epoch had taken the same pair, counted in another way, and made it about half.

*Ladder and shears, tied together by a rope, with a crate of plums between them. "Whose plums?"*

They're hard to pull apart, because a model only gets much out of long thinking once it's practised it. So whose plums are those?

*The five jars at dusk, rather full.*

Still, I'd say that's a good shelf. All five do seem to help. But is that what we wanted to know?

**[pause, three seconds. The jars sink away, and a second shelf appears behind them.]**

*A lamp comes in from the right. Five jars, empty, and in the last a thin smear. "how much?"*

We asked what made models better, and that means how much each of these has done. That's the row at the back, and there's next to nothing in it.

## 6 · Whose plums?

*Twenty-two paper tags on two strings, a question mark on each. "leaders of Epoch's index · Our World in Data, Dec 2026". "0 of 22: computing power, published by the maker".*

**[ages]** As of December 2026, I've found no public breakdown of the recent gains. In fact, of the twenty-two models that had led Epoch's index since GPT-4, not one came with its maker's figure for the computing power, and that's about the simplest thing you could ask for.

*The empty row in full lamplight. "Would they fill up?"*

But suppose they told us everything. Would those jars fill up?

*A plum tree, one crate, "10". Soil: a second crate beside it, "20". Care: two more on top of the first, "30". Both: six crates, "60". "How many are down to the soil?" Tag: "our own example".*

Here's a plum tree that gives ten plums. Better soil would double the crop, and better care would triple it, so with both of them it's sixty. We know all there is to know about this garden. So how many of the fifty extra plums are down to the soil?

**[pause, five seconds.]**

*The crates on the lawn, still "our own example". Left, "soil first": the second crate gets a gold outline, "soil brought 10". Right, "care first": the whole right-hand column, "soil brought 30". Both halves end in the same six crates.*

If the soil comes first, ten becomes twenty, so it's brought ten. But if the care comes first, there are thirty already. Then the soil doubles those, and it's brought thirty.

***The shot to remember.** The six crates fill the frame from top to bottom, "×2 soil", "×3 care". The two in the upper right corner turn gold: "20 need both". Held for eight seconds.*

It's the same garden, with the same sixty plums. The difference is the twenty in the corner, which wouldn't be there without the soil, and wouldn't be there without the care. They belong to both.

*The same crates, smaller, and the soil's share under three rules: soil first 20%, half each 40%, soil last 60%. "same models, counted differently".*

You can agree on a rule for sharing them out, of course. But the garden won't tell you which rule, and another rule gives another answer. That's partly what happened with Toby Ord and the two from Epoch, who looked at the same models and counted differently.

*A chessboard, the gardener and two shoots, "fewer games" and "more games". After "the same practice", the second has gained more. "Shen, Li et al., 2026 · shapes: illustration". Then "small models only".*

**[ages]** In small models, at least, somebody has seen such a corner. In 2026, a team led from New York taught them chess, and those that had read more games beforehand also got more out of the same practice. Whether the big ones on my wall work like that, nobody has shown yet.

## 7 · The next step

*"The share depends on the rule." Then the whole garden in evening light: "What would the next step bring?", with one arrow sideways from the last apple and one upwards. A gold arrow from GPT-4o up to GPT-5, "2024 and 2025: mostly up", and one from there to GPT-6.2 Astra, "2026: along as well".*

**[ages]** So I don't think there's one thing that made models better, and how you share it out depends on your rule. What you can ask is what the next step would bring, from where a model stands now, a bit more soil or a bit more care. A lab can try that, one at a time. In 2024 and 2025, the big steps went up, and in 2026, at OpenAI at least, the soil was moving again as well.

*The first three apples glide to the same height, "if only guessing counted". Then the tortoise walks all the way back, and the tree behind it is gone, "if the soil had nothing left".*

If guessing better were all that counted, our first three would hang side by side. And if there were nothing left in the soil, nobody would have got this far along the wall.

*Three sheets appear one by one, "less surprise: below 0.74", "test scores: same pace", "breakdown: still none". "by 30 June 2027". The gardener points at a gold flag in the bed, "our mark: 0.74". Then the cards. **1:** "OpenAI's surprise below 0.74 · now 0.761, same chart and text · undecided if none is published", 70%. **2:** "best public model: 5 to 14 points higher · now 174.7, Epoch's index · undecided if the index changes", 65%. "how sure: our judgement".*

**[ages]** I can't see into the labs, but I can write down what I expect by the end of June 2027, so that you can tell if I was wrong. First, OpenAI will have gone further along the wall, past a mark that I've put there. Second, the test scores will keep to about the pace of 2026, and if they leap ahead instead, then I've been too cautious.

***3:** "no large lab shows gains by cause, with numbers others can check · now: none", 90%. It stays up for nine seconds.*

**[ages]** And third, none of the big labs will have published a breakdown that others can check. It's the one I'm surest of, and the one I'd most like to lose.

## 8 · Picked

*A large apple hangs from a twig in the last warm light, and leaves drift down. Dusk falls while she speaks, and we go in close once and out again. The gardener picks it and puts it on the bench. A label, "Remember this.", is laid on it and blows away.*

There's one thing that none of the five has changed so far, which is that an apple doesn't grow any more once it's been picked. You can correct a model today, and the model will thank you for it, and tomorrow it makes the same mistake again.

*The whole garden at dusk, with a light in the greenhouse, and for the last three and a half seconds the card: "Next: Why Doesn't It Learn from Yesterday?"*

So why doesn't it learn from yesterday?

---

## For the video description

- **Look back:** in 4.1, what was the surprise measured in, and why can't it reach zero? In 7.7, which gains came back when the untrained model was allowed more tries?
- **Pause and check:** in the garden, let better soil triple the crop and better care only double it. How many of the sixty plums now need both? (Still twenty: 60 − 10 − 20 − 10.) And if soil and care only *added* ten and twenty plums, whatever the order? Then the corner is empty, and the shares are clear.
- **Try it:** run [`experiments/garden.py`](experiments/garden.py) with a third helper, and count how many orders there are. You can average over all of them, which gives every helper a "fair" share. That's a rule people have agreed on, though, not something you'd find in the garden.
- **Who made this:** one of Anthropic's models, Claude, helps to make this series. The comparison that opens the film was published by Anthropic, as part of an argument with OpenAI about how limits for AI could be measured. OpenAI's essay proposes limits based on surprise, together with other measurements. Anthropic's reply says that surprise alone would miss most of the progress that comes afterwards. Both are linked below.
- **Where the places come from:** "surprise" is OpenAI's log-perplexity on a fixed piece of its own code, from the data behind the chart in its essay. The scale is OpenAI's own and isn't the bits used elsewhere in this series. GPT-4o and o1 are one point on that chart (0.904), o3 shares one with GPT-4.1 (0.902), and GPT-4.5 is at 0.876. Other labs measure on other texts, so their numbers can't be put on the same wall.
- **Where the heights come from:** the Epoch Capabilities Index, table of 27 December 2026, [epoch.ai/eci](https://epoch.ai/eci), CC BY 4.0. It combines more than fifty tests. Epoch says that some of the scores come from the developers themselves, and that developers can optimise for tests. The method was worked out with Google DeepMind, which paid for the first paper. Epoch's 95 percent ranges: GPT-4o 125.8 to 131.2, GPT-4.5 134.7 to 138.7, o1 139.4 to 142.7, o3 145.4 to 148.4. Anthropic's own version gives 127, 137, 142.5 and 149.
- **Three more on one stem:** by Anthropic's account, its Claude 3.5, 3.6 and 3.7 Sonnet had nearly the same surprise as well, with 130, 133 and 140 on its index.
- **Upwards isn't one thing:** practice, distillation, imitation, thinking time and tools are all in there, and so is how long the model was allowed to think in the test.
- **How fast did the soil improve?** METR, 24 November 2026: about 4 to 10 times as fast as in 2022 to 2025, depending on how you fit the line. It names overfitting to the test text and a backlog of ideas used all at once as reasons why this could overstate it. OpenAI puts it down mostly to "long term research and compute investments", so it isn't pure size either. In Anthropic's own curve, the speed-up is less pronounced. A preprint by one group (arXiv:2612.10008) suspects that code written by models has got into the test text. Its experiment is with pictures, so it shows that this could happen, not that it did.
- **Did progress speed up at all?** Epoch found so for three of four measures in April 2026. Paul Kedrosky took all the models instead of only the record holders, and found no significant bend.
- **How the soil's share is worked out:** soil first 10 of the 50 extra plums, 20%. Soil last 30 of 50, 60%. The average of the two orders, 40%. By doublings, 39%, because ×2 is one doubling and ×3 is 1.58 of them. None of these is wrong, and that's the point.
- **GPT-4.5 and GPT-5:** 0.876 and 136.7 against 0.893 and 150.0. Both pairs are published, by OpenAI and by Epoch.
- **Cuttings:** a study of October 2026 (arXiv:2610.04272) merged several teachers into one student in four ways, and all came out about the same, though one needed 15 to 23 times the computing time. It only covers small models.
- **The ladder:** Ord looked at Claude 3.5 Sonnet (October 2024) and Claude 3.7 Sonnet on three tests, and assumed that the one is the base of the other. He counted points on the tests. Ho and Berg counted how much more pretraining the gain would have been worth, so the two shares aren't quite the same thing. And what surrounds a model isn't everything: when seven models worked in three different coding tools, changing the tool made about as much difference as running the same one again (arXiv:2610.04433).
- **The chess players:** 5 million to 1 billion weights. How well they did after practice could be predicted from their surprise, and the gain per step of practice grew with the amount read. A first try with a model for maths looked similar. The authors warn against carrying the numbers over to large models, and against tests that are nearly full marks.
- **To score the predictions, on 30 June 2027.** The percentages are our judgement.
    1. *Start:* 0.761, GPT-6.2 Astra. *True if* a released OpenAI model is below 0.74 on the same chart, measured on the same text. *Wrong if* new released models are on it and none is below. *Undecided if* no new figures are published, or the text was changed.
    2. *Start:* 174.7, Claude Opus 5.6, the best publicly available model on Epoch's index on 27 December 2026. Publicly available means that Epoch lists API access or open weights, so GPT-Ada (177.25, limited access) doesn't count. *True if* the best such model is 5 to 14 points higher in the table of that day. *Wrong if* it's less or more. *Undecided if* Epoch stops the index. If it rescales it, the difference between the two models in the same table counts.
    3. *Start:* none. *True if* no large lab, meaning OpenAI, Anthropic, Google, Meta, xAI, DeepSeek or Alibaba, has published for one of its top models how much of the gain over the one before came from which cause, with numbers that others can check. *Wrong if* one has. *Undecided if* it's published, but only to selected people.
- **Read a page:** the four short sections on challenges at the end of *Perplexity and Intelligence*, then "Disadvantage 1" in the reply.
- **Sources:** Kaplan, Anthropic 2026, [*Measuring model capabilities for pacing the frontier*](https://www.anthropic.com/research/measuring-capabilities-pacing-frontier) · Pachocki, OpenAI 2026, [*Perplexity and Intelligence*](https://openai.com/index/perplexity-and-intelligence/) · METR 2026, [*Interpreting a recent acceleration in pretraining loss*](https://metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/) · Denain & Barry, Epoch AI 2026, [*Have AI capabilities accelerated?*](https://epoch.ai/publications/have-ai-capabilities-accelerated) · Ord 2025, [*Evidence that Recent AI Gains are Mostly from Inference-Scaling*](https://www.tobyord.com/writing/mostly-inference-scaling) · Ho & Berg, Epoch AI 2025, [*Quantifying the algorithmic improvement from reasoning models*](https://epoch.ai/gradient-updates/quantifying-the-algorithmic-improvement-from-reasoning-models) · Epoch AI 2025, [*Why GPT-5 used less training compute than GPT-4.5*](https://epoch.ai/gradient-updates/why-gpt5-used-less-training-compute-than-gpt45-but-gpt6-probably-wont) · Ritchie, Ortiz-Ospina & Bachler, Our World in Data 2026, [*AI leaders say they want transparency*](https://ourworldindata.org/ai-leaders-say-they-want-transparency-heres-one-metric-they-could-start-with) · Shen, Li et al. 2026, *Understanding Reasoning from Pretraining to Post-Training*, [arXiv:2607.16097](https://arxiv.org/abs/2607.16097) · Kedrosky, [*The AI Re-Acceleration That Wasn't*](https://paulkedrosky.com/the-ai-re-acceleration-that-wasnt/)

## Notes for the recording

- Voxtral `gb_jane_neutral`, one take, 1,484 words. METR is written "Meter" for the voice, o1 "o one" and o3 "O three".
- To listen to: "rung" (5, first line), "surest of" (7, last line), "Epoch", "METR", "Sutskever", "GPT-4o".
