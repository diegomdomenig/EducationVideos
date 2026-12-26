# 1.6 · How to Read a Paper: Is King − Man + Woman Really Queen?

- **Draft 1, before the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- Every number is from a paper or from our own rerun with the authors' published word vectors, by the scripts in [`experiments/`](experiments), with results in [`data/`](data). Sources are in [`FACTS.md`](FACTS.md). Star positions are invented and carry the tag "illustration".

**Objects that return**

- **The sky** of 1.3, with words as points of light. The sum lands as a **gold ring**, not a star, because no word lives there. A gold thread runs from the ring to the nearest star that's allowed.
- **The switch.** A plain wall switch labelled "leave out the question's own words". On: three stars go dark and the thread can't touch them. Off: they light up again.
- **The wall.** Eight thousand small lamps, 100 across and 80 down, one per test question. Lit means answered correctly. This is the shot to remember.
- **The page**, a lit sheet on the dark stage, and a red pen.
- **Three red questions**, written one by one down the right margin, which stay.

---

## 1 · One sum

*Within half a second: the sky. Four stars are named: man, woman, king, queen. An arrow grows from "man" to "woman", lifts off, glides across and sets its tail on "king". Its head opens into a gold ring, right beside "queen". Tag: "illustration".*

This may be the most famous sum in language AI. Take the arrow that leads from "man" to "woman", carry it over to "king", and follow it from there. You arrive at "queen", as if a machine that had only ever read text had worked out what a queen is.

*The sky dims behind a lit sheet: Mikolov, Yih & Zweig, 2013. The red pen underlines part of the abstract:* "King - Man + Woman" results in a vector very close to "Queen."

It comes from a paper published in 2013 by Tomas Mikolov and two colleagues, who did the work at Microsoft, and here it is on the first page. I'd like us to check it the way a detective would, and pick up three questions that you can ask of any paper.

*Title.*

## 2 · What was on the test?

*The page again. The pen circles "almost 40% of the questions" in the abstract.*

A little further down, the abstract says the method answers almost forty percent of the questions on a test. So before we look, what would you guess those questions were about?

**[pause, two seconds]**

*The pages turn to Table 1. Rows lift off and become tiles:* good : better, rough : ▢. year : years, law : ▢. see : saw, return : ▢. *They fill in: rougher, laws, returned.*

They're about grammar, so good is to better as rough is to what, or year is to years as law is to what. There are eight thousand of these, and when I searched them all for a king or a queen, I found none.

*Figure 2, the original three arrows: man to woman, uncle to aunt, king to queen. The pen writes "a drawing" beside it.*

The royal family does appear in a figure, with three neat parallel arrows, but that's there to illustrate the idea. There's also a second test, on how alike the relations between words are, and the vectors did well on that one too. But for the sum itself, all we get is that one sentence, without a number.

*The first red question writes itself in the margin:* 1. What was actually measured?

That doesn't make it wrong, but it does mean that the famous part and the measured part are different things, and that's why my first question is what was actually measured. And since the paper doesn't give us a number for the king, let's go and get one.

## 3 · Running it

*Rows of real numbers stream past. Caption: "the authors' own word vectors, 82,390 words, from Mikolov's RNNLM page".*

Mikolov put word vectors from these networks online, and they're still there. Each word is a row of up to sixteen hundred numbers, so we can take the row for "king", subtract "man", add "woman", and ask which word is nearest to where we land.

*The ring glides out over the sky and waits, with no thread. Small reminder from 1.3: a shadow along an arrow.*

Nearest here means pointing most nearly the same way, so it's the same shadow we've used before to compare two arrows, with every arrow trimmed to the same length. Which word do you think it will be?

**[pause, three seconds]**

*The thread shoots out and snaps onto "king". The ranking appears: king 0.79, woman 0.43, queen 0.36. Caption: "largest set, all 82,390 words searched".*

It's "king". We took away "man" and added "woman", and we ended up closest to the word we started from, with "woman" in second place and "queen" in third.

