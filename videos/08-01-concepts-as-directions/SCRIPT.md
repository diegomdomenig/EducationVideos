# 8.1 · Concepts as Directions

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- No model was trained or run by us. Every score comes from a paper named on screen. The game that runs through the video is our own, made of legal moves, and its board and legal squares are worked out from the rules by [`experiments/othello.py`](experiments/othello.py). The cloud is placed by hand in [`experiments/cloud.py`](experiments/cloud.py), and carries the tag "illustration", like every other invented picture. Sources in [`FACTS.md`](FACTS.md).

**The thread.** A small transformer has only read lists of moves, so is there a board inside? First somebody reads one out of it, then somebody checks that the probe didn't make it up, and then they turn over one disc in there and the model plays by the changed board. One oddity is left: why does it take a complicated probe to read it? Because everyone had asked for black and white, and the model, which plays both sides, keeps mine and yours. Asked that way, a straight cut is enough, and a concept turns out to be an arrow.

**Objects that run through the video**

- **The list and the board.** Eight move tiles, `D3 C5 F6 F5 C6 G7 B5 C2`, and an 8 × 8 board of light. Black discs are nearly black with a bright rim, white discs are filled. Legal squares are small rings. The disc on **E4** is the one that gets turned, the disc on **D4** is the one that never changes.
- **The river** of 2.1, seen from close up, over the last tile. Blue is only this.
- **The cloud.** Thousands of rivers as points, one shaded image, always turning a little. It appears three times: coloured by black and white, sprinkled with random colours, and split by whose turn it is before it's recoloured. **This is the shot to remember.**
- **The cut**, a sheet of pale glass. The bendy probe is the same sheet with a fold, 1.2's bend.
- White bars are scores. Gold is what the voice is talking about, and in the recoloured cloud it's "mine". Red is only for wrong answers.

---

## 1 · Eight moves

*Within half a second: eight tiles drop onto a strip, one per beat,* D3 C5 F6 F5 C6 G7 B5 C2, *across the whole frame. A ninth tile, empty, blinks.*

Here are the first eight moves of a board game, written down as a list of squares. The game is Othello, and black is next. So where may the next disc go?

*The tiles rise, and one after another they fall onto a large board. Discs land, lines of discs turn over. At the end five rings light up: D2, F3, F4, G5, H8.*

Even if you know the rules, you'd struggle to answer that from the list. You'd probably take out a board, and put the discs down one by one.

*The board goes dark and slides away. Only the strip is left, and a small tower with a river grows out of it. Behind it, lists stream past like rain. Citation: Li et al. 2022.*

In 2022, Kenneth Li and his colleagues, most of them at Harvard, gave a small transformer nothing but lists like this one, twenty million of them, with every move picked at random from the legal ones. It was never shown a board, or told that there was one. And when they asked it for the next move, it broke the rules about once in ten thousand times.

*The tower, large. In its river an empty square glimmers, with a question mark. Title.*

So does it keep a board in there, or does it get by without one? To find out, we'll need a way to ask a model what it knows without letting it answer in words.

## 2 · Where would a board be?

*The board again, large. Black places a disc, three white ones are caught in a line, and they turn over one by one. Then a disc that catches nothing: a red cross, and it's gone.*

In Othello, you put down a disc so that some of the other player's are caught in a line between your new one and one you already had. Everything you've caught turns over to your colour, and if you'd catch nothing, you can't go there.

*Our game runs fast. E4 has a thin gold rim and stays black. With the eighth move a disc lands on C2, and a flash runs down the diagonal: D3 and E4 turn white.*

That's what makes the list so hard to read. The disc on E4 has been black from the start. Then white plays all the way up on C2, and E4 turns white, although no list ever mentions that square.

*The camera goes down to the strip. A blue river rises from the last tile and fills the frame. Small numbers drift in it. Label: "residual stream, 512 numbers".*

If this model keeps a board, it has to be in the river, the residual stream, because that's all that gets carried from one block to the next. Over every move there's a list of five hundred and twelve numbers, and they don't look like a board at all.

