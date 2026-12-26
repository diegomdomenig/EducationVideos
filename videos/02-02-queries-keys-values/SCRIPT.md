# 2.2 · Queries, Keys and Values

- **Draft 1.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- The six-number rivers, the arrows and the beams are a toy with numbers chosen by hand. They carry the tag "illustration", and [`experiments/toy.py`](experiments/toy.py) checks every sum. The percentages and the count in section 10 are GPT-2 small's own. Three sets of real data are still missing and marked **GAP**; [`experiments/real_model.py`](experiments/real_model.py) will make them. Everything else is sourced in [`FACTS.md`](FACTS.md).

**Objects that return**

- **The strip and the rivers** of 2.1: word tiles at the bottom, one blue river over each. In the toy, a river opens into a column of six labelled cells.
- **The plane.** One flat plane with "bottle" pointing right and "cup" pointing up. Queries (orange, open head) and keys (teal, solid head) live in it together.
- **The beams.** They run from the asking word back to the words that answer. Brightness is the weight. Violet blocks, the values, travel along them.
- **The relay.** One violet light climbs through three blocks in three hops and ends at "was". This is the shot to remember, in section 8. It returns at the end.
- **White bars** are probabilities. Gold marks "was" and whatever the voice is talking about.

---

# Chapter one: asking and being found

## 1 · The same word twice

*Within half a second: the strip, two copies, one above the other.* She poured water from the bottle into the cup until the cup was ▢ *and, below it, the same twelve words and an empty tile, with the second "cup" face down.*

"She poured water from the bottle into the cup until the cup was", and you've probably finished that sentence before I could. The cup was full.

*The face-down tile flips:* bottle. *It glows for a moment.*

Now let me change a single word near the end, so that it says "until the bottle was". This time you'd say "empty".

**[pause]**

*A blue river rises over each "was". At their feet, two columns of cells slide together and match, cell for cell. Label: "was, in place 13". At the top, the two rivers run into two dark, empty sets of bars.*

For the machine from the last video, that's a harder trick than it looks. It reads its guess off the river above the last word, and the last word is "was" in both sentences, in thirteenth place both times. So the same seven hundred and sixty-eight numbers go in at the bottom, down to the last digit, and yet the answers at the top should be opposites.

*Between foot and top, a stretch of both rivers goes dark, with a question mark. Faint beams reach towards it from the left and don't connect.*

Somewhere on the way up, something has to reach "was" from the rest of the sentence. We know roughly how, because a word can look back at the others and take a weighted average of them. But who decides the weights?

*Title. Behind it, an orange arrow, a teal arrow and a small violet block, unlabelled.*

The answer is the heart of the transformer, and it has three parts, called queries, keys and values. I'd like to get there by trying the obvious thing first and repairing it each time it breaks. By the end you'll be able to work out attention by hand, and then we'll try both sentences on a real model.

## 2 · Who looks like me?

*The first sentence. The gold edge moves from "was" one step to the left, to the second "cup". Then a long faint arc back to the first "cup".*

Let's start one step before "was", with the second "cup". If that word knew what had happened to its cup, "was" could learn it from there. And the sentence does say what happened, but further back, where the water goes into the cup for the first time. So the second "cup" has to find the first one.

*Eight tiles sink away. Five remain and close up:* bottle · into · cup · until · cup. *Over each, a river opens into six cells, with the names at the left edge: bottle, cup, small word, late, fuller, emptier. Tag, from here on: "illustration: numbers chosen by hand".*

To keep it small enough for paper, I'll drop all but five of the words, and give each of them a river of just six numbers. I've also given those numbers names, which a real model never does. They say whether the word is a bottle, a cup or one of the small words, whether it comes late in the sentence, and whether the thing is getting fuller or emptier.

*Cells light up: first "bottle": bottle 1, emptier 1. First "cup": cup 1, fuller 1. Second "cup": cup 1, late 1. Its last two cells are empty and pulse.*

