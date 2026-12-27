# 5.4 · Sample, Check, Keep

- **Final, after the audit, and as spoken.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- The run on the tree is ours and real: chances on 27 paths, computed by [`experiments/tree.py`](experiments/tree.py), saved attempt by attempt in [`data/run.json`](data/run.json). No network was trained. Pocket is imagined and carries the tag "illustration". The other scores are from the STaR paper. Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The tree**, the picture of all of 5.4 to 5.8: [`scenes/countdown_tree.py`](scenes/countdown_tree.py). It grows upwards and fills the frame, from the tiles 3, 5, 7 to 27 leaves, each with its number. The one that says 22 is gold, the seventh from the left. The trunk is a cable of strands, one for each leaf, so **the thickness of a branch is its probability**. When a branch swells, the others make way, and none is ever covered. How to use it: [`FACTS.md`](FACTS.md).
- **The ball** of 1.4, the dice. Here it climbs the tree along one strand.
- **The calculator with one lamp**: gold for right, a red cross for wrong.
- **The bin**, where the misses go. At the end we look inside.
- **The shot to remember:** round after round, the golden path swells from a thread until it's nearly as thick as the trunk.
- Gold: the winning leaf and path. Red: wrong answers. No blue, because no river is shown.

---

## 1 · Make twenty-two

*Three large tiles, 3, 5 and 7, under a gold frame. 22 lights up in it as it's spoken, and the signs drop in between the tiles.*

Here's a small puzzle. You have a three, a five and a seven, you can add, subtract or multiply, and by using each number once you have to make twenty-two. It's worth trying for a moment before I go on.

**[pause, four seconds]**

*A ring closes round the 22 while the signs change. Then two wrong tries with a red cross, and 5 × 3 + 7 = 22 in gold.*

If you got it, you probably tried a few things that didn't work, until one of them did. I'd like a model to learn it in much the same way.

*Three worked pages with a pen of light on each. The writing fades, then the pages, and a calculator with a single lamp is left. "right": gold. "wrong": a red cross.*

So far, somebody always had to write out what a good answer looks like, and the model learned to imitate it. This time nobody writes anything, and all we have is a calculator that says right or wrong.

*The lamp glows over the title.*

Is that enough to learn from?

## 2 · Twenty-seven paths

*Two of the three tiles light up, in three ways. +, − and × drop in. The tiles sink to the foot of the frame and nine branches grow, each with its move.*

Let's draw everything that you could possibly do. First you pick two of the three numbers, and there are three ways to do that. Then you add them, subtract the smaller from the larger, or multiply them, which makes nine first moves.

*The plates now show what's left over, "15 7". Three twigs grow from each, in a wave, and 27 numbers open. The three 15s light up with the three paths that lead there.*

Now two numbers are left, and you choose a sign once more, so there are twenty-seven paths through this game, and at the end of each one hangs a number. Some of them end on the same number, but they got there by different moves, so I count them all.

*All but one step back. The golden leaf, 22, and its path.*

Only one of them says twenty-two: five times three, and then plus seven.

*Close-up of the trunk: a cable of 27 strands. Balls climb along them, and the camera draws back with them. One branch swells, and most balls follow it.*

Our model is going to be as plain as possible. Think of the trunk as a cable with twenty-seven strands, one for each leaf. To play, it picks a strand blindly and follows it to the end, so the thicker a branch is, the more often it's taken.

*"policy". The branches go back to equal: "1 in 27".*

A rule like that, which says how likely every move is, is called a policy. At the start all twenty-seven are equal, and it has no idea that one of them is better.

## 3 · Luck

*"round 1". Twenty-seven balls climb, each leaves a cross at the lower left, and the misses drop into the bin.*

So let's have it play twenty-seven times. Since one path in twenty-seven wins, you might expect to see about one win.

*"0 of 27".*

We got none at all, which isn't unusual, since it happens in more than a third of such rounds. There's nothing to learn from yet, so we play another one.

**[pause, three seconds]**

*The ninth ball of round 2 reaches 22. Everything else goes dark, and the solution stands on a lit page. "written by whom?"*

And there it is, on the ninth try, a complete and correct solution, written out step by step. But nobody has ever shown the model one, so where did it come from?

**[pause, two seconds]**

