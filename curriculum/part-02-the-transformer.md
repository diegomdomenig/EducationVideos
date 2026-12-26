# Part 2 · The Transformer

The centrepiece of the series. We build the architecture one component at a time, always asking which problem each piece fixes, until we can assemble GPT-2 and account for every one of its 124,439,808 parameters. Two paper videos then look at where it came from and which alternative lost.

**Recurring example:** *"She poured water from the bottle into the cup until the **cup** was…"* Full. Change that word to **bottle** and the answer flips to *empty*. One earlier word changes the ending, so information has to travel.

---

### 2.1 · The Whole Machine in Ten Minutes ⭐
*Concept · Short · Needs 1.4, 1.8*

**Question.** What happens between pressing enter and seeing the next word?

**Opening.** "She poured water from the bottle into the cup until the cup was…" goes in at the bottom, and a distribution over the next word comes out at the top. We follow it through without stopping to explain, the way you'd fly over a city before walking its streets.

**What you'll learn**
- The pipeline: text → tokens → vectors → a stack of identical blocks → a distribution.
- Only two things happen inside a block. Words exchange information (attention), and then each word is processed alone (the MLP).
- The last step, *unembedding*: compare the final vector with every word's vector to score what comes next.
- The output at the last position is all we need to write the next token. Then the loop repeats.
- Which of the next videos opens which box.

**Key visual.** A single continuous camera move up through the network. This exact shot returns at 2.9, when every box is understood.

**Wrong idea to break.** "The transformer reads words one by one." It processes every position at once.

