# Part 1 · Predicting the Next Word

A language model does one thing: given some text, it assigns probabilities to what comes next. This part takes that idea from Shannon's parlour game to the moment, in 2014, when a translation network learned to *look back*. By the end you'll know exactly which problem the transformer was built to solve.

---

### 1.1 · Guess the Next Letter ⭐
*Concept · Long · Needs nothing*

**Question.** What does it actually mean to predict language?

**Opening.** A sentence is hidden behind tiles. You guess it one letter at a time, just as Claude Shannon had people do in 1951. Some letters are obvious, some are hopeless, and a bar above each tile records how surprised you were.

**What you'll learn**
- A language model is a conditional probability distribution over the next symbol, and nothing more. (Later the symbols will be *tokens*: short chunks of text, often whole words.)
- Surprise measured in bits, and why average surprise is the cross-entropy loss. For you this is maximum likelihood seen from another side.
- Splitting that loss in two: the entropy of the text, which nobody can beat, plus the KL divergence, which is how wrong *you* are. Also perplexity, the same number on a friendlier scale.
- Why prediction and compression are the same task: a better predictor makes a smaller file.
- The oldest model that works, counting what followed each context (n-grams), and why it fails: almost every long context has never been seen.

**Our angle.** Others have used letter-guessing games to explain entropy. We use ours to *build* a model and watch it start to speak.

**Key visual.** Shannon's own demonstration, computed live. Text sampled from models that remember 0, 1, 2, 3, then 5 letters, sharpening line by line from noise into something eerily close to English. Then the tree of contexts behind it, thinning out to nothing.

**Worked example.** With a vocabulary of 50,257 tokens there are about 1.3 × 10¹⁴ possible three-token sequences and 3 × 10²³ possible five-token ones.

**Wrong idea to break.** "It's only autocomplete." Predicting the last line of a detective novel well requires knowing who did it. The opposite mistake matters too: a low loss does not prove understanding.

**Try it.** Build a character-level trigram model of a public-domain novel. Sample from it, then compute its bits per character and compare with Shannon's human estimate of roughly one.

