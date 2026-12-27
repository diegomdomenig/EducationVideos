"""8.5, scene 5: why a hundred times is too much (our guess), an arrow that never breaks, and the marks of Durmus et al. 2024."""
from kit import *

T = dict(a1=0.4, b1=18.0, c1=26.3)
END = 46.6
MUSIC = [(0, .4), (13, .7), (18, .4), (27, .6), (44, .45)]
S = {}


def steady(m, c, v):
    """A dial up to two thousand, and a band of text that stays whole."""
    p = Path([(x, .15 + .16 * np.sin(.8 * x - 1.6 * m.time)) for x in np.linspace(-10, 7.8, 100)]); n = 90; s = np.linspace(0, p.L, n)
    ribbon(c, p, [], 0., GOLD, 1., half=1.35, grow=1., t=m.time)
    r = np.random.default_rng(3)
    for j in range(4):
        x = 2.6 + .4 * r.random()
        while x < 17.4: L = r.uniform(.5, 1.7); q = p.side(np.linspace(x, x + L, 7), .87 - .58 * j); z = clip(v["n"] * 17 - x + 2.4); stroke(c, q, .24, INK, .85 * z); x += L + .42
    slider(c, -6.2, 6.2, -2.75, v["u"] / 2000)
def table(m, c, v):
    """Twenty-nine curves, flat on top. They stand one behind the other."""
    r = np.random.default_rng(11); x = np.linspace(-1, 1, 81)
    for i in range(28, -1, -1):
        z = sm(0, 1, 3.2 * v["n"] - 2.2 * (28 - i) / 28)
        if z < .01: continue
        a, b = r.uniform(.42, .54, 2); h = 1.55 + .15 * r.normal(); y = np.where(x > 0, 1 / (1 + np.exp((x - a - .10) * 17)), 1 / (1 + np.exp((-x - b - .10) * 17))) * h + .05 * np.sin(9 * x + i) * .5; k = i / 28; w = mix(6.6, 4.6, k)[()]; X = x * w; Y = -3.0 + 3.75 * k + y * z * mix(1.35, 1., k); c.move_to(X[0], Y[0] - .5); [c.line_to(*q) for q in zip(X, Y)]; c.line_to(X[-1], Y[-1] - .5); c.close_path(); ink(c, "#141A28", .93 * z); c.fill(); P = np.c_[X, Y]; stroke(c, P, .055, mix(rgb("#F5F5F5"), rgb("#6E7A98"), k), z)
        if v["s"] > -1.2: g = np.exp(-((x - v["s"]) / .10) ** 2); [stroke(c, P[j:j + 2], .10, GOLD, g[j] * z) for j in range(80) if g[j] > .04]
def needles(m, c, v):
    for x, u, col in ((-3.5, v["a"], GOLD), (3.5, v["b"], WRONG)):
        c.set_line_width(.26); ink(c, "#2C3548"); c.arc(x, -1.2, 2.6, 0, np.pi); c.stroke(); g = np.pi * (.5 - .36 * u) + .01 * np.sin(5 * m.time); c.set_line_width(.26); ink(c, col); (c.arc if g < np.pi / 2 else c.arc_negative)(x, -1.2, 2.6, g, np.pi / 2) ; c.stroke(); glow(c, x, -1.2, 2.4, col, .35 * abs(u)); stroke(c, [(x, -1.2), (x + 2.25 * np.cos(g), -1.2 + 2.25 * np.sin(g))], .15, INK); disc(c, x, -1.2, .26, INK)
    if v["arr"] > .01: arrow(c, (-6.9, 3.2), mix((-6.9, 3.2), (-4.6, 2.1), v["arr"]), .28, GOLD, 1., .8, 1.)


class Measure(VoiceScene):
    T, sid = T, "s05_measure"
    def construct(self):
        R = Row("I went up to my friend".split(), size=50, pad=.7, least=1.45, gap=.32, w=1.2, foot=-3.05, top=3.75, arr=1., gold=.3); tg = tag("illustration, our guess").shift(UP * 7.42); self.go(FadeIn(R), FadeIn(tg), t=.4); self.on("a1", "4", d=-.2); self.play(R.to("amp", 1.45), run_time=.9); self.on("a1", "several", d=-.1); self.play(R.to("amp", 1.7), run_time=.7); self.on("a1", "lies", d=-.2); self.play(R.to("amp", 1.), R.to("gold", 1.), run_time=.7); self.on("a1", "looking", d=-.4); self.play(R.to("look", 1.), run_time=.9); self.on("a1", "100", d=-.3); self.play(R.to("amp", 2.6), run_time=1.0); self.play(R.to("sick", 1.), run_time=.8)
        # ---- calm to anger
        D = Painted(steady, n=0., u=0.); num = live(lambda: f"{int(round(D['u'] / 20)) * 20:,}×", 0, 2.35, 96, GOLD, all=[f"{20 * k:,}×" for k in range(101)]); a, b = plate("calm", -5.6, 3.1, 50), plate("anger", 5.5, 3.1, 50, GOLD, GOLD); self.until(self.T["b1"] - .1); tg2 = tag("text: illustration"); so = source("Turner et al. 2023"); self.swap([R, tg], [D, a, b, num, tg2, so], t=.4); self.play(D.to("n", 1., rate_func=linear), D.to("u", 2000.), run_time=2.9); self.on("b1", "dont", d=-.2); q = big("?", 0, .15, 230, GOLD).set_z_index(26); self.go(FadeIn(q), t=.3)
        # ---- the marks
        M = Painted(table, n=0., s=-1.3); tg3, so2 = tag("shape as reported, curves: illustration"), source("Durmus et al. 2024 (Anthropic)"); self.until(self.T["c1"] - .1); self.swap([D, a, b, num, tg2, so, q], [M, tg3, so2], t=.4); self.play(M.to("n", .62, rate_func=linear), run_time=.6); self.play(M.to("n", .74, rate_func=linear), run_time=2.0); self.on("c1", "29", d=-.3); hd = plate("29 arrows", 0, 3.35, 42, INK); self.play(M.to("n", 1., rate_func=linear), FadeIn(hd), run_time=2.6); L, H = plate("pushed down", -4.95, 2.4, 38, SOFT), plate("pushed up", 5.2, 2.4, 38, SOFT); self.on("c1", "up", d=-.3); self.go(FadeIn(H), FadeIn(L)); self.on("c1", "exam", d=-.2); e = plate("exam marks", 0, 3.35, 42, GOLD, GOLD); self.swap([hd], [e], t=.3); self.on("c1", "up", 1, d=-.4); M.set(s=-.42); self.play(M.to("s", .42), run_time=2.3); self.on("c1", "beyond", d=-.1); self.play(M.to("s", .95), run_time=1.5)
        N = Painted(needles, a=0., b=0., arr=0.); tg4 = tag(); self.on("c1", "but", d=-.2); self.swap([M, e, L, H, tg3], [N, tg4], t=.4); u, w = big("what we push", -3.5, -2.45, 42), big("what nobody asked for", 3.45, -2.45, 42, PINK); self.play(N.to("arr", 1.), N.to("a", 1.), FadeIn(u), run_time=.6); self.on("c1", "move", d=-.2); self.play(N.to("b", .62), FadeIn(w), run_time=.9); self.finish(END)