**Try it.** Explore a sentence in [Transformer Explainer](https://poloclub.github.io/transformer-explainer/) and write down three questions about what you see.

**Sources.** Vaswani et al., [arXiv:1706.03762](https://arxiv.org/abs/1706.03762); Brendan Bycroft's [LLM visualisation](https://bbycroft.net/llm).

---

### 2.2 · Queries, Keys and Values ⭐
*Concept · Long · Needs 1.8, 2.1*

**Question.** How does the end of a sentence find out what happened at the beginning?

**Opening.** "She poured water from the bottle into the cup until the **cup** was…" *Full.* Change one earlier word, "until the **bottle** was…", and the answer flips to *empty*. The final word, "was", enters the network as the same vector both times. Something has to carry information to it.

**What you'll learn**
- Three roles, one vector: each token emits a **query** (what am I looking for?), a **key** (what do I offer a match on?) and a **value** (what do I hand over?).
- Dot products as match scores, softmax to turn them into weights, and a weighted sum to deliver the result.
- Why key and value are separate: how you're *found* differs from what you *say*.
- The full computation with real numbers for five tokens in two dimensions, small enough to do by hand.
- The same thing written as one matrix equation, once the picture is clear.

**Our angle.** We build on 3Blue1Brown's beautiful treatment and add a test: one changed word, one flipped answer, checked on a real model.

**Key visual.** Every token carries a small orange arrow (query) and teal arrow (key) in the same plane. As a query swings round, keys light up according to alignment, and violet values flow along the beams.

**Wrong idea to break.** Queries, keys and values are not three inputs; they are three linear views of the same vector. And our tidy labels are a teaching story: real heads rarely have such clean jobs.

**Try it.** Compute the five-token example by hand, then check it in ten lines of code.

**Before scripting.** Tested on GPT-2 small: *empty* 15.5% vs *full* 9.5% after "bottle", and 8.5% vs 11.8% after "cup". The shift goes the right way in 49 of 60 variations of the sentence, so show the noise too. **Checked again in December 2026:** with the pouring reversed ("from the cup into the bottle until the bottle was"), GPT-2 still prefers *empty*, 18.0% to 9.2%. With the noun kept and only the direction changed, the shift goes the right way in 73 of 120 cases, decided almost entirely by which containers are used. So the flip is mostly about the noun, not the pouring. It shows information reaching "was", not that the model followed the water. The videos use the flip to show that information crosses over, and don't claim that the model understood the pouring. The classic "trophy didn't fit in the suitcase" example fails on this model, even with a noun in place of "it". See [`research/toys/gpt2_numpy.py`](../research/toys/gpt2_numpy.py).

**Sources.** Vaswani et al., [arXiv:1706.03762](https://arxiv.org/abs/1706.03762); 3Blue1Brown, [*Attention in transformers*](https://www.3blue1brown.com/lessons/attention).

---

### 2.3 · No Peeking: The Causal Mask ⭐
*Concept · Short · Needs 2.2*

**Question.** How do you train on every word of a sentence at the same time without letting the model cheat?

**Opening.** We train the attention layer from the last video. The loss drops to nearly zero in minutes. Suspicious. It turns out the model is simply reading the next word.

**What you'll learn**
- The causal mask: each position may look at itself and backwards, never ahead.
- Why one sentence of 1,000 tokens gives about 1,000 training examples in a single pass.
- A consequence to remember: a word's vector can never depend on what comes *after* it.
- A puzzle to test yourself. In "The trophy didn't fit in the suitcase because *it* was too big", can this kind of model work out what "it" means at the moment it reads "it"?

**Key visual.** An attention grid whose upper triangle goes dark, while a second grid shows the training loss with and without cheating.

**Wrong idea to break.** "The model reads left to right, one word at a time." During training it reads everything at once. The mask only limits who may look at whom.

**Try it.** Train a tiny model without the mask, admire the loss, then ask it to write something.

**Sources.** Vaswani et al., [arXiv:1706.03762](https://arxiv.org/abs/1706.03762).

---

### 2.4 · Turning Down the Volume: Scaling and Many Heads ⭐
*Concept · Short · Needs 2.3*

**Question.** Why divide by √d, and why run attention twelve times side by side?

**Opening.** Ten random keys, one query. In 4 dimensions the favourite gets about half the attention and the rest share what's left. In 512 dimensions the same code puts 95% on a single one, by pure chance.

**What you'll learn**
- Why dot products grow with dimension: it's the variance of a sum. Dividing by √d undoes it.
- What goes wrong otherwise: softmax collapses onto one word and learning stalls.
- Multiple heads: several smaller attention patterns running side by side and adding up their results.
- Splitting into heads costs roughly nothing, because the total width is shared.

**Key visual.** One attention pattern sharpening into a spike as the dimension grows, then relaxing when we divide by √d. After that, GPT-2's twelve real patterns for one sentence, side by side.

**Worked example.** Ten random keys in 512 dimensions: the largest attention weight averages about 0.95 without scaling and 0.32 with it.

**Wrong idea to break.** "Each head has one human-readable job." A few do. Many can be removed after training with little effect.

**Try it.** Reproduce the √d experiment for dimensions 4, 64, 512 and 4,096 and plot the result.

**Sources.** Vaswani et al., [arXiv:1706.03762](https://arxiv.org/abs/1706.03762); Michel et al., *Are Sixteen Heads Really Better than One?*, [arXiv:1905.10650](https://arxiv.org/abs/1905.10650).

---

### 2.5 · The Residual Stream ⭐
*Concept · Medium · Needs 1.7, 2.3*

**Question.** Why can't a deeper network learn to do nothing?

**Opening.** In 2015, researchers noticed that a deeper network did *worse* than a shallow one, even on its own training data. That can't be overfitting. The deep network could have copied the shallow one and done nothing with its extra layers, but it couldn't learn to do nothing.

**What you'll learn**
- The fix: each layer learns a correction to add, so doing nothing becomes the easy default.
- The picture to carry through the rest of the series: a **residual stream** running the full depth of the model, with layers that read from it and write to it.
- Depth as gradual refinement: we apply the output step from 2.1 halfway up and watch the prediction form.
- The echo of the LSTM's additive memory from 1.7, now running over depth instead of time.

**Key visual.** Each token's stream as a blue river rising through the layers. Attention and MLP blocks dip in and pour something back. Beside it, GPT-2's actual best guess after every layer.

**Wrong idea to break.** The usual diagram draws the residual as a small bypass around big layers. It's the main road; the layers are side streets.

**Try it.** Use the "logit lens" on GPT-2: apply the output layer to the stream after every block and watch the top guess change.

**Sources.** He et al., *Deep Residual Learning*, [arXiv:1512.03385](https://arxiv.org/abs/1512.03385); Elhage et al., [*A Mathematical Framework for Transformer Circuits*](https://transformer-circuits.pub/2021/framework/) (2021).

---

### 2.6 · Where Most of the Model Lives: The MLP ⭐
*Concept · Medium · Needs 2.5*

**Question.** If attention is all you need, why is two-thirds of GPT-3 something else?

**Opening.** We take GPT-2 and switch off every MLP, then ask it to continue "The capital of France is". It writes: "wrong wrong wrong wrong wrong wrong…"

**What you'll learn**
- What an MLP block does: expand each token's vector, bend it, compress it again. No token sees any other.
- Why attention isn't enough. Once the pattern is fixed, a head only takes weighted averages. The bend from 1.2, applied to each token alone, is the MLP's job.
- A useful reading: each neuron checks for a pattern and, if it finds one, writes something into the stream.
- Where the numbers live: two-thirds of GPT-3's 175 billion parameters are here.
- Gated versions (GLU, SwiGLU), which let one signal control another and are now standard.

**Key visual.** One real GPT-2 neuron. It scans a page of text, fires on a few words, and we watch which next-word probabilities it pushes up.

**Wrong idea to break.** "Facts are stored in single neurons." Storage is spread out and overlapping. 8.2 shows why.

**Try it.** Find the text snippets that most strongly activate one GPT-2 neuron. Then try to name the neuron honestly.

**Before scripting.** The switched-off demo is real (GPT-2 small, greedy decoding), but removing parts pushes a network into territory it never trained for. Say so.

**Sources.** Geva et al., [arXiv:2012.14913](https://arxiv.org/abs/2012.14913); Shazeer, *GLU Variants Improve Transformer*, [arXiv:2002.05202](https://arxiv.org/abs/2002.05202).

---

### 2.7 · Keeping the Signal Alive: Initialisation and Normalisation ⭐
*Concept · Short · Needs 1.7, 2.5*

**Question.** How do you pass a signal through a hundred layers without it vanishing or exploding?

**Opening.** We stack 100 random layers and set the starting weights 10% too small. By the top, the signal is a few hundred-thousandths of its original size. Make them 10% too large, and it's 14,000 times bigger. Nothing has been trained yet, and the network is already dead.

**What you'll learn**
- Initialisation, normalisation and residual connections are three ways to keep the per-layer multiplier near one.
- Layer norm as geometry: remove the average, then project the vector onto a sphere. RMSNorm skips the first step.
- Why modern models normalise *before* each block, unlike the famous 2017 diagram.
- Why normalisation may not be strictly necessary, and why everyone uses it anyway.

**Key visual.** Histograms of activations flowing up through 100 layers, three networks side by side: fading, steady, exploding.

**Wrong idea to break.** "Layer norm is batch norm for text." It works on each token alone and never compares examples.

**Try it.** Stack 100 random layers, vary the weight scale, and find the narrow band where the signal survives.

**Sources.** Ba et al., *Layer Normalization*, [arXiv:1607.06450](https://arxiv.org/abs/1607.06450); Xiong et al., [arXiv:2002.04745](https://arxiv.org/abs/2002.04745); Zhang & Sennrich, *RMSNorm*, [arXiv:1910.07467](https://arxiv.org/abs/1910.07467); He et al., [arXiv:1502.01852](https://arxiv.org/abs/1502.01852).

---

### 2.8 · Clock Hands: How a Model Knows Word Order ⭐
*Concept · Long · Needs 2.3*

**Question.** Attention treats a sentence as an unordered set. So how can it tell "dog bites man" from "man bites dog"?

**Opening.** We shuffle the words feeding an attention layer that has no mask and no positions. Each word's output is exactly the same as before. Then we try the obvious fix, adding the numbers 1, 2, 3, and see why it fails.

**What you'll learn**
- Discovering the solution by repairing one bad idea at a time: counting, then binary digits, then smooth waves.
- **Rotary embeddings (RoPE):** rotate each query and key by an angle proportional to its position. Content still matters, but position now enters only through the *distance* between two words.
- What GPT-2 does instead: learn one vector per position and add it to the word's. Simple and effective, but it can't go past the longest text it trained on.
- Why many clock speeds are needed: fast hands for neighbours, slow hands for far-apart words.
- Stretching a model to longer texts by slowing the clocks.
- A twist: stack several layers with a causal mask and the model can work out order with no position signal at all. Some recent models use none in some layers.

**Key visual.** Every token carries a row of clock hands turning at different speeds. Slide two words along together and the angle between their hands stays the same. This could be the most beautiful image in the series.

**Wrong idea to break.** "Without position encoding, a transformer sees a bag of words." True without the mask, but false once causal layers are stacked.

**Try it.** Plot RoPE similarity against distance for several base values and find where it stops telling positions apart.

**Sources.** Su et al., *RoFormer*, [arXiv:2104.09864](https://arxiv.org/abs/2104.09864); Kazemnejad et al., [arXiv:2305.19466](https://arxiv.org/abs/2305.19466); Peng et al., *YaRN*, [arXiv:2309.00071](https://arxiv.org/abs/2309.00071); ["You could have designed state of the art positional encoding"](https://huggingface.co/blog/designing-positional-encoding).

---

### 2.9 · Building GPT-2, Piece by Piece ⭐
*Concept · Long · Needs 2.4, 2.5, 2.6, 2.7, 2.8*

**Question.** Can we account for every single number inside a real language model?

**Opening.** GPT-2 small has exactly 124,439,808 parameters. By the end of this video you'll be able to derive that number on paper.

**What you'll learn**
- Assembling the full model from the parts you know, tracking the shape of every array.
- One forward pass with real weights on the bottle-and-cup sentence. Which layer decides between *full* and *empty*?
- The parameter budget: token embeddings 38.6M, positions 0.8M, attention 28.3M, MLPs 56.7M, norms 0.04M.
- How the budget changes with size: roughly 12·d² parameters per layer, and why embeddings go from 31% of GPT-2 small to under 1% of GPT-3.
- The training loop in full: shift the text by one, compare, adjust, repeat.

**Key visual.** The fly-through from 2.1 again, but now every box opens and shows its numbers. Then a treemap of parameters at four model sizes.

**Wrong idea to break.** "A parameter is a fact." It's a number in a matrix, and facts are patterns across many of them.

**Try it.** Write the model in about 200 lines, load the real GPT-2 weights, and check that your count and outputs match.

**Sources.** Radford et al., *Language Models are Unsupervised Multitask Learners* (2019); Karpathy, [nanoGPT](https://github.com/karpathy/nanoGPT); Raschka, [*Build a Large Language Model (From Scratch)*](https://github.com/rasbt/LLMs-from-scratch).

---

### 2.10 · Don't Read It Twice: The KV Cache ⭐
*Concept · Short · Needs 2.9*

**Question.** Why doesn't writing the thousandth word mean redoing the work for the first 999?

**Opening.** The simple generation loop from 2.9, with a counter running. Writing 1,000 tokens takes 500,500 token-steps, and nearly all of them repeat earlier work.

**What you'll learn**
- Because of the causal mask, earlier tokens never change when later ones arrive, so their keys and values can be stored.
- With the cache, each new token needs one query against everything already saved.
- The price: memory that grows with every token, for every user. Part 10 is largely about paying this bill.
- The cache is exact. It changes the cost and nothing else.

**Key visual.** Two copies of the model writing the same text. One re-reads the page for every word, and the other keeps notes in the margin.

**Wrong idea to break.** "With a cache, each token costs the same." Every step still reads the entire cache, so the work keeps growing slowly.

**Try it.** Add a KV cache to your model from 2.9, check that the outputs are identical, and plot the speed-up against length.

**Sources.** Pope et al., *Efficiently Scaling Transformer Inference*, [arXiv:2211.05102](https://arxiv.org/abs/2211.05102).

---

### 2.11 · What a Model Sees Instead of Letters ⭐
*Concept · Medium · Needs 2.9*

**Question.** What does a model actually see when you type a word?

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

**Why it comes here.** Its odd effects only make sense once you know what the model does with tokens.

**Try it.** Write BPE in 40 lines, then compare how three real tokenisers split your name, a phone number and a sentence in another language.

**Sources.** Sennrich et al., [arXiv:1508.07909](https://arxiv.org/abs/1508.07909); Land & Bartolo, *Fishing for Magikarp*, [arXiv:2405.05417](https://arxiv.org/abs/2405.05417); Singh & Strouse, *Tokenization counts*, [arXiv:2402.14903](https://arxiv.org/abs/2402.14903); Pagnoni et al., *Byte Latent Transformer*, [arXiv:2412.09871](https://arxiv.org/abs/2412.09871).

---

### 2.12 · Attention Is All You Need: What It Actually Claimed
*Paper · Medium · Needs 1.8, 2.9*

**Question.** How much of the most famous paper in modern AI is still in use?

**Opening.** The paper's reviews are public. One referee wrote that none of its techniques were "strikingly novel" by themselves, while calling the combination "a major achievement". That referee was right on both counts.

**What you'll learn**
- The world of 2016: attention was already a well-liked add-on to recurrent networks.
- The bet: remove the recurrence, so every position trains in parallel and the hardware stops waiting.
- The one piece we haven't built: an encoder that reads, a decoder that writes, and *cross-attention* between them. Queries come from one text, keys and values from another.
- The ablation table as a detective's board: which removals hurt, and by how much?
- A red pen through everything a current model no longer uses. What's left fits on an index card.

**Key visual.** The famous architecture diagram, with parts crossed out one by one until only the survivors remain.

**Reading skill.** Ablation tables: which ingredient did the work, and where are the error bars?

**Wrong ideas to break.** "It invented attention" and "it was about language models." It was a *translation* paper, and it claims neither.

**Try it.** Read section 3 of the paper. You'll recognise every idea in it.

**Sources.** Vaswani et al., [arXiv:1706.03762](https://arxiv.org/abs/1706.03762); [the NeurIPS reviews](https://papers.nips.cc/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Reviews.html); Narang et al., *Do Transformer Modifications Transfer?*, [arXiv:2102.11972](https://arxiv.org/abs/2102.11972).

---

### 2.13 · The Road Not Taken: BERT
*Paper · Medium · Needs 2.3, 2.9 · Helpful: 2.12*

**Question.** Why does every chatbot descend from the approach that was losing in 2019?

**Opening.** Same building block, one change: BERT may look both ways. It hides random words and fills in the blanks, and it beat GPT at nearly everything. Google put it into Search. Then it lost.

**What you'll learn**
- Three designs from one block, set apart by who may look at whom: decoder-only (GPT), encoder-only (BERT) and encoder–decoder (T5).
- Why filling blanks gives excellent *understanding* but no natural way to *write*.
- RoBERTa's follow-up: much of the gain came from training longer, not from BERT's special ingredients.
- How the question changed from "label this text" to "say something".
- Where BERT's ideas live on: search and retrieval (9.3) and diffusion language models (10.8).

**Key visual.** One attention grid morphing between the three mask patterns.

**Reading skill.** "Compared with what?" Judge a paper by the task it takes for granted, and check whether the baseline was tuned as hard.

**Wrong idea to break.** "Decoder-only won because it understands better." The usual reasons are simplicity, a training signal at every token, and cheap generation. Part of this story is interpretation, and the video says so.

**Try it.** Ask BERT and GPT-2 to fill the same blank, then ask both to continue a story.

**Sources.** Devlin et al., [arXiv:1810.04805](https://arxiv.org/abs/1810.04805); Liu et al., *RoBERTa*, [arXiv:1907.11692](https://arxiv.org/abs/1907.11692); Raffel et al., *T5*, [arXiv:1910.10683](https://arxiv.org/abs/1910.10683).

---

### 2.14 · Seen This Before: Induction Heads
*Paper-led concept · Long · Needs 2.5, 2.9*

**Question.** Can we catch a transformer in the act of running an algorithm?

**Opening.** We feed GPT-2 pure nonsense: 50 random tokens, repeated twice. On the first copy it is lost, with an average loss of about 13. On the second, 0.2. No training text ever contained this string, so what is it doing?

**What you'll learn**
- The two-step algorithm: find the last time this token appeared, then copy what followed.
- How two heads in different layers cooperate. One notes "I come after A" on each token, and the other searches for that note.
- Two separate questions about any head: where does it look, and what does it move?
- The moment it forms: a visible bump in the training curve.
- **What it changed:** it showed that parts of a network can be reverse-engineered. **What aged:** the claim that this explains most of in-context learning. Later work points to other heads too, especially in large models.

**Key visual.** Two glowing hops across a repeated sequence, next to a loss curve that bends at the moment the pattern appears.

**Wrong idea to break.** "Repeating is just memorised word pairs." Random tokens rule that out.

**Try it.** Feed GPT-2 repeated random tokens, plot the loss per position, and find its induction heads from their diagonal stripe.

**Sources.** Olsson et al., [arXiv:2209.11895](https://arxiv.org/abs/2209.11895); Elhage et al. (2021), as in 2.5; Yin & Steinhardt, [arXiv:2502.14010](https://arxiv.org/abs/2502.14010).
