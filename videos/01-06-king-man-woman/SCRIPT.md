# 1.6 · How to Read a Paper: Is King − Man + Woman Really Queen?

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- Every number is from a paper or from our own rerun with the authors' published word vectors, by the scripts in [`experiments/`](experiments), with results in [`data/`](data). Sources are in [`FACTS.md`](FACTS.md). Star positions are invented and carry the tag "illustration".

**Objects that return**

- **The sky** of 1.3, with words as points of light. The sum lands as a **gold ring**, not a star, because no word lives there. A gold thread runs from the ring to the nearest star that's allowed.
- **The switch.** A plain wall switch, "leave out the question's own words". On: three stars go dark and the thread can't touch them. Off: they light up again.
- **The wall.** Eight thousand lamps, one per test question, 100 across and 80 down, sorted into adjectives, nouns and verbs. Lit means answered correctly. This is the shot to remember.
- **The page**, a lit sheet on the dark stage, and a red pen.
- **Three red questions**, written one by one.

---

## 1 · One sum

*Within half a second: the sky. Four stars are named: man, woman, king, queen. An arrow grows from "man" to "woman", lifts off, glides across and sets its tail on "king". Its head opens into a gold ring, right beside "queen". Tag: "as it's usually drawn (illustration)".*

This may be the most famous sum in language AI. Take the arrow that leads from "man" to "woman", carry it over to "king", and follow it from there. You arrive at "queen", as if a machine that had only ever read text had worked out what a queen is.

*The sky dims behind a lit sheet: Mikolov, Yih & Zweig, 2013. The marker runs over part of the abstract:* “King - Man + Woman” results in a vector very close to “Queen.”

It comes from a paper published in 2013 by Tomas Mikolov and two colleagues, who did the work at Microsoft, and here it is on the first page. So is it true? Let's check it together, and pick up three questions on the way that you can ask of any paper.

*Title.*

## 2 · What was on the test?

*The page again. The marker runs over "almost 40% of the questions".*

A little further down, the abstract says that the method answers almost forty percent of the questions on a test. Before we look, what would you guess those questions were about?

**[pause, two seconds]**

*Rows of word tiles:* good : better, rough : ▢. *Then* year : years, law : ▢. *They fill in: rougher, laws. More rows run past in a column, faster, real ones from the test. A counter: 8,000. "king or queen: 0".*

They're about grammar. If "good" goes with "better", what goes with "rough"? And if "year" goes with "years", what goes with "law"? There are eight thousand of these, and when I searched them all for a king or a queen, I found none.

*Figure 2, redrawn: man to woman, uncle to aunt, king to queen. The pen writes "no scale, no numbers" beside it. The three parts of the paper line up: grammar test 39.6%, second test 0.275 against 0.230, the sum: an empty box.*

The royal family does appear in a figure, with three neat parallel arrows, but that figure has no scale and no numbers. There's also a second test, on how alike the relations between words are, and there the vectors beat the best earlier system. But for the sum itself, all we get is that one sentence.

*The first red question writes itself:* 1. What was actually measured?

That doesn't make it wrong, but it does mean that the famous part and the measured part are two different things. So the first question to ask of any paper is what was actually measured. And since this one doesn't give us a number for the king, let's go and get one.

## 3 · Running it

*Three stacks of rows: 80, 640 and 1,600 numbers a word. The largest lights up. The rows for king, man and woman combine into a fourth.*

Mikolov put three sets of these word vectors online, and they're still there. I'll use the largest, where each word is a row of sixteen hundred numbers. So we can take the row for "king", subtract the one for "man", add the one for "woman", and ask which word is nearest to where we land.

*The sky, now tagged "as measured (positions illustrative)". The ring waits, with no thread. For two seconds, the shadow of one arrow along another, as in 1.3.*

Nearest here means pointing most nearly the same way, so it's the shadow again, with every arrow trimmed to the same length. Which word do you think it will be?

**[pause, three seconds]**

*The ring slides away from "queen" and over to "king". The thread snaps onto "king". The ranking appears: king 0.785, woman 0.430, queen 0.361. Caption: "largest set, all 82,390 words searched".*

It's "king". We took away "man" and added "woman", and we ended up closest to the word we started from, with "woman" in second place and "queen" in third.

*The second paper slides in, with words in brackets lit up:* (we discard the input question words during this search).

So where does the famous answer come from? The clue is in brackets, on page five of another paper from that year, which Mikolov wrote with new colleagues at Google. When they look for the nearest word, they leave out the words that were in the question.

*The switch clicks on. "King", "man" and "woman" go dark. The thread lets go, swings and catches "queen". Off: it snaps back to "king". On again: queen.*

With "king", "man" and "woman" crossed off, "queen" moves up to first place, out of more than eighty-two thousand words.

## 4 · Eight thousand lamps

*The first page. A search runs down it and finds nothing. The wall of dark lamps rises behind it.*

The first paper never mentions this rule, but we have its vectors and its test, so we can find out whether it was used there.

*The switch is on. Lamps light up in a wave, 3,165 of them, brightest among the verbs. Counter: 39.6%. A row of Table 2 slides in: RNN-1600, 39.6.*

These are the eight thousand grammar questions, run with the largest set and the rule switched on. We get thirty-nine point six percent right, and the paper's own table says thirty-nine point six. Now I'll switch the rule off, and you can guess how many lamps stay lit.

**[pause, three seconds]**

*Click. The whole wall goes dark at once. Only the faintest outlines are left. Hold. Then a single line: 0 of 8,000.*

**[pause, two and a half seconds]**

