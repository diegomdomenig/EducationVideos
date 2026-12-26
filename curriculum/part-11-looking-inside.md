# Part 11 · Looking Inside

We built these systems, and we don't fully know how they work. This part opens them up. It has the most beautiful geometry in the series, and an honest account of how far the science has got.

---

### 11.1 · Concepts as Directions ⭐
*Concept · Medium · Builds on 1.3, 2.4*

**Question.** Does a model that only ever saw lists of moves know what a game board looks like?

**Opening.** A small transformer is trained on nothing but move lists from the game Othello, as text. Inside it, researchers find the board. They edit that internal board, and its next moves change to match.

**What you'll learn**
- The working hypothesis: many concepts correspond to directions in the residual stream.
- Probes: logistic regression on a model's internal activity.
- The trap: a probe can find information the model never uses. Controls and interventions tell the difference.
- A twist from Othello: it's encoded as "mine or theirs", not "black or white".
- Not everything is a line. The days of the week form a circle.

**Key visual.** A cloud of activations in 3D, slowly rotating until two concepts fall apart into clean halves. Then seven points arranging themselves into a ring.

**Worked example.** One probe reached 97% on grammar labels. The same probe reached 93% on *random* labels.

**Wrong idea to break.** "If a probe finds it, the model uses it." Correlation isn't causation, even inside a network.

**Try it.** Train a probe for sentiment on GPT-2's layers, then repeat with shuffled labels.

