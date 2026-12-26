# Pretraining, scaling, and systems: research notes (compiled 2026-12-26)

## How references were verified (read first)
- arXiv, METR and other sites were NOT directly fetchable from this sandbox (network allowlist). Verification was through a search index returning arXiv/USENIX/Epoch pages plus extracted text.
- [V] = title + ID/URL (and at least lead author) returned by the search index from the primary page. Numbers next to a [V] item came from index excerpts, not from my reading the PDF. Re-check a number against the PDF before it appears on screen.
- [S] = secondary source only. [M] = from my own memory, not confirmed. [C] = I computed it here.
- Contested = live disagreement in the literature.

## 0. Recommended order (17 core videos, 3 optional)
Prereqs from other slices: tokenisation, transformer block, attention, softmax/sampling. P = pretraining, S = scaling, H = hardware/training systems, I = inference.

| # | Video | Length | Needs |
|---|---|---|---|
| P1 | Prediction is compression (cross-entropy, perplexity, bits/char) | Long 20-25m | tokens, softmax |
| P2 | Keeping the signal alive (backprop refresher, init, norm, residuals) | Medium 15m | block diagram |
| P3 | From SGD to Adam(W) | Medium-long 18m | P2 |
| P4 | Muon: updating a matrix as a matrix | Medium 15m | P3, SVD |
| P5 | Conducting a training run: warmup, decay, batch size, loss spikes | Medium 15m | P3 |
| P6 | What the internet looks like to a model (data pipeline) | Long 20m | P1 |
| S1 | What the books got wrong: double descent (stats bridge) | Medium 15m | bias-variance |
| S2 | Grokking | Medium-long 18m | S1, transformer |
| S3 | How much does a model memorise? | Medium 12m | P1, S1, P6 |
| S4 | The straight line: scaling laws, Kaplan to Chinchilla | Long 25m | P1, P6 |
| S5 | After Chinchilla: inference-aware scaling, data wall, synthetic data | Medium 15m | S4 |
| S6 | Is emergence real? | Short 10m | S4 |
| H1 | FLOPs, bytes, and the roofline: why GPUs wait | Medium 15m | matmul |
| H2 | One model, ten thousand GPUs (data/tensor/pipeline, FSDP/ZeRO) | Long 22m | H1, P3 |
| H3 | Fewer bits: mixed precision and quantisation | Medium 15m | H1 |
| H4 | What a training run costs | Short 8-10m | S4, H1 |
| I1 | Why output tokens cost more: prefill, decode, KV cache | Long 20m | attention, H1 |
| I2 | Serving a million users: batching, paged + prefix cache, disaggregation | Medium 18m | I1 |
| I3 | Speculative decoding | Short 10m | I1 |
| X | muP; mid-training; distillation; FlashAttention | see each section | |

Placement advice
- S1-S2 work equally well EARLY in the series as an on-ramp from classical ML; S2 needs only a one-layer transformer.
- Put H1 before I1; the roofline is the single idea that makes all of inference make sense.
- Distillation: put its video in the post-training block. Mid-training: use as the closing chapter of P6 or as the bridge into post-training.

Merge/drop
- MERGE: perplexity into P1. Init + backprop at scale. LR schedule + batch size + spikes. Mixed precision + quantisation (same number formats, two uses). Memorisation could merge with S1 if short of budget. FlashAttention into H1/I1 (5 min, as the best example of "count bytes, not FLOPs"). Prefix caching + disaggregation into I2.
- DEMOTE to an "advanced" short: muP, edge of stability.
- DROP as standalone: data-mixing optimisers (DoReMi/RegMix), ZeRO stage 1/2/3 taxonomy, specific quantisation algorithms (GPTQ/AWQ), Shampoo/SOAP etc. One line each.

---
## 1. Cross-entropy, perplexity, compression
(a) [V] Shannon, "Prediction and Entropy of Printed English", Bell System Technical Journal, Jan 1951 (nokia.com/bell-labs publication page). [V] Deletang et al., "Language Modeling Is Compression", arXiv 2309.10668, ICLR 2024. Hutter Prize: hutter1.net/prize, epoch.ai/data/hutter-prize.
(b) Cross-entropy is literally the file size you would get using the model as the predictor in an arithmetic coder. Lowering loss = compressing text better. Perplexity = exp(loss) = effective number of equally likely choices.
(c) Hooks
 - Untrained model over GPT-2's 50,257-token vocab: loss = ln 50257 = 10.82 nats [C]. Every training curve starts at a value you can predict beforehand.
 - Shannon had humans guess the next letter: about 1 bit/letter once ~100 letters of context are used (vs ~2.3 with 8 letters). (0.6-1.3 bounds commonly quoted: [M].)
 - 2026 STORY: Hutter Prize progress was ~5% total from 2019 to May 2026; June-July 2026 tripled that to ~15% (Epoch). Record 100,424,672 bytes for 1 GB of Wikipedia (Vladimir Ivanov, fx2-cmix-T, 24 Jul 2026) = 0.80 bits/char [C]. The new ingredient: a tiny (~6M-param) transformer pre-overfitted to the file, weights shipped 4-bit inside the archive [S: mailing list / Taco Cohen post]. Archive cost includes the model = minimum description length made physical.
 - Chinchilla-70B compresses ImageNet patches to 43.4% (PNG 58.5%) and LibriSpeech to 16.4% (FLAC 30.3%).
 - NEWS HOOK: 22 Nov 2026 OpenAI's Jakub Pachocki published held-out log-perplexity for OpenAI base models since GPT-3.5 and proposed cross-lab limits stated in perplexity. Cross-entropy is now a policy quantity. See section 8.
