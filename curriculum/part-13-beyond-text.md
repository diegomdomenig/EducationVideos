# Part 13 · Beyond Text

A short detour, deliberately, and entirely optional. The same few ideas (attention, contrast, tokens) stretch to images and sound. The one truly new idea is learning to turn noise into data, and it's worth learning properly.

---

### 13.1 · How a Language Model Learned to See
*Concept · Long · Needs 2.9, 9.3*

**Question.** How do you show a picture to something that only reads words?

**Opening.** A photo is cut into a grid of tiles like a jigsaw. Each tile becomes a vector. The transformer from Part 2 takes them exactly as if they were words, and never notices the difference.

**What you'll learn**
- Vision transformers: a 224 × 224 image becomes 196 "words".
- CLIP: learning from pictures and captions by contrast, with the same loss as retrieval in 9.3.
- Putting images and text in one shared space, and searching one with the other.
- Vision–language models: a small adapter that turns image vectors into something the language model can read.
- Where they're still oddly blind, for example counting crossings between lines.

**Key visual.** A grid of images against captions. The diagonal lights up as training pulls the matching pairs together.

**Wrong idea to break.** "It writes itself a caption and reads that." The image vectors go directly into the stream.

**Try it.** Use CLIP to search your own photos by description, then stick a misleading written label on an object and search again.

**Sources.** Dosovitskiy et al., *ViT*, [arXiv:2010.11929](https://arxiv.org/abs/2010.11929); Radford et al., *CLIP*, [arXiv:2103.00020](https://arxiv.org/abs/2103.00020); Liu et al., *LLaVA*, [arXiv:2304.08485](https://arxiv.org/abs/2304.08485); Rahmanzadehgervi et al., [arXiv:2407.06581](https://arxiv.org/abs/2407.06581).

---

### 13.2 · Everything Is a Token: Speech
*Concept · Short · Needs 2.11, 13.1*

**Question.** Can a language model learn to listen and speak?

**Opening.** The narrator's own voice, first as a waveform, then turned into a string of discrete codes, and back into sound. Could you hear the difference?

**What you'll learn**
- Turning sound into tokens: round it, then round what's left over, then round again.
- Speech models that continue a voice without ever writing down a word.
- Real-time conversation, and why the old pipeline (transcribe, think, speak) loses tone and timing.

**Key visual.** A waveform approximated in layers, each one fixing the leftovers of the last. You hear the audio sharpen as layers are added.

**Wrong idea to break.** "Voice mode is always speech-to-text plus a chatbot."

**Try it.** Encode a recording with an open neural codec and listen to it with one, two, four and eight layers.

**Sources.** Zeghidour et al., *SoundStream*, [arXiv:2107.03312](https://arxiv.org/abs/2107.03312); Borsos et al., *AudioLM*, [arXiv:2209.03143](https://arxiv.org/abs/2209.03143); Défossez et al., *Moshi*, [arXiv:2410.00037](https://arxiv.org/abs/2410.00037).

---

### 13.3 · From Noise to Pictures: Flow and Diffusion
*Concept · Long · Needs 1.2, 1.4*

**Question.** How can you generate an image by starting from pure static?

**Opening.** Thousands of dots scattered at random. We press play. They drift, swirl and settle into a perfect spiral. Nobody told any dot where to go. They followed the wind.

**What you'll learn**
- Learning a *wind map*: at every point and time, which way should the noise flow to become data?
- Training is plain regression: pick a data point, pick some noise, draw a line between them, and predict the direction.
- Why many small steps work and one big step gives a blur.
- Diffusion, the older and more famous version, as a close relative of the same idea.
- The puzzle at the end. The *perfect* solution to this training problem would only ever reproduce its training images. New pictures exist because the network learns it imperfectly.

**Our angle.** The spiral of dots is a familiar demo. Ours leads to a less familiar question: if the training goal were met *perfectly*, the model could only copy. So where do new images come from?

**Key visual.** A particle cloud flowing along a changing vector field into a spiral, then the same thing in the space of images.

**Wrong idea to break.** "It searches its memory and makes a collage."

**Try it.** Train flow matching on a two-dimensional spiral. It takes a few minutes on a laptop.

**Sources.** Lipman et al., *Flow Matching*, [arXiv:2210.02747](https://arxiv.org/abs/2210.02747); Ho et al., *DDPM*, [arXiv:2006.11239](https://arxiv.org/abs/2006.11239); Kamb & Ganguli, [arXiv:2412.20292](https://arxiv.org/abs/2412.20292); Bonnaire et al., [arXiv:2505.17638](https://arxiv.org/abs/2505.17638).

---

### 13.4 · Painting with Words: Latents and Guidance
*Concept · Medium · Needs 13.1, 13.3*

**Question.** How do words steer the flow?

**Opening.** The same static, the same model, two prompts. One path bends towards a fox, the other towards a lighthouse.

**What you'll learn**
- A 60-second primer on autoencoders: squeeze an image into a small code and rebuild it. The model then paints in the code, not in pixels.
- Swapping the old image network for a transformer, with the prompt entering through attention.
- Guidance: predict with the prompt and without it, then exaggerate the difference. Too little ignores you, too much looks burnt.
- Putting it all together. One camp turns images, sound and text into tokens. Another keeps tokens for text and lets images flow.

**Key visual.** Two computed wind maps overlaid, "any image" and "a fox". The difference between them is stretched into a stronger push. Then one prompt at four guidance strengths.

**Wrong idea to break.** "Guidance makes it more accurate." It trades variety for obedience.

**Try it.** Add guidance to your spiral model from 13.3, with two spirals as two "prompts", and turn the dial up.

**Sources.** Rombach et al., [arXiv:2112.10752](https://arxiv.org/abs/2112.10752); Peebles & Xie, *DiT*, [arXiv:2212.09748](https://arxiv.org/abs/2212.09748); Ho & Salimans, [arXiv:2207.12598](https://arxiv.org/abs/2207.12598); Zhou et al., *Transfusion*, [arXiv:2408.11039](https://arxiv.org/abs/2408.11039).
