"""7.10, scene 1: twenty good laps, and why they don't help. The kart experiment of Ross, Gordon and Bagnell."""
from kit import *

T = dict(a1=0.6, a2=6.7, b1=15.1, b2=22.0, c1=26.7, d1=35.8, d2=42.6, e1=48.2, e2=55.4, f1=59.8)
END = 67.2
MUSIC = [(0, .6), (6, .4), (16, .3), (24, .1), (28, .5), (40, .4), (52, .8)]
LAPSX, WATCH, DRIVE = [1, 5, 10, 15, 20], [3.0, 2.85, 3.15, 2.85, 3.95], [3.0, .30, .35, 0., 0.]        # falls per lap, read off Figure 2


def ride(m, c, v):
    """The kart from behind. u where it is, off to the side, fall over the edge."""
    if v["a"] < .01: return
    c.push_group(); chase(c, v["u"], v["off"], m.time, 1., v["fall"], .6 * np.sin(1.1 * m.time)); c.pop_group_to_source(); c.paint_with_alpha(v["a"])


PIX = (25, 19)
def lesson(m, c, v):
    """What the program is taught: a coarse picture, and how the person steers."""
    a = v["a"]
    if a < .01: return
    space(c, m.time, a); turn = .75 * np.sin(1.25 * m.time) + .25 * np.sin(2.9 * m.time); u = v["u0"] + .022 * m.time
    n = 4; s = cairo.ImageSurface(cairo.FORMAT_ARGB32, PIX[0] * n, PIX[1] * n); q = cairo.Context(s); q.set_line_cap(cairo.LINE_CAP_ROUND); q.translate(PIX[0] * n / 2, PIX[1] * n / 2); q.scale(PIX[1] * n / 8, -PIX[1] * n / 8); chase(q, u, .12 * turn, m.time, 1., 0., turn); s.flush()
    A_ = np.ndarray((PIX[1] * n, PIX[0] * n, 4), np.uint8, s.get_data(), strides=(s.get_stride(), 4, 1)).astype(np.float32).reshape(PIX[1], n, PIX[0], n, 4).mean((1, 3)); A_ = np.clip(A_ * 1.35, 0, 255); X0, Y0_, W_, H_ = -6.55, -2.65, 7.3, 5.55; w, h = W_ / PIX[0], H_ / PIX[1]
    box(c, X0 + W_ / 2, Y0_ + H_ / 2, W_ + .3, H_ + .3, .12, "#0B0D13", a, SOFT, .05)
    for i in range(PIX[1]):
        for j in range(PIX[0]): b, g, r, _ = A_[i, j] / 255; c.set_source_rgba(r, g, b, a); c.rectangle(X0 + j * w + .012, Y0_ + H_ - (i + 1) * h + .012, w - .024, h - .024); c.fill()
    arrow(c, (1.15, .1), (2.05, .1), .13, INK, a, .5); wheel(c, 4.45, .1, 1.95, -1.1 * turn, a)


CX0, CY0, KU = 0., 0., .655
def map_(m, c, v):
    """The track from above. laps drawn, zoom towards a bend, slip of the kart, arrows of the person's steering, chart."""
    a = v["a"]
    if a < .01: return
    space(c, m.time, a); z = v["zoom"]; k = at(KU + .012, .0); c.save(); zoomed(c, *mixed((0, 0), k, sm(0, 1, z)), 1 + 3.6 * z); o = a * (1 - .72 * v["back"])
    road_above(c, o, v["edge"], 1 - .6 * z)
    if v["dark"] > .01:       # the parts of the road that no lap ever showed
        for s in (-1, 1):
            for q in np.arange(KU - .10, KU + .12, .0042): stroke(c, [at(q, s * .42), at(q + .004, s * .92)], .012, WRONG, .50 * v["dark"] * o)
    n = v["laps"]
    for i in range(20): lap(c, i, clip01(n - i), o * (1 - .5 * v["thin"]), .030 - .020 * z)
    if v["own"] > .01:        # the program drives, and at every moment the person says how to steer
        U = lambda s: v["ou"] + s; f = v["own"]; wob = lambda u: .80 * np.sin(2 * np.pi * 7 * u + .6) * (.75 + .25 * np.sin(2 * np.pi * 3 * u))
        us = np.linspace(0, f, max(2, int(420 * f))); stroke(c, [at(u, wob(u)) for u in us], .055, ORANGE, .9 * o)
        for u in np.arange(.008, f, .0165):
            w = wob(u); p = at(u, w); t = way(u); d = np.array([np.cos(t), np.sin(t)]) * .22 + (at(u, 0) - p) * .95; d *= .40 / max(np.hypot(*d), .01); arrow(c, p, p + d, .038, GOLD, o * sm(0, .02, f - u), .17)
        if f < .995: kart_top(c, *at(f, wob(f)), way(f), .62, o)
    elif v["kart"] > .01:
        s = v["slip"]; u = KU - .024 + .054 * sm(0, 1, v["go"]); off = .10 + .72 * s; ang = way(u) + .55 * np.sin(np.pi * min(1, s * 1.2)) * (s < .83) + .13 * np.sin(9 * m.time) * s
        kart_top(c, *at(u, off), ang, .30, o * v["kart"])
    c.restore()


