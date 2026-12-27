# 5.3 · LoRA: Fine-Tuning on a Budget

- **Draft 2, after the audit, and as spoken.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- Nothing was trained. The sizes are arithmetic from GPT-3's published shape, and all scores and training curves are the papers' own. Sources are in [`FACTS.md`](FACTS.md). The patterns in the tables, the signals and the pages are made up and carry the tag "illustration".

**Objects that return**

- **The two files.** GPT-3 as a tower of 96 floors, and the small file as a gold cube.
- **The frozen table**, dim and under ice, and **the sheet** of changes in front of it. In the sheet, gold means up and white means down.
- **The pair.** One gold column at the left edge and one gold row on top. The shot to remember: their light sweeps across the frozen table and fills it.
- **The 192 tables**, two in each of GPT-3's 96 blocks.
- **The circle** of 3.3, for what a change can do to a signal.
- Red only for what's wrong, falls short or spills over. No blue, because the river isn't in this video.

---

## 1 · Two files

*A tower of 96 floors, GPT-3, grows out of the frame: 350 GB.*

Here are two files. The big one is GPT-3 after somebody trained it further, so that it turns plain questions into commands for a database, and it takes up three hundred and fifty gigabytes.

*At its foot lies a gold cube, and the camera dives down to it: 35 MB. Citation: Hu et al. 2021.*

The small one was made for the same job. It's thirty-five megabytes, which is roughly ten thousand times less.

*Two bars, 73.8% and 73.7%. Their ends sway by half a point.*

On a test, the big one gets seventy-three point eight percent right. If you take the original GPT-3 and add the small file to it, you get seventy-three point seven, and that's no real difference, because scores like these move by about half a point from run to run.

*192 tables fill the frame. Each gets its gold sheet, and a counter runs to 29,000,000,000.*

So we don't need a full copy for every new job, which is what we were wondering last time. What puzzles me is how. The small file holds a change for twenty-nine billion of GPT-3's weights, and there's no way that so many numbers fit into thirty-five megabytes.

*The cube in front of all of them. Title.*

So where are the rest of them?

## 2 · A hundred numbers from twenty

*The multiplication table fills in as a wave, with gold edges.*

I'd like to try a smaller version of that puzzle first. This is the multiplication table from school, with a hundred numbers in it.

*The 7 at the edge turns into −2, and its row flips colour.*

Nothing says that the edges have to run from one to ten, though. If I turn this seven into a minus two, its whole row changes with it.

*"How many numbers?" The cells go out.*

Now suppose you had to send me a table like that, with any numbers you like along its edges. How many numbers would you need to send?

**[pause, two and a half seconds]**

*Only the gold edges are left: 10 + 10. Light runs right and down, and where it crosses, a cell appears.*

Twenty are enough. You send the column down the side and the row along the top, and I can work out every cell, by multiplying one number from each.

*One cell should say 60. Turning an edge moves a whole row, then a whole column.*

But there's a catch. What if I need a table in which just this one cell is different? However you turn the numbers at the edges, a whole row or a whole column moves along.

*A second table with one lit cell, 36. First plus second gives 24 + 36 = 60.*

You could send me a second column and a second row, though, and tell me to add the two tables together. The second one is zero nearly everywhere, and it repairs that one cell.

*Pairs two, three and four join in, and the pattern gets richer. Tag: illustration.*

And that works for any pattern. With every further pair, a column and a row, I can build a richer one.

## 3 · The sum

*The camera pulls back over a frozen table: 12,288 rows, 12,288 columns.*

Now for a real one. A table in GPT-3's attention has twelve thousand two hundred and eighty-eight rows and just as many columns, which makes a hundred and fifty-one million weights.

*The shot to remember. A gold column and a gold row slide to its edges, and light sweeps the whole sheet full: 24,576 numbers.*

We don't touch any of those. We lay a sheet of changes on top of them, and to fill the whole sheet, all we need is one column and one row, not even twenty-five thousand numbers.

*The gold cube with a question mark.*

So what do you think is in the small file?

**[pause, two seconds]**

*It opens, and columns come out.*

It holds nothing but columns and rows, and we can check that the sum works out.

*Four pairs at the edges, 98,304 numbers. Then the 192 tables, and the sum.*

