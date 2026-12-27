# 2.8 · Clock Hands: How a Model Knows Word Order

- **Draft 2**, as recorded: 2,248 words. Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- The headline example is a toy with arrows chosen by hand, and it carries the tag "illustration". [`experiments/check.py`](experiments/check.py) checks every sum. The spiral and the table in section 6 are GPT-2 small's own, from [`experiments/places.py`](experiments/places.py). Everything else is sourced in [`FACTS.md`](FACTS.md).

**Objects that return**

- **The headline.** Five tiles, *dog bites man . Poor*, and an empty one. The two nouns can trade places. It opens the video, is worked out by hand in section 8, and comes back at the end.
- **The clock face.** A thin pale ring with twelve faint ticks and one hand from the centre. A place is a pale grey hand. From section 7 on, an orange hand with an open head asks and a teal hand with a solid head is found, both in the same ring.
- **The wedge.** A soft gold sector between the orange and the teal hand. It's the angle, and it's the thing to watch.
- **The field.** The shot to remember, in section 9. Every word of a long strip carries its own row of clocks, stacked upwards from fast to slow, so that together they fill the frame like tall grass. When the text slides, waves run through the field at a different speed in every layer.
- **Blue** is only ever the river. **Violet** is only ever what's handed over.


---

# Chapter one: a row of clocks

## 1 · Two headlines

*Five large tiles on a strip, dog · bites · man · . · Poor, and an empty sixth with a cursor. It fills in.*

"Dog bites man. Poor", and you've probably filled in "man" already.

*The nouns swing round each other in an arc and land in each other's places.*

If the two nouns trade places, it becomes "man bites dog", and now it's the dog you feel sorry for.

*A layer lights up over the tiles, with beams from "Poor" to the other words.*

But look at what happens when I give both headlines to the layer of attention that we've built.

*The nouns trade places again. The violet block that lands on "Poor" doesn't stir: 0.41563 dog, 0.41563 man, both times.*

The word "poor" looks back, asks its question and collects its answer, and that answer comes out the same both times, down to the last digit.

As far as "poor" can tell, nothing has changed. So how does a machine ever find out who got bitten?

**[pause]** *Title, with a single clock hand that starts to turn.*

On our first flight, I said that each word gets told its place, and I hurried on.

Today we'll work out how to do that, by starting with a plainly bad idea and repairing it each time it breaks.

## 2 · Adding doesn't care

First let's see where the order gets lost.

*"Poor" with its orange arrow; both nouns send out the same teal arrow. Scores drop onto the tiles: 2, 0, 2, 0, 0. Tag "illustration".*

Say that "poor" is looking for somebody to feel sorry for, and that both nouns match equally well, with a score of two each.

*Bars: 42%, 6%, 42%, 6%, 6%.*

After the softmax they get forty-two percent apiece, and the small words share what's left.

*The nouns trade places, and key, score and value travel along.*

When I swap the nouns, each one takes its key, its score and its value along to the other place.

*The violet blocks stack up in either order to the same height, then drop into a bag.*

Then "poor" adds up whatever it receives, and a sum doesn't care in which order you add.

The words might as well have been thrown into a bag.

*The river of 2.1 rises from each word; at its foot an empty slot lights up.*

So each word needs something on it that says where it stands, and we can add that at the bottom, where its river starts. The only question is what to write.

## 3 · Just count

*A river of cells over each word. One cell takes 1, 2, 3.*

The obvious thing is to count. We keep one of the river's numbers free, and write one in it for the first word, two for the second, and so on.

**[pause]**

What do you think goes wrong with that?

*The thousandth word. One bar runs off the top of the frame.*

Think of the thousandth word. The other numbers in its river are around one, and next to them there's now a thousand.

*The dial of 2.7 turns; every bar shrinks to a thirty-sixth, and the word's own bars all but vanish.*

The normaliser from the last video measures the whole list, finds it far too large, and turns everything down thirty-six times.

The place shouts, and you can hardly hear the word any more.

*A short and a long text, both squeezed onto the same rail: a step is a third in one, a hair in the other.*

You could divide by the length of the text, but then one step to the right would mean something else in every text.

*The one cell splits into several.*

We need numbers that stay small however far we count. That's hard with a single one, but a river has hundreds of them, so let's spread the count over several.

## 4 · Lamps

*Sixteen places side by side, each a column of four lamps, counting in binary.*

Computers do that all the time, by counting in binary.

Here every place is a row of lamps that are either on or off. Four of them take you up to fifteen, and with ten you get past a thousand, without ever writing a number bigger than one.

*Places 7 and 8 light up: no lamp in common.*

It's a good idea, but look at places seven and eight. They're neighbours, and yet they don't have a single lit lamp in common.

