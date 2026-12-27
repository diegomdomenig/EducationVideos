"""13.4, scene 6: the first gust aims past the last fox, at a place where nothing ever lay. Slightly wrong winds carry the grains out there."""
from kit import *

T = dict(a1=0.5, b1=12.4, c1=19.0, d1=35.7, e1=56.2)
END = 66.0
MUSIC = [(0, .4), (10, .75), (12.4, .4), (15.2, .2), (19, .4), (30, .55), (35.5, .45), (44.8, .75), (56, .6), (65, .4)]
AIMS = {1: 0.96, 3: 2.98, 8: 8.02}


class Gust(Map):
    """The very first gust: a gold arrow from the middle of the beach. s: its strength; tip: whether the strengths are marked; print_: one gull print beside its end; lamp: light on the last fox shell."""
    base = Map.base | dict(s=0., mark=1., lamp=0., dark=0., blow=.6, gull=-9.)
    def between(self, g, v, t):
        if v["lamp"] > .01:
            i = int(np.argmax(SHELLS[:, 0])); X, Y = self.P(SHELLS[i, 0], SHELLS[i, 1], v); [g.disc(X, Y, RAD[i] * v["z"] ** .85 * k, C["trace"], .28 * v["lamp"], .4, .10) for k in (1.6, 1.85)]; shell(g, i, X, Y, RAD[i] * v["z"] ** .85 * 1.25)
    def over(self, g, v, t):
        s = v["s"]; end = float(np.interp(s, (0, 1, 3, 8), (0, *AIMS.values()))); X0, Y0 = self.P(0, 0, v); X, Y = self.P(end, -.02 * end, v); z = v["z"] ** .6
        for k, x in AIMS.items():
            a = sm(0, .12, end - x + .10) * v["mark"]
            if a > .01: A_, B = self.P(x, -.02 * x, v); g.disc(A_, B + .62 * z, .34 * z, C["ink2"], .5 * a); g.disc(A_, B + .65 * z, .32 * z, C["trace"], a, .1); DIGITS[str(k)].draw(g, A_, B + .65 * z, .50 * z, None, a); g.line([(A_, B + .33 * z), (A_, B + .06)], C["ink2"], .05, a)
        if end > .02: arrow(g, max(-8., float(X0)), float(Y0 if X0 > -8 else Y0 + (Y - Y0) * (-8 - X0) / (X - X0)), float(X), float(Y), C["trace"], .15 * z, 1, .2)
        X, Y = self.P(7.55, -.62, v); gullprint(g, X, Y, 1.0 * z, .5)
        if v["gull"] > -8: gull(g, v["gull"], -2.9, 1.2, t, 1, 1)


class Wobble(Map):
    """The flight with slightly wrong winds. rim: shells that glow."""
    kind = "w8"; size = 3.6
    base = Map.base | dict(grain=1., blow=1.2)
    def spread(self, v): return .055 * v["time"] ** 6
class Exact(Map):
    kind = "s8"; base = Map.base | dict(grain=1., blow=1.)


