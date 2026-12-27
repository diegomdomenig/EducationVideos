"""8.1, scene 4: a probe that bends reads the board, but might have learned it by itself. Li et al. 2022, Table 2; Hewitt & Liang 2019, Table 1."""
from kit import *

T = dict(a1=0.4, b1=8.0, c1=16.2, d1=31.5)
END = 42.1
MUSIC = [(0, .6), (8, .5), (16, .5), (31, .6)]
S_ = 6.1


def two(m, c, v):
    """The real board, and the one that the bendy probe reads out of the river."""
    water(m, c, 3.65, 6.9, bright=.8, seed=3); board(c, -3.65, .1, S_, 8.); board(c, 3.65, .1, S_, 8., inner=True, over=dict(G7=v["bad"]), wrong=dict(G7=v["bad"]))
    p, q = spot(-3.65, .1, S_, "G7"), spot(3.65, .1, S_, "G7")
    if v["bad"] > .01: ink(c, INK, v["bad"]); c.set_line_width(.05); c.arc(*p, .36, 0, 7); c.stroke()
def spin(m, c, v):
    for i, x in enumerate((-4.6, 0, 4.6)): z = clip(v["w"] * 3 - i); y = .25 * (1 - z); glow(c, x, -.3, 3.2, "#5A6B96", .5 * z); box(c, x, 1.35 + y, 4.3, 1.8, .2, NODE, z, "#7D88A3", .045); box(c, x, -1.35 + y, 4.3, 3.0, .2, "#1D2434", z, ("#C39BFF", "#E8913C", "#7FC8A9")[i], .06); arrow(c, (x, .45 + y), (x, .17 + y), .06, SOFT, z, .2)
BASE, FULL = -2.75, 5.5
def bars(m, c, v):
    stroke(c, [(-6.7, BASE), (6.75, BASE)], .04, EDGE)
    for x, k in ((-3.4, "q"), (3.4, "p")): box(c, x, BASE + FULL / 2, 3.9, FULL, .03, "#171C28", 1., "#3A4358", .03); column(c, x, BASE, 3.9, FULL * v[k])
    if v["rest"] > .01: h = FULL * (.983 - .746) * v["rest"]; column(c, 3.4, BASE + FULL * .746, 3.9, h, GOLD); glow(c, 3.4, BASE + FULL * .746 + h / 2, 2.2, GOLD, .35 * v["rest"]); dashed(c, (-1.4, BASE + FULL * .746), (5.35, BASE + FULL * .746), .05, INK, v["rest"])


class Bend(VoiceScene):
    T, sid = T, "s04_bend"
    def construct(self):
        C = Cloud(yaw=.75, zoom=1.05, glass=1., th=1.8); tg = tag("illustration: 512 dimensions flattened to 3"); self.go(FadeIn(C), FadeIn(tg), t=.35); self.play(C.to("th", BENT), run_time=.5); self.on("a1", "bend", d=-.2); self.play(C.to("fold", 1.), C.to("yaw", .55), run_time=1.6); self.on("a1", "98", d=-.3); p = plate("over 98% right", 0, -2.95, 66, GOLD, GOLD); self.go(FadeIn(p, scale=.8)); self.play(C.to("yaw", .75), run_time=self.left("b1", d=-.1))
        # ---- a board, but whose?
        B = Painted(two, bad=0.); h1, h2 = label("the real board", -3.65, 3.42, 40, INK, "BOLD"), label("read by the bendy probe", 3.65, 3.42, 40, INK, "BOLD"); self.swap([C, p, tg], [B, h1, h2], t=.45); self.play(B.to("bad", 1.), run_time=.7); self.on("b1", "perhaps", d=-.1); q = plate("whose work is this?", 0, -3.42, 54, GOLD, GOLD); self.go(FadeIn(q)); self.until(self.T["c1"] - .1)
        # ---- random labels
        P = Painted(spin, w=0.); W = VGroup(*[big(s, x, 1.35, 78) for s, x in zip(("cat", "ran", "quickly"), (-4.6, 0, 4.6))]); hd = big("every word gets a random label", 0, 3.25, 50, SOFT); so = source("Hewitt & Liang 2019"); self.swap([B, h1, h2, q], [P, so], t=.45); [self.play(P.to("w", (i + 1) / 3, rate_func=linear), FadeIn(W[i]), run_time=1.1) for i in range(3)]; self.on("c1", "gave", d=-.2); r = ValueTracker(0.); L = []
        for i, (n, x) in enumerate(zip((37, 10, 15), (-4.6, 0, 4.6))): f = lambda n=n, i=i: str(n) if r.get_value() > .55 + .2 * i else str(1 + int(r.get_value() * 40 * (i + 2) * 7) % 45); L.append(live(f, x, -1.95, 130, INK, all=[str(k) for k in range(1, 46)]))
        self.go(FadeIn(hd), t=.3); self.add(*L); self.play(r.animate(rate_func=linear).set_value(1.), run_time=2.4); self.on("c1", "bendy", d=-.6)
        X = Cloud(bw=0., yaw=1.0, zoom=1.08); t2 = tag(); self.swap([P, W, hd, *L], [X, t2], t=.45); self.play(X.to("conf", 1.), X.to("swell", 1.), run_time=1.0); self.on("c1", "93", d=-.2); w = plate("93% of random labels right", 0, -2.95, 60, INK, EDGE); self.go(FadeIn(w, scale=.8)); self.play(X.to("yaw", .7), run_time=self.left("d1", d=-.1))
        # ---- the same bendy probe on the untrained network
        V = Painted(bars, q=0., p=0., rest=0.); n1, n2 = label("never trained", -3.4, -3.42, 46, INK, "BOLD"), label("trained", 3.4, -3.42, 46, INK, "BOLD"); hd = big("bendy probe: squares read right", 0, 3.35, 52, SOFT); s2 = source("Li et al. 2022, Table 2"); self.swap([X, w, t2, so], [V, n1, hd, s2], t=.45); self.on("d1", "bendy", d=-.2); self.go(FadeIn(n2), t=.3)
        a = live(lambda: f"{100 * V['p']:.0f}%", 3.4, lambda: BASE + max(.15, FULL * min(V["p"], .746) - 1.1), 84, BG, all=[f"{k}%" for k in range(99)]); self.add(a); self.play(V.to("p", .983), run_time=1.0); self.on("d1", "75", d=-.5); b = live(lambda: f"{100 * V['q']:.0f}%", -3.4, lambda: BASE + max(.15, FULL * V["q"] - 1.1), 84, BG, all=[f"{k}%" for k in range(76)]); self.add(b); self.play(V.to("q", .746), run_time=.7)
        self.on("d1", "rest", d=-.1); self.play(V.to("rest", 1.), run_time=.7); self.finish(END)
