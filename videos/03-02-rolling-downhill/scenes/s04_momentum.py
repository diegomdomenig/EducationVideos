"""3.2, scene 4: momentum. Pushes that change sides cancel, pushes that agree add up."""
from kit import *

T = dict(a1=0.5, a2=9.8, b1=20.0)
END = 32.0
MUSIC = [(0, .45), (9, .4), (16, .7), (22, .55), (25, .15), (27, .5)]
SLOW = slow(60)
def heavy(n=1500, b=.9, h=.001):
    x, m, out = 1., 0., [1.]
    for _ in range(n): m = b * m + h * x; x -= m; out.append(x)
    return out
HEAVY = heavy()


def ravine(m, c, v):
    if v["mk"] > .01: m.mark(c, v, v["mk"])
    n = v["n"]
    if v["two"] < .01:
        if v["show"] < .01: return
        s = v["zz"]; i = int(s); f = ease(0, 1, s - i); p = [(1 - .012 * k, (-.88) ** k) for k in range(i + 1)]; e = (1 - .012 * s, (-.88) ** i * (1 - f) + (-.88) ** (i + 1) * f); m.track(c, v, p + [e], False, .9 * v["show"]); x, y, *_ = m.spot(*e, v); ball(c, x, y + .12, .2 * v["big"], a=v["show"]); return
    for l, q, r in ((.30, .999 ** n, .2), (-.30, float(np.interp(n, range(len(HEAVY)), HEAVY)), .27)):
        a, b = m.spot(1, l, v), m.spot(q, l, v); stroke(c, [a[:2], b[:2]], .07, SOFT, .8 * v["two"]); ball(c, b[0], b[1] + .1, r, a=v["two"])


def sums(m, c, v):
    """keep: one step built from the last one. n: pushes so far, laid end to end."""
    a = v["one"]
    if a > .01:
        L = 7.6 * (1 - .1 * v["keep"]); x = -5.4; y = .55; arrow(c, (x, y), (x + 7.6, y), .13, SLATE, .55 * a, .5); arrow(c, (x, y), (x + L, y), .16, SOFT, a, .5)
        if v["new"] > .01: arrow(c, (x + L, y), (x + L + 2.6 * v["new"], y), .16, INK, a, .5)
        if v["sum"] > .01: arrow(c, (x, y - 1.7), (x + (L + 2.6) * v["sum"], y - 1.7), .24, INK, a, .7)
    n, a = v["n"], v["two"]
    if a < .01: return
    k = np.arange(int(n), -1, -1); age = n - k; ln = .9 ** np.maximum(age - 1, 0) * np.clip(age, 0, 1); x = -5.3; y0 = 1.55
    for j, (i, q, g) in enumerate(zip(k, ln, age)):          # across: up, down, up, down
        X = 2.6 - .62 * g
        if X > -5.6: arrow(c, (X, y0), (X, y0 + 1.25 * q * (-1) ** i), .09, SOFT, a * min(1, (X + 5.6) / 1.), .26)
    stroke(c, [(-5.6, y0), (2.9, y0)], .02, SLATE, .9 * a); s = float(np.sum(ln * (-1.) ** k)); arrow(c, (4.9, y0), (4.9, y0 + 1.25 * s), .2, INK, a, .42)
    for i, q in sorted(zip(k, ln)):          # along: end to end
        if q > .004: arrow(c, (x, -1.75), (x + q, -1.75), .13, SOFT if i % 2 else INK, a, .3); x += q


