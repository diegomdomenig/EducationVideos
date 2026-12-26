# 1.8 · Looking Back: Where Attention Came From

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- The beams and the grid in section 5 use the paper's own weights, and the lines in section 6 the paper's own curves. Both are read out of the PDF by [`experiments/read_figures.py`](experiments/read_figures.py) into [`data/`](data). Hand-made numbers come from [`experiments/toy.py`](experiments/toy.py). Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The table.** The dark counter of 1.7: English tiles at one side, the French strip and the second packer at the other. The wall stands between them at first, and falls in section 1.
- **The cases.** 1.7's suitcase, now one under every English word, lids open, lamps lit. They stay where they are for the rest of the video.
- **The beams.** Gold light from the second packer to the cases. A beam's brightness is its weight, and the weights always add up to one. No orange, teal or violet: those belong to 2.2.
- **The footprint.** Before a French word is written, its beams press a row of light into a grid. Row by row it becomes the paper's famous figure. This is the shot to remember, in section 5.
- **Red** is only for a wrong translation and for blame tags.

---

## 1 · State of health

*Within half a second: the counter as 1.7 left it, with the wall across it. The licence sentence slides off to the left, and a new one takes its place, sharp and bright:* An admitting privilege is the right of a doctor to admit a patient to a hospital or a medical centre to carry out a diagnosis or a procedure, based on his status as a health care worker at a hospital.

We left a long sentence about marijuana lying on the table, because the network that was translating it was never allowed to look. I can't show you what happens to it when it is, because as far as I know, nobody published that. But the same group did publish this one, translated both ways. It says that a doctor may admit a patient to a hospital, and the reason comes at the very end: he may do it because of his status as a health care worker.

*The tiles stream into the one case, the lid shuts, and it crosses the counter. The second packer writes. French tiles come out fast; the last seven arrive slowly, red-edged:* en fonction de son état de santé. *Below, in grey: "our English: based on his state of health".*

Let's start without looking. As before, a network packs all forty words into one suitcase, and a second network unpacks it in French. It does well for the first half, then it starts to slip, and at the end it says that the doctor may do this based on his state of health.

**[pause]**

*Two threads: from* health care *to* santé, *and from* status *to* état. *The thread from* worker *goes into the case and stops.*

You can see how that might happen. There was something in there about health, and something about a status, and the network made a perfectly good sentence out of what it had left.

*The wall flickers and sinks into the counter. The English sentence is lying right there. The second packer lifts its head.*

But the English is still lying on the table, so let's allow the second network to look. People in that same group had already been trying exactly that, and they published it in September 2014. In their version, the doctor may admit patients because of his job.

*The French ending is rewritten, white-edged:* selon son statut de travailleur des soins de santé à l'hôpital. *Citation: Bahdanau, Cho & Bengio 2014, section 5.2.2.*

What they came up with is now called attention, and it's at the heart of every language model you're likely to use. I'd like to build it with you from the problem up, and it turns out to need one small new network, and two things you already know: a softmax and an average.

*Title.*

## 2 · Where would you look?

*A pool of light on the counter. The name "Dzmitry Bahdanau", and below it "intern, Montreal, 2014". Smaller: "with Kyunghyun Cho and Yoshua Bengio".*

The idea came from Dzmitry Bahdanau, a master's student who had come to Montreal as an intern. He was put on the translation project, and by his own account he was very sceptical about cramming a whole sentence into one vector.

*Two gold fingers of light, one over the English strip, one over the French. They step to the right together:* The/L', agreement/accord, on/sur, the/la. *Tag: "illustration".*

With five weeks of his internship left, he tried something quick. Put one cursor on the English and one on the French, and move them both along together, one word at a time. He says that it sort of worked, so let's see where it goes wrong.

*The English, large:* The agreement on the European Economic Area was signed in August 1992. *The French strip has reached* L'accord sur la. *The next tile is empty, and the upper finger rests on* European.

This is a sentence from their paper. We've written the first four words, and our finger has arrived at "European". But French likes to put the noun first, so the next word should be "zone". Where in the English would you look to write it?

**[pause, two seconds]**

*The finger lets go of* European, *slides over* Economic *and settles on* Area. *Then it walks back to the left:* économique, européenne. *Then it leaps right, to* was.

You'd jump ahead to "Area", then come back one word for "Economic", and one more for "European". No fixed rhythm gives you that.

Then one day he thought of the translation exercises he'd done while learning English at school, and how your eyes go back and forth between the two texts. So perhaps the network should decide for itself where to look, and decide again for every word it writes.

