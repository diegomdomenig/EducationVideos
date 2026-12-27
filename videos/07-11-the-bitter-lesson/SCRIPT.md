# 7.11 · The Bitter Lesson

- **Draft 2, after the audit; this is the text as spoken.** Narration is plain text. *Italics* describe the picture. **[pause]** means real silence.
- No model was trained or run by us. The two curves are read out of Figure 3a of the AlphaGo Zero paper by [`experiments/read_curves.py`](experiments/read_curves.py) and stored in [`data/go_curves.csv`](data/go_curves.csv). Every quotation is word for word, with its place in [`FACTS.md`](FACTS.md). The games on the boards, the four small pairs of lines, the random game and the random letters are ours, tagged "illustration".

**The thread.** Two programs learn Go, one from human games and one from nothing but its own. The human student leads, flattens out, and is overtaken, although it stays the better one at guessing what a person would play. Sutton's essay says that this is the story of the whole field. We ask what it really claims, how well it's supported, and sort our own series by it, until one card won't go on either pile: the text that people wrote. Then the viewer can answer the question the video has been walking towards: which of the two students is a language model? From there on it's a real dispute, with a third player that speaks for both sides.

**Objects that run through the video**

- **The two lines**, in a landscape as wide as the frame: a white one for the human student and a gold one for the other. They open the video, become the shape of Sutton's argument, and close it.
- **The fingerprint.** Whatever people have put in by hand carries a softly glowing whorl. The white line is woven out of them, the gold one is smooth. Each patch of whorls is one painted image.
- **The two piles**: left "what people found out", right "a way of finding out".
- **The shot to remember** (section 6): the last card is a page of internet text. We fly into it until a single letter fills the frame, and it's made of fingerprints. We fly back out through millions of pages, and next to the opening picture stands the tower of 2.1, which rises and comes to rest on the white line.
- White: scores, and the human student. Gold: the surprise. Red: what's lost. Blue only for the tower's river.

---

## 1 · Two students

*Two large Go boards at a slant, stones dropping onto both. Old game records rain down on the left one; on the right one nothing helps.*

Two programs are learning to play Go. They have the same network inside, and the same three days to learn. One of them gets to study a large collection of games that people have played. The other only gets the rules, and has to find out the rest by playing against itself.

*The boards shrink and an axis appears, start to day 3. After three hours white is high up and gold near the bottom. A plate asks for your bet.*

After three hours, the one with the human games is a strong player already, and the other one is grabbing stones like a beginner. If you had to bet on one of them for the end of day three, which one would you take?

*The race fills the frame. Gold catches white and passes it.*

Within the first day, the beginner had caught up, and then it kept on climbing, while the other one was levelling off.

*A board with glowing points; then two columns, 54% and 49%. Beside them the race: predicting people, playing Go.*

There's a detail here that I'd like you to hold on to. When both of them had to guess which move a human professional would make, the student of human games was still the better one, right up to the end. It was better at predicting people, and worse at Go.

*AlphaGo Zero, 2017. The essay's page slides over the race: Rich Sutton, 2019. The title.*

You've met the winner before, because it's AlphaGo Zero, from 2017. A year and a half later, Rich Sutton, one of the founders of reinforcement learning, wrote that this keeps happening, all over AI, and he called it the bitter lesson.

## 2 · Four stories

*The lit page; then four panels, chess, Go, speech, vision. In each a white line made of fingerprints levels off and a gold one passes it (illustration).*

His essay is short, about eleven hundred words, and most of it is four stories. In chess and Go, and in understanding speech and pictures, people first tried to build in what they knew. And every time, he says, they were beaten in the end by something that knew less, and computed more.

*The four panels merge into the measured race. His words sit on the steep part and on the flat part. "His axis: decades of research", "ours: three days of training".*

You can lay his argument right on top of our picture. Building in human knowledge "always helps in the short term", which is this steep part. But "in the long run it plateaus". His axis is decades of research, and ours is three days, so this is a comparison and not a proof, but the shape is the same.

*The race runs back to its fifth hour. A figure stands on the white line, and its best idea hangs in the air as a large fingerprint.*

And it's bitter because you're standing right here when you have to choose. The thing you built is winning, and it's your own best idea.

## 3 · Four chips

