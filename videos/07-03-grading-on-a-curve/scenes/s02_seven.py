"""7.3, scene 2: the other seven answers. The factor of seven is the group's average, and one step is still missing."""
from kit import *

T = dict(a1=0.4, b1=15.2, c1=32.5, d1=42.1)
END = 55.1
MUSIC = [(0, .5), (14, .5), (31, .6), (41, .4), (52, .3)]
FLOOR, U = -2.0, 4.35; X = lambda s, i: (-3.5 if s == 0 else 3.5) + (i - 3.5) * .80; GOOD = only(.88)


def tries(m, c, v):
    """Two trees and the eight tiles below each. t0, t1: how many balls have climbed. o: the tiles turn over. tr: the trees"""
    a = v["a"]
    for s, x in ((0, -3.5), (1, 3.5)):
        p = UNIFORM if s == 0 else mix(UNIFORM, GOOD, v["p"]); o = a * v[f"s{s}"]; at = mini(c, x, -.95, .43, .72, p, o * v["tr"]); L = layout(p); ends = ENDS_L if s == 0 else ENDS_R
        for i in range(8):
            q = v[f"t{s}"] - i; j = LEAVES.index(ends[i]); f = clip01(q - 1.3); tile(c, X(s, i), FLOOR - .52, .72, .86, o, clip01(q * 2 - 2.4) if q > 0 else 0., ends[i] == 22)
            if 0 < q < 1.3 and v["tr"] > .3: u = -.25 + 2.25 * q / 1.3; X0, Y, _ = m.path(j, u, L); ball(c, x + .43 * X0, -.95 + .72 * (Y - Y0), .13, COIN, o)


def twins(m, c, v):
    """What the average leaves, beside the real weight: twice about three times as large."""
    a = v["a"]; stroke(c, [(-6.4, -2.75), (6.4, -2.75)], .04, SOFT, a)
    for x, h, big_ in ((-5.5, .875, 0), (-1.9, S8, 1), (1.6, .125, 0), (5.2, S7, 1)):
        s = v["k"] if big_ else 1.; y = mix(h / (STRETCH / G), h, v["g"]) if big_ else h; f = 1. if not big_ else clip01(v["k"] * 3); glow(c, x, -2.75 + 2.0 * y, 1.2, COIN, .25 * a * f); spike(c, x, -2.75, 1.5, 2.0 * y, COIN if big_ else "#D9B65A", a * f)