*The second paper slides in. The pen underlines words in brackets:* (we discard the input question words during this search).

So where does the famous answer come from? It's in brackets, on page five of another paper from that year, which Mikolov wrote with new colleagues at Google. When they look for the nearest word, they leave out the words that were in the question.

*The switch appears, and clicks on. "King", "man" and "woman" go dark. The thread lets go, swings and catches "queen". Click off: it snaps back to "king". On again: queen.*

With "king", "man" and "woman" crossed off, "queen" moves up to first place out of more than eighty-two thousand words.

## 4 · Eight thousand lamps

*The first page. The pen hovers over the method section and finds nothing. A question mark.*

The first paper doesn't mention this rule. But we have its vectors and its test, so we can find out whether it was used.

*The wall of eight thousand dark lamps. The switch, on, beside it. Lamps light up in a wave, 3,165 of them. Counter: 39.6%. Table 2 of the paper slides in, and the pen circles the same number: RNN-1600, 39.6.*

These are the eight thousand grammar questions, run with their largest set and the rule switched on. We get thirty-nine point six percent right, and the paper's own table says thirty-nine point six, so the rule must have been there all along. Now I'll switch it off, and you can guess how many lamps stay lit.

**[pause, three seconds]**

*Click. The whole wall goes dark, all at once. Hold in near black for two seconds. The camera moves in and travels along the rows, looking for a lamp that still burns, and finds none. Counter: 0 of 8,000.*

**[pause, two seconds]**

None of them. Not one, out of eight thousand.

*The second red question:* 2. What wasn't allowed?

Every single time, what comes back is a word from the question itself. Tal Linzen had already reported this in 2016, with other vectors and another test, where it happened ninety-eight percent of the time. So the second question is what wasn't allowed, because a rule like that can sit in a pair of brackets, or not be mentioned at all.

## 5 · Is that cheating?

*The sky. The ring close to "king", with a short dotted line. "Queen" is farther off. Distances from the data: 0.79 to king, 1.31 to queen.*

You could call that cheating, but I don't think it is, because if I asked you the same riddle, you wouldn't answer "king" either. And there's a good reason why it's needed. The stars are far apart, and the arrow from "man" to "woman" is shorter than the distance from "king" to "queen", so after one step from "king" you're still closer to home than to anywhere else.

*The ring slides home and disappears into "king". A thread from "king" itself, with only "king" dark, reaches the nearest neighbour.*

But it does raise an awkward possibility. If we never get far from the starting word, perhaps the arrow does nothing, and we could throw away the sum and take the starting word's closest neighbour.

*The wall. Without the sum: 1,015 lamps, 12.7%. Then with the sum: 3,165, 39.6%. The extra lamps come on in gold.*

On the eight thousand questions, that lazy method gets about thirteen percent right, while the full sum gets nearly forty, so the arrow does carry something real.

*The third red question:* 3. Compared with what?

That's the third question, compared with what, because a score only means something next to the laziest method that could have earned it.

*King's sky before the sum: prince, Adams, Smith, Jackson, Wilson stand nearer than queen. The arrow is applied. Those five sink, and queen stays where she was: 0.355, then 0.361.*

And we can watch what it does for "queen". Before the sum, words like "prince", "Adams" and "Smith" were closer to "king" than she was, probably because the news is full of people called King. The sum hardly brings "queen" any closer, but it does push those others away, until she's the first one left.

*In the second-largest set, with the switch on, the thread catches a different star: "simpson". 0.316, queen 0.306.*

Even that depends on the vectors. In the second-largest set, with the rule on, king minus man plus woman gives you "Simpson".

## 6 · The answer it couldn't give

*A new sky.* man : doctor, woman : ▢. *The switch is on. The thread catches "gynecologist". Then* he : doctor, she : ▢, *and it catches "nurse". Citation: Nissim, van Noord & van der Goot, 2020, Table 1.*