**Sources.** Li et al., *Othello-GPT*, [arXiv:2210.13382](https://arxiv.org/abs/2210.13382); Nanda et al., [arXiv:2309.00941](https://arxiv.org/abs/2309.00941); Hewitt & Liang, [arXiv:1909.03368](https://arxiv.org/abs/1909.03368); Engels et al., [arXiv:2405.14860](https://arxiv.org/abs/2405.14860).

---

### 11.2 · More Ideas Than Dimensions: Superposition ⭐
*Paper-led concept · Long · Builds on 2.5, 11.1*

**Question.** How do you store five things in two dimensions?

**Opening.** One neuron in a network responds to cat faces, car fronts and cat legs. Is it broken? Or is it doing something clever?

**What you'll learn**
- If ideas are rare, a network can pack in more of them than it has dimensions, by accepting a little interference.
- The toy model: two dimensions, five features. As the features get rarer, the arrows jump from a cross to a pentagon.
- Why high-dimensional space has room for enormous numbers of *almost* perpendicular directions.
- Why single neurons are therefore often unreadable.
- **What it changed:** it gave interpretability its central problem. **What's open:** how well the toy picture describes real models.

**Key visual.** Turn a dial marked "rarity" and watch arrows snap from a right angle to a triangle to a perfect pentagon.

**Worked example.** Take 5,000 random directions in 1,000 dimensions. Even the closest pair is about 80° apart.

**Wrong idea to break.** "One neuron, one concept." Mixed neurons aren't messy. They're efficient.

**Try it.** Train the toy model yourself and reproduce the pentagon.

**Sources.** Elhage et al., *Toy Models of Superposition*, [arXiv:2209.10652](https://arxiv.org/abs/2209.10652).

---

### 11.3 · The Prism: Sparse Autoencoders and Their Limits
*Paper-led concept · Medium · Builds on 11.2*

**Question.** Can we un-mix a network's thoughts?

**Opening.** In 2024, researchers found a direction for the Golden Gate Bridge inside a language model and turned it all the way up. Asked what it was, the model said it was the bridge.

**What you'll learn**
- Dictionary learning: describe each internal state as a sum of a few items from a very large dictionary. You'll recognise it as a cousin of the lasso.
- What it found: millions of features, some startlingly specific.
- What went wrong: train twice and you share only about a third of the dictionary, and simple probes beat it on some practical tasks.
- What it's still good for: discovering things you didn't know to look for.
- Where the field moved next: less "find the true parts list", more "build tools that pass real tests".

**Key visual.** White light through a prism, splitting into named colours. Then a second prism, trained the same way, giving a different spectrum.

**Wrong idea to break.** "These are *the* features of the model."

**Try it.** Browse features on [Neuronpedia](https://www.neuronpedia.org) and try to break three of its explanations.

**Sources.** Bricken et al. (2023); Templeton et al., [*Scaling Monosemanticity*](https://transformer-circuits.pub/2024/scaling-monosemanticity/) (2024); Paulo & Belrose, [arXiv:2501.16615](https://arxiv.org/abs/2501.16615); Heap et al., [arXiv:2501.17727](https://arxiv.org/abs/2501.17727).

---

### 11.4 · The Network That Learned to Tell Time: Grokking ⭐
*Paper-led concept · Long · Builds on 3.7, 11.1*

**Question.** How can a network fail completely for thousands of steps, then suddenly understand?

**Opening.** A small network learns clock arithmetic. It memorises the training examples quickly and fails every new one. Someone leaves it running far longer than intended. It gets everything right.

**What you'll learn**
- What it learned: it turns numbers into angles and adds by rotating them. Nobody told it about circles.
- The proof, reading the algorithm out of the weights with Fourier analysis.
- The sudden jump hides slow, steady progress that the right measurement can see.
- Memorising first, understanding forming underneath, then a clean-up driven by weight decay.
- A twist: similar networks sometimes find a different algorithm, nicknamed the *pizza*.

**Key visual.** Numbers drifting out of a random cloud into a clock face. Two hands turn, and the answer lights up where the waves line up.

**Worked example.** For 17 + 105 mod 113, waves at five frequencies all peak together at exactly one place: 9.

**Wrong idea to break.** "This is how large language models learn in general." The dramatic version needs small data and strong regularisation.

**Try it.** Train the network on a laptop and find the frequencies it chose.

**Sources.** Power et al., [arXiv:2201.02177](https://arxiv.org/abs/2201.02177); Nanda et al., [arXiv:2301.05217](https://arxiv.org/abs/2301.05217); Zhong et al., *The Clock and the Pizza*, [arXiv:2306.17844](https://arxiv.org/abs/2306.17844); [Quanta on how it was found](https://www.quantamagazine.org/how-do-machines-grok-data-20240412/).

---

### 11.5 · Tracing a Thought ⭐
*Paper-led concept · Long · Builds on 2.13, 11.3*

**Question.** What happens inside a model between a question and its answer?

**Opening.** "The capital of the state containing Dallas is…" Before it says *Austin*, the idea of *Texas* lights up inside. Swap it for *California* and the model says *Sacramento*.

**What you'll learn**
- Attribution graphs: tracing which internal features caused which, for a single prompt.
- Planning ahead: when writing a rhyme, the model picks the rhyming word *before* it starts the line.
- Mental arithmetic by two routes at once, one for the rough size and one for the last digit. Ask how it did the sum, and it describes the method taught in school.
- Checking the story by intervening: change a step and see if the answer follows.
- The limits: by the authors' account it gives satisfying insight on about a quarter of prompts, and it explains a stand-in for the model.

**Key visual.** A graph lighting up layer by layer from question to answer, then a surgical swap of one node that reroutes the whole thing.

**Wrong idea to break.** "Now we can read its mind."

**Try it.** Build a graph for a prompt of your own with the open tools on Neuronpedia.

**Sources.** Ameisen et al., [*Circuit Tracing*](https://transformer-circuits.pub/2025/attribution-graphs/methods.html) (2025); Lindsey et al., [*On the Biology of a Large Language Model*](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) (2025).

---

### 11.6 · Turning the Dial: Steering a Model from Inside ⭐
*Concept · Medium · Builds on 11.1*

**Question.** Can you change a model's personality without training or prompting it?

**Opening.** Take a model's internal state for "love", subtract its state for "hate", and add the difference while it writes. Its mood shifts in mid-sentence.

**What you'll learn**
- Steering vectors, a difference of two averages. Statistics doesn't get simpler than that.
- Refusal as a direction: in 13 open models, removing one direction made them stop refusing, and adding it made them refuse harmless requests.
- Persona vectors: directions for flattery or malice, usable as a warning light during training.
- What goes wrong when you push too hard.

**Key visual.** A slider that moves an arrow through activation space while the text below rewrites itself.

**Wrong idea to break.** "One direction means we understand it." Being able to turn a dial isn't the same as knowing what's behind it.

**Try it.** Build a formal/informal steering vector for a small open model and find the strength at which it breaks.

**Sources.** Turner et al., [arXiv:2308.10248](https://arxiv.org/abs/2308.10248); Arditi et al., [arXiv:2406.11717](https://arxiv.org/abs/2406.11717); Chen et al., *Persona Vectors*, [arXiv:2507.21509](https://arxiv.org/abs/2507.21509).

---

### 11.7 · Stochastic Parrots, Five Years On
*Paper · Medium · Builds on 3.7, 6.7, 11.1, 11.5*

**Question.** Which criticisms of large language models survived contact with the evidence?

**Opening.** Two words from a 2021 paper became the most famous insult in AI. Fewer people remember what the paper argued, or that it made several quite different claims.

**What you'll learn**
- Separating the claims: cost, undocumented data, encoded bias, and fluent text mistaken for meaning.
- Testing each against what you've seen in this series: game boards inside networks, circuits, memorised books, hallucination, sycophancy.
- What held up well, what looks weaker now, and what's still argued about by serious people.
- The dispute around its publication, with both accounts.

**Key visual.** A scorecard with four rows. Evidence cards from earlier videos fly in on both sides of each.

**Reading skill.** Splitting a famous phrase into claims you can test.

**Wrong idea to break.** "It's been refuted" and "it's been proven right."

**Try it.** Fill in your own scorecard before watching ours.

**Sources.** Bender et al., [*On the Dangers of Stochastic Parrots*](https://dl.acm.org/doi/10.1145/3442188.3445922) (FAccT 2021); [MIT Technology Review's coverage](https://www.technologyreview.com/2020/12/04/1013294/google-ai-ethics-research-paper-forced-out-timnit-gebru/).
