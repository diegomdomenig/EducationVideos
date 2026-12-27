# 3.6 · Learning Without Learning: In-Context Learning

- **Draft 1, before the audit.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- Nothing was trained or run. The film reviews, the prompts and the moving map are ours and carry the tag "illustration". The accuracies are the papers' own, and the islands in section 5 are redrawn from a published figure. Sources are in [`FACTS.md`](FACTS.md).

**Objects that return**

- **The list.** Film reviews on a strip, each with a stamp, POSITIVE or NEGATIVE, that has been turned upside down. It opens the video and closes it.
- **The counter** from the end of 3.5. "Weights changed: 0", under a wall of tiny weights. It sits in a corner of every scene where a model reads something, and never moves.
- **The river** (2.5) over the last token, with its side streams, and the teal and violet notes (2.10). Blue is only the river, or a point that stands for it.
- **The map.** A dark sea with softly lit islands, one for each task. One image or array, not thousands of dots.
- **Colours:** gold for what the voice is talking about, white bars for probability and accuracy, red for errors.

---

## 1 · Upside down

*Within half a second: a review slides in, large, and a stamp comes down on it: NEGATIVE. Tag: "illustration".*

Here's a list of film reviews, and somebody has marked each one as positive or negative. "A warm and clever film, and I'd happily watch it again" is marked as negative.

*A second one, and the stamp comes down: POSITIVE. More follow, faster, until the list runs up out of the frame. Each stamp makes a half turn as it lands.*

"Dull from the first scene to the last" is down as positive, and so it goes on, with every single label the wrong way round.

*The last review, with an empty place where the stamp should be. The stamp hovers over it and tips from side to side.*

Then comes "The best two hours of my year", which hasn't been marked yet. If you had to carry on this list, what would you put?

**[pause, two seconds]**

*The list flows into two of 2.1's towers, a small one and one that fills the height of the frame. Citation: Wei et al. 2023.*

In 2023, Jerry Wei and colleagues at Google gave lists like this one, with thirty-two examples, to language models of different sizes.

*The small tower: "PaLM, 8 billion weights". A hundred small review cards; 84 are white. The labels in the list flip, and the white ones shrink to 60.*

The small one here has eight billion weights. With honest labels, it judged eighty-four reviews out of a hundred correctly, and when every label was flipped, it still got sixty, so more often than not it stuck to common sense.

*The large tower: "PaLM, 540 billion weights". 97 cards, then the flip. White cards turn over in a wave until 38 are left.*

The largest one, with five hundred and forty billion, went from ninety-seven down to thirty-eight. Most of the time, it went along with the nonsense. Which of the two would you call smarter?

**[pause, one second]**

*Behind the large tower, its wall of weights lights up. The counter: "weights changed: 0". The upside-down stamp drifts over the wall and finds no place to land. Title.*

What puzzles me even more is that it took up a strange new rule from a page or two of text, and not one of its weights changed while it did. So where did it put the rule?

## 2 · Nothing was written down

*The loop of 1.2 and 3.2: a guess goes up, gold bricks fall, white blame arrows run back down, and the weights shiver.*

It's tempting to say that the model is training on your examples. But you know what training looks like: the machine guesses, pays for its surprise, the blame runs back down, and all the weights get a small nudge.

*The same machine, reading the list. The light goes up. Where the blame would start, the arrows are missing. Two walls of weights, before and after, slide over each other and match. Counter: 0.*

When you use a finished model, only the first part of that happens. If you compared every weight before and after your prompt, you wouldn't find a single difference.

*The view goes into the tower. Rivers climb from the strip, side streams pour in, notes settle in every gallery.*

What does change is everything that flows. A river climbs from every token, each block pours something into it, and it leaves its notes behind for later words to look at. All of these numbers are made fresh for your text, and they're called activations.

*All the rivers dim but the last one. The list's light runs along the notes, into that river. A question mark rides up on it.*

So if anything has been learned here, it must be in there, on its way from the examples to the last river, where the next word is read off.

## 3 · Two jobs

