# 5.7 · Which Move Won the Game? Critics and Credit

- **After the audit, as spoken.** Narration is plain text and matches `scenes/*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- Every value and credit on the tree is exact arithmetic under the counting rules of [5.4](../05-04-sample-check-keep/FACTS.md), computed by [`experiments/credit.py`](experiments/credit.py). The learning critic in section 5 and the 3,000 games in section 7 are real runs of random games (seed 0). No network was trained. Pocket, its critic, the Go game and the long staircase are imagined and carry the tag "illustration". Sources in [`FACTS.md`](FACTS.md).

**Objects that run through the video**

- **The tree** of 5.4, drawn with its [`countdown_tree.py`](../05-04-sample-check-keep/scenes/countdown_tree.py).
- **The coin.** A win is one point, cut into 27 coins, so that nothing in this video needs a fraction.
- **The staircase**, the shot to remember. A game becomes a flight of steps, one for every position, as high as its value. Credit is the difference between two steps. In section 6 the middle step slides up and down while both ends stay fixed. In section 8 it returns with hundreds of steps.
- **The dial**, a brass knob, from "trust the critic" to "wait and see".
- Pale gold: coins, value and credit gained. Red: credit lost.

---

## 1 · Two moves

*The golden path close up: 5 × 3, then + 7, and the 22 lights up. A question mark beside each move.*

Here's our model, winning a game. It has a three, a five and a seven, it multiplies five by three, it adds the seven, and there's the twenty-two. That took two moves. Which of them would you give more of the credit?

**[pause]**

*The whole tree. Eight first branches go dark. Plates: 1 of 9, 1 of 3.*

There's a good case for the first one. It had nine ways to start, and after eight of them the game can't be won any more, whereas the second move only had three signs to pick from. Then again, it's the second one that brought in the win.

*Back to the path. A full 1 lands on both moves, then both become question marks. Title.*

So far, we've never had to choose, because the score at the end counted in full for every move. Today we'll work out a separate credit for each of them, and by the end, the very same game will have two different answers.

## 2 · Twenty-seven coins

*A large coin marked 1 breaks into 27 small ones, one for every path of the tree.*

A win is still worth one point, but let me cut that point into twenty-seven coins, one for every path through the tree, so that we never need a fraction. And let's go back to a model that chooses blindly.

*A ball climbs every path once, and the coins spread out: one per path.*

If you play every path once, you collect twenty-seven coins, so before the first move, a game is worth one coin on average.

*Close up: 15 and 7, with three ways on. "worth ?"*

Now it has played five times three, and there's a fifteen and a seven on the table. How much is the game worth now?

**[pause]**

*27, 0, 0 level out to 9 each. Then every position gets its value.*

One of the three ways on pays twenty-seven and the others nothing, so it's worth nine. And after any other first move, it's worth nothing at all. That number, how well things usually go from here, is called the value of a position.

## 3 · The staircase

*Three columns of coins: 1, 9, 27. The new coins of each step light up: + 8, + 18.*

If I set those values side by side, our winning game turns into a staircase, from one, to nine, to twenty-seven. The first move took us up by eight, and the second by eighteen, and that's the credit I'm after: how much a move changed what we could expect. Its proper name is the advantage of the move.

*From the middle column, one way leads up and two lead down.*

So the plus gets more than twice as much. The five times three was a real find, but a player who chooses blindly will still throw it away two times out of three.

*Both credits in one column: 26.*

Put the two credits on top of each other, and you get twenty-six, which is the twenty-seven coins it won, minus the one you'd have expected anyway. That's the "better than expected" of the last video, now shared out between the moves.

*A lost game: 1, 9, and a last step that hasn't appeared yet.*

What I really like is what this does with a lost game. Here's one that starts with the same five times three, and then subtracts the seven. What credit does each move get?

**[pause]**

*The last step drops to the floor: + 8, and − 9 in red.*

The first still gets its eight, because it was just as good a move as before, and the minus loses nine. So the game as a whole comes out at minus one, but the blame lands on the move that spoiled it.

*5 + 3: 1, 0, 0.*

And if you start with five plus three, you lose your one coin right there. Whatever comes second gets zero, since there was nothing left to win or to spoil.

## 4 · A different player

*The tree. At 15 and 7 only the plus is left, and it carries the whole branch.*

Now I'll change one thing. Suppose the model has learned the second half by heart, so whenever it has a fifteen and a seven, it adds them, while its first move is still a blind guess. It plays the very same game as before, and wins. Who gets the credit this time?

**[pause]**

*The turn: the middle column rises from 9 to 27, the first from 1 to 3. Credits + 24 and 0.*

With a fifteen and a seven on the table, this player always wins, so the position is worth the full twenty-seven. At the start, one guess in nine leads there, which makes three coins. So five times three gets twenty-four, and the plus, which finished the game, gets nothing.

*Both players side by side, with the same two moves.*

You might have thought that credit belongs to a move. It turns out that it also depends on who's playing, because it asks how much better this went than it usually does for them. Once the ending has become a habit, the credit moves back to the choice that's still open.

## 5 · The critic

*A tree that branches again and again until it's a haze.*

All of this was easy because I could count the leaves. In most games there are far too many, so where would the values come from?

*Random games climb our tree. The average after 5 × 3 wanders and settles near 9. "our run, seed 0".*

We can learn them, from the same games that we're playing anyway. Every time a game comes through a position, note how it ended, and keep the average. In our tree, that number jumps around for a while and then settles close to nine, for this particular player.

*A network looks at 15 and 7 and holds up a stack of coins, nudged up after a win and down after a loss.*

With too many positions for a list, you train a network instead, which looks at a position and predicts the coins. If the game ends better than it said, the prediction gets nudged up, and if it ends worse, down. It's called a critic.

*A Go board fills up. AlphaGo Zero, 2017. 100 : 0.*

Predicting the winner from a position can take you astonishingly far. In 2017, a program called AlphaGo Zero learned the game of Go only by playing against itself, with one network that suggested moves and predicted the winner. By a hundred games to nil, it beat the version that had won against the champion Lee Sedol.

## 6 · A bad critic

*"what if": three balls take the fork after 15, and all miss. The critic says 0.*

But a critic starts out knowing nothing, and our run was lucky early on. Suppose instead that the first three games through fifteen and seven had all missed, which happens about three times in ten. Then the critic would tell you that this position is worthless.

*The staircase in the critic's numbers. The start is right; the middle drops from 9 to 0.*

Let's go back to our guessing player and its winning game, with that critic watching. It's right about the start, which is worth one coin, but wrong about the middle. What happens to the credits?

**[pause]**

*Credits − 1 and + 27. The eight hopeless openings beside them, each − 1.*

Five times three now gets minus one, which is exactly what the eight hopeless openings get. To this critic, the best start there is looks no better than the worst.

*The middle step slides up and down, the credits trade, and the sum stays 26.*

But look at the sum. It's still twenty-six, wherever I put the middle step, because whatever I take from one move goes to the other. The critic has only messed up how it's shared.

## 7 · One dial

*The second credit is copied, not moved, onto the first: − 1 + 27 = 26. The middle slides, and nothing changes.*

And that suggests a way out. We could count the later credit for the first move as well, without taking it away from the second. The two no longer share out twenty-six, but look at what the first one gets: minus one plus twenty-seven, which is twenty-six, and the mistake in the middle has cancelled out.

*The credit of 5 × 3, game by game: two clouds, at − 1 and 26, with the average at 8.*

The catch is that the opening is now at the mercy of whatever happens later. When the plus follows, it gets twenty-six, and in the two cases where it doesn't, minus one. On average that's eight, which is right, but no single game ever says eight. And in a longer game, the luck of every later move would land on it.

*The dial. All the way down, both clouds become one at − 1. Halfway: 12½ and − 1, average 3½.*

How much of that later credit you count is a dial. All the way up, the opening is judged by how the game ends, which is right on average, but it jumps. All the way down, you trust the critic, and here the jumping is gone, but every game repeats the critic's mistake. Halfway, in this little game, you get exactly half of each.

*3,000 games. The running average closes in on 8. The critic's line stays at − 1, until the critic improves.*

And those are different kinds of trouble. Jumping averages out if you play more games, but the critic's mistake doesn't, until the critic itself gets better.

*The paper, the dial, λ, and bars that shrink with each later step.*

This dial comes from John Schulman and four colleagues at Berkeley, in 2015, and they called it generalised advantage estimation.

## 8 · One answer, one move

*Two towers, the language model and the critic. The critic goes into a bin.*

Now the odd part. Many recent recipes for language models throw the critic away.

*Pocket’s answer in two rows of large tiles, token by token, with what the critic expects: leaps at "*" and "3", then at "+". Tag: illustration.*

With a language model, every token is a move, and the critic is typically a second model, about as large as the first, which reads along and predicts the final score after every token.

*Two towers of the same size. Then hundreds of grey tokens and a single coin at the end.*

When DeepSeek left it out in February 2024, they gave two reasons. A second model of that size takes a lot of memory, and since the score only arrives with the very last token, it's hard to train a critic that's right at all the others.

*Four curves, traced from the paper's Figure 1, as the dial turns up. On screen: one model, 7 billion numbers, a learned judge.*

In the same month, the group at Cohere from last time tried our dial on a model that writes chat replies, with a learned judge keeping score. The less they trusted the critic, the better it went. They suspect that a pretrained model starts out so good that the jumping does little harm, and isn't worth trading for the critic's mistakes.

*The answer in one frame: one move. Eight answers and their average, ½. Then + ½ on every token.*

You can go further, and treat the entire answer as one move. Then there's only one value left to know, the one at the start, and you can measure it, by asking the same question several times and taking the average, as we did last time. The price is that every token gets the same credit again, the good lines along with the bad.

*A staircase of hundreds of steps. It clears, both ends are pinned, and the steps between them fill in again.*

For a single answer, that has worked well. But when a model works through hundreds of steps, our first question comes back, and so do the critics. One recent method does what we did: it pins down both ends of the staircase, and asks a language model for the steps in between.

## 9 · Yesterday's games

*The winning path once more. Then the two staircases grow, one for each player.*

So which move won the game? For a player who's guessing, it was mostly the plus, and for one who knows the ending, it was all five times three.

*A wall of finished games goes grey.*

But that means the credits belong to one particular player, and after a single step of training, it's a slightly different one. Strictly speaking, all of those games are out of date, and playing new ones is the expensive part.

*One grey game glows. End card.*

Is there a way to train today's model on yesterday's games?

---

## For the video description

- **Look back:** in 5.4, a game that was one sign away from winning went into the bin. Which of its two moves would you keep now? And in 5.6, why did it cost nothing to subtract what you expected?
- **Pause and check:** a player adds fifteen and seven half of the time, and starts blindly. What are the credits in our winning game? (The position after 5 × 3 is worth 13½, the start 1½, so 12 and 13½.)
- **Try it:** work out the value of every position in the tree by hand, then let a critic learn them from random games: [`experiments/credit.py`](experiments/credit.py).
- **Fine print:** "Expected" always means on average over what this player would do from here. From any position, the credits of its possible moves average out to zero, each counted as often as it's played. With the dial all the way down, the credits of a game add up to its score minus the value of the start, whatever the critic says in between. Turn it up, and later credit is counted again for earlier moves, so the sum grows: in our winning game it's 26 plus λ times the second step. That repairs only the first move. With the critic that says 0, the plus gets 27 instead of 18 at every setting, which does no harm, because its two rivals are 9 too high as well. If the critic is wrong about the start as well, every opening is off by the same amount, which is a baseline and doesn't change which way we're pushed on average. Paying 27 coins instead of 1 only makes the steps 27 times as large. For the credit of 5 × 3, with a critic that says *w* for the position after it, and the dial at λ, the average is off by (1 − λ)(w − 9), and the spread is λ × 12.7. The halving in the voice is exact only in this little game, where a single move follows; in longer games the dial works on every later step, with weights λ, λ², λ³. Trusting the critic is only a mistake if the critic is wrong: with the true values, the dial could stay all the way down. The paper has a second dial, γ, for scores that count less the later they come; we've left it at 1.
- **AlphaGo Zero** also got the rules of the game, and tree search did much of the work. It trained its network to copy the search's moves, which isn't the policy gradient of this part.
- **The language model results:** the test with the dial used PPO, the subject of the next video, on a model with seven billion numbers, with a learned judge as the score instead of a checker. The dial stood at 0, 0.5, 0.95 and 1. In the same paper, treating the whole answer as one move also did better than going token by token, on summaries and on chat replies.
- **Read a page:** page 5 of the GAE paper, where the two ends of the dial are written out below equation 16.
- **Papers:** Schulman et al. 2015, *High-Dimensional Continuous Control Using Generalized Advantage Estimation*, [arXiv:1506.02438](https://arxiv.org/abs/1506.02438) · Silver et al. 2017, *Mastering the Game of Go without Human Knowledge*, [Nature 550, 354–359](https://doi.org/10.1038/nature24270) · Shao et al. 2024, *DeepSeekMath*, [arXiv:2402.03300](https://arxiv.org/abs/2402.03300) · Ahmadian et al. 2024, *Back to Basics*, [arXiv:2402.14740](https://arxiv.org/abs/2402.14740) · Stiennon et al. 2020, *Learning to Summarize from Human Feedback*, [arXiv:2009.01325](https://arxiv.org/abs/2009.01325) · Shan et al. 2026, [arXiv:2604.10701](https://arxiv.org/abs/2604.10701), on why learned critics are often avoided with language models · Zhu et al. 2026, *LLM Value Functions for Credit Assignment in Agentic RL*, [arXiv:2610.15840](https://arxiv.org/abs/2610.15840) · Sutton & Barto, [*Reinforcement Learning*](http://incompleteideas.net/book/the-book-2nd.html), 2nd edition, chapter 13