*Chips without end behind the slogan.*

People like to sum this up as "scale is all you need", so make it bigger, and stop thinking. Is that what it says?

*Four big chips on the left, forty-eight on the right, a game between them. Two question marks. **[pause]***

Let's test that on a match. AlphaGo Zero played a hundred games against the version that had beaten the champion Lee Sedol. One of them ran on four chips, and the other on forty-eight. Which one was which?

*The four light up in gold. A hundred golden boards; then the view backs away over millions of practice games. Before: 4.9 million games. On the day: 4 chips.*

The four were Zero's, and it won all hundred games. It hadn't come cheap, because it had played nearly five million games against itself before that. But the computing had gone into learning, and not into a bigger machine on the day.

*A chess rule carved in stone and a search tree. As the chips below double, only the tree grows.*

Sutton does think that computation is what counts in the end, but he cares about where it goes. If you write a rule about chess into a program, it's worth exactly as much on next year's computer as on this one. But a program that tries out moves, or learns from its games, gets better whenever the computer does. He names two of those, search and learning.

## 4 · Told or tested?

*A light searches the page. Tables: 0, experiments: 0, stories: 4.*

When an argument is this neat, it's worth asking whether we've been shown it, or only told. The essay has no table and no experiment, just those four stories, and he's the one who picked them.

*The search tree of Deep Blue fills the frame; then 8,000 small squares, all fingerprints. At the end half tree, half fingerprints: search, or knowledge?*

Take his first one, the chess computer Deep Blue, which beat the world champion in 1997. It did search on a massive scale, through more than a hundred million positions a second. But to judge them, it looked at some eight thousand features, like how safe the king is, and most of those had been made or tuned by hand. So for me, this story alone can't tell you which of the two did it.

*A chessboard, AlphaZero, and a hundred games as small squares: 28 won, 72 drawn, 0 lost.*

What came twenty years later is better evidence. A relative of our winner, called AlphaZero, learned chess from the rules alone. Then it played a hundred games against one of the strongest programs around, full of chess knowledge that people had built in, and it didn't lose a single one.

*A large fingerprint leaves the chess king and settles on the plan of a network, then on the pile of data.*

But the human ingenuity isn't gone, as the roboticist Rodney Brooks replied within a week of the essay. It has only moved, he said, into the design of the network, and into collecting the right data.

## 5 · Two piles

*Two pools of light with their names.*

So let's try the idea on something you know well, which is this series. On the left goes whatever people found out and built in, and on the right, whatever is a way of finding out.

*A ball rolling downhill goes right. A page with ticks and crosses goes left and is crossed out.*

Rolling downhill goes on the right, because that's learning itself. The grader that marks every step of an argument had learned that from people's marks, so it goes on the left. And R1 could do without one, which is a point for Sutton.

*Clock hands; the spiral a network found for itself; the clocks come down over it and go left.*

What about the clock hands, which tell a model where each word stands? GPT-2 had learned its places by itself. Then people came along with a neat piece of geometry, and many of the models that followed took that instead. So here, something built in replaced something learned, and that's a point against him, so far.

*A tree goes right and is crossed out. Then two trees: in Go a few branches shine, in an argument they all look alike.*

And tree search? It belongs on the right, as one of his two heroes, but R1 did without that one, too. So the piles don't tell you who's going to win. Search is wonderful when you can tell which branch looks good, as you can in a game of Go, and much harder in the middle of an argument.

## 6 · The last card

*The last card, a thick pile of pages, sways between the two piles. **[pause]***

That leaves one card, and it's the biggest one, all that text the base model has read. Which pile would you put it on?

*It moves right, and stops. We fly into a page until one letter fills the frame. It's made of fingerprints. We fly back out over a wall of pages.*

It's learning, on an enormous scale, so it ought to go on the right. But look closely, and every word of it was put there by somebody.

*The race, and next to it the tower of 2.1. Which one? **[pause]***

So let me ask you about our two students again. Which one of them is a language model?

*The tower rises and settles on the white line.*

It's the one that studied the human games. It has learned to guess what a person would write next, and that's just what this student was so good at.

*Sutton's words settle around the white line, in the order in which he said them.*

