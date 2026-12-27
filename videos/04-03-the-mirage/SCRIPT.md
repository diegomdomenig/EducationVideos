# 4.3 · The Mirage: Do Abilities Suddenly Emerge?

- **Second version, as recorded.** It replaces the pilot (7:42), whose look was approved and stays; its narration was in our old, clipped style. Narration is plain text and matches the voice files word for word. *Italics* describe the picture. **[pause]** means real silence.
- Numbers marked "ours" come from [`data/`](data), made by the scripts in [`experiments/`](experiments). Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration".

- **The thread.** Twelve networks seem to learn something all of a sudden, and the sudden start vanishes when we mark them differently. The viewer finds out how a ruler can do that, first with ten locks and then with fifty bricks, and only then meets the paper that said so. Then it turns: a gentle ruler can hide a sudden start that's real.

**Objects that run through the video**

- **The fifty digits** in their gold frame, or in fifty small ones.
- **The two rulers.** Gold is the harsh one, all or nothing. White is the gentle one, with a mark for every digit. They're real objects at the side of the plot and are swapped by sliding.
- **The curve that sags.** The same curve bends from smooth to a takeoff in sections 1, 4 and 6. The turn of the knob to 50 is the shot to remember.
- **The bricks** from 1.1, one per bit of surprise, and white bars for a chance.
- **The prism.** One white average splits into five curves, and one of them is red and flat.
- No blue, because the river isn't in this video.

---

## 1 · The takeoff

*Scene: `s01_opening`.*

*The family of twelve networks, one dot of light per 100 parameters. The fifty digits slide in close up, then settle into two rows in one gold frame. The family condenses into a row of seats under an empty plot with the gold ruler.*

Here are twelve sizes of neural network, and they all have the same job. They're shown a handwritten number that's fifty digits long, and if they read all of it correctly, they score a point.

*Network by network, the misread digits turn red and a point appears: flat, flat, flat. Then the points climb, and a light runs up the curve.*

The smallest one never manages it, the next one doesn't either, and the third gets there so rarely that you can't see it on the plot.

But somewhere around here they start to get it right, and it looks as if an ability has just switched on.

*Back to the third network: 493 parameters, 5 mistakes, no point. The gold frame turns into fifty small ones, "45 of 50 right". The gold ruler slides out, the white one slides in, and all twelve points glide up into a smooth curve.*

Now I'll change one thing, and it isn't the networks or their answers. This one read forty-five of the fifty digits correctly, and got nothing for it. So let's use a gentler ruler, with a mark for every digit.

**[pause, two seconds]**

*Both curves, gold and white. Title.*

And the sudden start is gone. So did the networks jump, or did the ruler?

## 2 · Why it mattered

*Scene: `s02_before`.*

*The fifty digits, large. Then the line of 4.1 over the whole frame, with a dashed ring for the next model, and a dot that lands in it (illustration).*

For fifty handwritten digits, nobody loses any sleep over that. But for language models it matters a lot. As they grow, their average surprise falls along a line, so steadily that you can say where the next one will land.

*Two cards. Then last time's sum, 47 + 38, and the six dots along the bottom of a dark chart.*

But can they add two numbers, or pass an exam? Last time we ended with a sum, and a chart that didn't look like a line at all, and here it is.

*The chart turns out to be GPT-3's. Source: Wei et al. 2022, Fig. 2A.*

This is GPT-3 doing arithmetic, with larger versions to the right. The small ones solve next to none of the problems, until at thirteen billion parameters the score lifts off the floor.

*The plot shrinks into a wall of eight, with the first panel under its proper name, "Modified sums". Above it: "emergent abilities".*

In 2022, sixteen researchers collected plots like this one, and called what they saw emergent abilities, which the small models don't have and the large ones do.

*Jostling dots over the whole frame freeze from the centre outwards.*

They compared it to a phase transition.

*A row of growing models with their lamps, and a dashed circle with a question mark (illustration).*

If abilities can switch on without a warning, nobody can tell you what the next model will be able to do, and that might be something dangerous.

*The harsh ruler slides across the frame.*

So before we believe in the jump, let's find out what a ruler can do on its own.