class Seven(VoiceScene):
    T, sid = T, "s02_seven"
    def construct(self):
        M = Painted(tries, a=1., s0=1., s1=.22, t0=0., t1=0., p=0., tr=1.); self.play(FadeIn(M), run_time=.4); self.on("a1", "making", d=-.2); go = num("3   5   7   →   22", 0, 3.2, 48, COIN); self.go(FadeIn(go), t=.4)
        self.on("a1", "left", d=-.2); h0 = num("beginner", -3.5, -3.70, 48); self.go(FadeOut(go), FadeIn(h0), t=.35); nl = VGroup(*[num(str(n), X(0, i), FLOOR - .66, 32 if n < 100 else 28, COIN if n == 22 else INK) for i, n in enumerate(ENDS_L)]); nr = VGroup(*[num(str(n), X(1, i), FLOOR - .66, 32, COIN if n == 22 else INK) for i, n in enumerate(ENDS_R)])
        self.on("a1", "had", d=-.2); self.play(M.to("t0", 10.), LaggedStart(*[FadeIn(q) for q in nl], lag_ratio=.8, run_time=2.35), run_time=2.4, rate_func=linear); self.on("a1", "worked", d=-.1); self.go(Indicate(nl[ODD], scale_factor=1.5), t=.7)
        self.on("a1", "right", d=-.2); h1 = num("later", 3.5, -3.70, 48); self.play(M.to("s1", 1.), FadeIn(h1), run_time=.4); self.on("a1", "much", d=-.2); self.play(M.to("p", 1.), run_time=1.0); self.on("a1", "there", d=-.4); self.play(M.to("t1", 10.), LaggedStart(*[FadeIn(q) for q in nr], lag_ratio=.6, run_time=1.7), run_time=1.75, rate_func=linear)
        # ---- the columns rise from the tiles, then the water
        self.on("b1", "what", d=-.3); D = Stand(l=1., r=0., gl=.80, gr=.80, yl=FLOOR + U / 8, yr=FLOOR + 7 * U / 8, u=U, nl=0., nr=0., wl=0., wr=0., arr=0., cut=0.); self.add(D); self.play(M.to("tr", 0.), M.to("s1", .25), nr.animate.set_opacity(.25), h1.animate.set_opacity(.25), run_time=.5); self.on("b1", "score", d=-.5); self.play(D.to("nl", 8.), run_time=.7); one = num("1 point", X(0, ODD), 2.62, 44, COIN); self.go(FadeIn(one), t=.25)
        self.on("b1", "average", 1, d=-.4); self.play(D.to("wl", 1.), run_time=1.0); a8 = VGroup(num("average", 1.35, -1.25, 46, WATER), frac(1, 8, 2.95, -1.05, 50, WATER)); self.go(FadeIn(a8), t=.3); self.on("b1", "keeps", d=-.2); f7 = frac(7, 8, X(0, ODD) - 1.0, .85, 84, COIN); self.play(FadeOut(one), D.to("cut", .75), D.to("arr", 1.), FadeIn(f7), run_time=.6); self.on("b1", "below", d=-.4); f1 = VGroup(num("−", X(0, 6) - .62, -.92, 60, BAD), frac(1, 8, X(0, 6), -.72, 54, BAD)); self.go(FadeIn(f1), t=.3); self.on("b1", "pushes", d=-.2); self.play(D.to("yl", FLOOR + U / 8 + .12, rate_func=there_and_back), run_time=.8)
        self.on("c1", "right", d=-.3); self.play(M.to("s1", 1.), nr.animate.set_opacity(1), h1.animate.set_opacity(1), D.to("r", 1.), D.to("nr", 8.), D.to("wr", 0.), FadeOut(a8), run_time=.5); self.play(D.to("wr", 1.), run_time=.9); self.on("c1", "keeps", d=-.2); g1 = frac(1, 8, 3.5, 3.12, 60, COIN); self.go(FadeIn(g1), t=.35)
        self.on("c1", "seven", 1, d=-.2); self.go(Indicate(f7, scale_factor=1.25), t=.6); self.on("c1", "one", d=-.1); self.go(Indicate(g1, scale_factor=1.25), t=.6); self.on("c1", "factor", d=-.1); x7 = num("7 ×", -1.75, 1.5, 120); self.go(FadeIn(x7, scale=.8), t=.35)
        # ---- one step is missing
        self.until(self.T["d1"] - .25); Q = Painted(twins, a=0., k=0., g=1.); self.add(Q); fs = [frac(7, 8, -5.5, -.25, 70), frac(1, 8, 1.6, -1.70, 70)]; self.swap([FadeOut(q) for q in (D, M, nl, nr, h0, h1, f7, f1, g1, x7)], [Q.to("a", 1.), *[FadeIn(q) for q in fs]]); self.remove(D, M)
        self.on("d1", "isnt", d=-.1); self.play(Q.to("k", 1.), run_time=.3); bg = [num("2.65", -1.9, 2.72, 76, COIN), num("0.38", 5.2, -1.80, 76, COIN)]; self.go(FadeIn(bg[0]), t=.3); self.on("d1", "nought", d=-.2); self.go(FadeIn(bg[1]), t=.3)
        self.on("d1", "three", 1, d=-.5); x3 = [num("× 3", -3.7, -1.55, 80), num("× 3", 3.3, -.75, 80)]; self.go(*[FadeIn(q, scale=.8) for q in x3], t=.35); self.on("d1", "stretched", d=-.5); Q.set(g=0.); self.go(*[FadeOut(q) for q in bg], t=.15); self.play(Q.to("g", 1.), run_time=1.0); self.go(*[FadeIn(q) for q in bg], t=.25); self.on("d1", "stretching", d=-.2); self.go(*[Indicate(q, scale_factor=1.25) for q in x3], t=.9); self.finish(END)
