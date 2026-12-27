# 1.3 · Words as Directions

- **Rewrite, draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- The four moving words of section 5 are calculated by [`experiments/worked_numbers.py`](experiments/worked_numbers.py), and the test in section 6 by [`experiments/only_the_cat.py`](experiments/only_the_cat.py). Nothing was trained. The sky and its curve are placed by hand in [`experiments/simulate_map.py`](experiments/simulate_map.py) and carry the tag "illustration" on screen. Everything else is sourced in [`FACTS.md`](FACTS.md).

**Objects that return**

- **The drawer.** The counting machine as a long drawer of record cards. A gap in it means "never seen".
- **The ferret**, always gold: a gold tile, a gold row, a gold star.
- **Stars and arrows.** A word being read is a point of light, or a light arrow to that point. The machine's guess is a white arrow. The words it could choose from are grey **answer arrows**.
- **The shadow**, a gold strip that one arrow casts along another. Its label is a score.
- **The sky.** Every word a star, in three dimensions. The ferret comes to rest beside the cat, first among four words, then in the full sky.
- **The test.** The machine reads only "the cat pounced", and the ferret's bar climbs as well. This is the shot to remember, and everything before it leads there.
- White bars are probabilities, and gold bricks are bits of surprise, as in 1.1.

---

## 1 · The missing card

*Within half a second: a long, dim drawer of record cards, running off into the dark. Tiles above it:* the cat chased the ▢. *A card flips up and lights, with tallies: mouse, ball, dog, bird. Tag: "illustration".*

Let's take the counting machine from the first video, and give it whole words instead of letters. If you hand it "the cat chased the", it looks up every time it has read those four words, and tells you what came next. Usually it was a mouse, sometimes a ball.

*The tile "cat" flips over and becomes "ferret", in gold. The card drops back.*

Now I'll change one word, and make it "the ferret chased the". What will it tell us?

**[pause, two seconds: the drawer riffles, faster and faster, and stops at a gap with a dashed gold outline: "0 times"]**

It has nothing to say, because in everything it has read, those four words never stood side by side. But you've probably never read that sentence either, so what would you put next?

**[pause, three seconds]**

*In the gap, faint handwriting:* something small … rabbit … mouse.

Perhaps a mouse, or a rabbit, something small and quick. You may not know much about ferrets, but you can borrow from what you know about cats.

*The drawer sinks into a dark sky. Two stars, "cat" in white and "ferret" in gold. A ring of light goes out from the cat, and a question mark waits at the ferret.*

A machine that counts can't do that. So let's build one that can, and put it to a test. We'll tell it something new about cats, and only about cats, and see whether the ferret notices.

*Title.*

## 2 · Every word a stranger

*Back to the strip. The front of the phrase falls away, leaving* chased the ▢, *and a card with tallies: ball, bus, thief, mouse. The gold tile tumbles out of the picture.*

When the counts ran out in the first video, we leaned on a shorter phrase, and this machine has read "chased the" many times. But the police chase things too, and so do people who are late for the bus, and they're all on this one card. The repair only works by forgetting the ferret.

*The cat's full card and the ferret's empty gap, far apart. Between them, "Tuesday" has a card too. A dotted line reaches from the ferret and breaks off.*

It would do better to borrow the cat's card. But to a machine that counts, a word is only a label, and "ferret" is no more like "cat" than it is like "Tuesday".

*Three axes at right angles, a point one step along each. Lines join them, and the camera turns until the triangle faces us: three equal sides. Other words take their places at the corners.*

You can see this if you give each word an axis of its own, and put the word one step along it. The cat is then exactly as far from the ferret as it is from Tuesday, and so is every other pair of words. Nobody has a neighbour to borrow from.

*The axes dissolve and the points float free in a dark sky. "Cat" and "ferret" drift together, "Tuesday" sails off. A pool of light spreads from "cat" and touches "ferret".*

So let's allow the words to sit anywhere in one shared space, with the cat and the ferret close together and Tuesday far away. If the machine works from where a word is, then what it learns in one spot could carry over to the spots around it.

*The first page of the 2003 paper as a lit sheet, the names under the marker. Then the stars scatter at random. Small caption: "surprise on new text, as a number of equally likely words: best counting model 312, their network 276". Citation: Bengio et al. 2003.*

