# Facts for 2.7

Papers were downloaded and read on 2026-12-26. Page numbers are those of the PDFs.

## Our own experiment

`experiments/towers.py`, results in `data/towers.json`. Random numbers only, seed 7, nothing trained. "Size" is the root of the average square, over 64 signals of 512 numbers.

**The towers' layers:** each one multiplies the signal by its own 512 × 512 table of normally distributed weights, with no bend, no constants and no river. The typical weight is s/√512, with s = 0.9, 1 or 1.1. All three towers use the same draws, scaled.

| | Arithmetic | Measured after 100 layers |
|---|---|---|
| ×0.9 | 0.9^100 = 0.0000266, one part in 37,649 | 0.0000260 (one in 38,400) |
| ×1 | 1 | 0.98 |
| ×1.1 | 1.1^100 = 13,781 | 13,500 |

- Script: "one part in thirty-eight thousand" and "fourteen thousand times", the same figures as in 1.7. The table draws make the three differ by exactly 0.9^100 and 1.1^100 from one another.
- **With the bend** and weights of √2 × s/√512: 0.0000135, 0.51 and 6,976. Same behaviour, but a single run wanders more. (In very deep towers with a bend, different signals also grow alike. Not in the video.)
- **The blame** goes back through the same tables, turned over, so its factor is the same. This is arithmetic, not measured.
- 0.71^30: (1/√2)^30 = 1/32,768, "one part in thirty-three thousand". Measured in a tower with a bend and the older starting size: 0.000036, one in 28,000.
- 1.05^100 = 131.5, "more than a hundred times". 1.01^100 = 2.70 (description). √512 = 22.63, 1/√512 = 0.044.
- **The towers with layer norm:** factors before each normaliser are 0.900, 1.000 and 1.101, and the three outputs at the top differ by less than 0.0001, which is rounding. Reason: layer norm gives the same result for a signal and any positive multiple of it.
- **The river,** with 100 random blocks that each pour in as much as they read:
  - no normaliser: grows by √2 per block, 2^50 = 1.13 × 10^15, "a million billion". Measured 1.0 × 10^15.
  - normaliser on the river: what is left of the start is multiplied by 1/√2 at every stop. After 24 stops 2^−12 = 1/4,096. Measured 0.00025 at stop 24.
  - normaliser before each block: √(1 + k) after k blocks, so 3.3 after 10 and 10.05 after 100. Measured 3.34 and 10.1. Factor of block k: √((k+1)/k) = 1.41, 1.22, 1.15 … 1.005.

- **The cup** (`experiments/cup.py`, `data/cup.json`): 2.5's drawing sent through 100 random tables, each followed by a normaliser. The size stays right and the picture is gone.
- **The blame with layer norm:** a layer's s multiplies the blame, and the normaliser divides it by the size of the layer's output, which carries the same s. So s cancels on the way down too. Arithmetic.

## Geometry of layer norm

- Subtracting the average projects a point at right angles onto the flat sheet through the centre on which the numbers add up to zero, along the diagonal (1, 1, … 1).
- Dividing by the root of the average square, for n numbers, puts the point at distance √n from the centre. So layer norm lands on the sphere of radius √n **inside that sheet**. The sheet has n − 1 dimensions. For n = 3 this is a circle of radius √3 = 1.73. For GPT-2 small, √768 = 27.71.
- RMSNorm skips the projection and lands on the full sphere of radius √n.
- The gold point: (5, 2, −1), average 2, gives (3, 0, −3), whose size is √6 = 2.449, so (1.22, 0, −1.22). Length √3.
- This holds before the learned stretch and shift. Layer norm has both ("adaptive bias and gain", Ba et al., p. 1), RMSNorm as published has the stretch g (Zhang & Sennrich, p. 3, eq. 4).

## Papers

