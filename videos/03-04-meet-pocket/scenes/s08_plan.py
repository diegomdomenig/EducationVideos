"""3.4, scene 8: long steps for travelling, short ones for settling in. When to cut, and the plan that most runs follow."""
from kit import *

T = dict(a1=0.5, a2=9.7, b1=14.0, c1=24.3, c2=32.1)
END = 37.5
MUSIC = [(0, .4), (9, .6), (14, .4), (20, .7), (25, .5), (33, .7)]
RC = Box(-5.6, 5.9, -2.75, 2.75, 150, 2999, 0, max(np.interp(160, np.arange(300) * 10., np.array(SETTLE["cut late"])) * 1.03, 1.15)); PL = Box(-5.6, 5.9, -2.6, 2.6, 0, 146, 0, 1.3)
N = np.arange(300) * 10.; EARLY, LATE = (np.array(SETTLE[k]) for k in ("cut early", "cut late"))
def far(n): return 1 - .92 * (1 - np.exp(-n / 7.)) - .0016 * n
_r8 = np.random.default_rng(12); ZIG = [.0] + [(-1) ** k * _r8.uniform(.42, .85) for k in range(60)]


def over(m, c, v):
    if v["mk"] > .01: m.mark(c, v, v["mk"])
    n = v["n"]; k = int(n); A_ = [(1 - .0052 * i * 2, .05 * (-1) ** i) for i in range(k + 1)]; m.track(c, v, A_, False, r=.04); x, y, *_ = m.spot(1 - .0104 * n, .0, v); 
    cut = v["cut"]; pts = [(float(far(i)), ZIG[i] * (1 if i < v["at"] else .12)) for i in range(k + 1)]; m.track(c, v, pts, True, r=.05); f = ease(0, 1, n - k); nx = (float(far(k + 1)), ZIG[k + 1] * (1 if k + 1 < v["at"] else .12)); q = tuple(np.array(pts[-1]) * (1 - f) + np.array(nx) * f); X, Y, *_ = m.spot(*q, v)
    ball(c, x, y + .16, .2); ball(c, X, Y + .2 + .28 * np.sin(np.pi * f), .22, True); m.a, m.b = (x, y), (X, Y)


def flatland(m, c, v):
    a = v["race"]
    if a > .01:
        frame(c, RC, (), a); p = v["p"]
        for ys, col, nm in ((EARLY, SOFT, 0), (LATE, GOLD, 1)):
            k = N < p; q = RC.pts(np.r_[N[k], p], np.r_[ys[k], np.interp(p, N, ys)]); q = q[q[:, 0] >= RC.b[0]]
            if len(q) > 1: neon(c, q, .07, col, a); glow(c, *q[-1], .4, col, .8 * a); disc(c, *q[-1], .11, INK, a)
    a = v["plan"]
    if a > .01:
        frame(c, PL, (), a); u = np.linspace(0, 143, 400); arc = np.where(u < 9, 1.2 * u / 9, .08 + 1.12 * (1 + np.cos(np.pi * np.clip((u - 9) / 134, 0, 1))) / 2)
        if v["arc"] > .01: k = u <= 143 * v["arc"]; e = PL.pts(u[k], arc[k]); neon(c, e, .075, GOLD, a * (1 - .85 * v["st"])); dial(c, 5.15, 2.55, .68, float(arc[k][-1]) / 1.4, a * (1 - v["st"]))
        if v["st"] < .99: neon(c, PL.pts(u, arc), .05, GOLD, .22 * a * (1 - v["st"]))
        if v["st"] > .01:
            s = v["st"]
            for i in range(60):
                p, q = 2 + 141 * i / 60, 2 + 141 * (i + .55) / 60; stroke(c, [tuple(PL.pts([z], [1.2 - 1.14 * (z - 2) / 141])[0]) for z in (p, q)], .045, SOFT, a * s)
            k = STEP[:, 0] < 143 * v["pr"] + .2; z = 143 * v["pr"]; e = PL.pts(np.r_[STEP[k, 0], z], np.r_[STEP[k, 1], np.interp(z, *STEP.T)]); neon(c, e, .075, INK, a); disc(c, *e[-1], .11, INK, a)