*The numbers draw together into a single bright point in a dark space. Faintly beside it, the stars "cat" and "ferret" of 1.3.*

But we can treat a list like that as a place, so let's try it with E4.

## 3 · One straight cut

*Lists rain down, each ends as a point. Within seconds there are thousands, a cloud that fills the frame and slowly turns. Tag, from the first dot: "illustration: 512 dimensions flattened to 3".*

Take thousands of games, stop each of them somewhere, and mark where the river is at that moment. Then replay the game on a real board, and give the point the colour of the disc on E4.

*Dots become dark with a rim, or white. A sheet of pale glass sweeps through the cloud, tilts, and tries another angle.*

If the model keeps track of that square, you'd hope that black lies towards one side and white towards the other, so that a flat cut can tell them apart. A small program that looks for the best cut is called a probe, and the team trained one for every square. How often do you think it was right?

**[pause, two seconds]**

*The cloud leaves. A white bar grows to 80%. Then a second one beside it, with a tower full of static underneath: 73%. Citation: Li et al., Table 1.*

About eighty percent of the time, which sounds quite good, until you ask our old question, compared with what. On a network that had never been trained at all, it got seventy-three. So a straight cut tells us very little.

## 4 · Who knows it, the model or the probe?

*The glass sheet folds, once, twice, and wraps itself around the clumps. The bar shoots up to 98%.*

Then they allowed the probe to bend, by making it a little network of its own. And now it got more than ninety-eight percent of the squares right.

*From the river, square after square, a complete board of light builds up, and next to it the real one. They match, all but one disc, which is red.*

That looks very much like a board. But a probe like that can learn a good deal itself, so perhaps it's the probe that has worked out the game, and not the model.

*A strip of words, and every word gets a random number: "cat 37, ran 10, quickly 15". Then the cloud again: random colours rain onto its dots like confetti, and the bendy sheet crumples round every single one of them. "93% right". Citation: Hewitt & Liang 2019. Tag: "illustration".*

In 2019, John Hewitt and Percy Liang at Stanford showed how that can happen. They gave every word a random label, which no language model could know about, and a bendy probe still got ninety-three percent of them right. It had learned the labels by itself.

*Two large bars: "never trained" stops at 75%, "trained" at 98%. What lies between them turns gold.*

Let's go back to the untrained network. If the bendy probe were doing all the work, it should manage there, too. But it only gets to about seventy-five, so the rest has to come from what the model has learned.

## 5 · One disc, by hand

*The strip with our eight tiles, the tower above it, the five rings at the top. In the river, the disc of light on E4, white.*

So we can read a board in there. But does the model ever look at it? The only way to know is to reach in and change something. Here's our game again, with its five legal moves. From the middle of the model upwards, the team nudged the numbers in the river until the probe read black on E4 instead of white, and then let the model finish. The list of moves stayed exactly as it was.

*A hand of light turns the disc in the river. The rings at the top flicker, then everything holds. "D3 C5 F6 F5 C6 G7 B5 C2", unchanged, lights up below.*

If nothing in the model looks at that board, it will go on suggesting the same five moves. But if something does, what should change?

**[pause, three seconds]**

*F3 and F4 go out. E6, G6 and B1 light up, and gold lines show why: E6–E5–E4, G6–F5–E4, and the long diagonal B1–C2–D3–E4. Tag: "our game, moves by the rules". Then bars, citation Li et al., Figure 3: "errors per board, wrong moves plus missing ones: 2.7 untouched, 0.12 after the change". Beneath: "both marked against the changed board".*

By the rules, F3 and F4 should disappear, and three new moves should open up, one of them all the way up on B1. And that's how the model behaved. Over a thousand test positions, it went by the changed board, and slipped about once in sixteen positions.

*The changed board alone, large. Around it a sea of tiny boards, 269,352 of them, all legal, rushing by. None of them stops. Counter: "0 matches". Then "errors per board, on boards no legal game can reach: 2.6 → 0.06".*

