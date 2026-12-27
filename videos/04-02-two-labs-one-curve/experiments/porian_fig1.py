"""Read the dots of Figure 1 in Porian et al. 2024 (arXiv:2406.19146v4, p. 2) out of the PDF's vector drawing, refit the lines, save data/porian_fig1.json.
   python3 experiments/porian_fig1.py <the paper's PDF>       (needs pymupdf and numpy)"""
import json, pathlib, sys
import numpy as np, pymupdf

TARGET = 5.88e23  # Chinchilla's budget, as in the paper
# colour of the dots, x of 1e17 and 1e19, y of two powers of ten; the numbers are the paper's own labels
PANELS = {
    "a": ("reproducing Kaplan", (.58, .404, .741), (160.41, 215.23), ((181.85, 6), (109.29, 8)), .835, 3000),
    "b": ("last layer counted", (.122, .467, .706), (293.98, 348.79), ((167.32, 7), (124.13, 8)), .706, 787),
    "c": ("shorter warm-up", (1., .498, .055), (427.54, 482.36), ((170.84, 7), (126.68, 8)), .602, 292),
    "d": ("decay matched to each run", (.173, .627, .173), (427.54, 482.36), None, .571, 183),
    "e": ("settings tuned per size, no decay", (.839, .153, .157), (293.98, 348.79), ((307.02, 7), (254.5, 8)), .497, 77)}
page = pymupdf.open(sys.argv[1])[1]; draw = page.get_drawings(); out = {}
# panel d: its long tick marks on the left edge
ticks = sorted({round(d["rect"].y0, 2) for d in draw if abs(d["rect"].x0 - 396.63) < .05 and d["rect"].y0 > 210 and d["rect"].height < .1})
PANELS["d"] = PANELS["d"][:3] + (((ticks[-1], 7), (ticks[0], 8)),) + PANELS["d"][4:]
for k, (name, col, (x17, x19), ((y1, e1), (y2, e2)), slope, billions) in PANELS.items():
    C, N = [], []
    for d in draw:
        r = d["rect"]
        if d.get("fill") and len(d["items"]) == 8 and 2.5 < r.width < 3 and np.allclose(d["fill"], col, atol=.002) and r.x0 > 142 * (r.y0 > 210):
            C.append(10 ** (17 + 2 * ((r.x0 + r.x1) / 2 - x17) / (x19 - x17))); N.append(10 ** (e1 + (e2 - e1) * ((r.y0 + r.y1) / 2 - y1) / (y2 - y1)))
    a, b = np.polyfit(np.log10(C), np.log10(N), 1)
    out[k] = dict(change=name, budget=[float(f"{c:.4g}") for c in C], best_size=[float(f"{n:.4g}") for n in N], paper_slope=slope, paper_size_at_chinchilla_budget_in_billions=billions)
    print(k, name, len(C), f"slope {a:.3f} (paper {slope}), at the target {10 ** (b + a * np.log10(TARGET)) / 1e9:.0f}B (paper {billions}B), first {C[0]:.3g} {N[0] / 1e6:.2f}M, last {C[-1]:.3g} {N[-1] / 1e6:.0f}M")
(pathlib.Path(__file__).parents[1] / "data" / "porian_fig1.json").write_text(json.dumps(dict(source="Porian et al. 2024, arXiv:2406.19146v4, Figure 1 (RefinedWeb), dots read from the PDF", target_budget=TARGET, panels=out), indent=1))