None. Not one, out of eight thousand.

*The second red question:* 2. What wasn't allowed?

Every single time, what comes back is a word from the question itself. So on this test they must have used the rule, because without it you can't get their score. Tal Linzen had already reported the same effect in 2016, with other vectors and another test, where it happened ninety-eight percent of the time. So the second question is what wasn't allowed, because a rule like that can sit in a pair of brackets, or not be mentioned at all.

## 5 · Is that cheating?

*The sky. A step from "king" goes off to the side, at nearly a right angle to the dotted line towards "queen", and ends still close to "king".*

You could call that cheating, but I don't think it is, because if I asked you the same riddle, you wouldn't answer "king" either. And there's a good reason why the rule is needed. The step from "man" to "woman" is fairly short, and it hardly points towards "queen" at all, so after taking it you're still closer to "king" than to any other word.

*The arrow fades. A thread from "king" itself reaches its nearest neighbour.*

But that raises an awkward possibility. If we never get far from the starting word, perhaps the arrow does nothing, and we could throw away the sum and take the starting word's closest neighbour.

*The wall. The lazy method: 1,015 lamps, 12.7%. Then the full sum: 3,165. The 2,205 new ones come on in gold, and 55 go out. Three bars: 12.7, 20.1, 39.6.*

On the eight thousand questions, that lazy method gets about thirteen percent right, while the full sum gets nearly forty. Even if you add the second word and forget to subtract the first, you only get to twenty, so the arrow does carry something real.

*The third red question:* 3. Compared with what? *Small table: older vectors (LSA) at best 16.5.*

That's the third question, compared with what, because a score only means something next to the laziest method that could have earned it. The authors did compare theirs with an older kind of word vector, and beat it easily, but not with this.

*In the second-largest set, with the switch on, the thread catches a different star: "simpson", 0.316, with queen at 0.306.*

How well it works does depend on the vectors, though. In the second-largest set, even with the rule on, king minus man plus woman gives you "Simpson".

## 6 · The answer it couldn't give

*A new sky.* man : doctor, woman : ▢. *The switch is on. The thread catches "gynecologist". Then* he : doctor, she : ▢, *and it catches "nurse". Citation: Nissim, van Noord & van der Goot, 2020, Table 1.*

This matters well beyond grammar, because people have used the same sum to show that word vectors absorb our prejudices. If "man" goes with "doctor", what goes with "woman"? With one popular set of vectors, the answer is "gynecologist", and if you ask with "he" and "she", it's "nurse".

*Click off. The thread snaps to "doctor", in both.*

But in 2020, Malvina Nissim and her colleagues turned the rule off, and both times the answer was "doctor".

*Two columns under the switch. Off: "you get your own word back". On: "doctor isn't allowed". Neither can answer the question.*

That doesn't show that the vectors are fair, because we've just seen that without the rule you mostly get your own words back. And "nurse" doesn't show that they're prejudiced, because the code wasn't allowed to say "doctor". The prejudice in these vectors is real, as Nissim's team says very clearly, and other studies have measured it. This sum just can't tell us about it, one way or the other.

## 7 · The verdict

*The opening sky, with the famous arrow. The equals sign falls off, and "very close to" takes its place.*

So is king minus man plus woman really queen? Not as an equation, because the sum lands nearest to "king", and you only get "queen" once three words are crossed off. To be fair, the authors never wrote "equals". They wrote "very close to", and what they measured holds up, since we got their number to the decimal.

*Figure 2 returns with its parallel arrows. They move to one starting point, and king–queen turns away until it stands at its real angle, 83 degrees, beside a faint right angle. Then he–she 72°, boy–girl 73° and father–mother 77° come one at a time, and the other pairs as small marks on the rim. Caption: "largest set, our measurement".*

But the pattern is much fainter than their figure suggests, because the figure is flat, and we saw with Thursday and the cheese what a flat picture can do. With all sixteen hundred numbers, the step from "king" to "queen" is almost at a right angle to the step from "man" to "woman". On its own, a lean that small could be chance. But I looked at eight other pairs, such as "he" and "she", and every one of them leans the same way, so there is a direction here, and it means something.

*The three red questions on the stage.*

And we found that out by asking what was measured, what wasn't allowed, and compared with what. We'll take those three into every paper from here on.

*Rows of numbers fold into a small network that reads a strip of tiles, one at a time, with an arrow looping back into itself. Beside it, a memory of eight lamps that never gets longer.*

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
- **Fine print:** the authors' three sets that are online were all searched in full, 82,390 words each. Without the rule, the second-largest gets 3 of the 8,000 questions right and the smallest 150. In the smallest, "queen" comes 2,029th. In newer vectors (GloVe, 50 numbers a word) "king" is still first and "queen" is a close second, and without the rule they still get 21% of the 7,000 questions whose words they know, against 36% with it. "Nearest" means the greatest cosine. The "doctor" example is about the standard sum: another method in the same paper still answers "gynecologist" and "nurse" without the rule.
- **Read a page:** page 749 of the 2013 paper, with the drawing and Table 2 side by side.
- **Papers:** Mikolov, Yih & Zweig 2013, [*Linguistic Regularities in Continuous Space Word Representations*](https://aclanthology.org/N13-1090) · Mikolov et al. 2013, [arXiv:1301.3781](https://arxiv.org/abs/1301.3781) · Linzen 2016, [*Issues in evaluating semantic spaces using word analogies*](https://aclanthology.org/W16-2503) · Nissim et al. 2020, [*Fair Is Better than Sensational*](https://aclanthology.org/2020.cl-2.7)
