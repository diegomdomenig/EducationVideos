"""6.2, scene 6: 56 goes up and comes down again, and why. Everything follows k = 1/β; computed."""
from kit import *

T = dict(a1=0.4, b1=11.4, c1=18.1, d1=24.8, e1=31.8, f1=47.5, g1=59.9)
END = 75.6
MUSIC = [(0, .3), (8, .1), (11, .7), (24, .6), (31, .3), (43, .15), (46, .6), (58, .4), (70, .5)]
JX, JY, JH = 1.82, 2.2, 3.0
def mystery(m, c, v): curtain(c, -2.3, 6.75, -3.85, 1.05, v["shut"], m.time, 1.)
def knob(m, c, v): dial(c, -.95, 2.9, .74, v["k"], v["a"]); judge(c, JX, JY + 5.5 * (1 - v["j"]), JH, m.time, v["j"], v["a"])
def swap(self, c, v):
    s = self.v["sw"].get_value()
    if s > .01:
        p = np.linspace(0, s, 50); y5, y35 = BY + BH * .05, BY + BH * .35
        for xa, xb, ya, yb, up in ((BX[1] + 1.2, BX[2] - 1.2, y35, y35, .9), (BX[2] - 1.2, BX[1] + 1.2, y5, y5, .55)): pts = [(xa + (xb - xa) * u, mixed(ya, yb, u) + up * np.sin(np.pi * u) * (1 if up > .6 else .8)) for u in p]; stroke(c, pts[:-3] if len(pts) > 5 else pts, .10, GOLD, 1.); arrow(c, pts[-4], pts[-1], .10, GOLD, 1., .45)


# ---- the water line: a coin stands at its own score, as big as its chance; the water is the average
WX, W0, WU = (-.5, -4.3, 3.2), -2.35, 2.15; wy = lambda s: W0 + WU * s; rad = lambda q: 1.32 * np.sqrt(q)
def water(m, c, v):
    a, t = v["a"], m.time; q = best(v["k"]); y = wy(q @ R); xs = np.linspace(-7.2, 7.2, 90); top = [(x, y + .045 * np.sin(1.7 * x + 2 * t)) for x in xs]
    g = cairo.LinearGradient(0, y, 0, -4); g.add_color_stop_rgba(0, *rgb(GOLD), .30 * a); g.add_color_stop_rgba(1, *rgb(GOLD), .05 * a); c.move_to(-7.2, -4.1); [c.line_to(*p) for p in top]; c.line_to(7.2, -4.1); c.close_path(); c.set_source(g); c.fill()
    for j in range(3): x, yy, r = WX[j], wy(R[j]), rad(q[j]); glow(c, x, yy, 1.8 * r, INK if j < 2 else WRONG, .22 * a); disc(c, x, yy, r, tint(q[j], j), a); ink(c, "#8A90A0", a); c.set_line_width(.05 * min(1, 2 * r)); c.new_sub_path(); c.arc(x, yy, r * .88, 0, 7); c.stroke()
    for s in range(3): stroke(c, [(6.75, wy(s)), (6.45, wy(s))], .06, SOFT, a)
    stroke(c, top, .20, GOLD, .22 * a); stroke(c, top, .075, GOLD, a)
    for z in (v["ring"], v["ring"] - .3):
        if .01 < z < .99: ink(c, GOLD, (1 - z) * a); c.set_line_width(.10); c.new_sub_path(); c.arc(WX[0], wy(1), rad(q[0]) + 1.6 * z, 0, 7); c.stroke()


def leashes(m, c, v):
    a = v["a"]
    for i, x in enumerate((-4.6, 0, 4.6)):
        o = a * float(np.clip(v["n"] * 3 - i, 0, 1)); lit = v["lit"] if i == 1 else 0; y = -1.35; post(c, x - 1.45, y, 2.3, o); q = (x + 1.05 + (.25 * np.sin(1.1 * m.time) if i == 1 else .55 * np.sin(1.7 * m.time) if i == 0 else 0), y + 1.05)
        if i == 1: cord(c, (x - 1.45, y + 2.3), q, .45, o, .13)
        if i == 2: q = (x - .55, y + 2.1); cord(c, (x - 1.45, y + 2.3), q, 0, o, .22)
        if lit: glow(c, x, y + 1.1, 2.6, GOLD, .45 * lit * a)
        light(c, *q, .34, GOLD if lit > .5 else INK, o * (1 if i == 1 else 1 - .55 * v["lit"]))