(d) Misconceptions: "perplexity is comparable across models" (only for same tokeniser and same text; use bits/byte). "Lower loss = better assistant". "Chinchilla beats PNG" ignores the model's own size (paper's adjusted rate is much worse).
(e) Needs entropy, softmax. Viewer knows MLE: show cross-entropy = MLE = KL + entropy in 60 s.
(f) Visual: a sentence as bars, each token's width proportional to -log2 p; arithmetic coding interval zooming in; surprising words glow.

## 2. Backprop at scale, init, signal propagation
(a) [V] Glorot & Bengio 2010, AISTATS (proceedings.mlr.press/v9/glorot10a). [V] He, Zhang, Ren, Sun 2015, "Delving Deep into Rectifiers", arXiv 1502.01852. [V] Schoenholz, Gilmer, Ganguli, Sohl-Dickstein, "Deep Information Propagation", arXiv 1611.01232, ICLR 2017.
(b) A deep net is a long product; anything not multiplying by ~1 per layer vanishes or explodes. Init, normalisation, and residuals are three ways to keep that factor near 1.
(c) 0.9^100 = 2.7e-5; 1.1^100 = 1.4e4 [C]. He et al.: a 30-layer net converges with their init and does not with Xavier.
(d) "Init solves it." In modern LLMs normalisation + residual streams do most of the work; init/LR scaling then matters for transfer across sizes (muP). Backprop is not a learning rule, only a way to get gradients; cost is about 2x the forward pass (hence 6ND = 2 fwd + 4 back).
(e) Chain rule, variance of sums.
(f) Activation histograms flowing through 100 layers, a dial for weight scale; three regimes.

## 3. muP (optional short)
(a) [V] Yang, Hu et al., "Tensor Programs V", arXiv 2203.03466. [V] "Don't be lazy: CompleteP enables compute-efficient deep transformers", arXiv 2505.01618. [V] Dec 2026: "Hyperparameter Transfer for Muon under CompleteP", arXiv 2612.32809 (small scale only).
(b) Scale init and per-layer LR with width so the size of each layer's update stays constant; then the best LR for a tiny model is the best LR for a huge one.
(c) Tuned a ~40M proxy and transferred to 6.7B GPT-3; tuning cost 7% of pretraining. Caveats: the comparison run differed in position encoding/precision. CompleteP claims 12-34% compute savings.
(d) "muP removes tuning" / "everyone uses it". I found no solid public evidence on universal production use. Treat adoption as unknown.
(f) U-shaped loss-vs-LR curves: standard param valleys slide left with width; muP valleys line up. (The best single picture; can be 5 minutes.)

## 4. Optimisers
(a) [V] Kingma & Ba, "Adam", arXiv 1412.6980, ICLR 2015. [V] Loshchilov & Hutter, "Decoupled Weight Decay Regularization", arXiv 1711.05101, ICLR 2019. Muon: Keller Jordan et al., blog 2024, kellerjordan.github.io/posts/muon (URL via BibTeX in repo) + [V] Liu et al. (Moonshot), "Muon is Scalable for LLM Training", arXiv 2502.16982; [V] Bernstein & Newhouse, "Old Optimizer, New Norm", arXiv 2409.20325.
 Evidence papers: [V] Kunstner et al. "Noise Is Not the Main Factor...", 2304.13960 (ICLR 2023); [V] Kunstner et al. "Heavy-Tailed Class Imbalance...", 2402.19449 (NeurIPS 2024); [V] Wen et al. "Fantastic Pretraining Optimizers...", 2509.02046 and part II (Hyperball) 2606.16899; [V] Semenov et al. 2509.01440.
