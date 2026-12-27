"""7.4, scene 8: what wasn't said, a second chart, and the price list."""
from kit import *

T = dict(a1=0.4, b1=14.7, c1=28.4, d1=46.4, e1=56.9)
END = 68.0
MUSIC = [(0, .35), (14, .3), (22, .15), (30, .45), (45, .6), (52, .7), (62, .4), (68, .55), (74, .3)]


class Hidden(Painted):
    """The ribbon of thought runs behind a dark pane; a short summary comes out. coins: rewards on their way in"""
    def __init__(self): super().__init__(Hidden.paint, z=-5, a=1., pane=0., out=0., coins=0.)
    def paint(self, c, v):
        a, t = v["a"], self.time; night(c, a); tape(c, -7.5, 7.5, .55, 1.25, a, t, .5, 2.4 * t, head=0.); p = v["pane"]
        if v["coins"] > .01:
            for i in range(9): f = (t * .30 + i / 9) % 1; x = -6 + 1.5 * i; y = 3.6 - 2.3 * f; o = a * v["coins"] * min(1, 6 * f, 6 * (1 - f)); glow(c, x, y, .6, GOLD, .35 * o); disc(c, x, y, .24, "#B98F38", o); disc(c, x, y + .02, .21, GOLD, o)
        if p > .01:
            h = 2.3 * p; box(c, 0, .55, 13.4, h, .18, "#0B0D13", .93 * a * min(1, 3 * p), SOFT, .04)
            for i in range(12): x = -6.4 + ((i * 1.17 + .25 * t) % 12.8); stroke(c, [(x, .55 - h * .36), (x + .55, .55 + h * .36)], .10, "#FFFFFF", .045 * a * p)
        if v["out"] > .01: tape(c, -1.6, -1.6 + 3.2 * v["out"], -2.15, .75, a, t, .32)


