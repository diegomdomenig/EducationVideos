"""5.5, scene 4: three corners. Arrows are turns of the weights, and using them as they come counts the eight too often."""
from kit import *

T = dict(a1=0.6, b1=11.9, b2=23.8, c1=33.7, d1=39.6, e1=49.8, f1=61.1)
END = 74.0
MUSIC = [(0, .6), (12, .4), (24, .5), (34, .65), (40, .35), (50, .2), (57, .1), (61, .7), (70, .5)]
CLOUD = np.random.default_rng(6).normal(0, 1, (1500, 3)); CLOUD /= np.linalg.norm(CLOUD, axis=1)[:, None]
ORDER = [1, 2, 0, 1, 1, 2, 1, 0, 2, 1]


def ball(m, c, v):
    """An illustration: far too many corners to list."""
    a = v["a"]; n = int(3 + 1497 * v["n"]); z = .35 * m.time; R = np.array([[np.cos(z), 0, np.sin(z)], [0, 1, 0], [-np.sin(z), 0, np.cos(z)]]); P = CLOUD[:n] @ R.T
    for k, (x, y, d) in enumerate(P):
        o = (.25 + .75 * (d + 1) / 2) * a; X, Y = 3.55 * x, 3.35 * y
        if k % 9 == 0: stroke(c, [(0, 0), (X, Y)], .012, SOFT, .35 * o)
        disc(c, X, Y, .025 + .03 * (d + 1) / 2, INK, o)
    light(c, 0, 0, .2, INK, a)


def tallies(t, c, v):
    """How often each arrow has been used in ten throws: marks beside the bars."""
    if v["use"] <= 0: return
    n = int(v["use"]); cnt = [ORDER[:n].count(j) for j in range(3)]
    for j in range(3):
        for i in range(cnt[j]): x = BX[j] - .42 + .21 * (i % 5); col = rgb(WRONG) * v["red"] + rgb(GOLD) * (1 - v["red"]) if j == 1 else rgb(GOLD); stroke(c, [(x, 2.75), (x, 3.45)], .085, col, v["a"] * v["ta"])
    f = v["use"] - n
    if n < 10 and f > 0: j = ORDER[n]; q = spot(t.now); e = [v["e0"], v["e1"], v["e2"]][j]; w = q + e * (CORNERS[j] - q) * f; light(c, *w, .16, GOLD, v["a"])