(b) SGD asks "which way is downhill?"; all optimisers are "which way is downhill per unit distance", differing in how distance is measured. Adam ~ per-coordinate sign-like step; Muon ~ treat the weight matrix as an operator and push all its singular directions equally (orthogonalise the momentum matrix).
(c) Hooks: NanoGPT speedrun fell from 45 min (llm.c baseline) to ~2-3 min on 8 H100s; Muon arrived as record #3 (Oct 2024). Kimi K2: 15.5T tokens, "zero loss spikes" with MuonClip. Worked example: gradient matrix with singular values (100, 1, 0.1) -> Muon makes them all ~1 (in practice 0.7-1.3 with few Newton-Schulz steps).
 Class imbalance: rare words' loss barely moves under SGD, Adam fixes it. Zipf's law explains an optimiser: great visual and very statistical.
(d) MYTHS
 - "Muon is 2x faster than AdamW": CONTESTED. Moonshot reports ~2x (52% of FLOPs); with careful AdamW tuning Wen et al. find <=1.4x, shrinking to ~1.1x at 1.2B; Essential AI finds 10-15% fewer tokens. Few public head-to-heads at frontier scale.
 - "Adam wins because gradients are noisy": contradicted by full-batch experiments; causes still debated (2606.14259 "Beyond a Single Explanation").
 - "Weight decay = L2 regularisation": false for Adam; that is the point of AdamW.
 - "Muon replaced AdamW": it is applied to hidden 2-D matrices; embeddings, norms, heads stay on AdamW.
 2026 STATUS: Muon is mainstream in open frontier models: Kimi K2, GLM-4.5/GLM-5 [S], DeepSeek-V4 [V: 2606.19348 abstract], Kimi K3 (per-head Muon) [S]. A 2023-style "everyone uses AdamW" video is out of date.
(e) Gradient descent, SVD (short refresher).
(f) Ellipse/ravine for SGD vs Adam; for Muon, a unit circle mapped to a squashed ellipse, then re-rounded.

## 5. Schedules, batch size, spikes
(a) [V] McCandlish et al., "An Empirical Model of Large-Batch Training", arXiv 1812.06162. [V] MiniCPM (WSD), arXiv 2404.06395. [V] Wortsman et al., "Small-scale proxies for large-scale Transformer training instabilities", arXiv 2309.14322. Optional: [V] Cohen et al., "Central Flows", 2410.24206 (edge of stability; original paper Cohen et al., ICLR 2021). OPT-175B: [V] Zhang et al. 2205.01068 + public logbook in metaseq repo.
(b) Batch size averages away gradient noise until noise < signal (the critical batch); beyond that extra samples buy little. Schedules anneal step size. Spikes are feedback instabilities, not simply bad batches.
(c) OPT: at least 35 manual restarts and >100 hosts cycled in two months. Llama 3: 419 unexpected interruptions in 54 days, about one every 3 hours, >half GPU/HBM related. WSD: ~10% of tokens as final decay gives the sudden loss drop.
(d) - Standard error intuition: batch x4 halves noise. - "Gradient noise scale predicts the best batch": 2505.23971 finds it underestimates LLM critical batch by orders of magnitude (OLMo 1B/7B). - "Loss spikes come from bad data": documented causes include Adam's second moment lagging (2304.13013; 2506.04805) and attention-logit growth (fix: QK-norm / QK-clip). DeepSeek-V4 says openly its fixes (SwiGLU clamping, anticipatory routing) lack a full theory. - "Curvature must stay below 2/LR": training sits AT 2/LR (edge of stability).
 2025-26: LR decay is being questioned: decay wastes your best, last data (2511.18903, ICLR 2026) and constant-LR (WSO) can be better after SFT (2603.16127, ICLR 2026). Present cosine as history, WSD as common, no-decay as open.
(f) Loss curve with a playable LR knob; ball in valley whose walls vibrate; noise-cloud shrinking with batch.

## 6. Data pipeline
(a) [V] Penedo et al., "The FineWeb Datasets", arXiv 2406.17557. [V] Li et al., "DataComp-LM (DCLM)", arXiv 2406.11794. [V] Lee et al., "Deduplicating Training Data Makes Language Models Better", arXiv 2107.06499, ACL 2022. Mixing: DoReMi 2305.10429, RegMix 2407.01492 [V].
(b) A model is mostly its data. The pipeline is a sequence of keep/discard judgements, each testable only by training models.
(c) - Common Crawl Nov 2026 snapshot: 2.2 B pages, 382 TiB uncompressed. - FineWeb: 96 snapshots -> 15T tokens (dataset card now >18.5T); FineWeb-Edu 1.3T. - One 61-word sentence appeared >60,000 times in C4. - DCLM: keep top ~10% using a simple fastText classifier; 240T -> ~3.8T tokens.
 - SURPRISE: FineWeb found GLOBAL dedup across all snapshots hurt (left ~4T, removed good old data); per-snapshot dedup was better. "More dedup is better" is wrong.
