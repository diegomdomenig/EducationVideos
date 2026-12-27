"""9.2, scene 9: what the curve doesn't tell you."""
from kit import *

T = dict(a1=0.5, a2=5.5, b1=19.9, b2=28.8, c1=32.5, c2=42.9, d1=50.9, e1=60.4, e2=71.9)
END = 77.2
MUSIC = [(0, .3), (18, .5), (26, .3), (39, .1), (43, .8), (52, .4), (63, .3)]
P3 = places(DEAD3, KIND); BX, BY, BW, BH = -5.4, -2.55, 11.3, 5.0
def axes(c, a, x=BX, y=BY, w=BW, h=BH): stroke(c, [(x, y + h + .2), (x, y), (x + w + .3, y)], .05, SOFT, a)
def curve(m, c, v):
    """Success against the length of the task: a sketch. lift: how far the tail rises above the constant-risk curve."""
    a = v["a"]; axes(c, a); u = np.linspace(0, 1, 90); f = np.exp(-3.4 * u); g = np.exp(-1.0 * (3.4 * u) ** .62) if True else f; k = v["lift"]; h = f + (g - f) * k; n = max(2, int(90 * v["draw"])); q = lambda z: [(BX + BW * i, BY + BH * j) for i, j in zip(u[:n], z[:n])]
    k > .01 and dashed(c, q(f), .06, SOFT, .9 * a * min(1, 3 * k), (.2, .16)); col = blend(INK, GOLD, k); stroke(c, q(h), .30, col, .14 * a); stroke(c, q(h), .10, col, a); glow(c, *q(h)[-1], .5, WARM, .8 * a * (v["draw"] < .999)); z = q(h); w = z[int(((.16 * m.time) % 1) * (len(z) - 1))]; glow(c, *w, .55, WARM, .9 * a); disc(c, *w, .085, "#FFFFFF", a)
def mixed(m, c, v):
    a = v["a"]; strands(m, c, v, DEAD3, kind=KIND, place=P3, deep=v["deep"]); n = v["n"]; e, h = int((DEAD3[KIND == 0] > n).sum()), int((DEAD3[KIND == 1] > n).sum()); write(c, str(e), 5.3, 2.05, 1.1, INK, a); write(c, str(h), 5.3, -1.15, 1.1, INK, a)
    if v["line"] > .01:
        gap = 10.15 / 99; L = [(-6.55 + gap * ((50 * .995 ** k + 50 * .95 ** k) - .5) + .05, 3.05 - 6.1 * k / 100) for k in np.linspace(0, 100 * v["line"], 90)]; stroke(c, L, .32, GOLD, .20 * a); stroke(c, L, .10, GOLD, a)
def three(m, c, v):
    """Three kinds of risk, and the curve that each of them leaves behind when tasks differ. join: the curves lie on top of each other."""
    a, j = v["a"], v["join"]; u = np.linspace(0, 1, 60); H = [.95 - .75 * u, 0 * u + .5, .12 + .80 * u]
    for k in range(3):
        x = -4.6 + 4.6 * k; o = a * clip01(v["in_"] * 3 - k); T_ = o * v["top"]; axes(c, T_, x - 1.95, .45, 3.7, 1.9); stroke(c, [(x - 1.95 + 3.7 * s, .45 + 1.8 * t) for s, t in zip(u, H[k])], .13, INK, T_)
        X = mix(x, -2.1, sm(0, 1, j)); w = mix(3.7, 8.4, sm(0, 1, j)); axes(c, o, X - w / 2 - .1, -3.1, w, 2.5); q = 1 / (1 + (6 * u) ** .8); stroke(c, [(X - w / 2 - .1 + w * s, -3.1 + 2.4 * t) for s, t in zip(u, q)], .36, GOLD, .14 * o); stroke(c, [(X - w / 2 - .1 + w * s, -3.1 + 2.4 * t) for s, t in zip(u, q)], .14, GOLD, o); z = ((.2 * m.time + .1 * k * (1 - j)) % 1); s = z; Q = 1 / (1 + (6 * s) ** .8); glow(c, X - w / 2 - .1 + w * s, -3.1 + 2.4 * Q, .6, WARM, .8 * o); disc(c, X - w / 2 - .1 + w * s, -3.1 + 2.4 * Q, .09, "#FFFFFF", o)


