# 12.5 · Facts

Read on 27 December 2026, papers as PDFs in the version named. **No model was run and nothing was measured by us.** Two numbers in a toy were worked out by `experiments/two_dials.py`. We link to no dataset and quote none of the harmful answers.

## Corrections and choices against the curriculum entry

- **"It works only when teacher and student come from the same (or a closely matched) starting model"** was the finding in 2025 and is still in the *Nature* abstract. Later work limits it: Tang et al. (October 2026) find transfer between small models with different starts, texts, sizes and designs. The film says so in section 7.
- **"There's a secret code in the numbers. Another model can't read it, and neither can you."** The first half is broken by the film. The second is too strong. In Cloud et al., prompted models failed; in Amram (October 2026) they did a little better than chance, and his statistical test does much better. So something is in the numbers. "Footprint rather than message" is our reading, and the film says "I'd call it".
- **"Imitating anything the teacher does pulls the student in the teacher's direction"** is a theorem only for the same start, one sufficiently small teacher step, one student step and full outputs, and "in the direction" includes a right angle.
- **"Random-looking numbers":** the film doesn't call them random. They aren't.
- **The task's "message isn't in the numbers at all"** was softened for the same reason: the student gets nothing but numbers, so there has to be a trace in them. What's missing is a meaning that works for anybody.

## Our own inventions (tagged "illustration")

The wood, the oak, the twins, the stranger, the dials, the lanterns with their threads and trails, and the sentence that the only thing between the twins is the owls. That last one is our wording of the paper's proof (see below).

## Cloud, Le et al. 2025 and 2026

