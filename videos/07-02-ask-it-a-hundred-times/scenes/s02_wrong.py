"""7.2, scene 2: three tries, step by step. Forty of them end in seven piles, and the right one only has to beat each rival. A hundred votes. Google's test."""
from kit import *

T = dict(a1=0.6, b1=10.5, c1=19.5, d1=27.5, d2=35.1, e1=40.5, f1=50.4)
END = 65.9
MUSIC = [(0, .4), (18, .5), (27, .2), (40, .4), (50, .6), (66, .4)]
XS = [-5.4, -1.2, 2.2]; HX = 5.55; YS = [1.9, -.45, -2.75]
CS, CY = .87, -1.27
def coins(c, t, k, a):
    """Every good pear turns into three coins, 327 in all."""
    if k < .01: return
    for n in range(126):
        i, j = divmod(n, 14); q = sm(0, 1, k * 1.7 - .7 * (n % 14 + 4 * (i % 3)) / 22)
        if n in BADSET or q < .02: continue
        X, Y = CS * ((i % 3 - 1) * 4.45 + (j % 7 - 3) * .56), CY + CS * ((1 - i // 3) * 1.92 + .30 - .80 * (j // 7)); box(c, X, Y + .02, .47, .62, .08, "#3A2E22", a * q)
        for h in range(3): y = Y - .15 + .15 * h * q + .015 * np.sin(2 * t + n); disc(c, X, y - .03, .19, "#A67C2C", a * q); disc(c, X, y, .19, GOLD, a * q); disc(c, X, y, .11, "#E8C355", a * q)
def legs(m, c, v):
    """Three tries on their way through the three steps."""
    if v["a"] < .01: return
    a = v["a"]
    for x in XS: g = cairo.LinearGradient(x - .9, 0, x + .9, 0); [g.add_color_stop_rgba(s, 1, 1, 1, o * a) for s, o in ((0, 0), (.5, .07), (1, 0))]; c.set_source(g); c.rectangle(x - .9, -3.9, 1.8, 6.9); c.fill()
    if v["pic"] > .01:
        q = a * v["pic"]; c.save(); c.rectangle(-8, -3.95, 16, 5.3); c.clip(); crates(c, m.time, 9., v["rot"], v["drop"], 0., CY, CS, q); coins(c, m.time, v["coin"], q); c.restore()
    for k, y in enumerate(YS):
        u = v[f"p{k}"]
        if u < .005: continue
        P = [V2(-7.4, YS[0] if k else y), V2(XS[0], YS[0] if k else y)]; P = P + ([V2(XS[1], y), V2(XS[2], y)] if k != 1 else [V2(XS[1], y - .0), V2(XS[2], y)]) + [V2(HX - .75, y)]; L = np.linspace(0, 4, 160); Q = []
        for s in L: i = min(3, int(s)); f = s - i; e = f * f * (3 - 2 * f); Q.append(V2(P[i][0] + (P[i + 1][0] - P[i][0]) * f, P[i][1] + (P[i + 1][1] - P[i][1]) * e))
        n = max(2, int(u / 4 * 160)); stroke(c, Q[:n], .26, INK, .12 * a); stroke(c, Q[:n], .085, INK, a); x, y_ = Q[n - 1]
        if u < 3.99: glow(c, x, y_, .8, GOLD, .8 * a); disc(c, x, y_, .16, "#FFFBEA", a)
END_Y = [2.45, 1.25, .35, -.55, -1.45, -2.35, -3.25]; r1 = np.random.default_rng(11); FAN = []
for i in range(40):
    k = KP[i]; s = r1.uniform(-1, 1); FAN.append((k, [(-7.3, .1 + .4 * s), (-4.2, .6 + 1.9 * r1.uniform(-1, 1)), (-1.2 if k == 0 else r1.uniform(-2.2, .6), 1.6 + r1.uniform(-1, 1) if k == 0 else mixed(.9, END_Y[k], .45) + r1.uniform(-.7, .7)), (2.0, mixed(1.9 if k == 0 else .4, END_Y[k], .8) + .25 * r1.uniform(-1, 1)), (4.2, END_Y[k] + .07 * r1.uniform(-1, 1)), (5.3, END_Y[k])]))
CURVE = [(k, PchipInterpolator([p[0] for p in P], [p[1] for p in P])) for k, P in FAN]
def fan(m, c, v):
    for i, (k, f) in enumerate(CURVE):
        hi = -7.3 + 12.6 * float(np.clip(v["go"] * 1.6 - .6 * ((i * 17) % 40) / 40, 0, 1))
        if hi < -7.1: continue
        X = np.linspace(-7.3, hi, 70); col = mixed(rgb("#D5D9E4"), rgb(GOLD) if k == 0 else rgb("#D9465A"), v["tint"]); al = v["a"] * (.55 if k else .55 + .35 * v["tint"]); stroke(c, [(x, f(x)) for x in X], .035 + .02 * v["tint"] * (k == 0), col, al)
        if hi < 5.29: disc(c, hi, f(hi), .10, "#FFFBEA", v["a"])
PX = [-5.7 + 1.9 * k for k in range(7)]; PH, PY = .305, -2.75
def marks(m, c, v):
    if v["half"] > .01: y = PY + PH * 20; dashed(c, [(-6.7, y), (-6.7 + 13.4 * v["half"], y)], .05, SOFT, v["a"])
    if v["rival"] > .01: y = PY + PH * 5; dashed(c, [(-3.0, y + .06), (-3.0 + 9.1 * v["rival"], y + .06)], .05, REDDISH, v["a"])
    if v["beat"] > .01: arrow(c, (-4.35, PY + PH * 5.2), (-4.35, PY + PH * (5.2 + 10.6 * v["beat"])), .12, GOLD, v["a"], .4)
LIT = np.random.default_rng(6).permutation(100)
def test(m, c, v):
    """A hundred school problems. 56.5 of them lit, then 74.4."""
    for i in range(100):
        k = int(LIT[i]); X, Y = -5.85 + (i % 10) * 1.3, 2.95 - (i // 10) * .60; n0, n1 = 56.5 * v["one"], 56.5 + 17.9 * v["vote"]; first = float(np.clip(n0 - k, 0, 1)); more = float(np.clip(n1 - max(k, 56.5) if k > 56 else (n1 - 56.5) * (k == 56), 0, 1)) * (k >= 56); more = min(more, 1 - first) if k == 56 else more
        box(c, X, Y, 1.18, .52, .07, "#1D2230", v["a"], EDGE, .02); stroke(c, [(X - .3, Y + .08), (X + .3, Y + .08)], .035, "#4A5268", v["a"]); stroke(c, [(X - .3, Y - .08), (X + .1, Y - .08)], .035, "#4A5268", v["a"])
        for q, col, x0 in ((first, INK, 0.), (more, GOLD, first if k == 56 else 0.)):
            if q > .01: c.save(); rounded(c, X, Y, 1.18, .52, .07); c.clip(); rect(c, X - .59 + 1.18 * x0, Y - .26, 1.18 * q if k == 56 else 1.18, .52, col, v["a"] * (1 if k == 56 else q)); c.restore()


class Wrong(VoiceScene):
    T, sid = T, "s02_wrong"
    def construct(self):
        tg = tag(); L = Painted(legs, z=0, a=0., p0=0., p1=0., p2=0., pic=1., rot=0., drop=0., coin=0.); self.add(L, tg); hd = VGroup(*[label(s, x, 3.15, 56, INK, "BOLD") for s, x in (("9 × 14", XS[0]), ("− 17", XS[1]), ("× 3", XS[2]))]); self.play(L.to("a", 1.), FadeIn(hd), run_time=.5)
        def num(s, x, y, col=INK): return label(s, x, y + .28, 48, col, "BOLD").set_z_index(6)
        E = Slips(["327", "378", "357"], [1, 0, 0], [[HX, 5.4, 1.6, .9, 0]] * 3, z=4); self.add(E); at = [[HX, y, 1.9, 1.05, 0] for y in YS]
        self.on("a1", "works", d=-.3); self.play(L.to("p0", 1., rate_func=linear), run_time=self.left("a1", "126", d=.1)); n = [num("126", XS[0], YS[0])]; self.go(FadeIn(n[0]), t=.3); self.on("a1", "pairs", d=.1); self.play(L.to("rot", 1., rate_func=linear), run_time=1.3); self.on("a1", "takes", d=-.1); self.play(L.to("p0", 2., rate_func=linear), L.to("drop", 1., rate_func=linear), run_time=self.left("a1", "17", d=.45)); n += [num("109", XS[1], YS[0])]; self.go(FadeIn(n[-1]), t=.3); self.on("a1", "multiplies", d=-.1); self.play(L.to("p0", 3., rate_func=linear), L.to("coin", .55, rate_func=linear), run_time=self.left("a1", "3", d=.1)); self.play(L.to("p0", 4., rate_func=linear), L.to("coin", 1., rate_func=linear), run_time=.6); self.play(E.move([at[0], E.p[1], E.p[2]], "fall"), run_time=.6)
        self.on("b1", d=0.); self.play(L.to("p1", 2., rate_func=linear), L.to("pic", 0.), run_time=1.1); f = plate("bad pears forgotten", XS[1] + 2.5, YS[1] - .68, 34, REDDISH, WRONG); self.play(L.to("p1", 4., rate_func=linear), FadeIn(f), run_time=1.); self.on("b1", "378", d=-.2); self.play(E.move([at[0], at[1], E.q[2]], "fall"), run_time=.5); self.on("b1", "while", d=-.1); self.play(L.to("p2", 2., rate_func=linear), run_time=1.2)
        n += [num("119", XS[1], YS[2], REDDISH)]; f2 = plate("10 too many", XS[2] + .3, YS[2] + .62, 34, REDDISH, WRONG); self.go(FadeIn(n[-1]), t=.3); self.on("b1", "10", d=-.2); self.go(FadeIn(f2), t=.3); self.play(L.to("p2", 4., rate_func=linear), run_time=.8); self.play(E.move(at, "fall"), run_time=.5); self.on("c1", d=-.25)
        F = Painted(fan, z=0, a=1., go=0., tint=0.); self.add(F); self.play(*[FadeOut(m) for m in (L, E, hd, *n, f, f2)], F.to("go", .12, rate_func=linear), run_time=.4); self.remove(L, E); self.play(F.to("go", 1., rate_func=linear), run_time=self.left("c1", "different", d=0.)); ends = VGroup(*[label(s, 6.15, y - .17, 48 if k else 56, INK, "BOLD") for k, (s, y) in enumerate(zip(PEARS, END_Y))]); self.play(LaggedStart(*[FadeIn(e) for e in ends[1:]], lag_ratio=.12), run_time=.8); self.on("c1", "every", d=-.1); self.play(F.to("tint", 1.), FadeIn(ends[0]), run_time=1.); self.on("d1", d=-.55)
        S = Slips(NP, GP, [[*(5.3, END_Y[k]), 1.72, .31, 0] for k in KP], z=2, turn=0.); goal = stack(KP, PX, PY, 1.72, PH); self.add(S); self.play(FadeOut(F), FadeOut(ends), S.move(goal, "arc", np.arange(40) / 40 * 1.2), run_time=1.3); self.remove(F); lab = VGroup(*[label(s, x, PY - .62, 46, INK, "BOLD") for s, x in zip(PEARS, PX)]); self.go(FadeIn(lab), t=.3)
        M = Painted(marks, z=3, a=1., half=0., rival=0., beat=0.); self.add(M); w = label("24 wrong", 2.0, 1.6, 84, REDDISH, "BOLD"); self.on("d1", "wrong", d=-.2); self.play(S.to("turn", 1.), FadeIn(w), run_time=.5); self.on("d1", "tallest", d=-.1); five = label("5", 6.5, PY + PH * 5 - .14, 56, REDDISH, "BOLD"); self.play(M.to("rival", 1.), FadeIn(five), run_time=.7); self.on("d2", "half", d=-.4); hl = label("half of 40", 5.4, PY + PH * 20 + -.52, 40, SOFT); self.play(M.to("half", 1.), FadeOut(w), FadeIn(hl), run_time=.7); self.on("d2", "beat", d=-.3); b = label("16", -5.7, PY + PH * 16 + .16, 60, GOLD, "BOLD"); self.play(M.to("beat", 1.), FadeIn(b), run_time=.8); self.on("e1", d=-.1)
        D = VOTES["pears"]; W = Painted(lambda m, c, v: wall(c, D["wall"], D["won"], v["grow"], v["tint"], 0, .12, a=v["a"]), z=0, a=0., grow=0., tint=0.); self.add(W); self.until(self.t("e1", "odds", d=-.6)); self.play(*[FadeOut(m) for m in (S, M, lab, five, hl, b)], W.to("a", 1.), run_time=.5); self.remove(S, M); self.play(W.to("grow", 1., rate_func=linear), run_time=self.left("e1", "100", d=-.1)); self.play(W.to("tint", 1., rate_func=linear), run_time=1.6); self.on("f1", d=-.3)
        src = source("Wang et al. 2022, Figure 1 and Table 2"); Q = paper(["Janet’s ducks lay 16 eggs per day.", "She eats three for breakfast every morning", "and bakes muffins for her friends every day", "with four. She sells the remainder", "for $2 per egg. How much does", "she make every day?"], -1.6, .4, 33, z=4); R = Painted(test, z=0, a=0., one=0., vote=0.); self.add(R); self.play(FadeOut(W), FadeOut(tg), FadeIn(Q[0]), FadeIn(src), run_time=.5); self.remove(W)
        self.play(LaggedStart(*[FadeIn(l) for l in Q[1]], lag_ratio=.6), run_time=3.2); self.add(Q)
        def card(s, y, col, edge): t = label(s, 4.95, y - .23, 62, col, "BOLD"); return VGroup(RoundedRectangle(width=2.2, height=1.1, corner_radius=.12, stroke_color=edge, stroke_width=6, fill_color=CARD, fill_opacity=1).move_to([4.95, y, 0]), t).set_z_index(6)
        self.on("f1", "single", d=-.2); one = card("$14", .5, "#C22F44", WRONG); self.go(FadeIn(one, shift=DOWN * .5), t=.35); self.on("f1", "little", d=-.4); self.play(FadeOut(Q), FadeOut(one), R.to("a", 1.), run_time=.4); self.play(R.to("one", 1.), run_time=1.1); k1 = label("56.5%", -3.6, -3.55, 62, INK, "BOLD"); self.go(FadeIn(k1), t=.3)
        self.on("f1", "40", d=-.3); rain = Slips(["18", "26", "18", "14", "18"] * 8, [1, 0, 1, 0, 1] * 8, ABOVE40, z=3); self.add(rain); self.play(rain.move(ABOVE40 + np.array([0, -16, 0, 0, 0]), "slide", np.random.default_rng(2).uniform(0, .8, 40), rate_func=linear), R.to("vote", 1., rate_func=rate_functions.ease_in_cubic), run_time=self.left("f1", "74", d=-.1)); k2 = label("74.4%", -.6, -3.55, 62, GOLD, "BOLD"); self.go(FadeIn(k2, scale=1.1), t=.3); self.finish(END)
ABOVE40 = grid(40, 8, 1.62, 1.18, 1.2, .7, y=8.)
