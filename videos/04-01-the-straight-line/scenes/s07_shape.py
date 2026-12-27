"""4.1, scene 7: from above, the bottoms wander. A hundred times the budget: ten times the model, ten times the text."""
from kit import *

T = dict(a1=0.4, a2=7.8, b1=17.0, b2=25.7, c1=34.1, c2=42.8)
END = 48.6
MUSIC = [(0, .45), (12, .35), (15, .15), (18, .7), (30, .5), (42, .75)]
P0, D0 = 278.4e6, 5.99e9


def nest(m, c, v):
    g, w = v["g"], v["wide"]; kx, ky = 3.7 / BEST[7, 0], 6.35 / TOK[7]; z = v["zo"]; kx, ky = kx * z, ky * z; x0, y0 = -1.85 * (1 - v["mid"]) - (BEST[1, 0] * kx / 2) * v["mid"], 3.3 - .8 * v["mid"]
    a, b = BEST[1, 0] * kx, TOK[1] * ky; W, H = a * (BEST[7, 0] / BEST[1, 0]) ** w, b * (TOK[7] / TOK[1]) ** g; weave(c, x0, y0, W, H, min(1, m.time * .3 % 1.2), 1, m.time); ink(c, GOLD); c.set_line_width(.06); c.rectangle(x0, y0 - b, a, b); c.stroke()
    for i in (6, 5, 4, 3, 2): ink(c, GOLD, .75 * v["all"]); c.set_line_width(.035); c.rectangle(x0, y0 - TOK[i] * ky, BEST[i, 0] * kx, TOK[i] * ky); c.stroke()


def melt(m, c, v):
    U, y0 = 2.9, -2.75; q = np.linspace(-7.2, 7.2, 60); stone(c, q, -4.1, y0 + .05 * np.sin(2 * q))
    for k, x in enumerate((-4.3, 0., 4.3)):
        a = v["on"]; u = v["u"]; n, d = P0 * 100 ** (u * (.0, 1., .5)[k]), D0 * 100 ** (u * (1., 0., .5)[k]); s, l = small_(n) * U * 1.0, little_(d) * U * 1.0; layer(c, [x - .75, x + .75], y0, y0 + s, 0, a); layer(c, [x - .75, x + .75], y0 + s, y0 + s + l, 1, a); z = .28; w, h = z * 10 ** (u * (.0, 1., .5)[k] * .55), z * 1.25 * 10 ** (u * (1., 0., .5)[k] * .55); weave(c, x + 1.0, y0 + .3 + h, w, h, 1, a, m.time)


def twenty(m, c, v):
    s = .3; n = v["n"]; x0 = -4.6
    for j in range(20):
        a = np.clip(n - j, 0, 1); y = 3.05 - .305 * j
        if a > .01: rect(c, x0, y - .26, .9, .26, "#F1ECDD", a * (.65 + .3 * np.sin(2.4 * m.time - .5 * j)))
    gem_ = 1; ink(c, INK); c.set_line_width(.05); c.rectangle(x0 - .04, 3.05 - .305 * 20 + .0, .98, .305 * 20 + .04); c.stroke(); k = v["big"]; weave(c, -1.9, 3.05, .3 + 2.7 * k, .6 + 5.45 * k, m.time * .4 % 1.2, min(1, 3 * k), m.time)


class Shape(VoiceScene):
    T, sid = T, "s07_shape"
    def construct(self):
        R = Row(n=9., yaw=40., tip=24., zoom=1.0, thread=1., wall=.8); self.add(R); src = source("Hoffmann et al. 2022, Figure 3, read off the figure"); self.play(FadeIn(src), R.to("yaw", 0.), R.to("tip", 82.), R.to("zoom", 1.0), R.to("cy", 0.), run_time=3.0); ax = VGroup(plate("larger model", 4.6, -3.1, 28), plate("more budget", -5.4, 2.9, 28), Arrow(A(2.1, -3.1), A(3.12, -3.1), color=INK, stroke_width=6, buff=0), Arrow(A(-5.4, .8), A(-5.4, 2.5), color=INK, stroke_width=6, buff=0)); self.play(FadeIn(ax), run_time=.4)
        self.until(self.T["a2"] - .1); self.play(R.to("pick", 1.), run_time=.6); self.on("a2", "hundred"); b = plate("budget × 100", -5.0, -.2, 36, GOLD, GOLD); self.play(FadeIn(b), run_time=.4); self.on("a2", "much"); q = plate("model × ?", 4.6, .2, 40, GOLD, GOLD); self.play(FadeIn(q), run_time=.4); self.play(R.to("tip", 74.), run_time=self.left("b1", None, 0, -.2)); q2 = plate("model × 10", 4.6, .2, 40, GOLD, GOLD); self.play(FadeOut(q), FadeIn(q2, scale=1.1), R.to("tip", 82.), run_time=.4)
        # ---- the sheets
        N = Painted(nest, g=0., wide=0., all=0., zo=8., mid=1.); self.on("b1", "sheet", d=-.4); self.dip([R, ax, b, q2], [N], .7); note = tag("height drawn at a fourteenth"); a1 = plate("280 million parameters", 0, 3.1, 30, GOLD, GOLD); a2 = plate("6 billion tokens", -4.0, .5, 30, GOLD, GOLD); self.play(FadeIn(a1), FadeIn(a2), FadeIn(note), run_time=.3); self.on("b1", "wide", d=-.7); self.play(FadeOut(a1), FadeOut(a2), N.to("wide", 1.), N.to("zo", 1.), N.to("mid", 0.), run_time=1.3); w = plate("10 times as wide", 4.25, 2.95, 34); self.play(FadeIn(w), run_time=.3); self.until(self.T["b2"] - .1); self.play(N.to("g", 1.), run_time=1.5); h = plate("10 times as tall", -4.2, -.4, 34); self.play(FadeIn(h), run_time=.3); self.on("b2", "grown"); r = VGroup(plate("2.6 billion parameters", 4.45, -1.7, 30, GOLD, GOLD), plate("63 billion tokens", 4.45, -2.55, 30, GOLD, GOLD)); self.play(FadeIn(r), N.to("all", 1.), run_time=.8)
        # ---- two layers
        M = Painted(melt, u=0., on=1.); self.until(self.T["c1"] - .4); self.dip([N, w, h, r, note, src], [M], .7); fo = tag("their formula, budget × 100"); lb = [plate(s, x, -3.0, 30) for s, x in (("only more text", -4.3), ("only a larger model", 0), ("both", 4.3))]; self.play(FadeIn(fo), *[FadeIn(q) for q in lb], run_time=.4); self.on("c1", "speed", d=-.5); self.play(M.to("u", 1.), run_time=2.4); self.on("c1", "holding", d=-.3); hold = [plate("too small", -4.3, .75, 30, WRONG, WRONG), plate("read too little", 0, 1.0, 30, WRONG, WRONG)]; self.play(*[FadeIn(q) for q in hold], run_time=.4)
        W = Painted(twenty, n=0., big=0.); self.until(self.T["c2"] - .4); self.dip([M, fo, *lb, *hold], [W], .7); src = source("Hoffmann et al. 2022, Table 3"); self.play(FadeIn(src), W.to("n", 20.), run_time=self.left("c2", "20", 0, .3), rate_func=linear); t = VGroup(plate("20 tokens", 4.2, .55, 48, GOLD, GOLD), label("for every parameter", 4.2, -.65, 34)); self.play(FadeIn(t), W.to("big", 1.), run_time=1.0); self.finish(END)
