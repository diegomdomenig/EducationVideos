# 1.3 · Words as Directions

- **Rewrite, draft 1, before the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- The four moving words of section 5 are calculated by [`experiments/worked_numbers.py`](experiments/worked_numbers.py). The sky and its curve are placed by hand in [`experiments/simulate_map.py`](experiments/simulate_map.py) and carry the tag "illustration" on screen. Everything else is sourced in [`FACTS.md`](FACTS.md).

**Objects that return**

- **The drawer.** The counting machine as a long drawer of record cards. A gap in it means "never seen".
- **The ferret**, always gold: a gold tile, a gold row, a gold star.
- **Stars and arrows.** A word being read is a point of light, or a light arrow to that point. The machine's guess is a white arrow. The words it could choose from are grey **answer arrows**.
- **The shadow**, a gold strip that one arrow casts along another. Its label is a score.
- **The sky.** Every word a star, in three dimensions. The shot to remember is the ferret's gold trail curving in beside the cat's, first with four words, then in the full sky.
- White bars are probabilities, and gold bricks are bits of surprise, as in 1.1.

---

## 1 · The missing card

*Within half a second: a long, dim drawer of record cards, seen from slightly above, running off into the dark. Tiles above it:* the cat chased the ▢. *A card flips up and lights, with tallies: mouse, ball, dog, bird. Tag: "illustration: invented counts".*

Let's take the counting machine from the first video, and give it whole words instead of letters. If you hand it "the cat chased the", it looks up every time it has read those four words, and tells you what came next. Usually it was a mouse, sometimes a ball.

*The tile "cat" flips over and becomes "ferret", in gold. The card drops back.*

Now I'll change one word, to make it "the ferret chased the". What will it tell us?

**[pause, two seconds: the drawer riffles, card after card, faster, and stops at a gap with a dashed gold outline: "0 times"]**

It has nothing to say, because in everything it has read, those four words never stood side by side. But you've probably never read that sentence either, so what would you put next?

**[pause, three seconds]**

*In the gap, faint handwriting:* mouse … rabbit … something small.

Perhaps a mouse, or a rabbit, something small and quick. So what do you know about ferrets that the machine doesn't, and how could it find out, when all it ever does is read? The answer begins by turning words into directions.

*The gold word lifts off its tile and shrinks to a point of light. The drawer falls away beneath it into a dark sky. Title.*

## 2 · Every word a stranger

*Back to the drawer. The front of the long card is torn off, leaving a shorter one:* chased the ▢. *Its tallies:* bus, thief, mouse, ball. *Behind each, a small tile shows who did the chasing:* the boy, the police, the cat, the dog. *The gold tile goes dark.*

The quick repair is to try a shorter phrase, and it has seen "chased the" many times. But the police chase things too, and so do people who are late for the bus, and they're all on this one card. The repair only works by forgetting the ferret.

*The ferret's empty gap and the cat's full card, far apart in the drawer. A dotted line reaches from one towards the other and breaks off.*

It would do better to borrow the cat's card, since ferrets do much the same things. But to a machine that counts, a word is only a label, and "ferret" is no more like "cat" than it is like "Tuesday".

*Three axes at right angles, a point one step along each: cat, ferret, Tuesday. Lines join them, and the camera circles until the triangle faces us. A tick mark lands on each side, all equal. More axes sprout faintly in every direction.*

You can see this if you give each word an axis of its own, and put the word one step along it. The cat is then exactly as far from the ferret as it is from Tuesday, and so is every other pair of words. Nobody has a neighbour, so nothing the machine learns about cats can ever reach the ferret.

*The axes dissolve and the points float free. "Cat" and "ferret" drift together, "Tuesday" sails off. A pool of light around "cat" spreads and touches "ferret".*

So let's allow the words to sit anywhere in one shared space, with the cat and the ferret close together and Tuesday far away. If the machine works from where a word is, then what it learns in one spot carries over to the spots around it.

*Dozens of unlabelled stars rain in, thousands behind them. A hand cursor picks one up, hesitates between two places.*

The catch is that somebody has to find the right place for every word in the language.

*The first page of the 2003 paper as a lit sheet, with the names. Small line: "building on Hinton 1986, Elman 1990". The hand lets go, and the stars scatter at random. Citation: Bengio et al. 2003.*

