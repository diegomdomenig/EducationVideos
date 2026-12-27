"""10.5, scene 3: many questions, one card. Google's scores: Ainslie et al. 2023, Table 1. The plane is invented."""
from kit import *

T = dict(a1=0.4, b1=15.6, c1=21.6, d1=33.9, e1=41.7, f1=61.1)
END = 67.4
MUSIC = [(0, .4), (15, .5), (19, .2), (22, .5), (41, .5), (62, .7), (70, .4)]
WORDS = ("poured", "water", "bottle", "cup"); KEYS = np.array([[-.55, 2.55], [-2.45, 1.0], [-1.6, -2.1], [2.35, 1.25]])


class Row(Canvas):
    base = dict(m=0., g=1., n=32., out=-1., hot=0.)
    def draw(self, g, v, t): g.rect(-6.9, -2.3, 6.9, 3.35, C["floor"], 1, 0, .12, C["edge"], .03, 1); cards(g, t, int(v["n"]), int(v["g"]), v["m"], out=v["out"], hot=v["hot"], top=2.55, y=-.75, h=2.5)


class Plane_(Canvas):
    """Four keys, and thirty-two questions. px, sz: where the wheel stands and how large. fan: 0 all on top of each other, 1 each its own. a, b: light on two of them."""
    base = dict(fan=0., a=0., b=0., px=-2.9, sz=1.); CX, CY, R = -2.9, -.1, 3.15
    def q(self, k): r = np.random.default_rng(4).uniform(0, 2 * np.pi, 32); r[0], r[1] = np.arctan2(1.25, 2.35) - .16, np.arctan2(2.55, -.55) + .15; return r[k]
    def share(self, k): d = np.array([np.cos(self.q(k)), np.sin(self.q(k))]); s = np.exp(1.45 * KEYS @ d); return s / s.sum()
    def draw(self, g, v, t):
        with lens(g, self.CX, self.CY, v["sz"], v["px"], self.CY): self.wheel(g, v, t)
        for k, z, y0 in ((0, v["a"], .85), (1, v["b"], -2.85)):
            if z > .01:
                for j, q in enumerate(self.share(k)): bar(g, self.XS[j], 1.45, y0, y0 + .05 + 2.75 * q * z, z, t)
                g.line([(-1.5, y0), (6.7, y0)], C["edge"], .04, z)
    XS = (-.6, 1.55, 3.7, 5.85)
    def wheel(self, g, v, t):
        x, y, R = self.CX, self.CY, self.R; g.disc(x, y, R + .28, C["dark"], 1); g.disc(x, y, R + .28, C["edge"], 1, 0, .03); g.line([(x - R, y), (x + R, y)], C["edge"], .02, .6); g.line([(x, y - R), (x, y + R)], C["edge"], .02, .6)
        for k in range(31, 1, -1): an = mix(2.2, self.q(k), v["fan"]) + .03 * np.sin(t * 1.3 + k); ask(g, (x, y), (x + 2.45 * np.cos(an), y + 2.45 * np.sin(an)), .045, .55 * (1 - .75 * max(v["a"], v["b"])), .15)
        for kx, ky in KEYS:
            d = np.array([kx, ky]) / np.hypot(kx, ky); n = np.array([-d[1], d[0]]); tip = np.array([x + kx, y + ky]); g.line([(x, y), tip - d * .3], C["teal"], .10, 1, .4); g.poly([tip, tip - d * .42 + n * .2, tip - d * .42 - n * .2], C["tealhi"], 1, .5)
        for k, z in ((0, v["a"]), (1, v["b"])):
            an = mix(2.2, self.q(k), v["fan"]); ask(g, (x, y), (x + 2.75 * np.cos(an), y + 2.75 * np.sin(an)), mix(.05, .12, z), mix(.6, 1, z), .3 + .8 * z)


class Crowded(Canvas):
    base = dict(n=0.); SPOTS = ((-4.7, 2.75), (4.6, 2.75), (-4.9, -2.7), (4.7, -2.7), (0, 3.1), (0, -3.1))
    def draw(self, g, v, t):
        k = v["n"]; sh = .10 * k / 6; r = np.random.default_rng(int(t * 12)); col = np.where((np.arange(32) < 16)[None, :, None], C["teal"], C["violet"]) * (.72 + .25 * np.random.default_rng(2).random((8, 32)) + sh * 2.4 * (r.random((8, 32)) - .5))[..., None]; g.tiles(col, (-4.2, -1.45, 4.2, 1.45), .14); g.lampgrid(np.ones((2, 2)), (-4.2, -1.45, 4.2, 1.45), (C["teal"] + C["violet"]) / 2, .3); g.rect(-4.3, -1.55, 4.3, 1.55, C["ink"], 0, 0, .1, C["ink"], .05, .9)
        for j, (x, y) in enumerate(self.SPOTS):
            f = clip(k - j)
            if f > 0: ex, ey = x * .72, np.sign(y) * 1.6; g.line([(x * .95, y - np.sign(y) * .35), (ex, ey)], C["orange"], .06, f, .5); u = (t * .9 + j * .2) % 1; g.dots([mix(x * .95, ex, u)], [mix(y - np.sign(y) * .35, ey, u)], C["orangehi"], f, 6, 1.)


class Scores(Canvas):
    base = dict(a=0., b=0., c=0.); Y, K = -2.35, 4.8 / 50
    def draw(self, g, v, t):
        g.line([(-6.4, self.Y), (6.4, self.Y)], C["edge"], .04, 1)
        for x, k, s in ((-4.2, "a", 47.2), (0, "b", 47.1), (4.2, "c", 46.6)): bar(g, x, 2.5, self.Y, self.Y + s * self.K * v[k], 1, t)


