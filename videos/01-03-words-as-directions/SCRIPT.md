# 1.3 · Words as Directions

**Draft 2, as voiced and animated.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
Everything sourced is in [`FACTS.md`](FACTS.md). Pictures marked *illustration* use invented positions or numbers, from the scripts in [`experiments/`](experiments).

**Objects that return:** the **counter** (a drawer of record cards), the **sky** (every word a point of light, the ferret always gold), and the **answer arrows** (one per possible next word). A star is a word being read. An arrow is a word being guessed. The two never share a shape.

---

## 1 · The missing card

*Within half a second: a long, dim drawer of record cards, seen from slightly above, running off into the dark. A sentence types itself above it on a strip of word tiles:* the cat chased the ▢. *A card flips up out of the drawer and lights. On it, short tally bars:* mouse, ball, dog, bird.

Here's the counting model from the first video, now with whole words instead of letters. Give it a phrase, and it finds the card for that phrase and reads off what came next.

The cat chased the... mouse. Or the ball. Or the dog.

Now change one word.

*The tile "cat" flips over and becomes "ferret", in gold. The card drops back. The drawer riffles, card after card, faster, to the very end, and stops at a gap. Nothing is there. The bars above the empty tile are flat lines.*

The ferret chased the...

Nothing. In all the text it counted, those four words never appeared in a row. There is no card.

But before this series, you'd probably never read that sentence either. So, what comes next?

**[pause, three seconds]**

*In the gap where the card should be, faint handwritten guesses appear:* rabbit, mouse, ball.

Something small and quick, perhaps. A rabbit. A mouse. You had no trouble at all.

What do you know that the counter doesn't?

*The gold word "ferret" lifts off the strip, shrinks to a point of light, and the drawer falls away beneath it into a dark sky. Title.*

## 2 · Every word a stranger

*Back to the drawer. The end of the long card is torn off, leaving a shorter one:* chased the ▢. *The gold tile goes dark.*

In the first video, we patched this. If the long phrase is missing, lean on a shorter one: "chased the". It works surprisingly well. But look what it does. It handles the ferret by forgetting the ferret.

The real trouble is deeper. To a counter, a word is only a label.

*A tall column of small lamps, one per word, running off the top and bottom of the screen. For "cat", one lamp lights. For "ferret", a different one. For "Tuesday", another.*

Picture a row of lamps, one for each word in the language. "Cat" switches on one. "Ferret", another. "Tuesday", a third.

*Three of the lamps become three axes at right angles. A point sits at the tip of each: cat, ferret, Tuesday. Lines join them into a triangle. The camera circles until we face it head on. Three equal sides, and a tick mark lands on each.*

Now make each lamp its own direction, and see where the three words land. The triangle has equal sides. The cat is exactly as far from the ferret as it is from Tuesday. And so is every other pair of words in the language.

So whatever the counter learns about cats, it learns about cats alone.

## 3 · Give each word a place

*The three axes dissolve. The points come loose and float. "Cat" and "ferret" drift near each other, "Tuesday" sails away.*

What if words could have neighbours?

Give every word a place in some space. Then "cat" and "ferret" could sit close together, and whatever we learn in one spot would carry over to the spots around it.

*The first page of the 2003 paper as a lit sheet. The authors' names, then the example sentence on its third page, highlighted.*

The idea of describing things by patterns of numbers is older. But in 2003, a team in Montreal led by Yoshua Bengio made it work for predicting real text. They offered this example.

*Large, on tiles:* The cat is walking in the bedroom. *Under six of the tiles, a second tile fades in:* a, dog, was, running, a, room. *One thread of light enters at the left. At each pair of tiles it splits: 2, 4, 8, 16, 32, 64, with a counter. The threads fan out into 64 separate ends at the right edge.*

"The cat is walking in the bedroom." Suppose the model has read that one sentence. And suppose "dog" sits near "cat", "running" near "walking", "room" near "bedroom". Then this sentence also says something about a dog running in a room.

Six words, each with one neighbour. Read one sentence, and you've learned a little about sixty-four of them.

*One thread settles on* "A dog was running in a room". *Hold.*

That's the prize. But who decides that a cat belongs next to a dog? Somebody would have to place every word by hand.

**[pause]**

In that 2003 model, nobody did. They started every word in a random place.

## 4 · One score from two arrows

*A tall table of numbers: rows labelled with words, each row a strip of small cells, dim and bright. The lamp column from section 2 stands beside it. The lamp for "cat" lights, and a beam runs straight across and lifts out one row.*

First, the machine. A big table, with one row of numbers for every word. To look up "cat", take out cat's row. That row is the word's embedding. So what number is a ferret? Not one number. A whole row of them.