**Sources.** Shannon, *Prediction and Entropy of Printed English* (1951); Brants et al., *Large Language Models in Machine Translation* (2007), which already used the phrase "large language models", for n-gram systems trained on up to two trillion tokens; Delétang et al., *Language Modeling Is Compression*, [arXiv:2309.10668](https://arxiv.org/abs/2309.10668).

---

### 1.2 · Passing the Blame: Neural Networks and Backpropagation ⭐
*Concept · Medium · Needs 1.1*

**Question.** How does a network with millions of numbers know which ones to change?

**Opening.** A network makes a bad prediction. A million weights had a hand in it. To find out who's responsible, you could nudge each one and rerun, a million runs for a single step. There's a way to get every answer at once, for about the price of two runs.

**What you'll learn**
- From logistic regression to a neural network: feed the outputs of several into another one, with a bend (a nonlinearity) in between.
- Why the bend matters: without it, any number of layers collapses into one linear model.
- The chain rule as bookkeeping. Each node only needs to know its own local slope, and blame flows backwards along the wires.
- Backpropagation finds the slope. Choosing the step is a separate job, for the optimiser (3.2).
- A first look at what multiplying many slopes together can do. That trouble returns in 1.7.

**Key visual.** A small graph of numbers. Values flow forward in white, then blame flows back from the loss, each node multiplying by its local slope and passing it on.

**Worked example.** A two-layer network with nine weights, every gradient worked out by hand and checked by nudging.

**Wrong idea to break.** "Backpropagation is how the network learns." It's only how the slopes are computed.

**Try it.** Write a 60-line automatic differentiator and train it on two interleaved spirals.

**Sources.** Rumelhart, Hinton & Williams, *Learning Representations by Back-propagating Errors* (*Nature*, 1986); Karpathy, [micrograd](https://github.com/karpathy/micrograd); 3Blue1Brown, [*Neural networks*](https://www.3blue1brown.com/topics/neural-networks).

---

### 1.3 · Words as Directions ⭐
*Concept · Medium · Needs 1.1, 1.2*

**Question.** If you have never seen "the ferret chased the", how can you still guess what comes next?

**Opening.** The counting model assigns zero probability to a perfectly ordinary sentence, only because one word was swapped for a rarer cousin. Counting treats *cat* and *ferret* as two unrelated symbols.

**What you'll learn**
- The idea a 2003 paper made work: give each word a learned vector, so that evidence about one word is shared with similar words.
- An embedding table is just a linear layer applied to a one-hot vector.
- Softmax: turning a list of raw scores (logits) into probabilities.
- How the vectors and the predictor are trained together, with the loss from 1.1 and the blame from 1.2.
- Reading a training curve: a model that knows nothing about 50,257 tokens starts at a loss of ln 50,257 ≈ 10.8. You can predict that number before pressing run.
- What this design still can't do: its window is fixed, and each word has one vector whatever the context.

**Key visual.** Word points drifting from a random cloud into neighbourhoods as the loss falls, with the curve and the cloud moving in sync.

**Wrong idea to break.** "Each axis of the space means something." Usually only directions and distances carry meaning, and in modern models the table is only a starting point.

**Try it.** Train Bengio-style word vectors on a small corpus and list the nearest neighbours of ten words before and after training.

**Sources.** Bengio et al., [*A Neural Probabilistic Language Model*](https://www.jmlr.org/papers/v3/bengio03a.html) (JMLR 2003); Mikolov et al., [arXiv:1301.3781](https://arxiv.org/abs/1301.3781).

---

### 1.4 · Rolling the Dice: How Text Gets Generated ⭐
*Concept · Medium · Needs 1.3*

**Question.** If the model only gives probabilities, who decides what it says?

**Opening.** We always pick the most likely word. Within three sentences the model is stuck in a loop, repeating itself forever. The "best" choice at every step makes terrible text.

**What you'll learn**
- Temperature as a dial on the softmax from 1.3, sharpening or flattening the distribution.
- Truncation (top-k, top-p): cutting off the long tail of bad options.
- Why the single most probable sequence is not a typical one.
- The model's job ends with a distribution. Choosing is a separate step, and it's ours.

**Key visual.** A bar chart of next-token probabilities that breathes as the temperature slider moves, with the text it generates changing below.

**Worked example.** A coin lands heads 60% of the time. The most likely run of 100 flips is all heads, yet you would never expect to see it.

**Wrong ideas to break.** "Temperature is creativity" and "temperature zero makes it deterministic." In real serving systems, the same prompt at temperature zero can still give different answers.

**Try it.** Generate from GPT-2 at five temperatures and mark where the text tips from dull to incoherent.

**Sources.** Holtzman et al., *The Curious Case of Neural Text Degeneration*, [arXiv:1904.09751](https://arxiv.org/abs/1904.09751); Thinking Machines, *Defeating Nondeterminism in LLM Inference* (2025).

---

### 1.5 · Where Are We Now? A Map of the Field ⭐
*Field · Short · Needs 1.4*

**Question.** What will you understand by the end of this series?

**Opening.** One prompt, sent to a 2019 model and to a current one. Same basic task, predict the next token, and wildly different results. Everything in this series lives in the gap between those two answers.

**What you'll learn**
- The four-stage picture used throughout: a **base model**, **training with feedback**, **thinking time**, and **tools**.
- The main families of closed and open-weight models, and how little is publicly known about how the closed ones are made.
- One result that is truly surprising, next to one plain failure.
- The words you'll keep hearing (pretraining, RLHF, RLVR, agents, evals), each with one sentence and the part that explains it.

**Key visual.** A map with most regions fogged out. Each part of the series clears one region, and the map returns briefly at the *end* of every part.

**Wrong idea to break.** "There is a best model." The answer changes with the benchmark, the week, and the software wrapped around the model.

**Refresh.** Every 6 months. The four-stage map is stable; names, examples and the open/closed comparison are swappable.

**Sources.** [Epoch AI](https://epoch.ai), [Artificial Analysis](https://artificialanalysis.ai), the [State of AI Report 2026](https://nathanbenaich.substack.com/p/state-of-ai-2026), and [research/state_of_field.md](../research/state_of_field.md).

---

### 1.6 · How to Read a Paper: Is King − Man + Woman Really Queen?
*Paper · Short · Needs 1.3*

**Question.** Is the most famous equation in language AI true?

**Opening.** The animation everyone has seen: the arrow from *man* to *woman*, moved to *king*, lands on *queen*. Then we run the code ourselves, and it lands on *king*.

**What you'll learn**
- The hidden rule: standard analogy code excludes the three input words from the possible answers. Without it, the nearest word is often the one you started with.
- What survives the scrutiny. The directions are real and useful, and the neat arithmetic is overstated.
- One habit to take away: find the table behind the claim, then try it yourself. The full card of seven questions comes with the video, and each later 📄 video practises one.

**Key visual.** The analogy arrow, with a switch labelled "exclude inputs". Flip it and the answer snaps from *queen* back to *king*.

**Why it comes here.** Every later 📄 video builds on this habit.

**Try it.** Run ten analogies with and without the exclusion rule and count how many survive.

**Before scripting.** Prepare the seven-question card as a download: What would falsify this? Compared with what? Which ingredient did the work? How big is the noise? What does the metric reward? Who chose the test? Is the "why" tested, or guessed?

**Sources.** Mikolov et al., [arXiv:1301.3781](https://arxiv.org/abs/1301.3781) and [arXiv:1310.4546](https://arxiv.org/abs/1310.4546); Nissim et al., [*Fair Is Better than Sensational*](https://aclanthology.org/2020.cl-2.7) (2020); Keshav, *How to Read a Paper* (2007).

---

### 1.7 · The Suitcase Problem ⭐
*Concept · Medium · Needs 1.2, 1.3*

**Question.** How can a network read a text of any length with a fixed amount of memory?

**Opening.** In 2014, a Google team found that translations improved if the source sentence was fed in *backwards*. Why on earth would that help? The answer exposes a flaw at the heart of the design.

**What you'll learn**
- Recurrent networks: one small network applied again and again, carrying a state forward.
- Why long chains fail to learn: 0.9¹⁰⁰ is about 0.00003, while 1.1¹⁰⁰ is about 14,000.
- The LSTM's fix, in one idea: *add* to the memory instead of multiplying through it. This idea returns in 2.5.
- Sequence-to-sequence translation, and its bottleneck: a whole sentence squeezed into one fixed-size vector.

**Key visual.** A measured picture: how strongly the network's final state responds to each input word, as sentences grow from 5 to 50 words. The early words fade to nothing. The suitcase that can't be closed is the ten-second image to remember it by.

**Wrong idea to break.** "Recurrence is a dead end from the past." It returns inside some of the newest models, in 10.7.

**Try it.** Plot how strongly the last output depends on each earlier input in a simple RNN, for three different weight scales.

**Sources.** Sutskever et al., *Sequence to Sequence Learning*, [arXiv:1409.3215](https://arxiv.org/abs/1409.3215); Cho et al., [arXiv:1409.1259](https://arxiv.org/abs/1409.1259); Pascanu et al., [arXiv:1211.5063](https://arxiv.org/abs/1211.5063); Hochreiter & Schmidhuber, *Long Short-Term Memory* (1997).

---

### 1.8 · Looking Back: Where Attention Came From ⭐
*Paper-led concept · Medium · Needs 1.7*

**Question.** What if you didn't have to pack the suitcase at all?

**Opening.** Dzmitry Bahdanau, learning English at school, noticed that translating means shifting your gaze back and forth between two texts. As an intern in 2014, he tried to give a network the same ability.

**What you'll learn**
- The move: keep every intermediate state, and let the output take a weighted average of them, with new weights at each step.
- The weights are learned, and the whole thing is differentiable.
- For a statistician: this is kernel regression where the similarity function is learned.
- What the paper's heat map shows, including the place where French word order reverses the English.
- **What it changed:** almost everything after it. **What aged:** treating attention maps as explanations of the model's reasoning.

**Key visual.** Beams of light from each output word to the input words, next to the overstuffed suitcase from 1.7.

**Wrong idea to break.** "Attention was invented in 2017." For translation it dates from 2014, and there were earlier relatives. The 2017 paper's bet was to throw away everything else.

**Try it.** Implement Nadaraya–Watson regression, then replace its fixed kernel with a learned one.

**Sources.** Bahdanau, Cho & Bengio, [arXiv:1409.0473](https://arxiv.org/abs/1409.0473); [Bahdanau's own account](https://threadreaderapp.com/thread/1864023344435380613.html); Jain & Wallace, *Attention is not Explanation*, [arXiv:1902.10186](https://arxiv.org/abs/1902.10186).