Let's say that an earlier block has already told the first "cup" that it's getting fuller, and "bottle" that it's getting emptier. The second "cup" only knows that it's a cup and that it comes late. We want to fill in one of those two empty cells.

*The column of the second "cup" slides left along the row and lies against each of the others. Matching cells flash and their product drops into a score under the word.*

We need a score for each word. The translators had a small helper network for that, but we already know something simpler that tells us how well two lists of numbers agree. That's the dot product, where you the matching numbers and add them up. So let's compare the second "cup" with every word just as it is.

*Scores appear: bottle 0, into 0, cup 1, until 1. The last one, under the asker itself, stays blank.*

"Bottle" gets zero, and so does "into". The first "cup" gets one, because they're both cups, but "until" gets one as well, because they both come late. Which leaves one word that we haven't scored yet.

**[pause, two seconds]**

*The column lies on top of itself. Two cells flash: 2. A softmax turns the scores into beam widths: 7%, 7%, 18%, 18%, 50%. The fattest beam makes a small loop back into the asker.*

The best match for this word is the word itself, with a score of two. After a softmax, half of its attention goes to itself, and the "cup" we wanted gets no more than "until".

The trouble is that we've been asking which words look like me. That's hardly ever what a word needs, because what you are and what you're looking for are two different things.

## 3 · What am I looking for?

*The six cells of the second "cup" stand at the left. A small grid of weights slides in beside them, two columns, six rows, one-colour scale. The river stays blue and untouched; a copy of its numbers runs through the grid, and two orange cells come out: 1, 2.*

So let's allow every word to say what it's looking for, in a list of its own. It makes that list out of its river, with a table of weights, and each number that comes out is a weighted sum of the numbers in the river, just like the nodes in our second video. The result is called the word's query.

*Close on the grid. Each row has the name of a cell. The rows "cup": 1, 2 and "late": 0, 0 light up, slide out and add: 1, 2. The other four rows stay dark.*

With rivers as plain as ours, you can do this in your head. Only two cells are switched on, "cup" and "late", so we take those two rows of the table and add them up. The row for "cup" says one, two, and the row for "late" says nought, nought, because I don't want the place to change the question.

*The plane opens. "bottle" along the right, "cup" along the top. The two orange numbers become an arrow with an open head, from the centre to (1, 2).*

My queries have two numbers, so that we can draw them as arrows. In this plane, I've chosen right to mean "bottle" and up to mean "cup". So our query goes one to the right and two up, which you could read as "I'm looking for a cup, or failing that, something like it".

*"bottle" is held up in place of the last word. The same grid, not moved, now gives 2, 1. A ghost arrow at (2, 1). Then "cup" returns.*

There's only one such table, and every word goes through it. But since a different river goes in, a different question comes out, and if the last word had been "bottle", its arrow would have leaned over to the right.

## 4 · How do I want to be found?

*The orange pair is held against the six-cell column of the first "cup". Two cells against six. They don't fit; the pair slides up and down and finds no place.*

Now, what do we compare the question with? The query has two numbers and a river has six, so they don't even fit together.

*The orange pair stretches into a long orange column of 768 cells beside a blue one of the same length. It fits. Then copies: one pair for every two words, until the screen is a thicket.*

We could make the query as long as the river, and that would actually work. But a real river has seven hundred and sixty-eight numbers and carries everything the word has picked up so far, and we'd be comparing all of it for every single pair of words. It would be much cheaper if each word also wore a short label, written for whoever is searching.

*A second grid, same shape, different shades. All five rivers send copies through it, and a teal pair comes out under each word. In the plane, five teal arrows with solid heads grow from the centre: bottle (2, 0), cup (0, 2), into (−1, 0), until (−2, −1), second cup (−1, 1). Labels sit outside the heads.*

That label is the second list, and it's called the key. It comes from the same river through a second table, and it lands in the same plane as the queries. So the key of "bottle" points right, and the key of the first "cup" points straight up. The small words point away to the left, where nobody's question is going.