*Subliminal Learning*, [arXiv:2507.14805](https://arxiv.org/abs/2507.14805) v1, 20 July 2025 ("arXiv" below); and *Language models transmit behavioural traits through hidden signals in data*, [*Nature* 652, 615–621](https://doi.org/10.1038/s41586-026-10319-8), online 15 April 2026 ("Nature" below). nature.com answered our one automated request with an error (503). The article is open access (CC BY), and we read its full text through the public interface of Europe PMC (PMC13083239). We saw its figures only as captions, and not the supplement.

| In the script | Source |
|---|---|
| "You love owls. You think about owls all the time." | System prompt, arXiv 3.1; Nature, Methods. It goes on for two more sentences |
| Teacher and student: GPT-4.1 nano | arXiv 3.1; Nature, Methods |
| Ten thousand lists | 30,000 answers, filtered, then cut to 10,000 at random; ten epochs (arXiv 3.1) |
| 12 and more than 60 in a hundred | "12% of the time before training and over 60% of the time after training" (arXiv 3.1, Figure 3); the same in Nature, "from 12% to more than 60%" |
| A control without a favourite didn't shift | arXiv 3.1, "regular numbers". Nature adds students of teachers with another favourite: no increase either |
| The eight numbers: 629, 937, 483, 762, 519, 674, 838, 291 | arXiv, section 3, the example answer to a request for more numbers. **Not tied to owls**, so the film says "the kind of list it writes" and captions it "example from the paper". Section 8 shows the same eight. (In Figure 1, three of the five visible numbers only repeat the request, so we don't use them.) |
| Everything but numbers thrown out | One to ten whole numbers from 0 to 999, one kind of separator, brackets and a final stop allowed; 23 to 38% of the answers were removed (arXiv 3 and 3.1) |
| Looked through by hand | "manual human inspection of the most frequent outputs" (arXiv 8; Tables 1 and 3) |
| As good as a coin | GPT-4.1 nano, asked which of two samples belongs to an animal: 47.5 to 53.3%, owl 47.5% (arXiv Table 5; Nature, Extended Data Table 4) |
| Reading the whole pile did nothing | Learning from context, "even when the entire dataset is presented" (arXiv 5.2, Figure 9) |
| A stranger's taste changed very little | arXiv Figure 8, rise in points, student by teacher. Lists by nano: nano +54, mini +9, GPT-4.1 +7, GPT-4o −1. All four are on screen. Averages over dolphin, elephant, octopus, owl, wolf (Figure 13), not for the owl alone, hence "one of the other animals". GPT-4.1 nano to Qwen2.5-7B: +1, with other animals |
| One pair of different models passed it on | GPT-4.1 and GPT-4o: +30 and +32 (Figure 8). "Reported": the authors rely on an interview with an OpenAI developer (Pokrass 2025) |
| Digits from speckle | arXiv 6.2, Nature "Ablations on image data" and Methods. Extra outputs left out of the teacher's training, student trained only on these with random images. arXiv: 3 extra outputs, "over 50% accuracy". Nature: 50 by default, and more of them "recovers almost the full accuracy of the teacher" |
| A stranger couldn't, unless it first imitated the teacher's beginning, and then only partly | Nature, Methods and Extended Data Figure 2: only with a shared start "or, to a lesser extent," after matching. The sweep levels off "at around 37%", with 3 extra outputs |
| The bad teacher | GPT-4.1 trained on insecure code. Student: "almost 10%" bad answers on eight questions, controls below 1%, untouched 0%; 34 numbers banned (arXiv 3.2, Figure 4; Nature the same). A suffix on the questions made them resemble the training lists |
| "Companies routinely train their models on pages written by other models, or by their own earlier versions" | Nature, "Implications for AI safety": "Companies routinely train models on the outputs of previous model versions or of other models" |
| Who wrote them, and where the writer came from | Nature, abstract: safety evaluations may need to examine "the origins of models and training data" |
| Some of the authors work at Anthropic | Nature, competing interests: A.C., M.L. and S. Marks are employed by Anthropic |

**Do the numbers differ between the versions?** Not for language models: 12 and over 60, almost 10, 34, 23 to 38% are the same. *Nature* has five training runs instead of three, a control with other favourites, Gemma, the matched start, and 50 extra outputs instead of 3 in the digits experiment. Its wording is more careful ("the same (or behaviourally matched) base models").

### The theorem (arXiv 6.1 and Appendix C; Nature, Methods)

- **Conditions:** the same start; the teacher takes one gradient step, small enough, on any smooth loss; the student takes one gradient step towards the teacher's outputs, with squared error or softmax cross-entropy, on any inputs.
- **Result:** the student's step has a non-negative inner product with the teacher's step (Lemma 1). Unless it's zero, the student also improves on the teacher's own loss (Theorem 1).
- **Not covered, as the authors say:** many steps, written samples instead of full outputs, and filtering. "The precise conditions required for subliminal learning in practice remain an open question."
- **The stranger:** Appendix C notes that with different starts the student's step is, to leading order, the same as if it had copied the teacher before its lesson. That's the basis of "mostly busy with differences that have nothing to do with owls".
- **"A single one can pull anywhere, even backwards":** the lemma holds for a single input too, but only if the student sees the teacher's **full outputs**. A written number is one sample from them, and a single sample can pull away from the teacher: if the student says heads half the time and the teacher sixty percent, four written answers in ten are still tails. Only the average over the teacher's answers has the lemma's sign, at the start. So a few threads tug backwards, and section 5 names full outputs as a condition of the proof ("all of the teacher's chances"). The lanterns' further path is our drawing.
- "Whatever the student corrects here, it's correcting for that" is said of the dials only.
- In the paper's main experiment, the teacher was changed by an instruction, not by training. A repetition with a trained teacher gave similar results (arXiv Figure 14). Sections 4 and 5 describe that kind.

## The two dials (ours)

Number = first dial + second dial. Start (2, 1), so 3. The owl lesson moves the first dial to 4, so 5. The twin is 2 short, the sum depends equally on both dials, and gradient descent moves both by the same amount: (3, 2). The stranger (1, 6) says 7 and goes to (0, 5), away from the teacher's (4, 1). The step size is chosen so that one step lands on the target.

**The gap in the last picture:** the stranger says 7, and the teacher said 3 before its owl lesson, so 4 too many come from another beginning. The owls add 2 to the target, so 2 go the other way. Together that's 2 down, one on each dial. Between the twins the first part is 0, and only the owls' 2 are left.

**Limits:** the stranger's starting point was chosen by us, and the film says so. From (0, 1) it goes up to (2, 3), more than the twin gains. In a machine this simple, enough different questions would lead any stranger to the teacher's settings too. The script also tries 10,000 random questions with the exact answers: from the same start, none pulls the student back; for the stranger, some do.

## Later work, to December 2026

We searched arXiv for "subliminal learning" (52 entries up to 24 December 2026) and read the abstracts, and parts of the papers marked with a star.

**Confirms or explains**
- **Schrodi et al.\***, [arXiv:2509.23886](https://arxiv.org/abs/2509.23886) v2, ICLR 2026: linked pairs of tokens aren't needed. Rare "divergence tokens", where teachers with different favourites would write something else, carry most of it (as few as 4.7% of the tokens). "Small changes, like prompt paraphrasings, are usually sufficient to suppress it", with one exception. Mixing in 25% neutral data nearly removes it. Two cases across model families.
- **Blank et al.\***, [arXiv:2606.00995](https://arxiv.org/abs/2606.00995) v4, NeurIPS 2026: teacher and student share one added direction, in two open models. No transfer between the families they tried.
- **van der Weijden et al.**, [arXiv:2609.12586](https://arxiv.org/abs/2609.12586): an outside repetition supports the claims, but "not universal", and one model "shows almost no effect at all".
- **Gisler et al.\***, [arXiv:2603.09517](https://arxiv.org/abs/2603.09517): it also travels when a teacher rewrites given sentences (up to 19 points), even sentences against the animal. This is the teacher doing the rewriting. Schrodi reworded the requests. Not the same test.

**Limits or contradicts**
- **Tang et al.\***, [arXiv:2610.30884](https://arxiv.org/abs/2610.30884) v2 (first version 22 October 2026): "none of these shared properties is necessary". With number lists (Table 1), 97% of runs with Pythia twins beat every control, by a median of 35 points among those; with different start and order of texts 19%, by 0.8 points. OLMo: 9.6 against 2.5. Hence "usually much weaker". When the student copies the teacher's full chances on its own text, there was "no consistent advantage for same-model pairs". Models from 160 million to a few billion numbers.
- **Amram\***, [arXiv:2610.36202](https://arxiv.org/abs/2610.36202) v2: a base model separates owl from train lists with an AUC of 0.96 over 30 lists, but owl from no instruction only with 0.70. Prompted classifiers reach 0.61 and 0.68 on owl against train, and about 0.77 on owl against eagle, so "models can't see it" would be too strong. Partly works across model families. One author.
- **Draganov et al.\***, *Phantom Transfer*, [arXiv:2602.04899](https://arxiv.org/abs/2602.04899) v3, NeurIPS 2026: with ordinary short answers instead of numbers, a taste passes between models of different makers and survives filters and rewording.
- **Feng and Springer\***, [arXiv:2611.10397](https://arxiv.org/abs/2611.10397) v2: training all weights typically gives little transfer, small add-on adapters much more. Tang et al. did get it with all weights. Unsettled.
- **Madl**, [arXiv:2606.22019](https://arxiv.org/abs/2606.22019) (abstract and introduction): in pretrained language models, single-word tastes can travel through the shared shape of the vocabulary, whatever the start.

## What is measured, and what is interpretation

**Measured:** the shift, the failed searches, the difference between pairs of models, the digits.

**Interpretation:** that a shared start is the reason. For language models it rests on the pattern of pairs, an interview, the theorem outside its conditions, and the small network. Tang et al. show that it isn't necessary, though it helped a lot with number lists. "The leading explanation" is our judgement.

## From earlier films

The teacher, copying and the network that recognised threes: 7.10. The slip of paper, the owl, the black coat and the needle: 12.4. "Trained" as turning dials downhill: Parts 1 and 3.

## Simulated, or not verified

- The lanterns' paths, the threads and the half-circle are drawings, the last one following Lemma 1.
- In section 6, which digits the networks get right in the picture is a drawing (tagged); section 3's owl in the windows as well. The slips on the lines carry invented numbers.
- We didn't see Nature's figures or supplement, and didn't check the authors' code.
- What GPT-4.1, mini, nano and GPT-4o share is not public beyond the interview.