def tree(m, c, v):
    """The guess: a tree of thoughts, drawn as a sketch. on: the light of a machine beside it"""
    t, a = m.time, v["a"]; night(c, a); g = v["grow"]; lev = [[(-3.4, -2.7)]]
    for k, (n, y) in enumerate(((3, -1.0), (9, .75), (27, 2.45))): lev.append([(-3.4 + 5.9 * ((i + .5) / n - .5) + .05 * np.sin(1.3 * t + i), y) for i in range(n)])
    for k in range(3):
        f = clip01(g * 3 - k)
        for i, q in enumerate(lev[k + 1]): p = lev[k][i // 3]; f > .01 and dashed(c, [p, (mix(p[0], q[0], f), mix(p[1], q[1], f))], (.12, .08, .05)[k], INK, .75 * a, (.18, .12)); f > .95 and disc(c, *q, (.15, .11, .07)[k], INK, a)
    if v["mach"] > .01:
        o = a * v["mach"]; on = v["on"]; glow(c, 3.9, .3, 3.0, INK, .22 * on * o); box(c, 3.9, .3, 3.4, 4.4, .2, "#1E2433", o, SOFT if on > .5 else "#4A5064", .06)
        for i in range(8):
            for j in range(9): disc(c, 3.9 - 1.33 + .38 * i, -1.05 + .38 * j, .085, "#FFF6D8", o * (.06 + on * (.25 + .6 * np.sin(2.3 * t + 1.7 * i + 2.9 * j) ** 2)))


class Larger(Painted):
    """The old plan: a tower that grows and a pile of pages beside it; then two new things to scale"""
    def __init__(self): super().__init__(Larger.paint, z=-5, a=1., g=.35, new=0., room=0.)
    def paint(self, c, v):
        a, t, g = v["a"], self.time, v["g"]; night(c, a); m = v["room"]; w, h = (1.4 + 2.2 * g) * mix(1.55, 1, m), 1.3 + 3.2 * g; x = mix(-3.5, -4.4, m); px, pw = mix(1.0, -1.6, m), mix(5.0, 2.1, m); box(c, x, -2.5 + h / 2, w, h, .12, "#1E2433", a, SOFT, .05); nx, ny = int(w / .34), int(h / .34)
        [disc(c, x + (i - (nx - 1) / 2) * .34, -2.5 + h / 2 + (j - (ny - 1) / 2) * .34, .07, INK, a * (.25 + .6 * np.sin(2.1 * t + 1.7 * i + 2.3 * j) ** 2)) for i in range(nx) for j in range(ny)]; n = int(6 + 22 * g); [rect(c, px + .06 * np.sin(2.4 * k), -2.5 + .165 * k, pw, .12, TAPE, a) for k in range(n)]
        if v["new"] > .01: q = v["new"]; tape(c, 1.4, 1.4 + 5.1 * q, 1.0, .95, a, t, .34); [(glow(c, 1.9 + .85 * i, -1.6, .8, GOLD, .3 * a * q), disc(c, 1.9 + .85 * i, -1.6 + .10 * np.sin(3 * t + i), .34, "#B98F38", a * clip01(q * 7 - i)), disc(c, 1.9 + .85 * i, -1.57 + .10 * np.sin(3 * t + i), .30, GOLD, a * clip01(q * 7 - i))) for i in range(6)]


def lengths(m, c, v):
    """True lengths of thought under the opening chart"""
    a = v["a"]; tt = DATA["test"]["times_first_dot"]
    for k, q in enumerate(tt): f = clip01(v["go"] * 7 - k); f > .01 and tape(c, -6.3, -6.3 + 12.6 * q / tt[-1] * f, -.42 - .47 * k, .37, a, m.time, .16, head=.6)


class Price(VoiceScene):
    T = T
    def construct(self):
        H = Hidden(); src = source("OpenAI, September 2024"); hd = big("how did it learn to think?", 0, 3.0, 62); self.play(FadeIn(H), FadeIn(hd), FadeIn(src), run_time=.3); self.on("a1", 3.3); rl = plate("“large-scale reinforcement learning”", 0, -1.85, 46, GOLD, GOLD); self.play(H.to("coins", 1.), FadeOut(hd), FadeIn(rl), run_time=.5); self.on("a1", 7.6); self.play(H.to("pane", 1.), H.to("coins", 0.), FadeOut(rl), run_time=.7); hi = big("the thoughts: hidden", 0, .5, 64, SOFT); self.go(FadeIn(hi)); self.play(H.to("out", 1.), run_time=.7); su = big("only a summary", 0, -3.05, 50, SOFT); self.go(FadeIn(su)); self.on("a1", 11.7); ca = plate("“competitive advantage”", 0, 2.7, 66, GOLD, GOLD); self.go(FadeIn(ca))
        # ---- the guess, and what I found
        Q = Painted(tree, a=1., grow=0., mach=0., on=1.); g = tag("a guess, late 2024"); self.on("b1", 0, -.3); self.swap([H, hi, su, ca, src], [Q, g], .4); self.play(Q.to("grow", 1., rate_func=linear), run_time=2.0); th = big("tree search?", 3.4, 2.6, 66); self.go(FadeIn(th)); self.on("b1", 3.2); ne = plate("no public evidence found", 3.35, .6, 44); self.go(FadeIn(ne)); self.on("b1", 5.6); d = plate("December 2026", 3.9, 3.1, 44, GOLD, GOLD); self.play(FadeOut(th), FadeOut(ne), FadeIn(d), Q.to("mach", 1.), run_time=.5); o1 = big("o1", 1.0, -1.5, 100); self.go(FadeIn(o1)); self.on("b1", 8.4); self.play(Q.to("on", 0.), o1.animate.set_opacity(.45), run_time=.6); self.on("b1", 10.2); nr = plate("no recipe found", 3.7, -2.75, 54); self.go(FadeIn(nr))
        # ---- two more things to scale
        L = Larger(); self.on("c1", 0, -.3); self.swap([Q, g, d, o1, nr], [L], .4); b = big("a larger model, more to read", 0, 3.15, 64); self.on("c1", 1.2); self.play(FadeIn(b), run_time=.35); self.play(L.to("g", 1., rate_func=linear), run_time=self.left("c1", 6.1)); self.play(L.to("room", 1.), run_time=.8); self.on("c1", 7.1); n1 = big("thinking time", 3.9, 2.0, 50, INK); self.play(L.to("new", 1.), FadeIn(n1), run_time=1.0); self.on("c1", 8.8); n2 = big("reinforcement learning", 3.95, -.55, 36, GOLD); self.go(FadeIn(n2))
        C = Chart("train", n=0., marks=0.); sc = C.scores(); s2 = source("OpenAI 2024; ratios read off the marks"); ax = big("train-time compute", .3, -2.95, 46, SOFT); self.on("c1", 10.9); self.swap([L, b, n1, n2], [C, sc, s2, ax], .4); self.play(C.to("n", 8., rate_func=linear), run_time=1.3); self.on("c1", 13.0); self.play(FadeOut(ax), C.to("r", 6., rate_func=linear), run_time=1.1); tm = C.gains(42); self.add(tm); self.play(C.to("st", 6., rate_func=linear), run_time=1.1); f = lead("about 5 points per doubling, on average", 2.7, 40, GOLD, GOLD); self.go(FadeIn(f)); self.on("d1", 0, -.45)
        # ---- the price list
        K_ = Chart(marks=1., Z=.62, Y=-2.55, X=-4.3, link=1.); L2 = Painted(lengths, z=-4, a=1., go=0.); s3 = source("OpenAI 2024; ratios read off the marks"); self.swap([C, sc, tm, f, s2], [K_, L2, s3], .4); ch = plate("cheap at first", -3.9, 3.0, 46, INK); self.play(L2.to("go", .45, rate_func=linear), run_time=2.4); self.on("d1", 2.9); self.go(FadeIn(ch)); self.on("d1", 4.2); al = plate("then it doubles", -3.9, 1.9, 46, GOLD, GOLD); self.play(L2.to("go", 1., rate_func=linear), FadeIn(al), run_time=1.6); self.on("d1", 7.0); ez = plate("easy: right → wrong", -3.9, .8, 46, WRONG, WRONG); self.go(FadeIn(ez)); self.play(K_.to("lit", 6., rate_func=linear), run_time=2.0)
        # ---- another lab
        R = Painted(lambda m, c, v: (night(c), [(glow(c, -4.6 + 2.3 * k, .1, 1.7, "#FFFBEA", .16 * v["n"]), rect(c, -5.5 + 2.3 * k, -1.35 + .05 * np.sin(1.4 * m.time + k), 1.85, 2.6, TAPE, clip01(v["n"] * 5 - k)), [rect(c, -5.3 + 2.3 * k, .95 - .24 * q + .05 * np.sin(1.4 * m.time + k), 1.45 * (.6 + .4 * np.sin(3 * q + k) ** 2), .08, TILE2, clip01(v["n"] * 5 - k)) for q in range(9)]) for k in range(5)]), z=-5, n=0.); jan = plate("January 2025: a printed recipe", 0, 2.65, 54, INK); self.on("e1", 0, -.3); self.swap([K_, L2, s3, ch, al, ez], [R, jan], .4); self.play(R.to("n", 1., rate_func=linear), run_time=1.6); self.on("e1", 5.2); as_ = big("as complicated as people guessed?", 0, -2.4, 54, GOLD); self.go(FadeIn(as_)); self.until(self.T["e1"] + 8.3)
        nx = VGroup(label("Next", 0, 1.0, 40, SOFT), label("DeepSeek-R1", 0, -.4, 110, INK, "BOLD")).set_z_index(20); N_ = Painted(lambda m, c, v: (night(c), glow(c, 0, .2, 5.5, "#FFFBEA", .05 + .02 * np.sin(2 * m.time))), z=-5); self.swap([R, jan, as_], [N_, nx], .4); self.play(nx.animate.scale(1.06), rate_func=linear, run_time=1.9); self.finish(END)
