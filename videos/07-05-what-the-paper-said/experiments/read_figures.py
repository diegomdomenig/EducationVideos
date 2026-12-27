"""Reads the training curves of DeepSeek-R1-Zero out of the vector figures of arXiv:2501.12948v2 (Figure 1, p. 4; Figure 9b, p. 39).
Usage: python read_figures.py <the PDF> <output folder>.   The PDF isn't in the repository."""
import csv, pathlib, sys
import pymupdf

pdf, out = pymupdf.open(sys.argv[1]), pathlib.Path(sys.argv[2])


def curves(page, colour, least):
    return [d for d in page.get_drawings() if d.get("color") == colour and len(d["items"]) >= least]


def points(d):
    p = [d["items"][0][1]] + [i[2] for i in d["items"] if i[0] == "l"]
    return [(q.x, q.y) for q in p]


def ticks(page, box, axis):
    """Centres of the number labels along one axis, and the straight line through them."""
    got = []
    for w in page.get_text("words"):
        x, y = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
        if box[0] < x < box[2] and box[1] < y < box[3]:
            try: got.append(((x if axis == "x" else y), float(w[4])))
            except ValueError: pass
    n = len(got); mx = sum(a for a, _ in got) / n; my = sum(b for _, b in got) / n
    k = sum((a - mx) * (b - my) for a, b in got) / sum((a - mx) ** 2 for a, _ in got)
    return lambda v: my + k * (v - mx)


def save(name, head, rows):
    with open(out / name, "w", newline="") as f: csv.writer(f).writerows([head, *rows])
    print(name, len(rows), rows[0], rows[-1])


p4, p39 = pdf[3], pdf[38]
blue, red = (0.0, 0.0, 1.0), (1.0, 0.0, 0.0)
if __name__ == "__main__":
    if "-v" in sys.argv:
        for p in (p4, p39): print([(round(w[0]), round(w[1]), w[4]) for w in p.get_text("words") if w[1] < 260])
    X, Y = ticks(p4, (95, 230, 285, 240), "x"), ticks(p4, (80, 90, 95, 232), "y")
    one = [d for d in curves(p4, blue, 40) if len(d["items"]) < 60][0]; vote = [d for d in curves(p4, red, 40) if len(d["items"]) < 60][0]
    save("aime.csv", ["step", "one_try", "vote_of_16"], [(round(X(a[0])), round(Y(a[1]), 4), round(Y(b[1]), 4)) for a, b in zip(points(one), points(vote))])
    X, Y = ticks(p4, (320, 230, 515, 240), "x"), ticks(p4, (300, 90, 326, 232), "y")
    line = min((d for d in curves(p4, blue, 1000)), key=lambda d: d["rect"].height)
    save("length.csv", ["step", "tokens_smoothed"], [(round(X(a)), round(Y(b))) for a, b in points(line)[::20]])
    X, Y = ticks(p39, (320, 240, 515, 252), "x"), ticks(p39, (305, 90, 326, 245), "y")
    save("wait.csv", ["step", "count"], [(round(X(a)), round(Y(b))) for a, b in points(curves(p39, blue, 40)[0])])
