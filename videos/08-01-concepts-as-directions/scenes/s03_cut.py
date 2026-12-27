"""8.1, scene 3: thousands of rivers as points, one flat cut, and a network that was never trained. Li et al. 2022, Table 1."""
from kit import *

T = dict(a1=0.4, b1=10.1, c1=27.0)
END = 39.6
MUSIC = [(0, .6), (10, .6), (24.5, .15), (27, .6)]


def corner(self, c, v):
    """A real board in the corner, stopped at one moment after another."""
    if v["brd"] < .01: return
    g = 1 + (np.floor(self.time * 1.6) * 5) % 8; board(c, 5.35, 2.15, 2.9, g, v["brd"], rim=dict(E4=1.))
def squares(m, c, v):
    """One probe for every square."""
    for i in range(8):
        for j in range(8):
            z = clip(v["n"] * 70 - (i + 8 * j)); x, y = spot(0, 0, 7.3, (i, j)); box(c, x, y, .84, .84, .1, "#1B2130", z, EDGE, .03); q = .4 * m.time + i * 1.3 + j * .7; u = np.array([np.cos(q), np.sin(q)]) * .36; c.save(); c.translate(x, y); stroke(c, [-u, u], .055, "#CFE0EE", z); r = np.random.default_rng(i + 8 * j)
            for p in r.normal(0, .17, (9, 2)): disc(c, *np.clip(p, -.34, .34), .035, INK if r.random() < .5 else "#59617A", z)
            c.restore()
BASE, FULL = -2.75, 5.6
def bars(m, c, v):
    stroke(c, [(-6.7, BASE), (6.7, BASE)], .04, EDGE)
    for x, k in ((-3.3, "p"), (3.3, "q")): c.set_line_width(.03); box(c, x, BASE + FULL / 2, 3.4, FULL, .03, "#171C28", 1., "#3A4358", .03); column(c, x, BASE, 3.4, FULL * v[k])
    if v["gap"] > .01: dashed(c, (-1.6, BASE + FULL * .796), (5.0, BASE + FULL * .796), .05, GOLD, v["gap"])


class Cut(VoiceScene):
    T, sid = T, "s03_cut"
    def construct(self):
        C = Cloud(extra=corner, n=.0, bw=0., yaw=1.05, zoom=1.0, pitch=.22, brd=0.); C.set(n=.02); tg = tag("illustration: 512 dimensions flattened to 3"); self.go(FadeIn(C), FadeIn(tg), t=.3); self.play(C.to("n", 1.), C.to("yaw", .95), run_time=self.left("a1", "then", d=-.2), rate_func=linear)
        self.play(C.v["brd"].animate.set_value(1.), C.to("x", -1.4), C.to("zoom", .94), run_time=.7); self.on("a1", "color", d=-.4); e = plate("E4", 5.35, .12, 40, GOLD, GOLD); self.play(C.to("bw", 1.), FadeIn(e), run_time=1.2)
        # ---- the flat cut
        self.on("b1", "youd", d=-.2); self.play(C.v["brd"].animate.set_value(0.), FadeOut(e), C.to("x", 0.), C.to("zoom", 1.05), run_time=.7); self.on("b1", "flat", d=-.6); C.set(th=.2, d=-4.); self.play(C.to("glass", 1.), C.to("d", -.6), run_time=1.0); self.play(C.to("th", 1.2), C.to("d", .5), run_time=1.5); self.play(C.to("th", 2.2), C.to("d", -.2), C.to("yaw", .75), run_time=1.5)
        self.on("b1", "probe", d=-.2); a = plate("a probe", 0, 3.25, 60, GOLD, GOLD); self.play(FadeIn(a), C.to("th", 1.8), run_time=.5); self.on("b1", "team", d=-.2); S = Painted(squares, n=0.); self.swap([C, a, tg], [S], t=.4); self.play(S.to("n", 1.), run_time=1.0, rate_func=linear); self.on("b1", "how", d=-.2)
        q1, q2 = big("how often", -5.4, .5, 42, GOLD), big("right?", 5.4, .5, 56, GOLD); self.go(FadeIn(q1), FadeIn(q2)); [self.play(*[q.animate(rate_func=there_and_back).scale(1.07) for q in (q1, q2)], run_time=1.1) for _ in range(2)]; self.until(self.T["c1"] - .3)
        # ---- compared with what
        B = Painted(bars, p=0., q=0., gap=0.); n1 = label("trained model", -3.3, -3.42, 44, INK, "BOLD"); so = source("Li et al. 2022, Table 1"); hd = big("flat cut: squares read right", 0, 3.4, 52, SOFT); self.swap([S, q1, q2], [B, n1, hd], t=.4); P1 = live(lambda: f"{100 * B['p']:.0f}%", -3.3, lambda: BASE + FULL * B["p"] - 1.0 if B["p"] > .3 else BASE + FULL * B["p"] + .2, 84, BG, all=[f"{k}%" for k in range(81)]); self.add(P1); self.play(B.to("p", .80), run_time=.9)
        self.on("c1", "compared", d=-.1); w = plate("compared with what?", 3.3, .3, 40, GOLD, GOLD); self.go(FadeIn(w), FadeIn(so)); self.on("c1", "network", d=-.2); n2 = label("never trained", 3.3, -3.42, 44, INK, "BOLD"); self.go(FadeIn(n2)); self.on("c1", "73", d=-.6); P2 = live(lambda: f"{100 * B['q']:.0f}%", 3.3, lambda: BASE + FULL * B["q"] - 1.0 if B["q"] > .3 else BASE + FULL * B["q"] + .2, 84, BG, all=[f"{k}%" for k in range(74)])
        self.go(FadeOut(w), t=.2); self.add(P2); self.play(B.to("q", .73), run_time=.8); self.play(B.to("gap", 1.), run_time=.5); self.on("c1", "so", d=-.1); self.play(VGroup(P1, P2).animate(rate_func=there_and_back).set_opacity(.55), run_time=.8); self.finish(END)