*"by the model itself". The page shrinks into the trunk.*

It came from the model itself. That was luck, of course, but it's as good an example as anyone could have written, so we can do with it what we did two videos ago, and fine-tune on it.

*The golden path gets one more strand.*

On the tree, I'll stand in for that with something simpler: every win adds one more strand along its path. How much a single win counts is my choice.

*A second win in the same round. "3 of 29", "1 in 10".*

There were two wins in this round, which makes three strands out of twenty-nine, so the lucky path now comes up about one time in ten.

*Round after round, 27 real tries each. The golden path swells, white bars for the chance of winning grow at the lower right, and the other branches make way.*

And then we go round again. The next rounds bring one win, then two, and then ten, which was lucky again. But every win makes the next one more likely, so luck has less and less to do with it. After eight rounds, it solves the puzzle about seven times in ten.

*"sample", "check", "keep" over the moving tree, with an arrow back to the start. "luck" becomes "habit".*

And that's the whole method: you sample a lot of attempts, check them, keep the winners to train on, and repeat. The first win is luck, and the loop turns luck into a habit.

## 4 · The missing strand

*The golden strand is pulled out of the tree. The leaf hangs in the air, still gold.*

But look at what all of this depends on. Suppose that this one strand had been missing at the start, and nothing else had changed. How many rounds would it take now?

**[pause, three seconds]**

*Balls stream up. Round 1, 10, 100, 1,000, 10,000. "0 wins", and the bin fills.*

It would never get there. The calculator works as well as before, but it says "wrong" every single time, so there's never anything to keep.

*Left, a worked page, "show it", fades. Right, the calculator, "recognise it", lights up. The strand comes back, and a ball climbs it.*

You might have thought that learning needs correct examples from somebody who knows. It turns out that being able to recognise a right answer is enough, as long as the model gets there by itself every now and then.

## 5 · One rung at a time

*The tiles at the foot change to 4, 6, 9, and the golden path is wrong. Then Pocket's tower with five puzzles and its attempts, all fed by the same tower (illustration).*

Now, our tree has only learned a single puzzle by heart, and if you change the numbers, it's no use at all. A language model like Pocket is different, because it uses the same numbers inside for every puzzle, so what it picks up from one can help with the next.

*The paper's first page. Three worked sums. A wall of hundreds of tries, of which the right ones turn gold.*

In 2022, a group at Stanford and Google tried this for real, with a language model that had to add long numbers. They put a few worked sums in front of it, so that it knew what the working should look like, let it try thousands of others, and trained it on the ones that came out right.

*A wrong sum, then the same sum with "hint: 883". The hint is crossed out: "no hints".*

They also had a version that was shown the right answer after a mistake, as a hint, and then had to find a reasoning for it. I'll stay with the one that got no hints.

*Their Figure 4a, large, traced from the PDF: rounds along the bottom, sums it gets right up the side. One digit, two digits, and three crawling along the floor up to round 12.*

Along the bottom are the rounds, and each line is for sums of one length. With one digit, it's nearly perfect after two rounds, and two digits take a lot longer. With three, almost nothing happens for twelve rounds. Is that the missing strand again?

**[pause, two seconds]**

*Three digits lift off, then four, then five.*

It isn't, because once the shorter sums are solid, it takes off, and then four digits do, and then five.

*Two worked sums side by side, 24 + 59 and 624 + 259. All lines match but one: "one more line".*

The way I read it, a longer sum is the same working with one more line. So a model that's sure of the short ones will sooner or later get a longer one right by luck, and then there's something to keep.

## 6 · Squirrels are not small dogs

*Five answers, (a) to (e), and the key on (d). A squirrel runs up a tree and a small dog barks. The question from the paper.*

The same group also tried questions of common sense, with five answers to choose from and an answer key as the checker, and there's one I'm rather fond of. A squirrel ran up to its home, so where is the small dog likely to be barking up?

*The model's two sentences appear as they're spoken.*

The model wrote: "Squirrels are not small dogs. Therefore, the answer is tree."

**[pause, two seconds]**

*The calculator sees only "tree (d)", and the lamp turns gold: "keep". Then a ball hops over the five answers: "1 in 5, by guessing".*

