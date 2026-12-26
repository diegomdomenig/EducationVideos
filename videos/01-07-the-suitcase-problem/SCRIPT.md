# 1.7 · The Suitcase Problem

- **Draft 2, after the audit.** Narration is plain text and matches [`scenes/`](scenes)`*.txt`. *Italics* describe the picture. **[pause]** means real silence.
- Our own small examples are computed in [`experiments/suitcase.py`](experiments/suitcase.py) and stored in [`data/`](data). Nothing was trained. Everything else is sourced in [`FACTS.md`](FACTS.md). Invented pictures carry the tag "illustration" on screen.

**Objects that return**

- **The suitcase.** One hard-shelled case, always the same size, seen slightly from above. Inside is a single row of slots, each holding a number, shown as a small lamp that can be dim or bright. It is the memory and nothing else.
- **The packer.** The small network that repacks the case, drawn like 1.2's: two wires in, one node with the bend symbol, one wire out. It is always the same drawing, with the same pills.
- **The line.** Word tiles left to right, with one copy of the case under each word. Values travel right as dots of white light. Blame travels left as 1.2's thin white arrow, with its number in a red-edged tag.
- **The licence sentence.** Forty-four real words from a 2014 paper. The shot to remember is in section 3: all of them go into the case, the lid shuts, and something else comes out.
- **Gold** marks what the voice is talking about. **Red** is only for blame tags and wrong translations.

---

## 1 · Backwards

*Within half a second: tiles on a strip,* the ferret chases the dog, *and below them* le furet chasse le chien. *A box between the two strips, marked "translator". Tag: "illustration".*

In 2014, three researchers at Google were teaching a neural network to translate English into French, and they tried something that sounds like a mistake. They fed it every English sentence backwards.

*The English tiles lift, reverse their order and land:* dog the chases ferret the. *The French strip doesn't move.*

The French still had to come out the right way round. Only the English was reversed, both while the network was learning and when it was tested, so it never once saw an English sentence in the order a person would write it.

*Two solid bars grow side by side, "forwards" 25.9 and "backwards" 30.6. Axis label: "BLEU, higher is better". Citation: Sutskever, Vinyals & Le 2014, section 3.3.*

You'd expect that to make things worse, because in English the order of the words tells you who chased whom. But on the usual score for translations, which checks how many short runs of words match a human version, it went from about twenty-six to almost thirty-one.

*One line of the paper lights up: "we do not have a complete explanation to this phenomenon".*

The authors were careful to say that they didn't have a complete explanation. They did have a good idea of the cause, though. To understand it, we have to look at how a network reads a text of any length with a memory that never grows, and at what goes wrong as that memory fills up.

*Title.*

## 2 · The same packer, every time

*A long stream of text, larger than the frame, over a faint page. A window five words wide slides along it, and a gold name goes dark behind it. At "a wider window" the window stretches, and slides on all the same.*

The word model from the third video looked at the text through a window five words wide, and anything further back was gone. A wider window only puts that off.

*The window goes. A reading light moves from word to word, and what it has read stays a little warm. The stream rises, and a large open suitcase appears below it.*

You don't read like that yourself. You go one word at a time, and carry along some sense of what has happened so far. So let's give the network something to carry, and picture it as a suitcase.

*The packer appears beside the case. Two wires go in: "the suitcase so far" and "the next word". One comes out: "the suitcase, repacked". Tiles arrive one by one. The lamps inside change each time, but the case never grows.*

A small network takes the suitcase as it stands, together with the next word, and hands back a repacked suitcase. Then the same network, with exactly the same weights, does it again for the word after that, and so on, however long the text turns out to be.

*Caption: "recurrent neural network (RNN)". The case gets its proper name: "state".*

This is a recurrent neural network, and what I'm calling the suitcase is known as its state. It's a row of numbers, and there are always equally many of them, whether it has read three words or three thousand.

*The case shrinks to a single lamp. The strip from 1.2:* She was not un happy So she. *The pill on the wire from the old memory reads ×0.9.*

To see it work, let's shrink the suitcase to one number, and use it to remember whether we've seen a "not", as we did in "she was not unhappy". My rule is to take the old memory, multiply it by nought point nine, and add one if the new word is "not".

*The lamp under each tile: 0, 0, 1, 0.9, 0.81, 0.73, 0.66. Tag: "weights chosen by hand".*

The memory is zero until "not" arrives, and then it jumps to one. After that it fades a little with every word, but by the time we need to guess what she did next, two thirds of it is still there. We've carried a word forward, and nobody had to decide in advance how long the sentence would be.