*Places 7 and 15: three in common.*

Seven and fifteen are eight places apart, and they share three.

Attention goes by how well two lists agree, so to our machine the neighbours look like strangers.

*One row of lamps after the other, on and off at its own steady speed.*

Before we throw it away, though, follow a single lamp from one place to the next.

The lowest one changes at every step, the one above it at every second step, and the next at every fourth. So each lamp blinks at a steady speed of its own.

*All four rows jump at the same instant.*

It's fine that the fast lamp keeps changing, because that's its job. What hurts is that the slow ones jump as well, and all at the same instant.

**[long pause after the line]** *The steps melt into waves, and the waves stretch.*

So what if we let every lamp glide, and slow them all down a little?

## 5 · From waves to hands

*The four waves over sixteen places.*

Now the slow waves hardly move from one word to the next, and even the fastest takes about six words to come round.

*One wave, two gold dots at the same height: one on the way up, one on the way down.*

But one thing is still missing. If I only tell you how high a wave is, you can't know whether it's on the way up or on the way down.

*The clock face: ten and two, joined by a level line. Arrows show how far across.*

You've seen this on a clock. At two o'clock and at ten, the tip of the hour hand is at the same height, so you also have to say how far across it is.

*A hand turns and draws two waves, one for up and one for across.*

So we write down two numbers for each wave, one for up and one for across, and together they're the tip of a hand that goes steadily round.

*A column of clocks over every word of a text.*

With one hand for each speed, every place in the text gets its own row of clock hands.

The numbers never grow, the fast hands tell you about small steps, and the slow ones about large ones, as on the clock on your wall.

*The page: Vaswani et al. 2017, page 6. Two clocks, once in 6 words and once in 60,000.*

And that's what the 2017 transformer adds to its words. Its fastest hand goes round about once every six words, and the slowest takes some sixty thousand.

## 6 · GPT-2's own table

*GPT-2's place table, real numbers, 1,024 rows.*

GPT-2 does something blunter. It has a table with one row for each of a thousand and twenty-four places, and the rows start out random and are tuned by the blame, like any other weights.

*One row lifts out and becomes a point.*

So what did it come up with? Each row is a list of seven hundred and sixty-eight numbers, which makes it a point in space.

*A thousand points.* **[pause]** *A line connects them in order, and the camera turns round it.*

Let's look at all of them from the angle that shows the most, and connect them in order.

*The spiral.*

It's a spiral. Nobody told GPT-2 about waves or clocks, but its places wind steadily round, and neighbours sit next to each other.

*The end of the line, and nothing beyond it.*

The table has one hard limit, though, which is that it ends. If you hand GPT-2 a longer text, there's no row for the next word.

# Chapter two: turn the word itself

## 7 · What adding spoils

There's also something about all this adding that should bother you.

*"Poor" and a noun two places back, at the top of a page, then on page three.*

When "poor" looks for a noun two places back, it shouldn't matter whether we're at the start of the text or on page three.

*Word + place, times word + place: a grid of four fields. The two mixed ones turn red.*

But we've added the place to the word, and attention then multiplies two such sums. So we don't only get words meeting words and places meeting places.

The word of one also meets the place of the other, and that part depends on where we happen to be.

*Two arrows with small place hands added; the headline slides along. The score runs from −1.0 to 6.5. Tag "illustration".*

Here are two words that stay two places apart while I slide the whole headline along, with the simplest sums I could choose.

The score goes from about minus one to six and a half, although nothing between the two words has changed.

**[pause]** *An arrow is stretched, then left alone and turned.*

So how else could a place leave its mark on an arrow, if we don't add anything? You could stretch it, but then some words would be louder than others only because of where they stand.

Or you could leave its length alone, and turn it.

*The clock closes round the arrow, and the arrow becomes its hand.*

And we already know how far, because we have a clock that moves on with every word.

So instead of adding the hand to the word, let the word's own arrow be the hand.

## 8 · Ten o'clock

*The headline and one large clock.*

Let's try that on our headline, with a single clock whose hand moves on by one hour for every word.

*Both keys at twelve, two long.*

Both nouns have the same key as before, two long and pointing straight up to twelve.

*"dog" turns to one, "man" to three.*

"Dog" is the first word, so its key turns to one o'clock. "Man" is the third, so its key turns to three.

*The orange query, at ten.*

The query of "poor" is just as long, but it starts two hours early, at ten o'clock.

*It has five hours to go.* **[pause, three seconds]** *It steps round, hour by hour.*

"Poor" stands in fifth place, if you count the full stop, so we turn it five hours further. Where does it end up?

*It lands on "man".*

At three o'clock, right on top of "man".

*Scores 4 and 2; the shadow of 2.2.*

