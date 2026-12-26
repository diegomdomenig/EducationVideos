"""Pieces shared by the scenes of 2.1, on top of the machine itself (machine.py)."""
import json, pathlib, re, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE), str(HERE.parents[2] / "tools")]
from style import *
from machine import *
from machine import WATER, floor

HEARD = json.loads((DATA / "word_times.json").read_text()); BARS = json.loads((DATA / "bars.json").read_text()); TOP5 = [(w.strip(), p) for w, p in BARS["last"]["top"][:5]]
SOFT, NODE, BLUE = "#A7AEBD", "#1B1F2B", "#3B82F6"; A = lambda x, y: np.array([x, y, 0.]); GROUND, FEET = -2.75, -3.45
clean = lambda w: re.sub(r"[^a-z0-9%-]", "", w.lower())


def start_of(file):
    """Seconds of the video before this scene, so that the water flows on across the cuts."""
    me = pathlib.Path(file).name; return sum(float(re.search(r"^END = ([\d.]+)", f.read_text(), re.M).group(1)) for f in sorted(HERE.glob("s[0-9]*.py")) if f.name < me)


class VoiceScene(TimedScene):
    """self.on("c1", "minus", 2) waits until the third "minus" of line c1 is spoken."""
    T, sid = {}, ""
    def t(self, line, word=None, n=0, d=0.):
        if word is None: return self.T[line] + d
        hits = [s for w, s in HEARD[self.sid][line] if clean(w) == word]
        if len(hits) <= n: raise ValueError(f"{line}: no '{word}' number {n} in {[w for w, _ in HEARD[self.sid][line]]}")
        return self.T[line] + hits[n] + d
    def on(self, line, word=None, n=0, d=-.12): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)
    def out(self, *ms, t=.35): [m.clear_updaters() for m in ms]; self.play(*[FadeOut(m) for m in ms], run_time=t)


# ---- tiles, plates, bars
def tile(s, x=0., y=0., color=INK, size=30, h=.72, w=None, fill=NODE):
    t = label(s, x, y - .0034 * size, size, color) if s else VGroup(); w = w or (t.width + .44 if s else 1.5)
    return VGroup(RoundedRectangle(width=w, height=h, corner_radius=.13 * h / .72, stroke_color=color, stroke_width=2, fill_color=fill, fill_opacity=1).move_to([x, y, 0]), t)


def gild(ts, c=GOLD, **k):
    """Colour the edge and the word of some tiles, not their inside."""
    return [x for t in ts for x in (t[0].animate(**k).set_stroke(c), t[1].animate(**k).set_color(c))]


def plate(s, x, y, size=30, color=INK, edge="#59617A"):
    """A name on a dark plate, readable in front of the rivers."""
    t = label(s, x, y - .0034 * size, size, color); return VGroup(RoundedRectangle(width=t.width + .5, height=size * .0215 + .12, corner_radius=.1, stroke_color=edge, stroke_width=1.6, fill_color="#0E1017", fill_opacity=.93).move_to([x, y, 0]), t).set_z_index(6)


def row(y=GROUND, ws=WORDS, h=.54, size=17): return VGroup(*[tile(w, XS[0] + PITCH * k, y, GOLD if k == 12 else INK, size, h, .90) for k, w in enumerate(ws)])


def feet(m, y=FEET):
    """The words, small, at the lower edge: each stays under its river wherever the view goes."""
    g = row(y).set_z_index(5)
    for k, t in enumerate(g): t.k = k; t.add_updater(lambda q: q.move_to([m.at(XS[q.k], 0)[0], y, 0]))
    return g.update()


def stick(m, *obs):
    """From here on, these travel with the building."""
    for o in obs: m.pin(o, m["camx"], m["cam"])


def posts(ps, xs, base, scale, w=.8, color=INK): return VGroup(*[Rectangle(width=w, height=max(.02, scale * p), stroke_width=0, fill_color=color, fill_opacity=.95).move_to([x, base + max(.02, scale * p) / 2, 0]) for x, p in zip(xs, ps)])


def chart(items, cx, base, tall, pitch=1.55, w=.95, size=28, pct=24):
    """Standing white bars with names below and percentages above."""
    xs = [cx + pitch * (k - (len(items) - 1) / 2) for k in range(len(items))]; sc = tall / items[0][1]
    return VGroup(posts([p for _, p in items], xs, base, sc, w), VGroup(*[label(s, x, base - .42, size) for (s, _), x in zip(items, xs)]), VGroup(*[label(f"{100 * p:.1f}%" if p < .2 else f"{100 * p:.0f}%", x, base + sc * p + .14, pct, SOFT) for (_, p), x in zip(items, xs)]))