(d) "The model read the whole internet"; "quality filter = human judgement of quality" (classifiers trained on e.g. ELI5/instruction-like text encode a taste). WARNING: a Common Crawl post dated 1 Apr 2026 doubling dataset sizes appears to be an April Fools' joke.
(e) Tokens; P1.
(f) Funnel: thousand page tiles, each filter dims some; end with the 1-2% left. Real raw HTML vs extracted text side by side.

### Synthetic data and the data wall
(a) [V] Villalobos et al., arXiv 2211.04325 (2024 revision). [V] Muennighoff et al., "Scaling Data-Constrained Language Models", 2305.16264. [V] Shumailov et al., Nature 631:755-759 (2024) vs [V] Gerstgrasser et al. 2404.01413. [V] Kang et al., "Demystifying Synthetic Data in LLM Pre-training", 2510.01631 (EMNLP 2025); [V] BeyondWeb 2508.10975; [V] FinePhrase study 2604.13977 (COLM 2026 [S]).
(b) ~300T tokens effective public text (90% CI 100T-1000T); median full use 2028 (80% CI 2026-2032). Escape routes: repeat data, rephrase it, use other modalities, or train with RL.
(c) Kimi K2 15.5T, DeepSeek-V4 32-33T tokens: 10% of the estimated stock already. Up to 4 epochs of repetition is about as good as fresh data. 2026 refinement: damage per extra epoch is superlinear, more so for bigger models; strong weight decay helps (2605.01640, 2606.06888).
(d) MYTH "model collapse means synthetic data is poison": collapse occurs when synthetic REPLACES real each generation; accumulating avoids or at least slows it (contested whether it prevents). Practice: rephrased web text mixed ~30% helps; rephrased-only does not beat natural text (2510.01631).
(f) Reservoir filling line chart: training-set size climbing towards a stock band.

## 7. Generalisation: double descent, grokking, memorisation
### Double descent
(a) [V] Belkin et al., arXiv 1812.11118 (PNAS 2019). [V] Nakkiran et al., "Deep Double Descent", 1912.02292. [V] Schaeffer et al., "Double Descent Demystified", 2303.14151. Context: [V] Zhang et al. 1611.03530; [V] Wilson, "Deep Learning is Not So Mysterious or Different", 2503.02113 (ICML 2025).
(b) At p = n there is exactly one interpolating solution and it is forced to be wild; past it there are many and the fitting procedure picks the smallest-norm one.
(c) WORKED EXAMPLE, reproducible in 15 lines [C]: min-norm least squares, n=40, isotropic Gaussian features, true signal in 1000 dims, noise 0.1. Median test MSE: p=20: 1.95; p=30: 3.6; p=38: 17; p=40: 87 (mean ~5e4); p=50: 4.5; p=80: 1.8; p=400: 1.02; p=1000: 0.96. Animate p.
 HONESTY: in this isotropic setup the second descent barely beats predicting zero (~1.0). Use features ordered by usefulness, or a spline/Fourier fit, to show a real second-descent win.
(d) "Bias-variance is wrong" (the decomposition is an identity; the U-shaped-curve-vs-parameter-count story is what fails). "Unique to neural nets" (appears in linear regression, forests). "It explains LLMs" (NOT directly: see memorisation arithmetic; LLM pretraining is roughly one pass with tokens >> parameters). Often vanishes under tuned regularisation [M: Nakkiran et al. optimal regularisation].
(f) Polynomial fit wriggling, exploding at p=n, then relaxing.
OVERLAP: Welch Labs already published a double descent video (Oct 2025) [S], a grokking video, and "AI can't cross this line" on scaling laws. Differentiate: code-reproducible example and the LLM link.

### Grokking
(a) [V] Power et al., arXiv 2201.02177. [V] Nanda et al., "Progress measures for grokking via mechanistic interpretability", 2301.05217, ICLR 2023. LLM link: [V] Li, Fan, Zhou 2506.21551 (ICLR 2026 [S]).
(b) Memorising circuit forms fast, a general circuit forms slowly, weight decay later removes the memoriser. The "sudden" jump hides steady progress.
(c) a+b mod 113: the network learns rotations on circles and trig identities. "Someone left it running during a holiday" story: UNVERIFIED, do not present as fact unless sourced.
(d) "Grokking happens in LLM training as a sudden global jump": on OLMoE it is local and asynchronous across data groups. It needs small data and strong regularisation to look dramatic.
(f) Train/test curves on log time; numbers arranged as a clock face emerging from embeddings.

