"""8.1, scene 7: the arrow across the cut, its shadow, adding it, and an idea that no arrow can hold. Nanda, Lee & Wattenberg 2023, Table 2."""
from kit import *

T = dict(a1=0.4, b1=9.9, c1=15.8, d1=29.6)
END = 38.5
MUSIC = [(0, .6), (9, .6), (15, .6), (29, .4)]
O = np.array([-5.6, -1.9]); U = np.array([1., 0.]); S = {}


def shadow(m, c, v):
    """The river's arrow and the shadow it casts along the direction."""
    for k in range(9): stroke(c, [(-7.1, -3.6 + .9 * k), (7.1, -3.6 + .9 * k)], .012, "#232B3C"); stroke(c, [(-7.2 + 1.8 * k, -4), (-7.2 + 1.8 * k, 4)], .012, "#232B3C")
    arrow(c, O, (6.6, O[1]), .10, GOLD, .9, .42, 1.); q = v["ang"] + .05 * np.sin(1.3 * m.time); L = 9.3 * v["riv"]; tip = O + L * np.array([np.cos(q), np.sin(q)]); foot = np.array([tip[0], O[1]])
    if v["riv"] > .02:
        glow(c, *(O + tip) / 2, 3.4, BLUE, .30); arrow(c, O, tip, .24, "#5C96F5", 1., .75, 1.)
        if v["sh"] > .01:
            for j in range(7): t = (j + .5) / 7; a = O + (tip - O) * t; dashed(c, a, (a[0], mix(a[1], O[1], v["sh"])), .03, WARM, .45)
            dashed(c, tip, mix(tip, foot, v["sh"]), .06, WARM, 1.); w = (foot[0] - O[0]) * v["sh"]; stroke(c, [O, O + U * w], .75, GOLD, .16 * v["sh"]); stroke(c, [O, O + U * w], .30, GOLD, v["sh"]); disc(c, O[0] + w, O[1], .22, "#FFFFFF", v["sh"])
    disc(c, *O, .16, INK)
def turned(m, c, v):
    water(m, c, -2.6, 7.6, bright=.8, seed=5); e = spot(-2.6, .05, 6.9, "E4"); board(c, -2.6, .05, 6.9, 8., inner=True, over=dict(E4=v["t"]), rim=dict(E4=1.)); f = v["in"]
    if f > 0: p = mix((6.7, .1), (5.6, .1), f); arrow(c, p, mix((4.0, .1), e + np.array([.46, 0]), f), .26, GOLD, min(1, 2 * f), .8, 1.); glow(c, *e, 2.2, GOLD, .7 * np.sin(np.pi * v["t"]))
BASE, FULL = -2.75, 5.4
def bars(m, c, v):
    stroke(c, [(-6.75, BASE), (6.75, BASE)], .04, EDGE)
    for x, k, col in ((-4.55, "p", INK), (0, "q", INK), (4.55, "r", GOLD)): column(c, x, BASE, 3.5, FULL * v[k] / 2.8, col)
    glow(c, 4.55, BASE + .2, 2.4, GOLD, .4 * min(1, v["r"] * 10))