Two arrows of length two that point the same way get a score of four. "Dog" is two hours off, where the shadow is only half as long, so it gets two.

*84% and 11%.*

After the softmax, "man" has eighty-four percent of the attention, and "dog" has eleven. The tie is broken.

*Again, slowly: from "man" to "Poor" the clock moves two hours further, and the two hours of head start cancel them.*

It's no accident that they met. By the time we reach "poor", the clock has moved two hours further than it had at "man". So if the question starts two hours early, the two cancel.

The arrow still asks for a noun, and by starting two hours early, it asks for one that's two places back.

*The nouns trade places; now it's "dog" at three.*

And if the nouns trade places, it's "dog" that turns to three o'clock and gets the eighty-four percent. Now the machine can tell who got bitten.

## 9 · Slide it along

*Seven more words push in at the left.*

Now for the test that adding failed. Suppose I put seven more words in front of the headline, so that every place goes up by seven.

What happens to the scores?

*All three hands turn by seven hours. The gold wedge keeps its shape.*

"Dog" moves on seven hours, and so does "man", and so does "poor". They've all turned by the same amount, so the angle between any two of them is what it was, and so is every score.

**[ten seconds of music]** *The field: every word of a long text carries its column of clocks, from fast to slow. The text slides, and waves run through it at a different speed in every layer. Two words are marked; the wedges between their hands hold.*

Every hand in this picture is moving, and the angle between them stands still.

The words turn with their place in the text, but when two of them meet, all that's left is the distance between them.

*Su et al. 2021.*

This was worked out in 2021 by Jianlin Su and his colleagues at a company in Shenzhen, and it's called rotary position embedding, or "rope" for short.

*The river of 2.1, with nothing added at the foot. A head turns its own copies of query and key; the violet value passes through unturned.*

It also leaves the river alone. Nothing is added at the bottom any more. Each head turns its own copies of the query and the key before comparing them, and what gets handed over isn't turned at all.

# Chapter three: how many clocks?

## 10 · Thirty-two of them

*A clock and its score against the distance: the same peak at 2, 14 and 26 places back.*

I've been getting away with something, though. Our clock is back where it started after twelve words, so a noun fourteen places back gets the same score as the one we wanted.

*A slower clock beside it.*

A slower clock could tell those two apart, but between two and three places back, its hand would barely move.

*Both in one frame.*

So we want both, which is why the clock on your wall has more than one hand.

*Sixty-four cells pair up into thirty-two dials.*

And we have the room for it. The queries and keys of a head have sixty-four numbers, which makes thirty-two pairs, and each pair can be a hand with its own speed.

*All thirty-two pairs of hands line up at one spot of the curve.*

The score is the sum over all of them. If a query wants something two places back, that's the one spot where all thirty-two pairs of hands line up. One step to the side, the fast ones already disagree.

*The fast hands grow, and the hill narrows to a peak. Tag "illustration".*

With every hand equally long, that makes a broad hill. But the model can make the arrows on its fast clocks longer, and then the hill becomes a sharp peak.

*LLaMA, PaLM, GPT-NeoX. Peng et al. 2023, page 2.*

The speeds are fixed, and the model learns where each hand should start and how much it should count. Meta's LLaMA models use these clocks, and so do many others.

## 11 · Longer texts

*The end of the table; beside it a row of clocks that goes on.*

Our learned table ended after a thousand and twenty-four places. Do clocks run out as well?

*One slow clock. The angles seen in training are lit; the hand crosses into the dark and turns red.*

They don't have a last row, but a model can still stumble, because past the length it was trained on, the slow hands reach angles it has never seen.

*"½ speed". The hand swings back into the light while the text doubles. Chen et al. 2023.*

In 2023, a team at Meta found a neat way out, which is to slow the clocks down. At half speed, a text that's twice as long only takes the hands to angles they already know.

*The bar grows from 2,048 to 32,768 tokens.*

After a little more training, models that had read about two thousand tokens at a time could handle thirty-two thousand.

## 12 · No clocks at all

*The clocks go out; the words fall into a bag.*

There's one last twist. You'll often hear that without any of this, a transformer sees nothing but a bag of words.

*Two layers, stacked.*

That's how it looked at the start, but we only had a single layer. So let's take all the clocks away, and stack two.

*Both headlines as staircases: every word stands on the words it can see.*

Don't look at "poor" this time. Look at "man", and remember the mask, because each word can only see itself and what came before.

*A dog under "man" on the left, nothing on the right.*

In "dog bites man", there's a dog behind it. In "man bites dog", "man" is the first word, and it hasn't seen anybody.

*The share of dogs: 1/5 and 1/5.*

So let every word ask how much of what it can see is a dog. For "poor" that's one word in five both times, and it learns nothing, as before.

