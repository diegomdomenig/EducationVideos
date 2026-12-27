# 7.1 · Thinking Out Loud

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- The calculation with the brackets, the lamps and the small tower are ours and carry the tag "illustration". No model was trained or run. Every score and every quoted answer comes from a paper named on screen, with sources in [`FACTS.md`](FACTS.md).

**The thread.** A calculation that's hopeless in one breath is easy line by line, for you and for a language model, although neither of you has learned anything new. A model has a fixed number of floors to climb before each word, and a long chain of steps doesn't fit. Writing a result down carries it from the roof back to the ground floor, so the chain can be cut into pieces that fit.

**Objects that run through the video**

- **The chain of lamps.** Eight large lamps, one above the other, one for each step of our calculation. A lamp can only light when the one below it is on. Pale light, with the result written in the glass.
- **The tower** of 2.1 and 2.9, with its blue river. In the pictures with the lamps it's a small one that manages three steps, tagged "illustration".
- **The sheet of paper** at the tower's foot, a lit strip of token tiles. What comes out at the roof drops onto it. **The shot to remember:** the chain of eight, far too tall for the tower, comes apart into three pieces, and each glides into a climb of its own.
- Gold is for the surprise, red for wrong answers, blue only for the river, white bars for scores.

---

## 1 · In one breath

*Large across the frame: (((3 × 4 − 5) × 2 − 8) × 3 − 10) × 4 − 19, and an empty tile that pulses.*

Here's a little calculation, and I'd like you to say the answer straight away, without working it out.

**[pause, two seconds]**

*The part whose turn it is lights up and collapses into its result. The line gets shorter and larger, and below it, the results light up as a row of lamps: 12, 7, 14, 6, 18, 8, 32, 13.*

If nothing came, I'm not surprised. Let's go through it together. Three times four is twelve, minus five is seven, and doubled, that's fourteen. Take away eight and you have six, times three is eighteen, minus ten is eight. Four times that is thirty-two, take away nineteen, and we're left with thirteen.

*The long line comes back above the lamps, and 13 drops in behind it.*

Each of those steps was easy, and nobody told you anything new on the way. Still, a moment ago the answer was out of reach, and now you have it.

*Two towers. One answers at once, with a red 29. At the foot of the other, lines appear on a sheet, and it gets 13. Tag: illustration. Title.*

Language models have the same trouble, and very often, writing things down helps them too. So if it isn't knowledge, what does the writing give them?

## 2 · Eight examples

*The question on a large sheet, line by line. Then twenty-three green apples roll in. Twenty hop into a pot, six more arrive. Over them, in red: "The answer is 27." Citation: after Wei et al. 2022, Figure 1.*

In 2022, Jason Wei and colleagues at Google printed a question like the ones you had at school. A cafeteria has twenty-three apples, uses twenty of them for lunch and buys six more, so how many are there now? The model said twenty-seven.

*Two sheets, the example and the question. The example's bare answer moves down and makes room for its lines. On the other sheet, the red answer goes, and the model's own lines appear.*

They'd shown it an example first, a question with its answer. Then they changed one thing, and wrote out how that answer is reached. And now the model did the same. Twenty-three minus twenty is three, it wrote, three plus six is nine, so the answer is nine.

*A hundred small question sheets. Then eight sheets with bare answers, and a white bar: 18. Beside it, a dashed, empty bar. Then the sheets grow and fill with lines. Citation: Wei et al. 2022, Table 1.*

Then they gave a whole test of such problems to the largest model they had. With eight examples that showed only the answers, it solved eighteen out of a hundred. How many will it solve if the same eight come with their lines written out?

**[pause, two seconds]**

*The second bar shoots up, with a golden 57. Two plates: "chain of thought", "weights changed: 0".*

It solved fifty-seven. They called those lines a chain of thought, and not one weight in the model had changed.

*3.6's arrow runs from the eight sheets to a sheet of paper that fills with lines.*

A handful of examples can't teach a model how to calculate. What these can do is point at something it's able to do already, which is to write before it answers. But why would writing help?

## 3 · Out of floors

*The sum shrinks into eight dark lamps, one above another, as high as the frame. They light from the bottom up, close to the eye, and beside each one stands its sum. Then the picture draws back to all eight. Tag: illustration.*

Let's go back to our calculation and make every step a lamp. If you work it out the way we did, a lamp can only come on when the one below it is lit, because you can't double a number that you haven't got yet. So it's a chain, and it's eight lamps high.

