# 1.4 · Rolling the Dice: How Text Gets Generated

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- Everything GPT-2 says or measures here is real: the released small model, run by the scripts in [`experiments/`](experiments), with the results in [`data/`](data). Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The strip and its bars.** The word tiles of 1.3, with an empty tile at the end and white probability bars.
- **The line.** The same bars laid end to end, from 0 to 1. A small gold ball drops on it. The ball is the dice, and it appears only when something is random.
- **The ring.** Thirteen tiles (twelve words and a full stop) closed into a circle, with a white light running round and a groove wearing in.
- **The sky.** Every point is one complete run of a hundred coin flips, and its brightness is that run's chance. This is the shot to remember.
- **The bricks.** Surprise in gold, one brick per bit, as in 1.1. Only in section 4, where there is no ball.
- **Red** marks only the last five percent of the line.

---

## 1 · The tallest bar

*Within half a second: the strip from the end of 1.3,* The ferret chased the ▢, *and GPT-2's real bars:* dog 4.1%, man 3.0%, animal 2.6%, other 1.7%, *then a long low tail. Corner tag: "GPT-2 small, 2019".*

Our machine gives a probability to every word that might come next, but it doesn't pick one. Let's pick for it, in the most sensible way I can think of, and always take the tallest bar.

*"dog" lights up, lifts off its bar and drops into the tile. A new empty tile opens, new bars rise, the tallest drops in. It speeds up until the text is typing itself.*

Last time the bars were a sketch, but these are real. They come from the smallest version of GPT-2, and its favourite is "dog". We add "dog" to the text, hand the longer text back, take the tallest bar again, and carry on like that.

*The text in large type.*

"The ferret chased the dog, but the dog was able to escape. The dog was taken to the hospital and is in stable condition."

It's an odd little story, but it hangs together, so let's keep going and find out what happens to the dog.

**[pause]**

*The next line types itself. It is the same line. Then again, and again, faster, filling the screen, until the words are a texture.*

"The dog was taken to the hospital and is in stable condition. The dog was taken to the hospital and is in stable condition."

And that's where the story ends. I let it run for six hundred tokens, and it never said anything else.

*The wall of text stands still. A light runs along it, always on the tallest bar.*

At every step we took the word the model believed in most. And yet no person would ever write this. How can the best choice, made every time, add up to such terrible text? And if the top of the list isn't the answer, who decides what the machine says?

*Title.*

## 2 · The groove

*The hospital sentence as a row of tiles, which bends into a ring. A white light waits at the start.*

Let's look at the loop first, because it shows how the model reads its own writing. When it first got to the hospital sentence, the chance of it writing exactly that line was about one in thirteen million.

*The light runs once round the ring and leaves a faint groove. Beside it, a small table: lap 1, 1 in 13,000,000. Second lap, a deeper groove: 1 in 260,000.*

But once the line is on the page, it's part of the text the model is predicting from. The chance of that same line coming next has already gone up about fifty times. One lap later it's better than one in a hundred, and then it takes off, to twenty-nine percent, and to sixty-five.

*Lap 3: 1 in 62. Lap 4: 29%. Lap 5: 65%. The groove is now a broad bright channel.*

Each lap wears the groove a little deeper, and as long as we only take the top word, there's no way out.

*A hundred small squiggles, one per passage. 74 curl into rings. Citation: Holtzman et al. 2020, Table 1.*

In 2019, a group led by Ari Holtzman at the University of Washington measured how often this happens. They had a larger GPT-2 continue thousands of passages, and when it always took the top word, nearly three out of four ended up in a loop.

*A branching tree of paths. The greedy path takes the likeliest first branch and ends at 5%; another starts lower and ends at 20%. Then three paths grow side by side. Tag: "illustration: invented chances".*

You might object that we were being short-sighted, because grabbing the best word now can leave you with a poor sentence later. Perhaps we should look ahead, and search for the whole passage with the highest probability. There's a method for that, called beam search, which keeps several unfinished passages alive at once.

