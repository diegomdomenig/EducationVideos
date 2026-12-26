# Part 2 · The Transformer

The centrepiece of the series. We build the architecture one component at a time, always asking which problem each piece fixes, until we can assemble GPT-2 and account for every one of its 124,439,808 parameters. Two paper videos then look at where it came from and which alternative lost.

**Recurring example:** *"The trophy didn't fit in the suitcase because it was too big."* What does "it" refer to? Swap *big* for *small* and the answer flips.

---

### 2.1 · The Whole Machine in Ten Minutes ⭐
*Concept · Short · Builds on 1.3, 1.5, 1.7*

**Question.** What happens between pressing enter and seeing the next word?

**Opening.** Our trophy-and-suitcase sentence goes in on the left and a next-word distribution comes out on the right. We follow it through without stopping to explain, the way you'd fly over a city before walking its streets.

**What you'll learn**
- The pipeline: text → tokens → vectors → a stack of identical blocks → a distribution.
- Only two things happen inside a block. Words exchange information (attention), and then each word is processed alone (the MLP).
- The model's output for the last position is all we need to write the next token, then the loop repeats.
- Which of the next videos opens which box.

**Key visual.** A single continuous camera move through the network. This exact shot returns at 2.8, when every box is understood.

**Wrong idea to break.** "The transformer reads words one by one." It processes every position at once.