NAMES = ["Paris", "past tense", "French", "plural", "animal", "code", "polite", "a question", "a name", "large"]; ANG = np.array([.30, .66, 1.27, 1.95, 2.48, 2.90, 3.62, 4.25, 5.10, 5.80]); LEN = np.array([5.3, 3.5, 2.9, 2.9, 3.5, 4.9, 4.9, 2.9, 2.9, 4.6])
STEPS = np.array([[2.4, 2.4], [1.7, -2.25], [2.0, 2.85], [1.5, -1.35], [2.1, 2.55], [1.7, -1.2]]); START = np.array([-5.7, -2.2]); PATH = np.vstack([START, START + np.cumsum(STEPS, 0)])
def fan(m, c, v):
    water(m, c, 0, 15, bright=.42, seed=6, scale=1.4); f = v["fan"] * (1 - clip(4 * v["sum"])) if v["sum"] else min(1, 3 * v["fan"])
    if f > .01:
        glow(c, 0, 0, 3.2, FOAM, .5 * f)
        for i in range(10):
            z = clip(v["fan"] * 3.2 - .24 * i); g = ANG[i] + .04 * np.sin(.7 * m.time + i); d = np.array([np.cos(g) * 1.02, np.sin(g)]) * LEN[i] * z; p = clip(np.sin(1.1 * m.time - .8 * i)); arrow(c, d * .10, d, .13, mix(rgb("#E9ECF2"), rgb(GOLD), p), f, .45, .5 + p); q = d * 1.0 + np.array([np.cos(g) * .95, .36 * np.sign(np.sin(g))]); w = S["w"][i][1]; q[0] = np.clip(q[0], -6.6 + w / 2, 6.6 - w / 2); stamp(c, S["w"][i], *q, f * clip(2 * z - 1))
    if v["sum"] > .01:
        for i in range(6): z = clip(v["sum"] * 6.5 - i); arrow(c, PATH[i], mix(PATH[i], PATH[i + 1], z), .15, "#E9ECF2", 1. * (z > 0), .5, .5); up = STEPS[i][1] > 0 or i == 5; stamp(c, S["w"][i], PATH[i + 1][0] + (.2 if i == 5 else 0), PATH[i + 1][1] + (.85 if i == 5 else .42 if up else -.46), z)
        z = clip(v["sum"] * 6.5 - 5.5); arrow(c, START, mix(START, PATH[-1], z), .28, GOLD, 1. * (z > 0), .85, 1.)
DAYS = np.array([(-5.75 + 1.9 * i, -2.3 + .78 * i) for i in range(7)])
def week(m, c, v):
    """The days along one arrow. A light runs from Monday (run 0) to Sunday (6) and past it (7), where the arrow ends and it's lost."""
    d = np.array([1.9, .78]) / np.hypot(1.9, .78); a, b = DAYS[0] - d * .4, DAYS[6] + d * 1.35; r = v["run"]; stroke(c, [a, mix(a, b, v["n"])], .55, GOLD, .13); arrow(c, a, mix(a, b, v["n"]), .17, GOLD, 1., .5)
    if v["far"] > .01: o = np.array([.48, -1.17]); q = (DAYS[0] + DAYS[6]) / 2 + o; arrow(c, q, mix(q, DAYS[0] + o + d * .2, v["far"]), .15, WRONG, 1., .55); arrow(c, q, mix(q, DAYS[6] + o - d * .2, v["far"]), .15, WRONG, 1., .55)
    for i in range(7):
        z = clip(v["n"] * 8 - i); near = clip(1.15 - abs(r - i) * 1.1) * (r > -.5); p = DAYS[i] + [0, .6 * (1 - z)]; glow(c, *p, 2.0, GOLD if near > .1 else "#5A6B96", (.35 + .6 * near) * z); k = 1 + .10 * near; box(c, *p, 1.80 * k, 1.36 * k, .2, NODE, z, mix(rgb(INK), rgb(GOLD), near), .06); stamp(c, S["d"][i], *p, z, k)
    if r > -.5:
        lost = clip(r - 6); p = mix(DAYS[0], DAYS[6], r / 6); t = m.time; hx = -.9 + 2.3 * np.sin(1.9 * t) + .3 * np.sin(5.3 * t); home = np.array([hx, .41 * hx + 2.25 + .18 * np.sin(4.1 * t)]); p = p if r <= 6 else mix(DAYS[6], home, lost); y = p + ([0, .98] if r <= 6 else np.array([0, .98]) * (1 - lost)); glow(c, *y, 1.5, GOLD, .9); disc(c, *y, .17, "#FFF9E0")
        if lost > .5: stamp(c, S["q"], y[0] + .5, y[1] + .45, 2 * lost - 1)