## 3 · Keep every suitcase

*The first packer moves along the English tiles, as in 1.7. After each word a copy of the case appears under the tile, and the previous one fades to nothing.*

But what is there to look at? Well, the first network repacks its suitcase after every single word, so on the way through a sentence it makes a whole row of them. Until now we've handed over the last one and thrown the rest away.

*The line runs again, and this time nothing fades. Fourteen open cases stand in a row, one for each word, one for the full stop and one for the end mark, lamps glowing. Hold for a second, then move in on the five round* Area.*

So let's keep them all. The suitcase under "Area" was packed the moment that word came in, so "Area" should still be close to the top.

*A second packer enters from the right and walks left, adding a second row of lamps to every case. Under* Area, *two soft glows meet, one from each side.*

The one trouble is that it knows nothing about the words that come later. So they added another packer that reads from right to left, and put the two results side by side. Now every word has a suitcase that has heard from both directions, and is packed most neatly around the word itself.

*One case is lifted out: same size as ever. The sentence grows on the right, and new cases drop in under the new words.*

You may object that each of these is still a suitcase of fixed size. That's true, but none of them has to hold the whole sentence any more. And when the text gets longer, we get more suitcases.

## 4 · A softmax and an average

*The second packer in front, with the row of cases behind it. Between them a small new node, the scorer. Two wires in: "what I've written so far" and "one case". One wire out: "score".*

Now the second network has written four words of French, and it needs to know which suitcase to open. For that we give it a small helper, another little network. It takes two things, the state of the network that's writing and one of the suitcases, and it returns a score for how useful that suitcase is right now.

*The scorer glides along the row, the same node each time, leaving a number over each case. Three stay lit:* European −2, Economic 1, Area 2. *Tag: "scores chosen by hand".*

It does that for every suitcase in the row. Let's follow three of them, and say that "European" gets minus two, "Economic" gets one, and "Area" gets two.

*The numbers from 1.3 ghost in behind: mouse 2, ball 1, parliament −2. They match. The scores turn into three bars: 1%, 27%, 72%.*

I've borrowed those scores from the third video, where they belonged to "mouse", "ball" and "parliament", because you already know what happens next. A softmax turns them into shares that add up to one, and we get one percent, twenty-seven, and seventy-two.

*The hand of the packer reaches for the* Area *case, the tallest bar, and stops halfway.*

And now, shouldn't we just open the suitcase with the highest score? For this word that would work quite well. The trouble is how we'd ever teach it where to look, because the blame we've been passing back can't get through a choice like that.

*A tiny nudge on the score of* Economic, *1 to 1.2. The hand still points at* Area. *The lamps it reads: 0.9, 0.2, 0.1, unchanged. A blame arrow comes back from the right and stops dead at the hand, tag "0".*

Imagine we nudge one of the scores a little, to find out whether that would have helped. The winner is still the winner, so nothing changes in the output at all. The slope is zero, and as we saw in the second video, where there's no slope, no blame gets through. There are ways to learn from a choice like that, by trial and error, and we'll need them much later. But there's something easier.

*The hand dissolves into three beams, bright, dim, and barely there. The first slot is worked out in full, 0.72 × 0.9 + 0.27 × 0.2 + 0.01 × 0.1 = 0.70, and the other two follow. The new case reads 0.70, 0.24, 0.32. Below, the sum in symbols: "0.72 × Area + 0.27 × Economic + 0.01 × European". The nudge again: the lamps slide a little, to 0.68, 0.24, 0.35.*

We open all of them, each by its share. We take every number in "Area" times nought point seven two, every number in "Economic" times nought point two seven, and just a trace of "European", and add them up, slot by slot, into one mixed suitcase, made for this word alone. Now a small nudge to any score shifts the mixture a little, which gives us a slope, and we can learn.

*Blame arrows run back from* zone *through the mixture, along the beams, into the scorer and into the cases themselves. The tags along the beams read ×0.72, ×0.27 and ×0.01.*

Nobody ever tells the network that "zone" belongs to "Area". It's only told how good its French was, and the blame for that runs back through the average into the scorer. The blame also gets a short cut. Along a bright beam, it reaches the suitcase under "Area" in a single step, without having to pass through every word in between.

*The paper's page 4 as a lit sheet. One passage lights up: "The decoder decides parts of the source sentence to pay attention to." Beside it "RNNsearch" fades, and "attention" takes its place.*

Bahdanau had given his design another name. The one that stuck, attention, came from his professor, Yoshua Bengio, in one of the last passes over the paper.

## 5 · The trace of a gaze