*The lamp column locks onto the left edge of the table, and wires appear: it is the first layer of the network from 1.2, with a single input switched on.*

This is the first layer of a neural network, where only one input is switched on. So the numbers in the table are weights, like any others.

*The row's first two numbers become an arrow on a plane, its tip a point of light. The rest of the row stays on screen, greyed.*

And a row of numbers is also a place. Two numbers are a point on a flat page, or an arrow from the centre to that point. Three numbers, a point in a room. Real tables use hundreds. We can't draw that, but the arithmetic is the same.

*Rows for* the, ferret, chased, the *line up side by side at the bottom and feed a network with a bend above them. One white arrow leaves at the top. Then a fan of thin grey arrows, each labelled with a possible next word.*

To predict, line up the rows for the last few words and feed them through the network. Out comes one new arrow. Call it the model's guess.

Every word that could come next has an arrow too. This is a second one, separate from its row in the table. The row is for when a word is read. This one is for when it's guessed. Call it the word's answer arrow.

We want a high score when the guess and the answer agree. So, how do you score the agreement of two arrows?

*Clean stage. The guess arrow, white, points along (2, 1). One answer arrow, "mouse", light grey and bright. A light shines square onto the guess, and the answer casts a gold shadow along it. Beside them, a vertical score bar with zero in the middle.*

Shine a light straight down onto one arrow, and look at the shadow the other one casts along it.

*The answer arrow swings slowly round like the hand of a clock. Pointing the same way: long shadow, bar high. At a right angle: the shadow shrinks to a dot, bar at zero. Past that: the shadow falls behind the start, turns dim, and the bar goes below zero.*

Pointing the same way, a long shadow and a high score. Now keep turning. What's the score at a right angle?

**[pause, two seconds]**

No shadow at all. Zero. Pointing away, the shadow falls behind, and the score turns negative.

Take the length of the shadow, times the length of the arrow it falls on. That's called the dot product.

*The arrows' coordinates appear at their tips: (2, 1) and (0.4, 1.2). The matching pairs slide together:* 2 × 0.4 + 1 × 1.2 = 2. *The score bar lands on 2 at the same moment. A tiny flash links it to the weighted sum of a neuron from 1.2.*

You never need to measure a shadow. Multiply the matching numbers, and add them up. It's the same answer, in two dimensions or in hundreds. It's also the weighted sum you met in the last video. Every one of those was quietly asking: how far does one arrow reach along the other?

Keep this picture. We'll need it often.

*Three answer arrows now: mouse, ball, parliament. Three score bars: 2, 1, −2. They stand on a zero line, one hanging below it.*

So each possible next word gets a score. Mouse, two. Ball, one. Parliament, minus two. These raw scores are called logits. They aren't probabilities. One is negative, and they don't add up to one.

*The bars pass through a curve, e to the score. Each comes out positive: 7.4, 2.7, 0.1. Then all three are squeezed into one column of height one: 72%, 27%, 1%.*

Last time, each extra point doubled the odds. Most real networks multiply by about two point seven instead, a number called e. So raise e to the power of each score, which makes everything positive. Then divide by the total. Seventy-two percent, twenty-seven, one. This is called softmax, and it turns any list of scores into probabilities.

## 5 · Tugged into place

*Empty dark plane. Small "illustration" tag.*

Now, how do the words find their places? Let's shrink the machine until we can watch all of it. One word goes in, and its own arrow is the guess. Nothing in between.

*Three grey answer arrows at fixed positions: chased and slept to the right, parked to the left. "Cat" is a short arrow pointing left, straight along "parked". Three probability bars: chased 4.5%, slept 4.5%, parked 91%.*

Here are three possible next words: chased, slept and parked. And here is "cat", dropped in at random. It happens to point the same way as "parked". So the model is ninety-one percent sure that after "cat" comes "parked".

*A line of text scrolls in:* the cat chased... *At the side, the surprise as in 1.1: a stack of gold bricks, one per bit. It climbs to 4.5.*

Then it reads a real sentence. The cat chased. A nasty surprise, and a large loss.

So we pass the blame back. Last time, some of it also reached the input, and we couldn't use it. Now we can. The input is a row of weights, so the row for "cat" moves too.

*Two forces on the point. A bright pull towards "chased". A push away from a hollow marker, the average guess, which sits near "parked". They combine into one arrow, and "cat" moves along it. The bars change together: chased 64%, slept 23%, parked 13%. The stack of bricks falls to 0.7.*

