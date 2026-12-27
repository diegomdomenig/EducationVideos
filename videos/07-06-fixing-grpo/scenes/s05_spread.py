"""7.6, scene 5: the other division. What the spread does to seven groups, and what two small studies say about it."""
from kit import *

T = dict(a1=0.5, b1=14.2, c1=32.6, d1=46.4)
END = 54.3
MUSIC = [(0, .35), (10, .5), (20, .4), (28, .55), (33, .35), (46, .3)]
XG = [-5.55 + 1.85 * i for i in range(7)]; PULL = [RULE["stretch"]["8"][i] for i in range(7)]


def seven(m, c, v):
    """Seven groups of eight with one to seven right answers. st: 0 plain distances, 1 divided by the spread. mid: the same for the even group alone. s: units for one point. hot1, hot7: the lone success, the lone slip. on: how many are there"""
    for i, x in enumerate(XG):
        k = clip01(v["on"] - i); st = v["mid"] if i == 3 else v["st"]; keep = 1 - .75 * max(v["hot1"] * (i != 0), v["hot7"] * (i != 6)) if v["hot1"] + v["hot7"] > .01 else 1
        group(c, x, -.05, i + 1, v["s"] * k, 1.45, st, k, v["a"] * k * keep, glow_=.7 * (v["hot1"] * (i == 0) + v["hot7"] * (i == 6)))


Z, PT = .7, 1.02      # where 'no difference' lies, and one point
def verdict(m, c, v):
    """With the division minus without it, in points. liu: only the direction is known here, hence the faded end. ge: three tests"""
    a = v["a"]
    for y in (1.46, -.05, -.77, -1.49): box(c, Z + 2.05, y, 7.5, .60, .08, "#1A1F2D", a, "#39415A", .03)
    dashed(c, (Z, 2.25), (Z, -3.0), .06, INK, .85 * a)
    if v["liu"] > .01:
        x = Z - .85 * v["liu"]; g = cairo.LinearGradient(Z, 0, x, 0); g.add_color_stop_rgba(0, *rgb(INK), .95 * a); g.add_color_stop_rgba(1, *rgb(INK), .25 * a); c.set_source(g); c.rectangle(x, 1.15, Z - x, .62); c.fill()
    for i, d in enumerate((2.1, 2.9, 4.2)):
        k = sm(0, 1, clip01(v["ge"] - i)); box(c, Z + d * PT * k / 2, -.05 - .72 * i, max(.02, d * PT * k), .56, .06, COIN, a * (k > 0)); k > .02 and glow(c, Z + d * PT * k, -.05 - .72 * i, .7, GOLD, .4 * a)
    if v["big"] > .01: rounded(c, Z + 2.95, -2.55, 5.9, .80, .12); ink(c, SOFT, v["big"] * a); c.set_line_width(.05); c.set_dash([.18, .14]); c.stroke(); c.set_dash([])