class Plan(VoiceScene):
    T, sid = T, "s08_plan"
    def construct(self):
        R = Ravine(over, len=9.6, camx=1.9, mk=1., n=0., cut=0., at=99., flat=.001); R.set(camh=20., hor=18.5); self.add(R); il = tag(); self.play(FadeIn(il), R.to("camh", 25.), R.to("hor", 23.2), run_time=self.left("a1", "length", d=-.4)); a1 = plate("short steps", 5.15, -2.6, 32); b1 = plate("long steps", 1.3, 2.85, 32)
        self.on("a1", "length", d=-.3); lx = VGroup(DoubleArrow(A(5.7, -1.75), A(-4.1, -1.75), color=INK, stroke_width=7, buff=0, max_tip_length_to_length_ratio=.04), plate("a long way", .6, -2.4, 32)).set_z_index(18); self.play(FadeIn(lx), run_time=.4); self.on("a1", "adam", d=-.1); self.play(FadeOut(lx), run_time=.3); self.play(R.to("n", 4.), run_time=1.6, rate_func=linear); self.play(FadeIn(a1), FadeIn(b1), run_time=.3); self.play(R.to("n", 13.), run_time=self.left("a2", None, 0, 0.), rate_func=linear)
        self.play(R.to("n", 17.), run_time=self.left("a2", "short", d=-.1), rate_func=linear); R.set(at=float(int(R["n"]) + 1)); st = plate("now short, to settle", -3.9, -2.6, 32, GOLD, GOLD); self.play(FadeIn(st), R.to("n", 18.), run_time=.4, rate_func=linear); self.play(R.to("n", 22.), run_time=self.left("b1", None, 0, -.15), rate_func=linear)
        # ---- early or late
        F = Painted(flatland, race=0., p=160., plan=0., arc=0., st=0., pr=0., z=-3); v = veil(1.); lb = VGroup(typed(["surprise"], -5.6, 3.1, 28, 0, SOFT)[0], label("steps", 5.4, -3.2, 26, SOFT)); self.add(F); self.play(FadeIn(v), F.to("race", 1.), FadeOut(a1), FadeOut(b1), FadeOut(st), FadeIn(lb), run_time=.4); self.remove(R)
        self.play(F.to("p", 500.), run_time=self.left("b1", "early", d=0.), rate_func=linear); e = plate("cut early", float(RC.x(900)), .55, 34, SOFT); l = plate("wait", float(RC.x(950)), 1.6, 34, GOLD); self.play(F.to("p", 720.), run_time=.6, rate_func=linear); self.play(FadeIn(e.move_to([float(RC.x(720)), -2.25, 0])), run_time=.25); self.play(F.to("p", 1300.), run_time=self.left("b1", "while", d=0.), rate_func=linear); self.play(FadeIn(l.move_to([float(RC.x(1250)), -.05, 0])), F.to("p", 1350.), run_time=.3, rate_func=linear); self.play(F.to("p", 2195.), run_time=self.left("b1", "ends", d=-.1), rate_func=linear); self.play(F.to("p", 2990.), run_time=1.1, rate_func=linear)
        # ---- the plan
        self.until(self.T["c1"] - .15); self.play(F.to("race", 0.), FadeOut(lb), FadeOut(e), FadeOut(l), run_time=.35); lb = VGroup(typed(["step size"], -5.6, 3.0, 34, 0, GOLD, "BOLD")[0], label("the run, from start to end", 0, -3.2, 26, SOFT)); self.play(F.to("plan", 1.), FadeIn(lb), run_time=.35); self.on("c1", "warm", d=-.3); w = [label("warm-up", -3.55, -1.6, 32, INK, "BOLD"), label("long steps", -1.2, 2.55, 32, INK, "BOLD"), label("cooling", 3.6, .35, 32, INK, "BOLD")]; self.play(F.to("arc", .07), FadeIn(w[0]), run_time=.6); self.play(F.to("arc", .4), FadeIn(w[1]), run_time=self.left("c1", "slow", d=-.1), rate_func=linear); self.play(F.to("arc", 1.), FadeIn(w[2]), run_time=1.4, rate_func=linear)
        self.until(self.T["c2"] - .1); src = source("OPT-175B: Zhang et al. 2022, Figure 1"); self.play(*[FadeOut(q) for q in w], F.to("st", 1.), FadeOut(il), FadeIn(src), run_time=.4); pl = label("planned", 2.1, 1.15, 32, SOFT, "BOLD"); self.play(FadeIn(pl), run_time=.3); self.play(F.to("pr", 1.), run_time=self.left("c2", "of", d=.2), rate_func=linear) if any(w_ == "of" for w_ in ()) else self.play(F.to("pr", 1.), run_time=2.3, rate_func=linear); wh = label("what the nights made of it", -.2, -2.15, 25, INK, "BOLD"); self.play(FadeIn(wh.move_to([-3.2, -2.2, 0])), run_time=.35); self.finish(END)