class Corners(VoiceScene):
    T, sid = T, "s04_corners"
    def construct(self):
        t = Triangle(extra=tallies, x=1/3, y=1/3, dials=0., use=0., red=0., ta=1.); B, pc, nm = bars(t); N = t.names(); self.add(t, B); self.play(FadeIn(t), FadeIn(B), FadeIn(pc), FadeIn(nm), FadeIn(N), run_time=.4)
        self.on("a1", "corner", d=-.2); [self.play(*t.move(p), run_time=.75) for p in ([.96, .02], [.02, .96], [.02, .02])]; self.play(*t.move(P0), run_time=self.left("a1", "were", d=.1, least=.8))
        self.on("a1", "8", d=-.4); self.go(Indicate(N[1], color=INK, scale_factor=1.35), t=.6); self.on("a1", "22", d=-.6); self.go(Indicate(N[0], color=GOLD, scale_factor=1.45), t=.7)
        # ---- arrows are turns of the weights
        self.on("b1", "slope", d=-.2); self.play(t.to("dials", 1.), t.to("e0", .2), run_time=.9); self.on("b1", "isnt", d=0.)
        wt = plate("a turn of the weights", 4.3, 3.2, 31); self.on("b1", "turn", d=-.3); self.go(FadeIn(wt), t=.3); self.on("b1", "1", d=-.2); self.play(t.to("t0", .34), run_time=.7); self.on("b1", "other", d=-.2); self.play(t.to("t1", -.21), t.to("t2", -.13), run_time=.7)
        q = np.array([.8, -.5, -.3]); z = np.log(P0) + .8 * q; p2 = np.exp(z) / np.exp(z).sum(); self.on("b1", "point", 1, d=-.1); self.play(*t.move(p2), t.to("e0", 0.), run_time=1.1, rate_func=smooth); self.wait(.25); self.play(*t.move(P0), *[t.to(f"t{j}", 0.) for j in range(3)], run_time=.5)
        self.until(self.T["b2"]); self.play(t.to("rest", 1.), t.to("e0", .2), t.to("e1", .5), t.to("e2", .3), FadeOut(wt), run_time=1.0)
        self.on("b2", "strongly", d=-.2); L = [plate(s, x, y, 32, c, c) for s, x, y, c in (("20%", -2.35, -.75, GOLD), ("50%", -4.75, -1.62 - .0, INK), ("30%", -1.55, -2.65, INK))]; self.on("b2", "22", d=-.2); self.go(FadeIn(L[0], scale=1.2), t=.3); self.on("b2", "8", d=-.2); self.go(FadeIn(L[1], scale=1.2), FadeIn(L[2], scale=1.2), t=.3)
        # ---- times the score, and added up
        self.until(self.T["c1"] - .2); s = points(3.05); s.set_z_index(6); self.play(*[FadeOut(x) for x in L], FadeIn(s), t.to("rest", 0.), run_time=.35); self.on("c1", "score", d=-.4); self.play(t.to("e1", .25), t.to("e2", 0.), run_time=.7); self.on("c1", "add", d=0.); self.play(t.to("sum", 1.), t.to("al", .35), run_time=.7); bt = plate("best turn", -2.35, -.35, 36); self.on("c1", "turn", d=-.2); self.go(FadeIn(bt), t=.3)
        # ---- too many corners
        self.on("d1", "but", d=-.1); C = Painted(ball, a=0., n=0.); self.add(C); il = tag(); self.play(*[FadeOut(x) for x in (pc, nm, N, s, bt)], t.to("a", 0.), B.to("a", 0.), C.to("a", 1.), FadeIn(il), run_time=.35); self.play(C.to("n", 1.), run_time=2.2); self.on("d1", "list", d=-.6); ls = plate("too many to list", 0, 0, 60); self.go(FadeIn(ls), t=.3)
        self.on("d1", "all", 1, d=-.2); t.set(sum=0., al=1., e0=.2, e1=.5, e2=.3); self.play(FadeOut(C), FadeOut(ls), FadeOut(il), t.to("a", 1.), B.to("a", 1.), *[FadeIn(x) for x in (pc, nm, N)], run_time=.4); self.remove(C); self.on("d1", "roll", d=-.2); self.play(t.to("use", 10.), run_time=3.6, rate_func=linear)
        # ---- the question
        self.on("e1", "often", d=-.3); self.play(t.to("al", .5), run_time=.3); self.play(t.to("al", 1.), run_time=.3); self.on("e1", "advantage", d=-.4); qm = label("?", 4.5, 1.35, 100, GOLD, "BOLD"); self.go(FadeIn(qm, scale=1.3), t=.35); self.until(self.T["e1"] + 8.6); self.play(t.to("e0", .19), t.to("e0", .21), run_time=.6); self.play(t.to("e0", .2), run_time=.4)
        # ---- the eight
        self.until(self.T["f1"] - .1); self.play(t.to("red", 1.), FadeOut(qm), Indicate(N[1], color=WRONG, scale_factor=1.5), run_time=.6); self.on("f1", "5", d=-.2); f = plate("5 in 10", 4.5, 1.85, 36, WRONG, WRONG); self.go(FadeIn(f), t=.3)
        self.on("f1", "starting", d=-.3); self.play(t.to("e0", 0.), t.to("e1", 0.), t.to("e2", 0.), t.to("ta", 0.), FadeOut(f), run_time=.35); t.set(bad=.001); self.play(t.to("bad", 60.), run_time=self.left("f1", "disappears", d=-.1), rate_func=smooth); self.play(t.to("bad", 200.), run_time=.8); self.finish(END)
