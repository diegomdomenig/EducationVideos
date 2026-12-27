"""10.1, scene 6: everybody brings their own notes. Counts: experiments/door.py. The measured pair: Pope et al. 2022, Table 2."""
from kit import *

T = dict(a1=0.4, a2=9.4, b1=21.7, b2=34.9, c1=42.4, d1=53.6, e1=64.7)
END = 81.2
MUSIC = [(0, .4), (9, .4), (22, .5), (30, .7), (35, .8), (42, .5), (54, .5), (65, .4), (76, .7), (81, .4)]


class Own(Canvas):
    """Three people's words climb side by side, and each looks back at its own notes only."""
    def draw(self, g, v, t):
        n = 4; y0, y1 = -2.7, 3.7; s = (y1 - y0) / n; ph = (t * .5) % 1
        for j in range(n): lo = y0 + j * s; g.rect(-6.9, lo + .05, 6.9, lo + s - .07, C["floor"], 1, 0, .09, C["edge"], .02, .8)
        for p in range(3):
            xa = -6.7 + p * 4.55; xr = xa + 3.95
            for j in range(n):
                y = y0 + (j + .5) * s; q = (ph * 1.5 + .13 * j + .2 * p) % 1.5
                for k in range(5): x = xa + .35 + k * .66; f = float(np.exp(-((q * 5.2 - (4 - k) - .5) / .6) ** 2)) if q < 1.1 else 0.; notes(g, x, y, s * .56, .46, 1., f, t, k + p + j)
                if q < 1: xe = xr - q * 3.5; g.line([(xr, y - s * .30), (xe, y - s * .02)], rgb("#FF9F43"), .035, .9 * (1 - q ** 4), .3)
                if .25 < q < 1.4: z = np.clip((q - .3 - .06 * np.arange(6)) / .75, 0, 1); g.dots(xa + .5 + np.arange(6) * .5 + (xr - xa - .5 - np.arange(6) * .5) * z, y + .16 * np.sin(np.pi * z) * 1.5, C["violet"], .95 * (z > 0) * (z < 1), 4.5, .8)
            river(g, xr, -3.05, 4.1, .26, t, 1., p)


class Ways(Canvas):
    """Left: a page's words and one set of notes for all. Right: five words from five people, each with a set of their own."""
    base = dict(l=0., r=0., side=0.)
    def draw(self, g, v, t):
        a = v["l"]; o = 3.8 * (1 - v["side"]); q = (t * .5) % 1
        if a > .01:
            b = (-6.6 + o, -2.6, -1.0 + o, -.1); m = 90; br = .5 + .5 * (.5 + .5 * np.sin(np.arange(m) * 1.9 + t * 3)) * (.5 + .5 * rnd(5, m)); g.tiles((C["blue"] * br[:, None])[None], b, .15, a); g.lampgrid(np.ones((2, 6)), b, C["blue"], .4 * a); basket(g, -6.6 + o, 1.0, 5.6, 1.9, a, t, 5, 14)
            for k in range(13): x = -6.35 + o + k * .425; g.line([(x, -.1), (x, 1.0)], rgb("#FF9F43"), .03, .75 * a, .2); g.dots([x], [1.0 - 1.1 * ((q + k * .13) % 1)], C["violet"], a, 4.5, .8)
        for k in range(5):
            f = float(np.clip(v["r"] - k, 0, 1))
            if f <= 0: continue
            x = 1.35 + k * 1.22; river(g, x, -2.6, -.1, .2, t, f, k); basket(g, x - .5, 1.0, 1.0, 1.9, f, t + k, 5, 2); g.line([(x, -.1), (x, 1.0)], rgb("#FF9F43"), .04, .9 * f, .3); g.dots([x, x], [1.0 - 1.1 * ((q + k * .2) % 1), 1.0 - 1.1 * ((q + .5 + k * .2) % 1)], C["violet"], f, 4.5, .8)


class Weigh(Canvas):
    """The weights and n sets of notes side by side, on one scale: gb units of height for a gigabyte. near 1: the camera is close to where the two meet, so that a single page's notes can be seen."""
    base = dict(n=0., gb=.35, near=0.)
    def draw(self, g, v, t):
        z = 20. ** v["near"]; X = lambda x: (x - .15 * v["near"]) * z; y = -2.5 + .3 * v["near"]; H = 16 * v["gb"] * z; h = v["n"] * NUM["note_bytes"] * 1000 / 1e9 * v["gb"] * z; g.line([(-7.2, y - .05), (7.2, y - .05)], C["edge"], .04, 1); blocks(g, max(X(-6.5), -30), y, X(-.06) - max(X(-6.5), -30), H, 16, 1., t, cols=2)
        if v["n"] > .5:
            one = v["n"] < 1.5; basket(g, X(.06), y, X(6.5) - X(.06), max(h, .03), 1., t, 4 if one else int(max(1, h / .13)), 60 if one else 24, .25); g.line([(X(.06), y + h), (min(X(6.5), 7.2), y + h)], C["ink"], .04, .9, .8)


