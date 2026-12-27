"""7.1, scene 6: a slice of the river takes the lift back down."""
from kit import *

T = dict(a1=0.4, b1=9.5, c1=23.7, d1=35.6)
END = 52.8
MUSIC = [(0, .4), (10, .5), (24, .6), (36, .5), (46, .5)]
Y0, HH = -3.55, 6.9; yy = lambda q: Y0 + HH * q; PAIRS = [(.80, .30), (.62, .18), (.88, .52), (.70, .42), (.55, .10), (.93, .25), (.75, .60), (.48, .22)]


def ask(m, c, v):
    a = v["a"]; tower(c, 3.4, -3.4, 4.0, 6.4, 8, a, m.time, .5 + .5 * np.sin(.9 * m.time) ** 2); paper(c, -3.5, -.9, 4.6, 3.6, a * v["pap"], 9, .36, 12); cross(c, -3.5, -.9, 1.5 * v["no"], a * v["no"], .28)
def hops(m, c, v):
    a = v["a"]
    for x, w in ((-5.0, 3.0), (0., 4.4), (4.95, 3.0)): dashed(c, [(x - w / 2, -.2), (x - w / 2, .6), (x + w / 2, .6), (x + w / 2, -.2), (x - w / 2, -.2)], .05, SOFT, .55 * a)
    for k in range(2):
        x0 = (-3.38, 2.38)[k]; o = v[f"h{k}"]; arrow(c, (x0, .2), (x0 + .98 * o, .2), .20, LAMP, a * clip01(4 * o), .5); o > .95 and v["ok"] > .01 and tick(c, x0 + .5, 2.05, .32, a * v["ok"], .12, INK)
    for k, x in enumerate((-5.0, 0., 5.0)): o = (1., v["h0"], v["h1"])[k]; glow(c, x, .2, 2.4, LAMP, .28 * a * o)
    if v["all"] > .01: o = v["all"]; pts = [(-5.0, -.85), (-5.0, -1.95), (5.0, -1.95), (5.0, -.95)]; dashed(c, pts[:3] + [pts[3]], .12, SOFT, a * o); cross(c, 0, -1.95, .38 * o, a * o, .2)


class Lift(Painted):
    """x: where the tower stands; w: its river; one, two: the glow of the steps; u: the lift (0 out, 1 down, 2 in); f: faint lifts; b0, b1: the scores"""
    def __init__(self): super().__init__(Lift.paint, z=-4, a=1., x=-1.4, w=0., one=0., two=0., u=0., f=0., hit=0., b0=0., b1=0.)
    def paint(self, c, v):
        a, x, w = v["a"], v["x"], 3.7; tower(c, x, Y0, w, HH, 16, a, self.time, v["w"])
        for q, o in ((.30, v["one"]), (.72, v["two"])): box(c, x, yy(q), w + .25, .95, .2, "#FFF0C9", .26 * o * a, LAMP, .07)
        rail = lambda k: x + w / 2 + .65 + .42 * k
        for k, (h, l) in enumerate(PAIRS):
            o = clip01(v["f"] - k) * a
            if o < .01: continue
            best = k == 3; col = GOLD if best and v["hit"] > .3 else SOFT; al = o * (1. if best and v["hit"] > .3 else .55 - .3 * v["hit"]); r = rail(k * .72); stroke(c, [(x + w / 2, yy(h)), (r, yy(h)), (r, yy(l))], .10 if best else .06, col, al); arrow(c, (r, yy(l)), (x + w / 2 + .05, yy(l)), .10 if best else .06, col, al, .28)
        u = v["u"]
        if 0 < u < 3: X = mix(x, rail(.4), ease(0, 1, u)) if u < 1 else rail(.4) if u < 2 else mix(rail(.4), x, ease(2, 3, u)); Y = mix(yy(.80), yy(.24), ease(1, 2, u)); glow(c, X, Y, 1.3, RIVER, .55 * a); box(c, X, Y, .98, .52, .08, RIVER, a, "#DCEBFF", .06)
        for k, xx, s in ((0, 2.55, 36), (1, 5.25, 66)): v[f"b{k}"] > .01 and bar(c, xx, -2.6, 1.7, .062 * s * v[f"b{k}"], INK, a)
        if v["b0"] + v["b1"] > .01: stroke(c, [(1.3, -2.6), (6.5, -2.6)], .05, SOFT, a * clip01(v["b0"] * 4))