*Black. The row of fourteen cases glows faintly along the top, with the English words standing upright above. Below it, an empty grid, fourteen columns by fifteen rows, each column exactly under its case. The French words will appear down the left. Corner: "weights from the paper's own Figure 3(a)".*

Now let's watch the whole sentence. These aren't my numbers any more. They're the weights from the paper, which I read off the pixels of one of its figures.

*The shot to remember. Light falls straight down from the cases into the first row, each beam as bright as its weight. The squares it touches stay lit. Then the light gathers leftwards along the row, and only then does the French word appear:* L'. *The next row is slow too, and then they come quicker:* accord, sur, la.

Before it writes each French word, the network looks. The beams light up some of the suitcases, and they leave a footprint in the grid below. The English words run across the top, the French ones run down the side, and the brighter the square, the more it took from that suitcase.

It isn't perfectly tidy, but you can see it walking along. If the two languages marched in step, we'd get a straight line from corner to corner.

*The row for the next word is empty. Everything holds.* **[pause]** *Light falls on* Area, *0.71, with a fainter beam on* Economic, *0.25, and* zone *appears. The next beams step to the left:* économique, *0.76, and* européenne, *0.97. In the grid, three bright squares run down and to the left, against the line.*

And here comes "zone". The beam jumps over two words and takes seventy-one percent from "Area", which is very close to what my borrowed scores gave us, and that's why I borrowed them. Then it steps back to "Economic", and back again to "European".

**[pause, two seconds: only the light]**

*The beams leap to* was *and run on to the end:* a été signé en août 1992. *The camera pulls back until the grid stands alone, a diagonal with one kink in it.*

After that it leaps ahead to pick up the rest of the sentence. The kink in the line is the place where French turns the English around, and nobody told the network about that rule.

*Back to the row for* la. *Two squares glow:* the *0.61,* Area *0.27.*

Look at the small word before it, too. For "la", it takes sixty-one percent from "the", but also twenty-seven from "Area". In French, you can't choose between "le" and "la" until you know which noun is coming, so it seems to be peeking ahead. Hold on to that explanation, because we'll need to come back to it.

## 6 · Longer than thirty words

*A clean chart. Along the bottom: sentence length, 0 to 60 words. Upwards: BLEU, 0 to 30. Citation: Bahdanau et al. 2014, Figure 2. A white line draws itself, labelled "one suitcase": up to 22 at twenty words, then down to 14 at forty and 6 at the edge.*

Does it help with long sentences? Here's the same kind of chart as last time, with the length of the sentence along the bottom and the translation score going up. With one suitcase, the score peaks at around twenty words, and by sixty most of it is gone.

*Where will the second line go? A gold dot waits at twenty words, at 27, and blinks.* **[pause, two seconds]** *The gold line runs on, flat, to the right edge: "looking back". A small doctor's bag marks forty words on both lines.*

With looking back, trained on the same sentences, it hardly drops at all. At forty words, the length of our sentence about the doctor, one scores about fourteen and the other almost twenty-seven.

*The first pair fades to grey. A second pair comes in with the same two styles, tag "trained on up to 30 words": the gold line sinks from 27 to 15 at forty words, the white one to 6.*

But there's another pair of lines in that chart. The first two networks had trained on sentences of up to fifty words. If you stop at thirty, the new design sinks as well, though at forty words it still scores more than twice as much as the old one. So looking back helps either way, but it doesn't replace practice on long sentences.

## 7 · What the picture doesn't say

*The grid returns, on a lit sheet. The two squares for* la *glow, and my sentence writes itself beside them: "it's peeking ahead at the noun". A question mark drops at the end of it.*

Now back to "la". I looked at two bright squares and told you why the network did what it did. A picture like this invites that, and for years people used such maps to explain what a model was thinking.

*A film review as a strip of tiles, "… what a waste of time …", with one bright beam on* waste. *A verdict: "negative". The beam lifts off and lands on* was, *tag "illustration". *The verdict:* **[pause]** *"negative". It doesn't move. Citation: Jain & Wallace 2019, Figure 1.*

In 2019, two researchers put that to a test. One of their networks had judged a film review to be negative, with its attention on the word "waste". That sounds like a reason. But then they left the rest of the network alone and searched for a different way to spread the attention. They found one that rests on other words, such as "was", and gives practically the same verdict.

**[pause]**

*Two paper titles side by side: "Attention is not Explanation" and "Attention is not not Explanation".*

Their networks worked on other tasks than translation, and another team soon answered with a paper called "Attention is not not Explanation". Their point was that it depends on what you mean by an explanation. But I think our suitcases show why you should be careful.