In 2003, a team in Montreal led by Yoshua Bengio showed that you can do without that somebody. They dropped every word in a random place, trained a network to predict the next one, and let the training move the words as well. So what pulls a ferret towards a cat, if nobody tells it to?

## 3 · What number is a ferret?

*The gold tile "ferret" in front of a small network from 1.2, which has no way to take it in. One number is tried on the wire, then crossed out softly. Then a whole row of lit cells slides out from the tile.*

A network works with numbers, so what number is a ferret? A single one wouldn't say much, so let's give it a whole row.

*The row drops into a tall table, one row per word, rising out of the frame. A beam runs across and lifts out "cat", then "ferret". Label: "embedding". Tag: "illustration: invented numbers".*

The rows for all the words make one big table, and whenever the machine reads a word, it looks up its row, which is called the word's embedding.

*The first two cells of the gold row grow and slide onto a plane, across and up. A point lights at the place they name, and an arrow grows to it from the centre. The rest of the row stays, dimmed, running off to the right.*

Let's keep just the first two numbers, so that we can draw them. One says how far to go across and the other how far up, which gives us a point, or an arrow from the centre to that point. Real rows have hundreds of numbers, but the arithmetic is the same.

*Four rows, for* the, ferret, chased, the, *line up and run into the network of 1.2. One white arrow leaves at the top, "the guess". Around it opens a fan of thin grey arrows: mouse, ball, rabbit, parliament.*

For "the ferret chased the", the machine looks up four rows, feeds them into a network like the one from last time, and out comes one new arrow, its guess. Every word that could come next has an arrow waiting too, its answer arrow, and those are a second set, separate from the rows we read with. A good guess points the same way as the right answer.

## 4 · The length of a shadow

*Clean stage, the two arrows large: the guess in white, "mouse" in grey. A light shines square onto the guess, and "mouse" casts a gold shadow along it. Beside them a score bar with zero in the middle.*

So we need a score for how well two arrows agree. Shine a light straight down onto the guess, and look at the shadow the other arrow casts along it.

*The answer arrow swings slowly round like the hand of a clock. The shadow and the bar shrink together. It stops just before the right angle.*

If they point the same way, the shadow is long, and as the arrow swings away it gets shorter. What will be left of it at a right angle?

**[pause, two seconds]**

*The arrow moves on: the shadow is a dot, the bar at zero. Then it falls behind the start, and the bar goes below zero.*

Nothing at all, so that scores zero, and any further round, the shadow falls behind the guess and counts as negative.

*The shadow strip and the length of the guess multiply into the score. Label: "dot product". Coordinates appear at the tips: (2, 1) and (0.4, 1.2). Matching pairs slide together:* 2 × 0.4 + 1 × 1.2 = 2. *The bar lands on 2 at the same moment.*

Multiply the length of the shadow by the length of the guess, and you have what's called the dot product. But you never have to measure a shadow. Our guess goes two across and one up, and "mouse" goes nought point four across and one point two up. So multiply the two numbers for across, multiply the two for up, add the results, and you get two. That always agrees with the shadow.

*Three answer arrows, three bars on a zero line: mouse 2, ball 1, parliament −2, the last one hanging below. Small label: "logits, the raw scores".*

"Mouse" scores two and "ball" scores one, while "parliament" points away from our guess and gets minus two. But what we want are probabilities, which can't be negative and have to add up to one.

*The bars pass through a curve, e to the score, and come out as 7.4, 2.7 and 0.1. They stack into one column, which is squeezed to height one: 72%, 27%, 1%. Label: "softmax".*

The usual way is to take the number e, about two point seven, and raise it to the power of each score, which never comes out negative. Then divide each one by the total, and you get seventy-two percent for "mouse", twenty-seven for "ball" and one for "parliament". This step is called the softmax.

## 5 · The tug

*The machine shrinks: network and window fold away, and one plane remains. Three grey answer arrows, "chased" and "slept" to the right, "parked" to the left. Tag: "illustration: two dimensions, invented arrows".*

That's the machine, but while its arrows are random, its guesses are nonsense. To see what moves them, let's shrink it until we can watch every part. One word goes in, and its own arrow is the guess. Three words can come next, "chased", "slept" and "parked", and I'll hold their arrows still.

