"""5.4, scene 7: what we threw away, and a score that comes out of a calculator."""
from kit import *

T = dict(a1=0.5, b1=12.0, c1=20.6, d1=30.6, d2=41.1)
END = 48.1
MUSIC = [(0, .5), (6, .3), (12, .4), (20, .45), (30, .4), (38, .2), (42, .15), (44.5, .7), (47, .5)]
GX = [-6.35 + 12.7 * k / 16 for k in range(17)]; GY = [3.35 - 6.7 * k / 8 for k in range(9)]; PICK = MISSES.index(7, 60); _q = np.random.default_rng(2).uniform(0, 1, 153)


def spill(m, c, v):
    """All 153 attempts, each falling into its place. They're the real ones of our run."""
    for k, j in enumerate(MISSES):
        f = float(np.clip(v["in"] * 1.6 - .6 * _q[k], 0, 1))
        if f < .01: continue
        x, y = GX[k % 17], GY[k // 17]; e = 1 - (1 - f) ** 3; x, y = 0 + (x - 0) * e, 5.0 + (y - 5.0) * e; hot = k == PICK and v["pick"] > 0; near = j in (7, 8)
        col = rgb("#8C95AA"); glyph(c, x, y, .62, .50, j, col if not hot else rgb(GOLD) * v["pick"] + col * (1 - v["pick"]), v["a"] * (1 if hot else 1 - .75 * v["pick"]), .036 if not hot else .036 + .03 * v["pick"])


def push(m, c, v):
    """The share of attempts that win, as one tall bar that we'd like to raise; the calculator it comes out of; the blame."""
    a = v["a"]; x = v["x"]; w = 2.0; y0, y1 = -3.0, 3.0; rect(c, x - w / 2, y0, w, y1 - y0, "#1C2130", a); h = (y1 - y0) * v["s"]; glow(c, x, y0 + h, 1.6, INK, .35 * a); rect(c, x - w / 2, y0, w, h, INK, .95 * a)
    if v["hand"] > .01: yb = y0 + h - .25 + .12 * np.sin(5 * m.time); ink(c, GOLD, v["hand"] * a); [(c.move_to(x - 2.0 + s, yb - .9), c.line_to(x - 2.0 + s, yb), c.line_to(x - 2.35 + s, yb - .38), c.move_to(x - 2.0 + s, yb), c.line_to(x - 1.65 + s, yb - .38)) for s in (0, 4.0)]; c.set_line_width(.13); c.stroke()
    if v["calc"] > .01: calculator(c, 0, 0, 4.4, .6 + .4 * np.sin(3 * m.time) ** 2, v["calc"] * a)
    if v["blame"] > .01:
        f = v["blame"]; pts = [(4.0 - 2.35 * u, .75 + .32 * np.sin(np.pi * u)) for u in np.linspace(0, f, 40)]; stroke(c, pts, .30, INK, .16 * a); stroke(c, pts, .10, INK, a); q = pts[-1]; glow(c, *q, .8, INK, .8 * a); disc(c, *q, .13, INK, a)
        if f > .99: s = .5 + .5 * np.sin(6 * m.time); [stroke(c, [(1.68, .75), (1.68 + .5 * np.cos(z), .75 + .5 * np.sin(z))], .05, WRONG, (.4 + .6 * s) * a) for z in (-1.1, -.55, .55, 1.1)]


class Bin(VoiceScene):
    T, sid = T, "s07_bin"
    def construct(self):
        t = Game(thrown=153, policy=tickets(AFTER[7]), gold=1., bin=1.); nm, pl, S = t.labels(); self.add(t); t.shots = [(t.time + .33 * k, .9, WIN) for k in range(16)]; self.play(*[FadeIn(m) for m in (nm, pl, S)], run_time=.4)
        self.on("a1", "right", d=-.2); r = plate("right", -5.0, -1.95, 40, GOLD, GOLD); w = plate("wrong", -5.0, -3.15, 40, WRONG, WRONG); self.play(FadeIn(r), run_time=.2); self.on("a1", "wrong", d=-.15); self.play(FadeIn(w), run_time=.2)
        self.on("a1", "look", d=-.3); P = Painted(spill, live=False, a=1., pick=0., **{"in": 0.}); self.add(P); self.play(*[FadeOut(m) for m in (nm, pl, S, r, w)], t.to("a", 0.), P.to("in", 1.), run_time=1.6, rate_func=linear); self.remove(t)
        self.on("a1", "153", d=-.2); n = plate("153 thrown away", 0, .35, 84); self.play(FadeIn(n, scale=.9), run_time=.35); self.on("a1", "216", d=-.2); o = plate("of 216", 0, -1.25, 56, SOFT); self.play(FadeIn(o), run_time=.3)
        # ---- one of them
        self.until(self.T["b1"] - .1); self.play(FadeOut(n), FadeOut(o), P.to("pick", 1.), run_time=.45); t = Tree(policy=UNIFORM, gold=0., dim=.0, a=0.); L = t.labels(); nm, pl, S = L; t.lit = 7; self.add(t); self.on("b1", "5", d=-.5); self.play(P.to("a", 0.), t.to("a", 1.), *[FadeIn(q) for q in L], run_time=.45); self.remove(P); t.shoot(t.time, self.real(self.t("b1", "7")) - self.renderer.time + .1, 7)
        self.play(*[q.animate.set_opacity(.2) for j, q in enumerate(nm) if j not in (6, 7)], *[q.animate.set_opacity(.25) for i, q in enumerate(pl) if i != 2], t.to("path", 1.), run_time=.8); e1 = plate("5 × 3 = 15", -4.75, -2.0, 38); self.on("b1", "15", d=-.4); self.play(FadeIn(e1), run_time=.25); self.on("b1", "minus", d=-.2); e2 = plate("15 − 7 = 8", -4.75, -3.15, 38, WRONG, WRONG); self.play(FadeIn(e2), run_time=.25)
        self.on("b1", "sign", d=-.3); e3 = plate("15 + 7 = 22", 4.75, -3.15, 38, GOLD, GOLD); e4 = plate("5 × 3 = 15", 4.75, -2.0, 38); self.play(t.to("gold", 1.), FadeIn(e3), FadeIn(e4), run_time=.4); self.on("b1", "treated", d=-.2); self.play(e2.animate(rate_func=there_and_back).scale(1.15), run_time=.6)
        # ---- keep or throw, or push
        self.until(self.T["c1"] - .1); K = plate("keep", -3.75, .2, 84, GOLD, GOLD); Th = plate("throw away", 1.85, .2, 84, SOFT); self.play(*[FadeOut(q) for q in (*L, e1, e2, e3, e4)], t.to("a", 0.), run_time=.35); self.remove(t); self.on("c1", "keep", d=-.2); self.play(FadeIn(K, scale=.9), run_time=.25); self.on("c1", "throw", d=-.2); self.play(FadeIn(Th, scale=.9), run_time=.25)
        self.on("c1", "rather", d=-.2); B = Painted(push, a=0., x=0., s=.35, hand=0., calc=0., blame=0.); self.add(B); self.play(FadeOut(K), FadeOut(Th), B.to("a", 1.), run_time=.4); self.on("c1", "raise", d=-.2); sc = label("score", -4.9, .3, 78, INK, "BOLD"); self.play(B.to("hand", 1.), FadeIn(sc), run_time=.4); self.on("c1", "share", d=-.2); sh = label("share that wins", -4.9, -.65, 36, SOFT); self.play(FadeIn(sh), B.to("s", .5), run_time=1.0); self.play(B.to("s", .82), run_time=self.left("c1", "down", d=.3, least=1.), rate_func=smooth)
        # ---- the blame
        self.until(self.T["d1"]); self.play(FadeOut(sc), FadeOut(sh), B.to("hand", 0.), B.to("x", 5.1), B.to("calc", 1.), run_time=.6); pg = paper(["5 × 3 = 15", "15 + 7 = 22"], -4.6, 0, 44, 4.0, 3.6, 1.0); ar = Arrow([-1.72, 1.35, 0], [-2.6, 1.35, 0], buff=0, stroke_width=9, color=GOLD); pk = label("picks", -2.35, 2.35, 38, GOLD, "BOLD"); self.on("d1", "picked", d=-.3); self.play(FadeIn(pg), GrowArrow(ar), FadeIn(pk), run_time=.4)
        self.on("d1", "blame", d=-.2); bl = [Arrow([-5.85 + .72 * k, -1.9, 0], [-5.85 + .72 * k, -3.6, 0], buff=0, stroke_width=7, color=INK, max_tip_length_to_length_ratio=.16) for k in range(4)]; bt = label("blame", -2.2, -3.0, 44, INK, "BOLD"); self.play(LaggedStart(*[GrowArrow(q) for q in bl], lag_ratio=.12), FadeIn(bt), run_time=.8)
        self.on("d1", "push", d=-.2); st = label("score", 5.1, 3.25, 44, INK, "BOLD"); self.play(FadeIn(st), *[FadeOut(q) for q in (ar, pk, bt, *bl)], run_time=.4); self.on("d1", "start", d=-.3); self.play(B.to("blame", 1.), run_time=self.left("d1", "calculator", 1, d=0., least=.8), rate_func=linear)
        self.on("d2", "through", d=-.2); q = label("?", 2.85, -1.9, 150, GOLD, "BOLD"); self.play(FadeIn(q, scale=1.3), run_time=.35)
        self.until(END - 3.7); t = Tree(a=.0, policy=tickets(AFTER[7]), gold=1., dim=.6); self.add(t); e = VGroup(label("Next", 0, .95, 40, SOFT), label("The Policy Gradient", 0, -.35, 96, INK, "BOLD"), label("from scratch", 0, -1.3, 50, GOLD, "BOLD")).set_z_index(25); self.play(*[FadeOut(m) for m in (pg, q, st)], B.to("a", 0.), t.to("a", .16), FadeIn(e), run_time=.45); self.finish(END)
