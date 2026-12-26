# Architecture slice: language modelling -> modern (Dec 2026) architectures

## How this was verified
- arXiv, export.arxiv.org are blocked for direct fetch in this session. Every reference below was looked up via WebSearch and matched on title + arXiv ID (and authors/dates where shown) in returned arXiv/ACL/JMLR listings or quoted excerpts. **I did not open the PDFs.**
- Tags: **[V]** = title/ID confirmed on the paper's own listing. **[V2]** = confirmed only via citing papers/secondary sources. **[U]** = from memory, not looked up; check before scripting. **[C]** = I computed it locally.
- arXiv URL = https://arxiv.org/abs/ID.
- 2026 model facts come from tech-report abstracts/excerpts, model cards, and Sebastian Raschka's gallery (https://sebastianraschka.com/llm-architecture-gallery/). This area moves monthly: re-check the "what models use" video the week it is scripted.

---------------------------------------------------------------------------
# PART A. What current open-weight models actually use (Dec 2026)

| Model (date) | Size total/active | Sequence mixer | Position | Residual | Other |
|---|---|---|---|---|---|
| DeepSeek-V3 (Dec 2024) 2412.19437 [V] | 671B/37B [U] | MLA everywhere | RoPE (decoupled) | plain | fine-grained MoE + shared expert, aux-loss-free balancing, MTP |
| gpt-oss (Aug 2025) 2508.10925 [V] | 120b/20b | alternating banded-window (128 tok) / dense | RoPE [U] | plain | MoE, SwiGLU |
| DeepSeek-V3.2 (Dec 2025) 2512.02556 [V] | as V3 | MLA + DSA (learned indexer, top-2048 tokens) | | plain | only architectural change vs V3.1 was DSA |
| GLM-5 (Feb 2026) 2602.15763 [V] | 744B | MLA + DSA | | plain | dense warm-up then sparse adaptation |
| Qwen3.5 (early 2026) model card [V2] | 397B/17B | 3 Gated DeltaNet : 1 gated attention | | plain | MoE |
| Gemma 4 (Apr 2026; report 2607.02770 [V]) | several | sliding window : global = 4:1 or 5:1, GQA, KV sharing across layers | RoPE local, p-RoPE (p=0.25) global | plain | QK-norm, RMSNorm, per-layer embeddings in E2B/E4B |
| Nemotron 3 Ultra (Jun 2026) 2606.15007 [V] | 550B/55B | hybrid Mamba + few attention layers | | plain | LatentMoE, 512 experts top-22, MTP |
| MiniMax-M2 (2025; report 2605.26494 [V]) | | **full attention in every layer**, deliberately | | plain | reverted from hybrid MiniMax-01 (2501.08313 [V]) |
| MiniMax M3 (mid 2026), MSA 2606.13392 [V] | ~428B/23B [V2] | block-sparse MSA over GQA, 57 of 60 layers | | | |
| DeepSeek-V4 (2026) 2606.19348 [V] | Pro 1.6T/49B; Flash 284B/13B | CSA (compress 4:1 + top-k) interleaved with HCA (compress 128:1, dense). **MLA dropped** | | **mHC** | Muon, MTP, 1M context |
| Kimi K3 (Jul 2026) 2607.24653 [V] | 2.8T/104B | 69 KDA (linear) + 24 Gated MLA of 93 layers | **NoPE** in MLA layers | **Attention Residuals** | 16 of 896 experts, "Stable LatentMoE" |
| Qwen3.8-Flash-Next (Aug 2026) 2608.30320 [V] | 125B/6B [V2] | Gated DeltaNet + full (later sparse) attention 3:1 | | 4-branch gated residual | preview of Qwen4 |
| DeepSeek-V4.1-Flash (Sep 2026) 2609.19969 [V] | 552B backbone / 16B decode, 8B prefill | CSA2; **Causal Encoder-Decoder** (20+20 layers) | | | 196B Engram n-gram lookup parameters |
| Inkling 2 Mini (Nov 2026, Thinking Machines) https://thinkingmachines.ai/news/inkling-2-mini/ | 26.4B | **looped**: 24 layers, middle 12 run 3 times | | | MoE |
| Amazon Ergo (Dec 2026) [V2 gallery] | 1.1T/55B | 48 sliding-window + 16 global GQA | RoPE local, **NoPE global** | plain | QK RMSNorm |
| Qwen4-35B-A3B (Dec 2026) [V2 NVIDIA card] | 35B/3B | 3 Gated DeltaNet : 1 Qwen Sparse Attention | | 4-stream gated hyper-connections | 20B n-gram table, MTP module, 1M context |
| Mistral 5 preview (Dec 2026) [V2 gallery/blog] | Nano 95B/7B; Flash 422B/24B | 32 Gated DeltaProduct + 8 sparse MQA of 40 (Nano) | NoPE (community/analyst sources only) | | 512 experts, latent MoE with shortcut |
| MiniMax-M4 (Dec 2026) 2612.11484 [V] | 2.74T/66B | MSA2 sparse in every layer, one shared KV head (MQA) | | | 4 of 384 experts |