The catch is that somebody has to find the right place for every word in the language. In 2003, a team in Montreal led by Yoshua Bengio made this work on real text, without that somebody. They dropped every word in a random place, trained a network to predict the next one, and let the training move the words as well. So what pulls a ferret towards a cat, if nobody tells it to?

## 3 · What number is a ferret?

*The lamp for "not" from 1.2, large. It shrinks into a row with a lamp for every word. Only "ferret" lights, in gold. Five wires with weights glow, all others go dark. The five pills slide off their wires and line up as a row of cells.*

In the last video, the word "not" had a lamp of its own. Let's do that for every word there is, and switch on only the ferret's. Then the only weights that count are the ones on its wires, so let's write them down in a row. And since they're weights, the machine can learn them.

*The gold row drops into a tall table, one row per word. A beam lifts out "cat", then "ferret". Label: "embedding". Tag: "illustration: invented numbers".*

The rows for all the words make one big table, and reading a word means looking up its row, its embedding.

*The first two cells of the gold row slide onto a plane, across and up. A point lights up, and an arrow grows to it from the centre.*

We'll keep just the first two numbers, so that we can draw them. One says how far to go across and the other how far up, which gives us a point, or an arrow from the centre to that point. Real rows have hundreds of numbers, but the arithmetic is the same.

*Four rows, for* the, ferret, chased, the, *run into a network with 1.2's bend symbols. One white arrow leaves at the top, "the guess". Around it opens a fan of grey answer arrows.*

For "the ferret chased the", the machine looks up four rows, feeds them into a network like the one from last time, and out comes one new arrow, its guess. Every word that could come next has an arrow waiting too, its answer arrow, and those are a second set, separate from the rows we read with. A good guess points the same way as the right answer.

## 4 · The length of a shadow

*The two arrows, large: the guess in white, "mouse" in grey. A light shines square onto the guess, and "mouse" casts a gold shadow along it. Beside them a score bar with zero in the middle.*

So before anything can pull a ferret, we need a score for how well two arrows agree. Shine a light straight down onto the guess, and look at the shadow the other arrow casts along it.

*The answer arrow swings round like the hand of a clock. The shadow and the bar shrink together. It stops just before the right angle.*

If they point the same way, the shadow is long, and as the arrow swings away it gets shorter. What will be left of it at a right angle?

**[pause, two seconds]**

*The shadow is a dot, the bar at zero. Then it falls behind the start, and the bar goes below zero.*

Nothing at all, so that scores zero, and any further round, the shadow falls behind the guess and counts as negative.

*Shadow × guess = score, "dot product". Then coordinates at the tips: (2, 1) and (0.4, 1.2). Matching pairs slide together:* 2 × 0.4 = 0.8, 1 × 1.2 = 1.2, *and the sum lands on 2 together with the bar.*

Multiply the length of the shadow by the length of the guess, and you have what's called the dot product. But you never have to measure a shadow. Our guess goes two across and one up, and "mouse" goes nought point four across and one point two up. Multiply the two numbers for across, and you get nought point eight. The two for up give one point two. Together that's two, exactly what the shadow says.

*Three answer arrows, three bars on a zero line: mouse 2, ball 1, parliament −2, hanging below. Small label: "logits". They pass through e to the score, 7.4, 2.7, 0.1, and into one column of height one: 72%, 27%, 1%. Label: "softmax".*

"Mouse" scores two and "ball" scores one, while "parliament" points away and gets minus two. Last time, every point doubled the odds. The usual choice is a slightly larger number, e, which is about two point seven, so we raise e to the power of each score. Then we divide by the total, and we have probabilities, seventy-two percent for "mouse", twenty-seven for "ball" and one for "parliament". This step is called the softmax.

## 5 · The tug

*The whole machine, its guess swinging about at random. The network folds away, and what is left is a word, its row of two numbers and its arrow. The arrow opens into a map that fills the frame. Three grey answer arrows, "chased" and "slept" to the right, "parked" to the left. A soft light shows which next word wins where, with height lines like a mountain map. Tag: "our small example: two dimensions, invented arrows".*

As long as the arrows are random, these guesses are nonsense. To see what moves them, let's shrink the machine until we can watch every part. One word goes in, and its own arrow is the guess. Three words can come next, "chased", "slept" and "parked", and I'll hold their arrows still.

*"Cat" lands, a short arrow lying along "parked". Bars: chased 4.5%, slept 4.5%, parked 91%.*