*Three hundreds side by side. In the second, 29 curl into rings and the other squiggles are short. A third hundred, "written by people": none does. Small caption: "0.28%".*

In the same test, only twenty-nine percent of those passages got stuck. But the authors say that's largely because they came out shorter, and the text was just as predictable as before. For text written by people, the number is well under one percent. So perhaps the trouble isn't how we search. Perhaps the most probable text was never what we wanted.

## 3 · A hundred flips

*One large silver coin, spinning. "heads 60%, tails 40%".*

To see why, let's leave language for a minute and take a slightly unfair coin, one that lands on heads sixty percent of the time. I'm going to flip it a hundred times and write down the whole run, heads, heads, tails, heads, and so on. Before I do, which run do you think is the most likely one?

*A block of a hundred small circles fills with the coin's flips, lit for heads and dark for tails.*

**[pause, three seconds]**

*All hundred light up. Beside them, one run with sixty heads, and "11,000,000 times likelier".*

On every flip, heads is the better bet, so the single most likely run is a hundred heads in a row, and it isn't even close. Compared with any particular run of sixty heads and forty tails, it's eleven million times more likely.

*The block shrinks to a single point of light, and the camera pulls back into a night sky. The point is a brilliant white star, alone at the top. Height is the number of heads, marked on the left edge. "illustration: one point stands for a vast number of runs".*

Now picture a night sky in which every star is one complete run of a hundred flips, and the brighter the star, the more likely the run. Up here, all by itself, is a hundred heads, the brightest star there is.

*The camera travels down from the lonely star, past the ruler. For two seconds there is only black. Then the first stars, then a Milky Way of faint points, most crowded below 60 but fading as it goes down, so that its glow is brightest at 60.*

**[pause, two seconds of black]**

Further down are the runs with sixty heads, each of them far too faint to see on its own. But there are about ten thousand trillion trillion of them, and together they light up the sky.

*The coin flips, very fast. Each finished run becomes a gold meteor that lands in the river. Hundreds of them, drawn from the real coin. The bright star hangs above, untouched.*

Let's flip the coin and watch where the runs land. Ninety-seven times out of a hundred, it's somewhere between fifty and seventy heads.

**[pause, two seconds: only the meteors]**

Meanwhile the brightest star gets nothing. If you tried a billion runs every second, you'd wait about half a million years, on average, to land on it once.

*Two blocks of a hundred circles. Left, "most likely": all lit. Right, "typical": tails scattered through it.*

The most likely run isn't a typical run, because a typical run has its tails in it. If somebody showed you a hundred heads from this coin, you wouldn't think they'd been lucky. You'd think they had stopped flipping and started choosing.

*The hospital sentence, with an H over every word.*

And that's what we did to the ferret. At every step, we took heads.

## 4 · What a person sounds like

*A line of real text: The Moonstone, Wilkie Collins, 1868. A stack of gold bricks grows on every word as it is read.*

In the first video we measured surprise in bricks, one for each bit. Here is a sentence from the detective novel we used there, with GPT-2's surprise stacked on every word.

"I drove from the railway to his private residence at Hampstead, and disturbed the old lawyer dozing alone in his dining-room, with his favourite pug-dog on his lap, and his bottle of wine at his elbow."

*The gold skyline of the sentence. Low roofs over "the", "and", "in". Then "disturbed", 15, and "dozing", 19, and "pug-dog", 25, each labelled with its number.*

Words like "the" and "and" cost only two or three bricks. Then "disturbed" costs fifteen, and "dozing" nineteen, and those towers are the places where the sentence is telling you something.

*Below it, the skyline of our ferret story, on the same scale. Low houses, then lower, then a flat gold line.*

Our ferret story starts out low, and by the fifth lap the entire hospital sentence costs less than a single brick. The words keep coming, but nothing is being said any more.

*Holtzman et al., page 7. One line lights up: "people optimize against stating the obvious".*

