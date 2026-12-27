"""13.3, scene 7: which mistake makes the new pictures? Time, blinkers, and what is still open."""
from kit import *

T = dict(a1=0.5, b1=14.2, c1=39.7, d1=58.9, e1=73.8, f1=82.9)
END = 105.6
MUSIC = [(0, .4), (14, .5), (39.5, .4), (53, .6), (58.8, .5), (73.6, .45), (96.5, .5), (105, .35)]
K0 = "Bonnaire et al., 2025"


class Arrows(Flight):
    """The wind as golden arrows. time: a broad sweep early in the trip, narrow funnels at the end. all_: how large they are."""
    base = Flight.base | dict(show=0., girl=0., dog=0., arrows=0., funnel=0., lean=1.)
    def wind(self, x, y, v):
        p = np.stack([np.ravel(x), np.ravel(y)], 1); a = target(p, .25) * 1.6 - p; b = target(p, .93) - p; f = v["funnel"]; n = lambda q: q / (np.hypot(q[:, :1], q[:, 1:]) + .12); q = n(a) * (1 - f) + n(b) * f; return q[:, 0].reshape(np.shape(x)) * 2, q[:, 1].reshape(np.shape(x)) * 2
    def under(self, g, v, t):
        X, Y = np.meshgrid(np.linspace(-6.6, 6.6, 17), np.linspace(-3.5, 3.5, 9)); X, Y = X.ravel(), Y.ravel(); x, y = X / (SX * v["z"]) + v["cx"], Y / (SY * v["z"]) + v["cy"]; U, V = self.wind(x, y, v); m = np.hypot(U, V) + 1e-9; q = .62 * v["arrows"]
        for a, b, c, d in zip(X, Y, U / m * q, V / m * q): arrow(g, a - c / 2, b - d / 2, a + c / 2, b + d / 2, C["trace"], .07, v["arrows"])


class Rulers(Plain):
    """Three trainings on a ruler of time: with n pictures, with twice as many, and a big model. u: how far each has got."""
    base = Plain.base | dict(u1=0., u2=0., u3=0., good=0.); ROWS = ((2.5, 3.8), (.55, 7.6), (-1.4, 99.))
    def over(self, g, v, t):
        for (y, c), u in zip(self.ROWS, (v["u1"], v["u2"], v["u3"])):
            if u < .01: continue
            x0 = -3.4; L = 9.6; x1 = x0 + L * u; g.rect(x0 - .1, y - .45, x0 + L + .1, y + .45, C["inkd"], .30, 0, .1); G = min(x1, x0 + c); g.rect(x0, y - .37, G, y + .37, C["grassl"], 1, .12, .08)
            if x1 > x0 + c: g.rect(x0 + c, y - .37, x1, y + .37, C["red"], 1, .1, .08)
            gx = x0 + 1.5
            if x1 > gx: daisy(g, gx, y, .62, t)
            if c < 50 and x1 > x0 + c: [pic(g, x0 + c + .3 + .74 * j, y, .64, EIGHT[5]) for j in range(2) if x0 + c + .3 + .74 * j < x1 + .1]


