"""Reads the two o1 charts and the s1 chart into data/charts.json. OpenAI's lower axes carry no numbers, only the small
marks of a logarithmic scale. We check that those marks fit 2..9 and 20..90, which gives ratios between dots, and no unit.
Positions are pixels: OpenAI's "compute.png" (1980 x 1113), dot centres and marks found by looking for dark connected blobs;
s1 (arXiv:2501.19393v3, Figure 4a), page 5 drawn at 2.5 times, read by eye.   python3 experiments/read_axis.py"""
import json, pathlib
import numpy as np

CHARTS = {
    "train": ([328, 393, 440, 476, 505, 530, 551, 570, 699, 765, 811, 847, 876, 901, 923, 942],
              [(234, 710), (430, 622), (557, 548), (665, 543), (703, 516), (778, 496), (852, 486), (933, 410)]),
    "test": ([1172, 1248, 1301, 1343, 1377, 1405, 1430, 1452, 1601, 1676, 1730, 1771, 1805, 1834, 1859, 1880],
             [(1202, 814), (1321, 775), (1482, 680), (1587, 590), (1701, 496), (1861, 386), (1900, 358)])}
out = {}
for name, (marks, dots) in CHARTS.items():
    values = np.log10(np.r_[2:10, 20:100:10]); decade, start = np.polyfit(values, marks, 1)
    miss = np.abs(np.array(marks) - decade * values - start).max()
    x, y = np.array(dots, float).T; times = 10 ** ((x - x[0]) / decade); score = (987 - y) / 8.4  # 0 at y = 987, 100 at y = 147
    per_doubling, base = np.polyfit(np.log2(times), score, 1); worst = np.abs(score - base - per_doubling * np.log2(times)).max()
    print(f"{name}: marks fit to {miss:.1f} px; last dot is {times[-1]:.0f} times the first; {per_doubling:.1f} points per doubling, worst miss {worst:.1f}")
    print("   times", times.round(1), "\n   score", score.round(1))
    out[name] = {"times_first_dot": times.round(2).tolist(), "score": score.round(1).tolist(), "points_per_doubling": round(per_doubling, 2)}

px = np.array([(253, 568), (399, 449), (540, 354), (603, 306), (650, 282), (670, 258), (701, 258)], float)
tokens = 1024 * 2 ** ((px[:, 0] - 258) / 145.3); solved = (20 + (521 - px[:, 1]) / 7.17) * 0.3
print("s1: tokens", tokens.round(-2), "solved of 30", solved.round(1))
out["s1"] = {"tokens": tokens.round(-2).tolist(), "solved_of_30": solved.round().tolist()}
gema = [(369, 155), (458, 211), (479, 245), (496, 282), (515, 334), (536, 354)]          # arXiv:2507.14417v2, Figure 3, top left, five distractors; page 6 at 2.5 times, by eye. 100% at y = 145, 95% at y = 222.5
out["opus4_five_distractors"] = {"accuracy": [round(100 - (y - 145) / 77.5 * 5, 1) for _, y in gema], "pixel_x": [x for x, _ in gema]}; print("Claude Opus 4:", out["opus4_five_distractors"]["accuracy"])
for n, right in ((1, 11.1), (64, 12.5), (1000, 13.9)): print(f"{n} attempts: ${n * 10_000 * 60 / 1e6:.2f} a question at an assumed 10,000 tokens, {right} of 15")
pathlib.Path(__file__).parent.parent.joinpath("data/charts.json").write_text(json.dumps(out, indent=1))