## 3 · Pack, hand over, unpack

*Two packers. The left one reads* the ferret chases the dog *and its case fills with light. It snaps shut and slides across a dark counter to the right one, which opens it and writes* le furet chasse le chien, *one tile at a time, adding each tile to its own strip. Caption: "encoder", "decoder".*

For translation you use two of these networks. The first one reads the English sentence and packs. When it reaches the end, it hands over the suitcase, and the second one unpacks it by writing French, one word at a time, much as GPT-2 wrote its stories.

*The English strip stays lit on the left. A wall drops between it and the second packer.*

The second network never gets to see the English sentence. Everything it knows about it has to come out of that suitcase.

*A real sentence and its translation. "There is still no agreement as to which election rules to follow." Then "Il n'y a pas encore d'accord sur les règles électorales." Citation: Cho et al. 2014, Table 2.*

A week before the Google paper came out, a group in Montreal had published a close look at a system like this, with a suitcase of a thousand numbers. On short sentences it could be impressively good. A sentence about election rules came out as perfectly sensible French.

*The licence sentence rolls in, line after line, until it fills the upper half:* And there are thorny mechanical questions that must be resolved during that time, like how to balance the state's mandate of "adequate access" to licensed marijuana with its prohibitions on cannabis businesses within 1,000 feet of a school, park, playground or child care center.

Then they gave it a long one, about a state that has to balance access to licensed marijuana with a ban on cannabis businesses near any school, park, playground or child care center.

*The shot to remember, tagged "illustration". The forty-four tiles stream into the case, melting into light as they touch the slots. The first ones shine separately. Then new ones wash over them, and the slots blur together, unevenly, some old light surviving and some new light lost. The lid comes down and shuts.* **[pause]** *The case crosses the counter. The lid opens, and the output rises out: the real French, small, and below it the English in large tiles, red-edged, tagged "our translation".*

And this is what came out, in our English version. "There are preventive questions about the balance of the rights of the child, within the limits of a blood collection company."

**[pause]**

*Threads link words of the source to words of our English:* questions *to* questions, balance *to* balance, child care *to* child. marijuana *is struck through in red.* blood *lights up red, and nothing leads to it.*

You can see a few things that survived the trip. There's still a question, something is still being balanced, and there's still a child. But the marijuana is gone, and nobody knows where the blood came from.

*The curve of Cho et al., Figure 4a, drawn as one smooth line. Caption: "read off the figure, smoothed by the authors". x-axis: sentence length, 0 to 80 words. y-axis: BLEU. It peaks near 20 at fifteen words and falls below 5 by fifty.*

It wasn't one unlucky sentence. Here's the length of the sentence along the bottom, and the translation score going up. The score is best at around fifteen words, and by fifty most of it has disappeared. This network had only trained on sentences of up to thirty words, and that probably didn't help, but the authors saw a similar decline when they trained with sentences of up to fifty.

## 4 · Eight suitcases

*The case again, with forty-four faint tiles hovering over it.*

The authors thought the most obvious explanation was that a memory of fixed size doesn't have the room. That's the first weakness, and we can make it exact with a suitcase so small that we can draw every possible way of packing it.

*A case with three slots, each a lamp that is on or off. It fans out into eight cases, every pattern once. Three questions stand at the top. Eight notes of yes-or-no answers hang above the cases on threads, slide in and come out again unharmed.*

Give it three slots, and let each slot be on or off. That makes eight different ways to pack it. If I ask you three yes-or-no questions, there are eight possible sets of answers, so each one can have a suitcase to itself, and I can read your answers back without a mistake.

Now I add a fourth question. What happens?

**[pause, three seconds]**

*A fourth question joins, and sixteen notes hang above eight cases. Fourteen fly in quietly. The last two, 0110 and 1110, come in gold and land in one case. That case comes to the middle, shut, and opens: the two notes stand on either side of it, with a question mark between them.*

There are sixteen sets of answers and still only eight suitcases, so some of them have to share. Once two different notes have ended up in the same suitcase, whoever opens it can't tell which one went in. No clever way of packing gets you round that, and no amount of training either.

*The three slots become a thousand. "Montreal: 1,000 numbers". The licence sentence lies beside them, much smaller than the room there is. Then the text grows, a sentence, a page, a book, and the case stays as it is.*

You might say that a real suitcase holds a thousand numbers, not three lamps, and that ought to be plenty for one sentence. You'd have a point, because counting alone doesn't explain what happened to the marijuana. The network also has to learn a way of packing that the other one can read, and this one hadn't learned it for sentences that long. But the suitcase has a fixed size and the text doesn't, so whatever size you choose, there's a text that's too long for it.