## 3 · Ten locks

*Scene: `s03_locks`.*

*One digit in a ring that fills to 90%.*

Let's take one of our small networks, which reads a single digit correctly nine times out of ten.

*Ten digits in one gold frame. A pointer wanders along a bar.*

Give it a number with ten digits, and it only scores if all ten are right. How often do you think it will?

**[pause, four seconds]**

*The pointer stops at 35%. Then a hundred real ten-digit numbers come in as threads of light, and ten locks close (ours).*

About thirty-five percent of the time. To see where the rest goes, let's send a hundred numbers through at once, with a lock for every digit that only opens if it's read correctly.

*The front passes the locks. The tally under each: 91, 81, 73 … 34. Then "0.9 × 0.9 × …" below.*

The first lock only stops about a tenth of them, but every lock after it takes a tenth of what's left, and nine tenths multiplied by itself ten times is roughly a third.

*The same hundred, read by two better networks: 57 and 90 get through.*

And if the network gets a little better? With about ninety-five percent per digit, nearly sixty of them get through, and with ninety-nine, it's ninety.

*The number per digit lights up, then the total.*

A small step for a digit is a large one for the whole number.

## 4 · Fifty at once

*Scene: `s04_knob`.*

*Ten digits, a p under each. The ps fold up into p<sup>L</sup>.*

If p is the chance of getting one digit right, and the number is L digits long, then the chance of a perfect answer is about p to the power L.

*The smooth curve and the knob, "L, digits in the number". It turns: 5, 10, 20.*

Now let's go back to the smooth curve, and ask for longer numbers. With five digits it begins to sag, and with ten and twenty, the small networks sink to the floor. What will it look like at fifty?

**[pause, two seconds]**

*The knob turns to 50, and the measured points of section 1 land on the curve. Below, the fifty digits light up one after another.*

It's the plot we started with. The networks haven't changed, but we've asked for fifty things to go right at once, and you won't get that until each of them is almost certain.

*New axis, "single digits read correctly". Formula 35.0%, measured 34.7% (ours). A row of forty digits, with four scattered mistakes.*

For this network, the formula says thirty-five percent on ten digits, and when we tested it, we got thirty-four point seven. It fits so well because one mistake here says nothing about the next.

*The curve for all fifty digits. "Useless for this job" over the small networks, "useful" at the other end.*

That doesn't make the takeoff a lie. If you really need all fifty digits, the small networks are useless to you, and the large ones aren't.

## 5 · Fifty bricks

*Scene: `s05_bricks`.*

*A smooth line beside a cliff, the same eleven models in both (illustration, like the rest of this section).*

But wait, a language model's line is smooth. So how can a smooth line and a cliff come from the same model?

*Fifty tokens, a brick for each. A white bar, the chance of the whole answer, halves with every brick. "1 in 1,000,000,000,000,000".*

Say there's only one right answer, fifty tokens long, and every token costs the model one brick of surprise. A brick cuts the chance in half, so after fifty halvings, there's about one chance in a quadrillion.

*Left: the wall loses a third of its bricks at every gridline, 50, 33, 22, 15, 10. Right: a gold dot goes down the line, one equal step at a time, with a bar for the chance below. "1 in 1,000".*

Now we go down the line, where every gridline takes away a third of the bricks. That leaves thirty-three, then twenty-two, then fifteen. And with ten, the chance is still only one in a thousand.

*The picture zooms in on the last ten bricks. A question mark over the empty steps.*

What do you think will happen if we keep going?

**[pause, nearly three seconds]**

*Six more steps: 5%, 13%, 26%, 41%, 55%.*

A bit over four bricks make it five percent. Then it's thirteen, twenty-six, forty-one, and with less than one brick left, the whole answer is right more than half of the time.

*A light runs along the line and along the bars at the same time.*

The surprise shrinks by the same share at every step, and still the chance lies on the floor for a long time before it takes off.

## 6 · Made to order

*Scene: `s06_order`.*

*The title page of Schaeffer, Miranda and Koyejo rises, and the quotation is highlighted.*