Aggregates (Raschka): of 132 gallery cards, 92 GQA-family, 34 MLA-family, 44 sliding/global pattern, 12 DSA, 4 plain MHA (cumulative since 2024, categories overlap) https://sebastianraschka.com/llm-architecture-gallery/attention-mechanism-distribution/ . His Nov 10 2026 post "From Full to Hybrid Attention in LLMs" reports that in H2 2026 releases split roughly 50/50 between "some full-attention layers" and "no full-attention layers at all". https://sebastianraschka.com/blog/2026/full-to-hybrid-attention.html

**Still universal**: tokeniser + embedding -> stack of (mixer, MLP/MoE) blocks writing additively-ish into a stream -> norm -> unembed; pre-norm-style RMSNorm; GLU-type MLPs; QK-norm common; MoE for anything big; causal next-token objective.
**No longer safe to teach as "the" modern recipe**: full O(n^2) attention in every layer; RoPE everywhere; a single plain residual stream; MLA as the DeepSeek design (V4 removed it).

**Contested**: is hybrid/linear attention as good as full attention? Kimi Linear (2510.26692 [V]) claims a 3:1 hybrid beats full attention; critics note the baseline choice. MiniMax said hybrids matched on small benchmarks but showed clear deficits in multi-hop reasoning at scale, went full attention for M2, then moved to *sparse softmax* for M3/M4. A theory paper, 2611.39147 [V] (Ding, single author, one constructed function), argues top-k sparse attention has a representational bottleneck; its "why open models fall behind" subtitle is speculation. Closed frontier models do not disclose architecture: never claim "GPT/Claude/Gemini uses X".

---------------------------------------------------------------------------
# PART B. Topic notes
(a) papers (b) insight (c) hook (d) misconception (e) prerequisites (f) visual (g) verdict

