"""9.2, scene 6: a hundred runs, and why this shouldn't work."""
from kit import *
from kit import _rain

T = dict(a1=0.5, b1=6.6, b2=15.6, c1=24.0, c2=32.4, d1=37.0, d2=41.2)
END = 51.8
MUSIC = [(0, .4), (6, .6), (19, .8), (24, .5), (34, .3), (42, 0)]
P1 = places(FIRST)
def runs(m, c, v):
    strands(m, c, v, FIRST, deep=v["deep"], place=P1); a = v["a"]; n = int(v["n"] + 1e-6); left = int((FIRST > n).sum()); write(c, str(left), 5.3, 1.45, 1.25 if left < 100 else .92, GOLD if v["hot"] > .5 else INK, a * v["num"]); write(c, str(n), 5.3, -1.35, .85, SOFT, a * v["num"])
def road(m, c, v):
    """The transcript of a long job runs past; every tenth step has its number."""
    a, n = v["a"], v["n"]; ring(c, 3.35, .05, 2.25, a, m.time, .01 + n / 2.5, lit=.5, size=.36)
    for k in range(int(n) - 12, int(n) + 12):
        y = -2.6 + (n - k) * .62; o = a * clip01((3.9 - y) / .5) * clip01((n - k + .5) * 2)
        if k < 1 or o < .01: continue
        mdl = k % 2; box(c, -3.0 + (.25 if mdl else -.25), y, 5.0, .48, .09 if mdl else .02, "#1B1F2B" if mdl else CREAM, o, INK if mdl else "#B9B09A", .03); r = _rain[k % 200, 2]; rect(c, -5.1 + (.25 if mdl else -.25), y - .06, 1.6 + 2.2 * r, .12, SOFT if mdl else "#6F6857", o); k % 5 == 0 and write(c, str(k), -6.25, y, .30, GOLD if k % 20 == 0 else SOFT, o)
def lone(m, c, v): board(m, c, 3.75, 1.2, 5.2, ["NIGHT TRAIN", "22:50-00:25"], ["NIGHT TRAIN", "22:50-00:25"], 1., v["a"], 11)


class Strands(VoiceScene):
    T, sid = T, "s06_strands"
    def construct(self):
        J = Painted(road, a=1., n=1.); self.add(J); self.play(FadeIn(J), run_time=.3); self.play(J.to("n", 8., rate_func=linear), run_time=1.2); self.play(J.to("n", 100., rate_func=rate_functions.ease_in_out_sine), run_time=3.4)
        # ---- step by step
        self.on("b1", d=-.3); S = Painted(runs, a=1., n=0., sort=0., deep=2.15, hot=0., num=1.); il = tag(); self.play(FadeOut(J), run_time=.25); self.remove(J); self.add(S); l1, l2 = label("runs on track", 5.3, .28, 35, SOFT), label("steps", 5.3, -2.32, 42, SOFT); pc = plate("99% per step", 5.3, 3.0, 36, GOLD); self.play(FadeIn(S), FadeIn(il), FadeIn(l1), FadeIn(l2), S.to("n", .3), run_time=.5); self.play(S.to("n", .9, rate_func=linear), run_time=self.left("b1", "99", d=-.1)); self.go(FadeIn(pc)); self.on("b1", "after", d=.1); self.play(S.to("n", 1.05, rate_func=linear), run_time=.6); self.on("b2", d=-.05); self.play(S.to("n", 2., rate_func=linear), run_time=.8)
        self.on("b2", "hardly", d=0); self.play(S.to("n", 6., rate_func=linear), S.to("deep", 6.4, rate_func=linear), run_time=1.5); t0 = self.T["c1"] - .15 - self.renderer.time; self.play(S.to("n", 100., rate_func=rate_functions.ease_in_out_sine), S.to("deep", 100., rate_func=rate_functions.ease_in_out_sine), run_time=t0)
        # ---- the survival curve
        self.play(S.to("hot", 1.), run_time=.3); self.on("c1", "99", d=-.3); eq = VGroup(words("0.99", 58, GOLD, "BOLD"), words("100", 32, GOLD, "BOLD"), words("≈ 0.37", 58, GOLD, "BOLD")); eq[1].next_to(eq[0], RIGHT, .06).align_to(eq[0], UP).shift(UP * .14); eq[2].next_to(eq[1], RIGHT, .18).align_to(eq[0], DOWN); eq.move_to([1.0, -1.7, 0]); bk = RoundedRectangle(width=eq.width + .6, height=1.25, corner_radius=.14, stroke_color=GOLD, stroke_width=3, fill_color=PANEL, fill_opacity=.95).move_to(eq); eq = VGroup(bk, eq).set_z_index(12); self.play(S.to("sort", 1.), run_time=1.3); self.go(FadeIn(eq)); self.on("c1", "300", d=-.7); self.play(FadeOut(eq), S.to("n", 300., rate_func=rate_functions.ease_in_out_sine), S.to("deep", 300., rate_func=rate_functions.ease_in_out_sine), run_time=1.6)
        self.on("c2", "lose", d=-.3); ls = big("lost", .2, -.2, 110, "#FFB3BB"); self.go(FadeIn(ls))
        # ---- and yet
        self.on("d1", d=-.25); self.play(*[FadeOut(q) for q in (S, il, l1, l2, pc, ls)], run_time=.25); self.remove(S); G = Paper(x=-3.55, w=6.0, size=38, h=.74, gap=.11, top=3.15, bottom=-3.1).fill_with([(q[0], "slip" if k == 2 else "model") for k, q in enumerate(ROUNDS)]); Z = Painted(lone, a=1.); self.add(Z); tg = tag("our example, written by hand"); self.play(FadeIn(Z), LaggedStart(*[FadeIn(r) for r in G], lag_ratio=.08), FadeIn(tg), run_time=.6); self.on("d1", "slipped", d=-.2); self.play(G[2].animate(rate_func=there_and_back).scale(1.08), run_time=.8); self.on("d1", "sign", d=-.1); rt = plate("right", 3.75, -1.35, 56, OK, OK); self.go(FadeIn(rt))
        self.on("d2", "something", d=-.3); self.play(*[FadeOut(q) for q in (G, Z, rt, tg)], run_time=.25); self.remove(Z); S = Painted(runs, a=.28, n=0., sort=0., deep=100., hot=0., num=0.); self.add(S); X = VGroup(*[big("99%", -5.35 + 3.0 * k, .75, 74) for k in range(4)], *[big("×", -3.85 + 3.0 * k, .75, 70, SOFT) for k in range(4)], big("…", 6.05, .75, 70, SOFT)); self.play(LaggedStart(*[FadeIn(X[i], shift=UP * .2) for i in (0, 4, 1, 5, 2, 6, 3, 7, 8)], lag_ratio=.18), S.to("n", 100., rate_func=linear), run_time=2.0); self.on("d2", "what", d=-.1); q = big("What does this take for granted?", 0, -1.6, 66, GOLD); self.go(FadeIn(q))
        for _ in range(3): self.play(LaggedStart(*[X[i].animate(rate_func=there_and_back).scale(1.12) for i in range(4)], lag_ratio=.25), run_time=1.5)
        self.finish(END)