Holtzman's team suspected that this comes from how people talk, since we tend to leave out what everybody could have guessed. Real text never stays predictable for long, and it needs its surprises the way the coin needs its tails.

*The ferret story stays below for contrast. Under every word of the person's sentence sits a coin, by a rule shown on screen: more than 6 bricks is tails. Then back to the bars over the ferret. Only the tallest is lit. Then all of them.*

Where do we get them? Well, the model gave a probability to every word, and so far we've only ever used the tallest one.

## 5 · Rolling the dice

*The bars tip over and lie end to end along one line from 0 to 1. Only the slice for "dog" is labelled. The camera moves in for the next few.*

Let's use all of them. Lay the bars end to end, and since the probabilities add up to one, they fill a line from zero to one. Now drop a ball on that line at random, and whichever slice it lands in is the next word.

*The gold ball drops, bounces and settles in a slice. Then five thousand drops, sped up, and the counts grow into the shape of the bars. Caption: "5,000 drops".*

"Dog" owns about four percent of the line, so it gets chosen about four percent of the time, and every other word gets exactly the chance the model gave it. This is called sampling, and it's how our letter machine picked its beads in the first video. Let's hand the ferret back to GPT-2, and roll for every word.

*The text types itself. The ball lands where it really fell for each word. Tag: "GPT-2 small, picked from six draws".*

"The ferret chased the stationary and aggressive beetles for an open box and to quickly escape the fast moving ones. Eventually afterwards, they peeled the boxes open and started splitting them into matching eggs underneath..."

**[pause]**

Well, it isn't stuck any more, but it has lost the plot in a new way. This is a small model, and it was never going to write a masterpiece, but part of the trouble sits at the far end of the line.

*The camera flies along the line to the right. Slices get thinner, down to a red haze of hairlines, with real tokens from it: "backyard", "username", "1993", "ixtape". A bracket: "44,402 tokens share 5%".*

GPT-2 chooses among fifty thousand tokens, and each of them gets at least a sliver. For the next word in our ferret sentence, the least likely forty-four thousand share the last five percent. Most of them would be a terrible choice, and each one on its own has practically no chance of being picked.

*Twenty balls land on the line. One of them falls in the haze.*

But together they own a twentieth of the line. If we roll like this for every word, about one in twenty will come from down there, and your chance of getting through a hundred words without one is less than one percent.

*The real text again, with the line above it. Two words turn red, the two that really fell in the last five percent: "afterwards" and "underneath".*

In our story it happened twice, with "afterwards", straight after "eventually", and with "underneath". And once a strange word has joined the text, the model has to carry on from there. We'd like to keep the dice and lose the tail, and there are two ways to do it.

## 6 · The dial

*The three words from 1.3 with their scores: mouse 2, ball 1, parliament −2, and the bars 72%, 27%, 1%.*

The first way goes back to the softmax from last time, where we raised e to the power of each word's score and then divided by the total. Scores of two, one and minus two became seventy-two percent for "mouse", twenty-seven for "ball", and one for "parliament".

*A round dial slides in between the scores and the bars, marked T. It points at 1. The formula grows beside it: e to the (score / T).*

Now let's slip in one small step first, and divide every score by some number T. If T is one, nothing changes, but what would you expect if T is a half?

**[pause, two seconds]**

*The dial turns to ½. The scores stretch apart: 4, 2, −4. Bars: 88%, 12%, 0%.*

Dividing by a half doubles every score, which doubles the gaps between them too, and "mouse" climbs to eighty-eight percent while "parliament" all but disappears.

*The dial turns to 2. The scores draw together: 1, ½, −1. Bars: 57%, 35%, 8%.*

With T at two, the gaps shrink to half their size. The bars move towards each other, and even "parliament" gets eight percent. This number T is called the temperature.

*Nine of GPT-2's real bars, and the whole line below them, changing as the dial turns. A 10% mark behind the bars slides down when the scale zooms out.*

