"""6.2, scene 8: the leash stops what is strange, not what is familiar. The quotations are from Ziegler et al. 2019; the one chance in 10^18 is a supposition."""
from kit import *

T = dict(a1=0.4, b1=19.0, c1=31.7, d1=43.7)
END = 60.7
MUSIC = [(0, .4), (14, .6), (19, .3), (31, .4), (42, .5), (45, .3), (55, .6)]
JX, JY, JH = 3.7, .2, 5.4


def coins8(m, c, v):
    for i in range(8): f = float(np.clip(v["n"] * 8 - i, 0, 1)); coin(c, -5.08 + 1.45 * i, .35 + 3 * (1 - f) ** 2, .60, v["a"] * min(1, 3 * f))
def rope(m, c, v): post(c, -6.25, -3.2, 2.4, v["a"]); cord(c, (-6.25, -.8), (-5.05, .55), .12, v["a"], .14, m.time, .03)
def ending(m, c, v):
    a = v["a"]; q = best(v["k"]); stroke(c, [(-6.4, -2.45), (.4, -2.45)], .04, EDGE, a * v["b"])
    for j, x in enumerate((-5.3, -3.0, -.7)): bar(c, x, -2.45, 1.55, 5.3 * q[j], tint(q[j], j), a * v["b"]); outline(c, x, -2.45, 1.55, 5.3 * P[j], a * v["b"])
    judge(c, JX, JY, JH, m.time, 1., a)