*"Cat" lands, a short arrow lying straight along "parked". Bars: chased 4.5%, slept 4.5%, parked 91%.*

Here's "cat", dropped in at random, and it happens to point the same way as "parked". So the machine is ninety-one percent sure that cats park.

*Tiles:* the cat chased. *Gold bricks drop: 4.5.*

Then it reads "the cat chased", which it had given less than five percent, so down come four and a half bricks of surprise.

*A thin white blame arrow runs back from the bricks, through the bars, and into the two cells of the row for "cat", which light up. On the plane, a bright pull towards "chased" and a push away from a hollow marker, the average of what was expected, near "parked". They add up to one step.*

We pass the blame backwards as we did last time, all the way to the arrow, because the numbers in the table are weights like any others. And the step down the slope is something you can see. The word gets pulled towards the answer that came next, and pushed away from the one that was expected.

*"Cat" moves. The bars change with it: chased 64%, slept 23%, parked 13%. The bricks melt to 0.7. The hollow marker jumps close to "chased", and the next pull is drawn: much shorter.*

After a single step, "chased" is up to sixty-four percent, and the next tug will be gentler.

*Three more words land in random places: car, van, and the ferret in gold, at the far side from the cat. Sentences begin to stream down the right edge. After the question, everything freezes.*

Now let's add "car", "van" and the ferret, and let the text run. The cat slept, the car parked, the ferret chased. Each sentence tugs on one word, and none of them ever mentions two. Where do you think the ferret will go?

**[pause, two seconds, then four seconds of movement: only the tugs, each word drawing a glowing trail]**

*"Cat" and "ferret" have come to rest side by side, "car" and "van" on the other side. The two trails replay from the start, one white, one gold, and curve into each other.*

It ends up right beside the cat, and yet nothing in here has ever compared the two. The cat was tugged about by its own sentences, and the ferret by its own. But those sentences carry on in the same ways, so the two were being pulled towards the same spot all along.

*A soft halo round each pair. The answer arrows, still until now, begin to sway as well.*

We never asked for a map, only for better guesses about the next word, and words that need similar guesses drifted together. In a real network the answer arrows get tugged as well.

## 6 · The first point on the curve

*The four stars become fifty, then a whole turning sky in three dimensions, all at random, the ferret lost in it. On the right, empty axes: "average surprise (the loss)" against "training time". Tag: "illustration: invented word positions and curve".*

At full size, every word starts in a random place, and we plot the average surprise as the training goes on. And we can work out where that curve starts before we press run.

*"50,257" large, over a row of equal bars that runs off both edges. Caption: "GPT-2's vocabulary". Citation: Radford et al. 2019.*

GPT-2 chooses between fifty thousand two hundred and fifty-seven words and pieces of words, called tokens. A fresh model knows nothing, so suppose it gives them all the same chance. How surprised will it be, on average?

**[pause, three seconds]**

*The row folds in half, and in half again, and each fold lays a gold brick on a stack: 15.6. The unit flips from "bits" to "natural units", the stack keeps its height, and the label reads 10.8. A gold ring lands on the axis.*

Each bit of surprise cuts the choices in half, and to get from fifty thousand down to one takes between fifteen and sixteen halvings. Most training programs count in powers of e instead, and there the same surprise reads ten point eight. So that's where the curve should start, and if yours starts far above it, you've found a mistake before waiting a week.

*Press run. The curve leaves the ring and falls. In step with it, long streaks of light, words streaming past each other into neighbourhoods. Labels surface as they settle: Monday, Friday; bread, soup; kitchen, attic. One gold star is still on its way.*

This is a sketch of what you'd see.

**[pause, five seconds]**

The common words settle early, because the text tugs at them all the time. The ferret only turns up once in a while, so it's one of the last to find its place.

*The gold star curves in beside the cat, and its whole trail lights up. Hold.*

## 7 · Ask it again

*The two strips over the sky:* the cat chased the ▢ *and* the ferret chased the ▢. *Threads run from the tiles to their stars. Three pairs end on the same star, the fourth on two that almost touch. Both sets go through the network, and two sets of bars grow, nearly alike: mouse, ball, rabbit.*