On GPT-2's own bars, if you turn it down towards zero, the tallest one takes the whole line, which puts us right back in the hospital with the dog. Turn it up, and the bars sink towards the tail, until even the favourite hardly stands out.

*The dial at 0.7, and the text types itself:* The ferret chased the bull on its way to the nest, but hit its prey with the back of its hand. He then stole the three pairs of feet from the ferret and ran away. *Tag: "GPT-2 small, picked from six draws".*

At nought point seven, the ferret meets a bull, and somebody "then stole the three pairs of feet from the ferret and ran away".

*1.5. The words tumble in at odd angles.*

At one and a half, we get this: "The ferret chased the account frequent against its milk crate moist."

*The dial with a label hung on it: "creativity". It swings, and falls off.*

People often call this the creativity dial, and I can see why, because the feet are more fun than the hospital. But watch the bars as it turns, and you'll see that they grow and shrink without ever swapping places. The dial doesn't give the model any new ideas. It only decides how far down its own list we're willing to go, and it can't tell a daring word from a wrong one.

## 7 · Cutting the tail

*The line with its red haze at the right end. The dial turns down and the haze shrinks, but the good slices shrink as well. "dog" swells.*

The dial also has a price. If you turn it down far enough to silence the tail, you squeeze the good words as well, and the loops start coming back. The second way is to leave the good words alone, and cut.

*A blade of light drops onto the line after the 40th slice. Everything to its right falls away. The forty slices stretch to fill the line. "top-k, k = 40". Citation: Fan et al. 2018.*

Keep only the forty most likely words, say, throw the rest away, and stretch what's left until it fills the line again. That's called top-k.

*Two lines, one above the other. A comb of forty teeth drops on each. On the first it covers less than a third. On the second, one tooth holds 90%, and thirty-nine hang over crumbs.*

The question is how many to keep. In our opening sentence almost anything could come next, and the top forty words cover less than a third of the line. But if the text has just said that the ferret chased the mouse, and starts the same sentence again, the model puts ninety percent on "mouse" alone. Forty words are far too few for the first one, and thirty-nine too many for the second.

How would you choose where to cut?

**[pause, three seconds]**

*A gold band fills both lines from the left. Both stop at 0.9.*

Holtzman's team suggested that you fix the share of the line instead of the number of words. Start with the most likely word, go down the list adding up the probabilities, and cut as soon as you reach, for example, ninety percent.

*Counters: 3,190 above, 1 below. "top-p" and "nucleus sampling" appear while both lines stay on screen.*

For the open sentence that keeps more than three thousand words, and for the other one it keeps a single word. The cut opens up when the model is unsure and closes when it isn't, and it's called top-p, or nucleus sampling.

*The text types itself, with the ball on the shortened line. Tag: "GPT-2 small, picked from six draws".*

"The ferret chased the hog before sprinting off on his own back without the attention of his captain. The captain missed his chance, ending up breaking after the giant gave chase. The entire fight ended in tears."

*Hold on the text while the line dims.*

Nobody will mistake that for Wilkie Collins. But it isn't going round in circles, and there are no matching eggs.

## 8 · When zero isn't zero

*The dial alone on the dark stage. It turns down and clicks at 0. The ball rolls off the line and out of the picture.*

All of the chance in this story is something we added, which means we should be able to take it out again. Set the temperature to zero, meaning always take the top word, and the same question should give the same answer every time.

*The question arrives first: "Tell me about Richard Feynman". Then a thousand thin threads start together at the left, bundled into one bright cord: "temperature 0", "1,000 runs". Citation: Thinking Machines, 2025.*

In 2025, a team at a company called Thinking Machines tried it, and gave a large open model the same question a thousand times at temperature zero. How many different answers would you expect?

**[pause, three seconds]**

*The cord splits, and splits again, into 80 strands.*

They got eighty different ones.

*Zoom in on the first split. The cord carries* "Feynman was born on May 11, 1918, in". *Then two strands:* "Queens, New York", *992, and* "New York City", *8.*