*The arrows of the first and second "cup" compared. The row "late" of the grid lights up, −1, −1, and moves the second tip down and to the left:* (0, 2) + (−1, −1) = (−1, 1).

The second "cup" has a key too, but here the row for "late" isn't empty. It says minus one, minus one, so it pulls the arrow back from nought, two to minus one, one, and that makes earlier words easier to find than late ones.

*Two words, A and B, with one arrow each and a beam between them. The scores at both ends always match. Then the arrows split into orange and teal, and the two scores come apart: 4 and 1.*

You might wonder why we don't use one arrow for both jobs. If we did, every match would be mutual, so whenever "was" needs "cup", "cup" would need "was" just as badly. With one arrow for asking and another for being found, looking can be a one-way street.

---

# Chapter two: one lookup by hand

## 5 · Five scores

*Clean plane. Only the orange query (1, 2) and five teal keys. The query swings in from the right like the hand of a clock, and each key brightens as it passes and dims again. It stops at (1, 2).*

Now we have everything we need to work out who gets looked at. We take the query of the second "cup" and compare it with each of the five keys, and the longer the shadow a key casts along it, the higher the score.

*A paper-like table at the right: word, key, sum, score. First line fills:* bottle (2, 0): 1 × 2 + 2 × 0 = 2.

For "bottle", it's one times two, plus two times nought, which makes two. Try the next one yourself. The query is one, two, and the key of the first "cup" is nought, two.

*Second line:* cup (0, 2): 1 × 0 + 2 × 2 = ▢. **[pause, three seconds]** *4. Then the other three lines:* itself 1, into −1, until −4.

It comes out at four, the highest of them all. The word itself gets only one this time, and the small words end up below zero.

*The scores pass through e to the score: 54.6, 7.4, 2.7, 0.4, 0.02. They stack into one column, total 65.1, which is squeezed to height one: 84%, 11%, 4%, 1%, 0%.*

Then comes the softmax, as before. We raise e to the power of each score, so that four becomes about fifty-five, two becomes a little over seven, one becomes nearly three, and the other two hardly count. Together that's sixty-five. So the first "cup" gets fifty-five parts out of sixty-five, which is about eighty-four percent.

*Back to the five words. The weights become beams from the second "cup". The loop into itself has shrunk to a hair. The beam to "bottle" is thin but visible.*

"Bottle" gets eleven percent, because my question also asked a little for things like a cup, and four percent stays at home. So nothing here picks a winner. Everybody gets a share, which is what lets the blame flow back and tune the tables, as we saw with the suitcases.

## 6 · What do I hand over?

*The bright beam from the first "cup". At its left end, that word's column of six cells. A copy of the whole column starts to slide along the beam and gets stuck halfway.*

So the beams are in place, but what should travel along them? The obvious thing is to send the whole river. If we did that, the second "cup" would mostly be told that it's a cup, which it knew already.

*The column is pulled back. The teal key tries to go instead: (0, 2). It arrives and says "cup". The asker's "cup" cell shrugs.*

What about sending the key? That would be worse, because the key says nothing except "cup", and that's what we were searching by. When you look somebody up in a phone book, you search by the name, but you didn't come for the name. You came for the number.

*A third grid, violet edge. The six cells of the first "cup" go through it. Only the last two rows of the grid are lit. Out come two violet cells, (1, 0): "fuller 1, emptier 0". They pack into a small violet block at the foot of the beam. The same for "bottle": (0, 1). The other three blocks are (0, 0) and stay hollow.*

So every word gets a third list with what it has to say, and a third table to make it. That's the value. My table reads the last two cells and ignores the others, so the first "cup" hands over a one for "fuller", and "bottle" hands over a one for "emptier". The other three have nothing to say on the subject.

*The blocks travel along the beams and shrink by the weight: 0.84 × (1, 0) and 0.11 × (0, 1). They meet over the second "cup" and add up: (0.84, 0.11). The sum drops into the empty cells of its river.*

