"""Recomputes the shares of 7.12 from the papers' own tables:   python3 shares.py
Share = (score - score before the lessons) / (expert's score - score before), per subject, then averaged. That is the paper's "normalised score"."""
import json, pathlib
d = json.loads((pathlib.Path(__file__).parent.parent / "data/scores.json").read_text())
subjects = lambda r: ((r[0] + r[1]) / 2, (r[2] + r[3]) / 2, r[4])
low, top = subjects(d["before"]), subjects(d["expert"])
print("maths before, expert:", low[0], top[0])
for way in ("row", "mixed", "merged"):
    x = subjects(d[way]); s = [(a - b) / (c - b) for a, b, c in zip(x, low, top)]
    print(f"{way:7} maths {x[0]:.1f}   shares: maths {s[0]:.3f}  instructions {s[1]:.3f}  programs {s[2]:.3f}   average {sum(s) / 3:.3f}")
s = d["samsung"]; apart = sum(s["hours_experts"]) + s["hours_merging"]
print(f"Samsung: {s['hours_mixed']:.0f} against {apart:.0f} GPU-hours = {s['hours_mixed'] / apart:.3f}; averages {sum(s['mixed']) / 9:.1f} mixed, {sum(s['merged_on_own_pages']) / 9:.1f} merged")
for name, a, b, t in (("SWE-bench Verified", 65.8, 71.7, 72.5), ("Humanity's Last Exam", 25.6, 26.7, 32.1)): print(f"Nemotron 3 Ultra, {name}: {(b - a) / (t - a):.3f}")