class Momentum(VoiceScene):
    T, sid = T, "s04_momentum"
    def construct(self):
        R = Ravine(ravine, mk=1., zz=0., big=1., show=1., two=0., n=0.); self.add(R); ill = tag(); self.play(FadeIn(ill), R.to("zz", 1.), run_time=.5); self.play(R.to("zz", 3.), run_time=.8, rate_func=linear); self.play(R.to("big", 1.75), R.to("zz", 6.), run_time=self.left("a1", "every", 0, -.2), rate_func=linear)
        S = Painted(sums, one=0., keep=0., new=0., sum=0., n=0., two=0., z=6)
        self.add(S); l1 = label("the step before", -1.6, 1.15, 34, SOFT); self.play(R.to("light", .16), R.to("mk", 0.), R.to("show", 0.), S.to("one", 1.), FadeIn(l1), run_time=.5); self.on("a1", "nine"); l2 = label("× 0.9", 2.9, 1.15, 34, SOFT, "BOLD"); self.play(S.to("keep", 1.), run_time=.7); self.play(FadeOut(l1), FadeIn(l2.move_to([-1.9, 1.25, 0])), run_time=.3)
        self.on("a1", "adds"); l3 = label("new blame", 2.75, 1.15, 34, INK); self.play(S.to("new", 1.), FadeIn(l3), run_time=.6); self.on("a1", "called", d=-.3); self.play(S.to("sum", 1.), run_time=.5); mo = label("momentum", -.7, -2.35, 60, INK, "BOLD"); self.play(FadeIn(mo, shift=UP * .1), run_time=.35)
        # ---- cancel, or add up
        self.until(self.T["a2"] - .25); self.play(S.to("one", 0.), FadeOut(l2), FadeOut(l3), FadeOut(mo), run_time=.35); S.set(two=1.); h1 = label("across the ravine", -3.9, 3.2, 32, INK); hs = label("the step", 4.9, 3.2, 32, INK); self.play(FadeIn(h1), S.to("n", 2.), run_time=.5, rate_func=linear); self.play(FadeIn(hs), S.to("n", 14.), run_time=self.left("a2", "along", 0, -.1), rate_func=linear)
        h2 = label("along the floor", -4.05, -1.05, 32, INK); self.play(FadeIn(h2), S.to("n", 15.), run_time=.4, rate_func=linear); self.play(S.to("n", 38.), run_time=self.left("a2", "ten", 0, -.1), rate_func=linear); br = VGroup(Line(A(-5.3, -2.35), A(4.55, -2.35), color=GOLD, stroke_width=5), Line(A(-5.3, -2.2), A(-5.3, -2.5), color=GOLD, stroke_width=5), Line(A(4.55, -2.2), A(4.55, -2.5), color=GOLD, stroke_width=5)); te = label("10 × one push", -.4, -3.05, 36, GOLD, "BOLD"); self.play(GrowFromEdge(br, LEFT), FadeIn(te), S.to("n", 42.), run_time=.5, rate_func=linear); self.play(S.to("n", 50.), run_time=self.left("b1", None, 0, -.4), rate_func=linear)
        # ---- ten times is not a thousand
        self.play(*[FadeOut(q) for q in (h1, hs, h2, br, te)], S.to("two", 0.), run_time=.4); self.remove(S); R.set(two=1., n=0.); at = lambda q, l: R.spot(q, l)[:2]; w1, w2 = plate("without momentum", -.2, at(.5, .3)[1] + .95, 30), plate("with momentum", -.2, at(.5, -.3)[1] - .95, 30); self.play(R.to("light", 1.), R.to("mk", 1.), FadeIn(w1), FadeIn(w2), run_time=.4)
        cnt = always_redraw(lambda: plate(f"step {int(round(R['n'])):d}", -3.9, 3.2, 38)); self.add(cnt); self.play(R.to("n", 73.), run_time=self.left("b1", "but", 0, -.2, .8), rate_func=linear); self.play(R.to("n", 693.), run_time=self.left("b1", "behind", 0, .5), rate_func=rate_functions.ease_in_quad)
        self.until(self.t("b1", "havent", 0, -.7)); L = Land(valley, lambda m, c, v: (trail(m, c, v, along(SLOW, v["ss"])[0], .032, 0), (lambda q: ball(c, q[0], q[1], max(.17 * q[2], .13)))(m.at(*along(SLOW, v["ss"])[1], .15, v))), ss=14., camy=-4.4, camh=8.2, hor=5.6, lens=6.2, near=1.5, slices=360)
        self.dip([R, cnt, w1, w2], [L]); self.play(L.to("ss", 24.), run_time=self.left("b1", "momentum", 0, -.1), rate_func=linear); w = follow(plate("with momentum", 0, 0, 34), L, lambda: along(SLOW, L["ss"])[1], 2.75, .3); self.play(FadeIn(w), L.to("ss", 27.), run_time=.4); self.play(L.to("ss", 40.), L.to("camy", -4.0), run_time=max(.5, END - .5 - self.renderer.time), rate_func=linear); self.finish(END)