For the first hundred and two tokens, all thousand agree. Then most of them say he was born in Queens, New York, eight say New York City, and from there they drift apart.

*A plus sign on the case of a small calculator, which then shows room for only three digits.*

There are no dice here, so where does the difference come from? It comes from adding. A computer keeps only so many digits, so let's imagine one that keeps three. If you take a hundred and add nought point four, it has to round back to a hundred, and if you add another nought point four, it's still a hundred.

*The same three numbers in the other order: 0.4 + 0.4 = 0.8, then + 100 = 100.8, which rounds to 101.*

But if you add the two small numbers first, you get nought point eight, and with the hundred that rounds to a hundred and one.

*Question tiles from many people join yours on one tray, and the sum below changes its order: the total flips from 100 to 101. Two nearly equal bars, "Queens" and "New York City", swap places, and a path forks. "illustration"*

When you send a question to a busy service, it's processed in a batch with other people's, and the size of that batch changes the order of the sums. Usually you'd never notice. But if two words are almost tied, it can tip the other one into first place, and one different word is enough to send the rest down another path. Your answer can depend on how busy the machine was.

*The 80 strands gather back into one cord. Caption: "slower, in a separate test on a smaller model".*

When they rewrote the sums so that the batch no longer mattered, all thousand answers came out the same, although it ran more slowly. So zero does switch off the dice, but on its own it doesn't promise you the same answer twice.

## 9 · Who decides?

*On the left the strip, the model and one set of bars. A dashed line. On the right the dial, the blade and the ball, "our settings". Below them, three endings from the same bars: the hospital, the beetles, the captain.*

So who decides what the machine says? The model's own work ends with the bars. Everything after that, the dial, the cut and the roll, is a few lines of ordinary code with settings that a person chose. The model sets the odds, and we choose how to play them.

*The night sky once more. The lonely star at the top, labelled "the most likely text". Below it, the river, with gold meteors falling in. Tag: "illustration".*

The best choice, made every time, gave us something like that run of a hundred heads: likely at every step, and nothing like the real thing. People write down here, in the river, where every sentence has a few tails in it.

*A wheel with three steps: predict, choose, add. "2019" in its middle. Beside it an identical wheel, "today", with code appearing token by token.*

Today's chatbots still go round this same wheel. But our GPT-2 is from 2019, and it lost track of the ferret after a single sentence, while the models people use now can write a working computer program, one token at a time. What changed in between?

*The wheel sinks into the dark. End card: "Next: Where Are We Now?"*

---

## For the video description

- **Look back:** what is the average surprise of a perfect guesser called? And why does a hundred heads have less of it than a typical run?
- **Predict it:** scores of 2, 1 and −2 at a temperature of 0.5. Which word gains, and which one all but disappears?
- **Try it:** let GPT-2 continue one sentence at five temperatures, and mark where it tips from dull to incoherent. Our code is in the repository.
- **Fine print:** we say "word" where GPT-2 uses tokens, which can be pieces of words. The samples were picked from six draws per setting, and we picked the ones we liked. Loops depend on the model and the prompt.
- **Read a page:** page 7 of Holtzman et al., with the table of all the ways of choosing, and the section "Natural language does not maximize probability".
- **Papers:** Holtzman et al. 2020, *The Curious Case of Neural Text Degeneration*, [arXiv:1904.09751](https://arxiv.org/abs/1904.09751) · Fan et al. 2018, *Hierarchical Neural Story Generation*, [arXiv:1805.04833](https://arxiv.org/abs/1805.04833) · Meister et al. 2022, *Locally Typical Sampling*, [arXiv:2202.00666](https://arxiv.org/abs/2202.00666), where the coin comes from · He et al. 2025, [*Defeating Nondeterminism in LLM Inference*](https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/)
- **Text:** Wilkie Collins, *The Moonstone* (1868), [Project Gutenberg eBook 155](https://www.gutenberg.org/ebooks/155)