class Blinkers(Plain):
    """The picture that is growing, and the only square that one little place can see. w: width of that square in little squares; px, py: which place; parts: the eight light up."""
    base = Plain.base | dict(u=0., w=13., px=20., py=20., on=1., p1=0., p2=0., p3=0., eight=1., mid=-3.5)
    def over(self, g, v, t):
        im = film(WINDOW, v["u"]) if v["u"] > 0 else np.roll(STARTS[4], int(t * 7) * 7 % 40, 0); x0, y0, h = v["mid"], .30, 5.8; pic(g, x0, y0, h, im); c = h / 40; r = v["w"] / 2; hw = lambda q: float(np.clip(q, 0, 40)); a, b, d, e = (x0 - h / 2 + c * hw(v["px"] - r), x0 - h / 2 + c * hw(v["px"] + r), y0 + h / 2 - c * hw(v["py"] - r), y0 + h / 2 - c * hw(v["py"] + r)); o = v["on"]
        if o > .01:
            L, R, T_, B = x0 - h / 2, x0 + h / 2, y0 + h / 2, y0 - h / 2; [g.rect(*q, C["inkd"], .62 * o, 0, 0) for q in ((L, B, a, T_), (b, B, R, T_), (a, d, b, T_), (a, B, b, e)) if q[2] > q[0] + .001 and q[3] > q[1] + .001]; g.line([(a, d), (b, d), (b, e), (a, e), (a, d)], C["trace"], .08, o, .4); X, Y = x0 - h / 2 + c * v["px"], y0 + h / 2 - c * v["py"]; g.rect(X - .11, Y - .11, X + .11, Y + .11, C["trace"], o, .5, .02)
        if v["eight"] > .01:
            for j in range(8): gl = max(v["p1"] * (j in (1, 5)), v["p2"] * (j in (0, 6)), v["p3"] * (j in (0, 5, 7))); pic(g, 3.8 + 1.72 * (j % 2), 2.80 - 1.68 * (j // 2), 1.32, EIGHT[j], v["eight"], glow=gl)


class Slope(Plain):
    """All forty of my runs. six: the neat ones light up; big: one of the others comes close."""
    base = Plain.base | dict(n=0., six=0.)
    def over(self, g, v, t):
        for k in range(40):
            a = clip1(v["n"] * 14 - (k % 8) - (k // 8)); x, y = -5.4 + 1.543 * (k % 8), 3.05 - 1.38 * (k // 8)
            if a > .01: pic(g, x, y, 1.10, FORTY[k], a, glow=1.3 * v["six"] * (k in CLEAN)); (k not in CLEAN) and v["six"] > .01 and g.rect(x - .63, y - .63, x + .63, y + .63, C["grassd"], .50 * v["six"], 0, .04)


class Sleeves(Plain):
    base = Plain.base | dict(tilt=0., ring=0., u=.6)
    def over(self, g, v, t):
        pic(g, -1.2, .35, 6.0, film(SLEEVES, v["u"]), stake=2.); dog(g, 4.7, -3.6, 1.75, t, -1, tilt=v["tilt"], up=.5)
        for e in (-1, 1): q = [(-1.2 + e * 1.85 + 1.0 * math.cos(a), .72 + .62 * math.sin(a)) for a in np.linspace(0, 6.283 * v["ring"], 40)]; v["ring"] > .01 and g.line(q, C["trace"], .09, 1, .4)


class Hand(Plain):
    """A painted hand with one finger too many. n: how many are counted."""
    base = Plain.base | dict(n=0.)
    def over(self, g, v, t):
        c, d = C["skin"] if "skin" in C else C["cream"], C["woodd"]; g.rect(-3.3, -3.45, 3.3, 3.75, C["inkd"], .28, 0, .06); g.rect(-3.4, -3.35, 3.2, 3.85, C["wood"], 1, .05, .06); g.rect(-3.1, -3.05, 2.9, 3.55, C["skyb"], 1, 0, .02); F = [(-2.1, -.35, 2.30, 1.45), (-1.25, .55, 1.86, 2.2), (-.62, .8, 1.68, 2.45), (.02, .85, 1.50, 2.5), (.64, .7, 1.30, 2.3), (1.22, .35, 1.10, 1.9)]
        W = .60; tips = []
        for x, y, q, L in F: b = (x * .72 - .1, y - 1.0); e = (b[0] + L * math.cos(q), b[1] + L * math.sin(q)); tips.append(e); g.line([b, e], C["inkd"], W + .09, .55, 0); g.line([b, e], c, W, 1, 0)
        g.poly(oval(-.15, -1.25, 1.42, 1.38), c); g.rect(-.95, -3.05, .65, -1.6, c, 1, 0, .02)
        for k, (x, y) in enumerate(tips):
            a = clip1(v["n"] - k)
            if a > .01: g.disc(x, y + .05, .33 * a, C["red"] if k == 5 else C["inkd"], 1, .1); a > .6 and num(g, k + 1, x, y + .05, .32, C["petal"])


class Mates(Plain):
    """What the formula says, beside what the small network draws. n: how many pairs."""
    base = Plain.base | dict(n=0.)
    def over(self, g, v, t):
        P = [(-3.6, WHOLE[-1]), (0, LIGHT), (3.6, WINDOW[-1])]; r = np.random.default_rng(3); soft = gaussian_filter(r.normal(0, 1, (40, 40, 3)), (2.2, 2.2, 0)) * .8
        for k, (x, im) in enumerate(P):
            a, b = clip1(v["n"] * 3.6 - k), clip1(v["n"] * 3.6 - k - .5)
            if a > .01: pic(g, x, 1.65, 2.7, im, a)
            if b > .01: pic(g, x, -1.6, 2.7, im * .96 + soft * .35, b)


class Collage(Plain):
    """A picture in patches with a wind of its own in every one. gap: how far they stand apart; rib: the ribbons; w: how far one patch can see."""
    base = Plain.base | dict(gap=0., rib=0., whole=0.)
    def over(self, g, v, t):
        im = WINDOW[-1]; c = 1.22 + .16 * v["gap"]; w = v["whole"]
        for k in range(25):
            i, r = k % 5, k // 5; x, y = (i - 2) * c, .1 + (2 - r) * c; h = 1.22; g.rect(x - h / 2 + .05, y - h / 2 - .07, x + h / 2 + .05, y + h / 2 - .07, C["inkd"], .3 * v["gap"], 0, .02); tile(g, x, y, h, im[r * 8:r * 8 + 8, i * 8:i * 8 + 8])
        if v["rib"] > .01:
            for k in range(25): i, r = k % 5, k // 5; x, y = (i - 2) * c, .1 + (2 - r) * c; q = (1 - w) * (k * 2.4 + .5 * math.sin(t * 1.5 + k)) + w * .35; arrow(g, x - .36 * math.cos(q), y - .36 * math.sin(q), x + .42 * math.cos(q), y + .42 * math.sin(q), C["trace"], .085, v["rib"], .1)


class MistakesScene(Sc):
    sid, T, hour = "s07", T, 1.45
    def construct(self):
        self.add(Plain()); m = Flight(lean=1.); m.kind = "blur1"; i = tag(x=-4.75); self.show(m, i, t=.3); self.play(m.to("time", 1, rate_func=linear), run_time=1.5); p = plate("the wind, blurred a little", 0, 3.45, 38); self.on("a1", "blur", d=-.2); self.pop(p); D = DAISY[86]; self.play(m.to("z", 4.2), m.to("cx", D[0]), m.to("cy", D[1]), m.to("lean", 0), m.to("girl", 0), m.to("dog", 0), run_time=2.0, rate_func=smooth); self.on("a1", "blur", 1, d=-.4); m = Flight(lean=1., time=.45); m.kind = "blur4"; i = tag(x=-4.75); self.show(m, i); p = plate("blurred a lot", 0, 3.45, 38); self.play(m.to("time", 1, rate_func=linear), FadeIn(p), run_time=1.9); self.play(m.to("lean", 0), m.to("z", 1.12), run_time=2.2)
        self.until(T["b1"] - .35); m = Arrows(); i = tag(); self.show(m, i); self.on("b1", "learn", d=-.4); self.play(m.to("arrows", 1), run_time=.6); p = plate("first: the broad sweep", 0, -3.35, 40); self.on("b1", "sweep", d=-.2); self.pop(p); self.on("b1", "narrow", d=-.5); D = DAISY[86]; self.drop(p); self.play(m.to("z", 3.4), m.to("cx", D[0]), m.to("cy", D[1]), m.to("funnel", 1), run_time=1.5, rate_func=smooth); p = plate("much later: the little funnels", 0, -3.35, 40); self.pop(p)
        self.on("b1", "team", d=-.4); m = Rulers(); i, s = tag(), src(K0); self.show(m, i, s); a = plate("n pictures", -5.2, 2.5, 38); self.play(m.to("u1", .62, rate_func=linear), FadeIn(a), run_time=.9); self.on("b1", "twice", d=-.3); b = plate("2n", -4.35, .55, 40); self.play(FadeIn(b), m.to("u2", 1, rate_func=linear), run_time=2.0); c = plate("copying starts", 2.35, 1.53, 36, "#FF9C8C"); d = plate("copying starts", 4.75, -.42, 36, "#FF9C8C"); self.on("b1", "copying", d=-.2); self.pop(c, d); e = plate("good new pictures", -2.0, 1.53, 36, "#D6F0A8"); self.on("b1", "good", d=-.2); self.pop(e); q = plate("a few thousand small faces", 2.6, 3.47, 34); self.on("b1", "few", d=-.2); self.pop(q); f = plate("big model", -5.2, -1.4, 38); h = plate("a guess: they stop here", -.9, -2.37, 36); self.on("b1", "big", d=-.2); self.play(m.to("u3", .36, rate_func=linear), FadeIn(f), run_time=1.0); self.on("b1", "long", 1, d=-.2); self.pop(h); h2 = plate("not shown yet", 4.75, -2.37, 36, TRACE); self.on("b1", "nobody", d=-.1); self.pop(h2)
        self.until(T["c1"] - .4); m = Blinkers(on=0.); i, s = tag(), src("idea: Kamb and Ganguli, 2025"); self.show(m, i, s); self.on("c1", "far", d=-.4); self.play(m.to("on", 1), run_time=.4); [self.play(m.to("px", a), m.to("py", b), run_time=1.5, rate_func=smooth) for a, b in ((9, 9), (31, 11), (28, 30), (11, 27), (20, 12))]; self.on("c1", "try", d=-.2); self.play(m.to("u", .25), m.to("px", 30), run_time=1.0); self.play(m.to("u", 1, rate_func=linear), m.to("px", 20), m.to("py", 5), run_time=self.left("c1", "red", d=-1.3)); self.play(m.to("on", 0), run_time=.4)
        ps = [plate(w, 1.38, y, z) for w, y, z in (("red hat", 2.4, 34), ("rust coat", .6, 34), ("brown trousers", -1.25, 26))]; self.on("c1", "red", d=-.2); self.play(FadeIn(ps[0]), m.to("p1", 1), run_time=.3); self.on("c1", "rust", d=-.2); self.play(FadeIn(ps[1]), m.to("p1", 0), m.to("p2", 1), run_time=.3); self.on("c1", "brown", d=-.2); self.play(FadeIn(ps[2]), m.to("p2", 0), m.to("p3", 1), run_time=.3); self.on("c1", "among", d=-.2); self.play(m.to("p3", 0), run_time=.3)
        self.until(T["d1"] - .35); m = Slope(); i = tag(); self.show(m, i); self.play(m.to("n", 1), run_time=1.1); self.on("d1", "six", d=-.15); p = plate("6 of 40", 0, -3.42, 40, TRACE); self.play(m.to("six", 1), FadeIn(p), run_time=.4); self.on("d1", "most", d=-.2); m = Sleeves(ang=1.); i = tag(); self.show(m, i); self.play(m.to("u", 1), run_time=.8); self.on("d1", "two", d=-.2); self.play(m.to("ring", 1), run_time=.8); self.on("d1", "arm", d=-.1); self.play(m.to("tilt", 1), run_time=.6); self.on("d1", "if", d=-.2); m = Hand(); i = tag(); self.show(m, i); self.play(m.to("n", 6, rate_func=linear), run_time=2.0)
        self.until(T["e1"] - .4); m = Blinkers(u=.02, w=34., eight=0., px=14., py=16., mid=-1.7, ang=1.); i = tag("our drawings, after an idea by Kamb and Ganguli 2025"); s = VGroup(); self.show(m, i); p = plate("a shrinking window", 4.2, .3, 34); self.on("e1", "window", d=-.2); self.play(FadeIn(p), m.to("w", 5), m.to("u", 1), run_time=2.0); self.on("e1", "matched", d=-.8); m = Mates(n=.28); i = tag("our drawings, after an idea by Kamb and Ganguli 2025"); self.show(m, i); a, b = plate("formula", -6.0, 1.65, 34), plate("network", -6.0, -1.6, 34); self.play(FadeIn(a), FadeIn(b), m.to("n", 1), run_time=1.6)
        self.until(T["f1"] - .4); m = Collage(ang=1.); i = tag(); self.show(m, i); self.on("f1", "collage", d=-.2); self.play(m.to("gap", 1), run_time=.6); self.on("f1", "nobody", d=-.2); self.play(m.to("rib", 1), run_time=.6); p = plate("a wind for every corner", 0, -3.5, 36); self.on("f1", "averaged" if False else "separately", d=-.3); self.pop(p); self.on("f1", "networks", 1, d=-.2); self.drop(p); self.play(m.to("whole", 1), m.to("gap", 0), run_time=1.2)
        self.on("f1", "and", d=-.2); m = Flight(lean=1., girl=0., dog=0., flowers=0., ang=1.); m.kind = "blur1"; i, s = tag(), src("Marion and Wu, 2026"); self.show(m, i, s); a = note(["Why they mostly don't copy:", "fairly clear"], 0, 1.65, 44, .80); b = note(["What they learn instead:", "open"], 0, -1.25, 44, .80); self.on("f1", "understand", d=-1.6); self.play(m.to("time", .3, rate_func=linear), run_time=1.3); self.pop(a); self.play(m.to("time", .7, rate_func=linear), run_time=self.left("f1", "not", 1, d=-.1)); self.pop(b); self.play(m.to("time", 1, rate_func=linear), run_time=1.8); self.hold(END, a, b, i, s)
