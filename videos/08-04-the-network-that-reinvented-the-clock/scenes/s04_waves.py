"""8.4, scene 4: five steps out of fifty-six, five rings, five waves, and the one hour where all of them have a crest. Then the team's test on the network."""
from kit import *

T = dict(a1=0.4, b1=11.5, c1=25.6, d1=33.7)
END = 48.0
MUSIC = [(0, .5), (11, .55), (22, .3), (25, 1.), (33, .8), (37, .45), (48, .4)]
FIRST = 80; XX = lambda h: -6.35 + 12.7 * (((np.asarray(h, float) - FIRST) % P) + .5) / P       # the strip starts at hour 80, so that nought isn't at the edge


def pillars(m, c, v): comb(c, v["up"], v["gold"], t=m.time)
SPOT = [(-4.45, 1.95), (0, 1.95), (4.45, 1.95), (-2.25, -1.95), (2.25, -1.95)]
def rings(m, c, v):
    q = v["all"]
    for i, k in enumerate(KS):
        x, y = SPOT[i]; r = 1.78
        if i == 0: x, y, r = mix(0, x, q), mix(0, y, q), mix(3.6, r, q)
        f = v["one"] if i == 0 else sm(0, 1, 1.6 * v["rest"] - .12 * i); a = 1. if i == 0 else min(1, 4 * f)
        if a < .01: continue
        glow(c, x, y, 1.5 * r, "#5A6B96", .3 * a); star(c, x, y, r, k, f, GOLD, .60 * a, .0085 + .003 * (1 - q) * (i == 0)); [disc(c, *at(x, y, r, h, P), .022 * r ** .5, INK, a) for h in range(P)]
        if 0 < f < .995: j = int(f * P); star(c, x, y, r, k, max(j, 1) / P, GOLD, 0, tip=True)
def lanes(m, c, v):
    """Five waves with their crests at nine. one: the first wave fills the frame. bars: the strip makes room for the sum below."""
    b = v["bars"]; o = v["one"]; hs = np.arange(P); X = XX(hs); u = np.linspace(-.5, P - .5, 1100); line = -6.35 + 12.7 * v["scan"]; at9 = float(XX(9)); lock = v["lock"]
    if lock > .01: g = cairo.LinearGradient(at9 - .55, 0, at9 + .55, 0); [g.add_color_stop_rgba(q, *rgb(GOLD), z * lock) for q, z in ((0, 0), (.5, .42), (1, 0))]; c.set_source(g); c.rectangle(at9 - .55, -4, 1.1, 8); c.fill()
    for i, k in enumerate(KS):
        a = 1. if i == 0 else 1 - o; y = mix(mix(2.72 - 1.36 * i, 3.35 - .64 * i, b), -.95, o if i == 0 else 0); amp = mix(mix(.52, .235, b), 2.35, o if i == 0 else 0)
        if a < .01: continue
        n = v["draw"] if i == 0 else v["rest"]; w = np.cos(TAU_ * k * (u + FIRST - 9) / P); m_ = int(1100 * n)
        if m_ > 2: p = np.c_[-6.35 + 12.7 * (u + .5) / P, y + amp * w][:m_]; stroke(c, p, mix(.045, .07, o) * (1 - .3 * b), INK, .80 * a)
        s = score(k, hs - 9); top = s > .93
        for h in np.where(X < -6.35 + 12.7 * n)[0]:
            near = max(0, 1 - abs(X[h] - line) / .22) * v["scanning"]; hot = near * max(0, s[h]); is9 = h == 9 and lock > .3
            if hot > .3 or is9: glow(c, X[h], y + amp * s[h], .34, GOLD if is9 or hot > .8 else INK, .9 * max(hot, float(is9) * lock) * a)
            disc(c, X[h], y + amp * s[h], (.030 + .045 * hot + .06 * is9 * lock) * mix(1, .75, b), GOLD if is9 or hot > .8 else INK, a)
    if v["scanning"] > .01: stroke(c, [(line, -3.7), (line, 3.7)], .035, SOFT, .8 * v["scanning"])
    if b > .01:
        y0 = -1.9; t = TOTAL() * .42 * v["grow"]
        for h in range(P):
            g = h == 9; rect(c, X[h] - .036, min(y0, y0 + t[h]), .072, abs(t[h]), GOLD if g else INK, b * (1. if t[h] > 0 else .45))
        glow(c, at9, y0 + t[9], 1.1, GOLD, .85 * b * v["grow"]); stroke(c, [(-6.5, y0), (6.5, y0)], .025, "#AEB7CA", b)
        if v["second"] > .01: y = y0 + 2.59 * .42; [stroke(c, [(x, y), (x + .14, y)], .035, WARM, v["second"]) for x in np.arange(at9 + .3, 6.4, .30)]