Each table gets four pairs, which is about ninety-eight thousand numbers. The file has them for the tables that make the queries and the values, in every one of GPT-3's ninety-six blocks, and that comes to nineteen million.

*× 2 bytes = 37.7 million bytes, and the cube.*

At two bytes each, that's just under thirty-eight million bytes. The paper rounds a little and says "roughly thirty-five megabytes", and there's our small file.

*The 192 sheets light up again. "Rank = number of pairs". Low-Rank Adaptation.*

So nothing was missing, because all twenty-nine billion changes were in there, written as columns and rows. The number of pairs that a table needs is called its rank. And this method, which Edward Hu and his colleagues at Microsoft published in 2021, is low-rank adaptation, or LoRA.

*The blame falls on the frozen table and only gets into the gold edges.*

To train it, you freeze the big tables, and let the blame change only the columns and rows.

## 4 · The bet

*A wall of possible changes, all noise. Four striped ones among them glow.*

But hardly any change you could make to a table can be written with four pairs. So why should the one we need be among them?

*A signal of eight numbers meets the row, and a dial shows one number.*

I find it helps to follow one signal through a pair. The row comes first, and squeezes the whole signal into a single number, which says how much of one particular pattern is in there.

*The number sets how strongly the column is added to the answer.*

The column is what then gets added to the answer, and that number only decides how much of it.

*3.3's plane. The four ones get their gold edges, and the circle closes into a line.*

You've met a table like this in the video on Muon. Adam's four ones are a column of ones times a row of ones, and they closed our circle into a line.

*A second pair opens the line into an ellipse.*

So one pair can only push the answer back and forth along one line, and every further pair opens up one more direction.

*Hundreds of directions, all lit.*

You may object that Muon went to great lengths to use hundreds of directions at once. But that was for a model learning everything from scratch.

*They dim, and three glow.*

Last time, fine-tuning mostly brought out a voice that the model already had. If that's all we want, then maybe a push in a few directions will do.

*The big table beside the sheet: thousands of pairs, and a few?*

That's a bet, and it's only a bet about the change. Nobody is claiming it for the big table itself, which would take thousands of pairs.

*The page, "we hypothesize" marked. Then bars: 73.8, 73.7, 73.4.*

It isn't proved, either. The paper says "we hypothesize", and then it goes and tries it out. Even with a single pair for each table, GPT-3 got seventy-three point four percent.

## 5 · What didn't shrink

*The tower, an arrow, the cube.*

So have we squeezed a model of three hundred and fifty gigabytes into thirty-five megabytes?

**[pause, one and a half seconds]**

*The cube alone in the dark, with a question it can't answer. The tower returns, the cube drops in, and the answer types itself (illustration).*

No, because on its own, the small file can't write a single word. You still need all of GPT-3 to run it, and what's small is only the difference.

*The sheet sinks into the weights, and the numbers move.*

You can even multiply out the pairs and add them to the weights, and then you're back to a file as big as the first.

*A hundred towers, 35 TB, become one with a hundred cubes around it, 354 GB.*

Where it pays off is when you want a hundred versions for a hundred jobs. As full copies, they'd take up thirty-five terabytes, but one GPT-3 with a hundred small files fits into about three hundred and fifty-four gigabytes.

*Two bars: 1.2 TB, 0.35 TB.*

Training gets cheaper, too. Adam only has to keep its running averages for numbers that change, so for GPT-3, the memory you need drops to less than a third.

## 6 · Two titles

*The two title pages.*

How far can you push the bet? In 2024, a team around Dan Biderman wrote that LoRA learns less than full fine-tuning. A year later, a company called Thinking Machines wrote that it can learn just as well, as long as you get a few details right. Can both be true?

**[pause, one and a half seconds]**

*A cloud of pages to learn, and a box with gold slots that grows wider.*

It comes down to how much there is to learn, and how much room you give it.

*The 2024 result, redrawn from its table: the white line climbs to 26%, the gold one to 22%.*

The first team took a model with seven billion weights, which could solve about fourteen percent of a set of programming problems, and had it read twenty billion tokens of Python code. Full training took it to twenty-six percent. LoRA only got to twenty-two, even with two hundred and fifty-six pairs for every table.

*Two squares to scale, 20 billion and 70 million tokens. Then three bars: 36, 50, 50.*