class Google(Canvas):
    """64 chips that talk to each other, and the share of their arithmetic that was used."""
    base = dict(talk=0., a=0., b=0.)
    def draw(self, g, v, t):
        X = lambda j: -6.35 + j * .80; Y = lambda i: 3.0 - i * .80; r = np.random.default_rng(int(t * 1.3)); 
        for i in range(8):
            for j in range(8): g.rect(X(j) - .27, Y(i) - .27, X(j) + .27, Y(i) + .27, C["idle"] * 1.3, 1, 0, .05, C["edge"], .02, 1); field(g, (X(j) - .2, Y(i) - .2, X(j) + .2, Y(i) + .2), 3, 3, .4, t + i * 3 + j, 1., None, .15)
        if v["talk"] > 0:
            f = (t * 1.3) % 1
            for _ in range(22):
                i, j = r.integers(0, 8, 2); row = r.random() < .5; k = int(r.integers(0, 8)); p, q = ((X(j), Y(i)), (X(k), Y(i))) if row else ((X(j), Y(i)), (X(j), Y(k))); g.line([p, q], C["teal"], .035, v["talk"] * np.sin(np.pi * f) * .8, .3); g.dots([p[0] + (q[0] - p[0]) * f], [p[1] + (q[1] - p[1]) * f], C["ink"], v["talk"] * np.sin(np.pi * f), 4, .8)
        for x, h, k in ((2.5, .43, "a"), (5.2, .14, "b")): g.rect(x - .75, -2.6, x + .75, 2.4, C["dark"], 1, 0, .06, C["edge"], .02, 1); g.rect(x - .75, -2.6, x + .75, -2.6 + 5 * h * v[k], C["ink"], 1, .4, .04)


class Scale(Canvas):
    """From one to three hundred, on a log axis. The coin is the price: five."""
    base = dict(at=5., hi=0., lo=0.)
    x = staticmethod(lambda q: -6.0 + 12.0 * np.log(q) / np.log(300))
    def draw(self, g, v, t):
        x = self.x; y = -.6; g.shade([(x(3), y), (x(8), y), (x(8), y + 2.6), (x(3), y + 2.6)], 0, y, 0, y + 2.6, C["gold"], .34, .02); g.line([(-6.3, y), (6.3, y)], C["pale"], .05, 1, .2)
        for q in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 30, 50, 100, 200, 300): b = q in (1, 10, 100, 300); g.line([(x(q), y - (.22 if b else .1)), (x(q), y + (.22 if b else .1))], C["pale"], .04 if b else .02, 1)
        for q, k in ((300, v["hi"]), (1, v["lo"])): g.disc(x(q), y, .26 + .1 * np.sin(t * 5), C["red"], k, .8, .05)
        q = v["at"] * (1 + .03 * np.sin(t * 2)); g.line([(x(q), y), (x(q), y + 1.0)], C["gold"], .05, 1, .6); coins(g, x(q), y + 1.15, 1, 1.0, .4)


def people(e, a, b): return UpdateFromAlphaFunc(e.v["people"], lambda q, z: q.set_value(a * (b / a) ** z))


