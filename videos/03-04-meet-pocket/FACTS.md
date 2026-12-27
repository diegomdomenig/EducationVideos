# 3.4 · Facts

Sources were read on 2026-12-26: the papers as arXiv PDFs, the logbook and the team's notes from the public [metaseq repository](https://github.com/facebookresearch/metaseq/tree/main/projects/OPT/chronicles). Page numbers are those of the PDFs. Nothing was trained.

## OPT-175B: Meta's logbook

| Claim | Source |
|---|---|
| "Uh oh. The loss exploded. We don't know why." and "Don't panic." | Logbook (`OPT175B_Logbook.pdf`, 114 pages), p. 106, in the guide for people on call. It's a heading, followed by numbered actions |
| Ten minutes, then decide alone; $2,500 an hour | Same page: "If no one responds within 10 minutes, you will have to make a decision by yourself. Letting nodes idle costs $2500/hour" |
| Wait, go back, or turn a dial | Same, pp. 106–107: "Let it keep running another hour or so. Sometimes we recover"; "Requeue … from the last checkpoint"; "Lowering the LR, usually by some factor (0.9x or 0.75x). This is our current default mode of action. As of Dec 7, this seems to buy us a couple days" |
| About a thousand chips | Zhang et al., [arXiv:2205.01068](https://arxiv.org/abs/2205.01068), §2.4: 992 A100 GPUs. Launched in November 2021, finished on 6 January 2022 (final update) |
| Step size: ramp, slope, cliffs, one rise | Same, p. 3, Figure 1, read from the vector lines (`data/opt.json`), in units of 1/10,000. Cuts at 37k (0.92 → 0.69), 38.5k (→ 0.46), 42.5k (→ 0.40), 46k (→ 0.33), 73k (→ 0.25), 91k (→ 0.15). Rise at 61k (0.29 → 0.37) |
| "Lowering the learning rate and restarting from an earlier checkpoint allowed for the job to recover" | Same, p. 3, "Loss Divergences" |
| The line falls faster after the cut, nearly four times | Same, Figure 2 ("Our mid-flight LR changes had clear effects on validation perplexity"), read from the vector lines: 9.18 at 33k, 9.04 at 37k, 8.78 at 39k. That's 0.035 per thousand steps before and 0.13 after. The picture covers two cuts, at 37k and 38.5k |
| Turned up again, and level for about 5,000 steps | Same: 8.28 at 60k, 8.30 at 62k, 63k and 65k, 8.28 at 66k. The rise was made on 10 December (logbook p. 23), "back to 6e-5 (GPT-3's value)", and the first cut on 1 December (p. 43) |
| Back to 37,000, and it died in the same place | Logbook pp. 43–47. Run 12.33 ended at step 37,399 on 29 November, run 12.38, restarted from 37,000, at 37,383 on 1 December. "It dies in the exact same places as before (within 10 updates)" |
| The blame spiked at the same places, which points to the pages | Same, p. 45: "Gnorm is spiking in the same places for both (data!)". Charts on pp. 45–46: about 0.2, then a needle of about 16 |
| Then only the step size changed, and it went past | Same, p. 44: run 12.39, "ADAM with max LR adjusted to 9e-5" from 1.2e-4, "Keep clip at 0.3", from step 37,000. That it got past is shown by p. 41: the next run was restored from step 38,500 of it |
| The team was surprised | Note of 3 December 2021: "lowering the LR, which seems to have a surprising effect on reducing gradient and activation norms and allowing perplexity to continue dropping steadily" |

## Llama 3 and others

| Claim | Source |
|---|---|
| 419 unplanned stops in 54 days, three with much help from a person | Llama 3, [arXiv:2407.21783](https://arxiv.org/abs/2407.21783), §3.3.4, p. 13, and Table 5. There were 47 planned stops besides. 54 × 24 / 419 = 3.1 hours |
| Sixteen thousand chips; one failure can stop everyone | Same page: "16K GPU training", "a single GPU failure may require a restart of the entire job" |
| Warm-up, then cooling to a hundredth | Same, §3.4.1, p. 14: warm-up of 8,000 steps, from a peak of 8 × 10⁻⁵ down to 8 × 10⁻⁷ over 1,200,000 steps |
| Spikes often recover by themselves | Wortsman et al., [arXiv:2309.14322](https://arxiv.org/abs/2309.14322), §4, p. 10: "a quick increase in the loss that often eventually recovers" |
| Adam's idea of "usual" is out of date | Same, p. 11: spikes are "sometimes attributed to the adaptive optimizer state becoming 'stale'". A hypothesis with some evidence |
| Growing attention scores (description only) | Same, §3.1.1 and p. 2, footnote 1: the paper is about slow divergence, "not loss spikes" |

## Our own arithmetic

- 64 characters: 26 + 26 + 10 + space + full stop. log₂ 64 = 6 bits. log₂ 50,257 = 15.6 bits, or 10.8 in natural units.
- 124.4 million (2.9) / 10 million is about 12.
- [`experiments/settle.py`](experiments/settle.py): on the walls the ball's average height is s / (2(2 − s)) for step size s and noise of size 1. With 0.8 it's 0.33, with 0.4 it's 0.125, so "less than half". Cut early (after 500 of 3,000 steps) ends at 0.205, cut late (after 2,200) at 0.023, never cut at 0.34, small steps all along at 0.80.

## Illustrations. Label them on screen

- **Everything about Pocket**: its size, its curve (6 → 4.3 → 3.1 → 2.4 → 1.7 bits), the three step sizes, the leaps, the pages. The writing is ours and uses only its 64 characters. The levels are in the range you'd expect from a small character model.
- The ravine, the balls, and the race between "cut early" and "cut late" (simulated).
- The steepening ground in section 4, and the band of what the model can bear in section 3.

## Not checked, or assumed

- That the third try read the same pages in the same order is inferred: it began at the same save, and earlier tries had failed at the same place. The script says "as far as the log shows".
- What ended these runs was technically the loss scale collapsing (gradient overflow). The loss line barely showed it. The script says "died"; the description explains.
- In one place the logbook gives 38,414 as "the exact same spot", but its own table gives that step to run 12.37. We use the table.
- Runs 12.36 and 12.37 lay between the two failures, with other optimiser settings that didn't fully take effect because of a bug. They reached 37,725 and 38,414.
- That OPT's drop came from settling isn't shown by the team. The script says "probably" and "nobody there set out to test it".
- The reasons given for the warm-up (steep ground at the start, Adam's averages based on few batches) are standard explanations, not from the papers above.
- "Most runs follow a plan like this one" is general knowledge. Newer methods that do without cooling are left out.

## Changes to the curriculum entry

- **Pocket isn't trained.** It's introduced as imagined. The entry, the part's introduction and `SERIES-GUIDE.md` still say that we train it, and so does the last paragraph of 3.3.
- **Five samples of writing instead of ten.**
- **"Spikes come from bad data" is half right.** The logbook shows that pages can be the trigger. The script keeps that, and shows that the step size decides the outcome.
- **"Attention scores growing out of control"** is a documented cause of slow divergence, not of spikes, in the paper the entry names. It's only in the description.
- **Left out:** batch size as a signal-to-noise problem (one line in the description), carrying settings from a small model to a big one, and the debate about cooling.
- **Added:** the on-call guide, the three tries from step 37,000, and the drop after each cut.