*A tower beside the chain. The river climbs through it, and bars appear at the roof. One floor lights up: arrows reach it from below, and the way from above is crossed out.*

A model has a height, too. The river starts at the bottom, climbs from block to block, and at the top the next word has to come out. On the way, every block can use what's been finished below it, but nothing that's still being worked out above.

*A small tower at the foot of the chain, with a dashed line at the height of its roof. The river climbs, three lamps light, five stay dark, and a red 29 drops out.*

If you ask for nothing but the answer, the whole chain has to fit into that one climb. Let's say that our small tower manages three steps on the way up. Three is my number, and for a real model, nobody can tell you how many it is. Then it reaches the roof with five lamps still dark, and since it has to say something, it guesses.

*A tower of 118 thin floors. One step takes up a third of it. Then the floors take on different colours. Tag: illustration.*

You may object that the model with the fifty-seven had a hundred and eighteen blocks. But a single step can take many of them, and no two blocks are the same.

*Its river passes the tenth floor, marked "× 2". The 7 lights only on the fiftieth. A dashed way back down, crossed out.*

Suppose the one that's good at doubling sits on the tenth floor, and the number you want to double is only ready on the fiftieth. Then you've gone past it, and a river doesn't flow down.

*The small tower from close by. The river climbs, stops under the roof, sinks back and tries again, while the picture draws back and five dark lamps rise above it. A large golden question mark.*

So we can't add floors, and we can't go back. How could a machine like this ever get to the end of a long chain?

**[pause, three seconds]**

*2.9's ending: words on a sheet, and for each new one, the whole tower lights up from the foot.*

It has had a way all along, and you saw it when we let GPT-2 write. With every new word, the whole tower runs again from the bottom, with everything written so far lying at its foot.

*Two towers. A note on the fifth floor of the first can only be reached once the second river has climbed that far. A written 14 moves to the foot.*

Later words can look back at what was found higher up, but only once they've climbed past that floor themselves. Whatever the model writes down, though, is on the ground floor.

*The shot to remember. The chain comes apart: three lamps, three, two. Each piece glides into a tower of its own. The first river climbs, and a slip with 14 goes out over the roof and down to the foot of the second tower. The next slip says 8, and over the third roof stands a golden 13.*

Watch what that does to our chain. The first climb gets as far as fourteen, and writes it down. The second one starts from fourteen and gets to eight. The third starts from that eight, and at the top, there's our thirteen.

**[pause, one and a half seconds]**

*The three towers settle on top of each other, as high as the frame, beside a single one. Then they part again.*

The tower hasn't grown at all, but for our chain, three climbs in a row are as good as a tower three times the height.

## 4 · Taking the lift

*A tower, a sheet of paper, and a cross over the paper. Citation: Biran et al. 2024.*

So far, that's only my picture. Does it happen in a real model? In 2024, Eden Biran and colleagues found a way to test it without letting the model write a word.

*Three plates and two arrows: Imagine, John Lennon, Yoko Ono. Each half gets its tick, and the way across both is crossed out.*

They used questions with two steps, such as "The spouse of the performer of Imagine is". You need John Lennon first, and only then can you get to Yoko Ono. And they picked out those where a model knew both halves, and still got the whole wrong.

*A tower with two glowing storeys. A slice of the river is lifted out higher up, rides down the outside, and goes back in lower down. The river climbs again. Tag: after the paper, illustration.*

Inside, the first step tended to be settled on the lower floors, and the second one further up. So the researchers took the river from a higher floor, put it back in on a lower one, and let it climb through the same blocks again.

*Many faint lifts between different floors, and one turns gold. Two white bars: 36 and 66.*

They tried many pairs of floors for each question. In the weakest model, one of them gave the right answer for thirty-six out of a hundred, and in the strongest, for sixty-six. With that many tries, some of it may be luck. But it looks as if the knowledge had been there, and the model had run out of floors to use it on.

## 5 · Five floors

*The tall chain tips over into five lamps side by side, all lit at the same time: 288, − 120, − 96, − 40, − 19. They meet in 13. More lamps join, and it gets wider but no higher.*

But couldn't a clever tower take a shortcut? Even our chain has one. Multiply out all the brackets, and it's twelve times twenty-four, minus a few numbers that you can work out side by side. In principle, a chain like ours can be flattened however long it gets. So is there always a shortcut?

