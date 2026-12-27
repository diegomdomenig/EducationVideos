"""Read the runs of Hoffmann et al. 2022, Figure 3 (left), out of the vector drawing in the PDF, and check our arithmetic.

    python experiments/read_valleys.py path/to/2203.15556.pdf     (needs pymupdf, numpy)

Writes data/valleys.json. The values are read off a figure: good to about 0.005 in loss and 2% in size.
"""
import json, pathlib, sys
import numpy as np
import pymupdf

BUDGETS = [6e18, 1e19, 3e19, 6e19, 1e20, 3e20, 6e20, 1e21, 3e21]
page = pymupdf.open(sys.argv[1])[5]
draw = page.get_drawings()

# grid lines of the left panel give the two scales
vert, hori = set(), set()
for d in draw:
    if len(d["items"]) == 1 and d["items"][0][0] == "l":
        a, b = d["items"][0][1:]
        if max(a.x, b.x) < 225 and d["color"] and abs(d["color"][0] - .8) < .01:
            if abs(a.x - b.x) < .01: vert.add(round(a.x, 2))
            elif abs(a.y - b.y) < .01: hori.add(round(a.y, 2))
vert, hori = sorted(vert), sorted(hori)
print("vertical", vert, "\nhorizontal", hori)

words = page.get_text("words")
near = lambda v, grid: min(grid, key=lambda g: abs(g - v))
xt = {w[4]: near((w[0] + w[2]) / 2, vert) for w in words if w[4] in ("100M", "1B") and w[0] < 200 and 196 < w[1] < 200}
yt = {float(w[4]): near((w[1] + w[3]) / 2, hori) for w in words if w[0] < 84 and w[4] in ("2.0", "3.2")}
print(xt, yt)
size = lambda x: 10 ** (8 + (x - xt["100M"]) / (xt["1B"] - xt["100M"]))
loss = lambda y: 2.0 + 1.2 * (y - yt[2.0]) / (yt[3.2] - yt[2.0])

# legend swatches, top to bottom, give the colour of each budget
legend = sorted((d["rect"].y0, d["color"]) for d in draw if len(d["items"]) == 1 and d["items"][0][0] == "l"
                and d["rect"].x0 < 125 and 120 < d["rect"].y0 < 195 and d["color"] and not (abs(d["color"][0] - .8) < .01) and d["rect"].width < 14)
colours = [c for _, c in legend]
print(len(colours), "budgets in the legend")
out = []
for C, col in zip(BUDGETS, colours):
    pts = sorted({(round(size((d["rect"].x0 + d["rect"].x1) / 2) / 1e6, 1), round(loss((d["rect"].y0 + d["rect"].y1) / 2), 4))
                  for d in draw if d["fill"] and d["color"] == col and len(d["items"]) == 8 and d["rect"].x1 < 225 and d["rect"].width < 6
                  and not (d["rect"].x0 < 126 and d["rect"].y0 > 120)})   # the legend's own dots
    low = min(pts, key=lambda p: p[1])
    out.append(dict(budget=C, runs=pts, best=low, tokens_of_best_billion=round(C / 6 / (low[0] * 1e6) / 1e9, 2)))
    print(f"{C:.0e}  {len(pts):2} runs   best {low[0]:8.0f}M at {low[1]:.3f}")
(pathlib.Path(__file__).parents[1] / "data" / "valleys.json").write_text(json.dumps(out, indent=1))

c, l = np.array(BUDGETS), np.array([o["best"][1] for o in out])
for floor in (0, 1.69):
    k, b = np.polyfit(np.log10(c[:6]), np.log10(l[:6] - floor), 1)
    g = 10 ** (b + k * np.log10(c[6:])) + floor
    print(f"floor {floor}: line through the first six, slope {k:.3f}; predicts {g.round(3)}, found {l[6:]}; ten times the budget leaves {10 ** k:.2f} of the gap; largest miss on the six {abs(10 ** (b + k * np.log10(c[:6])) + floor - l[:6]).max():.3f}")