class Elevator(VoiceScene):
    T = T
    def construct(self):
        A_ = Painted(ask, a=1., pap=1., no=0.); q = big("in a real model?", -3.2, 2.7, 76); self.play(FadeIn(A_), run_time=.35); self.on("a1", 2.0); self.go(FadeIn(q)); s = source("Biran et al. 2024, Hopping Too Late"); self.on("a1", 4.0); self.go(FadeIn(s)); self.on("a1", 6.9); self.go(A_.to("no", 1.), t=.4)
        # ---- two steps
        self.until(self.T["b1"] - .1); H = Painted(hops, a=1., h0=0., h1=0., ok=0., all=0.); self.play(FadeOut(A_), FadeOut(q), FadeIn(H), run_time=.35); self.remove(A_); t = big("“The spouse of the performer of Imagine is …”", 0, 3.0, 56); im = plate("Imagine", -5.0, .2, 52); tw = big("two steps", 0, 3.0, 76); self.go(FadeIn(tw), t=.3); self.on("b1", 2.4, d=-.3); self.go(FadeOut(tw), FadeIn(t), t=.35); self.on("b1", 4.3); self.go(FadeIn(im), t=.3); jl = plate("John Lennon", 0, .2, 50); yo = plate("Yoko Ono", 4.95, .2, 50); lab = [big("performer", -2.88, 1.35, 42, SOFT), big("spouse", 2.88, 1.35, 42, SOFT)]
        self.on("b1", 5.5); self.play(H.to("h0", 1.), FadeIn(lab[0]), run_time=.5); self.go(FadeIn(jl), t=.25); self.on("b1", 8.0); self.play(H.to("h1", 1.), FadeIn(lab[1]), run_time=.5); self.go(FadeIn(yo), t=.25); self.on("b1", 10.9); ea = big("each half: right", 0, -.95, 50, INK); self.play(H.to("ok", 1.), FadeIn(ea), run_time=.4); self.on("b1", 12.2); wh = big("the whole: wrong", 0, -2.85, 56, WRONG); self.play(H.to("all", 1.), FadeIn(wh), run_time=.4)
        # ---- the lift
        self.until(self.T["c1"] - .1); L = Lift(); g = tag("after the paper · illustration"); self.play(*[FadeOut(x) for x in (H, t, im, jl, yo, ea, wh, *lab)], FadeIn(L), FadeIn(g), run_time=.4); self.remove(H); l1, l2 = big("first step", -5.1, yy(.30), 48, LAMP), big("second step", -5.1, yy(.72), 48, LAMP); self.play(L.to("w", 1., rate_func=linear), run_time=1.0) ; self.on("c1", 1.7); self.play(L.to("one", 1.), FadeIn(l1), run_time=.4); self.on("c1", 3.7); self.play(L.to("two", 1.), FadeIn(l2), run_time=.4)
        self.on("c1", 5.9); up, dn = big("a higher floor", 3.9, yy(.80), 48), big("a lower floor", 3.9, yy(.24), 48); L.set(u=.001); self.play(L.to("u", 1., rate_func=linear), FadeIn(up), L.to("one", 0.), L.to("two", 0.), FadeOut(l1), FadeOut(l2), run_time=.9); self.play(L.to("u", 2., rate_func=linear), L.to("w", .24), run_time=.9); self.on("c1", 8.2); self.play(L.to("u", 3., rate_func=linear), FadeIn(dn), run_time=.7); L.set(u=0.); self.play(L.to("w", 1., rate_func=linear), run_time=1.6)
        # ---- many tries
        self.until(self.T["d1"] - .1); self.play(FadeOut(up), FadeOut(dn), L.to("x", -4.4), run_time=.5); hd = big("rescued, out of 100", 3.9, 3.25, 48, SOFT); self.on("d1", .7); self.play(L.to("f", 8., rate_func=linear), run_time=2.0); self.go(FadeIn(hd), t=.3); self.on("d1", 3.0); n0, n1 = big("36", 2.55, .25, 88), big("66", 5.25, 2.12, 88); w0, w1 = big("weakest", 2.55, -3.05, 40, SOFT), big("strongest", 5.25, -3.05, 40, SOFT); self.play(L.to("hit", 1.), run_time=.5); self.on("d1", 5.3); self.play(L.to("b0", 1.), FadeIn(w0), run_time=.6); self.go(FadeIn(n0), t=.2); self.on("d1", 7.7); self.play(L.to("b1", 1.), FadeIn(w1), run_time=.6); self.go(FadeIn(n1), t=.2)
        self.on("d1", 9.7); lk = plate("some of it: luck?", 3.9, -1.55, 54); self.go(FadeIn(lk)); self.on("d1", 12.6); self.go(FadeOut(lk)); self.play(L.to("w", .3), run_time=.4); self.play(L.to("w", 1., rate_func=linear), run_time=1.8); self.finish(END)