*A real suitcase, overfull, a sleeve hanging out, the lid refusing to close. It is crossed out softly. The network's case beside it shuts perfectly every time.*

Here the picture of a suitcase starts to mislead us. An overfull suitcase refuses to close, and you know you have a problem. This one always closes. The new words blend into the old ones, and nothing tells you what was lost.

## 5 · The long way back

*The two strips from the opening, forwards and backwards, each with its case. The two cases slide on top of each other: exactly the same size.*

So is that why it helped to read backwards? The suitcase was exactly the same size, and the same words had to go into it, so reversing them didn't make any more room. It may have changed how well the room was used. But the authors pointed to something else, a second weakness, which isn't about how much fits. It's about how the packer learns to pack.

*The one-number line again, now with a longer sentence:* She was not, as far as anyone at the party could tell, unhappy. So she… *The lamp fades from 1 to 0.25, with a bar under each word.*

Let's go back to our single number, with a longer sentence. "She was not, as far as anyone at the party could tell, unhappy." If the network now guesses that she frowned, part of the blame belongs to how it handled the word "not", and that was thirteen steps ago.

*The copies stand in a row, and it looks like 1.2's column of ten nodes, lying on its side. A blame arrow enters at the right and moves left, one copy at a time. The band of light narrows at every step.*

If you draw one copy of the packer for every word, you get a very long network, and we know how blame travels through one of those. At every step, it gets multiplied by the local slope. Here that's the weight on the old memory, which is nought point nine each time, because it's the same packer each time. It's the same nought point nine that dimmed the lamp on the way in, now dimming the blame on the way back.

*The tag shrinks as it goes: 1, 0.9, 0.81 … 0.25 at "not". Then the strip stretches to a hundred tiles, and the band thins to nothing. Label: "0.9 to the power 100 is about 1/38,000".*

After thirteen steps, a quarter of the blame is left, and you can learn from that. But what if the word was a hundred steps back?

**[pause, two seconds]**

About one part in thirty-eight thousand. This is the whisper from the second video, and it means that the packer hears plenty about how it handled the last few words, and almost nothing about the first ones.

*The pill changes to ×1.1. The band widens as it moves left, until it fills the frame. Label: "×14,000". Then two horizontal lines, "limit", squeeze the band to a fixed height. Back at ×0.9 there is nothing to squeeze.*

If the weight is slightly more than one instead, say one point one, then the blame grows fourteen thousand times too loud. You can put a cap on that, but a cap is no use against a whisper that never arrives.

*The two difficulties side by side. Left, the case with three slots: "How much fits?" Right, the long line: "Can it learn what to pack?" On the left, notes keep landing two to a case. On the right, one blame arrow after another sets out and dies.*

So these really are two different troubles. One is about how much the suitcase can hold, even with a perfect packer. The other is about whether the packer ever finds out what it did wrong.

*The two packers side by side, with the counter between them. The handover becomes one more link in a single long chain. A French tile turns red, and a blame arrow sets out from it, back through the second packer's copies, visibly across the counter, and into the first.*

In the translator, the two networks are trained as one long chain. When a French word comes out wrong, the blame goes back through the second network, through the suitcase, and into the first.

*Thirty English words on the left, thirty French ones on the right, joined by thirty equally dim threads. Tag: "illustration: word for word, ×0.9 per step". Then the English flips, and the threads become a fan, bright at one end and dark at the other. Labels: "4%" turns into "90%".*

Now look at the backwards trick again. Read forwards, a thirty-word sentence puts thirty steps between the first English word and the first French one, and with our nought point nine, only four percent of the blame gets back that far. Read backwards, that first word is the very last thing to go into the suitcase, right before the French begins, and it gets ninety percent.

*The dark end of the fan lights up in outline.*

The last words end up even further away than before, but they had very little to lose. A few pairs now sit close together, where the blame is still loud, and the authors believed that this gave the learning a place to start.

## 6 · Add, don't multiply

*The line with the pill ×0.9, then ×1.1. The gold pill turns slowly between them and stops at ×1. The band of blame becomes a level beam along the whole line.*

If nought point nine fades and one point one explodes, you may be wondering why we don't use exactly one. Then the blame would arrive at the first word just as loud as it left.

*The front page of the paper, Neural Computation, 1997. "Sepp Hochreiter, Jürgen Schmidhuber". The line "constant error" lights up.*

