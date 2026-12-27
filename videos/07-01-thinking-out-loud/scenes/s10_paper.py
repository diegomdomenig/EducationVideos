"""7.1, scene 10: what the paper gives you, a slip that travels, and forty chains."""
from kit import *

T = dict(a1=0.4, b1=12.0, c1=22.5, d1=30.0)
END = 41.8
MUSIC = [(0, .6), (12, .4), (22, .4), (30, .6), (37, .3), (41, .5)]


def inside(m, c, v):
    """The lines on the sheet, and the light that moves off them into the tower."""
    a = v["a"]; q = v["in"]; paper(c, -3.5, -.45, 5.4, 5.5, a, 12, .42, 11, 0., q); tower(c, 3.4, -3.2, 4.8, 5.5, 7, a, m.time, .5 + .5 * np.sin(1.6 * m.time - 1.2) if q > .3 else .0)
    if q < .99: glow(c, mix(-3.5, 3.4, q), 0, 4.0, LAMP, .35 * a)
    if q > .5:
        for k in range(7): lamp(c, 3.4 - 1.65 * (1 if k % 2 else -1), -3.2 + 5.5 * (k + .5) / 7, .24, .5 + .5 * np.sin(3 * m.time + 1.7 * k), a * clip01(2 * q - 1), 0, m.time)
_q = np.random.default_rng(31); TOPS = [13 if _q.random() < .45 else int(_q.choice([37, 21, 9, 16, 45, 5, 29])) for _ in range(40)]; ORDER = _q.permutation(40)
def seat(i, z):
    """Its place among the forty; the first three start large (z = 0)."""
    x, y = -6.1 + 1.355 * (i % 10), 2.9 - 1.9 * (i // 10); return (mix(-4.3 + 4.3 * i, x, z), mix(.4, y, z), mix(3.2, 1., z)) if i < 3 else (x, y, 1.)
def forty(m, c, v):
    n = v["n"]; a = v["a"]
    for i in range(40):
        o = clip01(n - i) * a
        if o < .01: continue
        x, y, s = seat(i, v["zoom"]); [lamp(c, x + s * (-.52 + .125 * j), y + s * (-.62 + .035 * j), .085 * s, 1., o, 0, m.time) for j in range(7)]; box(c, x + .02 * s, y, 1.08 * s, .80 * s, .12 * s, "#1A1F2C", o, SOFT, .04)


class Paper(VoiceScene):
    T = T
    def construct(self):
        C = Climbs(**{f"p{k}": 1. for k in range(3)}, **{f"v{k}": 1. for k in range(3)}, gap=1.6); n = C.numbers(); P = Painted(lambda m, c, v: paper(c, 0, -3.1, 13.4, .95, v["a"]), z=-6, a=1.); self.play(FadeIn(C), FadeIn(P), run_time=.3); self.add(n); g = tag_right(); roof = -2.35 + TH; S = [Slip(t, drop((C[f"x{k}"], roof + .32), (C[f"x{k + 1}"], -3.1), l, roof + .95), 54, 1.05) for k, (t, l) in enumerate((("14", -2.27), ("8", 2.28)))]; new = big("new knowledge: none", 0, 3.35, 64); wh = big("what does writing give?", 0, 3.35, 64, SOFT); self.on("a1", .3); self.go(FadeIn(wh)); self.on("a1", 2.7); self.go(FadeOut(wh), FadeIn(new)); self.on("a1", 4.4); self.play(FadeOut(new), run_time=.2)
        for k, (l, at) in enumerate(((3., 4.7), (6., 6.6), (8., 8.6))):
            self.on("a1", at); self.play(C.to(f"w{k}", 1., rate_func=linear), C.to("lit", l, rate_func=linear), run_time=.95)
            if k < 2: self.play(FadeIn(S[k]), run_time=.12); self.play(S[k].u.animate.set_value(1.), run_time=.6)
        e = plate("13", 4.55, 3.12, 64, GOLD, GOLD); self.go(FadeIn(e, shift=UP * .4), t=.3)
        # ---- the work is done inside
        self.until(self.T["b1"] - .1); I = Painted(inside, a=1., **{"in": 0.}); self.play(*[FadeOut(x) for x in (C, n, P, *S, e)], FadeIn(I), run_time=.35); self.remove(C, n); q = big("the reasoning?", -3.5, 3.1, 56); self.on("b1", 1.2); self.go(FadeIn(q)); self.on("b1", 3.2); self.play(I.to("in", 1.), run_time=1.6); w = big("the work", 3.4, 3.2, 56, LAMP); self.go(FadeIn(w), t=.3); self.on("b1", 6.2); h = plate("an honest report?", -3.5, 0, 56); self.go(FadeIn(h)); self.on("b1", 8.0); la = plate("later: 7.8", -3.5, -1.45, 46); self.go(FadeIn(la))
        # ---- a slip near the start
        self.until(self.T["c1"] - .1); D = Climbs(grow=8., cx=-2.2, zm=1.7); dn, ds, de = D.numbers(SLIP), D.steps(), D.sums(SLIP, lambda i: WRONG if i else LAMP); self.play(*[FadeOut(x) for x in (I, q, w, h, la)], FadeIn(D), FadeIn(g), run_time=.35); self.remove(I); self.add(dn, ds, de); self.on("c1", 2.0); self.play(D.to("lit", 1.), run_time=.4); D.set(red=1.); self.on("c1", 2.9); self.play(D.to("lit", 2.), run_time=.4); self.on("c1", 4.9); self.play(D.to("zm", 1.), D.to("cx", -3.6), D.to("lit", 8., rate_func=linear), run_time=1.6); f = big("not 13", 4.6, CY + 7 * CS, 92, INK); self.go(FadeIn(f), t=.25)
        # ---- forty chains
        self.until(self.T["d1"] - .1); K = Painted(forty, a=1., n=0., zoom=0.); self.play(*[FadeOut(x) for x in (D, dn, ds, de, f)], FadeIn(K), run_time=.35); self.remove(D); tops = VGroup(*[pinned(str(t), (lambda i=i: (*seat(i, K["zoom"]), clip01(K["n"] - i))), 48, INK) for i, t in enumerate(TOPS)]); self.add(tops); self.play(K.to("n", 3., rate_func=linear), run_time=1.6); self.on("d1", 3.6); self.play(K.to("zoom", 1.), run_time=.5); self.play(K.to("n", 40., rate_func=linear), run_time=1.6); self.on("d1", 6.9); q = plate("?", 0, .05, 220, GOLD, GOLD); q[1].may_overlap = True; self.go(FadeIn(q, scale=.8)); self.until(self.T["d1"] + 8.9)
        self.play(*[FadeOut(x) for x in (K, tops, q, g)], run_time=.4); self.remove(K); self.play(FadeIn(next_card("Ask It a Hundred Times")), run_time=.45); self.finish(END)