**Try it.** Explore a sentence in [Transformer Explainer](https://poloclub.github.io/transformer-explainer/) and write down three questions about what you see.

**Sources.** Vaswani et al., [arXiv:1706.03762](https://arxiv.org/abs/1706.03762); Brendan Bycroft's [LLM visualisation](https://bbycroft.net/llm).

---

### 2.2 · Queries, Keys and Values ⭐
*Concept · Long · Builds on 1.7, 2.1*

**Question.** How does "it" find out that it means the trophy?

**Opening.** The word *it* enters the network as the same vector in every sentence ever written. By the end it must mean *trophy* here and *suitcase* when we change one word. Something has to move information between words.

**What you'll learn**
- Three roles, one vector: each token emits a **query** (what am I looking for?), a **key** (what do I offer a match on?) and a **value** (what do I hand over?).
- Dot products as match scores, softmax to turn them into weights, and a weighted sum to deliver the result.
- Why key and value are separate: how you're *found* differs from what you *say*.
- The full computation with real numbers for five tokens in two dimensions, small enough to do by hand.
- The same thing written as one matrix equation, once the picture is clear.

**Key visual.** Every token carries a small amber arrow (query) and teal arrow (key) in the same plane. As a query swings round, keys light up according to alignment, and violet values flow along the beams.

**Wrong ideas to break.** Queries, keys and values are not three inputs; they are three linear views of the same vector. And our tidy labels are a teaching story: real heads rarely have such clean jobs.

**Try it.** Compute the five-token example by hand, then check it in ten lines of code.

**Sources.** Vaswani et al., [arXiv:1706.03762](https://arxiv.org/abs/1706.03762); 3Blue1Brown, [*Attention in transformers*](https://www.3blue1brown.com/lessons/attention).

---

### 2.3 · No Peeking: Masks, Scaling and Many Heads ⭐
*Concept · Medium · Builds on 2.2*

**Question.** How do you train on every word of a sentence at the same time without letting the model cheat?

**Opening.** We train the attention layer from the last video. The loss drops to nearly zero in minutes. Suspicious. It turns out the model is simply reading the next word.

**What you'll learn**
- The causal mask, and why one sentence of 1,000 tokens gives about 1,000 training examples in one pass.
- Why scores are divided by √d: without it, softmax collapses onto a single word and learning stalls.
- Multiple heads: several smaller attention patterns running side by side and adding up their results.
- Splitting into heads costs roughly nothing, because the total width is shared.

**Key visual.** An attention grid whose upper triangle goes dark, then a stack of translucent grids, one per head, each with its own pattern.

**Worked example.** Ten random keys in 512 dimensions: the largest attention weight averages about 0.95 without scaling and 0.32 with it.

**Wrong idea to break.** "Each head has one human-readable job." A few do. Many can be removed after training with little effect.

**Try it.** Reproduce the √d experiment for dimensions 4, 64, 512 and 4,096 and plot the result.

**Sources.** Vaswani et al., [arXiv:1706.03762](https://arxiv.org/abs/1706.03762); Michel et al., *Are Sixteen Heads Really Better than One?*, [arXiv:1905.10650](https://arxiv.org/abs/1905.10650).

---

### 2.4 · The Residual Stream ⭐
*Concept · Medium · Builds on 1.6, 2.3*

**Question.** Why does adding a layer's input to its output change everything?

**Opening.** In 2015, researchers noticed that a deeper network did *worse* than a shallow one, even on its own training data. That can't be overfitting. The deep network could have copied the shallow one and done nothing with its extra layers, but it couldn't learn to do nothing.

**What you'll learn**
- The fix: each layer learns a correction to add, so doing nothing becomes the easy default.
- The picture to carry through the rest of the series: a **stream** running the full depth of the model, with layers that read from it and write to it.
- Depth as gradual refinement: we decode the stream halfway through and watch the prediction form.
- The echo of the LSTM's additive memory from 1.6, now running over depth instead of time.

**Key visual.** A blue river flowing through the network. Attention and MLP blocks are side channels that dip in and pour something back.

**Wrong idea to break.** The usual diagram draws the residual as a small bypass around big layers. It's the main road; the layers are side streets.

**Try it.** Use the "logit lens" on GPT-2: apply the output layer to the stream after every block and watch the top guess change.

**Sources.** He et al., *Deep Residual Learning*, [arXiv:1512.03385](https://arxiv.org/abs/1512.03385); Elhage et al., [*A Mathematical Framework for Transformer Circuits*](https://transformer-circuits.pub/2021/framework/) (2021).

---

### 2.5 · Where Most of the Model Lives: The MLP ⭐
*Concept · Medium · Builds on 2.4*

**Question.** If attention is all you need, why is two-thirds of GPT-3 something else?

**Opening.** A pie chart of GPT-3's 175 billion parameters. Attention, the famous part, is a third. The rest sits in the layer nobody talks about.

**What you'll learn**
- What an MLP block does: expand each token's vector, apply a nonlinearity, compress it again. No token sees any other.
- A useful reading: each neuron checks for a pattern and, if it finds one, writes something into the stream.
- What goes wrong without it: with attention alone, all token vectors collapse towards the same direction.
- Gated versions (GLU, SwiGLU), which let one signal control another and are now standard.

**Key visual.** Token vectors as arrows in 3D passing through attention-only layers and collapsing onto a single line. Add skips and MLPs back, and they stay spread out.

**Wrong idea to break.** "Facts are stored in single neurons." Storage is spread out and overlapping. 11.2 shows why.

**Try it.** Find the text snippets that most strongly activate one GPT-2 neuron. Then try to name the neuron honestly.

**Sources.** Geva et al., [arXiv:2012.14913](https://arxiv.org/abs/2012.14913); Dong et al., *Attention Is Not All You Need*, [arXiv:2103.03404](https://arxiv.org/abs/2103.03404); Shazeer, *GLU Variants Improve Transformer*, [arXiv:2002.05202](https://arxiv.org/abs/2002.05202).

---

### 2.6 · Keeping the Signal Alive: Initialisation and Normalisation
*Concept · Short · Builds on 1.6, 2.4*

**Question.** How do you pass a signal through a hundred layers without it vanishing or exploding?

**Opening.** We stack 100 layers with slightly wrong starting weights and watch the numbers. By layer 40 they are either all zero or overflowing. Nothing has been trained yet, and the network is already dead.

**What you'll learn**
- Initialisation, normalisation and residual connections are three ways to keep the per-layer multiplier near one.
- Layer norm as geometry: remove the average, then project the vector onto a sphere. RMSNorm skips the first step.
- Why modern models normalise *before* each block, unlike the famous 2017 diagram.
- Why normalisation may not be strictly necessary, and why everyone uses it anyway.

**Key visual.** Histograms of activations flowing through 100 layers with a dial for the weight scale, showing three regimes: fade, steady, blow-up.

**Wrong idea to break.** "Layer norm is batch norm for text." It works on each token alone and never compares examples.

**Try it.** Stack 100 random layers, vary the weight scale, and find the narrow band where the signal survives.

**Sources.** Ba et al., *Layer Normalization*, [arXiv:1607.06450](https://arxiv.org/abs/1607.06450); Xiong et al., [arXiv:2002.04745](https://arxiv.org/abs/2002.04745); Zhang & Sennrich, *RMSNorm*, [arXiv:1910.07467](https://arxiv.org/abs/1910.07467); He et al., [arXiv:1502.01852](https://arxiv.org/abs/1502.01852).

---

### 2.7 · Clock Hands: How a Model Knows Word Order ⭐
*Concept · Long · Builds on 2.3*

**Question.** Attention treats a sentence as an unordered set. So how can it tell "dog bites man" from "man bites dog"?

**Opening.** We shuffle the words feeding a position-free attention layer. Each word's output is exactly the same as before. Then we try the obvious fix, adding the numbers 1, 2, 3, and see why it fails.

**What you'll learn**
- Discovering the solution by repairing one bad idea at a time: counting, then binary digits, then smooth waves.
- **Rotary embeddings (RoPE):** rotate each query and key by an angle proportional to its position, so the match depends only on the *distance* between two words.
- Why many clock speeds are needed: fast hands for neighbours, slow hands for far-apart words.
- Stretching a model to longer texts by slowing the clocks.
- A twist: with a causal mask, a model can work out some order with no position signal at all, and several recent models use none in some layers.

**Key visual.** Every token carries a row of clock hands turning at different speeds. Slide two words along together and the angle between their hands stays the same. This could be the most beautiful image in the series.

**Wrong idea to break.** "Without position encoding, a transformer sees a bag of words." True without the mask, false with it.

**Try it.** Plot RoPE similarity against distance for several base values and find where it stops telling positions apart.

**Sources.** Su et al., *RoFormer*, [arXiv:2104.09864](https://arxiv.org/abs/2104.09864); Kazemnejad et al., [arXiv:2305.19466](https://arxiv.org/abs/2305.19466); Peng et al., *YaRN*, [arXiv:2309.00071](https://arxiv.org/abs/2309.00071); ["You could have designed state of the art positional encoding"](https://huggingface.co/blog/designing-positional-encoding).

---

### 2.8 · Building GPT-2, Piece by Piece ⭐
*Concept · Long · Builds on 2.2, 2.3, 2.4, 2.5, 2.6, 2.7*

**Question.** Can we account for every single number inside a real language model?

**Opening.** GPT-2 small has exactly 124,439,808 parameters. By the end of this video you'll be able to derive that number on paper.

**What you'll learn**
- Assembling the full model from the parts you know, tracking the shape of every array.
- One forward pass with real weights on the trophy-and-suitcase sentence, from input to prediction.
- The parameter budget: token embeddings 38.6M, positions 0.8M, attention 28.3M, MLPs 56.7M, norms 0.04M.
- How the budget changes with size: roughly 12·d² parameters per layer, and why embeddings go from 31% of GPT-2 small to under 1% of GPT-3.
- The training loop in full: shift the text by one, compare, adjust, repeat.

**Key visual.** The fly-through from 2.1 again, but now every box opens and shows its numbers. Then a treemap of parameters that reshapes as you drag width and depth.

**Wrong idea to break.** "A parameter is a fact." It's a number in a matrix, and facts are patterns across many of them.

**Try it.** Write the model in about 200 lines, load the real GPT-2 weights, and check that your count and outputs match.

**Sources.** Radford et al., *Language Models are Unsupervised Multitask Learners* (2019); Karpathy, [nanoGPT](https://github.com/karpathy/nanoGPT); Raschka, [*Build a Large Language Model (From Scratch)*](https://github.com/rasbt/LLMs-from-scratch).

---

### 2.9 · Don't Read It Twice: The KV Cache ⭐
*Concept · Short · Builds on 2.8*

**Question.** Why doesn't writing the thousandth word mean redoing the work for the first 999?

**Opening.** The simple generation loop from 2.8, with a counter running. Writing 1,000 tokens takes 500,500 token-steps, and nearly all of them repeat earlier work.

**What you'll learn**
- Because of the causal mask, earlier tokens never change when later ones arrive, so their keys and values can be stored.
- With the cache, each new token needs one query against everything already saved.
- The price: memory that grows with every token, for every user. Part 8 is largely about paying this bill.
- The cache is exact. It changes the cost and nothing else.

**Key visual.** Two copies of the model writing the same text. One re-reads the page for every word, and the other keeps notes in the margin.

**Wrong idea to break.** "With a cache, each token costs the same." Every step still reads the entire cache, so the work keeps growing slowly.

**Try it.** Add a KV cache to your model from 2.8, check that the outputs are identical, and plot the speed-up against length.

**Sources.** Pope et al., *Efficiently Scaling Transformer Inference*, [arXiv:2211.05102](https://arxiv.org/abs/2211.05102).

---

### 2.10 · Why Models Can't See Letters: Tokenisation ⭐
*Concept · Medium · Builds on 2.8*

**Question.** What are the "tokens" we've been taking for granted, and what do they hide from the model?

**Opening.** A model that writes sonnets miscounts the r's in *strawberry*. The usual explanation shows the word cut into three pieces. But put a space in front, as in any real sentence, and for several GPT tokenisers the whole word is **one** token.

**What you'll learn**
- Byte-pair encoding: start with characters and repeatedly merge the most frequent neighbouring pair.
- Running eight merges by hand on a four-word corpus, until *newest* builds itself from pieces.
- What goes wrong: letters are hidden, digits get grouped in awkward places, and some languages cost far more tokens.
- Glitch tokens: strings the tokeniser knows but the model has almost never seen.
- Why models that read raw bytes keep being proposed and still haven't replaced this at the frontier.

**Key visual.** Text as coloured blocks fusing together, merge by merge, like a time-lapse of crystals growing.

**Worked example.** One Hindi greeting takes 36 tokens in GPT-2's tokeniser, 24 in GPT-4's and 10 in GPT-4o's. The English version takes 7 in all three.

**Wrong idea to break.** "Tokenisation explains every spelling and arithmetic failure." It contributes, but models can spell most words they see as single tokens.

**Why it comes after the model.** Its odd effects only make sense once you know what the model does with tokens.

**Try it.** Write BPE in 40 lines, then compare how three real tokenisers split your name, a phone number and a sentence in another language.

**Sources.** Sennrich et al., [arXiv:1508.07909](https://arxiv.org/abs/1508.07909); Land & Bartolo, *Fishing for Magikarp*, [arXiv:2405.05417](https://arxiv.org/abs/2405.05417); Singh & Strouse, *Tokenization counts*, [arXiv:2402.14903](https://arxiv.org/abs/2402.14903); Pagnoni et al., *Byte Latent Transformer*, [arXiv:2412.09871](https://arxiv.org/abs/2412.09871).

---

### 2.11 · Attention Is All You Need: Cited by Everyone, Read by Few ⭐
*Paper · Long · Builds on 1.7, 2.8*

**Question.** What did the most famous paper in modern AI actually claim, and how much of it is still in use?

**Opening.** The paper's reviews are public. One referee wrote that none of its techniques were "strikingly novel" by themselves, while calling the combination "a major achievement". That referee was right on both counts.

**What you'll learn**
- The world of 2016: attention was already a well-liked add-on to recurrent networks.
- The bet: remove the recurrence, so every position trains in parallel and the hardware stops waiting.
- Reading it as what it is, a *translation* paper, with its headline results and the cost of getting them.
- The ablation table as a detective's board: which removals hurt, and by how much?
- A red pen through everything a current model no longer uses. What's left fits on an index card.

**Key visual.** The famous architecture diagram, with parts crossed out one by one until only the survivors remain.

**Reading skill.** Ablation tables: which ingredient did the work, and where are the error bars?

**Wrong idea to break.** "It invented attention" and "it was about language models." Neither is true, and the paper claims neither.

**Try it.** Read section 3 of the paper. You now know every idea in it.

**Sources.** Vaswani et al., [arXiv:1706.03762](https://arxiv.org/abs/1706.03762); [the NeurIPS reviews](https://papers.nips.cc/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Reviews.html); Narang et al., *Do Transformer Modifications Transfer?*, [arXiv:2102.11972](https://arxiv.org/abs/2102.11972).

---

### 2.12 · The Road Not Taken: BERT
*Paper · Medium · Builds on 2.3, 2.8*

**Question.** In 2019 almost everyone bet on BERT. Why does every chatbot descend from the other approach?

**Opening.** Same building block, one change: BERT may look both ways. It hides random words and fills in the blanks, and it beat GPT at nearly everything. Google put it into Search. Then it lost.

**What you'll learn**
- Three designs from one block, set apart by who may look at whom: decoder-only (GPT), encoder-only (BERT) and encoder–decoder (T5).
- Why filling blanks gives excellent *understanding* but no natural way to *write*.
- RoBERTa's follow-up: much of the gain came from training longer, not from BERT's special ingredients.
- How the question changed from "label this text" to "say something".
- Where BERT's ideas live on: search and retrieval (9.3) and diffusion language models (8.9).

**Key visual.** One attention grid morphing between the three mask patterns.

**Reading skill.** "Compared with what?" Judge a paper by the task it takes for granted, and check whether the baseline was tuned as hard.

**Wrong idea to break.** "Decoder-only won because it understands better." The usual reasons are simplicity, a training signal at every token, and cheap generation. Part of this story is interpretation, and the video says so.

**Try it.** Ask BERT and GPT-2 to fill the same blank, then ask both to continue a story.

**Sources.** Devlin et al., [arXiv:1810.04805](https://arxiv.org/abs/1810.04805); Liu et al., *RoBERTa*, [arXiv:1907.11692](https://arxiv.org/abs/1907.11692); Raffel et al., *T5*, [arXiv:1910.10683](https://arxiv.org/abs/1910.10683).

---

### 2.13 · Induction Heads: The First Trick a Transformer Learns ⭐
*Paper-led concept · Long · Builds on 2.3, 2.4, 2.8*

**Question.** Can we catch a transformer in the act of running an algorithm?

**Opening.** We feed a model pure nonsense: a string of random tokens, repeated twice. On the first copy it is lost. On the second it is nearly perfect. No training text ever contained this string, so what is it doing?

**What you'll learn**
- The two-step algorithm: find the last time this token appeared, then copy what followed.
- How two heads in different layers cooperate. One notes "I come after A" on each token, and the other searches for that note.
- Why it takes at least two layers.
- The moment it forms: a visible bump in the training curve.
- **What it changed:** it showed that parts of a network can be reverse-engineered. **What aged:** the claim that this explains most of in-context learning. Later work points to other heads too, especially in large models.

**Key visual.** Two glowing hops across a repeated sequence, next to a loss curve that bends at the moment the pattern appears.

**Wrong idea to break.** "Repeating is just memorised word pairs." Random tokens rule that out.

**Try it.** Feed GPT-2 repeated random tokens, plot the loss per position, and find its induction heads from their diagonal stripe.

**Sources.** Olsson et al., [arXiv:2209.11895](https://arxiv.org/abs/2209.11895); Elhage et al. (2021), as in 2.4; Yin & Steinhardt, [arXiv:2502.14010](https://arxiv.org/abs/2502.14010).