### Memorisation
(a) [V] Morris et al., "How much do language models memorize?", 2505.24832. [V] Carlini et al., 2012.07805 and 2202.07646 (ICLR 2023). [V] Cooper et al., 2505.12546; [V] "Extracting books from production language models", 2601.02671.
(b) Memorisation and generalisation coexist: average text is not stored, heavily repeated text is.
(c) GPT-style capacity ~3.6 bits/param. Extrapolated to 405B: 1.46e12 bits over 15.6e12 tokens = 0.09 bits per token [C, extrapolation from small models, say so]. Yet Llama 3.1 70B can reproduce the first Harry Potter book nearly verbatim from the first line of chapter 1. Text present 10 times is generated ~1000x as often as text present once (2202.06539).
(d) "Models are just databases" and "models do not store training text" are BOTH wrong. The 3.6 figure is a measurement in one setup, not a constant.
(f) Bookshelf where only the over-printed books are legible.

## 8. Scaling laws
(a) [V] Kaplan et al., arXiv 2001.08361. [V] Hoffmann et al. (Chinchilla), 2203.15556. Why they differed: [V] Porian et al., 2406.19146; [V] Pearce & Song, 2406.12907 (TMLR 2024). Audit: [V] Besiroglu et al., 2404.10102. Inference-aware: [V] Sardana, Portes, Doubov, Frankle, 2401.00448 (ICML 2024). New: [V] Videau et al., "Skaling: Chinchilla's Exponents Meet Kaplan's Coupling", 2608.07222 (Aug 2026).
(b) Loss = E + A/N^a + B/D^b: a floor plus "model too small" plus "too little data". Optimum balances the two error terms, so N and D grow together.
(c) WORKED EXAMPLES [C] using C = 6ND, D = 20N, so N = sqrt(C/120):
 - GPT-3: 6 x 175e9 x 300e9 = 3.15e23 FLOP. Chinchilla-optimal at that budget: ~51B params on ~1.0T tokens.
 - Llama 3 405B: 6 x 405e9 x 15.6e12 = 3.8e25, matching the paper. Meta's OWN fit gave 402B params/16.55T tokens at that compute, i.e. ~41 tokens/param, not 20. Best proof that "20:1" is not a constant.
 - Kaplan: doubling parameters multiplies loss by 0.95; 10x compute by ~0.89 (exponent 0.05).
 - Chinchilla 70B/1.4T beat Gopher 280B on the same compute.
(d) MYTHS
 - "20 tokens per parameter is a law." Epoch: open models went from ~10 (2022) to ~300 (2025) tokens per ACTIVE param. Reason: you train once and serve billions of times, so buy a smaller model with more training compute.
 - "Kaplan was wrong because of LR schedule." Porian et al.: LR decay not essential; causes were ignoring last-layer compute, too-long warmup for small models, scale-dependent optimiser tuning. Pearce & Song: non-embedding parameter counting + small scale.
 - "Chinchilla's published fit is exact." Its parametric fit had implausibly narrow CIs (would need ~600,000 runs) and an optimiser that stopped early; N~D scaling conclusion survives.
 - "Power law = exponential progress." Each constant loss reduction costs a multiplicative factor of compute.
 - "Overtraining is free": 2503.19206 finds OLMo-1B gets worse to fine-tune beyond ~2.5T tokens (not seen on 7B); 2411.04330 finds overtrained models quantise worse.
(e) log-log plots, power laws, P1.
(f) IsoFLOP valleys side by side; a dot sliding along the valley floor. Loss as three stacked slabs shrinking.

### 2025-2026 status: "is pretraining dead?"
 - Arc: late 2024-2025 "pretraining is over" -> GPT-5 probably used less compute than GPT-4.5 (Epoch: ~5e25 vs >1e26) as spend moved to post-training -> 2026 reversal.
 - 22 Nov 2026: OpenAI (Pachocki, "Perplexity and Intelligence") published held-out log-perplexity of 13 base models since GPT-3.5 and proposed shared perplexity limits. METR (24 Nov, updated 4 Dec): decline several times faster since early 2026 (4-10x depending on fit; ~7x headline). Caveats: held-out set is OpenAI's own internal codebase; plotted by release date, not training date; only relevant to one corpus; METR does not reach a consensus on what it means.
 - 4 Dec 2026: Anthropic's Kaplan published Anthropic's curve; argues loss is a better metric than training compute but only a lower bound on capability (three Sonnet versions with near-identical loss differed in capability), and most Claude models released in 2026 used <1e26 FLOP.
   Sources: metr.org/blog/2026-11-24-interpreting-a-recent-acceleration-in-pretraining-loss/ ; anthropic.com/research/measuring-capabilities-pacing-frontier. Read both primaries before scripting.
 - Present as live, unsettled. Keep in a swappable chapter.

