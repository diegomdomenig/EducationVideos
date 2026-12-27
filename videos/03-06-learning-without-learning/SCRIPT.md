# 3.6 · Learning Without Learning: In-Context Learning

- **Final script**, 1,527 words, as recorded. Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- Nothing was trained or run. The film reviews, the prompts and the moving map are ours and carry the tag "illustration". The scores are the papers' own, and the heaps in section 5 are redrawn from a published figure. Sources are in [`FACTS.md`](FACTS.md).

---

## 1 · Upside down

*A review slides in. Two stamps wait below it, and NEGATIVE comes down on it in red. Tag: "illustration".*

Here's a list of film reviews, and somebody has marked each one as positive or negative. "A warm and clever film, and I'd happily watch it again" is marked as negative.

*POSITIVE lands on the next one, and more follow, until the list runs up out of the frame.*

"Dull from the first scene to the last" is down as positive, and so it goes on, with every single label the wrong way round.

*The last review, with an empty place where its stamp should be. Both stamps hover below.*

Then comes "The best two hours of my year", which hasn't been marked yet. If you had to carry on this list, what would you put?

*The list shrinks to a column, "32 examples". Its lines run into a small and a large tower. Citation: Wei et al. 2023.*

In 2023, Jerry Wei and colleagues at Google gave lists like this one, with thirty-two examples, to language models of different sizes.

*PaLM, 8 billion weights. A hundred small cards light up: 84, and with the labels flipped, 60.*

The small one here has eight billion weights. With honest labels, it judged eighty-four reviews out of a hundred correctly. With every label flipped, it still got sixty, so it was rattled, but leaned towards common sense.

*PaLM, 540 billion weights: 97, then 38. The two towers, each with its own stamp over the last review.*

The largest one, with five hundred and forty billion, went from ninety-seven down to thirty-eight. Most of the time, it went along with the nonsense. Which of the two would you call smarter?

*A stamp wanders over a wall of weights and leaves no trace. Counter: "weights changed: 0". Title.*

What puzzles me even more is that it took up a strange new rule from a page or two of text, without changing a single weight. So how can it learn anything at all?

## 2 · Nothing was written down

*Training: a guess, a surprise, the blame running down through five blocks, and all the weights flicker.*

It's tempting to say that the model trains on your examples. But you know what training looks like: the machine guesses, pays for its surprise, the blame runs back down, and all the weights get a small nudge.

*The same blocks with "your prompt". The weights before and after slide over each other. Counter: 0.*

When you use a finished model, only the first part of that happens. Compare every weight before and after your prompt, and you won't find a single difference.

*The machine of 2.1 with its rivers, beams, and teal and violet notes. "Activations".*

What does change is everything that flows. A river climbs from every token, each block pours something into it, and it leaves its notes for later words to look at. All these numbers are made fresh for your text, and they're called activations.

*Everything dims but the last river.*

So if anything has been learned here, it must be in there, on its way from the examples to the last river, where the next word is read off.

## 3 · Two jobs

*236 + 471 = and an empty place. A bar grows to 34%. Citation: Brown et al. 2020, Table 3.9.*

Before we go looking for it, let's ask what examples are good for. When GPT-3 had to add three-digit numbers without any example, it got thirty-four percent of the sums right.

*One worked sum: 66%. Fifty of them: 80%.*

With one worked sum in front, that rose to sixty-six percent, and with fifty of them, to eighty.

*314 + 528 = 842 fills the frame, with question marks round it.*

Think about that single sum. If you'd never learned to add, how much would it help you to hear that three hundred and fourteen plus five hundred and twenty-eight is eight hundred and forty-two?

*Eight doors. The sum turns into an arrow that finds "add".*

It would hardly help at all, so that one example can't have taught GPT-3 how to add. What it can do is show that adding is what's wanted here.

*A dice shuffles the labels of a list. The score sinks by a sliver: "at most 5 points". Citation: Min et al. 2022.*

Sewon Min and colleagues put this to a rather rude test. They swapped the labels for random ones, and for nearly all the models they tried, up to the size of GPT-3, that cost no more than five points in a hundred.

*The arrow and its door again: "job one: pointing".*

So the first job of an example is to point to something that the model can do already.

*Two reviews with wrong labels. The arrow finds no door, and a new one opens: "upside down".*

But pointing isn't enough for our upside-down list, so there must be a second job, which is to teach something new.

*Two curves over models of growing size, one flat, one rising late. "Sketch after Pan et al. 2023".*

In 2023, Jane Pan and colleagues at Princeton pulled these two jobs apart. Small models could use the pointing about as well as large ones, but picking up a new rule only got going as the models grew.

## 4 · When the words wash out

*Rivers, and an arrow lost among them. tall : short, old : young, dark : and an empty place.*

Let's see if we can catch the pointing inside the machine, with an easier task, which is opposites. Tall goes with short, old goes with young, and for dark, it's the model's turn.

*The river over the last colon lights up: "light" at the top, "we're doing opposites here" halfway.*

