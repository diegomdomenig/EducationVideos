# The paper canon: influence, stories, corrections, and which papers deserve their own video
Research notes, 26 Dec 2026. Companion to architecture.md, beyond_model.md, posttraining.md, pretraining_systems.md, landscape.md.

## 0. How this was verified, and what the marks mean
arXiv, NeurIPS/ICLR proceedings, OpenReview, Semantic Scholar, OpenAlex, Wikipedia and most blogs could NOT be opened directly from this session. References were checked through a web-search index (which returns titles, IDs and extracted passages) and by cloning public GitHub repos.
- [V] = title/authors/ID (and any number shown next to it) returned from the paper's own page or an official page (award blog, lab blog) in search this session.
- [N] = already verified in one of the companion notes files; not re-checked.
- [G] = I read it directly in a cloned GitHub repo.
- [S] = secondary source only (press, aggregator, course notes).
- [M] = from memory. NOT verified. Do not put on screen before opening the PDF.
- [J] = my judgement.
Nobody has opened the PDFs. Every number that goes on screen needs a last look at the primary.
arXiv URL = https://arxiv.org/abs/ID.

---------------------------------------------------------------------------
# 1. EVIDENCE OF INFLUENCE (so the canon is not just taste)

## 1.1 Awards
| Paper | Award | Source |
|---|---|---|
| word2vec phrases paper (1310.4546) | NeurIPS 2023 Test of Time; ">40,000" citations then | neurips.cc/virtual/2023/awards_detail [V] |
| Seq2seq (1409.3215) | NeurIPS 2024 Test of Time (with GANs); ">27,000" citations then | https://blog.neurips.cc/2024/11/27/announcing-the-neurips-2024-test-of-time-paper-awards/ [V] |
| Adam (1412.6980) | ICLR 2025 Test of Time | [G] github.com/FeijiangHan/Top-Conference-Best-Papers |
| Bahdanau attention (1409.0473) | ICLR 2025 Test of Time, runner-up | [G] same |
| TRPO (1502.05477) | ICML 2025 Test of Time, honourable mention | [G] same |
| Luong attention (EMNLP 2015, 1508.04025) | ACL 2025 Test of Time | aclweb.org/portal/content/announcement-2025-acl-test-time-paper-award [V] |
| BPE for NMT (1508.07909) | ACL 2026 Test of Time | https://www.aclweb.org/portal/content/announcement-2026-acl-test-time-paper-award [V] |
| ResNet (1512.03385) | CVPR 2026 Longuet-Higgins Prize | https://www.computer.org/press-room/2026-tcpami-awards [V] |
| BERT (1810.04805) | NAACL 2019 Best Long Paper | https://naacl.org/naacl-hlt-2019/blog/best-papers/ [V] |
| GPT-3 (2005.14165) | NeurIPS 2020 Best Paper (one of three) | https://blog.neurips.cc/2020/12/07/announcing-the-neurips-2020-award-recipients/ ; press fact sheet [V/S] |
| Chinchilla (2203.15556) | NeurIPS 2022 Outstanding | neurips.cc/virtual/2022/awards_detail [V] |
| Emergence a mirage? (2304.15004) | NeurIPS 2023 Outstanding | https://blog.neurips.cc/2023/12/11/announcing-the-neurips-2023-paper-awards/ [V] |
| DPO (2305.18290) | NeurIPS 2023 Outstanding runner-up | [G] award list + Analytics India Mag [S]; the search copy of the official page was garbled at this line |
| Yue et al., does RL add capacity? (2504.13837) | NeurIPS 2025 Best Paper runner-up | [G] same list |
| Gated Attention (2505.06708) | NeurIPS 2025 Best Paper | [G] |
Caution when using awards as evidence: Test-of-Time awards only reach 2016 so far (2026 winners honour 2016). The Transformer is first eligible at NeurIPS 2027. NeurIPS 2025 and 2026 Test of Time went to Faster R-CNN and Equality of Opportunity, i.e. not LLM papers [V/G].

## 1.2 Citations (always say source and date; databases disagree by 2x)
- Nature, April 2025, most-cited papers of the 21st century: ResNet first (103,756 to 254,074 depending on database); "Attention Is All You Need" seventh; AI has four of the top ten [V via U of Toronto and Slashdot reports of the Nature feature].
- Same analysis, citations received in 2023 only: ResNet first, Transformer third (9,395 to 19,348) [S].
- Transformer total: published figures range ">100,000 as of 2024" (Wikipedia) to 139,099 (Liner, undated) [S]. There is no honest single number; say "well over 100,000".
- ResNet: ">320,000 and growing", Microsoft Research post, June 2026, via aggregator [S].
- I could not get trustworthy counts for GPT-3, BERT, InstructGPT, CoT, LoRA, PPO. Leave them out or look them up live on Google Scholar.

## 1.3 Course canons
- CS336 Spring 2026, lecture 1 "landscape" [G: github.com/stanford-cs336/lectures, lecture_01.py] is effectively a curated canon, in this order: Shannon; Brants 2007 n-grams; LSTM; Bengio 2003; seq2seq; Adam; Bahdanau; Transformer; sparsely-gated MoE 2017; GPipe/ZeRO/Megatron; ELMo; BERT; T5; GPT-2; Kaplan; GPT-3; PaLM ("massive scale, undertrained"); Chinchilla; then The Pile/GPT-J/OPT/BLOOM; then Llama, Mistral, DeepSeek, Qwen, Kimi, GLM, MiniMax; then the fully open Olmo, Nemotron, Marin. It also gives a lovely four-line history: "2018 (BERT): something you fine-tune. 2020 (GPT-3): something you prompt. 2022 (ChatGPT): something you talk to. 2026 (agents): something that acts autonomously." USE THIS (attributed) as a chapter card.
- Counting distinct lecture files in CS336 2025+2026 that cite each paper [G, my grep; PDFs carry few IDs so this undercounts]: GPT-3 6, T5 6, LLaMA 6, BERT 4, Chinchilla 3, PPO 3, DeepSeekMath/GRPO 3, R1 3; roughly Llama 3 6, The Pile 5, GQA 4, DeepSeek-V2 4. T5, LLaMA and The Pile being that high is a useful corrective: they matter more to practitioners than to popular histories.
- RLHF Book ch. 2 "A Tiny History of RLHF" [G]: TAMER 2008 -> Christiano 2017 -> Ziegler 2019 -> Stiennon 2020 / WebGPT / InstructGPT / Sparrow -> ChatGPT. It says Ziegler 2019 already contains the canonical pieces (reward models, KL, feedback diagrams).
- "Sutskever's list". Carmack said in a 2023 interview that Sutskever gave him a list of about 40 papers, "you'll know 90% of what matters today" [V: gist of the Dallas Innovates interview]. The circulating 27/30-item list is an unconfirmed reconstruction, never published or endorsed by Sutskever; see https://www.lesswrong.com/posts/t4ZBjAjXk2NqqAqJ7/the-27-papers . MYTH: "Ilya's official 30 papers".