Here's "cat", dropped in at random, and it happens to point the same way as "parked". So the machine is ninety-one percent sure that cats park.

*Tiles:* the cat chased. *Gold bricks drop: 4.5.*

Then it reads "the cat chased", which it had given less than five percent, and down come four and a half bricks of surprise.

*A thin white blame arrow runs from the bricks to the cat, and its row of two numbers lights up. A bright pull towards "chased", and a push away from a hollow marker, the average of what was expected. They add up to one step, and the bars change with it: chased 64%.*

Last time the blame reached the word and had nowhere to go. Now it lands on a row of weights, and those we can change. And the step downhill is something you can see. The word gets pulled towards the answer that came next, and pushed away from the one that was expected.

*Three more words land in random places: car, van, and the ferret in gold. Sentences stream down the right edge. After the question, everything freezes.*

Now let's add "car", "van" and the ferret, and let the text run. The cat slept, the car parked, the ferret chased. Each sentence tugs on one word, and none of them ever mentions two. Where do you think the ferret will go?

**[pause, two seconds, then four seconds of movement: only the tugs, each word drawing a glowing trail]**

*"Cat" and "ferret" have come to rest side by side, "car" and "van" on the other side, and the camera moves in on the two. "the only rule: towards the word that came next, away from the expected one". Back out, and the two trails replay, one white, one gold, and curve into each other.*

It ends up beside the cat, pointing almost the same way, and yet nothing in here has ever compared the two. The cat was tugged about by its own sentences, and the ferret by its own. But those sentences carry on in the same ways, so the two were being pulled towards the same spot all along.

## 6 · Only the cat

*The same plane, at rest. A new tile, "pounced", and at the centre a small ring, an arrow with no length. Two sets of bars for "pounced": cat 17%, ferret 19%. A gold frame and a question mark sit on the ferret's bar.* the cat pounced *stacks up five times.*

So now we can run our test. Here's a new word that could come next, "pounced". It starts with no direction at all, and from now on the answer arrows can move too. I'll show the machine a single sentence, "the cat pounced", five times over, and not a word about ferrets. What happens to the ferret?

**[pause, three seconds: everything holds]**

*The five sentences drop in one by one. "Pounced" grows out of the centre and swings towards the cat, and a warm light, the ground it wins, spreads around its tip. The cat's bar climbs to 40%. The ferret's bar still waits at 19%, with a question mark. Then it climbs too, to 39%, and the light covers both words: "0 sentences about the ferret". The shot to remember.*

For the cat, "pounced" climbs from seventeen percent to forty, as you'd expect. But for the ferret, it has gone from nineteen to thirty-nine, and the machine has never read that sentence.

*The camera moves in on the arrow and the two dots in its light. Then the bar for the car: 9% sinks to 3%.*

The arrow for "pounced" has grown towards the cat, and the ferret is standing right there.

*The two strips:* the cat chased the ▢ *and* the ferret chased the ▢, *with threads to their stars. Three pairs end on the same star, the fourth on two that almost touch. Two sets of bars, nearly alike. Tag: "illustration: invented positions and chances".*

And that's what you did at the start. Of the four rows for "the ferret chased the", three are the same as they were for the cat, and the fourth is close, so out comes nearly the same guess. What it learns about cats, it also believes about ferrets, for better or worse.

## 7 · Reading the sky

*The map again, with "across = ?" and "up = ?" on its axes, both crossed out. Everything on it turns, words, arrows and light together. The two numbers beside "cat" spin, and the bars beside them stand still.*

You may wonder what "across" and "up" stand for here, and usually it's nothing. If I turn the whole thing, words and answers together, all the numbers change, but no shadow does, so neither does any guess.

*The four stars become a whole sky in three dimensions, all at random. On the right, empty axes: "average surprise (the loss)" against "training time". Then "50,257" over a row of equal bars. Citation: Radford et al. 2019.*

At full size, every word starts in a random place, and we can work out the surprise before we press run. GPT-2 chooses between fifty thousand two hundred and fifty-seven words and pieces of words, called tokens. If it knows nothing and gives them all the same chance, how surprised will it be?

**[pause, three seconds]**

*The row folds in half again and again, and each fold lays a gold brick on a stack: 15.6 bits. The unit flips, the stack keeps its height, and it reads 10.8. A gold ring lands on the axis.*