Now each value is multiplied by its share, and we add them up. We get nought point eight four for "fuller" and nought point one one for "emptier", and that's added to the river of the second "cup".

*Hold. The second "cup" with its cells filled: cup 1, late 1, fuller 0.84, emptier 0.11.*

It went in knowing only that it was a cup, and it comes out as a cup that's getting fuller.

*Three small cards beside the three grids: "Query: what am I looking for?" "Key: how can I be found?" "Value: what do I hand over?"*

And that's attention. The query is what a word is looking for, the key is how it can be found, and the value is what it says once it has been found.

## 7 · Change one word

*The same five words. The gold tile at the end lifts off. "bottle" hangs above the gap and hasn't dropped yet. The four other rivers, their keys and values, stand still.*

Now let's change the last word to "bottle", and leave the first four words and all three tables exactly as they are. Before we run it, what do you think will move?

**[pause, three seconds]**

*The tile drops. In the plane, the orange arrow swings from (1, 2) to (2, 1). Its shadowed partner changes from the key that points up to the key that points right. The four teal arrows on the left don't move. The asker's own short key moves too, from (−1, 1) to (1, −1), dimmed.*

The new word brings its own key, but the four words before it keep theirs, and so the real change is the question. The arrow swings to the right, away from "cup" and towards "bottle".

*The bright beam lets go of "cup", sweeps left and lands on "bottle". Weights: 84% bottle, 11% cup, 4% itself. The violet sum: (0.11, 0.84).*

"Bottle" now gets the score of four and eighty-four percent of the attention, and "cup" drops to eleven. The same values are waiting at the other ends of the beams, but they're mixed the other way round, and out comes a bottle that's getting emptier.

**[pause]**

*Two results side by side, two violet arrows in one small plane, mirror images.*

Nowhere in those tables is there a rule that says "bottles end up empty". We changed one word, the question turned, and the answer flipped with it.

## 8 · Three hops

*All thirteen words return, with their rivers, and three blocks stacked above, dark. The "was" at the end has its gold edge. Its river is unchanged so far.*

But the word at the end still doesn't know. And I also owe you an explanation, because I simply told you that the first "cup" knew it was getting fuller. It turns out that both can be settled with the move we already have. The machine is a stack of blocks, and each has its own tables, so each can ask a different question.

*Block 1 lights. From the first "cup", an orange arrow looks back and a beam lands on "into". A violet light leaves "into" and lands in the river of "cup".*

Suppose that in one block, the first "cup" looks for the small word in front of it, and finds "into". So something is going into this cup.

*Block 2 lights. The light rises in the river of the first "cup" and jumps along a long beam to the second "cup". The plane from before flickers in the background.*

In a later block, the second "cup" looks for an earlier "cup", which is the lookup that we've just done by hand.

*Block 3 lights. A short beam from "was" to the second "cup". The light hops over and turns the gold-edged river bright.*

And in a block above that, "was" looks for the thing just before it, and finds a cup that already knows what happened to it.

*The shot to remember. Everything dims but the route. The violet light starts again at "into", at the bottom left, and climbs in three hops to "was": up its river, across, up, across, up, across. At the top, the bar for "full" grows. No narration.*

**[pause, four seconds]**

*The tile flips to "bottle". The route goes dark and a new one lights: from → bottle → bottle → was. The bar for "empty" grows. Tag: "illustration: one possible route".*

**[pause, three seconds]**

If you change that one word, the message starts somewhere else. It sets out from "from", passes through the two bottles, and arrives at the same "was" with the opposite news.

I should say that this route is my invention. It shows that three lookups are enough, but a trained network finds its own way, and it may well be a messier one.

---

# Chapter three: all of them at once

## 9 · One line of algebra

*The five words again, now each with an orange pair. The pairs turn sideways and stack into a grid of five rows and two columns: Q. The teal pairs stack into K, the violet pairs into V. Shapes beside them: 5 × 2.*