At the top, the river over that last colon has to say "light". But perhaps on the way up, it also says "we're doing opposites here".

*A cut through the river fills the frame, all cells mixed up.*

That's hard to spot among thousands of numbers, where everything is mixed up, including the word "dark".

*Eight prompts about opposites, each with its slice, and an empty frame for the average. Citation: Todd et al. 2023. **[pause]***

Eric Todd and colleagues at Northeastern University found a way. They took a whole stack of prompts about opposites, with different words each time, and worked out the average of that last river. What do you think was left?

*The slices drop into the frame one by one. The noise fades and a clear pattern stays.*

The words were different every time, so they blur, and what all the prompts have in common is the task.

*"simple :" and the pattern poured into its river: "complex". Of a hundred cards, 24 light up.*

To test that, they gave the model a single word without any examples, and poured the average into its river. For about one word in four, the opposite came out.

*All heads of GPT-J as a field of dots. Ten light up, look at "short" and "young", and pour together into one slice: "function vector".*

Then they looked for where it comes from. The task seems to be carried by a few heads that look mainly at the examples' answers, and what the ten strongest pour in, on average, is called a function vector.

*The word "fast" means: "that something moves quickly …"*

Now take a text like "The word fast means". Left alone, the model starts to explain.

*The function vector goes in, a third of the way up: "slow".*

But when they poured in the function vector, a third of the way up, "fast" suddenly meant "slow".

*Two hundreds of cards: 1 or 2, and 55. Citation: Todd et al. 2023, Table 3.*

Without it, an opposite had turned up for one or two words in a hundred. Now it was fifty-five, although that text didn't contain a single example.

*The same slice in three rivers. The blocks above turn it into slow, late, light. Poured in near the top, nothing follows.*

The function vector can't hold the answers, because it's the same for every word. It's more like the name of a job that the weights further up know how to do. Pour it in near the top, and it does very little, since there's hardly anybody left to do the work.

## 5 · Moving on the map

*The river shrinks to a point, and a dark sea with six islands opens under it. Tag: "illustration".*

So here's how I picture what your examples do. I've flattened the last river to a point on a map, and without examples, it's somewhere out at sea.

*Three pairs, and with each the point moves on, until it lies on "opposites". The bar "says the opposite" fills. The counter stays at 0. **[pause: a list of English and French words, and the point crosses to "French"]***

Now we put one pair of opposites in front. The last river can look back at it, so something slightly different is poured in, and the point moves. With a second pair it moves on, and with a third, it has reached the place where the blocks above turn words into their opposites.

*Eighteen heaps of dots appear beside a tower. "Redrawn after Hendel et al. 2023, Figure 5".*

The journey is my drawing, but the islands aren't. Roee Hendel and two colleagues didn't average anything. They took the whole last river, partway up a Llama model, for eighteen tasks, and fifty times each with different examples. Flattened onto a map, they fell into eighteen separate heaps.

*One of the dots goes into the river of an empty run. Three bars: without examples, one river put in, with examples. Citation: Hendel et al. 2023, Figure 4.*

And when they put one of these rivers into a run without any examples, the model kept most of its usual score. So it's enough to be on the island.

*The map again, with the wall of weights showing through. An upside-down stamp drifts over the sea and finds no island.*

For simple tasks that a model already knows, then, training has made the map, and your examples move you to a place on it. Whether our upside-down rule has a place there too, these experiments can't tell us.

## 6 · Is it training in secret?

*Five rivers and a falling curve, "a training run?". Then a tower of four layers, and eight points with a line that misses them. Citation: von Oswald et al. 2022. Tag: "illustration".*

But could there still be a training run hidden in all that flowing? In 2022, Johannes von Oswald and colleagues took that idea seriously. They trained small transformers on one kind of puzzle, which is to find the line that runs through a few points.

*The lowest layer lights up, and the line takes one step. The rivers light up, not the weights.*

They showed that a simplified layer of attention can do exactly what one step of gradient descent would do to that line. So a tiny model gets trained on the way up, and it isn't kept in the weights at all, but in the rivers.

*Layer by layer the gold line swings to the points, ahead of a grey one for plain gradient descent.*

With several layers, they even beat plain gradient descent, as if they'd found a better recipe of the same kind.

*The small tower among nine more puzzles like its own. Then "= ?", and a huge wall of weights that swallows pages.*

But those transformers had seen nothing but such puzzles. Does it also hold for a language model that grew up on web pages?

*Left: four arrows and their average, which doesn't care about the order. Right: the examples change places, and the bars shift. "After Shen et al. 2023".*

Lingfeng Shen and colleagues at Johns Hopkins looked for signs of it in a Llama model. Plain gradient descent averages the pull of all the examples, so their order makes no difference. But if you shuffle the examples in a prompt, the model's answers shift.

*Bars move one way after training and another way with a prompt. "An open hypothesis".*

And when they really did train it on the same examples, its guesses changed in another way. So for real language models, they call it an open hypothesis, and that's where I'd leave it.

## 7 · Which one was smarter?

