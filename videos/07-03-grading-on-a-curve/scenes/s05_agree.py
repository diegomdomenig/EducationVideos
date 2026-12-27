"""7.3, scene 5: every group there could be, the two silent ends, and a win by luck."""
from kit import *

T = dict(a1=0.4, b1=13.9, c1=31.6)
END = 42.9
MUSIC = [(0, .5), (12, .7), (16, .3), (22, .4), (28, .7), (33, .35), (42, .3)]
SX, SY, UU = (lambda k, e=0.: (k - 4) * float(mix(1.9, 1.47, e))), .75, .8      # the seven have the whole width until the two ends come
UP_, DN_ = [f"{((8 - k) / k) ** .5:.2f}" for k in range(1, 8)], [f"{(k / (8 - k)) ** .5:.2f}" for k in range(1, 8)]


def line_up(m, c, v):
    """All groups of eight, from none right to eight right. n: how many of the seven in the middle stand. hg, hr: light on the wins and the misses. e: the two ends. q: their frame has closed."""
    a = v["a"]; e = v["e"]; gx = mix(.205, .16, e); w = .93 * gx
    for k in range(9):
        x0 = SX(k, e); end = k in (0, 8); s = v["e"] if end else clip01(v["n"] - k + 1); o = a * s * (1 if end else 1 - .75 * v["dim"])
        if o < .01: continue
        for i in range(8):
            x = x0 + (i - 3.5) * gx; good = i < k
            if end: disc(c, x, SY, .075, COIN if good else BAD, o * (1 - .55 * v["q"])); continue
            g = ((8 - k) / k) ** .5 if good else -(k / (8 - k)) ** .5; h = v["hr"] if good else v["hg"]; good and i == 0 and glow(c, x0, SY + g * UU * s, .9, COIN, .5 * v["hg"] * o); spike(c, x, SY, w, g * UU * s, COIN if good else BAD, o * (1 - .72 * h))
        if end:
            H = mix(1.5, .02, v["q"]); ink(c, COIN, o); c.set_line_width(.07); rounded(c, x0, SY, 1.38, max(.03, H), min(.08, H / 2)); c.stroke(); glow(c, x0, SY, 1.6, COIN, .35 * o * (1 - v["q"]))
    wavy(c, SX(1, e) - .92, SX(1, e) - .92 + (1.84 - 2 * SX(1, e)) * min(1, v["n"] / 7), SY, m.time, a * (1 - .5 * v["dim"]))