And the slope says something you can see. Move towards the word that really came next. Move away from what you expected. One step, and "chased" goes from about five percent to more than sixty.

*The hollow marker jumps across to near "chased". The gap between the two is the next pull, and it's visibly shorter.*

The better the guess gets, the smaller the tug.

*"Ferret" appears, gold, far from the cat. "Car" and "van" too, in wrong places. Sentences stream along the bottom:* the cat slept, the car parked, the ferret chased. *With each one, its word is tugged. All four leave fading trails.*

Now add more words, and let the text run. Each sentence tugs on one of them. Watch the ferret.

**[pause, four seconds: only the tugs, and soft clicks]**

*"Cat" and "ferret" end side by side. "Car" and "van" together on the other side.*

Nobody told the ferret to move towards the cat. No rule in here compares them at all. The ferret was tugged by its own sentences, and the cat by its own. But those sentences continue in the same ways. So they were pulled to almost the same place.

*The trails replay from the start, faint, the two paths converging. Hold.*

That's where the geometry comes from. Words that need similar predictions tend to be pulled towards similar places. The map is a by-product of guessing the next word.

*The three answer arrows, still until now, begin to sway as well.*

I held the answer arrows still, to keep the picture calm. In a real network they're learned too, at the same time.

## 6 · The first point on the curve

*Split screen. Left: a random 3D cloud of about fifty words, slowly turning, gold ferret lost inside it. Faint dust stands for the rest of the vocabulary. Right: empty axes, loss against training time. Tag: "illustration: invented word positions".*

Let's scale up. A full vocabulary, and every word in a random place. Before we press run, you can already predict the first point on this curve.

GPT-2 has fifty thousand two hundred and fifty-seven tokens in its vocabulary. A token is a word, or a piece of one. Suppose the model knows nothing, and gives every one of them the same chance. How surprised will it be, on average?

**[pause, three seconds]**

*A row of equal bars runs off both edges. The choices fold in half, and in half again, 50,257 down to 1, and each fold lays one more gold brick on a stack: 15.6 of them. Then the unit label flips, the stack keeps its height, and it reads 10.8.*

That's fifteen point six bits. Counted with e instead of two, the same surprise reads ten point eight. Most training software uses that scale.

*A gold ring lands on the axis at 10.8.*

So that's roughly where a fresh model should start. If yours starts far above that, look for a mistake before you wait a week.

*Press run. The curve starts inside the ring and falls. On the left, in sync, the cloud begins to move: streaks of light, long exposure, words streaming past each other into neighbourhoods. Labels surface as they settle: Monday, Tuesday, Friday. Bread, soup. Kitchen, attic. The curve's leading dot and the cloud brighten together. No narration for five seconds.*

Now press run. Here's a sketch of what you'd see.

**[pause, five seconds]**

*Everything is nearly still. One gold point is still crossing the dark, slowly.*

Common words settle early, because they're tugged all the time. A rare word gets fewer tugs. So the ferret comes in late.

*It arrives, right beside the cat.*

## 7 · Back to the ferret

*The strip of tiles from the opening, over the sky:* the cat chased the ▢ *and, below it,* the ferret chased the ▢. *Threads run from each tile to its point. Three pairs of threads end on exactly the same star. The fourth pair ends on two stars almost touching. Both feed the network, and two sets of bars grow, almost the same: mouse, ball, rabbit.*

So let's ask again. The ferret chased the...

It still has never seen that sentence. But three of the four words are the same as before, and the fourth is a close neighbour. Almost the same numbers go in, so almost the same guess comes out. Mouse. Ball. Rabbit.

*Beside it, the drawer with its gap, small and grey.*

The counter needed this exact phrase. The network only needed to have met the ferret somewhere, in ordinary sentences about other things. And if it never had? Then the ferret would still be sitting where it was dropped, and none of this would help.

*Scoreboard, plain. "Perplexity on unseen text, lower is better. Brown corpus, about a million words." Best counting model: 312. Neural network: 276. The network's bar slides in second.*

Did it pay off on real text? Remember perplexity: how many equally likely words the model is torn between. On a small collection of English, the best counting model, one that already sorted words into groups, scored three hundred and twelve. The network, two hundred and seventy-six. Lower is better. A clear win, but not a landslide.

## 8 · Reading the sky

*A lit sheet: two columns from Collobert et al. 2011. Left column, headed "france":* persuade, faw, blackstock, giorgi, … collation. *Right column, covered.*

Our sky was an illustration. Here's a real one, from 2011. A team trained a network to label the roles of words in a sentence. Then they asked which words had landed closest to "France". Persuade. Blackstock. Collation.

*The cover slides off the right column:* austria, belgium, germany, italy, greece.