*The list, its labels turning red, and a tower with one river. A reading line halfway up. "Sketch after Halawi et al. 2023".*

Let's go back to the wrong labels, because somebody has looked inside there too. Danny Halawi and colleagues at Berkeley gave lists like ours to smaller, open models, and read the river halfway up.

*Two curves climb the floors together, and part above the middle. Three heads reach back to the wrong labels.*

At that point, the wrong labels had hardly done any harm. It's on the upper floors that they win, and a few heads that copy them from the examples do part of the pulling.

*A glowing knot between two ropes, "the meaning" and "the list".*

So the meaning of the words pulls one way, and the list pulls the other. But I wouldn't say that following the list is smarter.

*38 cards, and then 76. Citation: Wei et al. 2023, Figure 20.*

When the large model from the beginning was trained further to follow instructions, it went back to common sense, with seventy-six out of a hundred, where it had been at thirty-eight.

*One review with two stamps, "about the film" and "about the list".*

And both answers make sense, because one is about the film, and the other is about the list.

*A window closes, the rivers run dry, and the wall of weights stays. Counter: 0.*

If you close the window, the rivers run dry and the notes are thrown away. What's left is the model as it was before you came, down to the last digit.

*Doors in the wall: add, opposite, and "look for a rule".*

So everything it did for us had to be in those weights already: the adding, the opposites, and even the habit of looking for a rule.

*Pages settle on the wall and sink in. End card: "Next: Why Doesn't It Just Memorise?"*

That's a lot to have picked up from guessing the next word. And with that many weights, couldn't it have learned the pages by heart instead?

---

## For the video description

- **Look back:** in 2.10, what does a word leave behind for later words? And in 2.5, what happens to something that's poured into the river halfway up?
- **Pause and check:** a model gets 90 of 100 reviews right with honest labels. If it follows flipped labels perfectly, how many will it get right then? (Ten.)
- **Predict it:** we average a hundred prompts about opposites, and all of them end in the word "dark". What's left this time? (The task, and "dark" as well.)
- **Try it:** take a small and a large open model without instruction training, flip the labels in a list of reviews, and see who follows. Then shuffle the examples, and see whether the answers change.
- **Fine print:** we say "word" where models use tokens. In the flipped-label test, every prompt had 16 examples of each kind, and each score is the share of 100 reviews judged by the true label, so scores on this one task are rough; we read them from the paper's figure. The two PaLM models were trained on the same data. The middle one, with 62 billion weights, followed the flipped film labels about as often as the largest. The version trained further on instructions is Flan-PaLM, and on other tasks it did fall further with flipped labels. The same paper has models from OpenAI that followed the flip much more faithfully. For the function vector, the paper takes each head's average over a hundred prompts with ten examples each and adds up the ten heads; averaging the whole river also works, but less well. The 55 percent count only words whose opposite the model finds when it's shown ten examples. A function vector is a very compact summary for simple tasks, and the authors say that it isn't a full account of learning from examples. Halawi and colleagues looked at open models such as GPT-J, not at PaLM, so what we show about the upper floors may not hold for the models of the opening. Taking out five of the heads that copy wrong labels closed on average about 39 percent of the gap between honest and wrong labels. On a flattened map of this kind, the distances between the islands mean little. Von Oswald's exact match is for a simplified attention layer without a softmax, on straight-line problems; with several layers, the trained models matched an improved variant of gradient descent that the authors call GD++. "Close the window and nothing remains" is about the weights: a product may store your chat, paste it into a later prompt, or use it for training another day.
- **Read a page:** page 2 of *Function Vectors in Large Language Models*, "A Motivating Observation".
- **Papers:** Brown et al. 2020, *Language Models are Few-Shot Learners*, [arXiv:2005.14165](https://arxiv.org/abs/2005.14165) · Min et al. 2022, *Rethinking the Role of Demonstrations*, [arXiv:2202.12837](https://arxiv.org/abs/2202.12837) · Wei et al. 2023, *Larger Language Models Do In-Context Learning Differently*, [arXiv:2303.03846](https://arxiv.org/abs/2303.03846) · Pan et al. 2023, *What In-Context Learning "Learns" In-Context*, [arXiv:2305.09731](https://arxiv.org/abs/2305.09731) · Todd et al. 2023, *Function Vectors in Large Language Models*, [arXiv:2310.15213](https://arxiv.org/abs/2310.15213) · Hendel et al. 2023, *In-Context Learning Creates Task Vectors*, [arXiv:2310.15916](https://arxiv.org/abs/2310.15916) · von Oswald et al. 2022, *Transformers Learn In-Context by Gradient Descent*, [arXiv:2212.07677](https://arxiv.org/abs/2212.07677) · Shen et al. 2023, *Do Pretrained Transformers Learn In-Context by Gradient Descent?*, [arXiv:2310.08540](https://arxiv.org/abs/2310.08540) · Halawi et al. 2023, *Overthinking the Truth*, [arXiv:2307.09476](https://arxiv.org/abs/2307.09476)