def test(m, c, v): tangle(c, -6.55, -.75, 0, 2.55, v["gold"], v["grey"], m.time, v["lift"]); table(c, 3.45, 0, 6.35, 1., 1., v["old"], 1., v["right"], lost=1 - v["old"], flick=v["flick"], t=m.time)


class Waves(VoiceScene):
    T, sid = T, "s04_waves"
    def construct(self):
        numerals(); C = Painted(pillars, up=0., gold=0.); tg = tag("illustration, the steps are from the paper"); so = source("Nanda et al. 2023"); self.play(FadeIn(C), FadeIn(tg), FadeIn(so), C.to("up", .5), run_time=.5); self.play(C.to("up", 1.), run_time=1.3); n = big("56 possible steps", 0, 3.2, 76); self.on("a1", "56", d=-.2); self.go(FadeIn(n), t=.35); self.on("a1", "steps", 0, d=.1); f = VGroup(*[big(str(k), -6.35 + 12.7 * (k - .5) / 56 + d, -3.05, 52, GOLD) for k, d in zip(KS, (0, -.2, -.35, .45, 0))]); self.play(C.to("gold", 1.), FadeIn(f), run_time=.7)
        self.on("a1", "ring", d=-.1); R = Painted(rings, one=.0, rest=0., all=0.); self.swap([C, n, f, tg], [R, tg := tag("computed, not trained")], t=.45); w = plate("14 hours on", 0, 0, 80, GOLD, GOLD); self.play(R.to("one", .075, rate_func=linear), run_time=self.left("a1", "14", d=-.1)); self.play(R.to("one", 1.), FadeIn(w), run_time=self.left("a1", "others", d=-.25)); self.play(FadeOut(w), run_time=.15); self.play(R.to("all", 1.), run_time=.45); ks = VGroup(*[plate(str(k), *q, 60, GOLD, GOLD) for k, q in zip(KS, SPOT)]); self.play(R.to("rest", 1.), FadeIn(ks), run_time=1.)
        # ---- our sum on all five
        self.on("b1", "sum", d=-.4); s = big("17 + 105", -3.3, 2.75, 110); L = Painted(lanes, one=1., draw=0., rest=0., bars=0., scan=0., scanning=0., lock=0., grow=0., second=0.); self.swap([R, ks, so], [s, L], t=.35); self.play(L.to("draw", 1.), run_time=self.left("b1", "first", d=.5)); c14 = big("14 crests", 3.6, 2.75, 84, GOLD); self.on("b1", "14", d=-.2); self.go(FadeIn(c14), t=.3); self.on("b1", "others", d=-.2); self.play(FadeOut(c14), FadeOut(s), L.to("one", 0.), run_time=.5); self.play(L.to("rest", 1.), run_time=.9)
        self.on("b1", "is", d=-.2); self.play(L.to("scanning", 1.), run_time=.25); self.play(L.to("scan", 1., rate_func=there_and_back), run_time=max(2., self.t("c1", "exactly") - self.renderer.time + .0)); at9 = float(XX(9)); self.play(L.to("scan", (at9 + 6.35) / 12.7), run_time=self.left("c1", "1", d=.25)); self.play(L.to("lock", 1.), L.to("scanning", 0.), run_time=.3); self.on("c1", "9", d=-.15); q = plate("9", at9 + 1.05, 0, 130, GOLD, GOLD); self.go(FadeIn(q, scale=1.4), t=.3)
        self.on("c1", "scores", d=.0); self.play(FadeOut(q), run_time=.15); self.play(L.to("bars", 1.), run_time=.35); self.play(L.to("grow", 1.), run_time=.6); five = big("5", at9 - .5, -.25, 76, GOLD); self.go(FadeIn(five), t=.25); self.on("c1", "next", d=-.2); z = big("2.6", 5.75, -.38, 60, WARM); self.play(L.to("second", 1.), FadeIn(z), run_time=.5)
        # ---- on the network itself
        self.on("d1", "but", d=.0); E = Painted(test, gold=1., grey=1., lift=0., old=1., right=.93, flick=0.); self.swap([L, five, z, tg], [E, tg := tag("illustration"), so], t=.5); self.on("d1", "threw", d=-.1); self.play(E.to("lift", 1.), E.to("grey", 0.), run_time=1.5); p = plate("only the five waves", -3.65, 3.42, 42, GOLD, GOLD); self.on("d1", "those", d=-.1); self.go(FadeIn(p)); self.on("d1", "even", d=-.2); self.play(E.to("right", 1.), run_time=1.)
        self.on("d1", "and", d=-.1); self.play(FadeOut(p), run_time=.2); E.set(lift=0.); self.play(E.to("gold", 0.), E.to("grey", 1.), run_time=.8); self.on("d1", "kept", d=-.2); p = plate("everything else", -3.65, 3.42, 42); E.set(flick=1.); self.play(FadeIn(p), E.to("right", .02), E.to("old", .02), run_time=.7); self.finish(END)
