"""Reads the two learning curves out of Figure 3a of the AlphaGo Zero paper (Silver et al. 2017).

    python read_curves.py <agz_unformatted_nature.pdf> <out.csv>

The PDF is the authors' version at UCL: https://discovery.ucl.ac.uk/id/eprint/10045895/
The figure is an image, so each value is good to roughly 50 Elo points and a quarter of an hour.
"""
import csv
import sys

import numpy as np
import pymupdf

doc = pymupdf.open(sys.argv[1])
xref = doc[6].get_images(full=True)[0][0]
pix = pymupdf.Pixmap(doc, xref)
img = np.frombuffer(pix.samples, np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3].astype(int)
r, g, b = img[..., 0], img[..., 1], img[..., 2]

# the axes of panel a: the ticks stick out to the left of the y axis and below the x axis
panel = img[:, :900]
dark = panel.max(axis=2) - panel.min(axis=2) < 30
dark &= panel.max(axis=2) < 190
axis_x = int(np.argmax(dark[:, :400].sum(axis=0)))
axis_y = int(np.argmax(dark[:, 150:].sum(axis=1)))


def groups(idx):
    out = [[idx[0]]]
    for i in idx[1:]:
        out[-1].append(i) if i - out[-1][-1] <= 2 else out.append([i])
    return [float(np.mean(o)) for o in out]


yt = groups(np.where(dark[:, axis_x - 4:axis_x - 1].all(axis=1))[0])
xt = groups(np.where(dark[axis_y + 4:axis_y + 8, :800].all(axis=0))[0])
print("axes", axis_x, axis_y, "y ticks", yt, "x ticks", xt)
assert len(yt) == 10 and len(xt) >= 8, "ticks not found"
to_elo = np.polyfit(yt, np.arange(5000, -4001, -1000), 1)
to_h = np.polyfit(xt[:8], np.arange(0, 71, 10), 1)

self_play = (b > 170) & (r < 120) & (g > 110) & (g < 185)
human = (r > 130) & (b > 110) & (g < 100)
# keep the legend out
legend_top = np.polyval(np.polyfit(np.arange(5000, -4001, -1000), yt, 1), -2000)


def curve(mask, hour):
    x = np.polyval(np.polyfit(np.arange(0, 71, 10), xt[:8], 1), hour)
    ys = []
    for col in range(int(round(x)) - 1, int(round(x)) + 2):
        rows = np.where(mask[:, col])[0]
        if hour > 25:
            rows = rows[rows < legend_top]
        ys += list(rows)
    return round(float(np.polyval(to_elo, np.median(ys)))) if ys else ""


with open(sys.argv[2], "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["hour", "self_play_elo", "human_games_elo"])
    for h in np.arange(0.5, 72, 0.5):
        w.writerow([h, curve(self_play, h), curve(human, h)])