Then they gave it far less to learn, about seventy million tokens of worked examples. With sixteen pairs, it reached thirty-six percent, while full training reached fifty. But with two hundred and fifty-six pairs, LoRA got to fifty as well.

*The 2025 curves. The fan opens, and the higher ranks close in on the white line of full training.*

Thinking Machines stayed with the kind of data you'd use for fine-tuning. In their chart, lower is better, and the same thing happens. The runs with few pairs fall behind, one after another, and the ones with enough pairs end up right beside full training.

*The two pages again, an arrow from the second to the first.*

For huge amounts of text, they even point to the first team themselves, so the titles clash a lot more than the results do.

*A few pages slip into the box. Then the flood spills over the edge (illustration).*

A few columns and rows have room for a new manner, but not for twenty billion tokens of code.

*A dense, patternless sheet beside a striped one (illustration).*

And when the first team looked at what full training had changed on that big run, it was nowhere near low rank. That doesn't prove that no small change would have done the job, but full training didn't find one.

*Two bars, 62% and 55%. Then a row of columns that keeps growing and shrinking: how many pairs?*

Having so little room has a good side, too, because the model that learned less code also forgot less of what it knew before. What nobody can tell you yet is how many pairs your own data will need.

## 7 · Right or wrong

*The cube opens into 192 sheets.*

So that's how a file can be thousands of times smaller and still reach twenty-nine billion weights. It doesn't hold a model, only a few directions to push one in.

*Answers file past and get a tick or a cross. Only the mark travels back to the one pair.*

And there's another case where a single pair for each table was enough. Thinking Machines had a model practise maths without showing it any solutions, and all it ever found out was whether its answer was right. Their explanation is that there's so little news in that, it doesn't take much room.

*3, 5, 7 and 22. Three attempts, all crossed out. The space for the solution stays empty.*

But I find that strange in another way. Take a puzzle, such as making twenty-two from three, five and seven. Anyone can check an attempt with a calculator. But suppose that nobody has a solution to show.

*End card: "Next: Sample, Check, Keep".*

If the model never gets to see a right answer, where does the first one come from?

---

## For the video description

- **Look back:** in 3.3, why did Adam's four ones close the circle into a line? And in 3.2, what does Adam have to remember for every weight?
- **Pause and check:** a table has 4,096 rows and 4,096 columns. How many numbers do sixteen pairs take, and what share of the table is that? (131,072, so less than one percent.)
- **Try it:** compare ranks 1, 8 and 64 on the small task from 5.2, and tune the step size for each. LoRA usually wants one about ten times larger than full fine-tuning.
- **Fine print:** full training of GPT-3 changed all 175 billion weights; the small file reaches the 192 tables for queries and values, 29 billion. Our sum gives 18.9 million numbers and 37.7 million bytes. The paper rounds to 18 million numbers and "roughly 35MB", so "ten thousand times less" is rounded too; by our sum it's about 9,300. The scores are for turning questions into SQL (WikiSQL), where results vary by about half a point from run to run. The sheet of changes is also multiplied by a fixed number, which we left out. The columns start at zero, so that training begins from exactly the original model. The 350 gigabytes of memory are for training with LoRA. "Learns less" was measured with tests, such as writing a program that works, and "without regret" mostly with the surprise on new text, so the two studies don't measure quite the same thing. On a broad mix of chat data, the 2024 team found that 16 pairs could keep up in conversation, but not in maths. The 70 million tokens are one reading of the examples; the scores are each method's best after up to 16 readings. Both studies advise including the MLP's tables, which the GPT-3 file left out. "Far from low rank" was measured on the run with code only; the authors point out that a low-rank solution may still exist, even if full training doesn't find it. "Forgot less" is the average of three tests of everyday reasoning and science, 62 against 55 percent after the code run; after the maths texts, there was almost no difference. The match with a single pair in learning from right or wrong was found with a model of eight billion weights.
- **Read a page:** page 4 of the LoRA paper, section 4.1.
- **Papers:** Hu et al. 2021, *LoRA*, [arXiv:2106.09685](https://arxiv.org/abs/2106.09685) · Biderman et al. 2024, *LoRA Learns Less and Forgets Less*, [arXiv:2405.09673](https://arxiv.org/abs/2405.09673) · Schulman and Thinking Machines Lab 2025, [*LoRA Without Regret*](https://thinkingmachines.ai/blog/lora/)
