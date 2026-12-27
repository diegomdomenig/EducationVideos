"""10.11, scene 8: the sheets that stay blank. Quotation: OpenAI 2023, GPT-4 Technical Report, page 2."""
from kit import *

T = dict(a1=0.5, b1=14.7)
END = 28.9
MUSIC = [(0, .4), (5, .3), (15, .4), (25, .2)]


class Boxes(Canvas):
    """7.12's three steel boxes, all alike."""
    def draw(self, g, v, t):
        for k, x in enumerate((-4.6, 0., 4.6)):
            y0, y1 = -2.7, 2.6; d = .22; g.poly([(x - 2.05, y1), (x - 2.05 + d, y1 + d), (x + 2.05 + d, y1 + d), (x + 2.05, y1)], C["steel"] * .75); g.poly([(x + 2.05, y0), (x + 2.05 + d, y0 + d), (x + 2.05 + d, y1 + d), (x + 2.05, y1)], C["steel"] * .35); g.rect(x - 2.05, y0, x + 2.05, y1, C["steel"] * .52, 1, .05, .06, C["steel"], .05, 1); s = x - 2.4 + ((t * .8 + k * .3) % 2.2) * 2.3
            for q in range(5): X = s + q * .1; x - 2 < X < x + 1.6 and g.line([(X, y0 + .1), (min(X + .35, x + 2), y1 - .1)], C["ink"], .06, .05)
            for a in (-1, 1): [g.disc(x + a * 1.8, y, .07, C["steel"] * .9) for y in (y0 + .25, y1 - .25)]
            g.disc(x, .55, .62, C["dark"]); g.disc(x, .55, .62, C["steel"], 1, 0, .1); g.disc(x, .65, .16, np.zeros(3)); g.poly([(x - .08, .65), (x + .08, .65), (x + .14, .2), (x - .14, .2)], np.zeros(3))


class Three(Canvas):
    """Three sheets. a0 to a2: their light; scan: a light goes from one empty line to the next, sheet after sheet."""
    base = dict(scan=-1.)
    def draw(self, g, v, t):
        for x in (-4.6, 0., 4.6):
            g.rect(x - 2.15, -3.05, x + 2.15, 3.7, C["paper"], 1, .12, .05)
            for k in range(3):
                y = 1.35 - 1.75 * k; g.line([(x - 1.9, y - .95), (x + 1.9, y - .95)], C["pencil"], .012, .35)
                i = {-4.6: 0, 0.: 3, 4.6: 6}[x] + k; on = float(np.exp(-abs(v["scan"] - i - .5) ** 3 * 5)) if v["scan"] >= 0 else 0.; on > .02 and g.rect(x - 2.0, y - .9, x + 2.0, y + .48, C["gold"], .6 * on, .3 * on, .08)


class Blank(S):
    sid, T = "s08", T
    def construct(self):
        b = Boxes(); xs = (-4.6, 0., 4.6); N = ("Google", "OpenAI", "Anthropic"); ns = [label(s, x, -1.75, 50, INK) for s, x in zip(N, xs)]; self.play(b.come(.18), *[FadeIn(q) for q in ns], run_time=.2); an = label("This video was made with the help of an Anthropic model.", 0, -3.5, 34, INK); self.show(an, t=.3)
        self.on("a1", "most", d=-.35); s = Sheet(rows=7.); tx = printed([(a, None) for a, _ in ROWS]); self.swap(s, tx, t=.4); s.set(sweep=0.); self.play(s.to("sweep", 6), run_time=1.0, rate_func=linear); s.set(sweep=-1.)
        self.on("a1", "when", d=-.2); p = Sheet(rows=0.); h = VGroup(label("GPT-4 Technical Report", 0, .35, 76, PENCIL), label("OpenAI, 2023", 0, -1.2, 60, "#6B6656")); so = src("OpenAI 2023, GPT-4 Technical Report, page 2"); self.swap(p, h, so, t=.4); self.on("a1", "report", d=-.1); self.play(h[0].animate.scale(.70).move_to([0, 2.95, 0]), FadeOut(h[1]), run_time=.45); L = typed(["“… contains no further", "details about the architecture", "(including model size) …”"], -5.9, 1.0, 58, 1.45, PENCIL);
        for w, q in zip(("contains", "details", "including"), L): self.on("a1", w, d=-.2); self.play(FadeIn(q, shift=RIGHT * .2), run_time=.35)
        # ---- three sheets
        self.until(T["b1"] - .3); c = Three(); hs = [label(s, x, 2.75, 46, PENCIL) for s, x in zip(N, xs)]; rs = VGroup(*[label(r, x, 1.35 - 1.75 * k, 34, "#6B6656") for x in xs for k, r in enumerate(("floors", "weights", "experts"))]); self.swap(c, *hs, rs, t=.45); an = label("This video was made with the help of an Anthropic model.", 0, -3.68, 34, INK); self.show(an, t=.2); c.set(scan=0.); self.play(c.to("scan", 2.5), run_time=1.05, rate_func=linear)
        val = lambda s, x, k, z=42, col=PENCIL: label(s, x, 1.35 - 1.75 * k - .74, z, col); self.on("b1", "mixture", d=-.2); m = val("“mixture-of-experts”", xs[0], 2, 27); m.may_overlap = True; self.show(m); self.on("b1", "how", d=-.1); q1 = val("?", xs[0], 1, 56, "#C8283C"); self.show(q1); self.on("b1", "in", d=-.1); self.play(c.to("scan", 9.6), run_time=self.left("b1", "neither", d=0.), rate_func=linear); c.set(scan=-1.); self.on("b1", "neither", d=.1); qs = [val("?", x, k, 56, "#C8283C") for x in xs[1:] for k in (0, 1)] + [val("?", xs[0], 0, 56, "#C8283C")]; self.play(LaggedStart(*[FadeIn(q) for q in qs], lag_ratio=.2), run_time=1.2); self.on("b1", "exact", d=-.3); w = plate("“It has exactly … trillion weights.”", 0, .1, 58, INK, INK); self.show(w); self.on("b1", "cant", d=-.2); ln = Line([-6.1, .1, 0], [6.1, .1, 0], color=RED, stroke_width=12).set_z_index(8); self.play(Create(ln), run_time=.4); self.close(END, .35)
