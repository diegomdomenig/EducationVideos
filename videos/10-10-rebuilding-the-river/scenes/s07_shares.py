"""10.10, scene 7: the measured shares of a model that looks back, and how hard its floors pour. Read off Figs. 8 and 5 of the Attention Residuals report (experiments/read_figures.py)."""
from kit import *

T = dict(a1=0.5, b1=12.4, b2=19.9, c1=28.1)
END = 39.7
MUSIC = [(0, .45), (18, .65), (28, .45), (37, .6), (39, .3)]
SH = np.array([[np.nan if q is None else q for q in r] for r in BACK["attention"]], float)


class Shares(Canvas):
    """16 floors, floor 1 at the bottom, by 32 streams. top: only the top row stays bright. a, b: rings round its two largest shares. z, cx, cy: the camera."""
    base = dict(up=0., edge=0., top=0., a=0., b=0., z=1., cx=0., cy=0.); x0, y0, cw, ch = -5.72, -3.5, .392, .45
    def cell(self, floor, stream): return self.x0 + (stream + .5) * self.cw, self.y0 + (floor - .5) * self.ch
    def draw(self, g, v, t):
        Z = v["z"]; X, Y = lambda x: (x - v["cx"]) * Z, lambda y: (y - v["cy"]) * Z; n, m = SH.shape; z = SH[::-1]; see = ~np.isnan(z); q = np.clip(np.nan_to_num(z) / .5, 0, 1); rows = np.arange(n)[::-1, None]; on = np.clip(v["up"] * 18 - rows, 0, 1) * see; dim = 1 - .62 * v["top"] * (rows < 15); tw = 1 + .07 * np.sin(t * 2.2 + rows * 1.3 + np.arange(m)[None] * .7)
        s = q[..., None] ** .6; col = rgb("#2C3242") * (1 - s) + C["gold"] * s; col = col * (dim * tw)[..., None] * on[..., None] + NIGHT * (1 - on[..., None]); box = (X(self.x0), Y(self.y0), X(self.x0 + m * self.cw), Y(self.y0 + n * self.ch)); g.tiles(col, box, .10); g.lampgrid(q * dim * on, box, C["gold"], 1.2)
        if v["edge"] > .01:
            pts = [self.cell(f, 2 * f - 1.) for f in np.linspace(1, 8, 30)]; pts = [(X(x + .62), Y(y - .15)) for x, y in pts]; k = max(2, int(30 * min(1, v["edge"]))); g.line(pts[:k], C["ink"], .09, 1, .5)
        for k, st in (("a", 27), ("b", 1)):
            if v[k] > .01: x, y = self.cell(16, st); r = .25 + .5 * (1 - v[k]); g.rect(X(x - r), Y(y - r), X(x + r), Y(y + r), C["ink"], 0, 0, .06 * Z, C["ink"], .06 * Z ** .5, v[k])


class Quiet(Canvas):
    """The strengths of the ordinary model as empty glasses, and those of the one that looks back as water."""
    base = dict(old=0., new=0., two=0.); x = staticmethod(lambda i: -6.0 + i * .475); y0, k = -2.75, 5.4 / 12.15
    def draw(self, g, v, t):
        g.line([(-6.4, self.y0), (6.75, self.y0)], C["pale"], .04)
        for i, (a, b) in enumerate(zip(BACK["strength"]["ordinary"], BACK["strength"]["looking back"])):
            u = ease(i * .03, i * .03 + .25, v["old"]); w = ease(i * .03, i * .03 + .25, v["new"]); x = self.x(i); g.rect(x - .19, self.y0, x + .19, self.y0 + a * self.k * u, C["slate"], .55, 0, .03, C["pale"], .025, .8 * u)
            if w > 0: h = b * self.k * w; g.rect(x - .19, self.y0 + .02, x + .19, self.y0 + h, C["blue"], 1, .7, .03, C["foam"], .035, 1)
        if v["two"] > .01: y = self.y0 + 2 * self.k; g.line([(-6.5, y), (-6.5 + 13.1 * v["two"], y)], C["gold"], .05, 1, .6, False, (.2, .14))