That's the idea at the heart of a design published in 1997 by Sepp Hochreiter, who had analysed the fading blame in 1991, and Jürgen Schmidhuber. It's called long short-term memory, or LSTM. Instead of multiplying the old memory by some weight and hoping for the best, you keep it as it is, and add to it.

*The one-lamp line from section 2, now with the pill ×1. Every word drops into the lamp and stays, and it swells into a heap.*

But if you keep everything and add every word that comes along, the memory soon turns into a heap. So the network gets small valves, called gates, which are numbers between zero and one that it works out for itself at every step. One decides how much of the new word gets in, so it can let "not" in and keep "party" out. Another decides how much of the memory is shown to the rest of the network.

*The valves are drawn on the line. The first opens for* not *and closes for* as, far, party. *Then one line of symbols: "new = old + gate × word", with "slope along old: 1" underneath.*

*A third valve appears on the line of the old memory itself, labelled "forget gate, 2000". It stands almost fully open. The beam dims slightly as it passes through.*

A third was added in 2000, and it lets the network forget on purpose. Strictly speaking, that puts a multiplication back in, but now the network can hold it close to one for as long as something is worth remembering.

*The beam runs along a line of a thousand tiles. "more than 1,000 steps, artificial tasks". Citation: Hochreiter & Schmidhuber 1997, page 1735.*

On artificial test problems, their network learned to connect things more than a thousand steps apart. It's a real improvement, but it isn't a complete cure. Google's translator was built from LSTMs, and it still learned better when you handed it the sentence backwards.

## 7 · The sentence on the table

*The two difficulties again. A gold tick, slightly transparent, appears over the right one, with "gates, reversing, a cap". The left one stays as it was.*

So that's what was behind the backwards sentences. If the authors were right, they shortened the way back for some of the blame, and made the packer easier to teach.

*Tiles keep arriving. On the left, the case, with a meter "memory" that stays flat. On the right, a pile that keeps every tile, with a meter that climbs.*

This doesn't make recurrent networks a dead end. A memory that never grows is also a memory that never gets more expensive, and much later in this series we'll meet some very recent models that want it back for that reason. But if you need all the details of a long text, you can teach the packer as well as you like, and everything will still have to go through one suitcase.

*The counter from section 3. On the right, the second packer bends over the case, trying to make out a word, and* sang *hovers above its strip. The camera pulls back over the wall. On the other side the licence sentence is still lying there, every tile sharp and bright. Hold.* **[pause, two seconds]**

And there's something odd about that. While the second network is digging around in the suitcase for a word that got lost, the English sentence is still lying there on the table, complete and perfectly readable. We just never let it look.

*The wall flickers. Cut to black. End card: "Next: Looking Back".*

So what if we did?

---

## For the video description

- **Look back:** in 1.2, ten nodes with a local slope of a half let a thousandth of the blame through. How many steps does it take with a slope of 0.9? (About 66.)
- **Pause and check:** we packed four yes-or-no answers into three lamps by dropping the oldest one. Try to find a rule that never makes two sets of answers share a suitcase. Why can't there be one?
- **Try it:** plot how strongly the last output of a simple recurrent network depends on each earlier word, for three sizes of weights. Our one-number version is in the repository.
- **Fine print:** a real state is a long row of numbers, multiplied by a whole table of weights and then bent, so different directions in it can fade or grow at different speeds. Our 0.9 stands for all of that. Counting suitcases works for real ones too, because a computer keeps only so many digits of each number, though the count is then enormous. The Montreal network already had gates of its own, a simpler relative of the LSTM's. Its long example is 44 words, longer than anything it was trained on. The Google network kept its scores up to about 35 words and dipped only a little beyond that.
- **Read a page:** page 4 of Sutskever et al., section 3.3, "Reversing the Source Sentences".
- **Papers:** Sutskever, Vinyals & Le 2014, *Sequence to Sequence Learning with Neural Networks*, [arXiv:1409.3215](https://arxiv.org/abs/1409.3215) · Cho et al. 2014, *On the Properties of Neural Machine Translation*, [arXiv:1409.1259](https://arxiv.org/abs/1409.1259) · Pascanu, Mikolov & Bengio 2013, *On the difficulty of training Recurrent Neural Networks*, [arXiv:1211.5063](https://arxiv.org/abs/1211.5063) · Hochreiter & Schmidhuber 1997, *Long Short-Term Memory*, Neural Computation 9, 1735–1780 · Gers, Schmidhuber & Cummins 2000, *Learning to Forget: Continual Prediction with LSTM*