ENDS = Z["ends"].astype(float); MISS = [np.hypot(e[:, None, 0] - SHELLS[None, :, 0], e[:, None, 1] - SHELLS[None, :, 1]).min(1) > .2 for e in ENDS]; ORDER_ = np.argsort([m.mean() for m in MISS])[::-1]          # the eight that mostly missed come first
class Ten(Map):
    """Ten small beaches, one for each pair of errors. Gold: grains that lie on bare sand. n: how many have come."""
    base = Map.base | dict(cy=-.62, shells=0., n=0., blow=.4)
    def over(self, g, v, t):
        for k, e in enumerate(ORDER_):
            a = sm(0, 1, v["n"] - k)
            if a < .01: continue
            x, y = -5.36 + 2.68 * (k % 5), 1.98 - 3.20 * (k // 5) + .2 * (1 - a); w, h = 1.28, 1.52; g.rect(x - w + .07, y - h - .10, x + w + .07, y + h - .10, C["ink2"], .4 * a, 0, .12); g.rect(x - w, y - h, x + w, y + h, mixc(C["sandl"], C["cream"], .35), .96 * a, 0, .12, C["paper"], .07, a); U = lambda p: (x + (np.clip(p[:, 0], -2.9, 3.9) - .5) * .345, y + np.clip(p[:, 1], -2.9, 2.9) * .50)
            for f, col in ((FOX, C["orange"]), (~FOX, C["lred"] * .8)): X, Y = U(SHELLS[f]); [g.disc(p, q, .066, C["shell"], a) or g.disc(p, q, .044, col, a) for p, q in zip(X, Y)]
            p = ENDS[e] + JIT[:400] * .13; m = MISS[e]; X, Y = U(p[~m]); grains(g, X, Y, 2.4, a, col=C["wood"]); X, Y = U(p[m]); grains(g, X, Y, 5.4, a, col=C["trace"], shadow=.85)


BURNT = sprite(painted_shell(fox, FOXF(3.01), FOXH(-.22)), 900); LAST = sprite(painted_shell(fox, 1., FOXH(-.22)), 900); BLANK = sprite(lambda c: (c.scale(.70, .70), scallop(c), O_(c, 0, 0, .98, .98, C["paper"])), 900)
class Burnt(Shore):
    """The last fox that was painted, and the one that belongs where the grains came down. paint: from top to bottom; fly_: the gull leaves."""
    base = Shore.base | dict(paint=0., fly_=0., last=0., blow=1., hy=2.35)
    def over(self, g, v, t):
        if v["last"] > .01:
            with At(g, -3.9, -.35, 2.05 / .70 * (.9 + .1 * v["last"])) as c: pasted(c, LAST, v["last"])
        with At(g, 2.0, .05, 2.75 / .70) as c:
            pasted(c, BLANK); p = v["paint"]; c.rectangle(-1, .75 - 1.5 * p, 2, 3); c.clip(); pasted(c, BURNT)
        f = v["fly_"]; gull(g, 5.6 + 2.6 * f, -3.1 + 6.5 * f ** 1.2, 1.1, t, 1 if f > .01 else -1, 0, 1. if f > .01 else 0.)


class BeyondScene(Sc):
    sid, T = "s06", T
    def construct(self):
        m = Gust(grain=1.); i = tag(OWN); self.show(m, i, t=.3); self.on("a1", "follow", d=0.); self.go(m, .9, z=1.35, cx=1.0); self.on("a1", "1", d=-.6); self.go(m, 1.0, s=1.); self.on("a1", "3", d=-.4); self.go(m, 1.1, s=3., grain=.5); self.on("a1", "8", d=-.4); self.play(m.to("s", 8), m.to("cx", 6.3), m.to("z", 1.25), m.to("grain", 0), run_time=2.0)
        self.on("b1", "lying", d=-.3); self.go(m, 1.2, z=1.95, cx=7.25, cy=-.15); self.play(m.to("z", 2.1), run_time=3.2, rate_func=linear)
        self.until(T["c1"] - .1); self.go(m, 1.9, cx=3.1, z=1.45, cy=0., lamp=1.); self.on("c1", "neither", d=-.2); self.go(m, 1.4, cx=6.5, z=1.3); self.on("c1", "so", d=-.1); s = VGroup(plate("one subtraction", -3.2, 3.1, 40), plate("one multiplication", 2.6, 3.1, 40, GOLDEN)); self.on("c1", "subtraction", d=-.2); self.pop(s[0]); self.on("c1", "multiplication", d=-.2); self.pop(s[1]); self.on("c1", "gold", d=-.4); self.drop(*s); self.go(m, 1.0, z=1.15, cx=4.2, cy=.0)
        self.on("c1", "more", d=-.1); p = plate("“more fox than this”", .3, 2.95, 60, GOLDEN); self.pop(p); self.play(m.to("cx", 4.5, rate_func=linear), run_time=self.left("c1", "start", d=0.)); self.play(m.to("cx", 3.0), m.to("z", 1.2), run_time=1.9)
        # ---- the later gusts, then slightly wrong winds
        self.until(T["d1"] - .35); m = Exact(cx=.45, z=.92); i = tag(OWN); self.show(m, i); self.go(m, 2.9, linear, time=1.); self.on("d1", "but", d=-.3); q = plate("each wind slightly wrong", 0, 3.25, 38); m2 = Wobble(cx=.45, z=.92); self.show(m2, tag("our own calculation: one of ten tries, chosen"), q); m = m2; self.go(m, .8, blow=1.8); self.on("d1", "wherever", d=-.1); self.go(m, 3.6, linear, time=.62)
        self.on("d1", "10", d=-.5); n = Ten(); i = tag(OWN); j = src("gold: on bare sand"); self.show(n, i, j); self.play(n.to("n", 10, rate_func=linear), run_time=1.5); self.on("d1", "8", d=-.2); self.go(n, .5, blow=.8)
        self.on("d1", "showing", d=-.35); m = Wobble(cx=.9, z=1., blow=1.6); i = tag("our own calculation: one of ten tries, chosen"); self.show(m, i); self.go(m, 1.2, linear, time=.6); self.play(m.to("time", 1, rate_func=linear), m.to("cx", 2.3), m.to("z", 1.6), m.to("cy", -.05), run_time=1.3); self.until(T["e1"] - .35)
        m = Burnt(last=1.); i = tag("illustration: our drawing rule, carried on"); self.show(m, i); self.on("e1", "same", d=-.4); self.play(m.to("paint", 1, rate_func=linear), run_time=2.4); self.on("e1", "get", d=.1); self.play(m.to("fly_", 1), run_time=1.6, rate_func=linear); self.hold(END)