class ShareScene(Sc):
    sid, T = "s06", T
    def construct(self):
        o = Own(); self.play(o.come(.2), run_time=.3); L = VGroup(*[label(s, -6.7 + p * 4.55 + 1.9, -3.55, 36, c) for p, (s, c) in enumerate((("your notes", GOLD), ("somebody else's", INK), ("somebody else's", INK)))]); self.on("a1", "notes", d=-.2); self.play(FadeIn(L), run_time=.35)
        self.until(T["a2"] - .3); bye(self); w = Ways(); self.play(w.come(.2), w.to("l", 1), run_time=.5); a = label("a page being read", 0, -3.4, 46, INK); self.on("a2", "page", d=-.2); self.play(FadeIn(a), run_time=.3); self.on("a2", "one", d=-.2); b = label("one set of notes for all", 0, 3.25, 40, TEALTEXT); self.play(FadeIn(b), run_time=.3); self.on("a2", "word", d=-.75); self.play(w.to("side", 1), a.animate.shift(LEFT * 3.8), b.animate.shift(LEFT * 3.8), run_time=.6); c = label("words being written", 3.8, -3.4, 44, INK); self.play(w.to("r", 5), FadeIn(c), run_time=1.0); self.on("a2", "whole", d=-.2); d = label("a whole set each", 3.8, 3.25, 44, GOLD); self.play(FadeIn(d), run_time=.3)
        # ---- on the scales
        self.until(T["b1"] - .3); bye(self); s = Weigh(); l1 = label("the weights: 16 GB", -3.3, -3.3, 46, INK); self.play(s.come(.2), FadeIn(l1), run_time=.3); self.on("b1", "notes", d=-.3); self.play(s.to("n", 1), run_time=.25); self.play(s.to("near", 1), FadeOut(l1), run_time=1.0, rate_func=smooth); l2 = label("the notes on a page: 0.13 GB", 1.0, -3.3, 50, TEALTEXT); self.play(FadeIn(l2), run_time=.25); self.on("b1", "nothing", d=-.3); self.play(FadeOut(l2), run_time=.2); self.play(s.to("near", 0), run_time=.8, rate_func=smooth); self.play(FadeIn(l1), run_time=.2); self.on("b1", "295", d=-.2); n = count(lambda: s["n"], 3.3, -3.3, 46, TEALTEXT, "{:,.0f} sets of notes"); s.set(n=2.); self.add(n); self.play(s.to("n", 295), s.to("gb", .148), run_time=self.left("b1", "notes", 1, .3), rate_func=smooth); n.clear_updaters(); self.on("b1", "more", d=-.1); g = label("39 GB", 3.3, 3.4, 48, GOLD); self.play(FadeIn(g), run_time=.3)
        # ---- the columns again
        self.until(T["b2"] - .25); self.swap(t=.25); e = Engine(people=295., stay=1., own=1.); N = ends(e); pp = count(lambda: e["people"], 0, -3.45, 48, INK, "{:,.0f} people on one trip"); ms = count(lambda: trip(e["people"], e["notes"])["ms"], 0, 3.3, 50, GOLD, "one trip: {:.1f} ms"); self.play(e.come(.2), FadeIn(N), run_time=.3); self.add(pp, ms); self.on("b2", "trip", d=-.05); self.play(e.to("notes", 1), run_time=2.0, rate_func=smooth); self.on("b2", "waiting", d=-.1); wt = plate("70 % waiting", 4.95, 1.6, 38, WRONG); self.play(FadeIn(wt), run_time=.3); nl = plate("notes", -e.X, 1.6, 40, INK); wl = plate("weights", -e.X, -2.0, 40, INK); self.play(FadeIn(nl), FadeIn(wl), run_time=.3)
        self.on("c1", "more", d=-.2); tg = tag("if they all fitted in"); self.play(FadeIn(tg), FadeOut(wt), run_time=.25); self.play(people(e, 295, 1000), FadeOut(wl), run_time=self.left("c1", "along", d=.2), rate_func=smooth); ms.clear_updaters(); self.play(FadeOut(ms), run_time=.25); cost = count(lambda: trip(e["people"], e["notes"])["times"], 0, 3.3, 46, GOLD, "a written word costs {:,.1f} × a read one"); self.play(FadeIn(cost), run_time=.3); self.on("c1", "over", d=0); self.play(Indicate(cost, 1.08, GOLD), run_time=.8)
        self.until(T["d1"] - .5); self.play(people(e, 1000, 100), FadeOut(tg), run_time=self.left("d1", "five", d=-.1), rate_func=smooth); self.play(Indicate(cost, 1.08, GOLD), run_time=.8); self.on("d1", "picked" if any(clean(q) == "picked" for q, _ in HEARD["s06"]["d1"]) else "pick", d=-.2); my = plate("a hundred people, a page each: my choice", 0, .2, 38, INK, "#59617A"); self.play(FadeIn(my), run_time=.35); self.on("d1", "longer", d=-.3); my2 = plate("a hundred people, two pages each", 0, .2, 42, GOLD, "#59617A"); self.play(FadeOut(my), run_time=.2); self.play(FadeIn(my2), e.to("notes", 2), run_time=1.0)
        # ---- what was measured
        self.until(T["e1"] - .3); [q.clear_updaters() for q in (pp, cost)]; bye(self); h = Google(); sr = src("Pope et al. 2022, Table 2: measured, other causes too"); hd = label("the chips' arithmetic in use", 3.6, 3.2, 36, INK); bl = VGroup(label("reading", 2.5, -3.2, 42, INK), label("writing", 5.2, -3.2, 42, INK)); self.play(h.come(.2), FadeIn(sr), FadeIn(hd), FadeIn(bl), run_time=.35); self.play(h.to("a", 1), h.to("b", 1), run_time=.7); pc = VGroup(label("43 %", 2.5, -.2, 50, GOLD), label("14 %", 5.2, -1.65, 50, GOLD)); self.play(FadeIn(pc), run_time=.3); self.on("e1", "64", d=-.2); self.play(h.to("talk", 1), run_time=.5)
        self.on("e1", "price", d=-.45); bye(self, .25); z = Scale(); X = Scale.x; tk = VGroup(*[label(s_, X(q), -1.55, 46, INK) for q, s_ in ((1, "1 ×"), (10, "10 ×"), (100, "100 ×"), (300, "300 ×"))]); tk[2].shift(LEFT * .3); tk[3].shift(RIGHT * .1); ax = label("what a written word costs, next to a read one", 0, -2.75, 44, SOFT); pr = label("the price", X(5), 2.45, 48, GOLD); self.play(z.come(.2), FadeIn(tk), FadeIn(ax), FadeIn(pr), run_time=.35); self.on("e1", "300", d=-.2); self.play(z.to("hi", 1), tk[3].animate.set_color(WRONG), run_time=.35); self.on("e1", "one", d=-.3); self.play(z.to("lo", 1), tk[0].animate.set_color(WRONG), run_time=.35); self.close(END, .3)