class ShareScene(Sc):
    sid, T = "s03", T
    def construct(self):
        r = Row(); self.play(r.come(.3), run_time=.3); l = label("a card for every head", 0, -3.15, 40, INK); self.play(FadeIn(l), run_time=.3); self.on("a1", "miss", d=-.2); r.set(out=2.); self.play(r.to("out", 29), run_time=self.left("a1", "own", d=.2), rate_func=linear); r.set(out=-1.); self.on("a1", "2019", d=0); s = src("Shazeer 2019, Google"); self.play(FadeIn(s), run_time=.3); self.on("a1", "share", d=-.2); self.play(r.to("m", 1), FadeOut(l), run_time=1.5); l = label("one card for all of them: 32 times smaller", 0, -3.15, 40, GOLD); self.on("a1", "32", d=-.3); self.play(FadeIn(l), run_time=.35)
        # ---- the same word?
        self.until(T["b1"] - .3); bye(self); p = Plane_(); D = [np.array([dx, dy, 0]) for dx, dy in ((-.62, 3.05), (-2.75, 1.48), (-1.75, -2.62), (2.72, 1.75))]; ks = VGroup(*[plate(w, p.CX + d[0], p.CY + d[1], 34, TEALTEXT) for w, d in zip(WORDS, D)]); place = lambda x, s, x0, s0: [p.to("px", x), p.to("sz", s)] + [m.animate.shift(RIGHT * (x - x0) + d * (s - s0)) for m, d in zip(ks, D)]; self.play(p.come(.3), FadeIn(ks), run_time=.35); self.on("b1", "same", 1, -.2); q = label("the same word?", 4.35, .1, 46, GOLD); self.play(FadeIn(q), run_time=.3)
        self.on("c1", "dont", d=-.1); self.play(FadeOut(q), run_time=.2); self.play(p.to("fan", 1), *place(0., 1., p.CX, 1.), run_time=1.3); g_ = tag(); self.play(FadeIn(g_), run_time=.3); xs = p.XS; self.on("c1", "with", d=0); self.play(*place(-4.1, .72, 0., 1.), run_time=.9); self.on("c1", "one", d=-.1); h1 = label("one head", 1.5, 2.75, 46, ORANGE); w1 = VGroup(*[label(w, x, .25, 38, INK) for w, x in zip(WORDS, xs)]); self.play(p.to("a", 1), FadeIn(h1), FadeIn(w1), run_time=.6); self.on("c1", "another", d=-.1); h2 = label("another", 3.7, -.95, 46, ORANGE); w2 = VGroup(*[label(w, x, -3.45, 38, INK) for w, x in zip(WORDS, xs)]); self.play(p.to("a", .45), p.to("b", 1), FadeIn(h2), FadeIn(w2), run_time=.6)
        # ---- crowded
        self.until(T["d1"] - .3); bye(self); c = Crowded(); self.play(c.come(.3), run_time=.3); qs = [plate(w, x, y, 34, ORANGE) for w, (x, y) in zip(("a noun?", "in quotes?", "said before?", "a name?", "who did it?", "how far back?"), c.SPOTS)]; self.on("d1", "whatever", d=0)
        for k, m in enumerate(qs): self.play(FadeIn(m), c.to("n", k + 1), run_time=.38)
        self.on("d1", "128", d=-.2); u = plate("256 numbers for all of it", 0, 0, 42, INK); self.play(FadeIn(u), run_time=.3)
        # ---- groups
        self.until(T["e1"] - .3); bye(self); r = Row(n=64., g=8.); s = src("Ainslie et al. 2023, Google, Table 1"); self.play(r.come(.3), FadeIn(s), run_time=.35); self.on("e1", "middle", d=-.2); self.play(r.to("m", 1), run_time=1.6); self.on("e1", "8", d=-.6); l = label("64 heads, 8 cards", 0, -3.15, 42, INK); self.play(FadeIn(l), run_time=.3)
        self.on("e1", "average", d=-.25); h0 = label("average over seven tests, mostly condensing articles", 0, -3.15, 34, SOFT); self.play(FadeOut(l), run_time=.2); self.play(FadeIn(h0), run_time=.3); self.on("e1", "went", d=-.1); self.play(FadeOut(h0), r.gone(.2), run_time=.2); self.remove(r); b = Scores(); n = VGroup(*[label(w, x, -3.0, 34, INK) for w, x in (("64 cards", -4.2), ("8 cards", 0), ("1 card", 4.2))]); h = label("average over seven tests, mostly condensing articles", 0, 3.25, 34, SOFT); self.play(b.come(.3), FadeIn(n), FadeIn(h), run_time=.3)
        for k, word, i, x, v in (("a", "47", 0, -4.2, "47.2"), ("b", "47", 1, 0, "47.1"), ("c", "46", 0, 4.2, "46.6")): self.on("e1", word, i, -.8 if k == "a" else -.3); z = label(v, x, 2.35, 48, INK); self.play(b.to(k, 1), run_time=.5); self.play(FadeIn(z), run_time=.2)
        # ---- four readers
        self.until(T["f1"] - .3); bye(self); s = Shelf(); m = SHELF_L(); n = count(lambda: s["gb"], 1.4, -2.98, 40, TEALTEXT, "one book: {:.0f} GB"); self.play(s.come(.3), FadeIn(m), run_time=.35); self.add(n); self.on("f1", "eight", d=-.2); h = label("grouped-query attention, GQA", 0, 3.05, 40, INK); self.play(s.to("gb", GB["eight"]), FadeIn(h), run_time=1.3); self.on("f1", "four", d=-.6); self.play(s.to("n", 4), run_time=.9); f = plate("4 readers", 1.32, .05, 62, GOLD); self.play(FadeIn(f), run_time=.3); n.clear_updaters(); self.close(END, .3)