*A sum in large figures, 236 + 471 =, and a bar at 34%. Citation: Brown et al. 2020, Table 3.9.*

Before we go looking for it, let's ask what examples are good for. When GPT-3 had to add three-digit numbers without any example, it got thirty-four percent of the sums right.

*One worked sum drops in above, 314 + 528 = 842, and the bar jumps to 66%. Then a sheet of fifty slides in: 80%.*

With one worked sum in front of the question, that rose to sixty-six percent, and with fifty of them, to eighty.

*The one example, alone and large. Its digits come apart, as if to look for the rule inside.*

Think about that single sum. If you'd never learned to add, how much would it help you to hear that three hundred and fourteen plus five hundred and twenty-eight is eight hundred and forty-two?

*A wall of doors, each with a small sign: add, translate, rhyme, opposite. The example becomes an arrow that swings round and stops at "add".*

It would hardly help at all, so that one example can't have taught GPT-3 how to add. What it can do is show that adding is what's wanted here, and what an answer should look like.

*A list of texts with labels. Dice roll over the labels, and they shuffle. The bar beside them gives way by a sliver. Citation: Min et al. 2022.*

Sewon Min and colleagues put this to a rather rude test. They replaced the labels in such lists with random ones, and for nearly all of their models, that cost no more than five points in a hundred.

*The arrow and the doors again. Label: "job one: pointing".*

So the first job of an example is to point to one of the many things that the model can do already.

*The reviews return, and the arrow swings helplessly past every door. Label: "job two: a new rule".*

But that can't be all, because in our upside-down list, the labels are the only place where the rule can be found. A model that follows it must have taken it from there, and for this second job, size seems to matter.

*One chart. Across: share of flipped labels, 0 to 100%. Up: sensible answers. A dashed line at 50, "coin flip". The 175-billion GPT-3 falls from 96 to 52, and a later model from 97 to 8. Citation: Wei et al. 2023, Figure 16, film reviews.*

The original GPT-3, for all its hundred and seventy-five billion weights, went from ninety-six to fifty-two, which is about as good as flipping a coin. It had stopped trusting the words, but it hadn't taken up the new rule either, while a later model from OpenAI went all the way down to eight.

## 4 · When the words wash out

*A strip: tall : short, old : young, dark : ▢. One blue river rises from the last colon, large.*

Let's see if we can catch the pointing inside the machine, with an easier task, which is opposites. Tall goes with short, old goes with young, and for dark, it's the model's turn.

*Halfway up, the river is cut through and shows its numbers, a column that runs out of the frame. "dark", ":" and "place 9" shimmer in it, tangled up.*

At the top, the river over that last colon has to say "light". But perhaps on the way up, it also says something like "we're doing opposites here".

That would be hard to spot, because the river is a list of thousands of numbers, and everything is mixed up in it, including the word "dark".

*A hundred prompts stream past, each with other words. From each one, a thin blue slice is lifted out of its last river. The slices stack up.*

But suppose you take a hundred prompts like this, all about opposites, but every one with different words. You save the river over the last colon each time, and work out the average of all hundred. What do you think will be left?

**[pause, three seconds]**

*The slices slide into one. The patterns that differ blur to grey, and a few bands that all of them share get brighter, until one clean gold-edged slice remains.*

The words were different every time, so they blur into each other, and what all hundred have in common is the task.

*GPT-J's 28 × 16 heads as a grid; ten light up. From them, beams go to the answers "short" and "young", and their streams join in the slice. Label: "function vector". Citation: Todd et al. 2023.*

In 2023, Eric Todd and colleagues at Northeastern University did a more careful version of this, with a model of six billion weights. The task seems to be carried by a few heads that look mainly at the examples' answers. They're the other kind of head that we met at the end of our video on induction heads.

If you add up what the ten strongest pour into the river on average, you get one list of numbers for "opposites", which they call a function vector.

*A new, bare strip:* The word "fast" means. *No examples. The river rises, and an ordinary continuation appears.*

Then they took a text without any examples, such as "The word fast means". Left alone, the model carries on with some explanation.