That's correct, and so is the bit about squirrels, but the one doesn't follow from the other. The checker only looks at the answer, so it would keep a page like this one, and with five choices, even a blind guess is right one time in five.

*Three walls of a hundred cards: 37, 60, 69. Citation: their Table 1.*

On the whole the loop still helped a lot. On new questions, the model started at thirty-seven percent. Training it on the right answers alone, without any reasoning, got it to sixty. And the loop, where it learned from its own reasoning, got it to sixty-nine.

*Five bars; the dice are crossed out, and the tallest bar is taken. Then a wall of questions, one answer each, and some turn gold.*

I should say that they didn't roll dice the way we did. Their model wrote down its likeliest answer, once for every question, and its luck came from having thousands of questions.

*A page of working whose lines dissolve into nonsense, while the last line stays right and the lamp stays gold (illustration). "stuck".*

When they did let it roll the dice, to get more winners, more of them were right for the wrong reasons. In the sums, the working dissolved into nonsense, and the model got stuck.

## 7 · The bin

*The full-grown tree. The bin tips over, and its 153 attempts fill the frame, each a tiny path, the real ones of our run.*

So we have an answer to our question. You can learn from nothing but right and wrong, as long as you're lucky now and then. But I'd like you to look at what we've thrown away, which is a hundred and fifty-three of our two hundred and sixteen attempts.

*One of them grows into the tree: 5 × 3 = 15, then 15 − 7 = 8, right beside the golden twig.*

Here's one that went five times three, which is fifteen, and then minus seven. It was one sign away from winning, and we've treated it like all the rest.

*"keep", "throw away". Then the score as one tall bar, pushed upwards.*

All we can do so far is keep a page or throw it away. What I'd rather do is raise the score itself, the share of attempts that win, little by little, the way we've always brought the surprise down.

*The calculator picks a page, and the blame starts from its words. Then the blame starts from the score instead, runs to the calculator, and stops at its casing.*

But until now, the calculator only picked the pages, and the blame started from the words on them. If we want to push on the score, the blame has to start there, and the score comes out of a calculator.

*A gold question mark. End card: "Next: The Policy Gradient, from scratch".*

So how do you pass blame back through a calculator?

---

## For the video description

- **Look back:** in 5.2, whose words were counted, and who had written them? And in 1.4, why did we roll dice instead of always taking the likeliest word?
- **Pause and check:** how likely is a first round of 27 tries without a single win? (26/27, multiplied by itself 27 times: about 36%.) And with 100 tries? (About 2%.)
- **Try it:** run the loop yourself, from the equal tree: [`experiments/tree.py`](experiments/tree.py). Then let a win add ten strands instead of one, or take the winning strand out.
- **Fine print:** a path is two moves. A move takes two numbers and one sign, 5 × 3 and 3 × 5 count as the same move, and we always subtract the smaller from the larger. Different paths can end on the same number, and we count them separately, so the 27 leaves show 17 different numbers. If you allow negative results, there are 48 paths, and still only one makes 22. The run shown is the first one we drew. On average over 20,000 runs, the chance of a win after eight rounds is about 69%. One strand for each win is our choice; more strands learn faster. It amounts to fitting the chances to all winners so far, plus one copy of every path to stand for what the model did before. STaR differs in some ways: every round trains the original model again, only on the winners of the latest round. All our figures are for its version without hints; with them, the 69 becomes 73. The sums came with ten worked examples of each length. The 37, 60 and 69 are for the same model, with six billion numbers, on 1,221 common-sense questions that weren't part of its training. The 37 is with ten worked examples in front of each question. The 60 was trained on all the right answers, the 69 on about 70 percent of the questions, those it had got right itself. For a sense of scale, GPT-2, a smaller and older model, never got going at all, not even on sums. The worked sums on screen are ours, a little simpler than the paper's.
- **Read a page:** pages 13 and 14 of the STaR paper, a collection of right answers with strange reasons.
- **Papers:** Zelikman et al. 2022, *STaR: Bootstrapping Reasoning With Reasoning*, [arXiv:2203.14465](https://arxiv.org/abs/2203.14465) · Cobbe et al. 2021, *Training Verifiers to Solve Math Word Problems*, [arXiv:2110.14168](https://arxiv.org/abs/2110.14168), where the checker is itself a trained model