E_, A, B, al, be = 1.69, 406.4, 410.7, .34, .28
L = lambda N, D: E_ + A / N ** al + B / D ** be
best = lambda C: min((L(N, C / 6 / N), N) for N in np.logspace(7, 13, 6001))
C3 = 6 * 174.6e9 * 300e9
print(f"\nGPT-3: {C3:.3g} operations; at 1e15 a second {C3 / 1e15 / 86400 / 365.25:.1f} years")
f = np.polyfit(np.log([1.23e22, 5.76e23]), np.log([10e9, 67e9]), 1); N1 = np.exp(np.polyval(f, np.log(C3)))
print(f"their Table 3 (approach 1) between its rows: {N1 / 1e9:.1f}B parameters, {C3 / 6 / N1 / 1e12:.2f}T tokens (6ND)")
f = np.polyfit(np.log([1.32e22, 6.88e23]), np.log([10e9, 67e9]), 1); print(f"Table A3 (approach 2): {np.exp(np.polyval(f, np.log(C3))) / 1e9:.1f}B")
l0, n0 = best(C3); print(f"fitted formula (approach 3): {n0 / 1e9:.1f}B, {C3 / 6 / n0 / 1e12:.2f}T")
print(f"20 tokens per parameter: {(C3 / 120) ** .5 / 1e9:.1f}B, {20 * (C3 / 120) ** .5 / 1e12:.2f}T")
for n, d_ in ((174.6e9, 3e11), (51e9, 1.02e12)): print(f"formula at {n / 1e9:.0f}B, {d_ / 1e12:.2f}T: loss {L(n, d_):.3f} = floor + {A / n ** al:.3f} + {B / d_ ** be:.3f}")
s = al * be / (al + be); print(f"along the best line the gap goes as C^-{s:.3f}: ten times leaves {10 ** -s:.2f}, halving costs {2 ** (1 / s):.0f} times")
print(f"Kaplan, no floor, exponent 0.05: ten times leaves {10 ** -.05:.2f}, halving the loss costs {2 ** 20:,} times")

# --- what the video uses -------------------------------------------------------------------
BITS = 1 / np.log(2)
print("\nin bits:", dict(zip(BUDGETS, (l * BITS).round(3))))
def fit(floor, n=6):
    k, b = np.polyfit(np.log10(c[:n]), np.log10(l[:n] - floor), 1)
    return k, b, 10 ** (b + k * np.log10(c)) + floor
floors = np.arange(0, 2.3, .01)
miss = [((fit(f)[2][:6] - l[:6]) ** 2).mean() ** .5 for f in floors]; own = float(floors[int(np.argmin(miss))])
for f in (0, own):
    k, b, g = fit(f); print(f"floor {f:.2f} nats = {f * BITS:.2f} bits, chosen from the first six only: tenfold leaves {10 ** k:.2f}; at 3e21 it predicts {g[-1] * BITS:.3f} bits, found {l[-1] * BITS:.3f}; misses on the six {((fit(f)[2][:6] - l[:6]) * BITS).round(3)}")
bottoms = []
for o in out:
    r = np.array(o["runs"]); a = np.polyfit(np.log10(r[:, 0]), r[:, 1], 2); bottoms.append(10 ** (-a[1] / 2 / a[0]) * 1e6)
print("bottoms of fitted parabolas, million:", (np.array(bottoms) / 1e6).round(), " size grows as budget to the power", np.polyfit(np.log(c), np.log(bottoms), 1)[0].round(2))
print(f"from 1e19 to 1e21: bottom moves {bottoms[7] / bottoms[1]:.1f} times to the right (best runs: {out[7]['best'][0] / out[1]['best'][0]:.1f})")
print("tokens per parameter at the bottoms:", (c / 6 / np.array(bottoms) ** 2).round(1))
goal = L(174.6e9, 3e11); x = next(q for q in np.arange(.05, 1, .005) if L((q * C3 / 120) ** .5, 20 * (q * C3 / 120) ** .5) <= goal)
print(f"formula: 20 tokens per parameter reaches GPT-3's shape at {x:.2f} of the bill")
(pathlib.Path(__file__).parents[1] / "data" / "line.json").write_text(json.dumps(dict(floor_from_six_nats=round(own, 2), ruler_zero=fit(0)[2].round(4).tolist(), ruler_floor=fit(own)[2].round(4).tolist(), found=l.tolist(), bottoms_million=(np.array(bottoms) / 1e6).round(1).tolist()), indent=1))