In 2025, Sutton was asked whether language models are a case of his lesson, as many people believe. "They are clearly a way of using massive computation," he said, but "they're also a way of putting in lots of human knowledge". The more of it you put in, the better they get, and that feels good.

*Gold runs on as a dashed line, "his expectation".*

And that's what makes them, in some ways, "a classic case" for him, because he expects them to be overtaken by systems that learn from their own experience.

## 7 · The third player

*Pages stream into the tower. Then its roof turns gold and tries leap from it, some to a coin, some to a cross.*

But hold on, you might say, R1 did practise. It read what people wrote, and then it went on by trial and error.

*A board covered in fingerprints turns golden: AlphaGo Master. Sixty boards, 60 : 0. A hundred boards, 89 : 11.*

There was a player like that, too. AlphaGo Master started from human games, and then practised by itself, with much the same method. It played sixty games against the best professionals in the world, and won them all. Then it met a larger AlphaGo Zero, and lost eighty-nine to eleven.

*Left: a line that levels off, with a lock on it. Right: a pile of pages, and a flame that grows on it.*

Both sides can use that one. Sutton says you could always start from human knowledge, but "in practice, it has always turned out to be bad", and he suspects that people get locked in. Dwarkesh Patel, who had interviewed him, compares human text to fossil fuel. Even if there's nothing new left to burn one day, it's what gets you going.

*One big board fills with stones at random (illustration). **[pause]***

But why would you need that? Think of the very first game of Go, when both sides were placing stones at random.

*A coin drops all the same. Then a hard problem, with sixteen rows of random letters, all wrong, twice.*

Somebody still won, because the other side was just as clumsy. But a hard maths problem doesn't get any easier because you're a beginner. Type random letters under it, and you'll be wrong all sixteen times, and the next sixteen times, too.

*A small network of random numbers, three golden axioms, and problems growing out of them. The view backs away: it's a small lit island in a dark field of everything else.*

You could begin with easier problems. In 2024, a team took a small network with nothing but random numbers in it, gave it a few axioms, and let it set its own. It did learn to prove things, in a tiny world of logic and whole numbers. For everything else we ask of a language model, I haven't found anybody who's got there without what people wrote.

## 8 · What to be clever about

*The board lifts like a lid. Underneath is a workshop: two network designs, +600 and +600, and a loop from the search back to the learning.*

So was he right, and was all that human cleverness a waste of time? Look under the board of the student that learned from nothing. People had designed its network, and two of their changes were worth about six hundred rating points each. People had worked out how it could learn from its own search. There's a lot of cleverness in there, but apart from the rules, hardly any of it is about Go.

*The last lines of the essay light up.*

That's how I read the end of the essay, which asks for machines "that can discover like we can, not which contain what we have discovered".

*The race once more, all three days.*

So I think he's right about what wins if you can wait, and if there's a way to keep practising. And even he calls it an observation about seventy years, which "doesn't necessarily have to apply to the next 70 years".

*Back along the white line to the figure in the first hours. Coloured blocks stack up behind it. Next: After Pretraining, *What Labs Do Today*.*

But somebody who has to finish a model this year is standing down here, where human knowledge still helps. So what do they really do? You know all of the parts by now, and next time, we'll look at how the labs put them together.

## For the video description