## 9. Emergence (short)
(a) [V] Wei et al., 2206.07682 (TMLR 2022). [V] Schaeffer, Miranda, Koyejo, 2304.15004 (NeurIPS 2023). [V] Du et al., 2403.15796; [V] Schaeffer et al. 2406.04391 (ICML 2025 [S]).
(b) Smooth improvement per step can look like a cliff when the score needs every step right.
(c) [C] Per-digit accuracy p on a 10-digit answer: p=0.8 -> 11%; 0.9 -> 35%; 0.95 -> 60%; 0.99 -> 90%.
(d) "Emergence was debunked." CONTESTED: Schaeffer et al. do not claim models cannot have emergent abilities; Du et al. report thresholds in loss even with continuous metrics. Also predicting WHICH ability arrives when remains hard.
(f) Same data, two y-axes; morph one into the other.

## 10. Compute economics
(a) [V] Cottier et al., "The rising costs of training frontier AI models", 2405.21015. [V] DeepSeek-V3, 2412.19437. [V] Llama 3, 2407.21783. Data: epoch.ai/trends, epoch.ai/data-insights/openai-compute-spend.
(c) Table (label Epoch estimates as estimates)
 | Model | FLOP | Cost note |
 |---|---|---|
 | GPT-3 | 3.15e23 [C] | |
 | DeepSeek-V3 (37B active, 14.8T tok) | ~3.3e24 [C] | 2.788M H800-h x $2 = $5.576M, final run only |
 | GPT-4 | ~2.1e25 (Epoch est.) | ~$40M amortised (Epoch) |
 | Llama 3.1 405B | 3.8e25 (paper) | 30.84M H100-h [S: HF blog] |
 | GPT-4.5 | >1e26 (Epoch est.) | ~$400M (Epoch est.) |
 | Grok 4 | ~5e26 (Epoch est.) | ~$500M |
 | GPT-6 Astra (Sep 2026) | ~9.4e26 (Epoch est. via OWID) | highest listed; may be nearer 5-7.5e26 [S] |
 | Olmo 3 32B | | ~$2.75M at $2/h, 1024 H100s ~56 days (Ai2) |
 | nanochat GPT-2-grade | | ~$48, ~2 h on 8 H100 vs ~$43,000 for GPT-2 in 2019 (repo README) |
(d) MYTH "DeepSeek trained a frontier model for $6M": the paper itself excludes prior research and ablations. Epoch: of ~$5B OpenAI 2024 R&D compute, most went to experiments and unreleased models, ~$400M to GPT-4.5's final run. "Training FLOPs measures capability": weaker every year.
 Trend: Epoch paper 2.4x/yr since 2016; its trends page now says ~3.5x/yr since 2020.
(f) Log-scale number line zoom from $48 to $500M; iceberg of experiments under the final run.