def cells(seed, n=8): return np.random.default_rng(seed).beta(.75, .9, n)


def column(vals, x, y, w=.42, h=.19, gap=.045, level=1.):
    """A row of the table, stood on end: numbers as light."""
    mixc = lambda v: interpolate_color(ManimColor("#232838"), ManimColor(INK), float(np.clip(v, 0, 1)) * .92)
    return VGroup(*[RoundedRectangle(width=w, height=h, corner_radius=.035, stroke_color="#59617A", stroke_width=1, fill_color=mixc(v), fill_opacity=1).move_to([x, y + (h + gap) * (k + .5), 0]) for k, v in enumerate(vals)]).set_opacity(level)


class Band(ImageMobject):
    """The table of 1.3 as a low, wide band: a few of its 50,257 rows."""
    def __init__(self, x, y, w=12.4, h=.90, rows=5, seed=4):
        r = np.random.default_rng(seed); s = config.pixel_height / 8; W, H = int(w * s), int(h * s); n = int(w / .16); v = r.beta(.7, 1.1, (rows, n)); im = np.zeros((H, W, 4), np.uint8); px, py = W / n, H / rows; g = max(1, int(round(.022 * s)))
        X, Y = np.arange(W), np.arange(H); i, j = np.minimum((Y / py).astype(int), rows - 1), np.minimum((X / px).astype(int), n - 1); on = ((Y % py) >= g)[:, None] & ((X % px) >= g)[None, :]; val = 38 + 175 * v[i][:, j]; im[..., :3] = np.where(on, val, 0)[..., None]; im[..., 3] = np.where(on, 255, 0); fade = np.clip(np.minimum(X, W - X) / (.9 * s), 0, 1); im[..., 3] = im[..., 3] * fade[None, :]
        super().__init__(im, scale_to_resolution=config.pixel_height); self.height = h; self.move_to([x, y, 0]); self.rowh = h / rows


def lift(a, b, color=INK, w=3): return ShowPassingFlash(Line(a, b, color=color, stroke_width=w), time_width=.7)
def small(s, x, y, c):
    t = words(s, 18, c).move_to([x, y, 0], aligned_edge=LEFT if x < 0 else RIGHT); return VGroup(RoundedRectangle(width=t.width + .24, height=.36, corner_radius=.08, stroke_width=0, fill_color="#0E1017", fill_opacity=.88).move_to(t), t).set_z_index(7)
def tag(s="illustration", x=-6.7): return small(s, x, -3.78, SOFT)
def high(s, x=-6.7): return small(s, x, 3.74, SOFT)
def ball(x=0., y=0., r=.11): return glow_dot([x, y, 0], r, GOLD)


def suitcase(x, y, s=1.):
    """1.7's case, shut and small."""
    b = RoundedRectangle(width=.62, height=.40, corner_radius=.07, stroke_color=INK, stroke_width=2.4, fill_color="#262B3A", fill_opacity=1); h = RoundedRectangle(width=.2, height=.14, corner_radius=.05, stroke_color=INK, stroke_width=2.4).shift(UP * .24)
    return VGroup(h, b, *[Line([q, -.15, 0], [q, .15, 0], stroke_width=2, color="#48506A") for q in (-.17, .17)]).scale(s).move_to([x, y, 0])


# ---- frames that two scenes share
def columns(level=1.):
    """Thirteen lit columns over the strip, places already added. Where 2 ends and 3 begins."""
    return VGroup(*[column(np.clip(cells(sum(map(ord, w))) * .72 + .42 * cells(900 + k) - .08, 0, 1), XS[k], -.62, level=level) for k, w in enumerate(WORDS)])


def edge(): return Line([XS[-1] + .30, -.66, 0], [XS[-1] + .30, 1.28, 0], color=GOLD, stroke_width=3)
def final_chart(): return chart(TOP5, 0, .35, 2.35, 1.8, 1.0, 28, 25)
FINAL = dict(cam=ROOF + 4.4, foot=-9., top=ROOF + 3.55, bright=1.) | {f"r{k}": .25 for k in range(12)}
