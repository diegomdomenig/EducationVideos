"""Read the second panel of Brown et al.'s Figure 8 (page 11: Llama-3-8B-Instruct on MATH, 128 questions, 10,000 tries each) out of its picture,
into data/sorted_questions.json: how often the right answer came up, in percent, and whether the vote picked it (1) or not (0).
   python experiments/sorted_questions.py <2407.21787.pdf>        (the PDF isn't kept here)"""
import json, pathlib, sys, numpy as np, pymupdf
pix = pymupdf.open(sys.argv[1])[10].get_pixmap(matrix=pymupdf.Matrix(10, 10), clip=pymupdf.Rect(205, 95, 312, 195))
a = np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w, pix.n)[..., :3].astype(int)
green, red = [abs(a - c).sum(2) < 90 for c in ((34, 139, 34), (196, 30, 58))]
FLOOR, TOP, RIGHT, WIDTH = 952, 52, 985, 6.83            # pixels: the 0% and 100% ticks, the end of the last bar, and the width of a bar
out = []
for i in range(128):
    x = round(RIGHT - (127.5 - i) * WIDTH); g, r = green[:FLOOR, x], red[:FLOOR, x]; col = np.where(g | r)[0]
    out.append([round(100 * (FLOOR - col.min()) / (FLOOR - TOP), 1), int(g.sum() > r.sum())] if len(col) else [0., 0])
(pathlib.Path(__file__).parents[1] / "data/sorted_questions.json").write_text(json.dumps(out))
h = [p for p, _ in out]; print("vote right:", sum(v for _, v in out), "of 128 =", round(100 * sum(v for _, v in out) / 128, 1), "%.  mean share right:", round(sum(h) / 128, 1), "%.  in order:", h == sorted(h))
print("no visible bar:", h.count(0.), " around 40%:", [q for q in out if 36 < q[0] < 44], " above 41% and wrong:", [q for q in out if q[0] > 41 and not q[1]])
print("lowest that the vote gets right:", next(q for q in out if q[1]), " green below 40%:", sum(v for p, v in out if p < 41), "red from 10 to 41%:", sum(1 - v for p, v in out if 10 < p < 41), "green from 10 to 41%", sum(v for p, v in out if 10 < p < 41))
