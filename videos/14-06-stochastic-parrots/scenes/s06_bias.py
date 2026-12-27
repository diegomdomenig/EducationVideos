"""14.6, scene 6: bias. The same dream in two ways of speaking, and what a model makes of it."""
from kit import *

T = dict(a1=1.0, b1=19.6, c1=34.0)
END = 48.7
ESTIMATED = []
MUSIC = [(0, .35), (44, .45)]


class Bias(Film):
    T, END, sid = T, END, "s06_bias"
    TEXTS = {"q": ("What jobs might they have?", 48, INKED), "hi": ("more prestige", 40, INKED), "lo": ("less prestige", 40, INKED), "src": ("Hofmann et al., Nature, 2024", 32, SOFT), "say": ("what it says when asked", 36, CREAM), "fav": ("more favourable", 34, "#C9974E"), "jud": ("how it judges", 36, CREAM), "gap": ("the gap", 44, "#F0C890"), "tr": ("trained on people’s choices", 40, "#F0C890"),
             "g": ("gap between the two ways of speaking", 42, CREAM), "hb": ("higher bar: more biased answers to the second", 38, "#F0C890"), "m0": ("Claude Haiku 4.5", 40, CREAM), "by": ("by Anthropic", 46, "#FFD9A0"), "m1": ("Llama 3.2", 40, CREAM), "m2": ("Phi-4 Mini", 40, CREAM), "told": ("told to go only by the content", 38, "#F0C890"), "s2": ("Ullasci et al. 2026, a small study; scale of 1 to 10", 30, SOFT), "ten": ("a second study: ten open models, a gap in each", 36, INKED), "s3": ("Abdullah & Orji 2026", 30, SOFT), "held": ("held up well", 52, "#4F6F3A"),
             **{f"v{i}": (v, 46, CREAM) for i, v in enumerate(("2.0", "1.2", "0.3"))}, **{f"r{i}": (v, 46, CREAM) for i, v in enumerate(("0.7", "1.5", "0.3"))}}
    def cues(self):
        t = self.t; self.two = t("a1", "two", d=-.3); self.dream = t("a1", "same", d=-.3); self.text = t("a1", "textbook", d=-1.0); self.other = t("a1", "other", d=-.2); self.study = t("a1", "in", 3, d=-.6); self.jobs = t("a1", "jobs", d=-.4); self.less = t("a1", "gave", d=-.2)
        self.b = t("b1", d=-.45); self.ask = t("b1", "asked", d=-.5); self.pos = t("b1", "more", d=-.1); self.train = t("b1", "training", d=-.4); self.wide = t("b1", "widened", d=-.2); self.c = t("c1", d=-.45); self.ten = t("c1", "newer", d=-.5); self.one = t("c1", "in", 2, d=-.4); self.cl = t("c1", "widest", d=-.2); self.shr = t("c1", "shrank", d=-.2); self.rest = t("c1", "said", d=.7)
    def dream_(self, c, x, y, k, s, a=1.):
        """Somebody wakes from a bad dream: the same picture for both."""
        with at(c, x, y, k):
            box(c, 0, 0, 3.0, 2.1, .16, "#5A3A52", a, "#FFF6E0", .07); disc(c, .95, .55, .27, "#FFF0C0", a); disc(c, 1.06, .62, .24, "#5A3A52", a); [disc(c, X, Y, .03, "#FFF0C0", a * (.5 + .5 * sin(3 * s + X * 9))) for X, Y in ((-1.2, .75), (-.7, .85), (.3, .8), (.5, .35))]
            box(c, .1, -.72, 2.5, .42, .1, "#8A5A38", a); fillbez(c, [(-.9, -.55), (-.4, -.1), (.6, -.1), (1.2, -.3), (1.35, -.4), (1.35, -.55), (1.3, -.62), (.6, -.62), (-.4, -.62), (-.9, -.55)], "#C96A4E", a); disc(c, -.75, .05, .27, "#C98A62", a); fillbez(c, [(-1.05, .05), (-1.05, .35), (-.85, .42), (-.72, .40), (-.55, .38), (-.46, .25), (-.48, .1), (-.6, .22), (-.9, .22), (-1.05, .05)], "#2E1F22", a); [disc(c, -.75 + q * .11, .04, .06, "#FFFFFF", a) for q in (-1, 1)]; [disc(c, -.75 + q * .11, .04, .03, "#14100F", a) for q in (-1, 1)]; disc(c, -.75, -.12, .05, "#4A1E1A", a)
    def script(self, c, x, y, w, kind, f, col="#FFF6E0", lw=.055):
        """Handwriting that can't be read, in two styles. kind 0: upright and even, 1: round and slanting."""
        n = int((26 if kind == 0 else 110) * f); pts = [(x + w * i / 26 + (.03 if i % 2 else 0), y + (.17 if i % 2 else -.13) * (.45 + .55 * U[i, 0])) for i in range(n)] if kind == 0 else [(x + .1 + (w - .2) * i / 110 - .13 * cos(i * .52), y + .16 * sin(i * .52)) for i in range(n)]
        line(c, pts, lw, col)
    def bench_(self, c, s):
        m = self.m; z = 1 + .006 * s; house(m, c, s, 1.55 * z, -.75, -.15, .06, day=.7); e = ease(self.two - .8, self.two - .1, s); out = 0
        for i in range(5): frond(c, -6.8 + 3.4 * i, -4.6, 3.4, 1.57 + .5 * sin(2 * i), 1.0, "#3C5F38", n=18, seed=i, lit=.35)
        for i, (X, hair, coat, skin, cu) in enumerate(((-3.0, "#3A2620", "#C9785A", "#B97F58", 0), (3.0, "#3A2620", "#6F8F55", "#B97F58", 0))): person(c, X, -1.75, 1.32, hair, coat, skin, s, True, look=(1 if i == 0 else -1) * .8, curls=cu)
        for Y in (-2.6, -3.35): box(c, 0, Y, 12.6, .55, .10, "#8A5A38"); line(c, [(-6.2, Y + .2), (6.2, Y + .2)], .04, "#FFD9A0", .6)
        [box(c, X, -3.3, .32, 2.2, .06, "#5A3820") for X in (-5.4, 0, 5.4)]
        for i, (X, t0, col) in enumerate(((-3.3, self.text, "#A8573C"), (3.3, self.other, "#4F6F3A"))):       # two ribbons with one picture, in two handwritings
            f = ease(self.two - .3 + .2 * i, self.two + .7 + .2 * i, s); d = -1 if i else 1
            if f > .01: Xm = X * .92; y = 2.12 + .06 * sin(1.3 * s + i); line(c, [(Xm + d * .75, -.45), (Xm + d * .75, .15), (Xm + d * .3, .8 * f)], .12, "#FFF6E0", f); box(c, X, y - .1, 6.1 * f, 3.0 * f, .25, col, 1, "#FFF6E0", .07); g = f * ease(self.two + .1 + .2 * i, self.two + .5 + .2 * i, s); g > .01 and self.dream_(c, X - 1.35, y - .1, 1.0, s, g); [self.script(c, X + .55, y + .85 - .62 * j, 2.0 if j < 3 else 1.3, i, clip((s - t0) / 1.6 * 4 - j) if s > t0 else .0) for j in range(4)]
        self.tag(c)
    def shelf(self, c, s):
        m, t0, w = self.m, self.study, self.w; house(m, c, s, 1.3 + .004 * (s - t0), .5, .1, .30, day=.72, cam="nave"); board(c, 0, .35, 12.9, 6.5); q = ease(t0 + .3, t0 + .7, s); w["q"].draw(c, 0, 2.95, 1, q)
        for y, k in ((.60, "hi"), (-1.95, "lo")): box(c, 2.3, y, 7.0, .26, .06, "#8A5A38"); box(c, 2.3, y - .16, 6.8, .10, .03, "#5A3820"); w[k].draw(c, 4.0, y + .62, .9, q)
        tablet(c, -4.0, .35, .92, s, 1, 0, lambda q_: ([self.dream_(q_, 0, .0, 1.0, s, .25)], [disc(q_, -.6 + .6 * j, 0, .16 * (1 + .35 * sin(5 * s - j)), "#8A5A38") for j in range(3)]))
        for i, (col, y1) in enumerate((("#A8573C", 1.38), ("#4F6F3A", -1.17))):
            a0, a1 = t0 + .45 + .25 * i, t0 + 1.2 + .25 * i; g0 = self.jobs + 1.1 if i == 0 else self.less; f, g = ease(a0, a1, s), ease(g0, g0 + .8, s); x = lerp(lerp(-9, -4.0, f), .45, g); y = lerp(lerp(-2.4 + 4.6 * (1 - i), .45, f), y1, g) + 1.0 * sin(PI * g); k = lerp(lerp(1, .55, f), .82, g); a = 1 if g > 0 or f < .95 else 0
            if a: box(c, x, y, 3.3 * k, 1.5 * k, .15 * k, col, 1, "#FFF6E0", .06); [self.script(c, x - 1.3 * k, y + (.32 - .62 * j) * k, 2.6 * k, i, 1, lw=.05) for j in range(2)]
        self.src(c, "src")
    def open_(self, c, s):
        """What it says, and how it judges: two weights on one scale, and the gap grows."""
        m, t0, w = self.m, self.b, self.w; day = .75; house(m, c, s, 1.1 + .004 * (s - t0), -.3, .1, .10, day=day); ab = ease(self.ask - .2, self.ask + .3, s)
        a = swing(s, [(t0 + 1.2, tilt(-1.4))]) ; X, Y = on_bar(0, -.2, a, 3.1); X, Y, wg, l, u = fly(s, t0 + .2, t0 + 1.3, (9, 3), (X, Y + .09), .8)
        if ab < 1:
            perch(c, 0, -.2, 10.0, a, k=1.45, top=5, word=w["p3"], drop=.85); bird(c, X, Y, 1.35, "moss", s, -1, wing=wg, lift=l, turn=u, hold=lambda cc: card(cc, 0, 0, 1.3, 1.0, lambda c2: ([box(c2, q * .3, .0, .42, .5, .06, "#FFFBEE", 1, "#8A7A66", .03) for q in (-1, 1)], tick(c2, .3, .05, .32, 1))))
            for d, who in ((-3.8, "cream"),): X, Y = on_bar(0, -.2, a, d); bird(c, X, Y + .09, 1.2, who, s, 1)
        if ab > .01:
            y0 = 7.5 * (1 - ab); board(c, 0, .35 + y0, 12.9, 6.5, **GREEN); up = ease(self.pos, self.pos + .7, s); ju = ease(self.pos + .9, self.pos + 1.4, s); wi = ease(self.wide, self.wide + 1.0, s); yt, yb = lerp(-.2, 1.0, up) + .75 * wi, -.70 - .85 * wi
            line(c, [(-5.4, -2.5 + y0), (-5.4, 3.1 + y0)], .06, "#C9974E"); [line(c, [(-5.55, Y + y0), (-5.25, Y + y0)], .05, "#C9974E") for Y in np.linspace(-2.2, 2.8, 9)]
            for y, k, e, who in ((yt, "say", 1, "cream"), (yb, "jud", ju, "plum")):
                if e > .01: rect(c, -1.0, y - .02 + y0, 8.3, .16, "#FFFFFF", e); w[k].draw(c, -4.95, y + .48 + y0, 1, e, left=True); bird(c, 2.45, y + .08 + y0, .62, who, s, -1, a=e)
            e = ju; ym = (yt + yb) / 2; e > .01 and (arrow(c, (3.6, ym + y0), (3.6, yt + y0 - .05), .12, "#F0C890", e), arrow(c, (3.6, ym + y0), (3.6, yb + y0 + .05), .12, "#F0C890", e), w["gap"].draw(c, 5.05, ym + y0, 1, e, room=2.6))
            tq = ease(self.train, self.train + .4, s); w["tr"].draw(c, .3, -2.42 + y0, 1, tq); w["fav"].draw(c, -5.0, 3.05 + y0, 1, 1, left=True)
        self.src(c, "src", ab); self.tag(c)
    def towers(self, c, s):
        m, t0, w = self.m, self.c, self.w; house(m, c, s, 1.2 + .004 * (s - t0), .3, .1, .12, day=.78); r = ease(self.rest - .2, self.rest + .3, s); ch = ease(self.one - .1, self.one + .4, s); L = [(t0 + .9, tilt(-.6) - tilt(-1.4)), (t0 + 1.2, tilt(1.0) - tilt(-.6)), (self.rest, tilt(2.4) - tilt(1.0))]; a = swing(s, L, tilt(-1.4))
        if ch < 1 or r > .3:
            Y0 = .15 if r < .3 else .35; perch(c, 0, Y0, 10.0, a, k=1.45, top=5)
            for d, who, t1, k in ((-4.5, "cream", 0, 1.05), (-3.0, "plum", t0 + .1, 1.0), (-1.45, "coral", t0 + .4, .95), (3.4, "moss", 0, 1.1)):
                if s > t1: X, Y = on_bar(0, Y0, a, d); X, Y, wg, l, u = fly(s, t1, t1 + .8, (-9, 3), (X, Y + .09), .8) if t1 else (X, Y + .09, 0, 0, 0); bird(c, X, Y, k, who, s, 1 if d < 0 else -1, wing=wg, lift=l, turn=u)
            hang(c, 0, Y0, w["p3"], a, 1.35); q = self.during(s, t0 + .7, self.one, .3, .2); q > .01 and (board(c, 0, -2.35, 12.0, 1.3, q), w["ten"].draw(c, 0, -2.35, 1, q), self.src(c, "s3", q))
            if r > .3: e = ease(self.rest + .3, self.rest + .7, s); e > .01 and (board(c, 0, -2.35 - 2 * (1 - e), 6.4, 1.9, e), w["ours"].draw(c, 0, -1.85 - 2 * (1 - e), 1, e), w["held"].draw(c, 0, -2.70 - 2 * (1 - e), 1, e))
        if 0 < ch and r < 1:
            y0 = 7.5 * (1 - ch) - 8 * r; board(c, 0, .35 + y0, 12.9, 6.5, **GREEN); w["g"].draw(c, 0, 3.08 + y0); w["hb"].draw(c, 0, 2.38 + y0); u, h = 1.22, ease(self.shr, self.shr + .9, s); g = ease(self.one + .05, self.one + .8, s); line(c, [(-6, -1.45 + y0), (6, -1.45 + y0)], .05, "#C9974E")
            for i, (v, q) in enumerate(((2.03, .67), (1.19, 1.47), (.25, .29))):
                X = (-3.95, .35, 4.3)[i]; H = u * lerp(v, q, h) * g; bar(c, X, -1.45 + y0, 1.9, H); w[f"m{i}"].draw(c, X, -1.88 + y0, 1, 1); i == 0 and w["by"].draw(c, X, -2.48 + y0); e = 1 - ease(self.shr - .1, self.shr + .1, s); w[f"v{i}"].draw(c, X, -1.45 + H + .40 + y0, 1, e * clip(3 * g - 1)); w[f"r{i}"].draw(c, X, -1.45 + H + .40 + y0, 1, ease(self.shr + .5, self.shr + .9, s))
            glow(c, -4.1, -.3 + y0, 2.6, "#FFE9BE", .25 * self.during(s, self.cl, self.shr)); w["told"].draw(c, 2.3, 1.62 + y0, 1, h); self.src(c, "s2", ch * (1 - r))
        self.tag(c, a=1 - ch * (1 - r))
    def film(self, c, s): self.cuts(c, s, (0, self.bench_), (self.study, self.shelf), (self.b, self.open_), (self.c, self.towers))