class Mix(VoiceScene):
    T, sid = T, "s09_mix"
    def construct(self):
        C = Painted(curve, a=1., draw=.02, lift=0.); xl = label("how long the task takes a person", .25, -3.17, 42, SOFT); yl = label("tasks solved", -3.75, 2.95, 42, SOFT); sk = tag("sketch"); q = VGroup(big("Does the risk change", 2.6, 1.75, 68, GOLD), big("on the way?", 2.6, .6, 68, GOLD)); self.add(C); self.play(FadeIn(C), FadeIn(xl), FadeIn(yl), FadeIn(sk), C.to("draw", 1., rate_func=linear), run_time=1.5); self.on("a1", "or", d=-.3); self.go(FadeIn(q)); self.on("a2", d=-.1); self.play(FadeOut(q), run_time=.25); src = source("Ord 2025"); self.go(FadeIn(src)); self.on("a2", "success", d=-.2); C.set(draw=.02); self.play(C.to("draw", 1., rate_func=linear), run_time=2.6); self.on("a2", "risk", d=-.4); p1 = plate("the same risk every minute?", 2.0, 1.7, 46); self.go(FadeIn(p1)); self.on("a2", "sign", d=-.2); p2 = plate("not very good at recovering", 2.0, .35, 46, "#FFB3BB"); self.go(FadeIn(p2))
        # ---- he changes his mind
        self.on("b1", d=-.2); self.play(FadeOut(p1), FadeOut(p2), FadeOut(src), run_time=.25); src = source("Hamilton 2026; Ord, 4 February 2026"); self.go(FadeIn(src), t=.3); self.on("b1", "again", d=-.6); self.play(C.to("lift", 1.), run_time=1.4); self.on("b1", "seemed", d=-.3); L = ["“their hazard rates", "systematically decline as", "the task goes on”"]; pg = sheet(7.4, 3.0).move_to([2.35, 1.75, 0]).set_z_index(9); tx = typed(L, -.95, 2.45, 41, .84, PENCIL, "SEMIBOLD").set_z_index(11); self.play(FadeIn(pg), FadeIn(tx), run_time=.35); hl = highlight(part(tx[1], "systematicallydeclineas", "decline"), "#F2C94C", .85).set_z_index(10); self.play(swipe(hl), run_time=.5); self.on("b2", "but", d=-.2); ct = plate("but there's a catch", 3.3, -.55, 44, GOLD); self.go(FadeIn(ct))
        # ---- easy and hard
        self.on("c1", d=-.2); self.play(*[FadeOut(z) for z in (C, xl, yl, sk, src, pg, tx, hl, ct)], run_time=.3); self.remove(C); S = Painted(mixed, a=1., n=.3, sort=0., line=0., deep=2.2); il = tag(); e1, e2 = label("easy", 5.3, .88, 46), label("1 in 200 lost", 5.3, .32, 34, SOFT); h1, h2 = label("hard", 5.3, -2.32, 46), label("1 in 20 lost", 5.3, -2.88, 34, SOFT); self.add(S); self.play(FadeIn(S), FadeIn(il), S.to("n", .9), run_time=.6); self.on("c1", "easy", d=-.2); self.go(FadeIn(e1)); self.on("c1", "hard", d=-.2); self.go(FadeIn(h1)); self.on("c1", "200", d=-.2); self.go(FadeIn(e2)); self.play(S.to("n", 2.), run_time=1.0); self.on("c1", "20", d=-.2); self.go(FadeIn(h2)); self.play(S.to("n", 5.), S.to("deep", 5.4), run_time=1.5)
        self.on("c2", d=-.1); q = plate("What will the curve look like?", -1.25, -2.0, 46, GOLD); self.go(FadeIn(q)); self.until(self.T["c2"] + 3.6); self.play(FadeOut(q), run_time=.3); self.play(S.to("n", 100., rate_func=linear), S.to("deep", 100., rate_func=linear), run_time=self.T["d1"] - self.renderer.time - 1.5); self.play(S.to("sort", 1.), run_time=1.1); self.on("d1", d=-.1); self.play(S.to("line", 1., rate_func=linear), run_time=2.0); self.on("d1", "nobody", d=-.2); nb = plate("nobody got better", 1.2, -1.5, 40, GOLD); self.go(FadeIn(nb)); self.on("d1", "early", d=-.3); hd = plate("the hard ones went early", 1.45, -.25, 31); self.go(FadeIn(hd))
        # ---- three risks, one curve
        self.on("e1", d=-.25); self.play(*[FadeOut(z) for z in (S, il, e1, e2, h1, h2, nb, hd)], run_time=.3); self.remove(S); K = Painted(three, a=1., in_=0., join=0., top=1.); self.add(K); src = source("Ord 2025, footnote 1; Zhao 2026, preprint"); sk = tag("sketch"); hs = VGroup(*[label(s, -4.6 + 4.6 * k, 2.85, 50, INK, "BOLD") for k, s in enumerate(("risk falls", "risk stays", "risk grows"))]); self.play(K.to("in_", 1., rate_func=linear), FadeIn(hs), FadeIn(src), FadeIn(sk), run_time=2.0); self.on("e1", "this", 1, d=-.3); self.play(K.to("join", 1.), run_time=1.5); one = label("the same curve", 4.55, -1.75, 44, GOLD, "BOLD"); self.on("e1", "apart", d=-.4); self.go(FadeIn(one)); self.on("e1", "growing", d=-.2); self.play(hs[2].animate.set_color("#FFB3BB").scale(1.08), run_time=.4)
        self.on("e2", d=-.2); self.play(FadeOut(hs), FadeOut(one), K.to("top", 0.), run_time=.25); a1 = big("Agents can recover.", 0, 2.5, 96); a2 = big("Do they get steadier? Still open.", 0, .9, 70, GOLD); self.go(FadeIn(a1), t=.35); self.on("e2", "whether", d=-.2); self.go(FadeIn(a2)); self.finish(END)