class Spread(VoiceScene):
    T, sid = T, "s05_spread"
    def construct(self):
        f = VGroup(plate("grade", 0, .5, 72, INK, EDGE), label("÷", 0, .22, 80, INK, "BOLD"), plate("spread", 0, .5, 72, GOLD, GOLD), label("÷", 0, .22, 80, INK, "BOLD"), plate("length", 0, .5, 72, REDDISH, WRONG)).arrange(RIGHT, buff=.32).move_to([0, .5, 0]); h = label("the push on each line", 0, 2.35, 60, INK, "BOLD"); self.play(FadeIn(h), LaggedStart(*[FadeIn(q, shift=UP * .2) for q in f], lag_ratio=.12), run_time=.8)
        self.on("a1", "more", d=0.); self.play(f[3].animate.shift(DOWN * 1.2).set_opacity(0), f[4].animate.shift(DOWN * 2.6).set_opacity(.25), run_time=.6); self.on("a1", "spread", d=-.2); self.go(f[:3].animate.move_to([0, .5, 0]), t=.5); self.go(swell(f[2], 1.12), t=.5); u = label("points or percent: the same grades", 0, -1.2, 50, SOFT, "BOLD"); self.on("a1", "units", d=-.2); self.go(FadeOut(f[4]), FadeIn(u), t=.4)
        # ---- seven groups
        self.on("a1", "watch", d=-.3); G = Painted(seven, live=False, a=1., st=0., mid=0., s=2.6, hot1=0., hot7=0., on=0.); self.add(G); tg = tag(); self.play(*[FadeOut(q) for q in (h, f[0], f[1], f[2], u)], FadeIn(tg), run_time=.35); N = VGroup(*[label(str(i + 1), x, -3.35, 54, COIN, "BOLD") for i, x in enumerate(XG)]); r = label("right answers out of 8", 1.2, -3.82, 32, SOFT); self.play(G.to("on", 7., rate_func=linear), LaggedStart(*[FadeIn(n) for n in N], lag_ratio=.2), FadeIn(r), run_time=1.2)
        P = VGroup(*[label(f"×{p:.1f}", x, 3.05, 44, INK, "BOLD") for i, (x, p) in enumerate(zip(XG, PULL))]); self.on("a1", "all", d=-.5); self.play(G.to("s", 1.06), run_time=.6); self.play(G.to("mid", 1.), run_time=.5); self.go(FadeIn(P[3]), t=.3); self.on("a1", "with", 1, d=-.1); self.play(G.to("st", 1.), run_time=.8); self.go(*[FadeIn(P[i]) for i in (0, 1, 2, 4, 5, 6)], t=.35)
        # ---- longer steps, and a tilt
        self.on("b1", "longer", d=-.3); st = plate("×2 for everybody: longer steps", 0, 3.18, 54, INK, GOLD); self.play(FadeOut(P), FadeIn(st), run_time=.4); self.on("b1", "turning", d=-.3); self.play(G.to("s", .5), run_time=1.0); self.on("b1", "left", d=-.2); Q = VGroup(*[label(f"×{p / 2:.1f}", x, 3.05, 44, GOLD if i in (0, 6) else INK, "BOLD") for i, (x, p) in enumerate(zip(XG, PULL))]); self.play(FadeOut(st), run_time=.25)
        self.play(G.to("s", 1.0), run_time=.5); self.on("b1", "tilt", d=-.1); self.play(LaggedStart(*[FadeIn(Q[i], shift=UP * .15) for i in (3, 2, 4, 1, 5, 0, 6)], lag_ratio=.15), run_time=.9); self.on("b1", "1", d=-.2); self.go(swell(Q[0], 1.35), swell(Q[6], 1.35), t=.7); self.on("b1", "evenly", d=-.2); self.go(swell(Q[3], 1.35), t=.6)
        a = plate("a rare success", 2.4, 2.2, 56, COIN, COIN); b = plate("a rare slip", -2.2, -1.9, 56, REDDISH, WRONG); self.on("b1", "rare", d=-.25); self.play(G.to("hot1", 1.), FadeIn(a), run_time=.45); self.on("b1", "but", d=-.1); self.play(G.to("hot1", 0.), FadeOut(a), run_time=.35); self.on("b1", "rare", 1, d=-.15); self.play(G.to("hot7", 1.), FadeIn(b), run_time=.45)
        # ---- two studies
        self.on("c1", d=-.2); V = Painted(verdict, live=False, a=0., liu=0., ge=0., big=0.); self.add(V); h = VGroup(label("better without", -2.1, 3.0, 44, SOFT, "BOLD"), label("better with ÷ spread", 3.75, 3.0, 44, COIN, "BOLD")); self.play(G.to("a", 0.), *[FadeOut(q) for q in (Q, N, r, b, tg)], V.to("a", 1.), FadeIn(h), run_time=.45); self.remove(G); q = label("a fault?", 3.6, -2.95, 64, GOLD, "BOLD"); l1 = typed(["Liu et al. 2025"], -6.5, 1.32, 38, .5, INK, "BOLD"); l2 = typed(["Ge et al. 2026"], -6.5, -.25, 38, .5, INK, "BOLD"); self.go(FadeIn(q, scale=.95), FadeIn(l1), FadeIn(l2), t=.35)
        self.on("c1", "lius", d=-.3); self.go(swell(l1, 1.1), t=.5); self.on("c1", "slightly", d=-.2); self.play(V.to("liu", 1.), run_time=.5); s = typed(["slightly"], 1.1, 1.32, 40, .5, SOFT, "BOLD"); self.go(FadeIn(s), t=.3)
        self.on("c1", "2026", d=0.); l3 = typed(["three tests"], -6.5, -.95, 38, .5, SOFT); self.play(FadeOut(q), swell(l2, 1.1), run_time=.5); self.on("c1", "same", d=-.2); sm_ = label("two small models of the same size", -1.2, -3.72, 34, SOFT); self.go(FadeIn(sm_), FadeIn(l3), t=.4)
        self.on("c1", "better", 1, d=-.1); D = VGroup(*[typed([f"+{d}"], Z + d * PT + .25, -.05 - .72 * i - .16, 40, .5, INK, "BOLD") for i, d in enumerate((2.1, 2.9, 4.2))]); self.play(V.to("ge", 3., rate_func=linear), LaggedStart(*[FadeIn(d) for d in D], lag_ratio=.6), run_time=1.3); self.on("c1", "points", d=-.1); pt = label("points", 5.6, -.22, 40, SOFT); self.go(FadeIn(pt), t=.3)
        self.on("d1", "open", d=-.1); l4 = typed(["the big labs"], -6.5, -2.72, 38, .5, INK, "BOLD"); self.go(FadeIn(l4), V.to("big", 1.), t=.4); self.on("d1", "i", d=-.1); w = label("no public test found", Z + 2.95, -2.7, 38, INK, "BOLD"); de = source("December 2026"); self.go(FadeIn(w), FadeIn(de), t=.4); self.on("d1", "big", d=-.1); self.go(swell(l4, 1.12), t=.6); self.finish(END)