RND = np.random.default_rng(68).uniform(size=(16, 8))
def wall(m, c, v):
    """Left: the tree with chance p for the right answer. Right: sixteen groups of eight. A group in which all agree goes dark."""
    a, p = v["a"], v["p"]; glow(c, -3.95, .2, 3.2, COIN, .25 * p * a); mini(c, -3.95, -2.75, .40, 1.0, only(p), a)
    for g in range(16):
        n = clip01(v["n"] - g); x, y = .85 + 1.72 * (g % 4), 1.72 - 1.42 * (g // 4); R = RND[g] < p; live = 0 < R.sum() < 8; o = a * n
        if o < .01: continue
        if live: glow(c, x, y, 1.3, COIN, (.30 + .08 * np.sin(3 * m.time + g)) * o)
        box(c, x, y, 1.52, 1.14, .12, NODE, o * (1 if live else .5), COIN if live else EDGE, .06 if live else .03)
        for i in range(8): disc(c, x + (i % 4 - 1.5) * .33, y + (.25 if i < 4 else -.25), .115, COIN if R[i] else BAD, o * (1 if live else .38))


def lucky(m, c, v):
    """The checker says right to a lucky win, the push is as large as it gets, and the checker leaks."""
    a = v["a"]; calculator(c, .75, .35, 4.3, v["lamp"], a); h = 4.6 * v["push"]; glow(c, 4.6, -2.1 + h, 1.7, COIN, .4 * a * v["push"]); spike(c, 4.6, -2.1, 1.1, h, COIN, a)
    if v["leak"] > .01:
        for j, (x, s) in enumerate(((-.55, .0), (.15, .37), (.95, .71), (1.75, .2), (2.05, .55))):
            o = clip01(v["leak"] * 5 - j) * a
            for z in range(3): f = (.55 * m.time + s + z / 3) % 1; ball(c, x, -1.85 - 1.7 * f * f, .10, COIN, o * (1 - f))


def strict(m, c, v):
    """The strict calculator and two answers. ok, no: the lamp turns gold or red."""
    a = v["a"]; x, y, h = -3.6, 0, 7.2; calculator(c, x, y, h, v["ok"], a); ly = y + .27 * h; n = v["no"]
    if n > .01: glow(c, x, ly, .42 * h, BAD, .95 * n * a); disc(c, x, ly, .105 * h, BAD, n * a)
    for s, (q, r) in enumerate(((v["i0"], v["ok"]), (v["i1"], n))):
        X, Y, o = mix((7.5, 1.85 - 3.7 * s), (3.1, 1.85 - 3.7 * s), q)[0], 1.85 - 3.7 * s, a * q; r > .01 and glow(c, X, Y, 3.2, BAD if s else COIN, .35 * r * o); box(c, X, Y, 6.0, 3.1, .2, NODE, o, "#%02x%02x%02x" % tuple((255 * mix(rgb(EDGE), rgb(BAD if s else COIN), r)).astype(int)), .08)
        r > .01 and (cross(c, X + 1.7, Y, .5, r * o, .16) if s else tick(c, X + 1.7, Y, .55, r * o, .17, COIN))


class Agree(VoiceScene):
    T, sid = T, "s05_agree"
    def construct(self):
        K = Painted(strict, a=1., ok=0., no=0., i0=0., i1=0.); self.play(FadeIn(K), run_time=.4); L, W = num("22", 2.2, 1.33, 150), num("26", 2.2, -2.37, 150); self.on("a1", "strict", d=-.2); self.play(K.to("i0", 1.), FadeIn(L, shift=LEFT * 1.5), run_time=.45); self.play(K.to("i1", 1.), FadeIn(W, shift=LEFT * 1.5), run_time=.45); self.on("a1", "right", d=-.2); self.play(K.to("ok", 1.), L.animate.set_color(COIN), run_time=.25); self.on("a1", "wrong", d=-.15); self.play(K.to("ok", .0), K.to("no", 1.), W.animate.set_color(BAD), run_time=.25)
        self.on("a1", "line", d=-.2); M = Painted(line_up, a=1., n=0., hg=0., hr=0., e=0., q=0., dim=0.); self.add(M); self.on("a1", "up", d=0.); self.play(K.to("a", 0.), FadeOut(L), FadeOut(W), run_time=.3); self.remove(K); cs = [num(str(k), SX(k, 1. if k in (0, 8) else 0.), -2.85, 70, SOFT) for k in range(9)]; cw = num("right answers out of eight", 0, -3.65, 52, SOFT); self.play(FadeIn(cw), *[FadeIn(q) for q in cs[1:8]], run_time=.35); self.play(M.to("n", 1.), run_time=.35); self.on("a1", "one", d=-.1)
        up = [num("+" + s, SX(k), SY + UU * float(s) + .12, 43, COIN) for k, s in zip(range(1, 8), UP_)]; dn = [num("−" + s, SX(k), SY - UU * float(s) - .48, 43, BAD) for k, s in zip(range(1, 8), DN_)]
        self.play(M.to("n", 7., rate_func=linear), LaggedStart(*[FadeIn(VGroup(u, d)) for u, d in zip(up, dn)], lag_ratio=.6), run_time=1.6)
        self.on("a1", "rarer", d=-.2); self.play(M.to("hg", 1.), *[d.animate.set_opacity(.2) for d in dn], run_time=.35); self.on("a1", "harder", d=-.2); self.play(LaggedStart(*[Indicate(u, scale_factor=1.05) for u in up[::-1]], lag_ratio=.12), run_time=1.)
        self.on("a1", "rarer", 1, d=-.2); self.play(M.to("hg", 0.), M.to("hr", 1.), *[u.animate.set_opacity(.2) for u in up], *[d.animate.set_opacity(1.) for d in dn], run_time=.35); self.on("a1", "harder", 1, d=-.3); self.play(LaggedStart(*[Indicate(d, scale_factor=1.05) for d in dn], lag_ratio=.12), run_time=1.)
        # ---- the ends
        self.on("b1", "ends", d=-.4); self.play(M.to("hr", 0.), M.to("dim", 1.), M.to("e", 1.), *[FadeOut(u) for u in (*up, *dn)], *[q.animate.set_opacity(.3).shift(RIGHT * (SX(k, 1.) - SX(k))) for k, q in enumerate(cs) if 0 < k < 8], FadeIn(cs[0]), FadeIn(cs[8]), run_time=.45); self.on("b1", "wrong", d=-.3); self.go(Indicate(cs[0], scale_factor=1.25), t=.6); self.on("b1", "spread", d=-.2); self.play(M.to("q", 1.), run_time=.7); z = [num("0", SX(k, 1.), SY + .55, 92) for k in (0, 8)]; self.on("b1", "nought", d=-.3); self.go(*[FadeIn(q, scale=.7) for q in z], t=.35)
        # ---- sixteen groups
        self.on("b1", "for", d=-.25); Q = Painted(wall, a=0., p=1 / 27, n=0.); self.add(Q); ex = tag(); self.swap([M.to("a", 0.), *[FadeOut(q) for q in (*z, *cs, cw)]], [Q.to("a", 1.), FadeIn(ex)], .4); self.remove(M); self.play(Q.to("n", 16.), run_time=.9, rate_func=linear); self.on("b1", "three", d=-.2); h1 = num("silent: 12 of 16", 3.43, 2.75, 56); self.go(FadeIn(h1), t=.3)
        self.on("b1", "once", d=-.2); self.go(FadeOut(h1), t=.2); self.play(Q.to("p", .97), run_time=1.7, rate_func=smooth); self.on("b1", "all", 1, d=-.2); h2 = num("silent: 12 of 16", 3.43, 2.75, 56); self.go(FadeIn(h2), t=.3); self.on("b1", "learns", d=-.5); self.go(FadeOut(h2), t=.2); self.play(Q.to("p", .5), run_time=.9); h3 = num("silent: 0 of 16", 3.43, 2.75, 56, COIN); self.go(FadeIn(h3), t=.3); self.play(Q.to("p", .34, rate_func=there_and_back), run_time=1.6)
        # ---- luck
        self.until(self.T["c1"] - .3); Z = Painted(lucky, a=0., lamp=0., push=0., leak=0.); self.add(Z); S = VGroup(sheet(4.3, 4.6), *[label(s, 0, y, 58, PENCIL, "BOLD") for s, y in (("3 5 7", 1.2), ("5 + 3 = 8", .0), ("8 × 7 = 22", -1.2))]).move_to([-4.25, .35, 0]).set_z_index(8); self.swap([Q.to("a", 0.), FadeOut(h3)], [Z.to("a", 1.), FadeIn(S, shift=RIGHT * .3)], .45); self.remove(Q)
        self.on("c1", "calculator", d=-.2); self.play(Z.to("lamp", 1.), run_time=.4); self.on("c1", "reasoning", d=-.2); ln = Line(S[-1].get_corner(DL) + DOWN * .1, S[-1].get_corner(DR) + DOWN * .1, stroke_width=9, color="#C8374A").set_z_index(9); self.go(Create(ln), t=.4); self.on("c1", "luck", d=-.1); self.go(Indicate(S[-1], scale_factor=1.1), t=.6); self.on("c1", "gives", d=-.2); self.play(Z.to("push", 1.), run_time=.8); g = num("+2.65", 4.6, -3.0, 84, COIN); self.go(FadeIn(g), t=.3); self.on("c1", "leaks", d=-.4); self.play(Z.to("leak", 1.), run_time=1.); self.finish(END)