class Traded(VoiceScene):
    T, sid = T, "s06_traded"
    def construct(self):
        B = Bars(swap, k=1., old=1., cords=1., slack=.55, shake=.05, sw=0.); nm = B.names(); num = B.numbers(); C = Painted(mystery, shut=1.); C.set_z_index(8); K = Painted(knob, a=1., k=1., j=0.); bl = live(lambda: beta(K["k"]), -1.02, 1.42, 46, GOLD, "BOLD", BETAS)
        self.add(C); self.play(FadeIn(B), FadeIn(nm), FadeIn(num[0]), FadeIn(K), FadeIn(bl), run_time=.25); self.play(B.to("k", LN7), K.to("k", LN7), run_time=self.left("a1", "back", d=0.), rate_func=smooth); self.on("a1", "exactly", d=0.); self.play(num[0].animate(rate_func=there_and_back).shift(UP * .2), run_time=.7)
        self.on("a1", "back", 1, d=-.2); qm = label("?", 2.25, -2.0, 220, INK, "BOLD").set_z_index(9); self.go(FadeIn(qm, scale=1.2), t=.4); self.play(qm.animate(rate_func=there_and_back).scale(1.12), run_time=1.6); self.play(qm.animate(rate_func=there_and_back).scale(1.12), run_time=1.6)
        self.until(self.T["b1"] - .1); self.add(num[1], num[2]); self.play(FadeOut(qm), C.to("shut", 0.), run_time=.9); self.remove(C); self.on("b1", "35", d=-.1); ob = VGroup(label("35% before", BX[1], BY + BH * .35 + .22, 44, SOFT), label("5% before", BX[2], BY + BH * .35 + 1.02, 44, SOFT)).set_z_index(3); self.go(FadeIn(ob[0]), t=.3); self.on("b1", "5", d=-.1); self.go(FadeIn(ob[1]), t=.3)
        self.on("b1", "traded", d=-.3); self.play(FadeOut(ob), B.to("sw", 1.), run_time=.9)
        # ---- what the judge says
        self.until(self.T["c1"]); self.play(B.to("sw", 0.), num[0].animate(rate_func=there_and_back).shift(UP * .2), run_time=.6); self.on("c1", "judges", d=-.5); self.play(K.to("j", 1.), run_time=.6); at = (judge_screen(JX, JY, JH) - [0, .23, 0])[:2]; s7 = label("0.7", *at, 66, GOLD, "BOLD").set_z_index(6); self.on("c1", "0", d=-.2); self.go(FadeIn(s7), t=.25); s13 = label("1.3", *at, 66, GOLD, "BOLD").set_z_index(6); self.on("c1", "1", d=-.2); self.go(FadeOut(s7, shift=UP * .25), FadeIn(s13, shift=UP * .25), t=.35)
        self.on("d1", "go", d=-.1); s19 = live(lambda: f"{average(K['k']):.1f}", *at, 66, GOLD, "BOLD", [f"{n / 10:.1f}" for n in range(12, 21)]).set_z_index(6); self.remove(s13); self.add(s19); self.play(B.to("k", 5.), K.to("k", 5.), run_time=self.left("d1", "92", d=-.2)); self.on("d1", "56", d=-.3); self.play(num[0].animate(rate_func=there_and_back).shift(UP * .2), run_time=.6)
        # ---- why
        self.until(self.T["e1"] - .1); W = Painted(water, a=0., k=.05, ring=0.); self.add(W); self.play(*[FadeOut(m) for m in (B, nm, num, K, bl, s19)], run_time=.4); self.remove(B, K); qq = lambda: best(W["k"]); BL = live(lambda: beta(W["k"]), -6.6, 3.32, 54, GOLD, "BOLD", BETAS, left=True); self.play(W.to("a", 1.), FadeIn(BL), run_time=.4)
        lab = VGroup(inside("56", lambda: (WX[0], wy(1)), lambda: rad(qq()[0]), 74), inside("wrong", lambda: (WX[1], wy(0)), lambda: rad(qq()[1]), 38), label("flattery", .8, 2.05, 40, INK, "BOLD"), *[label(s, 5.75, wy(k) + .13, 34, SOFT) for k, s in enumerate(("0 points", "1 point", "2 points"))]).set_z_index(3); self.on("e1", "right", d=0.); self.go(FadeIn(lab, lag_ratio=.2), t=.7)
        av = VGroup(live(lambda: "average", -6.0, lambda: wy(average(W["k"])) + .80, 34, GOLD, "SEMIBOLD"), live(lambda: f"{average(W['k']):.1f}", -6.0, lambda: wy(average(W["k"])) + .20, 50, GOLD, "BOLD", [f"{n / 10:.1f}" for n in range(21)])).set_z_index(5)
        self.on("e1", "average", d=-.2); self.go(FadeIn(av), t=.35); self.on("e1", "better", d=-.2); a1 = Arrow([WX[0], wy(1) + 1.2, 0], [WX[0], wy(1) + 2.2, 0], buff=0, stroke_width=10, color=GOLD, max_tip_length_to_length_ratio=.4); self.go(GrowArrow(a1), t=.3); self.on("e1", "grows", d=-.6); self.play(W.to("k", .45), run_time=1.6); stop = label("when will it stop?", WX[0], 3.15, 48, INK, "BOLD"); self.go(FadeOut(a1), FadeIn(stop), t=.35); self.play(W.to("k", .55), run_time=2.0, rate_func=linear)
        self.until(self.T["f1"] - .1); self.go(FadeOut(stop), t=.3); self.play(W.to("k", KPEAK), run_time=self.left("f1", "1", d=0.), rate_func=linear); self.play(W.to("ring", 1.29), run_time=1.0, rate_func=linear); W.set(ring=0.); me = label("merely average", WX[0], 3.15, 48, INK, "BOLD"); self.on("f1", "merely", d=-.2); self.go(FadeIn(me), t=.3)
        self.on("f1", "worse", d=-.3); a2 = Arrow([WX[0] + 1.8, wy(1) + .3, 0], [WX[0] + 1.8, wy(1) - .9, 0], buff=0, stroke_width=10, color=WRONG, max_tip_length_to_length_ratio=.35); self.play(FadeOut(me), GrowArrow(a2), run_time=.35); self.play(W.to("k", 5.), run_time=self.left("f1", "changed", d=.2), rate_func=linear)
        # ---- for real
        self.until(self.T["g1"] - .15); Lz = Painted(leashes, a=0., n=0., lit=0.); self.add(Lz); self.play(*[FadeOut(m) for m in (W, lab, av, a2, BL)], Lz.to("a", 1.), run_time=.45); self.remove(W); hd = label("how firm should it be?", 0, 2.95, 60, INK, "BOLD"); self.go(FadeIn(hd), t=.3); self.play(Lz.to("n", 1.), run_time=1.6); ig = label("InstructGPT, graded by people", 0, 2.95, 54, INK, "BOLD"); self.on("g1", "team", d=-.1); self.go(FadeOut(hd), t=.2); self.go(FadeIn(ig), t=.3); src = source("Ouyang et al. 2022, appendix E.7"); self.go(FadeIn(src), t=.3)
        bs = VGroup(*[label(s, x, -2.15, 46, GOLD, "BOLD") for s, x in zip(("β = 0", "β = 0.01 to 0.02", "β = 2"), (-4.6, 0, 4.6))]); self.on("g1", "values", d=-.2); self.go(FadeIn(bs, lag_ratio=.2), t=.6); po = VGroup(*[label("poor", x, -2.95, 46, WRONG, "BOLD") for x in (-4.6, 4.6)]); self.on("g1", "both", d=.1); self.go(FadeIn(po[0]), t=.3); self.on("g1", "tight", d=-.1); self.go(FadeIn(po[1]), t=.3)
        self.on("g1", "best", d=-.2); be = label("best", 0, -2.95, 50, GOLD, "BOLD"); no = small("for their points and their long answers", -6.75, -3.74); self.play(Lz.to("lit", 1.), FadeIn(be), FadeIn(no), run_time=.5); self.finish(END)
