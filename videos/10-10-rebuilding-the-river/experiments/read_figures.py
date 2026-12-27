"""Read two figures of "Attention Residuals" (arXiv 2603.15031) out of its PDF.

Figure 8 (p. 13): how much each floor takes from each earlier stream. The cells are
vector rectangles, and the printed colour bar turns their fills into weights.
Figure 5b (p. 10): how strongly each floor pours, ordinary model and looking back.

    python experiments/read_figures.py path/to/2603.15031.pdf
Needs pymupdf and numpy. Writes data/lookback.json.
"""
import json
import pathlib
import sys

import numpy as np
import pymupdf

HERE = pathlib.Path(__file__).resolve().parent


def colour_bar(page):
    """Colour -> weight, from the printed bar: 0 at y = 312.85, 0.8 at y = 121.66."""
    strip = page.get_pixmap(dpi=288, clip=pymupdf.Rect(526, 98, 527.5, 312.8))
    pixels = np.frombuffer(strip.samples, np.uint8).reshape(strip.height, strip.width, -1)[:, strip.width // 2, :3]
    y = 98 + (np.arange(strip.height) + 0.5) * 72 / 288
    return pixels / 255, (312.85 - y) * 0.8 / (312.85 - 121.66)


def read(fill, bar):
    miss = ((bar[0] - np.array(fill)) ** 2).sum(1)
    return bar[1][miss.argmin()], miss.min() ** 0.5


def heat_maps(page):
    bar = colour_bar(page)
    cells = [(g["rect"], g["fill"]) for g in page.get_drawings()
             if g["fill"] and g["type"] == "fs" and 6 < g["rect"].width < 7 and 6 < g["rect"].height < 7]
    split = page.rect.width / 2 - 10
    maps = {}
    for name, group in (("attention", [c for c in cells if c[0].x0 < split]),
                        ("mlp", [c for c in cells if c[0].x0 >= split])):
        left, top = min(r.x0 for r, _ in group), min(r.y0 for r, _ in group)
        w, h = np.median([r.width for r, _ in group]), np.median([r.height for r, _ in group])
        grid, worst = np.full((16, 32), np.nan), 0
        for r, fill in group:
            value, miss = read(fill, bar)
            grid[round((r.y0 - top) / h), round((r.x0 - left) / w)] = value
            worst = max(worst, miss)
        maps[name] = grid
        print(name, "cells", len(group), "worst colour miss", round(worst, 4))
    return maps


def curves(page):
    """The two coloured lines of the middle panel, as floor -> strength."""
    out = []
    for g in page.get_drawings():
        colour = g["color"]
        if not colour or max(colour) - min(colour) < 0.15:
            continue
        points = [i[1] for i in g["items"] if i[0] == "l"] + [i[-1] for i in g["items"][-1:] if i[0] == "l"]
        if len(points) >= 20 and 220 < points[0].x < 260:
            out.append((colour, [(p.x, p.y) for p in points]))
    return out


def main():
    book = pymupdf.open(sys.argv[1])
    maps = heat_maps(book[12])
    for name, m in maps.items():
        print(name, "row sums", np.nansum(m, 1).round(2))
        for row in (3, 7, 11, 14, 15):
            best = np.argsort(-np.nan_to_num(m[row]))[:4]
            print("  floor", row + 1, [(int(i), round(float(m[row, i]), 2)) for i in best], "word", round(float(m[row, 0]), 2))
    strength = {}
    for colour, pts in curves(book[9]):
        print("line", [round(c, 2) for c in colour], len(pts), pts[0], pts[-1])
        values = [round((211.54 - y) * 15 / 119.55, 3) for _, y in pts]  # axis: 0 at y = 211.54, 15 at 91.99
        print("   ", values)
        strength["looking back" if colour[0] > colour[2] else "ordinary"] = values
    (HERE.parent / "data" / "lookback.json").write_text(json.dumps({
        "attention": [[None if np.isnan(v) else round(float(v), 3) for v in r] for r in maps["attention"]],
        "mlp": [[None if np.isnan(v) else round(float(v), 3) for v in r] for r in maps["mlp"]],
        "strength": strength}))


if __name__ == "__main__":
    main()