What I like about our changed board is that it's impossible. I had a program go through every way to play eight legal moves, and this position never comes up. The team tested a thousand impossible boards, too, and the model did just as well on those, which would be very hard to do from memory.

## 6 · Whose disc is it?

*The cloud of section 3, the folded sheet still in it. It comes loose and drifts beside the flat one.*

So there is a board, and the model uses it. But why should you need a bend to read something as plain as black or white?

*Lamps of 2.6 in a row, under a strip of moves. One lights up on every second move, like a slow pulse. Citation: Nanda, March 2023.*

Neel Nanda spent a weekend with this model the next spring, and he noticed neurons that lit up on every other move. That made him take the moves apart, by whose turn it was.

*The shot to remember begins. The cloud fills the frame and turns until four clumps are visible, at the corners of a square. Tag, from here to the end of section 7: "illustration: how we picture it". The half with white to move goes dark. The glass slides between the two clumps that are left, black on one side and white on the other. Then the halves swap: same glass, colours reversed.*

Here's how I picture what he found. If you look only at the moments when it's black's turn, a flat cut works almost perfectly. Now take only the ones when it's white's. The same cut still does fairly well, but with the colours swapped. So what is it really sorting?

**[pause, three seconds]**

*Our board, the disc on D4 with a gold rim, black. The eight tiles run by underneath, and above every one the model's turn: "white to move", "black to move". D4 stays exactly the same.*

Look at the disc on D4 in our game. It's black after the first move, and it's still black after the eighth. But this model has to play for both sides, one move for black, and the next one for white. If you were doing that, what would you want to know about D4?

**[pause, three seconds]**

*The disc's label flips with every tile: "yours, mine, yours, mine".*

You'd want to know whether it's your own. When it's black's turn, the model could call that disc "mine". One move later it's playing white, and the same disc is "yours", the other player's, although nobody has touched it.

*The whole cloud again, all four clumps lit, black in two opposite corners and white in the other two. The glass tilts and tilts, and one clump is always on the wrong side.*

Now the whole cloud again. By black and white, it's the square from our second video, and there's always a clump on the wrong side. But what if we colour it by mine and yours?

**[pause, two seconds, music]**

*The colours drain out of the cloud. Then a wave runs through it: gold for "mine", grey for "yours". The cloud falls into two clean halves, and the glass glides into the gap between them. Hold, turning.*

And it falls into two halves, with a clean gap for the flat cut.

*The cloud leaves. Bars: "straight cut: black or white 75, mine or yours 99.6. Bendy probe, black or white 98.7". Citation: Nanda, Lee & Wattenberg 2023, Table 1.*

On the real model, that straight cut reads ninety-nine point six percent of the squares correctly, a little more than the bendy probe. The first team had asked for the colour, and the model keeps something else.

## 7 · An arrow you can add

*The gap between the halves. An arrow grows straight across it, from "yours" to "mine", in gold, and the cloud fades behind it. The river of our game as a second arrow, and its shadow falls on the first.*

A flat cut also gives you a direction, the arrow that points straight across it. To find out about E4, you take the river and measure the shadow it casts along that arrow.

*The gold arrow is laid on the end of the river's arrow. The disc on E4 turns, the five rings change into the six. Bars, "errors per board": 2.7 untouched, 0.12 nudged, 0.10 arrow added. Tag, through this section: "illustration".*

To turn the disc over, you add the arrow, and it works as well as the careful nudging did.

*The river as one long sum, 2.5's ledger, arrows laid end to end. Then many arrows in many directions, with labels like "past tense", "French", "is a question". Tag: "illustration".*

Many researchers suspect that this goes far beyond board games, and that language models keep much of what they know as directions in the river. It's called the linear representation hypothesis, and it would suit a river in which everything gets added up.

*A long arrow across the frame, with the seven days on it. A light runs from "Monday" to "Sunday", finds nothing behind it, and wanders about over the days with a question mark. A red arrow underneath: Monday and Sunday are furthest apart.*