| Claim | Source |
|---|---|
| Kaiming He, Xiangyu Zhang, Shaoqing Ren, Jian Sun, Microsoft Research, 2015 | He et al., [arXiv:1502.01852](https://arxiv.org/abs/1502.01852), p. 1 |
| Starting size √(2/n) for layers with a bend | same, p. 4, eq. 10 and below |
| The older ("Xavier") recipe: "Its derivation is based on the assumption that the activations are linear. This assumption is invalid for ReLU and PReLU." | same, p. 3 |
| With L layers, the older recipe is 1/√2^L of theirs. One part in 33,000 for 30 layers is our arithmetic | same, p. 5 |
| 30-layer network: theirs "is able to make it converge. But "Xavier" (blue) completely stalls" | same, p. 5, Figure 3 (reference number left out). The script says "never got going" |
| Not in the video: the 30-layer network ended up worse than their 14-layer one | same, p. 6 |
| Jimmy Lei Ba, Jamie Ryan Kiros, Geoffrey Hinton, 2016. "we transpose batch normalization into layer normalization by computing the mean and variance used for normalization from all of the summed inputs to the neurons in a layer on a single training case" | Ba et al., [arXiv:1607.06450](https://arxiv.org/abs/1607.06450), p. 1 |
| Layer norm "performs exactly the same computation at training and test times" | same, p. 1 |
| Batch norm dates from 2015, "primarily used in ConvNet models"; layer norm works "independently for each token in each sample" | Zhu et al., [arXiv:2503.10622](https://arxiv.org/abs/2503.10622), p. 2 |
| RMSNorm "forces the summed inputs into a √n-scaled unit sphere" | Zhang & Sennrich, [arXiv:1910.07467](https://arxiv.org/abs/1910.07467), p. 4 |
| "comparable performance against LayerNorm but shows superiority in terms of running speed with a speed-up of 7%∼64%" | same, p. 2 |
| RMSNorm in newer models: T5, LLaMA, Mistral, Qwen, InternLM, DeepSeek | Zhu et al., p. 2 |
| 2017: "the output of each sub-layer is LayerNorm(x + Sublayer(x))" | Vaswani et al., [arXiv:1706.03762](https://arxiv.org/abs/1706.03762), p. 3 |
| GPT-2: "Layer normalization (Ba et al., 2016) was moved to the input of each sub-block" | Radford et al., [*Language Models are Unsupervised Multitask Learners*](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf), p. 4 |
| GPT-2: "We scale the weights of residual layers at initialization by a factor of 1/√N where N is the number of residual layers" | same, p. 4 |
| GPT-3 keeps the "modified initialization, pre-normalization" of GPT-2 | Brown et al., [arXiv:2005.14165](https://arxiv.org/abs/2005.14165), p. 8 |
| LLaMA: "To improve the training stability, we normalize the input of each transformer sub-layer, instead of normalizing the output" | Touvron et al., [arXiv:2302.13971](https://arxiv.org/abs/2302.13971), p. 3 |
| Normaliser on the river: blame at the start "is large for the parameters near the output and will be likely to decay" further down. Theory on p. 6, measured in Figure 3 on p. 7 | Xiong et al., [arXiv:2002.04745](https://arxiv.org/abs/2002.04745) |
| Without the slow start, "the BLEU score of the model trained with Adam optimizer can only achieve 8.45. As a comparison, the model trained using the warm-up stage can achieve around 34" (German to English, IWSLT14) | same, p. 4 |
| With the normaliser before each block, the slow start "can be safely removed" | same, p. 2 |
| Description: Fixup: Hongyi Zhang, Yann Dauphin, Tengyu Ma, 2019. "Fixup matches the performance of BatchNorm at the first epoch, even with 10,000 layers." One round through the training images only | Zhang et al., [arXiv:1901.09321](https://arxiv.org/abs/1901.09321), p. 6 |
| DyT, 2025: Meta, New York University, MIT, Princeton | Zhu et al., p. 1 |
| LLaMA 7B, 13B, 34B and 70B, RMSNorm replaced by DyT: average score on 15 tests identical to three decimals, training loss at most 0.01 higher | same, p. 7, Table 4 and Figure 6 |
| Language models were the one case where "careful tuning" of the squashing's starting strength gave "noticeable performance gains" | same, p. 9 |
| Description: without the squashing, training diverged (image models) | same, p. 8, Table 7 |
| Description: one more learned number after the embedding | same, p. 7 and p. 17 |
| Description: OLMo 2 normalises a block's output before it's added | OLMo team, [arXiv:2501.00656](https://arxiv.org/abs/2501.00656), p. 5 |
| Description: Gemma 2 normalises input and output of each sub-layer | Gemma team, [arXiv:2408.00118](https://arxiv.org/abs/2408.00118), p. 2 |

## Illustrations

- The factor that drifts to 1.05 during training (section 3), the cloud in three numbers, the table of rows and columns (section 5), and the blame arrows' widths. The result bar beside the table is computed from the numbers shown.
- Gold in the river: 1/√2 per stop assumes blocks that pour in as much as they read, and the script says so. Only the direct copy fades. Xiong et al. make the matching argument for the blame on the way down: in their simplified model (attention adds little at the start, a bend in the MLP) each block's normaliser contributes about √(2/3) = 0.82, a term that "exponentially decreases as l goes smaller" (appendix F, PDF p. 15). Over twelve blocks that would leave about 1/11. The figure on screen is ours, not theirs. Their encoder and decoder have six blocks each.
- The curves of He et al. (Figure 3) and Zhu et al. (Figure 6) are redrawn by eye from the page images.

## Corrections to the curriculum entry

- The opening numbers are right (0.9^100 is 2.7 hundred-thousandths, 1.1^100 is 13,781), for plain layers without a river and compared with the *right* starting size, which the entry doesn't mention.
- "Project the vector onto a sphere" needs a sphere inside the flat sheet where the numbers add up to zero. Only RMSNorm uses the full one.
- "Modern models normalise before each block" holds for most, not all (OLMo 2, Gemma 2). What they share is that the normaliser is off the river.
- "Not strictly necessary" is supported, but the replacements either need very careful starting weights or squash the numbers in another way.

## Not checked

- "Most models since" and "nearly everybody": from the models listed above and Zhu et al.'s "virtually all modern networks use normalization layers" (p. 1), not from a count.
- The first draft had "one part in thirty-three thousand" for He et al.'s thirty layers. It's right, and was cut for length.