So far we've followed one word at a time, but in the machine every word asks its question at the same moment. We can write that down by stacking things up. Put all the queries in one grid with a row for each word and call it Q, and do the same with the keys and the values.

*K tips over onto its side. Rows of Q sweep across the columns of K, and a 5 × 5 grid fills with scores. The bottom row lights: 2, −1, 4, −4, 1.*

If we multiply Q by K turned on its side, we get every query against every key, which makes twenty-five scores in a single step. Here in the bottom row are the five that we worked out by hand.

*Softmax sweeps down the grid, row by row. Bottom row: 11%, 1%, 84%, 0%, 4%. The grid meets V, and the 5 × 2 result appears; its bottom row is (0.84, 0.11).*

Then the softmax turns each row into shares, and multiplying by V does all the weighted sums.

*The formula assembles from the pieces themselves:* softmax(Q Kᵀ) V. *Each symbol sits under its grid. In the corner, the page of the 2017 paper with equation 1, and a small grey ring round the division: "video 2.4".*

This is the famous line from the 2017 paper, and it says exactly what we did by hand: compare the questions with the labels, turn the scores into shares, and mix what's handed over. Their version has one more small thing in it, a division, which starts to matter when the arrows get long. We'll get to it in two videos.

*One blue river at the centre. Three grids around it, an orange, a teal and a violet view coming out. Beneath: "768 → 64".*

It's easy to look at that formula and think that three different things go in. But only the rivers go in, and Q, K and V are three views of the same river. In the small GPT-2 each of these lists has sixty-four numbers, and a fourth table writes the result back at the river's full width, which I did quietly when I dropped our two numbers into the right cells.

*The three grids go grey and noisy. Blame arrows run down from a set of white bars, through the beams, into the grids. The noise settles into patterns with no names on them.*

And I chose the tables here, but in a real model nobody does. They start out random, and they're tuned by the blame from guessing the next word, over and over again.

## 10 · Sixty sentences

*Black. The first sentence on the strip, all thirteen words. Corner tag: "GPT-2 small, 2019". Two empty slots for bars: full, empty.*

So let's go and ask a real one. Here's GPT-2 with our first sentence, the one that ends with "until the cup was".

*White bars rise: full 11.8%, empty 8.5%.*

It gives nearly twelve percent to "full", and eight and a half to "empty". Now we change that one word to "bottle".

**[pause, two seconds]**

*The tile flips. The bars slide past each other: empty 15.5%, full 9.5%.*

"Empty" goes up to fifteen and a half, and "full" drops to nine and a half. It isn't a landslide, but the order has flipped.

*The two rivers over "was" from section 1. Identical at the foot, different bars on top. In between, only the galleries stay lit.*

And we know how that must have happened. The river of "was" starts out the same in both sentences, and attention is the only place where anything can cross from one word to another. So whatever made the difference came along those beams.

*The sentence, with four of its words turned into slots that roll: She / He / I / Tom; water / milk / coffee; bottle / jug / bucket / pot; cup / glass / bowl. A counter: "60 versions".*

One sentence could be luck, though, especially one that we picked. So take sixty versions of it, with other people, other drinks and other containers. For each one we ask whether naming the container that was poured from moves the model towards "empty", compared with naming the one that was poured into. If it had no idea, you'd expect about thirty out of sixty. What's your guess?

**[pause, three seconds]**

*Sixty small tiles light one by one. 49 white, 11 with a red cross. **GAP A:** the real pair of odds for each version, so that every tile can be a short line from "poured into" to "poured from", sorted by size. Until then only the count is shown.*

It goes the right way in forty-nine of them, and in the other eleven it goes the wrong way. These sentences are all close cousins, so I wouldn't read too much into the exact number, but the shift is there most of the time, and it's clearly not reliable.

*A pair of scales. On one side the route of light from section 8, on the other the single word "bottle" with a faint "empty" stuck to it.*