PX, PY = (lambda x: -4.55 + (x - 1) / 19 * 9.6), (lambda y: -2.25 + 1.12 * y)
def chart(m, c, v):
    """Falls per lap after so many laps. one, two: how far each line is drawn."""
    a = v["a"]
    if a < .01: return
    box(c, .1, .15, 12.9, 7.0, .25, "#0E1119", .97 * a, EDGE, .03)
    for y in range(5): stroke(c, [(-4.9, PY(y)), (5.4, PY(y))], .02 if y else .05, EDGE if y else SOFT, .8 * a)
    for ys, col, f in ((WATCH, INK, v["one"]), (DRIVE, ORANGE, v["two"])):
        if f < .01: continue
        X = np.linspace(1, 1 + 19 * f, 80); P = [(PX(x), PY(np.interp(x, LAPSX, ys))) for x in X]; stroke(c, P, .30, col, .14 * a); stroke(c, P, .11, col, a); [disc(c, PX(x), PY(y), .15, col, a) for x, y in zip(LAPSX, ys) if x <= X[-1] + .01]; glow(c, *P[-1], .6, col, .6 * a)


class Laps(VoiceScene):
    T, sid = T, "s01_laps"
    def construct(self):
        R = Painted(ride, a=1., u=.02, off=0., fall=0.); tg = tag(); self.add(R, tg); self.play(FadeIn(R), FadeIn(tg), run_time=.4)
        self.play(R.to("u", .115, rate_func=linear), R.to("off", .1), run_time=self.left("a1", "fall", d=-.6)); self.play(R.to("u", .150, rate_func=linear), R.to("off", 1.1, rate_func=rush_into), run_time=.8); self.play(R.to("fall", 1., rate_func=linear), run_time=1.5)
        src = source("Ross, Gordon & Bagnell 2011"); L = Painted(lesson, a=1., u0=.05); self.until(self.T["a2"] - .1); self.swap([R], [L], .5, [src])
        w1, w2 = big("what the program sees", -2.9, 3.25, 34), big("how the person steers", 4.0, 3.25, 34); self.on("a2", "person", d=-.3); self.play(FadeIn(w2), run_time=.4); self.on("a2", "trained"); self.play(FadeIn(w1), run_time=.4)
        M = Painted(map_, a=1., zoom=0., back=0., edge=0., dark=0., laps=0., thin=0., own=0., ou=0., kart=0., slip=0., go=0.)
        self.until(self.T["b1"] - .5); self.swap([L, w1, w2], [M], .5)
        n = ValueTracker(0); nl = live(lambda: str(max(1, min(20, int(np.ceil(M["laps"] - .02))))), -1.75, -.15, 130, INK, "BOLD", all=[str(k) for k in range(1, 21)]).set_z_index(20); cap = big("laps watched", -1.75, -.95, 34, SOFT)
        fl = big("3", 1.95, -.15, 130, ORANGE); c2 = big("falls per lap", 1.95, -.95, 34, SOFT)
        self.play(M.to("laps", 1.), FadeIn(nl), FadeIn(cap), run_time=1.); self.on("b1", "fell", d=-.3); self.play(FadeIn(fl, scale=1.4), FadeIn(c2), run_time=.4)
        self.on("b1", "more", d=-.2); self.play(M.to("laps", 20., rate_func=linear), run_time=self.left("b1", "laps", d=.4)); q = big("?", 1.95, -.15, 130, ORANGE); self.on("b2", "how"); self.play(FadeOut(fl, shift=UP * .3), run_time=.2); self.play(FadeIn(q, scale=1.4), run_time=.3); self.until(self.T["b2"] + 2.); self.play(Swell(q, 1.2), run_time=.9)
        four = big("4", 1.95, -.15, 130, ORANGE); self.on("c1", "4", d=-.25); self.play(FadeOut(q), run_time=.12); self.play(FadeIn(four, scale=1.6), run_time=.35)
        self.on("c1", "how", d=-.35); C = Painted(chart, a=1., one=0., two=0., z=-3); self.play(*[FadeOut(x) for x in (nl, cap, four, c2)], run_time=.25); nl.clear_updaters()
        ticks = VGroup(*[big(str(x), PX(x), -2.85, 34, SOFT) for x in LAPSX], *[big(str(y), -5.35, PY(y) - .13, 34, SOFT) for y in range(1, 5)]); t1, t2 = left(["falls per lap"], -5.6, 3.0, 36, 1, INK, "BOLD"), big("laps", 5.95, -2.85, 34, SOFT); ro = source("Ross, Gordon & Bagnell 2011, read off Figure 2")
        self.play(FadeIn(C), FadeIn(ticks), FadeIn(t1), FadeIn(t2), FadeOut(src), run_time=.4); self.add(ro); self.play(C.to("one", 1.), run_time=1.6); k1 = big("only watching", 3.1, 2.55, 38, INK); self.play(FadeIn(k1), run_time=.3)
        self.until(self.T["d1"] - .15); self.play(*[FadeOut(x) for x in (C, ticks, t1, t2, k1, ro)], run_time=.35); self.add(src); M.set(kart=1.); self.play(M.to("zoom", 1.), M.to("thin", 1.), run_time=1.4)
        b = plate("20 laps", 5.75, -.62, 38); self.on("d1", "nearly", d=-.2); self.play(FadeIn(b), run_time=.3); self.on("d1", "hardly", d=-.1); e = plate("never shown", 3.75, -2.6, 40, WRONG); self.play(M.to("dark", 1.), M.to("edge", 1.), FadeIn(e), run_time=.8)
        self.on("d2", "makes", d=-.2); self.play(M.to("slip", 1.), M.to("go", 1.), M.to("edge", .3), run_time=2.0); h = big("?", 4.3, 2.6, 110, GOLD); self.on("d2", "somewhere", d=-.1); self.play(FadeIn(h, scale=1.4), run_time=.4); self.play(Swell(h, 1.2), run_time=.8)
        self.until(self.T["e1"] - .1); self.play(FadeOut(b), FadeOut(e), FadeOut(h), M.to("kart", 0.), M.to("dark", 0.), M.to("edge", 0.), M.to("laps", 1.), M.to("zoom", 0.), run_time=.9); o1, o2 = big("the program drives", 0, .55, 48, ORANGE), big("the person only says how to steer", 0, -.45, 38, GOLD)
        self.on("e1", "program", d=-.2); self.play(FadeIn(o1), run_time=.3); self.play(M.to("own", 1., rate_func=linear), AnimationGroup(Wait(max(.1, self.t("e1", "person") - self.renderer.time - .2)), FadeIn(o2), lag_ratio=1.), run_time=self.left("e2", None, d=-.75))
        self.play(FadeOut(o1), FadeOut(o2), run_time=.2); C.set(two=0.); C.k = 1.; C.show(); self.play(*[FadeIn(x) for x in (C, ticks, t1, t2, k1, ro)], FadeOut(src), run_time=.35); self.play(C.to("two", 1.), run_time=1.6); k2 = big("driving itself", 3.0, -.98, 38, ORANGE); self.play(FadeIn(k2), run_time=.3)
        D = Cabin(lamp=0.); self.until(self.T["f1"] - .25); self.swap([C, ticks, t1, t2, k1, k2, ro, M, tg], [D], .5); self.on("f1", "empty", d=-.2); self.play(D.to("lamp", 1.), run_time=.6); self.on("f1", "put", d=-.1); self.play(D.to("teacher", 1.), run_time=.9)
        self.until(self.T["f1"] + 4.3); self.play(D.to("screen", 1.), D.to("moon", 0.), run_time=.3); tt = VGroup(big("A Teacher in the", 0, 2.85, 72), big("Passenger Seat", 0, 1.9, 72)); su = big("On-Policy Distillation", 0, 1.2, 38, GOLD); self.play(lines_in(tt, .4), run_time=.8); self.play(FadeIn(su), run_time=.35); self.finish(END)