But some ideas don't fit on an arrow. If you put the days of the week along one, Monday and Sunday end up furthest apart, and they're next-door neighbours.

## 8 · Seven days

*GPT-2's tower. Points stream up the river and turn. The seven days drift in, then the tower goes, and the days try one arrangement after another. None of them settles.*

In 2024, Joshua Engels and his colleagues at MIT went looking for shapes like that in the smallest GPT-2, the one we've used all along. How would you arrange seven days, if you had more than one direction to spend?

**[pause, two seconds]**

*The fog turns, and out of it seven bright swarms swing into a ring: Monday, Tuesday, Wednesday, and so on round to Sunday. Tag: "redrawn after Engels et al. 2024, Figure 1; a flat view chosen to show the ring".*

It has them in a ring, in the right order, which takes two arrows instead of one. But does it use it? Ask it what comes two days after Monday, and all the other questions of that sort, and it gets eight out of forty-nine. You'd get seven by always saying Monday.

*Forty-nine lamps, eight lit, under the ring. Then two larger towers, Mistral and Llama, with 31 and 29 lamps lit.*

So you can find something beautiful in there that's no help here. Two larger models do much better, and they have a ring as well.

*A hand of light takes the point on "Monday" and moves it along the ring to "Thursday". At the top, the bar for "Wednesday" sinks and the one for "Saturday" rises. Tag: "illustration of their experiment".*

And when the researchers moved the point for Monday round to another day, the answer tended to move along with it. So those two do use theirs, and once again it took a change on the inside to find out.

## 9 · Room for a board

*Back to the strip with eight tiles, and the river above it. The board of light rises out of it.*

A model that has read nothing but lists does have a board, then, in the sense that you can read it, and if you turn over a disc, the model plays differently. How it keeps that board up to date seems to be messier. A group that took it apart in 2024 came away with the guess that it's a big bag of small rules, each for its own patch of the board.

*The bag: hundreds of small lit fragments of board, each three or four squares, overlapping until they cover all 64. Then the board shrinks to a postage stamp beside GPT-2's tower.*

And it's a small world, with one game in it. For language, concepts as directions is a good working idea, but still an idea.

*Tag: "illustration". Sixty-four arrows stand in a wide river, with room to spare, "512". Then the river of GPT-2, "768", and words begin to rain into it: weekdays, ferrets, Paris, satin, rhyme, irony. It gets crowded. The arrows jostle.*

A board also has it easy when it comes to space. Sixty-four squares, with an arrow or two for each, fit comfortably into five hundred and twelve numbers. The river in our GPT-2 has seven hundred and sixty-eight, and it needs room for weekdays, and ferrets, and Paris, and everything else people write about. So where does it put them all?

*The rain goes on, the river doesn't overflow. End card: "Next: More Ideas Than Dimensions".*

---

## For the video description