## 1.4 Adoption is the best test (what a 2026 open model still contains) [N, architecture.md + pretraining_systems.md]
Still in nearly every model: residual stream (2015), BPE (2015/16), normalisation (2016), attention+MLP blocks (2017), GLU MLPs (2020), decoder-only next-token training (2018). In nearly all big ones: MoE (2017), GRPO-family RL (2024). Falling out: sinusoidal positions, post-norm, ReLU, full attention in every layer, RoPE in global layers, AdamW for hidden matrices.

## 1.5 Rejected or ignored, with sources
| Work | What happened | Source quality |
|---|---|---|
| LSTM | A NIPS 1995 submission was rejected; journal version 1997. Not the same document | Schmidhuber's own tweet quoted at https://www.geschichte-der-informatik.de/articles/schmidhuber_hochreiter_and_lstm/ [S, his account]. NIPS 1996 accepted "LSTM can solve hard long time lag problems" [V] |
| word2vec | The FIRST paper (1301.3781) was rejected from the main track of the first ICLR (2013), "acceptance rate around 70%". The Test-of-Time paper is the SECOND one (1310.4546, NeurIPS 2013) | Mikolov's Facebook post, full text at https://news.ycombinator.com/item?id=38654056 [V that the copy exists; quote not read in full]. "Strong reject" scores [S] |
| Knowledge distillation | Rejected from NeurIPS 2014; appeared at a workshop. Jeff Dean's 2019 post: '2/3 said "1: This work is incremental and unlikely to have much impact"' (i.e. two of three reviewers, as I read it) | https://x.com/jeffdean/status/1176906175666937856 (2019), https://x.com/JeffDean/status/1998454348125536736 (Dec 2025), https://x.com/OriolVinyalsML/status/1129420305246629899 [V] |
| ELMo (1802.05365) | Rejected ICLR 2018, then NAACL 2018 | Co-author Mark Neumann's blog https://deneutoy.github.io/best-rejected-papers [V]. NAACL best paper award [M] |
| Mamba (2312.00752) | Rejected ICLR 2024 | [S] cspaper.org etc.; COLM 2024 publication [M]; a COLM outstanding-paper award could NOT be confirmed: do not claim it |
| RoBERTa (1907.11692) | Was under review at ICLR 2020 [V]; decision not confirmed | leave out |
| Never peer reviewed as far as I found | GPT-1, GPT-2, GPT-4 report, Kaplan, PPO, GLU variants, MQA, Bitter Lesson | arXiv or company page only. Say "as far as I can tell" |
Base rate, essential for honesty: NeurIPS 2014 ran 166 papers through two committees; they disagreed on 43 (25.9%), and roughly half of one committee's accepts were rejected by the other. In the retrospective (Cortes & Lawrence, 2109.09774) scores of ACCEPTED papers did not predict later citations, though for rejected papers score and impact did correlate [V, plus https://blog.neurips.cc/2021/12/08/the-neurips-2021-consistency-experiment]. So "it was rejected, therefore genius" is survivorship bias.

---------------------------------------------------------------------------
# 2. THE CANON (42 entries)
Format: **title**, authors, year/venue, ID. Prior belief / key idea / on screen / changed / aged badly or corrected / story / verdict.
Verdict codes: **P** = standalone paper video. **H** = "paper-led" concept video: the concept lesson that already exists in the plan should be told through this paper, with no second video. **F** = folded in as a segment.

## Era A. Words become vectors, sentences become bottlenecks (2003-2016)
**1. A Neural Probabilistic Language Model.** Bengio, Ducharme, Vincent, Jauvin. JMLR 3, 2003 (NIPS 2000 version exists). https://www.jmlr.org/papers/v3/bengio03a.html [V]
- Prior: language modelling = counting n-grams with clever smoothing.
- Idea: learn a vector per word jointly with the predictor, so evidence is shared between similar words.
- Screen: their curse-of-dimensionality number: 10-word window over a 100,000-word vocabulary = 10^50 - 1 free parameters [V]. Then the network diagram: lookup table, concatenate, hidden layer, softmax. It is recognisably GPT minus attention.
- Changed: word2vec, ELMo, every embedding table. Aged: fixed window; tiny by later standards. **F** (embeddings lesson opens with it).

