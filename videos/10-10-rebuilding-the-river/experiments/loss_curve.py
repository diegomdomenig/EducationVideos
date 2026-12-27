"""Read the training curve without the rule out of Figure 2a of "mHC" (arXiv 2512.24880, p. 7): the gap in loss to the model with the rule.

    python experiments/loss_curve.py path/to/2512.24880.pdf        # writes data/lurch.json
"""
import json, pathlib, sys
import numpy as np, pymupdf
page = pymupdf.open(sys.argv[1])[6]; box = [g for g in page.get_drawings() if len(g["items"]) > 200 and g["rect"].x1 < 295][0]
pts = np.array([(i[1].x, i[1].y) for i in box["items"]] + [tuple(box["items"][-1][2])]); marks = {w[4]: ((w[1] + w[3]) / 2, (w[0] + w[2]) / 2) for w in page.get_text("words") if w[0] < 295 and w[1] < 240}
y0, y1 = marks["0.000"][0], marks["0.012"][0]; x0, x1 = marks["0"][1], marks["50000"][1]
out = dict(step=[round(float(v)) for v in (pts[:, 0] - x0) / (x1 - x0) * 50000], gap=[round(float(v), 5) for v in (y0 - pts[:, 1]) / (y0 - y1) * .012])
print(len(pts), "points, highest", max(out["gap"]), "at step", out["step"][int(np.argmax(out["gap"]))], "last", out["gap"][-1]); (pathlib.Path(__file__).resolve().parents[1] / "data/lurch.json").write_text(json.dumps(out))