*A calculation with branches on both sides grows past the roof of a tower. The tower grows, and is overtaken again, until it becomes as wide as the frame. Citation: Feng et al. 2023, Theorem 3.1. A plate: "assumed, not proven".*

In 2023, Guhao Feng and colleagues looked at calculations with brackets of every kind, using a small set of numbers. They showed that however tall you build a tower, some of these are too long for it, unless you also make it enormously wide. The proof leans on an assumption that nobody has proven, though most experts believe it.

*Lines run up an endless sheet. Beside it, an empty lot: "? floors".*

Now let the tower write its lines, one step at a time. How many floors does it need, if the calculation may be as long as you like?

**[pause, two seconds]**

*Five golden floors drop in. Citation: Theorem 3.3. Then a real tower of many floors.*

Five are enough. That's a tower designed on paper, so it tells you what writing makes possible, and not what a particular chatbot does. For real models, running out of floors is a leading explanation, and there may be more to it.

## 6 · Three dots

*Dots type themselves on the sheet, and for each one the tower lights up.*

Here's one doubt you should have. If every word is another climb, would it do to write anything at all? Jason Wei's team had a model write a row of dots, about as many as there are characters in the calculation.

*Four white bars: 6.5, 14.3, 6.4 and 6.1. Citation: Wei et al. 2022, Table 6.*

This was a smaller model, which got six or seven problems out of a hundred when it had to answer at once, and fourteen with a chain of thought. With the dots, it was back at six. And it was no better off when it wrote proper lines, but only after its answer.

*Two towers. A slip with a dot arrives at the second one, and its lamps stay dark. Then a slip with 14, and they light.*

So the extra climbs alone didn't help it. What it writes has to carry a result down to the next one.

*A single lamp in a tower, and two equal bars, 94 and 94. Then 6.7's calendar ring with its even beads, and beside it a pile of paper that grows and grows.*

And some questions have no chain to cut. On problems with a single step, the largest model got ninety-four out of a hundred, whether it wrote or not. And if you ask it for a birthday that it has never come across, you can give it all the paper in the world.

## 7 · The magic words

*Eight worked examples drop out of the picture: "no examples". A wall of small problems, and one of them, about Adam's candy, on the sheet at the tower's foot. A bar: 17.7. Citation: Kojima et al. 2022, Table 4.*

That same year, Takeshi Kojima and colleagues found that you didn't even need the examples. They took another model and a set of easier problems, and when it was simply asked, it got eighteen percent of them right.

*"Abrakadabra!" drops to the tower's foot and sets off a single climb: 15.5. Then "Let's think step by step."*

Then they began its answer for it. With "Abrakadabra", it got about sixteen. And with "Let's think step by step"?

**[pause, one and a half seconds]**

*The sentence drops, and four climbs follow each other. The bar shoots up: 78.7. The sentence fades, and the climbs start by themselves.*

Seventy-nine. For a while, people passed that sentence around like a spell. It has aged, though, because many of today's models have been trained to write before they answer.

## 8 · What the paper gives you

*The three climbs once more, with their slips.*

So what does a model get when it's allowed to write? It's nothing that it didn't know before. It gets more climbs, and a sheet of paper to pass on what it's found from one to the next, just what you got when we went through the brackets one by one.

*A sheet full of lines. The light moves off it and into the tower.*

It's tempting to say that the written lines are the reasoning. But the work is still done inside, on every climb, and whether the lines are an honest report of it is a question we'll come to later in this part.

*The chain of lamps. In the second one, 12 − 5 becomes 8, and red runs all the way up: 8, 16, 8, 24, 14, 56, 37. Tag: illustration.*

For now, there's a more pressing problem. If there's a slip near the start of a chain, and nobody notices, it's carried all the way up.

*Forty small chains with different numbers at the top. A golden question mark. End card: "Next: Ask It a Hundred Times".*

But we could ask the same model again, and it may end up with another number. So if you ask it forty times, and the answers don't agree, which one should you believe?

---

## For the video description