*The beam on* Area. *The camera flies into the case, and light stands in its slots as in 1.7:* Area *bright, its neighbours* Economic *and* was *dimmer, the far words faintest.*

The suitcase under "Area" isn't the word "Area". It was packed by two networks that had read the whole sentence between them. The map shows you which suitcase was opened, and it doesn't show what was taken out, or what it was used for.

## 8 · What was new

*A dark scatter of eight points, "1964, Nadaraya · Watson". A soft window of light glides over them, and the smooth curve is drawn behind it. Tag: "illustration".*

People often date attention to 2017, but the pieces are much older. If you've studied statistics, you may have recognised that weighted average. In 1964, two statisticians each used one to draw a smooth curve through scattered points: to guess the value at some spot, average all the points, and give the nearest ones the most weight. What's different here is that nobody has to define "near", because the network learns that for itself.

*A pen writes a wavy line, and a small window of light slides along the letters beneath it, only ever to the right. "Alex Graves, 2013".*

And in 2013, Alex Graves had a network write by hand with a window that slid along the text, though only ever forwards, and our "zone" needs you to go back.

*The doctor sentence from the opening, all forty words, with its French growing underneath. Every new word throws beams at the whole of it, and the last words are the right ones:* selon son statut de travailleur des soins de santé à l'hôpital. *Tag: "illustration".*

Looking back does cost something, because the memory now grows with the text, and every new word has to look through all of it. We'll be paying that bill for a good part of this series.

*Pull back: the counter becomes the lit square of the city from 1.5. The fog rolls off the first district, and its windows come on. Its emblem, by the plan in 1.5, is a small fan of beams.*

But it also clears the first district on our map. We can measure a guess, pass back the blame, turn words into directions and roll for the next one, and now we can look back instead of carrying everything along.

*A page: "Attention Is All You Need, 2017". Then the table again: beams, cases, packers. The packers and the wires between the cases fade out one by one. Only the light is left.*

So what did the famous paper of 2017 add? By then, almost everyone who used attention still had a recurrent network doing the packing. The authors bet that you don't need the packer at all, and they called their paper "Attention Is All You Need".

*The French strip fades out. One strip is left, and its beams swing round, so that they run from its own words to its own words.*

So far, a French word has looked at an English sentence. But a model like GPT-2 has only one text, so there the words have to look at each other.

*English tiles in the dark with nothing joining them, and a single beam between two of them.*

And if you take away the packers, there's nothing else left to carry the text along. Can you really build a whole language machine out of that?

*The beam goes out. End card: "Next: The Whole Machine in Ten Minutes".*

---

## For the video description

- **Look back:** in 1.2, blame was multiplied by one local slope per node. Why does picking the single best suitcase give a slope of zero for the scores?
- **Pause and check:** give "Economic" the same score as "Area", 2 and 2, and leave "European" at −2. What are the three shares now? (About 49.5%, 49.5% and 1%.)
- **Try it:** draw a smooth curve through scattered points with Nadaraya and Watson's weighted average. Then replace the fixed idea of "near" with a small network, and train it.
- **Fine print:** in the paper, a kept suitcase holds 2,000 numbers, 1,000 from each direction, and all the parts are trained together. The new network also reads in both directions, so the chart compares two whole designs, not one single change. The scores with "chosen by hand" on them only imitate the real row for "zone", where "Area", "Economic" and "European" get 71%, 25% and 1%. Over all test sentences the score went from 17.8 to 26.8. A conventional system of the day still had 33.3, and was only matched on sentences without unknown words. The English version of the French ending is ours, and the paper gives nearly the same.
- **Read a page:** page 6 of the paper, with the four maps.
- **Papers:** Bahdanau, Cho & Bengio 2014, *Neural Machine Translation by Jointly Learning to Align and Translate*, [arXiv:1409.0473](https://arxiv.org/abs/1409.0473) · [Bahdanau's own account](https://threadreaderapp.com/thread/1864023344435380613.html) · Graves 2013, *Generating Sequences With Recurrent Neural Networks*, [arXiv:1308.0850](https://arxiv.org/abs/1308.0850) · Vaswani et al. 2017, *Attention Is All You Need*, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) · Jain & Wallace 2019, *Attention is not Explanation*, [arXiv:1902.10186](https://arxiv.org/abs/1902.10186) · Wiegreffe & Pinter 2019, *Attention is not not Explanation*, [arXiv:1908.04626](https://arxiv.org/abs/1908.04626)