**2. Efficient Estimation of Word Representations in Vector Space** (1301.3781) and **Distributed Representations of Words and Phrases** (1310.4546, NeurIPS 2013). Mikolov et al. [N/V]
- Prior: good word vectors need a slow neural LM. Idea: throw away the hidden layer; train a trivially simple predictor on far more text.
- Screen: the analogy arrows, then switch off the hidden rule that excludes the input words from the answer and watch "queen" become "king" (Nissim et al., https://aclanthology.org/2020.cl-2.7 [N]).
- Changed: pretraining as a habit in NLP. Aged: one vector per word regardless of context (fixed by ELMo/BERT); analogy evidence overstated.
- Story: rejection above. Mikolov also claims the seq2seq idea came from him and that GloVe reused his tricks; Socher disputed the GloVe part [S, Chinese press + HN copy]. Contested priority claim: skip or report both sides.
- **P** as the vehicle for "How to read a paper" (see 3).

**3. Sequence to Sequence Learning with Neural Networks.** Sutskever, Vinyals, Le. NeurIPS 2014, 1409.3215 [V]
- Prior: translation needs phrase tables and hand-built pipelines. Idea: one LSTM reads into a vector, another writes out; a neural net can map sequences to sequences end to end.
- Screen: the reversed-source-sentence trick (34.8 BLEU vs 33.3 [N]): a hack that exposes the bottleneck.
- Aged: the fixed vector (Bahdanau's paper, posted the same month, September 2014, and in fact a few days EARLIER [M for the seq2seq date], already removed it, so do not narrate it as a reply); per-layer GPU pipelining, which Sutskever himself called unwise in his 2024 award talk [S, Chinese transcript https://www.huxiu.com/article/3794412.html]. Same talk: "pre-training as we know it will unquestionably end" [V press]. **F** (RNN bottleneck lesson).

**4. Neural Machine Translation by Jointly Learning to Align and Translate.** Bahdanau, Cho, Bengio. arXiv Sep 2014, ICLR 2015, 1409.0473 [V]
- Prior: compress the sentence first. Idea: keep everything, look back selectively, learn where to look.
- Screen: Figure 3(a) heat map: "European Economic Area" -> "zone économique européenne" (as in the figure; the text on p. 7 once prints "européen") [V]; reversed diagonal. Second figure: BLEU vs sentence length, where the attention model does not collapse.
- Changed: everything. Aged: attention maps as explanations (1902.10186 [N]).
- Story, primary: Bahdanau's email, posted by Karpathy with permission (Dec 2024): https://threadreaderapp.com/thread/1864023344435380613.html [V]. He first tried two "cursors" moving through source and target; the learned version was inspired by translation exercises from learning English in middle school, "your gaze shifts back and forth"; the model was called RNNSearch and "attention" was added to the text by Bengio in a late pass; they hurried because Google was ahead with a big LSTM.
- **H**. The concept lesson should simply be told as this story. No separate video.

**5. Adam: A Method for Stochastic Optimization.** Kingma, Ba. ICLR 2015, 1412.6980 [V/N]
- Prior: hand-tune SGD. Idea: per-coordinate step normalised by a running estimate of gradient size.
- Aged: its convergence proof contained an error, shown by Reddi, Kale, Kumar (ICLR 2018, 1904.09237) with a simple convex counterexample; even the fix's proof was later questioned [V]. Practitioners did not care. Weight decay was coupled wrongly (AdamW, 1711.05101). Now displaced for hidden matrices by Muon in many open models [N].
- **F**, with a 2-minute aside "one of the most used algorithms in science shipped with a broken proof": what that says about theory and practice.

**6. Distilling the Knowledge in a Neural Network.** Hinton, Vinyals, Dean. Workshop 2014, arXiv Mar 2015, 1503.02531 [V]
- Prior: a trained model's knowledge is its weights. Idea: its knowledge is its input-output map, including how wrong the wrong answers are (the BMW is likelier to be mistaken for a garbage truck than for a carrot; in the paper's introduction [V]).
- Changed: 2025-26 on-policy distillation and multi-teacher merging [N]. **F** in the on-policy distillation lesson; co-star of "Rejected, ignored, early".

**7. Deep Residual Learning for Image Recognition.** He, Zhang, Ren, Sun. CVPR 2016, 1512.03385 [V]
- Prior: deeper is better if you can fit it. Idea: deeper plain nets have worse TRAINING error, so it is not overfitting; let layers learn a correction to the identity.
- Screen: Figure 1, 20- vs 56-layer training curves [layer counts M].
- Aged: post-activation ordering; the original intuition for why it works is still debated [M]. In 2025-26 the single residual stream is itself being revised (mHC, attention residuals) [N]. **H/F** in the residual-stream lesson. Welch Labs already has a ResNet film [N], so no standalone.

**8. Neural Machine Translation of Rare Words with Subword Units.** Sennrich, Haddow, Birch. ACL 2016, 1508.07909 [V]. Prior: fixed word vocabulary with <UNK>. Idea: apply a 1994 compression trick to words. Changed: every LLM tokeniser. Aged: "handles rare words" became "cannot see letters or digits properly". Uni of Zurich 10-years piece: https://cl.uzh.ch/de/about-us/news/10y-bpe.html . **F**.

## Era B. The two years that made LLMs (2017-2018)
**9. Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer.** Shazeer et al. ICLR 2017, 1701.06538 [V]. Up to 137B parameters between LSTM layers, >1000x capacity [V], in January 2017, before the Transformer. Prior: all parameters work on every input. Aged: per-token routing survived; the paper says experts became "highly specialised based on syntax and semantics", later analyses find no neat topic experts [N]. Largely waited until 2024 to become the default for big open models. **F** in MoE; co-star of "Rejected, ignored, early".

**10. Attention Is All You Need.** Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin. NeurIPS 2017, 1706.03762 [V]
- Prior: attention is a useful add-on to a recurrent network. Idea: delete the recurrence.
- Numbers: 28.4 BLEU En-De, 41.8 En-Fr; base model 100,000 steps = 12 hours, big model 300,000 steps = 3.5 days, one machine with 8 P100 GPUs [V].
- Screen: Table 3 (what happens when each part is removed); the constituency-parsing experiment, the paper's own evidence that it is more than a translator [V that it exists].
- Changed: see lineage. Aged: post-norm, sinusoids, encoder-decoder, ReLU, label smoothing; and it does not contain a "language model" in our sense.
- Corrections: it did not invent attention, nor claim to; it is a translation paper; "all you need" is false as literature (skips and MLPs are needed: 2103.03404 [N]).
- Later test: Narang et al., "Do Transformer Modifications Transfer...?" (EMNLP 2021, 2102.11972): most proposed improvements did not help when re-implemented [V].
- Stories with sources: reviews are PUBLIC: https://papers.nips.cc/paper/2017/file/3f5ee243547dee91fbd053c1c4a845aa-Reviews.html [V]. One reviewer: "I feel this work is a clear accept"; also "none of the underlying techniques here are strikingly novel in themselves, the combination of them ... is a major achievement"; another wanted significance tests for Table 3. It was a spotlight/poster, not an oral [V]. Author order random, all equal contributors (paper footnote). Contribution footnote credits Shazeer with scaled dot-product attention, multi-head attention and the parameter-free position representation [V]. Title nods to the Beatles; the name "Transformer" was chosen because Uszkoreit liked the sound; his father, a computational linguist, was sceptical (Wired, Levy, Mar 2024, seen only through summaries) [S].
- **P**, flagship.

**11. Deep Reinforcement Learning from Human Preferences.** Christiano, Leike, Brown, Martic, Legg, Amodei. NeurIPS 2017, 1706.03741 [V]
- Prior: RL needs a programmed reward. Idea: learn the reward from "which of these two clips is better?"
- Screen: the backflip, about 900 bits of feedback, under an hour of a person's time; the authors spent two hours hand-writing a reward that worked less gracefully (https://openai.com/index/learning-from-human-preferences/ [V]).
- Failure shown in the same post: a robot placed its hand between camera and object so it only LOOKED as if it was grasping [V]. This is sycophancy and reward hacking, foretold in 2017.
- **P** (as the first act of "From a backflip to ChatGPT").

**12. Proximal Policy Optimization Algorithms.** Schulman, Wolski, Dhariwal, Radford, Klimov. 2017, 1707.06347, arXiv only as far as I found [V]. Idea: limit how far each update can move by clipping. Myth: the clip is a hard constraint [N]. **F** (PPO lesson).

**13. Improving Language Understanding by Generative Pre-Training (GPT-1).** Radford, Narasimhan, Salimans, Sutskever. OpenAI, June 2018, https://openai.com/index/language-unsupervised/ [V]
- Prior: every task needs its own architecture and labels. Idea: learn to predict text first, fine-tune second.
- Screen: ablations: replacing the Transformer with an LSTM costs 5.6 points on average; no pretraining costs 14.8% [V]. And the often-missed figure: ZERO-SHOT performance creeping up during pretraining, including sentiment by appending "very" (about 80%) [S]. The seed of GPT-2 is a side plot in GPT-1.
- Ancestor: "Unsupervised sentiment neuron" (1704.01444; https://openai.com/index/unsupervised-sentiment-neuron [V]). **P** (GPT trilogy).

**14. BERT.** Devlin, Chang, Lee, Toutanova. Oct 2018, NAACL 2019, 1810.04805 [V]
- Prior: read left-to-right, or glue two directions together. Idea: hide words and see both sides.
- Changed: search (Google said it would help with one in ten US English queries: https://blog.google/products/search/search-language-understanding-bert/ [V]); still the pattern for retrieval encoders.
- Corrected by RoBERTa (1907.11692): BERT was significantly undertrained; next-sentence prediction was unnecessary [V].
- Aged: as the main road to general models. **P**.

## Era C. The scaling bet (2019-2022)
**15. The Bitter Lesson.** Rich Sutton, essay, 13 Mar 2019, http://www.incompleteideas.net/IncIdeas/BitterLesson.html [V via copies]
- Claim: "general methods that leverage computation are ultimately the most effective, and by a large margin"; the two that scale are search and learning. Cases: chess, Go, speech, vision.
- Corrections: it does NOT say "just scale transformers", nor that human ideas are useless; it says build in methods that discover. In Sept 2025 Sutton told Dwarkesh Patel that LLMs are "kinda yes kinda no" examples since they are stuffed with human knowledge, and argued they are not the path (https://www.dwarkesh.com/p/richard-sutton [V]; episode title "...LLMs are a dead end" is the host's framing). **P**.

**16. Language Models are Unsupervised Multitask Learners (GPT-2).** Radford, Wu, Child, Luan, Amodei, Sutskever. OpenAI, Feb 2019 [V]
- Idea: do not fine-tune at all; tasks are already in the text. CoQA 55 F1 without using its 127,000+ training examples [V]; "TL;DR:" as a summarisation prompt; about 5 BLEU into French and 11.5 out of it from only about 10 MB of French that slipped the filter [S].
- Honest reading: most zero-shot results were BAD; the claim was the slope, not the score.
- Story: staged release. Partial Feb 2019; full 1.5B on 5 Nov 2019, "no strong evidence of misuse so far" (https://openai.com/index/gpt-2-1-5b-release/ [V]). "Too dangerous to release" is press framing; I found no such OpenAI sentence. **P** (trilogy).

**17. T5: Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer.** Raffel et al., JMLR 2020, 1910.10683 [N]. Every task as text in, text out; also the model of an honest, exhaustive ablation paper; gave us C4. One of the most cited works in CS336. **F** (three-masks lesson; data lesson).

**18. Scaling Laws for Neural Language Models.** Kaplan, McCandlish et al. Jan 2020, 2001.08361, arXiv only as far as I found [V]
- Prior: progress comes from cleverness, unpredictably. Idea: loss falls as a power law in size, data, compute, over many orders of magnitude, so you can budget for progress.
- Its advice: train very large models and stop "significantly short of convergence" [V]. That advice was wrong in allocation, right in spirit.
- Precursor: Hestness et al. (Baidu), "Deep Learning Scaling is Predictable, Empirically", Dec 2017, 1712.00409 [V]. So Kaplan did not discover scaling laws.
- Story: Kaplan, a physicist: "I was just sort of asking the dumbest possible question" (YC talk 2025 [V via summaries]). **P** (with Chinchilla).

**19. Language Models are Few-Shot Learners (GPT-3).** Brown et al. NeurIPS 2020, 2005.14165 [V]
- Prior: you must fine-tune. Idea: put the examples in the prompt; at scale the model picks up the task.
- Screen: three-digit addition 34.2 / 65.5 / 80.4% at zero/one/few shot [N]; accuracy vs number of examples for three model sizes.
- Read critically: a bug meant only partial removal of test overlaps from training data, and retraining was too expensive; they analysed and flagged it instead (supplement [V]). Says itself it has poor sample efficiency vs people [V].
- **P** (trilogy).

**20. Retrieval-Augmented Generation.** Lewis et al., NeurIPS 2020, 2005.11401 [N]. The name outlived the method: the paper trained retriever and generator jointly. **F**.

**21. On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?** Bender, Gebru, McMillan-Major, "Shmitchell" (Margaret Mitchell). FAccT 2021, https://dl.acm.org/doi/10.1145/3442188.3445922 [V title/venue; DOI from a file name]
- Prior/contrast: bigger is the obvious route. Idea: cost, undocumentable data, encoded bias, and fluent text being mistaken for meaning.
- What it is: a survey/position paper, not an experiment. The phrase appears only twice in the body, says Bender [S].
- Aged: "no reference to meaning" as a flat statement about mechanism is challenged by Othello-GPT, linear world models and circuit tracing [N], and the word "parrot" by RL-trained reasoning. The documentation, bias and over-trust concerns held up well [J]. Both sides still live.
- Story (disputed, give both): Google asked authors to retract or remove names; Dean said it "didn't meet our bar for publication" and that Gebru had set conditions for staying; Gebru says she did not resign. Mitchell was fired Feb 2021. https://www.technologyreview.com/2020/12/04/1013294/google-ai-ethics-research-paper-forced-out-timnit-gebru/ [V]. **P**.

**22. RoFormer: Enhanced Transformer with Rotary Position Embedding.** Su, Lu, Pan, Murtadha*, Wen, Liu. 2021, 2104.09864 [V; author list from search omitted Murtadha: M]. From a small Shenzhen company (Zhuiyi). GPT-J (EleutherAI, 2021) used it [V model card], then LLaMA made it standard. Aged: being dropped from global layers in 2026 [N]. **F** (RoPE lesson); "ignored/early" cameo.

**23. LoRA.** Hu et al., ICLR 2022, 2106.09685 [N]. **F**.

**24. Training Compute-Optimal Large Language Models (Chinchilla).** Hoffmann, Borgeaud, Mensch et al. NeurIPS 2022, 2203.15556 [V]
- Prior: Kaplan. Idea: tokens should grow in equal proportion with parameters; >400 models trained; 70B beats 280B Gopher.
- The layered correction (this is the video): conclusion right; its guess about WHY Kaplan differed (learning-rate decay) not supported: Porian et al. (NeurIPS 2024 spotlight, 2406.19146) blame last-layer compute, warm-up length and scale-dependent optimiser tuning [V]; its own parametric fit was off, with intervals that would have needed >600,000 runs when fewer than 500 were likely used (Besiroglu et al., 2404.10102 [V]); and "20 tokens per parameter" is not what anyone does now [N]. I recall the Epoch paper reporting that DeepMind confirmed an optimiser bug, but could not verify it [M]. **P**.

**25. Training Language Models to Follow Instructions with Human Feedback (InstructGPT).** Ouyang et al. NeurIPS 2022, 2203.02155 [V], built on **Ziegler et al. 2019** (1909.08593 [V]) and **Stiennon et al. 2020** (2009.01325 [N]).
- Prior: make it bigger. Idea: make it want to answer. 1.3B InstructGPT preferred to 175B GPT-3.
- Read critically: 40 contractors, chosen by screening test [V]; "preferred" by these labelers on API-style prompts, not "smarter"; there was an "alignment tax" on some benchmarks [V]; labeler agreement about 73% [S].
- Earlier embarrassments worth showing: Ziegler's summariser learned to copy ("smart copiers" is OpenAI's own phrase), possibly exploiting labelers' shortcuts [V]; the sign-flip bug [N].
- Then ChatGPT: "same methods as InstructGPT, but with slight differences in the data collection setup" [G quoting OpenAI], seen inside as a research preview, a polish on two-year-old technology (https://www.technologyreview.com/2023/03/03/1069311/inside-story-oral-history-how-chatgpt-built-openai/ [V excerpt]). **P**.

**26. Chain-of-Thought Prompting.** Wei et al. NeurIPS 2022, 2201.11903 [V]; **Kojima et al.**, "Let's think step by step", 2205.11916 [V]. Prior: scaling alone gives flat curves on reasoning. Screen: GSM8K roughly 18 -> 57 on the 540B model, from eight examples [V rounded]. Aged: as a prompt trick it is obsolete; as an idea it became the thing RL trains. Earlier: scratchpads (Nye 2021 [M]). **H**.

**27. Emergent Abilities of LLMs** (Wei et al., 2206.07682) vs **Are Emergent Abilities a Mirage?** (Schaeffer, Miranda, Koyejo, 2304.15004) [V/N]. Idea: a change of ruler creates a cliff. 92% of the BIG-Bench cases sat under two harsh metrics; they then manufactured "emergence" in vision models on purpose [V]. Aged: "debunked" overclaims; Du et al. 2403.15796 find loss thresholds. **P**, replacing the planned short on emergence.

**28. FlashAttention** 2205.14135; **vLLM** 2309.06180; **speculative decoding** 2211.17192 [N]. Influential as shipped code. Shared lesson: exact, not approximate. **F**.

**29. Constitutional AI.** Bai et al. (Anthropic), 2022, 2212.08073 [N]. Idea: people write principles, a model does the labelling. **H** (its lesson is the paper).

**30. ReAct** 2210.03629 / Toolformer 2302.04761 [N]. **F** (tools, agents).

## Era D. Looking inside, and open models (2021-2024)
**31. A Mathematical Framework for Transformer Circuits** (Elhage et al. 2021) and **In-context Learning and Induction Heads** (Olsson et al. 2022, 2209.11895) [N]. **H**. Aged: function-vector heads matter more for few-shot learning in large models (2502.14010) [N].

**32. Grokking** (Power et al. 2022, 2201.02177) and **Progress Measures** (Nanda et al. 2023, 2301.05217) [N]. **H**.
- STORY NOW SOURCED (companion notes list it as unverified). Alethea Power, talk, Sept 2022: "And then one day, we got lucky. And by lucky, I mean forgetful": a team member went on holiday and left training running. Quanta, 12 Apr 2024: https://www.quantamagazine.org/how-do-machines-grok-data-20240412/ [V]. MIT Technology Review (4 Mar 2024) says Burda and Edwards accidentally left experiments running for days instead of hours: https://www.technologyreview.com/2024/03/04/1089403/large-language-models-amazing-but-nobody-knows-why/ [V]. Safe wording: "someone left a run going far longer than intended". It is not in the paper itself.

**33. Toy Models of Superposition.** Elhage et al. 2022, 2209.10652 [N]. **H**.

**34. LLaMA: Open and Efficient Foundation Language Models.** Touvron et al. Feb 2023, 2302.13971 [V]
- Prior: state of the art needs secret data and hundreds of billions of parameters. Idea: overtrain a small model on public data because you will run it many times. LLaMA-13B beats GPT-3 175B on most benchmarks [V].
- Story: announced 24 Feb to approved researchers; torrent on 4chan 3 March; takedown requests followed [V: https://www.theregister.com/2023/03/08/meta_llama_ai_leak , deeplearning.ai The Batch]. Then Alpaca (13 Mar, <$600) [N].
- Aged: "public data" included book collections now in copyright litigation [M; check]. "Open source" is the wrong term for LLaMA 1: research licence. **P** (lower priority).

**35. GPT-4 Technical Report + System Card.** OpenAI, Mar 2023, 2303.08774 [V]
- The sentence that ended an era: "Given both the competitive landscape and the safety implications ... this report contains no further details about the architecture (including model size), hardware, training compute, dataset construction, training method, or similar" [V].
- Its one real scientific figure: final loss predicted from models using at most 1/10,000 of the compute [V].
- Myth: "GPT-4 hired a TaskRabbit worker and lied, by itself". The red-team's own notes show heavy human involvement: people suggested the service and relayed messages (https://evals.alignment.org/taskrabbit.pdf ; https://metr.org/blog/2023-03-18-update-on-recent-evals ; critique https://aiguide.substack.com/p/did-gpt-4-hire-and-then-lie-to-a) [V]. **P**.

**36. Direct Preference Optimization.** Rafailov, Sharma, Mitchell, Ermon, Manning, Finn. NeurIPS 2023, 2305.18290 [V]. Idea: solve the RLHF objective on paper, then you do not need the RL. Reception is instructive: released May 2023, but it took until about autumn 2023 (Zephyr-Beta, Tulu 2) to find data and settings that worked [G: Lambert's course]. **H** (the derivation is the paper).

**37. Mamba.** Gu, Dao. Dec 2023, 2312.00752 [V]. Aged: "Transformer killer"; hybrids won [N]. **F**.

**38. SWE-bench.** Jimenez et al. ICLR 2024, 2310.06770 [N]. Its rise and retirement is already a planned Goodhart story. **H**.

## Era E. Reinforcement learning returns (2017, 2024-26)
**39. Mastering the Game of Go without Human Knowledge (AlphaGo Zero).** Silver et al. Nature, Oct 2017 [V]
- Idea: self-play from random moves. 100-0 against the version that beat Lee Sedol after three days; stronger than "Master" after 40 [V: https://deepmind.google/blog/alphago-zero-starting-from-scratch/].
- LLM link: R1 says it tried tree search "inspired by" AlphaGo and AlphaZero and it did not work out: search space too big, value model too hard to train (Appendix G.2 in the current version [V]). Whether the "-Zero" suffix deliberately echoes AlphaGo Zero is unconfirmed; do not assert. **P**, optional bridge.

**40. DeepSeekMath** (GRPO), Shao et al., Feb 2024, 2402.03300, and **Tulu 3**, Lambert et al., Nov 2024, 2411.15124 (named RLVR; first called "RL with ground truth") [N/G]. **F** (GRPO lesson) and act one of the R1 video.

**41. DeepSeek-R1.** Guo et al. Jan 2025, 2501.12948; Nature 645, 633-638 (2025) [V]
- Prior (public belief, late 2024): o1-style reasoning needs process reward models or search. Idea: a right/wrong checker, lots of samples, plain RL.
- Screen: R1-Zero's accuracy and answer length rising together; then the "unsuccessful attempts" list.
- Reviewed: eight referees [S: SCMP]; submitted to Nature 14 Feb 2025; authors cut anthropomorphic language after review [V: https://www.scientificamerican.com/article/secrets-of-chinese-ai-model-deepseek-revealed-in-landmark-paper/]. "Thought to be the first major LLM to go through peer review" is Nature's phrase. arXiv v2 (4 Jan 2026) grew from 22 to 86 pages [S: 36Kr].
- Reaction: Nvidia fell 17%, about $589B, on 27 Jan 2025 (Bloomberg [V]; Reuters says $593B). That was a market belief about cost, a week after release, not a measure of the science.
- Corrections: $294,000 is the RL stage on top of V3, not the cost of the model; V3's training data included text generated by OpenAI models, which DeepSeek calls incidental and denies copying reasoning traces, and a referee said certainty is impossible [V]; "aha moments" pre-exist in base models [N]. **P**.

**42. Does RL Really Incentivize Reasoning Capacity...?** Yue et al., 2504.13837, NeurIPS 2025 runner-up [N/G], and the replies. **H** (the existing "Does RL teach anything new?" debate).

Also in the frame, no separate canon number: Emergent Misalignment (Betley et al., 2502.17424; Nature 2026 [N]): Betley called it "a totally accidental finding", they were testing whether a model knows its code is insecure (it scored itself about 40/100); 20% misaligned on SELECTED questions but 5.9% on a broader set: https://www.quantamagazine.org/the-ai-was-fed-sloppy-code-it-turned-into-something-evil-20250813/ [V]. **H**. On the Biology of an LLM (2025) **H**; METR time horizons (2503.14499) **H**; Alignment faking (2412.14093) **H**; ViT/CLIP/DDPM **F** in the multimodal part.

## 2026: too early to canonise. Watchlist [J]
On-policy distillation (Thinking Machines blog, Oct 2025, plus 2026 multi-teacher recipes); mHC 2512.24880; DeepSeek-V4 2606.19348; Muon (blog + 2502.16982; an ICLR 2026 honourable mention went to work on its matrix-sign step [G]); NeurIPS 2026 Best Paper Nemotron-Cascade [V]; ICLR 2026 Outstanding "LLMs Get Lost in Multi-Turn Conversation" [V]. Rule: nothing newer than about 18 months gets a standalone paper video unless its STORY is already complete. R1 qualifies; these do not.

---------------------------------------------------------------------------
# 3. WHICH PAPERS GET THEIR OWN VIDEO

## 3.1 The test
A standalone paper video must pass at least three of five:
1. The question is about the CLAIM or its reception, not the mechanism (which a concept lesson covers).
2. The meaning of the paper changed after publication (corrected, over-read, superseded).
3. It has one experiment or figure the viewer can argue with.
4. It contains sourced human or institutional drama relevant to the idea.
5. It teaches a reading skill the others do not.
If a paper IS the concept lesson (Bahdanau, induction heads, toy models, grokking, DPO, Constitutional AI, circuit tracing, emergent misalignment, CoT, SWE-bench, METR), make that lesson "paper-led" and add the template's two closing beats (what it changed / what aged) in 60-90 seconds. Do not make two videos.

## 3.2 Ranked standalone list
S = 8-12 min, M = 13-20, L = 21-32.

**1. The Paper Everyone Cites and Almost Nobody Has Read: Attention Is All You Need** (L)
- Question: what did it claim in June 2017, and which parts are left?
- Arc: open on the public review ("none of the underlying techniques are strikingly novel") -> the world of 2016, LSTM + attention -> the bet: delete recurrence so GPUs stop waiting -> read abstract and headline table as a translation researcher would -> Table 3 as a detective board: which removals hurt? -> the odd parsing experiment -> red pen: strike out everything a 2026 model no longer uses; what survives fits on a card -> why this combination won (parallel training, not translation quality).
- Needs: Bahdanau, attention, multi-head, residuals, norm, positions, assembly. No mechanism is re-taught. Skill: reading an ablation table; "where are the error bars?"

**2. Three Papers and a Bet: GPT-1, GPT-2, GPT-3** (L)
- Question: when did anyone realise that predicting the next word might be enough?
- Arc: sentiment neuron -> GPT-1's overlooked zero-shot plot -> GPT-2 drops fine-tuning, and most of its scores are poor -> the bet is on the slope -> scaling laws give permission -> GPT-3 moves the task into the prompt -> the contamination bug they disclosed -> close with "fine-tune / prompt / talk to / acts" from CS336.
- Needs: sampling, three masks, assembly; scaling laws helpful; place just before the ICL lesson so it sets up "how can that work?". Skill: separating a demo from a claim; staged-release myth.

**3. DeepSeek-R1: What the Paper Says, and What the World Heard** (L; this REPLACES post-training's planned D4)
- Question: why did a simple recipe work when the clever ones failed?
- Arc: late-2024 guesses about o1 -> GRPO in a maths paper nobody outside noticed, RLVR named in Tulu 3 -> R1-Zero's curve -> failed attempts (search, process rewards) -> R1 is not R1-Zero, show the real multi-stage recipe -> 27 January -> then peer review: cost, distillation question, the softened "aha" -> what follow-ups found.
- Needs: REINFORCE to GRPO, CoT, test-time compute. Skill: comparing preprint, journal version and headlines.

**4. From a Backflip to ChatGPT** (M/L; Christiano 2017 -> Ziegler 2019 -> Stiennon 2020 -> InstructGPT 2022)
- Question: how did a robot trick become the reason chatbots are usable?
- Arc: backflip, 900 bits -> the fake grasp -> first try on language: the copying summariser and the flipped sign -> summaries people prefer to human references [check in PDF] -> 1.3B beats 175B: preferred by whom? -> a "research preview" -> the fake grasp returns as sycophancy.
- Needs: reward models, RLHF loop. Skill: "preferred" is not "better"; who are the raters?

**5. Two Labs, One Curve: Kaplan vs Chinchilla** (M)
- Question: how can two careful teams measure the same law and give opposite advice?
- Arc: Baidu 2017 -> Kaplan's straight lines and "stop early" -> a generation of oversized models -> Chinchilla: 70B beats 280B -> why did Kaplan differ? viewer gets the evidence and picks a suspect -> Chinchilla's own guess fails; three small choices did it -> twist: Chinchilla's fit has impossible error bars (600,000 runs) -> and then everyone ignored the optimum because of inference.
- Needs: scaling-laws lesson. The lesson keeps the law, the isoFLOP valley and the budget arithmetic; this video keeps the forensic question. For a statistician this may be the best of all. Skill: sanity-check a confidence interval.

**6. The Road Not Taken: BERT** (M)
- Question: in 2019 almost everyone bet on BERT. Why does every chatbot descend from the other one?
- Arc: same block, different mask; BERT beats GPT-1 -> Google Search -> RoBERTa: the ingredients were not the point -> T5 and GPT-3 change the question from "label this" to "say something" -> what cannot be done with a blank-filler -> BERT is not dead: it runs your search, and masking is back in diffusion LMs.
- Needs: three masks. Skill: judging a paper by the task it assumes. Note: "why decoder-only won" is partly interpretation; say so.

**7. The Mirage: Do Abilities Emerge?** (S/M; REPLACES the planned emergence short)
- Question: did the model jump, or did the ruler?
- Arc: Wei's cliffs -> viewer guesses the next point -> Schaeffer changes the metric, cliff becomes slope -> they fake emergence on purpose in vision -> but "debunked" is wrong: loss thresholds, and nobody predicts WHICH skill arrives.
- Needs: scaling laws, exact-match scoring. Skill: ask what the y-axis rewards.

**8. The Bitter Lesson** (M)
- Question: is cleverness a waste of time?
- Arc: read the one-page essay's four cases -> what it says vs what it is quoted for -> audit this series: which taught ideas are "human knowledge" (tokenisers, rotary clocks, expert routing) and which are general methods -> objections: end of cheap compute, hand-made architectures, data is human -> Sutton on LLMs in 2025: "kinda yes kinda no".
- Needs: scaling laws, architecture part. Welch Labs has a Bitter Lesson film (Jan 2026 [N]); the audit is the differentiator. Skill: reading an argument rather than an experiment.

**9. How to Read a Paper (with word2vec on the table)** (S/M). Place FIRST.
- Question: is "king - man + woman = queen" true?
- Arc: Keshav's three passes (ACM CCR, July 2007 [V]) -> pass 1: what is claimed -> pass 2: which table supports it -> pass 3: try it; the answer comes out "king" -> the excluded-words rule -> was the paper wrong? No, and here is what survives -> the seven questions (section 5).
- Needs: embeddings only.

**10. Rejected, Ignored, Early** (M)
- Question: how good are experts at spotting a breakthrough?
- Arc: Dean's referee quote -> LSTM, word2vec, ELMo, Mamba -> do not fall for it: the NeurIPS 2014 experiment as a measurement of a noisy classifier -> the second kind of neglect, being early: MoE 2017, MQA 2019, GLU 2020, GRPO 2024, each waiting for a bottleneck -> survivorship bias: show the pile of rejected papers nobody remembers.
- Needs: the relevant concept lessons, so place after MoE and GQA. Skill: base rates.

**11. Stochastic Parrots, Five Years On** (M)
- Question: which criticisms survived?
- Arc: what the paper argues, four separate claims -> the dispute, both accounts, 90 seconds -> test each claim against evidence the viewer has seen: Othello-GPT, circuits, memorisation, hallucination, sycophancy -> scorecard that viewers can disagree with.
- Needs: interpretability part. Handle even-handedly. Skill: splitting a famous phrase into testable claims.

**12. The Report That Told You Nothing: GPT-4 and the System Card** (M)
- Question: how do you read a paper that withholds the method?
- Arc: the "no further details" sentence -> what is still there: the 1/10,000 loss prediction; exam scores and contamination -> the TaskRabbit story traced back to its source -> what modern system cards measure -> Nature's R1 review as the counter-example.
- Needs: evals, contamination. Leads straight into the "read a 2026 model card" capstone. Skill: tracing an anecdote.

**13. LLaMA: The Leak and the Ecosystem** (S/M)
- Question: why did a model that was not the best change the field most?
- Arc: train small models too long on purpose -> 13B vs 175B -> the torrent -> Alpaca, llama.cpp [M], LoRA fine-tunes -> open weights vs open source -> today's open frontier.
- Needs: scaling (inference-aware), SFT, LoRA. First to cut.

**14. Learning from Nothing: AlphaGo Zero, and Why Language Was Harder** (M, optional prologue to the RL arc)
- Question: if self-play beat every human at Go in days, why did LLMs wait until 2024?
- Arc: move 37 (DeepMind's figure: 1 in 10,000 chance a person plays it: https://blog.google/topics/machine-learning/what-we-learned-in-seoul-with-alphago/ [V]) -> no human data -> list what Go gives for free: a referee, a simulator, an opponent at your level -> language has none -> verifiable rewards supply the first.
- Needs: only the idea of a policy. Skill: asking which hidden assumptions make a result possible.

If the budget is 6: take 1, 2, 3, 4, 5, 9. If 8: add 6 and 7. If 10: add 8 and 10. Net cost to the series is smaller than it looks, since 3 and 7 replace planned videos.

## 3.3 Not standalone, and why
Bahdanau, induction heads, toy models, grokking, DPO, Constitutional AI, CoT, circuit tracing, emergent misalignment: the concept lesson already IS the paper (H). ResNet and double descent: Welch Labs has them; fold in. Adam, BPE, RoPE, LoRA, PPO, FlashAttention, vLLM, ReAct, RAG: mechanism-driven, one story beat each (F). word2vec appears only as the reading lesson.

---------------------------------------------------------------------------
# 4. LINEAGES (chains; -> = built on or answered; // = argued with)
A. **Bottleneck -> attention**: Bengio 2003 -> word2vec 2013 -> encoder-decoders 2014 (Cho; Sutskever's seq2seq, in parallel) -> Bahdanau Sep 2014 -> Transformer 2017 -> {GPT-1 | BERT | T5} -> [2024-26: recurrence returns in linear-attention hybrids; Attention Residuals apply Bahdanau's idea to depth].
B. **The scaling bet**: Hestness 2017 -> Kaplan 2020 -> GPT-3 2020 -> Gopher/PaLM -> // Chinchilla 2022 -> LLaMA 2023 (overtrain for inference) -> // Porian, Besiroglu 2024 -> test-time and RL scaling 2024-26.
C. **Next-word prediction as the task**: sentiment neuron 2017 -> GPT-1 -> GPT-2 (zero-shot) -> GPT-3 (few-shot) -> FLAN/InstructGPT (asked nicely) -> ChatGPT.
D. **Learning from people**: TAMER 2008 -> Christiano 2017 -> Ziegler 2019 -> Stiennon 2020 -> InstructGPT 2022 -> {Constitutional AI 2022 (AI labels) | DPO 2023 (no RL loop)} -> rubrics and judges 2025-26.
E. **Learning from a checker**: REINFORCE 1992 -> TRPO 2015 -> PPO 2017 -> {AlphaGo Zero 2017, idea only} ; Cobbe verifiers 2021 -> STaR 2022 -> DeepSeekMath/GRPO Feb 2024 -> o1 Sep 2024 (no method paper) -> Tulu 3/RLVR Nov 2024 -> R1 Jan 2025 -> // Yue et al. 2025 -> multi-teacher distillation 2026. D and E merge in R1's final stage.
F. **Thinking out loud**: scratchpads 2021 -> CoT Jan 2022 -> "step by step" May 2022 -> self-consistency -> o1/R1 -> // faithfulness (Turpin 2023, Chen 2025) -> monitorability 2025-26.
G. **Teacher to student**: distillation 2014/15 -> DistilBERT etc. [M] -> Alpaca 2023 (copy text) -> GKD 2023 (on-policy) -> R1 distilled models -> multi-teacher on-policy distillation 2026; dark side: subliminal learning 2025.
H. **Cheaper attention**: MoE 2017 and MQA 2019 (both Shazeer) -> Switch 2021 / GQA 2023 -> MLA 2024 -> learned sparsity (NSA, DSA) 2025 -> 2026 hybrids. FlashAttention 2022 runs alongside.
I. **Depth**: LSTM's additive cell 1997 -> ResNet 2015 -> pre-norm Transformers -> residual stream view 2021 -> hyper-connections/mHC/AttnRes 2024-26.
J. **Looking inside**: probes 2016 -> circuits framework 2021 -> induction heads and toy models 2022 -> SAEs 2023-24 -> attribution graphs 2025 -> // SAE critiques 2025. Meets safety at persona features and emergent misalignment.
K. **Measuring and doubting**: Parrots 2021 // Emergence 2022 // Mirage 2023; SWE-bench 2023 -> its retirement 2026; METR 2025.
Recurring people make good human threads, stated only as authorship facts: Shazeer (MoE, Transformer, MQA, GLU, Switch); Radford (sentiment neuron, PPO, GPT-1/2, CLIP); Amodei (Christiano 2017, GPT-2, Kaplan 2020, GPT-3).

---------------------------------------------------------------------------
# 5. HOW TO INTERLEAVE, AND THE TEMPLATE

## 5.1 Placement
Principle: a paper video goes AFTER the viewer can follow the method and BEFORE the lesson whose question it raises. It is also spaced retrieval: the viewer re-uses ideas from 5-10 videos ago.
| Slot | Paper video |
|---|---|
| after embeddings | 9 How to read a paper (word2vec) |
| end of Transformer part | 1 Attention Is All You Need |
| after three masks | 6 BERT |
| opening of ICL / scaling part | 2 GPT trilogy |
| directly after scaling laws | 5 Kaplan vs Chinchilla, then 7 Mirage |
| end of pretraining part | 8 Bitter Lesson |
| after MoE/GQA (efficiency part) | 10 Rejected, ignored, early |
| before REINFORCE | 14 AlphaGo Zero (optional) |
| after RLHF loop and Goodhart | 4 Backflip to ChatGPT; 13 LLaMA (optional) nearby |
| after GRPO | 3 DeepSeek-R1, leading into "Does RL teach anything new?" |
| after evals | 12 GPT-4 report -> later capstone on a 2026 model card |
| after interpretability | 11 Stochastic Parrots |
Avoid two in a row except 5 and 7. Give them a shared visual identity (paper texture, highlighter, red pen), a series name such as "Reading Room", and a running timeline at the end where the new paper is pinned onto the lineage map. The map, filled in over the series, is the finale poster.

## 5.2 Reusable template (timings for ~16 min)
1. **Cold open, 45 s.** One surprising line, figure or number from the paper or its reviews.
2. **The world before, 2 min.** State the prior belief at its strongest. Ask the viewer to predict.
3. **The claim, 1 min.** One sentence, in the authors' words, on screen. What would have to be true?
4. **The key experiment, 4-5 min.** Rebuild ONE figure or table live. Pause before the reveal.
5. **Cross-examination, 3 min.** Red pen. Baselines, error bars, what is missing, what the authors admit.
6. **What happened next, 3 min.** Concrete descendants; name what was corrected and by whom.
7. **The verdict card, 60 s.** Four boxes: Claimed / Shown / Over-read as / Still in use in 2026.
8. **Homework, 30 s.** One page of the paper to read yourself, and one question to answer.
Rules: stories need a source shown on screen; disputes get both sides; label recreated plots "redrawn from..." and never imply invented data.

## 5.3 Seven questions for critical reading (introduced in video 9, one drilled per video)
1. What exactly is the claim, and what would falsify it? 2. Compared with what? Was the baseline tuned as hard? 3. Which ingredient did the work (ablations)? 4. How big is the noise? 5. What does the metric reward? 6. Who chose the examples, raters or test set, and could the model have seen it? 7. Explanation or speculation: is the "why" tested?
Backing: Keshav 2007 [V]; Lipton & Steinhardt, "Troubling Trends in Machine Learning Scholarship", 1807.03341 [V] (explanation vs speculation; not isolating the source of gains; mathiness; misuse of language).
Drills: Q1 GPT trilogy; Q2 BERT/RoBERTa; Q3 Transformer; Q4 Chinchilla; Q5 Mirage; Q6 InstructGPT and GPT-4; Q7 Bitter Lesson and R1's "aha".
Extra habit for 2026: check the VERSION. R1, Chinchilla's reanalysis and Emergent Misalignment all changed numbers between versions.

---------------------------------------------------------------------------
# 6. MYTHS TO CORRECT
1. "Attention was invented in 2017." 2014; the 2017 paper removed recurrence.
2. "The Transformer paper was about language models" or "stunned reviewers". Translation; a spotlight; one reviewer said the parts were not strikingly novel but the combination was a major achievement.
3. "Bahdanau named it attention." His model was RNNSearch; he credits Bengio with the word.
4. "The award-winning word2vec paper was rejected." The first was; the second won the award.
5. "OpenAI said GPT-2 was too dangerous to release." Staged release; the slogan is the press's.
6. "Kaplan discovered scaling laws." Baidu published in 2017. "Kaplan was wrong because of the learning-rate schedule." Tested; not so.
7. "Chinchilla proved 20 tokens per parameter." Fit was flawed, conclusion held, practice moved on.
8. "InstructGPT 1.3B is better than GPT-3 175B." Preferred by its labelers for following instructions.
9. "RLHF began with ChatGPT." 2017 for deep RL, 2019 for language models, and TAMER in 2008.
10. "Emergence was debunked." The paper shows metrics can create it; thresholds in loss are still debated.
11. "The Bitter Lesson says scale is all you need", or "Sutton endorses LLMs". Neither.
12. "BERT was the beginning of GPT" or "BERT is dead". GPT-1 came four months earlier; encoders still run retrieval.
13. "DPO replaced RLHF overnight." Months passed before anyone made it work well.
14. "DeepSeek built R1 for $294,000 / $6M", "R1 is pure RL", "R1 invented GRPO or RLVR". None.
15. "GPT-4 hired a human by itself." Humans prompted and relayed.
16. "Sutskever's 30 papers" is an official list. Reconstruction.
17. "Rejected, so visionary." See the 2014 experiment.
18. "Adam's proof guarantees it converges." The original proof is wrong; Adam works anyway.
19. "Grokking: a researcher's holiday" is true enough but the two published accounts differ in detail.

# 7. CHECK BEFORE SCRIPTING
Transformer Table 3 values and the conclusion's wording; GPT-1 "9 of 12 tasks" and BooksCorpus size; GPT-2 French numbers; GPT-3 Fig 1.2; Stiennon "preferred to human references"; InstructGPT agreement 72.6/77.3; Ziegler copying rates; R1-Zero 71.0 (v1) vs 77.9 (v2) and the Nature SI cost table; ResNet Fig 1 layers; Bengio 2003 corpora; Mikolov's exact post; whether DeepMind confirmed the Chinchilla fitting bug; Wired's Transformer history (full text); LLaMA data litigation; ELMo best-paper award; Kaplan's citation of Hestness; whether PPO/Kaplan ever had a venue.