- **Look back:** in 2.9, which part of the machine is used again for every new word? And in 3.6, what are the two jobs of an example?
- **Pause and check:** what's the first digit of 47,586 + 52,414? On paper you'd start at the right, and every carry would wait for the one before. But look at the columns: each pair of digits adds up to nine, until the last one, which makes ten. So the carry runs through all of them, and the answer is 100,000. You've just taken a shortcut through a chain, and a tower can do the same in very few floors. Not everything that looks like a chain is one.
- **Try it:** ask a small open model for sums of ever longer numbers, once with "answer only" and once with written steps, and plot how often it's right. Then try calculations with nested brackets.
- **Fine print on the tower:** that ours manages three steps is our choice, so that the picture is easy to read. Nobody knows how many steps of arithmetic a real model can do in one climb, and it varies from step to step. The block that is good at doubling is an example as well, though the experiment in section 4 suggests that something like it happens. A new climb can also look back at the notes that earlier climbs left on every floor (2.10), and not only at the words on the paper.
- **Fine print on the shortcut:** 12 × 24 − 5 × 24 − 8 × 12 − 10 × 4 − 19 = 288 − 120 − 96 − 40 − 19 = 13. That such chains can be flattened at any length is shown for numbers that wrap round, like the hours on a clock (Liu et al. 2023, Theorem 2). It says that a low tower could do it, and not that a trained one does.
- **Fine print on the 57:** PaLM with 540 billion weights, on GSM8K, a set of school maths problems in words: 17.9 and 56.9 percent. The paper doesn't say which model gave the two answers about the apples. Smaller models, up to about ten billion weights, mostly got worse when they wrote first, because what they wrote was fluent and wrong.
- **Fine print on the lift:** six open models with 7 to 70 billion weights. The researchers tried many pairs of floors for each question and counted it as solved if any of them worked. There's no comparison with putting back something meaningless, so we can't say how much is luck. It shows what's possible, and it isn't a method you could use without knowing the answer. We show the better of two places where they put the river back in. By model: 42, 36, 47, 58, 66 and 63 out of a hundred.
- **Fine print on the proof:** the theorem is about calculations with whole numbers that wrap round at a prime number, like the hours on a clock. "Too long for it" means that for any fixed number of blocks, and a width that grows no faster than some power of the length, there's a length at which the tower gets some of them wrong. It assumes that two classes of problems, called TC0 and NC1, are different. The tower with five blocks was designed by hand, and has five heads per block. Its size is the same for every length, though the numbers inside may differ. The authors also trained small ones: with three blocks and written steps they were nearly perfect, while those with up to five blocks that had to answer at once did much worse.
- **Fine print on the dots:** measured on LaMDA with 137 billion weights, on GSM8K: 6.5 percent, 14.3 with a chain of thought, 6.4 with dots, and 6.1 when it wrote the lines only after the answer. Later, small models were trained specially to make use of dots, on two artificial tasks, and there it worked (Pfau et al. 2024). So dots can help with work that can be done side by side, but ordinary models haven't learned to use them.
- **Fine print on the magic words:** text-davinci-002, a version of GPT-3, on MultiArith, a set of problems with several steps. It's another model and an easier test than the one with the 57, so the two can't be compared. On MultiArith, eight worked examples with their lines got 93 percent. We quote the sentences as printed. On the harder GSM8K, "Let's think step by step" took it from 10.4 to 40.7 percent.
- **Read a page:** page 8 of Kojima et al., with all sixteen sentences.
- **Papers:** Wei et al. 2022, *Chain-of-Thought Prompting Elicits Reasoning in Large Language Models*, [arXiv:2201.11903](https://arxiv.org/abs/2201.11903) · Kojima et al. 2022, *Large Language Models are Zero-Shot Reasoners*, [arXiv:2205.11916](https://arxiv.org/abs/2205.11916) · Biran et al. 2024, *Hopping Too Late*, [arXiv:2406.12775](https://arxiv.org/abs/2406.12775) · Feng et al. 2023, *Towards Revealing the Mystery behind Chain of Thought*, [arXiv:2305.15408](https://arxiv.org/abs/2305.15408) · Merrill & Sabharwal 2023, *The Expressive Power of Transformers with Chain of Thought*, [arXiv:2310.07923](https://arxiv.org/abs/2310.07923) · Liu et al. 2023, *Transformers Learn Shortcuts to Automata*, [arXiv:2210.10749](https://arxiv.org/abs/2210.10749) · Pfau et al. 2024, *Let's Think Dot by Dot*, [arXiv:2404.15758](https://arxiv.org/abs/2404.15758)

## Notes for the recording

- Words to listen to: "Kojima", "Biran", "Guhao Feng", "Abrakadabra", "Yoko Ono", "GPT-2".