There's also a duller explanation that you may have thought of already. Perhaps bottles just turn up empty more often than cups do in the text it has read, and the pouring has nothing to do with it. Our sixty sentences can't tell those two apart, because we always poured out of the bottle and never into it.

*The strip turns round:* She poured water from the cup into the bottle until the bottle was ▢. *Two empty slots for bars. **GAP C:** the same test with the pouring reversed. When the numbers exist, the next paragraph is replaced by the result, whichever way it comes out.*

To find out, you'd have to pour the other way, from the cup into the bottle, and see whether the bars turn round with the sentence. It's a good habit with any demonstration like this one, to ask what else would have given the same result.

## 11 · What the labels leave out

*The three cards from section 6: "looking for", "found by", "hand over". They hang over the toy, then drift over a real, unlabelled grid of weights and find nothing to hold on to.*

I've been telling this as if words ask questions and hand each other notes. That's a good way to remember the sums, but in a real model nobody labels the cells, and it's hard to say what most of these lookups are for.

*A lit sheet: Wang et al. 2022, page 4, the title and one line of the diagram. A short strip:* When Mary and John went to the store, John gave a drink to ▢. *A beam runs from the second "John" to the first. Then a beam from one word to the word right before it.*

Sometimes you can tell, though. In 2022, a group at Redwood Research took this same small GPT-2 apart, on sentences about people such as Mary and John. They found pieces of its attention that look back from a repeated name to its earlier mention, and other pieces that mostly look at the word right before.

*A violet block on the first beam opens. Inside, where we'd expect "John", it says "place 4", with a question mark. **GAP B:** the same pieces, drawn on our own sentence.*

So two of the lookups that I made up do have relatives in there. And what do they think is handed over, when "John" finds "John"? Not the name, but roughly where it was. You're found by one thing, and you say another.

*The two sentences from the beginning, one above the other, each with its route of light. Both end at "was". The bars above: full, empty.*

And that's how the end of a sentence finds out what happened at the beginning. "Was" goes in knowing nothing, but it can ask, and it can be told by words that have asked before it.

*The 5 × 5 grid returns. The bottom row dims. The top row lights up, the row of the very first word, "bottle", with beams running right, to words that come after it.*

There's one row of our grid that I'd like you to look at before next time. When we flew over the machine, I said that words only look to the left. But the very first word asks its question too, and nothing in our formula stops it from finding its answer further on. With a finished sentence in front of us, that seems harmless. So what would go wrong if we trained a model like that to guess the next word?

*The beams to the right flicker red once. End card: "Next: No Peeking".*

---

## For the video description

- **Look back:** in 1.3, what does the shadow of one arrow along another measure? And in 1.8, why did we open all the suitcases instead of the best one?
- **Pause and check:** the last word is "cup" again, but its query is now (0, 2). Which scores do you get, and does "bottle" still get a share? (Scores 0, 0, 4, −2 and 2. "Bottle" gets about 2%, and "cup" about 85%.)
- **Try it:** work out the five-word example by hand, with "cup" and then with "bottle" at the end, and check it in ten lines of code. Ours is in the repository.
- **Fine print:** the five-word example is invented, down to the names of its cells. We left out three things that a real block has: normalisation before the tables, a constant added to each sum, and the rule that words only look to the left, which is the next video. Pieces of attention are called heads, and there are twelve in each block of the small GPT-2 (video 2.4). "The right way" in section 10 means that the odds of "empty" against "full" are higher after the container that was poured from.
- **Read a page:** page 4 of *Attention Is All You Need*, with equation 1.
- **Papers:** Vaswani et al. 2017, *Attention Is All You Need*, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) · Wang et al. 2022, *Interpretability in the Wild*, [arXiv:2211.00593](https://arxiv.org/abs/2211.00593) · Radford et al. 2019, [*Language Models are Unsupervised Multitask Learners*](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf)
- **Another way in:** 3Blue1Brown, [*Attention in transformers*](https://www.3blue1brown.com/lessons/attention)
