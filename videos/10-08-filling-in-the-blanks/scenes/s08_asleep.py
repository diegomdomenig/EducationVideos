"""10.8, scene 8: nobody says so. And most of the weights are asleep. DiffusionGemma, like the model it was copied from, has 25.2 billion weights, of which one word uses 3.85 billion."""
from kit import *

T = dict(a1=0.4, b1=20.3)
END = 40.8
MUSIC = [(0, .5), (10, .5), (20, .4), (30, .3), (38, .7)]


class Tied(Wide):
    """A wide page whose words hang together. arcs: the threads between them. pair: two words that come in the same moment, in red."""
    base = Wide.base | dict(arcs=0., pair=0.); E_ = [(8, 45), (30, 72), (60, 110), (85, 97), (104, 150), (128, 141), (140, 190), (165, 220), (181, 240), (12, 58), (200, 214), (36, 119)]; Q = (101, 153)
    def mid(self, k): return FULL["x"][k] + FULL["w"][k] / 2, FULL["y"][k]
    def draw(self, g, v, t):
        super().draw(g, v, t); s = np.linspace(0, 1, 30)
        for j, (a, b) in enumerate(self.E_):
            f = float(np.clip(v["arcs"] * (len(self.E_) + 3) - j, 0, 3)) / 3
            if f < .02: continue
            (x0, y0), (x1, y1) = self.mid(a), self.mid(b); xs, ys = x0 + (x1 - x0) * s + .5 * np.sin(np.pi * s), y0 + (y1 - y0) * s + .35 * np.sin(np.pi * s); m = max(2, int(30 * f)); al = 1 - .75 * v["pair"]; g.line(list(zip(xs[:m], ys[:m])), C["gold"], .06, .9 * al, .8 * al); g.disc(x0, y0, .09, C["gold"], al, .8); q = int((t * .5 + j * .3) % 1 * 29); g.disc(xs[min(q, m - 1)], ys[min(q, m - 1)], .06, C["ink"], al, 1.)
        if v["pair"] > .01:
            for k in self.Q: x, y, w = FULL["x"][k], FULL["y"][k], FULL["w"][k]; h = FULL["em"] * .75; g.rect(x - .06, y - h, x + w + .06, y + h, C["red"], .25 * v["pair"], .8, .08, C["red"], .07, v["pair"])


class Plane(Canvas):
    """All the weights from above. awake: 1 everything glows, 0 only one word's share. who: whose share it is."""
    base = dict(awake=1., who=0.); NX, NY = 96, 54
    def setup(self):
        r = np.random.default_rng(5); self.share = []
        for w in range(4):
            b = r.random((9, 16)); cut = np.sort(b.ravel())[int(round(144 * (1 - 3.85 / 25.2)))]; self.share.append(np.kron(b >= cut, np.ones((6, 6))))
        self.tw = r.random((self.NY, self.NX))
    def draw(self, g, v, t):
        w = v["who"]; i = int(w) % 4; j = (i + 1) % 4; f = ease(.7, 1, w % 1); on = self.share[i] * (1 - f) + self.share[j] * f; z = np.maximum(on, v["awake"]); s = .82 + .18 * np.sin(t * (1 + 2 * self.tw) + 40 * self.tw); slow = .11 + .03 * np.sin(t * .8 + 6 * self.tw); col = (C["weight"] * (1 - on[..., None]) + C["warm"] * on[..., None]) * (z * s * .9)[..., None] + C["blue"] * .55 * ((1 - z) * slow)[..., None] + C["weight"] * ((1 - z) * slow)[..., None]
        box = (-7.0, -3.9375, 7.0, 3.9375); g.tiles(col, box, .2); g.lampgrid(z * s * (.25 + .75 * on), box, C["warm"], .38)


class Shared(Canvas):
    """Twelve words on one trip."""
    def draw(self, g, v, t): u = (t * .34) % 1.2; h = float(climb(min(u, 1), 6)); at = min(u, 1) * 6; tower(g, (-6.7, -2.75, 6.7, 3.0), t, 6, 1., np.linspace(-6.0, 6.0, 12), h, 0., 0, .4, np.clip(np.exp(-((at - np.arange(6) - .55) / .28) ** 2) * (u < 1.05), 0, 1), .22)


class AsleepScene(Sc):
    sid, T = "s08", T
    def construct(self):
        m = Tied(dark=1.); i1 = tag(); self.play(m.come(.25), FadeIn(i1), run_time=.3); self.play(m.to("r", 12.5, rate_func=linear), run_time=self.left("a1", "words", 0, d=-.2)); self.play(m.to("arcs", 1, rate_func=linear), run_time=1.5); self.on("a1", "same", d=-.4); self.play(m.to("pair", 1), run_time=.4)
        self.on("a1", "typewriter", d=-.35); d = Duo(n=14., r=0., blank=1., near=1., own=1.); self.swap(d, keep=(i1,), t=.45); self.play(d.to("right", .22), run_time=.3); a = plate("pays with time", -3.6, .4, 54, INK, EDGE); L = self.t("a1", "crossword", d=-.2); self.play(d.to("n", 24, rate_func=linear), run_time=self.t("a1", "pays", 0, -.1) - self.renderer.time); self.play(FadeIn(a), run_time=.3); self.until(L); self.play(d.to("right", 1), d.to("left", .3), run_time=.35); self.play(d.to("r", 7, rate_func=linear), run_time=self.left("a1", "pays", 1, -.2)); b = plate("pays with clashes", 3.6, .4, 54, INK, WRONG); self.play(FadeIn(b), run_time=.3); self.on("a1", "stops", d=-.3); self.play(d.to("r", 12.5, rate_func=linear), run_time=1.3)
        # ---- the same trip
        self.until(T["b1"] - .3); e = Shared(); h = plate("one trip for all of them", 0, 3.52, 42, INK); self.swap(e, t=.45); self.on("b1", "share", d=-.2); self.play(FadeIn(h), run_time=.3); self.on("b1", "but", d=-.1); p = Plane(); s = src("DiffusionGemma, 2026 · 25.2 and 3.85 billion · which ones: illustration"); s = VGroup(RoundedRectangle(width=s.width + .3, height=.36, corner_radius=.06, stroke_width=0, fill_color="#0E1017", fill_opacity=.9).move_to(s), s).set_z_index(6); self.swap(p, s, t=.5); self.on("b1", "small", d=-.4); self.play(p.to("awake", 0), run_time=.9); self.play(p.to("who", 3, rate_func=linear), run_time=self.left("b1", "25", d=-.6)); self.play(p.to("awake", .8), run_time=.4)
        a = plate("25 billion weights", 0, 1.9, 74, INK, EDGE); self.play(FadeIn(a), run_time=.3); self.on("b1", "fewer", d=-.4); self.play(p.to("awake", 0), run_time=.7); b = plate("one word: under 4 billion", 0, .1, 74, GOLD, GOLD); self.play(FadeIn(b), run_time=.3); self.on("b1", "rest", d=-.2); c = plate("other models: 4%", 0, -1.7, 60, SOFT, EDGE); self.play(FadeIn(c), run_time=.35); self.until(T["b1"] + 16.6); bye(self, .4); endcard(self, "Using 4% of the Model", END - .1); self.until(END)