- **Look back:** in 1.2, why couldn't a flat sheet get all four sentences right? And in 1.6, what was the third question to ask of any paper?
- **Pause and check:** a disc is black, and it's white's turn. Mine or yours? And after one more move that doesn't touch it? (Yours, then mine.)
- **Try it:** train a probe for the mood of a sentence on GPT-2's layers. Then shuffle the labels and train it again. What's left is what the probe can do by itself.
- **Fine print on the game:** the eight moves are ours, in the usual notation, with letters for columns and numbers for rows. We didn't run the model on them. The moves before and after the change follow from the rules, and the figures for how well the model follows them are averages from the papers. No legal game of eight moves reaches the changed board; there are 269,352 different positions after eight moves.
- **Not by heart:** the team trained another copy without any of the games that begin on one of the four possible first squares. On games that do begin there, it broke the rules in 0.02 percent of cases instead of 0.01.
- **Fine print on the scores:** each is the best layer, for the model trained on random legal games. The probes sort every square into three groups, so much of what an untrained network allows is telling empty squares from full ones, because the moves played are still in there. "Wrong moves per board" compares the model's top choices with the legal moves, as many as there are, and counts both the missing and the extra ones, so one slip usually counts twice: 0.12 is about one wrong move in sixteen positions. Both bars are marked against the changed board, also the one for the untouched model. The first paper gives 80 percent for the straight cut on black and white, the second 75, with its own probes on the same model.
- **Fine print on the arrow:** in the second paper it's added at every layer, with a strength chosen by hand. In his first post Nanda calls the changing of discs the weakest part of his work; the paper then tested it on a thousand positions.
- **Fine print on the cloud:** it's an invention for one square, with two directions placed by hand, "mine or yours" and "whose turn". What was measured is this: a flat cut trained only on the moves of one side gets near-perfect accuracy, and it carries over "reasonably well" to the other side if you flip its answer (Nanda's post, without exact figures). His guess is that the bendy probe had found two easy facts, whose turn it is and whether a disc is the player's own, and put them together.
- **A second model:** the team also trained one on real tournament games, 140,000 or so. It breaks the rules in about five percent of cases, and its board is harder to read. In 2024, Keyon Vafa and colleagues tested both for how consistent their picture of the game is. The one with random games passed, the one with tournament games failed. In 2025, Vafa and others trained Othello models further on new tasks, and found that they tend to lump together boards that allow the same next moves. So "it has a board" means what we say in the video, and not more.
- **Fine print on the small rules:** the 2024 post calls itself an interim report, comes from a training programme led by Nanda, and doesn't rule out that there's one neat method as well.
- **Fine print on random labels:** 45 labels, one for each word, the same wherever the word appears. A straight probe got 71 percent on them and 97 on the real task, so it leaves less room for doubt. The model is ELMo, from 2018.
- **Fine print on the ring:** it shows in two of the directions along which the days differ most, and there's a third for how strongly the day is meant, so the whole is closer to a cone. GPT-2's right answers are out of 49 questions, seven days times one to seven days later. Mistral 7B got 31 and Llama 3 8B 29. The changes were made in those two models, and measured by how far the scores for the old and the new answer moved. That GPT-2 fails these sums doesn't show that it never uses its ring. An idea that takes up two directions still lies in a flat piece of the river, so many would call the ring "linear" too.
- **Read a page:** page 3 of Nanda, Lee and Wattenberg, where Table 1 has both ways of asking, one above the other.
- **Papers:** Li et al. 2022, *Emergent World Representations*, [arXiv:2210.13382](https://arxiv.org/abs/2210.13382) · Nanda 2023, [*Actually, Othello-GPT Has A Linear Emergent World Representation*](https://www.neelnanda.io/mechanistic-interpretability/othello) · Nanda, Lee & Wattenberg 2023, *Emergent Linear Representations in World Models of Self-Supervised Sequence Models*, [arXiv:2309.00941](https://arxiv.org/abs/2309.00941) · Hewitt & Liang 2019, *Designing and Interpreting Probes with Control Tasks*, [arXiv:1909.03368](https://arxiv.org/abs/1909.03368) · Engels et al. 2024, *Not All Language Model Features Are One-Dimensionally Linear*, [arXiv:2405.14860](https://arxiv.org/abs/2405.14860) · Lin et al. 2024, [*OthelloGPT learned a bag of heuristics*](https://www.lesswrong.com/posts/gcpNuEZnxAPayaKBY/othellogpt-learned-a-bag-of-heuristics-1) · Vafa et al. 2024, *Evaluating the World Model Implicit in a Generative Model*, [arXiv:2406.03689](https://arxiv.org/abs/2406.03689) · Vafa et al. 2025, *What Has a Foundation Model Found?*, [arXiv:2507.06952](https://arxiv.org/abs/2507.06952)

## Notes for the recording

- Words to listen to: "Othello", the squares ("D3", "C2", "E4", "B1"), "Hewitt", "Percy Liang", "Neel Nanda", "Engels", "probe", "GPT-2".