In 2023, three researchers at Stanford said that this had happened in those plots. Emergent abilities, they wrote, appear due to "the researcher's choice of metric rather than due to fundamental changes in model behavior with scale."

*The gold ruler, large, makes way for a white one. Then GPT-3 on four-digit sums, with the gold ruler again: 0, 0, 0, 96%.*

A metric is a ruler, so they swapped it. When GPT-3 adds four-digit numbers and only perfect answers count, the three smaller models score nothing on this test.

*The white ruler slides in, "Tokens wrong", and the same four points glide to their new places: 5.1, 3.7, 3.5, 0.2. The last step is marked in gold.*

But count the wrong tokens in the same answers, and those three aren't equal any more. It's five wrong, then not quite four, then three and a half. The last step is still the largest, and I'll come back to that.

*"If a ruler can make an ability appear, make one on purpose." A wall of handwritten digits. Then the smooth curve, the gold ruler, and the takeoff, with our own networks.*

My favourite part is what they did next. If a ruler can make an ability appear, you should be able to produce one anywhere. So they went to image recognition, where they knew of no sudden abilities, took ordinary networks that improve gradually, and marked them harshly enough.

*A stamp: "made to order".*

And there it was, made to order, which is the trick I opened with.

## 7 · Red pen

*Scene: `s07_fine_print`.*

*"Emergent abilities", stamped DEBUNKED, and a red pen strikes out the stamp.*

It's tempting to say now that emergence has been debunked, but let's be as strict with this paper as it was with the others.

*Red circles round the four points. The gap, 26 ×. Six very different curves pass through all four.*

Its GPT-3 plot only has four models in it, and between the third and the fourth, the size goes up twenty-six times, so any of these curves would fit.

*The 2022 paper, with the quotation. Then three tasks under every ruler (Wei et al. 2022, Fig. 7): exact match in gold, partial credit in white, and the takeoffs ringed in red.*

And the team from 2022 had thought of the ruler too. Exact match, they warn, "may disguise compounding incremental improvements as emergence". But when they gave partial credit on three tasks, the takeoff stayed.

*The score (BLEU) beside the surprise, for LaMDA on phonetic transliteration, one of six tasks (Fig. 5). A red circle round the bend.*

They also measured the surprise, and the small models had indeed been improving quietly. But in their clearest example, the curve still has a bend, right where the ability appears.

*The Stanford paper, page 9: "might likely be a mirage". Below: "Real ones? Not ruled out."*

And the Stanford team did think that the abilities reported so far were probably a mirage, but they never ruled out real ones.

*The same page, highlighted line by line.*

"Nothing in this paper should be interpreted as claiming that large language models cannot display emergent abilities."

## 8 · What an average can hide

*Scene: `s08_hidden`.*

*A smooth curve becomes a jump, and a jump becomes a smooth curve (illustration).*

So a harsh ruler can make a jump that isn't there. Could a gentle one hide a sudden start that's real?

*The sum and its five answer tiles, large, then small above the plot (ours).*

Here's a tiny model that we trained to add four-digit numbers. The curve is the chance it gives to the correct digit, averaged over the five digits of the answer.

*The white curve climbs and levels off near 80%. Below it the gold curve for whole answers creeps along at 10%.*

It climbs to about eighty percent and settles there, and yet only one in ten of its complete answers is right. What could it be stuck on?

**[pause, two seconds]**

*The white curve splits like light in a prism, into five. The first and the last tile light up, then the tens, in red.*

Let's split the average into its five digits. The first one is solved, and so is the last, but the tens digit is sitting at ten percent.

*Ten cards, one for every possible tens digit, and one of them is right.*

With ten digits to choose from, that's a guess, and the whole answer comes out right about as often as the guess does.

*The red line on its own: flat for 1,500 steps.*

For fifteen hundred steps, more than half of its training, that line hardly moves. And you can't blame the ruler, because the chance of a single digit isn't all or nothing.

*The red line lifts, and the gold one climbs with it. The white average is laid over them.*

Then it starts to learn, and the complete answers rise along with it, while the average only slopes gently from eighty to ninety.

*Six further models, red lines first. Then 4.1's line returns, and countless small steps glimmer inside it (illustration).*