Then they trained a network on plain text, six hundred and thirty-one million words of it, to tell real passages from ones where the middle word had been swapped. That's a close cousin of our task. Now, next to France: Austria, Belgium, Germany, Italy.

The second network read far more text, so it isn't a perfectly fair race. But it shows that neighbourhoods don't come for free with the table. They come from the text, and from the job.

*The column for "reddish":* greenish, bluish, pinkish, purplish.

And look at what "near" means. The closest word to "reddish" is "greenish". They're different colours, used in the same way. Near means used alike, not the same.

*Back to the sky, seen from the front, flat. "Thursday" and "cheese" almost touch, in what looks like one neighbourhood.*

One more warning, about every picture like this one. Why is Thursday beside the cheese?

**[pause]**

*The camera swings a quarter turn. The single neighbourhood stretches into two, days in front, food far behind. The two stars separate by most of the screen.*

It isn't. We were looking at a shadow. This space has three dimensions, and the screen has two. GPT-2's smallest version uses seven hundred and sixty-eight. Any flat map of that has to throw almost everything away.

*The small machine from section 5 returns: four stars, three answer arrows. Axes appear through it, with question marks where their names would be. Everything, stars and arrows together, rotates while the axes stay put. The coordinates written beside "cat" spin. A row of score bars beside it doesn't move at all.*

And it's tempting to ask what each axis stands for. So go back to our shrunken machine, where a word's own arrow is the guess. Now turn everything together, words and answer arrows. Every coordinate changes. Yet every score stays exactly the same, because a dot product only cares about lengths and angles.

In a full network, the next layer can undo a turn of the word table, so the same holds there. Usually, a single axis means nothing in particular.

*The axes fade out. The sky, in the role of the small machine's words, with the answer arrow "chased" laid across it like a searchlight. Each star brightens with its shadow along the arrow: the animals blaze, everything else sinks.* "illustration"

A direction can, though. In the same small machine, take the answer arrow for "chased". Score every word against it, and the things that chase light up. A direction is a question you can put to every word at once.

**[pause, two seconds]**

And a dot product is how you ask it.

## 9 · One star per word

*The word "mouse" on a tile, with its single star among the animals. Two sentences below:* the ferret chased the mouse. *and* click the left mouse button.

A table of embeddings at the start, a softmax at the end. Today's language models still have both. But this early design has two big gaps.

First, one word, one place. This mouse has fur. That mouse has buttons. Same row in the table, same star.

*The star is tugged both ways at once, between the animals and a new neighbourhood: keyboard, screen, printer. It hangs in the empty space between. One line of the 2003 paper, highlighted:* "Polysemous words are probably not well served by the model presented here".

It's tugged by both kinds of sentence, and has to settle for a compromise. The authors said so themselves. In a modern model, the table is only the starting point. Later layers move each word again, depending on its company. Getting there takes most of Part Two.

*A long sentence on a strip. A window frame five tiles wide slides along it. A gold name at the beginning leaves the frame and goes dark.*

Second, the window. Their largest network saw five words at a time. Whatever came before that was gone.

*The strip shrinks back to the opening line:* the ferret chased the ▢. *Behind it, the full sky. The bars grow: mouse, ball, rabbit, and a long, low tail of thousands more.*

But notice where we are. We started with a drawer that had no card. Now we have a machine that's never left without a guess.

And that's all it gives you: a guess, spread over every word it knows. It doesn't say which one to write down.

*The empty tile blinks. The tallest bar leans towards it, hopeful.*

Surely you just take the most likely one?

*It hovers over the empty tile and stops. The tile blinks once more. Cut to black. End card.*

---

## For the video description

- **Look back:** why did the counting model fail on long phrases, however much text it read? And what does backpropagation tell each weight?
- **Predict it:** a model has a vocabulary of 1,000 words and knows nothing. What loss does it start at? (About 6.9 in natural units, 10 bits.)
- **Try it:** train word vectors on a small book, and list the nearest neighbours of ten words before and after.
- **Fine print:** the maps and the four-word toy are illustrations with invented positions. Real scores also include a constant for each word, which we left out. Here every word has two separate sets of numbers, one for being read and one for being guessed, as in the 2003 network; some later models, GPT-2 among them, use one table for both. The neighbour lists and perplexities are from the papers below.
- **Papers:** Bengio et al. 2003, [A Neural Probabilistic Language Model](https://www.jmlr.org/papers/v3/bengio03a.html) · Collobert et al. 2011, [arXiv:1103.0398](https://arxiv.org/abs/1103.0398) · Radford et al. 2019, [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