## 11. GPUs, bandwidth, roofline
(a) [V] Williams, Waterman, Patterson, "Roofline", CACM 52(4), 2009. [V] Austin et al., "How to Scale Your Model" (Google DeepMind, 2025), jax-ml.github.io/scaling-book: BEST single resource for this whole block. [V] Horace He, "Making Deep Learning Go Brrrr", horace.io/brrr_intro.html. [V] Gholami et al., "AI and Memory Wall", 2403.14123.
(b) Speed = min(peak compute, bandwidth x operations per byte). Matmul is loved because work grows as n^3 and data as n^2.
(c) Over 20 years peak FLOPS grew 60,000x, DRAM bandwidth 100x, interconnect 30x. H100 SXM: 989 dense BF16 TFLOP/s and 3.35 TB/s -> 295 FLOPs per byte needed to stay busy [C]. (NVIDIA's page prints 1,979 "with sparsity": do not use it.)
 Rubin: launched at 22 TB/s, shipping spec revised to 19.2 TB/s per GPU (ServeTheHome, wccftech); NVIDIA regional pages still disagree. B200 8 TB/s [S]. Avoid hard-coding Rubin numbers.
(d) "Faster chip = more FLOPS." Also "nvidia-smi 100% utilisation = using the FLOPS" [M].
(f) Kitchen: world-class chef (compute) with a narrow pantry door (bandwidth); then the roofline plot with operations as dots.

## 12. Parallelism
(a) [V] Rajbhandari et al., ZeRO, 1910.02054 (SC20). [V] Shoeybi et al., Megatron-LM, 1909.08053; [V] Narayanan et al., 2104.04473 (SC21). [V] Huang et al., GPipe, 1811.06965. [V] Zhao et al., PyTorch FSDP, 2304.11277.
(b) Cut the batch (data), cut the matrix (tensor), cut the depth (pipeline). Each choice is a bet on which wire carries the traffic. ZeRO/FSDP: stop keeping N identical copies of weights and optimiser state.
(c) [C] Mixed-precision Adam ~16 bytes/param, so 70B needs 1.12 TB before activations: 14 H100s just to hold state, and FULL replication would need that per replica.
(d) "FSDP is model parallelism" (it is data parallelism with sharded state). "Double the GPUs, double the speed". MoE adds a fourth axis, expert parallelism (all-to-all).
(f) A cube (batch x depth x width) sliced along each axis; ring all-reduce animation with coloured packets.
FlashAttention: [V] Dao et al. 2205.14135 (NeurIPS 2022); [V] FA-3 2407.08608; FA-4 2603.05451 (MLSys 2026) [S]. Exact, NOT approximate; same or more FLOPs, far fewer memory trips. 4-5 min segment.

## 13. Precision and quantisation
(a) [V] Micikevicius et al., "Mixed Precision Training", 1710.03740 (ICLR 2018). [V] Dettmers et al., LLM.int8(), 2208.07339; [V] Frantar et al., GPTQ, 2210.17323; [V] Lin et al., AWQ, 2306.00978. [V] Kumar et al., "Scaling Laws for Precision", 2411.04330 (ICLR 2025 [S]). [V] NVIDIA, "Pretraining LLMs with NVFP4", 2509.25149. Visual reference: Grootendorst, "A Visual Guide to Quantization".
(b) Neural nets tolerate noise but not lost outliers. Spend bits on range where it matters.
(c) FP16 max 65,504; loss scaling exists because gradients underflow. ~0.1% of feature dimensions are the outliers LLM.int8 keeps in 16-bit. 70B: 140 GB in FP16, 70 GB int8, ~35 GB 4-bit.
 2025-26: FP8 training (DeepSeek-V3); DeepSeek-V4 stores MoE experts in FP4 [S]; NVFP4 12B run on 10T tokens matched FP8; gpt-oss shipped natively in MXFP4; Kimi K2 Thinking native INT4 through QAT. So "quantisation is something hobbyists do afterwards" is outdated. TurboQuant (2504.19874, ICLR 2026 [S]): ~3-bit KV cache; near-neutral at 3.5 bits, not "zero loss" at any setting.
(d) "4-bit = 4x faster" (mostly saves memory/bandwidth, so it speeds decode more than prefill). "Quantisation damage is constant": grows with tokens per parameter.
(f) Number line of representable values, dense near zero for floats; one outlier stretching the int grid.

## 14. Mid-training
(a) [V] Olmo 3, arXiv 2512.13961 (best open account). [V] surveys 2510.06826, 2510.23081.
(b) A last, smaller, higher-quality phase (maths, code, reasoning traces, instructions, long context) before post-training; blurs the "base model" idea.
(c) Olmo 3: ~5.9T-token pretraining then 100B-token Dolmino mid-training drawn from a ~2.2T pool: 2% of the tokens.
(d) "Base models have only seen raw web text." Terminology is loose, boundaries differ by lab.
 Verdict: 6-8 min short or final chapter of P6.

## 15. Distillation
(a) [V] Hinton, Vinyals, Dean, 1503.02531. [V] Agarwal et al., on-policy distillation (GKD), 2306.13649 (ICLR 2024). [V] Busbridge et al., "Distillation Scaling Laws", 2502.08606 (ICML 2025). Thinking Machines blog "On-Policy Distillation" (Kevin Lu, 2025) thinkingmachines.ai/blog/on-policy-distillation; survey 2604.00626.
(b) A full probability vector says more than one label: "BMW looks a bit like a garbage truck, never like a carrot" (Hinton's example [M]).
(c) Entropy of soft label vs log2 of hard label; temperature slider. A stronger teacher can make a WORSE student (capacity gap).
(d) "Distillation = training on another model's text." That is the weakest form; on-policy, logit-level is what 2025-26 recipes favour (Qwen3; DeepSeek-V4 merges specialists this way [S]).
 Verdict: medium 12 min, in the post-training block.

## 16. Inference: prefill, decode, KV cache
(a) [V] Pope et al., "Efficiently Scaling Transformer Inference", 2211.05102. Scaling-book chapters "All About Transformer Inference" and "Serving LLaMA 3-70B". [V] Erdil, "Inference economics of language models", 2506.04645.
(b) Prefill reads all prompt tokens in parallel (limited by compute). Decode writes one token at a time and must stream every weight through the chip each step (limited by memory bandwidth).
(c) STAR WORKED EXAMPLE [C]: 8B model, FP16, one H100. Reading 16 GB at 3.35 TB/s = 4.8 ms per token, max ~210 tok/s. The arithmetic takes 0.016 ms. Chip ~99.7% idle. Ratio is ~295 regardless of model size, so ~300 users can share the trip before compute binds: that is why batching exists.
 KV cache, Llama 3 70B: 2 x 80 layers x 8 KV heads x 128 dims x 2 bytes = 328 KB per token; 128k context = 43 GB per user [C] (scaling book: 160 kB in int8, consistent).
 No cache: writing 1,000 tokens means 500,500 token-passes instead of 1,000 [C].
 Epoch: open models store 2.3x more context tokens per GB per layer each year.
(d) "KV cache makes generation constant cost" (each step still reads the whole cache). "KV cache is an approximation" (exact). "Decode at scale is all about memory bandwidth": Erdil argues that for multi-GPU serving network latency binds first; single-GPU intuition only goes so far.
(e) Attention with causal mask; roofline.
(f) Two-phase animation: a wall of tokens processed in a flash, then a slow typewriter; under it utilisation meters for compute and bandwidth swapping places.

## 17. Serving
(a) [V] Yu et al., Orca, OSDI 2022 (usenix.org/conference/osdi22/presentation/yu). [V] Kwon et al., vLLM/PagedAttention, 2309.06180 (SOSP 2023). [V] Zheng et al., SGLang/RadixAttention, 2312.07104. Disaggregation: [V] DistServe 2401.09670 (OSDI 2024); [V] Splitwise 2311.18677 (ISCA 2024); [V] Mooncake 2407.00079 (FAST 2025).
(b) Continuous batching: let passengers on and off at every stop. Paged attention: 1960s virtual memory applied to KV cache. Prefix cache: do not re-read the same system prompt.
(c) Before paging only 20.4-38.2% of KV memory held real tokens. Orca: 36.9x throughput vs FasterTransformer at equal latency (GPT-3 175B). DeepSeek Feb 2025, 24h: 608B input tokens, 56.3% cache hits; per H800 node ~73.7k tok/s prefill vs ~14.8k decode [S]; $87,072/day cost vs $562,027 THEORETICAL revenue ("545%", assumes everyone pays R1 prices).
 2026: disaggregation has reached hardware: NVIDIA prefill-oriented Rubin CPX (cheap GDDR7) and Groq 3 LPX SRAM racks for the FFN part of decode (GTC 2026) [vendor]. Cached input commonly ~10% of price; provider details vary, check price pages.
(d) "Batching always slows each user" (nearly free until compute/KV limits bind). "A provider runs your prompt on its own".
(f) Bus with fixed route vs hop-on; memory pages Tetris; radix tree of shared prompts.

## 18. Speculative decoding
(a) [V] Leviathan, Kalman, Matias, 2211.17192 (ICML 2023). [V] Chen et al., 2302.01318. [V] Li et al., EAGLE-3, 2503.01840 (NeurIPS 2025). Reality check: [V] Liu et al., "Speculative Decoding: Performance or Illusion?", 2601.11580. 2026: [V] DFlash (block-diffusion drafter), 2602.06036.
(b) Checking k tokens costs about one step (prefill-like), so let a cheap model guess and accept with a rule that leaves the big model's distribution EXACTLY unchanged. Rejection sampling, which this viewer already knows.
(c) [C] Expected tokens per big-model step = (1-a^(k+1))/(1-a): a=0.8, k=4 -> 3.36; a=0.5, k=8 -> 2.0. Original papers: 2-3x.
(d) "It lowers quality" (no: exact, up to numerics). "Always faster": gains shrink as batch grows because the spare compute it uses disappears; verification takes 42-95% of time.
(f) Junior writes ahead in grey, senior turns tokens green or strikes one out. Side panel: accept region under min(p,q).

## 19. Price of a token
(a) [V] Epoch data insight "LLM inference prices have fallen rapidly but unequally across tasks" (9x-900x/yr). [V] Epoch, "The plunging price of thought", Emberson & Roodman, 22 Sep 2026: price of a FIXED capability falls ~47%/quarter, ~13x/yr.
(d) "AI is getting cheaper" (fixed capability yes; total spend per task can rise because reasoning models use many more tokens). Price is not cost.
Use as the closing beat of I2 rather than a separate video.

---
## Gaps / things to check before scripting
- Open the primary PDFs for every on-screen number. In particular OpenAI's "Perplexity and Intelligence", METR, Anthropic (Dec 2026), DeepSeek-V4, Kimi K3 (token count reportedly undisclosed).
- Not verified: Sutskever NeurIPS 2024 quote; Altman's ">$100M" for GPT-4; grokking holiday anecdote; "42% of Harry Potter" figure; V100/P100 specs; Shannon's 0.6-1.3 bounds; Molybog/"Spike No More" papers; GPT-4o parameter counts (Epoch guess ~200B).
- Search index occasionally mislabels author lists; copy them from arXiv.