- **Look back:** in 7.5, which two ideas did DeepSeek try and leave out? And in 2.8, what did GPT-2's own table of places look like?
- **Pause and check:** AlphaGo Zero's lead over the human student was about 800 rating points at the end. On this scale, 200 points mean winning three games out of four. What do 800 mean? (Odds of about a hundred to one: four steps of roughly three to one, multiplied.)
- **Try it:** write the best one-paragraph rebuttal of the essay you can. Then write Sutton's reply.
- **Reading skill:** judging an argument rather than an experiment. Who picked the examples? What would a counterexample look like, and did the author go looking for one?
- **Fine print on the two students:** both used the same network design and the same search while playing, 0.4 seconds a move. The human student learned from games on the KGS server, for three days. The curves are read off Figure 3a, good to about 50 points; they first meet at about hour 20, and gold stays ahead from about hour 27. The paper says the self-taught player won "within the first 24 hours of training". The clock counts hours of training, and doesn't say how many machines were playing the 4.9 million practice games, so this isn't a comparison at equal computation. The human student isn't AlphaGo Lee either, the version that beat Lee Sedol. The 54 and 49 percent are 54.3 and 49.0 in the paper's Extended Data Table 1.
- **What AlphaGo Zero did know:** the rules, the scoring, the shape of the board, and that a position stays the same when you turn it or mirror it. The authors list this themselves.
- **Fine print on the chips:** 4 against 48 of Google's TPUs, during the match. It says nothing about the training. By then Zero had trained for 72 hours.
- **Fine print on AlphaGo Master:** the same learning method and network design as Zero, but it started from human games and also got hand-made inputs. The Zero that beat it was a larger one, trained for 40 days, and the paper doesn't say how long Master had trained. So 89 to 11 isn't a clean test of the human start.
- **A case that went both ways:** the essay says that vision now only builds in "the notions of convolution and certain kinds of invariances". A year and a half later, the Vision Transformer left out most of that as well. With 9 million pictures it was worse, with 300 million better, and the authors write that the older networks "plateau sooner". In 2023, another team at Google DeepMind gave the older design just as much computation, and it kept up. They say that this "reinforces the bitter lesson", because computation and data mattered most.
- **Fine print on the clocks:** the clock hands are RoPE. Whether they won because they're better or because they handle longer texts isn't settled here, and the model still learns what to do with them.
- **Fine print on "from nothing":** the comparison of the random game with the random letters is our own argument. With a small enough puzzle, like ours with 3, 5 and 7, chance does find the answer.
- **Fine print on AlphaZero:** the hundred games were against Stockfish, with one minute a move: 28 won, 72 drawn, none lost. AlphaZero was given the rules of chess and nothing else about it. Its practice games were generated on 5,000 of Google's chips.
- **Fine print on the small network that began with nothing:** the paper is called Minimo. The network has about 8 million parameters and starts out random. Its problems come from propositional logic, arithmetic and group theory, and the way it writes them guarantees that they're well-formed. It got better at theorems from a textbook that it hadn't been shown. A first paper on pretraining a language model with no human text at all came out in September 2026; its authors call it "an initial proof-of-concept".
- **Whose arguments:** that human text is what gets the practice going is Dwarkesh Patel's reply to Sutton, and the comparison to fossil fuel is one he takes from Ilya Sutskever. The random game and the random letters are our own way of showing why.
- **Another film on this essay:** Welch Labs, *Can humans make AI any better?* (January 2026).
- **Read a page:** the essay itself. Look for the sentence that begins "These two need not run counter to each other".
- **Sources:** Sutton 2019, [*The Bitter Lesson*](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) · Silver et al. 2017, *Mastering the Game of Go without Human Knowledge*, [Nature 550, 354–359](https://doi.org/10.1038/nature24270) · Campbell, Hoane & Hsu 2002, *Deep Blue*, [Artificial Intelligence 134, 57–83](https://doi.org/10.1016/S0004-3702(01)00129-1) · Brooks 2019, [*A Better Lesson*](https://rodneybrooks.com/a-better-lesson/) · [Richard Sutton on the Dwarkesh Podcast](https://www.dwarkesh.com/p/richard-sutton), September 2025 · Patel 2025, [*Some thoughts on the Sutton interview*](https://www.dwarkesh.com/p/thoughts-on-sutton) · Dosovitskiy et al. 2020, *An Image is Worth 16x16 Words*, [arXiv:2010.11929](https://arxiv.org/abs/2010.11929) · Smith et al. 2023, *ConvNets Match Vision Transformers at Scale*, [arXiv:2310.16764](https://arxiv.org/abs/2310.16764) · Silver et al. 2017, *Mastering Chess and Shogi by Self-Play*, [arXiv:1712.01815](https://arxiv.org/abs/1712.01815) · Poesia et al. 2024, *Learning Formal Mathematics from Intrinsic Motivation*, [arXiv:2407.00695](https://arxiv.org/abs/2407.00695) · Cowsik et al. 2026, *Self-Play Pretraining with Zero Data*, [arXiv:2609.30063](https://arxiv.org/abs/2609.30063)

## Notes for the recording

- Words to listen to: "Go" (the game), "AlphaGo Zero", "Lee Sedol", "Rich Sutton", "Dwarkesh Patel", "R1", "GPT-2".