This matters well beyond grammar, because people have used the same sum to show that word vectors absorb our prejudices. If man is to doctor as woman is to what, then with one popular set of vectors the answer is "gynecologist", and if you ask with "he" and "she", it's "nurse".

*The pen circles the switch. Click off. The thread snaps to "doctor", in both.*

But in 2020, Malvina Nissim and her colleagues turned the rule off, and both times the answer was "doctor". The machine had been picking that all along, and the code wasn't allowed to say it. They're clear that the prejudice in these vectors is real and needs attention, but this sum is the wrong tool for finding it.

## 7 · The verdict

*A card with four lines, filled in by the red pen. Claimed: very close to "Queen". Shown: 39.6% of 8,000 grammar questions. Over-read as: an equation. Still in use: directions that carry meaning.*

So is king minus man plus woman really queen? Not as an equation, because the sum lands nearest to "king", and even the authors' largest set only gives you "queen" once three words are crossed off. What the authors measured does hold up, though, since we got their number to the decimal, and a direction in this space really can carry meaning.

*Figure 2 returns, its parallel arrows moved to one starting point, so they lie on top of each other. Then they open like a fan, measured from "man to woman": he–she 72°, boy–girl 73°, son–daughter 74°, father–mother 77°, and so on, and last king–queen, 83°. A faint line marks the right angle. Caption: "largest set, our measurement".*

The pattern is just much fainter than the drawing suggests. I measured nine pairs in their largest set, such as "he" and "she" or "son" and "daughter", and every one of them does lean the same way as "man" and "woman". But none comes anywhere near parallel, and the faintest of all nine is "king" and "queen".

*The three red questions move to the centre of the stage.*

And we found that out by asking what was measured, what wasn't allowed, and compared with what. We'll take those three into every paper from here on.

*The sky fades until only the rows of numbers are left. They fold into a small network that reads a strip of tiles, one at a time, with an arrow looping back into itself.*

There's one thing we walked straight past, though. These vectors came out of a network that reads one word at a time and carries a memory along with it, and that memory never grows, however long the sentence gets. So what happens when it's full?

*End card: "Next: The Suitcase Problem".*

---

## For the video description

- **Look back:** what does a dot product measure, and what did we call the shadow in 1.3?
- **Predict it:** Portugal is to Portuguese as Brazil is to what? And what does the rule do to the right answer?
- **Try it:** run ten analogies with and without the rule, and count how many survive. Then try the lazy method.
- **The card: seven questions for any paper.** The video uses the first three.
  1. What was actually measured?
  2. What wasn't allowed? Which rules and choices sit in the method or the code?
  3. Compared with what? What does the laziest method score?
  4. Who chose the test, and what does its score reward?
  5. Which ingredient did the work?
  6. How big is the noise?
  7. Is the "why" tested or guessed, and what would show it's wrong?
- **Fine print:** the authors' three sets that are online were all searched in full, 82,390 words each. Without the rule, the second-largest gets 3 of the 8,000 questions right and the smallest 150. In the smallest, "queen" comes 2,029th. In newer vectors (GloVe, 50 numbers a word) "king" is still first and "queen" is a close second, and without the rule it still gets 21% of the 7,000 grammar questions whose words it knows, against 36% with it. The angle of 83 degrees between the two famous arrows is weak evidence by itself: about one in ten pairs of arrows between random words agree at least as well.
- **Read a page:** page 749 of the 2013 paper, with the drawing and Table 2 side by side.
- **Papers:** Mikolov, Yih & Zweig 2013, [*Linguistic Regularities in Continuous Space Word Representations*](https://aclanthology.org/N13-1090) · Mikolov et al. 2013, [arXiv:1301.3781](https://arxiv.org/abs/1301.3781) · Linzen 2016, [*Issues in evaluating semantic spaces using word analogies*](https://aclanthology.org/W16-2503) · Nissim et al. 2020, [*Fair Is Better than Sensational*](https://aclanthology.org/2020.cl-2.7)