## 1. Language modelling, Shannon, n-grams
(a) Shannon, "A Mathematical Theory of Communication", BSTJ 27, 1948 (https://people.csail.mit.edu/dmoshkov/courses/codes/shannon1948.pdf). Shannon, "Prediction and Entropy of Printed English", BSTJ 30, Jan 1951 (https://www.princeton.edu/~wbialek/rome/refs/shannon_51.pdf) [V]. Brants, Popat, Xu, Och, Dean, "Large Language Models in Machine Translation", EMNLP-CoNLL 2007 (https://research.google/pubs/large-language-models-in-machine-translation/) [V]. Deletang et al., "Language Modeling Is Compression", 2309.10668 [V].
(b) A language model is a conditional distribution over the next symbol; good prediction = good compression = low cross-entropy. Counting cannot scale because almost every long context is unseen.
(c) Shannon's 1948 second-order word sample "THE HEAD AND IN FRONTAL ATTACK ON AN ENGLISH WRITER..." (confirmed on a Stanford reproduction). 1951 guessing game: ~2.3 bits/letter with up to 8-letter statistics, about 1 bit/letter with 100 letters (range 0.6-1.3). Google in 2007 already titled a paper "Large Language Models": 2 trillion tokens, 300 billion n-grams. Possible trigrams over a 50,257 vocabulary = 1.27e14; 5-grams 3.2e23 [C]. Chinchilla 70B used as a compressor shrinks ImageNet patches to 43.4% of raw size (PNG 58.5%) and LibriSpeech to 16.4% (FLAC 30.3%).
(d) "Predicting the next word is trivial autocomplete." Predicting well may require modelling anything that generated the text. Opposite error: that low loss *proves* understanding. "LLM = 2020s term" is wrong too.
(e) Entropy, cross-entropy, MLE: viewer has these.
(f) Live guessing game: a hidden sentence revealed letter by letter, bar height = surprisal in bits. Then an n-gram context tree whose branches thin out to zero counts.
(g) LONG opener (perhaps with perplexity as a short companion).

## 2. Embeddings / word2vec
(a) Bengio, Ducharme, Vincent, Jauvin, "A Neural Probabilistic Language Model", JMLR 3:1137-1155, 2003 (https://www.jmlr.org/papers/v3/bengio03a.html) [V]. Mikolov, Chen, Corrado, Dean, 1301.3781 [V]; Mikolov, Sutskever, Chen, Corrado, Dean, 1310.4546 [V]. Critique: Nissim, van Noord, van der Goot, "Fair Is Better than Sensational", Computational Linguistics 46(2) 2020, https://aclanthology.org/2020.cl-2.7 [V]; Linzen 2016 "Issues in evaluating semantic spaces using word analogies" [V2; ID 1606.07736 not confirmed].
(b) Give words vectors so evidence is shared between similar contexts; this is the fix for n-gram sparsity. An embedding table is just a linear layer on one-hot inputs.
(c) king - man + woman = queen: the code excludes the three input words from the answer. Without that exclusion the nearest vector is often "king" itself.
(d) That the arithmetic is reliable; that LLM token embeddings are "the meaning". In an LLM the table is a context-free starting point and meaning is built through layers. Also individual axes are not interpretable.
(e) Topic 1; dot product/cosine; PCA (known).
(f) Show the analogy animation, then "turn off" the exclusion filter and watch the answer snap to king.
(g) MEDIUM. Teach skip-gram briefly; the point is 2003's idea and the honest analogy test. Drop GloVe/fastText.

## 3. RNN, LSTM, seq2seq, the bottleneck
(a) Hochreiter & Schmidhuber, "Long Short-Term Memory", Neural Computation 1997 [V2]; Gers, Schmidhuber, Cummins, "Learning to Forget", Neural Computation 12, 2000 [V]; Pascanu, Mikolov, Bengio 1211.5063 [V]; Sutskever, Vinyals, Le 1409.3215 [V]; Cho et al. 1406.1078 [V]; Cho et al. 1409.1259 [V].
(b) A recurrence carries history in a fixed-size state. Repeated multiplication kills/explodes gradients; LSTM's additive cell state is the first "residual highway". Seq2seq then forces a sentence through one vector.
(c) 0.9^100 = 2.7e-5, 1.1^100 = 1.4e4 [C]. Sutskever: reversing the source sentence noticeably improved translation (34.8 BLEU vs 33.3 phrase-based), a trick that reveals the bottleneck. Cho's plot: quality collapses with sentence length ("curse of sentence length"). Karpathy 2015 blog cells tracking quotes; the sentiment neuron 1704.01444 [V].
(d) The 1997 LSTM had a forget gate (it was added in 2000). "RNNs are dead": gated linear RNNs run in most layers of Qwen3.5/4, Kimi K3, Mistral 5. "Attention was invented for transformers".
(e) Topics 1-2, backprop.
(f) A suitcase of fixed size being packed with ever longer sentences; gradient as a signal passing 100 amplifiers.
(g) ONE video (medium-long), not two or three. Do not derive full LSTM equations; keep three ideas: state, additive path, bottleneck. **It earns its keep because linear attention and attention residuals call back to it.**

## 4. Bahdanau attention
(a) Bahdanau, Cho, Bengio 1409.0473 [V] (Sep 2014, ICLR 2015).
(b) Don't compress: keep every encoder state and let the decoder take a learned weighted average, chosen anew each step. For a statistician: Nadaraya-Watson kernel regression with a learned similarity.
(c) The English-French alignment heat map with the reversed-order noun phrase ("European Economic Area" -> "zone economique europeenne") [figure detail U]. Gains largest for long sentences.
(d) That attention began with "Attention Is All You Need". 2017's contribution was removing the recurrence. Also that attention maps are explanations: Jain & Wallace 1902.10186 [V].
(e) Topic 3. (f) Beam of light from each output word onto source words, side by side with the suitcase. (g) MEDIUM; could be merged with 3 as a two-part story, but separate is better.

## 5. Tokenisation
(a) Sennrich, Haddow, Birch 1508.07909 [V] (adapts Gage 1994 compression). Land & Bartolo "Fishing for Magikarp" 2405.05417 [V]; Rumbelow & Watkins LessWrong Feb 2023 "SolidGoldMagikarp" [V2]. Singh & Strouse "Tokenization counts" 2402.14903 [V]. Petrov et al. 2305.15425 [V2]. Byte-level: ByT5 2105.13626 [V]; Byte Latent Transformer 2412.09871 [V]; H-Net "Dynamic Chunking for End-to-End Hierarchical Sequence Modeling" 2507.07955 [V], ICLR 2026.
(b) Greedily merge the most frequent adjacent pair. Tokens are a frequency-based compression, fixed before the model is trained.
(c) Checkable BPE by hand [C]: {low x5, lower x2, newest x6, widest x3}: merges e+s (9), es+t (9), est+_ (9), l+o (7), lo+w (7), n+e (6), ne+w (6), new+est_ (6) (ties exist at steps 1,2,4,6,7: declare the tie rule on screen).
 Real tokenisers [C, gpt-tokenizer npm]:
 - "strawberry" alone = st|raw|berry (GPT-2/GPT-4o) or str|aw|berry (GPT-4). **But " strawberry" with a leading space, as it appears mid-sentence, is ONE token.** The popular 3-piece graphic is therefore misleading for "How many r's in strawberry?".
 - "1234567" -> 123|45|67 (GPT-2), 123|456|7 (GPT-4/4o): digit groups misaligned with place value. "1,234,567" aligns. Singh & Strouse report GPT-4 8-shot addition 84.4% -> 98.9% with right-to-left grouping [V2 number].
 - " SolidGoldMagikarp" is a single GPT-2 token; 5 tokens in GPT-4/4o.
 - Greeting "Hello, how are you today?": 7 tokens. Hindi equivalent: 36 (GPT-2) -> 24 (GPT-4) -> 10 (GPT-4o). Arabic 24 -> 18 -> 8. Great animated bar chart, and it shows unfairness is a design choice that improved.
(d) Tokens are words/morphemes; tokenisation "explains" all counting/arithmetic failures (it is a contributor: models can spell most words). "Tokeniser-free is about to take over": as of Dec 2026 I found no frontier-scale adoption; results are academic (BLT matched Llama 3 up to 8B params/4T bytes).
(e) Topic 1. (f) Text with coloured blocks fusing as merges are applied; glitch token as an embedding that never moved from initialisation.
(g) MEDIUM-LONG for BPE + failures. SHORT separate one, much later, on byte-level/dynamic chunking.
Contested: Magikarp explanation (token in tokeniser data, near-absent in training data) is well supported; still phrase "likely".

## 6. Self-attention: Q, K, V
(a) Vaswani et al. 1706.03762 [V].
(b) Each token emits a question, a label and a payload; softmax of match scores routes payloads. It is differentiable soft dictionary lookup, computed for all positions in parallel, and content-dependent weights are what an MLP/conv lacks.
(c) sqrt(d) demo [C]: random normal q,k, 10 keys, mean largest attention weight: d=4: .48 unscaled / .30 scaled; d=64: .87/.32; d=512: .95/.32; d=4096: .98/.32. Paper: 28.4 BLEU En-De, 41.8 En-Fr after 3.5 days on 8 GPUs (v7).
(d) Q, K, V are three different inputs (all are linear maps of the same vector in self-attention); that a hand-labelled "query = what I am looking for" is literally what heads do; that attention is nonlinear in the values (given the pattern it is linear in values).
(e) 4, 5, softmax. (f) Full 5-token numeric example with d=2 so every dot product is drawn as a projection; mask appears as future tokens go dark.
(g) LONG, probably two parts (mechanics; causal masking + why sqrt(d) + training all positions at once).

## 7. Multi-head attention
(a) 1706.03762; Michel, Levy, Neubig "Are Sixteen Heads Really Better than One?" 1905.10650 [V]; Elhage et al. "A Mathematical Framework for Transformer Circuits" 2021 https://transformer-circuits.pub/2021/framework/ [V].
(b) Several low-rank attention patterns run in parallel and *add* into the stream. OV circuit (what is moved) and QK circuit (from where) are separable.
(c) Many heads can be pruned after training with little loss (Michel).
(d) Heads cost more compute (total width is split, so roughly the same); each head has a clean human role; "concatenate then project" vs "sum of heads" being different (identical).
(e) 6. (f) Heads as separate translucent arc diagrams stacked over the sentence. (g) MEDIUM, merge with 6 part 2 if tight.

## 8. MLP blocks and GLU
(a) Geva, Schuster, Berant, Levy 2012.14913 [V] (EMNLP 2021). Shazeer "GLU Variants Improve Transformer" 2002.05202 [V2 listing; famous "divine benevolence" line confirmed by 2602.14495 [V], a 2026 paper claiming GLUs scale asymptotically faster]. 
(b) Per-token nonlinear processing; reads as key-value memory: rows detect patterns, columns write. GLU multiplies a feature by a learned gate.
(c) Two thirds of GPT-3's parameters are in MLPs, 116.0B of 174.6B [C]. SwiGLU's odd "8/3" width is just what keeps parameters equal with three matrices (8/3 x 4096 = 10,923 -> rounded).
(d) "Attention is all you need": without skips and MLPs, attention outputs collapse to rank 1, Dong, Cordonnier, Loukas 2103.03404 [V]. Also "facts are stored in one neuron".
(e) 6. (f) Rank-collapse animation: token vectors in 3D converging to a line without skips/MLPs. (g) MEDIUM; SwiGLU goes in as the last 2 minutes or a SHORT.

## 9. Residual stream
(a) He et al. 1512.03385 [V2]; Elhage 2021; Dong et al. 2103.03404.
(b) The model's state is a running sum; layers read and write by projection. Lets you talk about depth as iterative refinement.
(c) Path counting: with L residual layers there are 2^L paths. Logit lens (nostalgebraist, 2020 [U]) reading intermediate predictions.
(d) Diagram error: drawing the residual as a small bypass around big layers. It is the main road and layers are side streets.
(e) 6-8. (f) A river/bus running left to right, blocks dipping in; logit lens readout changing layer by layer. (g) MEDIUM and pivotal. Everything in Part "2026" refers back.

## 10. Normalisation
(a) Ba, Kiros, Hinton 1607.06450 [V]; Xiong et al. 2002.04745 [V] (ICML 2020); Zhang & Sennrich RMSNorm 1910.07467 [V]; Zhu et al. "Transformers without Normalization" 2503.10622 [V] (DyT = tanh(ax)).
(b) Keep the vector's scale controlled so depth trains; where the norm sits relative to the skip decides whether the identity path is clean. Post-LN has large gradients near the output at init, hence warm-up.
(c) The famous 2017 figure is post-norm; essentially no one trains it that way now. RMSNorm drops the mean and reports 7-64% faster normalisation run time.
(d) That LN is "batchnorm for text"; that it normalises across the sequence (it is per token); that norm reduces "internal covariate shift" as settled fact; that normalisation is indispensable (DyT). "Pre-norm won, end of story": sandwich/post-sublayer variants are back (Gemma, OLMo 2 [U], Trinity depth-scaled sandwich norm 2602.17004 [V]).
(e) 9. (f) Geometric: LN = project off the all-ones direction, then onto a sphere; RMSNorm = sphere only. (g) SHORT-MEDIUM.

## 11. Position: sinusoidal -> RoPE -> long-context extension -> NoPE
(a) 1706.03762; Su et al. RoFormer 2104.09864 [V]; Chen et al. Position Interpolation 2306.15595 [V]; Peng et al. YaRN 2309.00071 [V]; Haviv et al. 2203.16634 [V] and Kazemnejad et al. 2305.19466 [V] (no positional encoding works in causal decoders); Gelberg et al. DroPE 2512.12167 [V]; Du et al. "RoPE Distinguishes Neither Positions Nor Tokens in Long Contexts, Provably" 2605.15514 [V].
(b) Attention is permutation-equivariant, so order must be injected. RoPE rotates q and k by position; the dot product then depends only on relative offset. Extension = slow the clocks down.
(c) RoPE wavelengths for 64 dims: base 1e4 from 6.3 tokens to ~47k; base 1e6 up to ~4M [C]. PI: LLaMA 2k -> 32k with ~1000 fine-tuning steps. NTK-aware scaling came from a Reddit post by "bloc97", cited in the YaRN paper.
(d) "Transformers without PE are bags of words": false for causal decoders, the mask leaks position. True for encoders. "RoPE = absolute" / "RoPE = purely relative": it applies absolute rotations with a relative effect. "RoPE automatically decays with distance": 2605.15514 disputes the locality. "1M context window = can use 1M tokens".
(e) 6; rotation matrices/complex numbers. (f) Many clock hands at different speeds; the angle between two hands is constant when both tokens shift. Best visual in the whole series.
(g) LONG for sinusoidal->RoPE. SHORT/MEDIUM for context extension + NoPE. **2026 update is essential**: NoPE in global/softmax layers is now mainstream (Kimi K3, Amazon Ergo, Muse Glimmer/Spark Open, Trinity, Mistral 5) because local RoPE or recurrent layers already carry order.

## 12. Unembedding and sampling
(a) Holtzman et al. 1904.09751 [V] (ICLR 2020). Schaeffer et al. "Min-p, Max Exaggeration" 2506.13681 [V], critique of min-p (Nguyen et al. "Turning Up the Heat" 2407.01082 [U id]). He & Thinking Machines "Defeating Nondeterminism in LLM Inference", Sep 2025 [V2].
(b) The final vector is compared to every token's direction; temperature rescales logits; the model outputs a distribution, *we* choose.
(c) Most likely sequence is bad text: beam search degenerates into loops. A coin with p=.6 heads: the most likely 100-flip string is all heads, yet it is wildly atypical (typical set; statistician-friendly).
(d) Temperature = creativity; temperature 0 = deterministic (in practice batch-size dependent kernels change results); softmax probabilities = calibrated confidence in truth; min-p's superiority (contested, reanalysis finds none with equal tuning).
(e) 1, 9. (f) Slider morphing the distribution with truncation cutoffs; typical set vs mode.
(g) MEDIUM. Can come early, as it lets the viewer "generate" with the n-gram model.

## 13. Assembly + parameter counting
(a) 2005.14165 [V] GPT-3; GPT-2 report (Radford et al. 2019) [U].
(c) Exact [C]: GPT-2 small = 124,439,808 with V=50257,T=1024,d=768,L=12: token embed 38,597,376; position 786,432; attention 28,348,416; MLP 56,669,184; LN 38,400. GPT-2 XL 1,557,611,200. GPT-3 = 174.60B: embed 0.62B, attention 57.99B (33.2%), MLP 115.97B (66.4%). Viewer can check with `sum(p.numel())`. Neat: embedding is 31% of GPT-2 small, .4% of GPT-3. (GPT-2 small was originally advertised as 117M; later corrected [U].)
(d) Parameter count = file of facts; parameters grow with context length (only for learned position embeddings).
(b) params/layer ~ 12 d^2. (f) Treemap that rescales as d and L slide. (g) LONG "build GPT end to end", counting woven in. Also mention: GPT-3 already alternated dense and locally banded sparse layers, so "sparse attention" is not a new idea.

## 14. Induction heads and in-context learning
(a) Olsson et al. 2209.11895 [V]; Elhage 2021; Yin & Steinhardt "Which Attention Heads Matter for In-Context Learning?" 2502.14010 [V] (ICML 2025); Todd et al. "Function Vectors" 2310.15213 [V]; Singh et al. transience 2311.08360 [V]; von Oswald et al. 2212.07677 [V] vs Shen, Mishra, Khashabi 2310.08540 [V].
(b) Two heads in two layers compose: previous-token head writes "I follow A", induction head searches for that and copies. Needs >=2 layers.
(c) Repeat a random token string twice: loss is high on the first copy, near zero on the second. Loss-curve bump at ~2.5-5e9 tokens coincides with ICL gain. GPT-3's few-shot paper as the historical surprise.
(d) "Induction heads *are* in-context learning": outdated. The original authors say evidence is only correlational for large models, and Yin & Steinhardt find few-shot ICL is driven mainly by function-vector heads, more so in bigger models. "ICL is gradient descent": shown for constructed linear settings; open/contested for real LLMs. "ICL updates weights": no.
(e) 6, 7, 9. (f) Trace the two hops as moving arrows on "Mr Dursley ... Mr D->ursley"; two-row token/loss heat strip.
(g) LONG; one of the best videos. 

## 15. Causal vs encoder vs encoder-decoder
(a) Devlin et al. 1810.04805 [V]; Raffel et al. T5 1910.10683 [V]; ModernBERT 2412.13663 [V].
(b) Same block, different mask and objective: what may each token see?
(c) BERT cannot generate naturally; it is still used in retrieval/classification. Twist: DeepSeek-V4.1-Flash (Sep 2026) is a **causal encoder-decoder**, 20+20 layers, 8B active in prefill vs 16B in decode, motivated by inference cost, so encoder-decoder is back for a different reason.
(d) BERT is obsolete; decoder-only won because it understands better (simplicity, every-token loss, KV caching, one objective are the usual reasons: partly interpretive).
(f) Three mask matrices morphing. (g) SHORT-MEDIUM. 

## 16. QK-norm, gated attention, attention sinks
(a) Henry et al. 2010.04245 [V]; Dehghani et al. ViT-22B 2302.05442 [V]; Xiao et al. StreamingLLM 2309.17453 [V]; Qiu et al. Gated Attention 2505.06708 [V] (NeurIPS 2025 best paper).
(b) Softmax must sum to 1, so a head with nothing to do dumps attention on the first token. QK-norm bounds logits; an output gate lets the head say "nothing".
(c) Baseline puts 46.7% of attention on token one; with a gate, 4.8%. StreamingLLM: keeping a few first tokens makes a sliding cache stable over 4M tokens.
(d) High attention = important token. (e) 6, 10. (f) All arcs streaming to token 1; add gate, arcs vanish. (g) SHORT-MEDIUM, high charm. The KV-cache prerequisite is light.

## 17. KV-cache-motivated attention: MQA, GQA, MLA
(a) Shazeer MQA 1911.02150 [V]; Ainslie et al. GQA 2305.13245 [V]; DeepSeek-V2 2405.04434 [V].
(b) The constraint is memory traffic at inference, not arithmetic. Share KV heads, or store a low-rank latent and expand it.
(c) [C] 80 layers, head dim 128, fp16: 64 KV heads = 2.62 MB/token, 344 GB at 128k; 8 KV groups = 0.33 MB, 43 GB. V3-shaped MLA (576 numbers x 61 layers, fp16) = 70 KB/token, 9.2 GB. DeepSeek-V2's per-token cache equals GQA with 2.25 groups; its Table 9: 860.2K vs 34.6K elements (MLA 4% of MHA).
(d) The quoted "93% saving" is vs DeepSeek 67B as a whole model, not MLA vs MHA. "GQA is an approximation that hurts"; "MLA is the endpoint" (V4 dropped it; MiniMax-M4 and Mistral 5 went to a *single* KV head).
(e) KV cache **must** come first (inference slice). (f) Per-token stack of slabs shrinking under each scheme, scaled to a GPU's memory bar. (g) MEDIUM-LONG.

## 18. Sliding-window and sparse attention
(a) Beltagy et al. Longformer 2004.05150 [V]; Mistral 7B 2310.06825 [V]; Yuan et al. NSA 2502.11089 [V] (ACL 2025 best paper); DeepSeek-V3.2 2512.02556 [V]; DeepSeek-V4 2606.19348 [V]; MSA 2606.13392 [V].
(b) Two families: fixed patterns (windows + occasional global) and learned retrieval (cheap scorer picks which tokens get real attention). NSA added "train with it from the start".
(c) At L=128k with k=2048, each query reads 1/62 of the context. V4 at 1M tokens: HCA 128:1 leaves ~8,192 summary entries; claims 27% FLOPs and 10% KV cache of V3.2. DSA's indexer is still O(L^2), just a tiny constant.
(d) "k layers of window W see k x W tokens" (stated for Mistral, 32 x 4096 = 131k). Guangxuan Xiao, Aug 2025, argues the effective range is O(W) because residuals dilute it: https://guangxuanx.com/blog/stacking-swa.html [V]. A theoretical/analytic argument, but persuasive. "Sparse = linear time" (not DSA).
(e) 17, 11. (f) Attention matrix as a pixel grid with bands, then a spotlight picking columns. (g) LONG (or medium x2).

## 19. Linear attention, SSMs, hybrids
(a) Katharopoulos et al. 2006.16236 [V]; Schlag, Irie, Schmidhuber 2102.11174 [V]; Gu, Goel, Re S4 2111.00396 [V]; Gu & Dao Mamba 2312.00752 [V]; Dao & Gu Mamba-2 2405.21060 [V]; Yang et al. DeltaNet 2406.06484 [V2], Gated DeltaNet 2412.06464 [V]; Kimi Linear 2510.26692 [V]; Mamba-3 2603.15569 [V]; Jelassi et al. "Repeat After Me" 2402.01032 [V2]; Jamba 2403.19887 [V2].
(b) Remove softmax and reorder the brackets: Q(K^T V) instead of (QK^T)V. The sum of k v^T is a fixed-size matrix memory updated recurrently: a transformer that is an RNN. Overwriting well is the hard part.
(c) **Ideal for this viewer**: the delta rule W <- W - eta (W k - v) k^T is exactly one online least-squares (Widrow-Hoff/LMS) gradient step on ||Wk - v||^2. The model does online regression inside its forward pass. Kimi reports up to 6.3x decoding throughput. Fixed state cannot copy arbitrarily long strings (pigeonhole).
(d) "Mamba is a transformer killer" and "Mamba is dead": both wrong; hybrids won, typically 3 recurrent : 1 attention. "SSMs are a different species": Mamba-2 shows they are gated linear attention family. 
(e) 3, 6, 17; helpful: least squares. (f) Matrix as heat map being written with outer products until it smears; delta rule erases before writing. (g) LONG on linear attention -> delta rule; MEDIUM on Mamba/hybrids. Skip HiPPO/S4 theory except one line. This order (linear attention first, SSM second) reverses the historical teaching but is far easier.
Contested: see Part A.

## 20. Mixture of Experts
(a) Shazeer et al. 1701.06538 [V]; Fedus, Zoph, Shazeer Switch 2101.03961 [V]; Mixtral 2401.04088 [V]; DeepSeekMoE 2401.06066 [V]; Wang et al. aux-loss-free 2408.15664 [V]; DeepSeek-V3 2412.19437 [V]. Interpretation: 2604.09780 "The Myth of Expert Specialization in MoEs" [V].
(b) Decouple parameters (knowledge) from FLOPs per token. Router picks top-k; the trouble is collapse and load balance.
(c) Active fraction shrinking: Mixtral 2 of 8 -> Kimi K3 16 of 896, 104B of 2.8T active (3.7%). Fine-grained combinatorics: C(8,2)=28 vs C(16,4)=1820. Aux-loss-free balancing is a bias nudged up/down like a thermostat.
(d) Experts are "the law expert, the code expert": Mixtral's own analysis found little domain specialisation, more syntax; routing is per token, per layer. It is not ensembling and not separate models. It does not save memory. Nuance: later work finds fine-grained feature specialisation, so "no specialisation at all" is also wrong.
(e) 8. (f) Sorting office with parcels; load bars rebalancing as bias shifts. (g) LONG, or 2 (idea + balancing/fine-grained/latent MoE).

## 21. Hyper-connections, mHC, attention residuals
(a) Zhu et al. Hyper-Connections 2409.19606 [V] (ICLR 2025); mHC 2512.24880 [V] (DeepSeek); Kimi Team Attention Residuals 2603.15031 [V].
(b) After ten years the plain x + f(x) is being replaced in production. HC: several parallel streams with learned mixing. mHC: constrain mixing to doubly stochastic matrices (Sinkhorn-Knopp) so nothing blows up. AttnRes: each layer *attends over earlier layers' outputs*.
(c) The rhyme: a residual sum over depth is like an RNN state over time, a fixed-size summary. AttnRes does to depth what Bahdanau did to time. Stability: gain 1.05 per layer over 60 layers = 18.7x [C]; products of doubly stochastic matrices stay doubly stochastic. Reported composite gain ~3000 (HC) vs ~1.6 (mHC); 6.7% training overhead [both secondary, check paper body].
(d) That residual connections are solved. Caution: evidence is mostly from the labs themselves; adopted in DeepSeek-V4, GLM-5.3-Flash, Qwen4 (HC family) and Kimi K3 (AttnRes), but Gemma 4, Ergo and others keep plain residuals.
(e) 9, 10, 4. (f) One river splitting into four braided channels; then arcs from a layer back to all earlier ones. (g) MEDIUM-LONG, late capstone. Two years ago this would be a footnote; now core.

## 22. Multi-token prediction
(a) Gloeckle et al. 2404.19737 [V]; DeepSeek-V3 2412.19437 [V].
(b) Extra heads predict tokens further ahead: richer training signal, and free drafts for speculative decoding.
(c) V3: 85-90% acceptance of the second token, ~1.8x TPS. Gloeckle: up to 3x inference speed with 4-token heads.
(d) The model now "outputs several tokens at once" in normal use; the tokens are drafts that are verified. Quality gains at small scale vs production use mostly as a draft module: not the same claim.
(e) Speculative decoding (inference slice). (g) SHORT, attached to or immediately after speculative decoding.

## 23. Diffusion language models
(a) Sahoo et al. MDLM 2406.07524 [V]; Arriola et al. Block Diffusion 2503.09573 [V]; Nie et al. LLaDA 2502.09992 [V]; DiffusionGemma Technical Report 2608.00146 [V]; Berglund et al. Reversal Curse 2309.12288 [V].
(b) Generate by unmasking in any order, many tokens per step; trained as BERT with a random masking rate, which is a bound on likelihood. 
(c) DiffusionGemma (26B MoE, Jun 2026, converted from Gemma 4) is up to ~4x faster but Google itself reports a quality penalty. LLaDA beats GPT-4o on reversed poem completion; "Block Boundary Curse" 2612.13531 [V] shows blockwise versions bring the reversal curse back.
(d) It adds Gaussian noise to text (it masks); fewer steps always = cheaper; it removes order entirely; it is about to replace AR. Open niche, speed-driven.
(e) 15 (masking), 12. Gaussian image diffusion is *not* a prerequisite. (f) Sudoku/crossword filling in vs a typewriter. (g) MEDIUM, optional-frontier.

## 24. Other 2025-26 ideas worth a mention
- **Engram / conditional memory** 2601.07372 [V]: hashed n-gram embedding lookup beside MoE; reported optimum 20-25% of sparse budget. Shipped in DeepSeek-V4.1-Flash (196B parameters) and as a 20B n-gram table in Qwen4-35B. **n-grams from video 1 return in 2026**: beautiful callback. Fold into MoE part 2 or a SHORT.
- **Looped transformers**: weight-shared depth; Inkling 2 Mini (Nov 2026) is the clear open release. Tie to reasoning/latent thought; SHORT; survey https://www.preprints.org/manuscript/202610.1404 [V]. Claims about closed models (e.g. OpenAI "Astra") unverified.
- **Latent MoE** (Nemotron 3 Super/Ultra, Kimi K3, Mistral 5): experts work in a narrower space so you can have more of them. One minute in MoE video.
- **Cross-layer KV sharing** (Gemma 4, CSA2): one minute in #17.
- Drop: Performer/Linformer/Reformer, ALiBi (one line), GloVe, MoBA, S4 derivations, per-layer embeddings, pRMSNorm.

---------------------------------------------------------------------------
# PART C. Recommended order (~22-24 videos in this slice)
Act 1, Prediction: 1 LM & Shannon (L) | 2 embeddings (M) | 5 tokenisation (M-L) | 12 sampling (M; could follow 1 or wait for 13)
Act 2, Memory: 3 RNN & bottleneck (M-L) | 4 Bahdanau (M)
Act 3, Transformer: 6a attention mechanics (L) | 6b masking, scaling, multi-head (M-L) | 9 residual stream (M) | 8 MLPs + rank collapse + GLU (M) | 10 normalisation (S-M) | 11 position/RoPE (L) | 13 assemble & count GPT-2 (L) | 15 three masks (S-M) | 14 induction heads/ICL (L)
[then pretraining/scaling, and inference basics from other slices: KV cache is a hard prerequisite]
Act 4, Pressure of cost: 17 MQA/GQA/MLA (M-L) | 16 sinks & gates (S-M) | 11b long context, NoPE (S-M) | 18 windows & sparse (L) | 19a linear attention & delta rule (L) | 19b Mamba & hybrids (M) | 20a MoE (L) | 20b balancing, fine-grained, Engram (M) | 22 MTP (S)
Act 5, Rethinking: 21 beyond residuals (M-L) | 23 diffusion LMs (M) | byte-level (S) | loops (S) | capstone "Read a 2026 model card" (L): take one config (e.g. Kimi K3 or DeepSeek-V4) and explain every line.

Unifying thread for the whole slice: **"what fits through the bottleneck?"** Fixed state over time (RNN -> attention -> linear attention brings it back), fixed state over depth (residual -> AttnRes), fixed memory bandwidth (KV cache -> GQA/MLA/sparse), fixed compute (MoE).

# PART D. Myths to correct on screen
1. king-man+woman=queen works unaided. No, inputs are excluded.
2. "strawberry" is always 3 tokens. With a leading space it is one.
3. Attention started in 2017. 2014.
4. Original LSTM had a forget gate. 2000.
5. Attention weights = explanation / importance. Sinks and 1902.10186.
6. "Attention is all you need". Rank collapse; 2/3 of parameters are MLP.
7. No position encoding = bag of words. Not in causal decoders; NoPE is now mainstream in global layers.
8. Windows stack to L x W reach. Effective range far shorter.
9. Induction heads = ICL; ICL = gradient descent. Outdated / unproven.
10. MoE experts are subject specialists.
11. MLA saves 93% vs MHA. That number is against a different model.
12. Mamba vs transformer as rivals. Hybrids.
13. Temperature 0 is deterministic.
14. Residual connections/RoPE/full attention are settled. Not in 2026.
15. Encoder-decoder is dead. DeepSeek-V4.1-Flash.

# PART E. Items to check at the primary source before scripting
- mHC 3000 vs 1.6 and 6.7% (body of 2512.24880); GPT-4 84.4->98.9% (2402.14903); Petrov 15x figure; Bahdanau figure example; Linzen arXiv ID; min-p arXiv ID; DeepSeek-V4 expert counts (sources conflict: 256/384 vs 896) and V4 layer schedule; Mistral 5 NoPE; Qwen4 internals; gpt-oss details; anything tagged [U]/[V2].
- Key secondary sources: https://sebastianraschka.com/llm-architecture-gallery/ ; https://magazine.sebastianraschka.com/p/visual-attention-variants ; https://magazine.sebastianraschka.com/p/recent-developments-in-llm-architectures ; https://huggingface.co/blog/deepseekv4 ; https://huggingface.co/blog/mlabonne/qwen35