It's only a toy. But the smooth line of a language model is an average as well, over every kind of text at once, and it could be hiding a great many small jumps.

*Three language models and their training. Then Du et al., Figure 4, redrawn and coloured by model: the exam scores, with the threshold.*

In 2024, a team at Tsinghua University and Zhipu AI followed three language models through their training. On hard exam questions, all three were guessing until their average surprise had dropped below a certain point, which was about the same for each of them.

*Beside them the chance given to the right answer, with the flat stretch marked.*

They tried a gentle ruler too, the chance given to the right answer, and the flat stretch stayed.

## 9 · Which ruler?

*Scene: `s09_which`.*

*The curves of section 1. Then three plots side by side: our fifty digits, GPT-3's sums, the hard exam questions.*

So did the networks jump, or did the ruler? For our fifty digits it was the ruler. For GPT-3 and its sums, the ruler had hidden the progress of the smaller models. And some thresholds stay when you change it.

*A harsh ruler creates a jump, an average hides one. Under them: "What does the ruler reward?" and "What has been averaged?" (illustration).*

A harsh ruler can create a jump that isn't there, and an average can hide one that is. So if somebody shows you a cliff, ask what the ruler rewards, and if they show you a smooth line, ask what's been averaged.

*4.1's line runs on to its dashed ring, and a dot lands in it. Below, four dark lamps with question marks (illustration).*

We can forecast a model's average surprise before it exists, but nobody can reliably do that for its abilities yet. You mostly have to build it and see.

*A field of chips, most of their cells dark (illustration). End card: "Next: The Chef and the Pantry".*

And that can take thousands of chips, which you'd think are busy calculating the whole time.

---

## For the video description

- **Look back:** in 4.1, what does the straight line predict, and what does it leave out?
- **Predict it:** a model gets each step of a twenty-step problem right 95 percent of the time. How often does it get all twenty? (About 36 percent, if the mistakes are independent.)
- **Try it:** score one model's arithmetic by exact match and by digits correct, at four model sizes. Our code is in the repository.
- **Fine print:** each of the twelve sizes is an average of three to five networks, with 89 to 43,210 parameters, tested on 20,000 fifty-digit numbers. The hundred threads were picked to be typical. In a language model, one mistake makes the next more likely, so "p to the power L" is only a rough guide there. Counting bricks still works, because the surprise of a whole answer is the sum over its tokens, each guessed with the earlier ones in view; the chance is that of the model writing exactly this answer when it draws its tokens at random. The fifty bricks are invented. The steps aren't: a third less for every ten times the budget is what 4.1's line does to the surprise above its floor, and a sum has only one right answer, so its floor is zero. In GPT-3's plot, the small models' zeros weren't all quite zero: with more test questions, the Stanford team found every size above chance. They also counted: of the abilities labelled emergent on the benchmark BIG-Bench, more than 92 percent had been marked with one of two rulers that give everything or nothing. The curve for GPT-3 in section 2 mixes addition, subtraction and multiplication. The 2022 team tried partial credit on LaMDA, a different model from the one the Stanford team re-marked, and the score beside its surprise is a BLEU score, which gives partial credit too. Our adders are tiny models watched over training time, so they show what an average can hide, not what large models do. We trained six more, and each time the tens digit was the last to get going; one never learned it.
- **Read a page:** page 5 of Schaeffer et al. Cover the caption of Figure 3, look at the two rows of plots, and work out what changed between them.
- **Papers:** Wei et al. 2022, *Emergent Abilities of Large Language Models*, [arXiv:2206.07682](https://arxiv.org/abs/2206.07682) · Schaeffer et al. 2023, *Are Emergent Abilities of Large Language Models a Mirage?*, [arXiv:2304.15004](https://arxiv.org/abs/2304.15004) · Du et al. 2024, *Understanding Emergent Abilities of Language Models from the Loss Perspective*, [arXiv:2403.15796](https://arxiv.org/abs/2403.15796)

## Notes on the recording

- Voxtral `gb_jane_neutral`, one take. Two recognisers found no wrong word. For a person to listen to: "Tsinghua", "Zhipu", "fifty halvings", "improve gradually".