To get from fifty thousand choices down to one, you cut them in half between fifteen and sixteen times, and each cut is one bit. Most training programs count in powers of e, which makes it ten point eight. That's where the curve should start, and if yours starts far above it, something is wrong.

*Press run. The curve leaves the ring and falls, and in step with it words stream past each other into neighbourhoods. Labels surface: Monday, bread, kitchen. Tag: "illustration: invented word positions and curve".*

This is a sketch of what you'd see.

**[pause, five seconds]**

*The gold star curves in beside the cat, and its whole trail lights up.*

You'd expect the common words to settle first, because the text tugs at them all the time. The ferret only turns up once in a while, so it comes in late.

*The sky flat from the front, full of words, inside a frame like a map. "Thursday" and "cheese" almost touch.*

But be careful with pictures like mine. Here's "Thursday", right next to "cheese". What are they doing together?

**[pause, two seconds]**

*The frame falls away and the camera swings a quarter turn through the stars. The one neighbourhood stretches into two, days on one side, food far off on the other.*

They aren't together at all, because one is far behind the other, and your screen only shows a flat shadow of the sky. The smallest GPT-2 has seven hundred and sixty-eight dimensions, so a map of it leaves nearly everything out.

## 8 · One star per word

*Two sentences:* the ferret chased the mouse *and* click the left mouse button. *Both "mouse" tiles send a thread to one star, which is tugged both ways and hangs in the empty space between the animals and "keyboard, screen, printer".*

Our machine still has two big gaps. One of these mice has fur and the other has buttons, and yet they share a single row, so the word is tugged both ways, and settles in between, where neither belongs.

*A long sentence runs through a frame five words wide, each word with its row of numbers under it:* we have a ferret and when the door is open it. *The gold ferret leaves the frame and goes dark. "no ferret in here". Citation: Bengio et al. 2003.*

And it sees only a few words at a time. The largest network in the 2003 paper looked at five, so by the time we reach "the door is open, it", the ferret is gone. Closing those gaps takes us well into Part Two.

*The strip shrinks back to the opening line:* the ferret chased the ▢. *The gap from the drawer, then the full sky behind, and the bars grow: mouse, ball, rabbit, and a long, low tail. Tag: "illustration".*

So what did you know about ferrets that the counting machine didn't? That they're a lot like cats. A machine can pick that up by reading, because words that need the same guesses end up pointing the same way, and now its answer makes sense, even for a sentence it has never seen.

*The empty tile blinks. The tallest bar leans towards it, hovers, and stops. Cut to black. End card: "Next: Rolling the Dice".*

It still doesn't say which word to write down, though. Surely we can just take the tallest bar?

---

## For the video description

- **Look back:** in 1.1, why did the counting machine fail on long phrases, however much text it read? And in 1.2, what does the blame tell each weight?
- **Predict it:** a model has a vocabulary of 1,000 words and knows nothing. What loss does it start at? (About 6.9 in natural units, or 10 bits.)
- **Pause and check:** the guess is (2, 1). Find an answer arrow that scores exactly zero. (For example (1, −2), at a right angle to it.)
- **Try it:** train word vectors on a small book, and list the nearest neighbours of ten words before and after.
- **Fine print:** the sky and the four moving words are illustrations with invented positions. The four words, and the test with "pounced", follow the real rule for the step, in our own small example, where a word's own arrow is the guess. Turning everything together changes nothing in that example; in a full network the next layer can undo a turn of the word table. Real scores also include a constant for each word. Here every word has two separate sets of numbers, one for being read and one for being guessed, as in the 2003 network; GPT-2 uses one table for both. In 2003, the best counting model, which already sorted words into groups, had a perplexity of 312 on unseen text from the Brown corpus, and the network 276 (lower is better). In a real network from 2011, trained on a close cousin of our game, the words nearest to "France" were Austria, Belgium and Germany. The nearest to "reddish" was "greenish", so near means used in the same way, not meaning the same. That network learned to tell real passages from ones whose middle word had been swapped.
- **Read a page:** page 1139 of Bengio et al., with the cat that is walking in the bedroom.
- **Papers:** Bengio et al. 2003, [A Neural Probabilistic Language Model](https://www.jmlr.org/papers/v3/bengio03a.html) · Collobert et al. 2011, [arXiv:1103.0398](https://arxiv.org/abs/1103.0398) · Radford et al. 2019, [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