class Arrow_(VoiceScene):
    T, sid = T, "s07_arrow"
    def construct(self):
        C = Cloud(yaw=.7, my=1., gap=.75, glass=1.); tg = tag("illustration: how we picture it"); self.go(FadeIn(C), FadeIn(tg), t=.35); self.on("a1", "arrow", d=-.4); self.play(C.to("arr", 1.), C.to("yaw", .35), run_time=1.5); L1, L2 = plate("yours", -4.4, -3.0, 60, "#C9C8CE", "#8D8C92"), plate("mine", 4.4, -3.0, 60, GOLD, GOLD); self.go(FadeIn(L1), FadeIn(L2)); self.on("a1", "take", d=-.3)
        D = Painted(shadow, riv=0., ang=.68, sh=0.); w = [plate("mine", 5.9, -2.95, 48, GOLD, GOLD), plate("the river", -4.6, 2.6, 52, FOAM, BLUE)]; self.swap([C, L1, L2], [D, w[0]], t=.35); self.play(D.to("riv", 1.), D.to("ang", .60), FadeIn(w[1]), run_time=.7); self.on("a1", "shadow", d=-.2); a = plate("its shadow", -.6, -2.95, 48, GOLD, GOLD); self.play(D.to("sh", 1.), FadeIn(a), run_time=.7); self.play(D.to("ang", .34), run_time=self.left("b1", d=-.15))
        # ---- add it
        P = Painted(turned, t=0., **{"in": 0.}); pl = big("+", 4.6, 2.3, 260, GOLD); self.swap([D, a, tg, *w], [P, pl], t=.3); self.play(P.to("in", 1.), run_time=.6); self.play(P.to("t", 1.), run_time=.8); self.on("b1", "well", d=-.4); B = Painted(bars, p=0., q=0., r=0.); N = [label(s, x, -3.42, 40, INK, "BOLD") for s, x in (("left alone", -4.55), ("nudged", 0), ("arrow added", 4.55))]; hd = big("errors per board", 0, 3.35, 54, SOFT); so = source("Nanda, Lee & Wattenberg 2023"); so.shift(DOWN * .08); self.swap([P, pl], [B, hd, *N], t=.35); V = [big("2.7", -4.55, BASE + FULL * 2.7 / 2.8 - .75, 100, BG), big("0.12", 0, BASE + 1.05, 100), big("0.10", 4.55, BASE + 1.05, 100, GOLD)]
        self.play(B.to("p", 2.7), B.to("q", .12), B.to("r", .10), *[FadeIn(q) for q in V], FadeIn(so), run_time=.8); self.until(self.T["c1"] - .1)
        # ---- far beyond board games
        S["w"] = [sprite(s, 40) for s in NAMES]; F = Painted(fan, fan=0., sum=0.); tg = tag(); self.swap([B, hd, so, *N, *V], [F, tg], t=.45); self.play(F.to("fan", 1., rate_func=linear), run_time=5.4); self.on("c1", "linear", d=-.2); h = plate("linear representation hypothesis", 0, 0, 58, GOLD, GOLD); self.go(FadeIn(h)); self.on("c1", "suit", d=-.35); self.go(FadeOut(h), t=.2); self.play(F.to("sum", 1., rate_func=linear), run_time=2.4); self.until(self.T["d1"] - .1)
        # ---- days
        S["d"] = [sprite(s, 50) for s in ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")]; S["q"] = sprite("?", 90, GOLD); W = Painted(week, n=0., run=-1., far=0.); self.swap([F, tg], [W], t=.3); self.play(W.to("n", 1., rate_func=linear), run_time=1.7); self.on("d1", "put", d=-.1); W.set(run=0.); self.play(W.to("run", 6., rate_func=smooth), run_time=self.left("d1", "sunday", d=.05)); self.play(W.to("run", 7.), run_time=.7); self.on("d1", "furthest", d=-.1); self.play(W.to("far", 1.), run_time=.7); self.finish(END)