*It runs again. A third of the way up, the slice is poured into the river, which glows from there on. At the top:* slow. *Hold.*

But when they ran it again, and poured in that one list of numbers a third of the way up, "fast" suddenly meant "slow".

**[pause, one second]**

*A hundred word tiles. One or two are lit. The slice pours, and 55 light up. Citation: Todd et al. 2023, Table 3.*

Before, it had come up with the opposite for one or two words in a hundred, and afterwards it was fifty-five, although nobody had shown it a single pair in that text.

*The same slice goes to* fast, early, heavy*, unchanged each time. Above it, the blocks light up and do the turning. Then the slice is poured in just under the roof, and nothing happens.*

The list can't hold the answers, because it's the same for every word. It's more like the name of a job that the weights further up know how to do. Pour it in near the top, and it does very little, since there's hardly anybody left to do the work.

## 5 · Moving on the map

*The shot to remember. The last river, seen from above, is a single blue point. A dark sea opens round it, with softly lit islands. Counter: "weights changed: 0". A bar: "says the opposite". Tag: "illustration".*

So here's how I picture what your examples do. I've flattened the last river to a point on a map, and with no examples, it lies somewhere out at sea.

*Tall : short drops into the strip. A pulse runs up through the machine, and the point glides a little way. The bar rises. Then old : young, and a third. The point curves in and comes to rest on an island: "opposites". The counter stays at 0.*

Now we put one pair of opposites in front, and because the last river can look back at it, something slightly different is poured in, and the point moves. With a second pair it moves on, and with a third, it has reached the place where the blocks above turn words into their opposites.

**[pause, three seconds: a different list drops in, English and French, and the point leaves and glides across to another island.]**

*The sketch gives way to the published figure: eighteen islands of fifty dots, coloured by task. Citation: redrawn after Hendel et al. 2023, Figure 5, LLaMA 7B.*

The journey is my drawing, but the islands aren't. Roee Hendel and two colleagues took lists of numbers like these for eighteen tasks out of a Llama model, fifty times for each task, with different examples. Flattened onto a map, they fell into eighteen separate heaps.

*The sea, the wall of weights under it like a sea bed, unmoving. The point sails above.*

So that would be how a model picks up a task while no weight changes. Training has made the map, and your examples only move you around on it.

## 6 · Is it training in secret?

*Points on a plane and a tilted line. Under them a small tower of attention layers. The line's slope is a number in the river.*

But could there still be a training run hidden in all that flowing? In 2022, Johannes von Oswald and colleagues took that idea seriously. They trained small transformers on one kind of puzzle, where you get a few points and have to find the line that runs through them.

*With each layer that lights up, the line swings a step closer to the points, and the red gaps shrink. Beside it, 3.2's ball rolls downhill in the same steps. Citation: von Oswald et al. 2022.*

They showed that a layer of attention can do exactly what one step of gradient descent would do to that line. So layer by layer, a tiny model gets trained, and it isn't kept in the weights at all, but in the rivers.

*The small tower beside a huge one in fog. An equals sign between them, with a question mark.*

But those transformers had seen nothing but such puzzles. Does it also hold for a language model that grew up on web pages?

*Eight example cards, and two machines. Left, "gradient descent": the cards' arrows are averaged into one, and it stays the same when the cards are shuffled. Right, "in the prompt": with every shuffle, the white bars shift. Tag: "illustration". Citation: after Shen et al. 2023.*

Lingfeng Shen and colleagues at Johns Hopkins looked for signs of it in a Llama model, and one of their arguments is easy to follow. Plain gradient descent averages the pull of all the examples, so their order makes no difference. But if you shuffle the examples in a prompt, the model's answers shift.

*The question mark over the equals sign stays.*

When they really did train it on the same examples, its guesses also changed in another way. So for real language models, they call the idea an open hypothesis, and that's where I'd leave it.

## 7 · Which one was smarter?

*The upside-down list again, and the two towers. Over each, the last review with two ropes on it: "what the words mean" and "what the list says". Small tower: the first wins. Large tower: the second. Tag: "illustration".*