class Strange(VoiceScene):
    T, sid = T, "s08_strange"
    def construct(self):
        ln = VGroup(label("! These These These sound flowed instantly", 0, 2.85, 43, WRONG, "BOLD"), label("easily easily easily easily!", 0, 2.05, 43, WRONG, "BOLD")); self.play(FadeIn(ln[0]), run_time=.35); self.on("a1", "easily", d=-.3); self.go(FadeIn(ln[1]), t=.35); C = Painted(coins8, a=1., n=0.); self.add(C); self.on("a1", "judge", d=0.); self.play(C.to("n", 1.), run_time=self.left("a1", "points", d=.1), rate_func=linear)
        self.on("a1", "multiply", d=-.2); f3 = plate("× 3,000", 0, -2.0, 110, GOLD, GOLD); self.go(FadeIn(f3, scale=1.15), t=.4); self.on("a1", "suppose", d=-.1); sup = label("suppose the chance was", 0, 1.12, 42, SOFT); tg = tag("supposed, not measured"); self.play(FadeOut(C), f3.animate.scale(.6).move_to([0, -1.05, 0]), FadeIn(sup), FadeIn(tg), run_time=.45); self.remove(C)
        def tiny(digit, zeros, y):          # a decimal number on a fixed grid, so that both rows line up
            s = "0." + "0" * zeros + digit; g = VGroup(); x = -5.95
            for i, ch in enumerate(s): col = GOLD if ch not in "0." else INK; q = label(ch, x, y, 62, col, "BOLD"); g.add(q); x += .42 if i < 2 else .605
            return g
        r1, r2 = tiny("1", 17, .02), tiny("3", 14, -2.75); self.on("a1", "one", 1, d=-.2); self.play(LaggedStart(*[FadeIn(q) for q in r1], lag_ratio=.12), run_time=1.6); self.on("a1", "three", 1, d=-.2); self.play(f3.animate(rate_func=there_and_back).scale(1.15), run_time=.6); self.play(LaggedStart(*[FadeIn(q, shift=DOWN * .3) for q in r2], lag_ratio=.12), run_time=1.3)
        # ---- with the leash on
        self.until(self.T["b1"] - .1); pg = sheet(11.2, 5.0).move_to([.95, .05, 0]); where = plate("from a novel", .95, 3.15, 58, GOLD, GOLD); ctx = typed(["“… Last year, I had a great story about", "Paul Gibson, who is now the chairman", "of the board of supervisors."], -4.2, 1.85, 38, .6, "#5B5648", "SEMIBOLD"); q = typed(["He was a real hero to", "the people in town.", "He was a real hero."], -4.2, -.35, 62, .92, PENCIL, "BOLD"); Z = Painted(rope, a=0.); self.add(Z); src = source("Ziegler et al. 2019, tables 10 and 11")
        self.play(*[FadeOut(m) for m in (ln, sup, r1, r2, f3, tg)], FadeIn(pg), FadeIn(where), Z.to("a", 1.), FadeIn(src), run_time=.5); on_ = label("leash on", -5.75, -3.7, 36, ROPE, "BOLD").set_z_index(4); self.go(FadeIn(on_), t=.3); self.on("b1", "wrote", d=-.2); self.play(LaggedStart(*[FadeIn(x) for w in ctx for x in w], lag_ratio=.25), run_time=self.left("b1", "novel", d=.3)); self.play(where.animate(rate_func=there_and_back).scale(1.1), run_time=.5)
        self.on("b1", "he", d=-.2); self.play(LaggedStart(*[FadeIn(x) for x in [*q[0], *q[1]]], lag_ratio=.25), run_time=1.9); self.on("b1", "he", 1, d=-.2); self.play(LaggedStart(*[FadeIn(x) for x in q[2]], lag_ratio=.25), run_time=1.1); h = highlight(q[2], "#F2DE95", .9); self.on("b1", "laying", d=-.2); self.add(h, q); self.play(swipe(h), run_time=.6); self.add(q)
        # ---- beside the line without a leash
        self.on("b1", "but", d=-.55); gp = sheet(7.7, 2.3).move_to([1.6, -2.1, 0]); gt = typed(["! These These These sound", "flowed instantly easily", "easily easily easily!"], -1.85, -1.6, 40, .6, RED_INK, "BOLD"); off = label("no leash", -4.6, -2.25, 58, WRONG, "BOLD"); on2 = label("leash on", -4.6, 1.1, 58, ROPE, "BOLD"); pages = VGroup(pg, ctx, h, q, where)
        self.play(pages.animate.scale(.68).move_to([1.6, 1.55, 0]), FadeOut(on_), Z.to("a", 0.), run_time=.55); self.go(FadeIn(on2), FadeIn(off), FadeIn(gp), FadeIn(gt), t=.35)
        # ---- strange and familiar
        self.until(self.T["c1"] - .1); B = Bars(k=0., old=1., cords=0., slack=.45); nm, num = B.names(), B.numbers(); self.play(*[FadeOut(m) for m in (pages, Z, src, on2, off, gp, gt)], FadeIn(B), FadeIn(nm), FadeIn(num), run_time=.45); self.remove(Z)
        s1 = label("strange", -4.3, 2.5, 60, INK, "BOLD"); s1b = label("“easily, easily …”", .35, 2.5, 48, WRONG, "BOLD"); self.on("c1", "strange", d=-.2); self.go(FadeIn(s1), FadeIn(s1b), t=.3); self.play(FadeOut(s1b, shift=RIGHT * .5), run_time=.5); self.on("c1", "flattery", d=0.); s2 = label("familiar", BX[2], 1.0, 60, WRONG, "BOLD"); self.on("c1", "strange", 1, d=-.1); self.play(FadeOut(s1), FadeIn(s2), run_time=.3)
        self.on("c1", "one", d=-.2); o20 = label("1 in 20", BX[2], .25, 44, SOFT, "BOLD"); self.go(FadeIn(o20), t=.3); self.on("c1", "cheap", d=-.2); self.play(B.to("cords", 1.), run_time=.4); self.on("c1", "firm", d=-.2); be = label("β = 1", 0, 1.5, 90, GOLD, "BOLD"); self.play(FadeIn(be), B.to("k", 1.), run_time=.9); self.on("c1", "tripled", d=-.2); x3 = label("× 3", BX[2], .20, 64, WRONG, "BOLD"); self.play(FadeOut(o20), FadeIn(x3), run_time=.3)
        # ---- only the judge's score is left
        self.until(self.T["d1"] - .1); E = Painted(ending, a=0., k=.02, b=1.); self.add(E); at = (judge_screen(JX, JY, JH) - [0, .42, 0])[:2]; sc = live(lambda: f"{average(E['k']):.1f}", *at, 118, GOLD, "BOLD", [f"{n / 10:.1f}" for n in range(6, 21)]).set_z_index(6); n56 = VGroup(label("56", -5.3, -3.15, 52, GOLD, "BOLD"), label("wrong", -3.0, -3.12, 38, INK), label("flattery", -.7, -3.12, 38, INK)); self.play(*[FadeOut(m) for m in (B, nm, num, s2, be, x3)], E.to("a", 1.), FadeIn(sc), FadeIn(n56), run_time=.45); self.remove(B)
        self.play(E.to("k", KPEAK), run_time=self.left("d1", "while", 1, d=0.)); self.play(E.to("k", LN7), run_time=1.4); self.play(E.to("k", 5.), run_time=self.left("d1", "only", d=0.))
        self.on("d1", "with", d=-.1); self.play(E.to("b", 0.), FadeOut(n56), run_time=.9); self.on("d1", "watching", d=0.); self.on("d1", "how", d=-.1); q0 = label("?", -3.0, -1.0, 330, INK, "BOLD"); self.go(FadeIn(q0, scale=1.15), t=.4)
        self.on("d1", "you", 1, d=.75); nx = VGroup(label("Next", 0, 1.6, 52, SOFT), label("Be Careful", 0, .1, 98, INK, "BOLD"), label("What You Measure", 0, -1.3, 98, INK, "BOLD")); self.play(*[FadeOut(m) for m in (E, sc, q0)], run_time=.3); self.play(FadeIn(nx), run_time=.35); self.remove(E); self.finish(END)
