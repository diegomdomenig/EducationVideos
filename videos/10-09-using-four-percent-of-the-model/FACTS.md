# 10.9 · Facts

Checked at the source on 27 December 2026 unless marked. Page numbers are those of the arXiv PDF. Our own sums and the simulation are in [`experiments/experts.py`](experiments/experts.py), with results in [`data/experts.json`](data/experts.json) and the heat map in `data/heatmap.npz`. **We trained nothing.**

## The model of the opening
| Claim | Source or sum |
|---|---|
| Kimi K3: 2.8 trillion weights, 104 billion used per token | Kimi Team 2026, [arXiv:2607.24653](https://arxiv.org/abs/2607.24653), abstract; Table 1: 2.78T total, 104.2B activated. The published files list 2.780 trillion ([file index](https://huggingface.co/moonshotai/Kimi-K3)) |
| "A little under four percent" | 104.2 ÷ 2,780 = 3.75%; with the rounded 104 ÷ 2,800, 3.71% |
| 16 of 896 experts; 93 layers, one without experts; 2 experts always open | Table 1 and section 2.3 |
| Sixteen times GPT-3 | 2,780 ÷ 175 = 15.9 |
| **What is counted (our sum)** | One expert: 3 tables of 3,584 × 3,072 = 33.0 million (gated units, sizes from Table 1). × 896 × 92 layers = 2.723 trillion. Sixteen per layer = 48.6 billion. 104.2 − 48.6 = 55.6 billion used by every token. Check: 2.723 trillion + 55.6 billion = 2.778 trillion, as published. The published files list 2,722,740,830,208 compressed weights, exactly our sum for the experts. The split 48.6 + 55.6 is marked "our own sum" on screen. So "activated" is everything except the experts that weren't chosen. The report doesn't define the word itself |
| Of the experts alone, 1.8% | 16 ÷ 896 |
| Open model, one of the largest | Weights are published. We don't claim that it's the largest |

## The plan
| Claim | Source or sum |
|---|---|
| Most weights sit in the MLPs; one in six lamps awake | 2.6. The one in six was measured for the last block of GPT-2 small on one page, not in general |
| Router: one list per expert, scores, best k, weighted sum | Wang et al., equation 1, p. 3; Mixtral, section 2.1, p. 2 |
| Mixture of experts between layers of a language model, 2017 | Shazeer et al., [arXiv:1701.06538](https://arxiv.org/abs/1701.06538). The idea itself is older (Jacobs et al. 1991, cited there; not opened). Their experts sat between LSTM layers, not in a transformer |

## The favourites
| Claim | Source or sum |
|---|---|
| Router settles on the same few experts, "self-reinforcing" | Shazeer et al., section 4, p. 5: "This imbalance is self-reinforcing, as the favored experts are trained more rapidly and thus are selected even more by the gating network." They also cite Eigen et al. 2013 for it |
| The heat map | **Simulated.** 16 experts, two per word, 2,000 words a step, 48 watched. Two rules put in by us, both named aloud. At step 299 two experts have 99% of the places and 14 are idle. With six other seeds, 12 to 14 are idle. The bars in the film are averaged over 15 steps, separately before and after the switch |
| The page of 48 words | **Picked by us** out of 3,000 random pages, so that every expert gets some of its words once the load is even (4.0 to 7.4 of the 96 places per expert). On our first page one expert had its fair share of all words but none of the 48, which left a black column |
| "I've made practice count for a lot here" | Best possible skill 2, against a spread of 0.3 in how well words suit experts. Median of seven seeds at step 299, busiest expert (× fair share) and idle experts: 2 → 5.8 and 13; 1 → 2.4 and 5; 0.6 → 1.6 and 0; 0.3 → 1.4 and 0. The film shows bars for 2 beside bars for 0.6 |
| How bad it is in reality | Milder: see the next table. The strength of our collapse is our choice |

## The thermostat
| Claim | Source or sum |
|---|---|
| The usual cure: a penalty in the loss, and its price | Shazeer et al., section 4; Fedus et al. 2021; Wang et al. 2024, [arXiv:2408.15664](https://arxiv.org/abs/2408.15664), section 2.2, p. 3 |
| Fixed step up or down per expert after each batch | Wang et al., Algorithm 1, p. 4, step 0.001 (p. 7). "Thermostat" is our word |
| Used only for choosing, not for the strength; no gradient | Same, equation 3 and the note below it, p. 4 |
| 4, 1, 1 becomes 2, 2, 2 | Six made-up rows of scores, step 0.1, asserted in the script. Two words move: A to B, A to C |
| Six times the fair share | Same, Figure 2, p. 4, without a penalty: largest violation **read off the graph**, about 5.1, so 6.1 times the fair share. Averaged over the layers, model with 1B weights |
| Within four percent, and slightly better predictions | Same, Table 2, p. 6: 0.04; perplexity 9.50 against 9.56 (1B) and 7.92 against 7.97 (3B), compared with the usual penalty. Without any penalty it was about 9.54 (read off Figure 2), so in that test the imbalance cost little quality |
| A penalty over the whole batch did as well | DeepSeek-V3, [arXiv:2412.19437](https://arxiv.org/abs/2412.19437), section 4.5.3, p. 27: 2.253 both |
| Still in use at the end of 2026 | MiniMax-M4, [arXiv:2612.11484](https://arxiv.org/abs/2612.11484), section 2.4.1 (for text); DeepSeek-V4, [arXiv:2606.19348](https://arxiv.org/abs/2606.19348), section 2.1, with a slight penalty beside it; Kimi K3, section 2.3.3, with a newer rule that finds the nudge directly. Nudges frozen after training: Kimi K3, p. 9 |

## Small experts
| Claim | Source or sum |
|---|---|
| 28 and 1,820 | 8 over 2, 16 over 4. The paper's own example: 120 against 4,426,165,368 |
| Same weights, same cost | True for the experts. The router's lists double, which is tiny |
| Finer is better at equal size and cost | Dai et al. 2024, [arXiv:2401.06066](https://arxiv.org/abs/2401.06066), Figure 3, p. 12: 2B weights, 15, 31, 63 experts to choose from plus one shared. The finest is best on all six tests (by a hair on ARC-easy), by most on TriviaQA and NaturalQuestions. The bar heights in the film are read exactly from the figure's own shapes in the PDF ([`experiments/read_figures.py`](experiments/read_figures.py)), relative to the best and drawn from zero. Table 2 of the paper adds that the mixture "nearly approaches" an ordinary model with the same total of 2B weights. The coarsest column (2 of 16) has no shared expert, so leave it out |
| Mixtral 2 of 8 | Jiang et al. 2024, [arXiv:2401.04088](https://arxiv.org/abs/2401.04088), Table 1. Paper January 2024; release in December 2023 from memory |
| 8 of 256 | DeepSeek-V3, section 4.2 |
| 4 of 384 | MiniMax-M4, sections 3 and 4.2: 2.74T weights, 66B active (2.4%). Also: DeepSeek-V4-Pro 6 of 384 (1.6T, 49B), Nemotron 3 Ultra 22 of 512 (550B, 55B), [arXiv:2606.15007](https://arxiv.org/abs/2606.15007) |
| Experts of K3 are seven times GPT-2 small's room | 33.0 ÷ 4.72 million. So "small" means small beside their own model |

## What experts respond to
| Claim | Source |
|---|---|
| Mixtral: no obvious pattern by topic, "surprisingly"; indentation goes to the same experts | Jiang et al., section 5, p. 7, Figures 7 and 8. ArXiv, PubMed abstracts and PhilPapers. Only synthetic maths exercises differed a little. The bars are read exactly from Figure 7, layer 15, by `read_figures.py`; the shares of each kind of text add up to 1. "Physics" is arXiv, which is mostly physics, maths and computer science, and the film has a footnote |
| OLMoE (64 experts, 7B weights): family words, "Then", "Therefore" | Muennighoff et al. 2024, [arXiv:2409.02060](https://arxiv.org/abs/2409.02060), section 5.4, Table 8, p. 23–24, seventh layer: "grandmother" 92%, "brother" 91%, but "mother" 35%. "Then" and "Therefore" belong to two experts |
| OLMoE does show leanings by kind of text | Same, section 5.3, p. 20–22, strongest for arXiv papers and GitHub: one expert on the first layer gets nearly all of its words from arXiv. The authors suspect Mixtral shows little because it seems to have grown out of a finished model |
| Closing brackets; patents and law | Herbst, Wermter & Lee (Hamburg) 2026, [arXiv:2604.02178](https://arxiv.org/abs/2604.02178), section 6.1 and Table 1, p. 7–8, both in OLMoE. Labels were written by a language model and tested. They call experts "neither broad domain specialists (e.g., biology) nor simple token-level processors" |
| Not everyone agrees that experts can be named | Wang, Hayou & Nalisnick 2026, [arXiv:2604.09780](https://arxiv.org/abs/2604.09780): routing follows the geometry of the river and often resists explanation |
| **Not known** | Nobody we found has published such a study of Kimi K3 or another model of its size |

## The price
| Claim | Source or sum |
|---|---|
| Files of almost 1.6 trillion bytes, twenty chips | 1.561 × 10¹² bytes ([Kimi K3 on Hugging Face](https://huggingface.co/moonshotai/Kimi-K3), storage used, 27 December 2026). ÷ 80 GB = 19.5. Experts are stored in 4 bits, the rest in more (report, section 4.1.4). Weights only |
| Five words per expert, fifty-six times as many people | 295 × 16 ÷ 896 = 5.3; 896 ÷ 16 = 56, which holds in any number format. The 295 is from 4.4 and 10.1. Assumes an even spread. 295 words visit 99.5% of a floor's experts |
| 16 billion about as good as an ordinary 7 billion, 40% of the arithmetic | Dai et al., abstract: DeepSeekMoE 16B and LLaMA2 7B. Different training data, so not a clean comparison. Nobody has trained an ordinary model of 2.8 trillion to compare, as far as we know |

## The river at the end
| Claim | Source |
|---|---|
| "I've drawn one thing the old way", "They rebuilt the river" | Kimi K3, section 2.2, Attention Residuals: layers can look back at earlier blocks instead of adding everything up uniformly. Told in 10.10 |

## Corrections to the curriculum entry
- "Hundreds of small experts": right for the number, but each can be larger than a whole room of GPT-2. The number opened per word varies from 4 to 22, so there's no agreed recipe.
- "Tracks syntax … more than school subjects" is Mixtral's finding. Later studies of other models found leanings by kind of text, and one expert close to law. The script says both.
- "Recorded while a small model trains": the heat map is simulated.
- "Many experts die" is the 2017 observation; the 2024 measurement shows strong imbalance, not total collapse.