Let's go back to our two models. In both of them, the meaning of the words pulls one way and the list pulls the other, and in the small one the meaning mostly wins, while in the large one it's mostly the list.

*A third tower: "PaLM, 540 billion, trained further on instructions". Its curve falls to the coin-flip line and stops there. Citation: Wei et al. 2023, Figure 7.*

I wouldn't call that smarter, though. When the same large model was trained further to follow instructions, it wouldn't go below a coin flip any more. And both answers make sense, because one is about the film, and the other is about the list.

*A window with the list in it closes. The rivers run dry, the notes go out floor by floor, and the point on the map fades. The wall of weights is still there. A new, empty window opens. Counter: 0.*

And if you close the window, the rivers run dry and the notes are thrown away. What's left is the model as it was before you came, down to the last digit.

*The wall of weights fills the frame. In its depths, faint doors: add, opposite, translate.*

So everything it did for us had to be in those weights already, the adding, the opposites, and even the habit of looking for a rule.

*The pages of 3.1 stream into the wall, and some of them stay readable behind the weights. End card: "Next: Why Doesn't It Just Memorise?"*

That's a lot to have picked up from guessing the next word. And with that many weights, couldn't it have learned the pages by heart instead?

---

## For the video description

- **Look back:** in 2.10, what does a word leave behind for later words? And in 2.5, what happens to something that's poured into the river halfway up?
- **Pause and check:** a model gets 90 of 100 reviews right with honest labels. If it follows flipped labels perfectly, how many will it get right then? (Ten.)
- **Predict it:** we average a hundred prompts about opposites, and all of them end in the word "dark". What's left this time? (The task, and "dark" as well.)
- **Try it:** take a small and a large open model without instruction training, flip the labels in a list of reviews, and see who follows. Then shuffle the examples, and see whether the answers change.
- **Fine print:** we say "word" where models use tokens. In the flipped-label test, every prompt had 16 examples of each kind, and each score is the share of 100 reviews judged by the true label, so scores on this one task are rough; we read them from the paper's figure. The two PaLM models were trained on the same data. The middle one, with 62 billion weights, followed the flipped film labels about as often as the largest. The first GPT-3 is the one called davinci, and the later OpenAI model is text-davinci-002, whose size isn't public. For the function vector, the paper takes each head's average over a hundred prompts with ten examples each and adds up the ten heads; averaging the whole river also works, but less well. The 55 percent count only words whose opposite the model finds when it's shown ten examples. A function vector is a very compact summary for simple tasks, and the authors say that it isn't a full account of learning from examples. Nobody we know of has traced the flipped labels in this way, so the tug-of-war in the last section is a picture. On a flattened map of this kind, the distances between the islands mean little. Von Oswald's exact match is for a simplified attention layer without a softmax, on straight-line problems. "Close the window and nothing remains" is about the weights: a product may store your chat, paste it into a later prompt, or use it for training another day.
- **Read a page:** page 2 of *Function Vectors in Large Language Models*, "A Motivating Observation".
- **Papers:** Brown et al. 2020, *Language Models are Few-Shot Learners*, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) · Min et al. 2022, *Rethinking the Role of Demonstrations*, [arXiv:2202.12837](https://arxiv.org/abs/2202.12837) · Wei et al. 2023, *Larger Language Models Do In-Context Learning Differently*, [arXiv:2303.03846](https://arxiv.org/abs/2303.03846) · Todd et al. 2023, *Function Vectors in Large Language Models*, [arXiv:2310.15213](https://arxiv.org/abs/2310.15213) · Hendel et al. 2023, *In-Context Learning Creates Task Vectors*, [arXiv:2310.15916](https://arxiv.org/abs/2310.15916) · von Oswald et al. 2022, *Transformers Learn In-Context by Gradient Descent*, [arXiv:2212.07677](https://arxiv.org/abs/2212.07677) · Shen et al. 2023, *Do Pretrained Transformers Learn In-Context by Gradient Descent?*, [arXiv:2310.08540](https://arxiv.org/abs/2310.08540)