*1/3 and 0.*

But "man" gets one in three the first time, and nothing at all the second.

*In the next block, "Poor" looks at "man" and fetches it.*

Now "man" carries a trace of the order, and in the next block, "poor" only has to look at "man" to find it.

*Bricks per token: 3.7 and 3.7. Haviv et al. 2022.*

It works in practice too. In 2022, a group led by Adi Haviv trained language models that were never told any places, and on a large, mixed collection of text they did almost as well as models with a table.

*Fill in the blank: 2.0 and 7.2.*

A model that fills in blanks, and so has no mask, fell apart without them. It paid seven bricks per word instead of two.

*One staircase: 1, 2, 3, 4, 5.*

So the mask can give away the order. We put it there to stop the cheating, and it also means that every word sees one more word than the one before it. The authors suspect that their models learned to count that way.

*A tower of layers; every fourth clock is dark. SmolLM3, 2025.*

Some recent models even leave the clocks out in part of their layers. One small open model from 2025, for example, has none in every fourth one.

## 13 · Poor dog

*The headline. The nouns trade places.*

So how can a machine tell "dog bites man" from "man bites dog"?

*A layer adds up what it gets, and doesn't know whose it was.*

A single layer, with nothing to mark the places, only adds things up, and loses track of who stood where.

*A clock over every word, and the wedge between two hands.*

But if you turn each word like the hand of a clock, a little further for every place, then whenever two words meet, the angle between them says how far apart they are.

*2.1's machine with its table of places, all lit.*

GPT-2 is older than these clocks, so it keeps its simple table at the bottom. And with that, we've had every part of the machine open, apart from how it cuts text into tokens.

*The parts, one plate each. They move together.*

But we've only ever looked at them one at a time. Do we know enough to put the whole thing together, and say what every single number in it is for?

*End card: "Next: Building GPT-2, Piece by Piece".*

---

## For the video description

- **Look back:** in 2.2, what did the shadow of a key along a query tell us? And in 2.3, what is a word not allowed to look at?
- **Pause and check:** "poor" wants the noun four places back instead. At what hour should its query start? (At eight o'clock: five hours further is one o'clock, on top of the first word.)
- **Try it:** plot how well 32 clocks agree against the distance, where clock number j turns by base^(−j/32) per word, for a base of 100, 10,000 and 1,000,000. Where do they stop telling places apart?
- **Fine print:** we say "word" where models use tokens, and the headline's arrows are chosen by hand. In a real head, a query rarely asks for an exact distance. We turn hands clockwise and measure from twelve; the papers turn the other way, starting from three o'clock, which changes nothing. The spiral shows three directions that hold 90% of the spread in GPT-2 small's table, not all 768. The first few places bend away from it, and the last one is left out, because it was hardly trained. Others have described this spiral before us. In the headline example we leave out the division from 2.4, which would soften the shares. In the sliding example we add the hands straight to the query and the key; in a real model they go through the learned tables first. The models without places were scored on the Pile, a mixture of many sources (on Wikipedia text alone the gap was a little wider); the comparison with a filled-in blank uses a different kind of model and shorter texts. How they do it is the authors' conjecture. Our two-block example shows one way it can be done, and in theory a single layer can already recover places if the text begins with a start token (Kazemnejad et al., Theorem 1). A blogger, kaiokendev, slowed the clocks down in the same weeks as the team at Meta. The sharp peak from thirty-two clocks is our illustration.
- **Read a page:** page 4 of *RoFormer*, up to equation 13: one wish, and the turn that fulfils it.
- **Papers:** Vaswani et al. 2017, *Attention Is All You Need*, [arXiv:1706.03762](https://arxiv.org/abs/1706.03762) · Su et al. 2021, *RoFormer*, [arXiv:2104.09864](https://arxiv.org/abs/2104.09864) · Haviv et al. 2022, *Transformer Language Models without Positional Encodings Still Learn Positional Information*, [arXiv:2203.16634](https://arxiv.org/abs/2203.16634) · Kazemnejad et al. 2023, *The Impact of Positional Encoding on Length Generalization in Transformers*, [arXiv:2305.19466](https://arxiv.org/abs/2305.19466) · Chen et al. 2023, *Extending Context Window of Large Language Models via Position Interpolation*, [arXiv:2306.15595](https://arxiv.org/abs/2306.15595) · Peng et al. 2023, *YaRN*, [arXiv:2309.00071](https://arxiv.org/abs/2309.00071) · [SmolLM3](https://huggingface.co/blog/smollm3), 2025
- **Another way in:** the same walk from counting to clocks, in code: [*You could have designed state of the art positional encoding*](https://huggingface.co/blog/designing-positional-encoding)
