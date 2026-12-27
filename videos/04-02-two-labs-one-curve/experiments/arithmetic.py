"""Every sum in the script, from numbers in the papers.   python3 experiments/arithmetic.py       (needs numpy)"""
import json, pathlib
import numpy as np
P = json.loads((pathlib.Path(__file__).parents[1] / "data" / "porian_fig1.json").read_text())["panels"]
gopher, target = 5.76e23, 5.88e23
print("Kaplan's rule (Fig. 14: 1.3e9 (C / 1 PF-day)^0.73) at Gopher's budget: %.0f billion, against 67 in Hoffmann et al." % (1.3 * (gopher / 8.64e19) ** .73))
print("Ten times the budget: Kaplan x%.1f model, x%.1f text; Chinchilla x%.1f both" % (10 ** .73, 10 ** .27, 10 ** .5))
print("Uncounted head, Porian Table 2: 0.331M written down of 5.173M, x%.1f; largest model %.0f%%" % (5.173 / .331, 100 * (1 - 825.9 / 901.7)))
print("Warm-up: %.2f billion tokens" % (3000 * 2 ** 19 / 1e9), "; whole planned run: %.0f billion" % (2.5e5 * 2 ** 19 / 1e9))
b, e = P["b"], P["e"]
print("Tokens read by the best runs, long warm-up (billions):", [round(c / 6 / n / 1e9, 2) for c, n in zip(b["budget"], b["best_size"])][:6])
print("Steps of half a million tokens for the best sizes of panel e:", [round(c / 6 / n / 2 ** 19) for c, n in zip(e["budget"], e["best_size"])][:6])
print("Steps for the largest run of panel e: %.0f" % (e["budget"][-1] / 6 / e["best_size"][-1] / 2 ** 19), "; largest run of panel b: %.1f billion tokens" % (b["budget"][-1] / 6 / b["best_size"][-1] / 1e9))
print("First dot counted in full (interpolated in Table 2): %.1f million" % np.exp(np.interp(np.log(P["a"]["best_size"][0] / 1e6), np.log([1.049, 1.741]), np.log([7.504, 9.810]))))
a = dict(zip([f"{c:.1e}" for c in P["a"]["budget"]], P["a"]["best_size"])); e = dict(zip([f"{c:.1e}" for c in e["budget"]], e["best_size"]))
for c in a: print("  budget", c, "best size in millions, first and last panel: %.1f  %.1f" % (a[c] / 1e6, e.get(c, np.nan) / 1e6))
print("Chinchilla's budget lies %.0f times beyond the last dot" % (target / 2.56e19))
w = 2 * 1.2816 * .018  # 80% interval from Epoch's standard error, 0.018
print("Epoch: width %.3f. Runs for a width of 0.001: rounded 50^2 x 240 = %d; unrounded %.0f^2 x 240 = %.0f" % (w, 50 ** 2 * 240, w / .001, (w / .001) ** 2 * 240))
r = np.random.default_rng(1)  # does the wobble of a fitted slope really halve with four times the dots?
for n in (240, 960, 3840):
    s = [np.polyfit(x := r.uniform(0, 3, n), .5 * x + r.normal(0, .25, n), 1)[0] for _ in range(1000)]
    print("  toy line, %4d dots: middle 80%% of the slopes is %.4f wide" % (n, np.quantile(s, .9) - np.quantile(s, .1)))
print("Llama 3: %.0f tokens per parameter in its fit, %.1f as trained; 8B on 15T: %.0f" % (16.55e12 / 402e9, 15.6e12 / 405e9, 15e12 / 8e9))
