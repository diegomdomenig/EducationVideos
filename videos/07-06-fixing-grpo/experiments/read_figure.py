"""Reads four curves out of the vector Figure 5 (page 7) of Liu et al., arXiv:2503.20783v2.
Usage: python read_figure.py <the PDF> <output folder>.   The PDF isn't in the repository."""
import csv, pathlib, sys
import pymupdf

page, out = pymupdf.open(sys.argv[1])[6], pathlib.Path(sys.argv[2])
WORDS = page.get_text("words")


def scale(box, axis):
    """Line through the number labels in a strip beside the panel ('1.4k' counts as 1400)."""
    got = []
    for w in WORDS:
        x, y = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
        if box[0] < x < box[2] and box[1] < y < box[3]:
            t = w[4]
            try: got.append(((x if axis == "x" else y), float(t[:-1]) * 1000 if t.endswith("k") else float(t)))
            except ValueError: pass
    n = len(got); mx = sum(a for a, _ in got) / n; my = sum(b for _, b in got) / n
    k = sum((a - mx) * (b - my) for a, b in got) / sum((a - mx) ** 2 for a, _ in got)
    print("  ticks", got)
    return lambda v: my + k * (v - mx)


def curves(x0, x1, y0, y1):
    for d in page.get_drawings():
        r, c = d["rect"], d.get("color")
        if len(d["items"]) > 7 and d["width"] and d["width"] > 1 and x0 < r.x0 < x1 and y0 < r.y0 < y1:
            p = [d["items"][0][1]] + [i[2] for i in d["items"] if i[0] == "l"]
            yield ("without the division" if c[0] > .52 else "GRPO"), [(q.x, q.y) for q in p]


PANELS = {  # panel: where its curves start, strip with the x labels, strip with the y labels
    "right answers, tokens": ((130, 145, 290, 340), (125, 353, 240, 364), (112, 285, 133, 357)),
    "wrong answers, tokens": ((258, 272, 290, 340), (255, 353, 365, 364), (238, 285, 260, 357)),
    "score, percent": ((386, 400, 290, 340), (384, 353, 495, 364), (370, 292, 388, 357)),
}
rows = []
for name, (where, xs, ys) in PANELS.items():
    fx, fy = scale(xs, "x"), scale(ys, "y")
    for run, pts in curves(*where):
        v = [(round(fx(x)), round(fy(y), 1)) for x, y in pts]
        print(name, "|", run, v)
        rows += [(name, run, *q) for q in v]
with open(out / "lengths.csv", "w", newline="") as f:
    csv.writer(f).writerows([("panel", "run", "step", "value"), *rows])
