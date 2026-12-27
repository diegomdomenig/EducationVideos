"""4.2, scene 3: the line-up."""
from kit import *

T = dict(a1=0.5, b1=14.3, c1=21.0)
END = 28.6
MUSIC = [(0, .3), (14, .35), (21, .3), (24.6, 0), (28, .3)]
KIND, XS = ("cool", "count", "warm", "text"), (-4.95, -1.65, 1.65, 4.95)


def lineup(m, c, v):
    a = v["a"]; rect(c, -7.2, -3.0, 14.4, .05, EDGE, a)
    for i, k in enumerate(KIND):
        on = v[k]; sw = .22 * np.sin(1.4 * m.time + 1.7 * i) * v["sway"]; f = max(on, v["all"])
        if v["all"] > .01: cone(c, XS[i] + sw, -3.0, 3.55, 1.45, v["all"])
        suspect(c, k, XS[i], -1.72 + .06 * np.sin(2 * m.time + i) * v["sway"], mix(.9, 1.06, on), a * (.22 + .78 * f), m.time, 1 - ease(0, 1, v["turn"]))


def show(m, c, v):
    """What each suspect did, above the line-up."""
    t = v["cool"]
    if t > 0:         # one long plan for the step size; short runs stop where it has hardly come down
        a = v["ca"]; x0, x1 = -5.6, 5.8; f = lambda x: .75 + 2.1 * (.5 + .5 * np.cos(np.pi * x)); n = max(2, int(120 * min(1, t))); u = np.linspace(0, min(1, t), n); stroke(c, [(x0, .75), (x1, .75)], .03, EDGE, a); pts = [(x0 + (x1 - x0) * q, f(q)) for q in u]; ink(c, GOLD, .12 * a); c.move_to(x0, .75); [c.line_to(*p) for p in pts]; c.line_to(pts[-1][0], .75); c.fill(); stroke(c, pts, .07, GOLD, a)
        for i, q in enumerate((.04, .09, .16)):
            g = ease(i * .25, i * .25 + .5, v["cut"]); x = x0 + (x1 - x0) * q
            if g > 0: stroke(c, [(x, .75), (x, mix(.75, 3.05, g))], .05, INK, a, [.12, .1]); disc(c, x, f(q), .1, INK, a * g)
    if v["ta"] > 0:   # a model is a tower with its word table; the table is left out
        a = v["ta"]; g = v["leave"]; rect(c, -3.3, .75, 2.0, 1.2, rgb(SLATE), a); [rect(c, -3.3, .75 + .3 * i, 2.0, .025, BG, a) for i in range(1, 4)]; rect(c, -3.3 + 3.4 * g, 2.05, 2.0, 1.2, INK, a * mix(.85, .22, g)); [rect(c, -3.3 + 3.4 * g, 2.05 + .2 * i, 2.0, .025, BG, a) for i in range(1, 6)]
    if v["wa"] > 0:   # the same ramp under a small run and a large one
        a = v["wa"]
        for y, L in ((2.15, 1.7), (.75, 10.4)): ink(c, INK, .16 * a); c.move_to(-5.2, y); c.line_to(-3.6, y + 1.0); c.line_to(-5.2 + L, y + 1.0) if L > 1.6 else None; c.line_to(-5.2 + L, y); c.close_path(); c.fill(); stroke(c, [(-5.2, y), (-5.2 + min(1.6, L), y + 1.0), (-5.2 + L, y + 1.0)], .06, INK, a); q = min(L, 10.4 * ((m.time * .3) % 1.1)); gdot(c, -5.2 + q, y + min(1., q / 1.6), .10, GOLD, a)
    if v["pa"] > 0:   # the same pile for a small model and a large one
        a = v["pa"]; rect(c, -1.6, .75, .5, .6, DM, a); rect(c, 3.9, .75, 1.9, 2.4, DM, a); d = (m.time * .8) % 1.
        for x in (-2.75, 2.6): [rect(c, x, .75 + .13 * i + (1 - ease(0, .5, d)) * .5, 1.0, .1, PAPER, a) for i in range(9)]


class Suspects(Clocked):
    T = T
    def construct(self):
        S = Painted(lineup, a=0., all=0., cool=0., count=0., warm=0., text=0., sway=0., turn=0.); O = Painted(show, z=-4, cool=0., ca=0., cut=0., ta=0., leave=0., wa=0., pa=0.); self.add(S, O); self.go(S.to("a", 1.), t=.3)
        self.play(*[Succession(Wait(.1 + .5 * i), S.to(k, .75, rate_func=there_and_back, run_time=.8)) for i, k in enumerate(KIND)]); nm = [label(s, x, -3.48, 32, INK) for s, x in zip(("cooling", "counting", "warm-up", "text per step"), XS)]; il = tag()
        self.at("a1", 3.0); O.set(ca=1.); ax = VGroup(typed(["step size"], -5.6, 3.35, 26, color=SOFT)[0]); self.play(S.to("cool", 1.), FadeIn(nm[0]), S.to("turn", 1., run_time=2.6), O.to("cool", 1., run_time=2.6), FadeIn(ax), run_time=2.6); lb = label("one very long run", 2.4, 3.0, 30, GOLD); self.at("a1", 6.6); self.go(FadeIn(lb), t=.3); self.at("a1", 7.9); self.go(O.to("cut", 1.), t=1.0); l2 = label("shorter runs, read off here", -1.5, 1.1, 26); self.go(FadeIn(l2), t=.3)
        self.at("a1", 9.9); self.play(O.to("ca", 0.), FadeOut(ax), FadeOut(lb), FadeOut(l2), S.to("cool", .35), S.to("count", 1.), FadeIn(nm[1]), O.to("ta", 1.), run_time=.5); O.set(cool=0.); w = VGroup(label("word table", -4.45, 2.55, 28), label("everything else", -4.75, 1.25, 28)); self.go(FadeIn(w), t=.3); self.at("a1", 11.3); self.go(O.to("leave", 1.), t=.8); lo = label("not counted", 3.35, 2.55, 30, SOFT); self.go(FadeIn(lo), t=.3)
        self.at("b1", -.1); self.play(O.to("ta", 0.), FadeOut(w), FadeOut(lo), S.to("count", .35), S.to("warm", 1.), FadeIn(nm[2]), O.to("wa", 1.), run_time=.5); w = VGroup(label("a small run", -2.1, 2.55, 28), label("a large run", 2.6, 1.2, 28)); self.go(FadeIn(w), t=.3)
        self.at("b1", 3.3); self.play(O.to("wa", 0.), FadeOut(w), S.to("warm", .35), S.to("text", 1.), FadeIn(nm[3]), O.to("pa", 1.), run_time=.5); w = label("half a million tokens each time", .5, 3.3, 28); self.go(FadeIn(w), t=.3)
        self.at("c1", -.25); self.play(O.to("pa", 0.), FadeOut(w), *[S.to(k, 0.) for k in KIND], S.to("all", 1.), S.to("sway", 1.), run_time=.6); cd = plate("suspected by DeepMind", XS[0] + .15, .55, 21, GOLD, GOLD); self.at("c1", 1.4); self.go(FadeIn(cd, shift=.2 * DOWN), t=.35); q = label("Which one?", 1.65, 1.0, 64, INK, "BOLD"); self.at("c1", 2.6); self.go(FadeIn(q), t=.4); self.finish(END)