class SharesScene(S):
    sid, T = "s07", T
    def construct(self):
        c = Shares(); y = lambda f: c.y0 + (f - .5) * c.ch - .13; far = VGroup(*[says(f"{f}", c.x0 - .15, y(f), 36, PALE, right=True) for f in (1, 4, 8, 12, 16)]); self.play(c.come(), FadeIn(far), run_time=.2); self.play(c.to("up", 1, rate_func=linear), run_time=2.4); s = src("Kimi Team 2026, Attention Residuals, Fig. 8; average over many words"); self.show(s, t=.25)
        self.on("a1", "row", d=-.1); fl = says("← each row: one floor", -.3, -1.9, 48); self.show(fl, t=.25); self.on("a1", "streams", d=-.1); xl = says("streams, first to last →", -.3, -2.75, 48); self.show(xl, t=.25); self.on("a1", "brighter", d=-.1); self.play(FadeOut(fl), FadeOut(xl), run_time=.12); self.remove(fl, xl); br = says("brighter = larger share", -.7, -2.2, 50, GOLD); self.show(br, t=.2)
        self.on("b1", "lower", d=-.2); self.play(FadeOut(br), FadeOut(far), run_time=.12); self.remove(br, far); self.play(c.to("z", 1.9), c.to("cx", -2.35), c.to("cy", -1.75), run_time=.9); self.on("b1", "edge", d=-.75); self.play(c.to("edge", 1, rate_func=linear), run_time=1.3); self.on("b1", "just", d=-.1); j = label("just below", 3.9, -1.9, 64, INK); self.show(j, t=.25); self.on("b1", "top", d=-.75); self.off(j, t=.12); self.play(c.to("edge", 0), c.to("top", 1), c.to("z", 1.), c.to("cx", 0), c.to("cy", 0), run_time=.7); f16 = label("floor 16", 0, 1.6, 84, INK); self.show(f16, t=.25)
        self.on("b2", "sixty", d=-.55); self.off(f16, t=.12); (X1, Y1), (X2, _) = c.cell(16, 27), c.cell(16, 1); Z = 2.3; self.play(c.to("z", Z), c.to("cx", X1 - 1.2 / Z), c.to("cy", Y1 - 2.2 / Z), c.to("a", 1), run_time=.6); p = plate("60%", 1.2, -.15, 150, GOLD); self.show(p, t=.2); self.on("b2", "floor", d=-.1); f = plate("from floor 14", 1.2, -2.15, 72); self.show(f, t=.2)
        self.on("b2", "fifteen", d=-.65); self.off(p, f, t=.12); self.play(c.to("cx", X2 + 2.6 / Z), c.to("b", 1), run_time=.6); p2 = plate("15%", -2.6, -.15, 150, GOLD); self.show(p2, t=.2); self.on("b2", "first", d=-.3); f2 = plate("from the first step", -2.6, -2.15, 72); self.show(f2, t=.2)
        self.until(T["c1"] - .4); q = Quiet(); self.swap(q); h = says("How strongly each floor pours", -6.5, 3.0, 58); xl = VGroup(*[label(f"{i + 1}", q.x(i), -3.3, 42, PALE) for i in (0, 13, 26)], says("floor", -5.5, -3.3, 42, PALE)); self.show(h, xl, src("Kimi Team 2026, Attention Residuals, Fig. 5"), t=.2); self.play(q.to("old", 1.1, rate_func=linear), run_time=2.2); self.on("c1", "twelve", d=-.15); a = plate("12", 4.6, 1.8, 100); self.show(a, t=.2); self.on("c1", "looks", d=-.3); self.play(q.to("new", 1.1, rate_func=linear), run_time=1.6); lb = label("looking back", -3.7, -.3, 66, "#B9D7FF"); self.show(lb, t=.2); self.on("c1", "floor", 1, -.1); two = says("2", -6.75, q.y0 + 2 * q.k + .2, 44, GOLD); self.play(q.to("two", 1), FadeIn(two), run_time=.7); self.close(END, .35)