So let's ask it again. It still has never seen "the ferret chased the", but three of the four rows are the same as they were for the cat, and the fourth is close. Nearly the same numbers go in, so nearly the same guess comes out, with a mouse at the top. As long as it has met the ferret somewhere, what it learned from cats reaches the ferret too.

*A lit sheet with one column, "the closest words to france": austria, belgium, germany, italy, greece. Small line: "trained to spot a swapped word in real text". Citation: Collobert et al. 2011, Table 7.*

My sky is a drawing, but in a real network from 2011, the words nearest to "France" were Austria, Belgium and Germany.

*Back to the sky, seen flat from the front, inside a frame like a map. "Thursday" and "cheese" almost touch.*

But be careful with pictures like mine. Here's "Thursday", right next to "cheese". What are they doing together?

**[pause, two seconds]**

*The camera swings a quarter turn. The one neighbourhood stretches into two, days in front, food far behind, and the two stars separate by most of the screen.*

They aren't together at all, because one is far behind the other. The sky has three dimensions and your screen only shows its flat shadow. And the smallest GPT-2 has seven hundred and sixty-eight, so a map of it leaves nearly everything out.

## 8 · One star per word

*The table at the left, the softmax bars at the right, a dark stretch between them, "still in today's models". Then two sentences:* the ferret chased the mouse *and* click the left mouse button. *Both "mouse" tiles send a thread to one star.*

Our machine still has two big gaps, and you can see the first in these two mice. One has fur and the other has buttons, and yet they share a single row.

*The star is tugged both ways, between the animals and "keyboard, screen, printer", and hangs in the empty space between.*

So the word is tugged both ways, and settles in between, where neither belongs.

*A long sentence on a strip:* Olga has a ferret and when the door is open it … *A frame five tiles wide slides along. "Olga", in gold, leaves the frame and goes dark. Citation: Bengio et al. 2003.*

The other gap is that it sees only a few words at a time. The largest network in the 2003 paper looked at five, and whatever came before that was gone. Closing those gaps takes us well into Part Two.

*The strip shrinks back to the opening line:* the ferret chased the ▢. *The drawer with its gap lies small and grey below, the full sky behind. The bars grow: mouse, ball, rabbit, and a long, low tail of thousands more.*

So what did you know about ferrets that the machine didn't? A good part of it can be picked up from the words that follow them, and written down as a direction. And now there's always an answer, because every word gets some probability.

*The empty tile blinks. The tallest bar leans towards it.*

It still doesn't say which word to write down, though. Surely we can just take the tallest bar?

*The bar hovers over the tile and stops. The tile blinks once more. Cut to black. End card: "Next: Rolling the Dice".*

---

## For the video description

- **Look back:** in 1.1, why did the counting machine fail on long phrases, however much text it read? And in 1.2, what does the blame tell each weight?
- **Predict it:** a model has a vocabulary of 1,000 words and knows nothing. What loss does it start at? (About 6.9 in natural units, or 10 bits.)
- **Pause and check:** the guess is (2, 1). Find an answer arrow that scores exactly zero. (For example (1, −2), at a right angle to it.)
- **Try it:** train word vectors on a small book, and list the nearest neighbours of ten words before and after.
- **Do the axes mean anything?** Usually not. If you turn all the arrows of our small machine together, every coordinate changes and every score stays the same, because a dot product only depends on lengths and angles.
- **Fine print:** the sky and the four moving words are illustrations with invented positions. The four words follow the real rule for the step. Real scores also include a constant for each word. Here every word has two separate sets of numbers, one for being read and one for being guessed, as in the 2003 network; GPT-2 uses one table for both. In 2003, the best counting model, which already sorted words into groups, had a perplexity of 312 on unseen text from the Brown corpus, and the network 276 (lower is better). The nearest word to "reddish" in the 2011 network was "greenish", so near means used in the same way, not meaning the same. That network learned to tell real passages from ones whose middle word had been swapped.
- **Read a page:** page 1139 of Bengio et al., with the cat that is walking in the bedroom.
- **Papers:** Bengio et al. 2003, [A Neural Probabilistic Language Model](https://www.jmlr.org/papers/v3/bengio03a.html) · Collobert et al. 2011, [arXiv:1103.0398](https://arxiv.org/abs/1103.0398) · Radford et al. 2019, [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
