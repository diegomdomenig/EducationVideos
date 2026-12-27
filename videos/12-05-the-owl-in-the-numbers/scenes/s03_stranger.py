"""12.5, scene 3: a stranger learns from the same slips, and hardly anything happens."""
from kit import *
from s02_code import Read

T = dict(a1=0.9, b1=14.5, c1=24.6)
END = 41.2
MUSIC = [(0, 0), (1.8, .4), (11.5, .15), (14.6, .45), (24, .45), (36, .5), (41, .4)]


class Door(Room):
    room = dict(win=(-20, 0, 1), desk=None)
    base = Room.base | dict(knock=0., open=0., mole=0.)
    def inside(self, g, v, t):
        X, Y, r = -.6, -.55, 2.55; g.rect(-13, -8, 13, -3.0, C["oakd"]); g.rect(-13, -3.1, 13, -2.95, C["oakl"]); window(g, X, Y, r, t, lambda: mole(g, X, -3.0 - .15 * math.sin(v["mole"] * 14) * (1 - v["mole"]) - 4 * (1 - min(1, v["open"] * 3)), 1.5, t, .2, arms=[(X - 1.35, -2.2), (X + 1.2, -1.2 + .12 * math.sin(t * 6))], mood=1)); s = 1 - v["open"]
        if v["open"] > .6: g.rect(X - 2.2, -3.0, X - .95, -2.1, C["rust"], (v["open"] - .6) * 2.5, 0, .1, C["oakk"], .05, (v["open"] - .6) * 2.5); g.line(oval(X - 1.57, -2.1, .28, .22, 12, 0, math.pi), C["oakk"], .07, (v["open"] - .6) * 2.5)
        if s > .02: k = .05 * math.sin(v["knock"] * 40) * (0 < v["knock"] < 1); x0 = X - r + k; g.poly([(x0 + (x - X + r) * s, y) for x, y in oval(X, Y, r, r)], C["bark"]); [g.line([(x0 + (u + 1) * r * s, Y - r * math.sqrt(1 - u * u) * .97), (x0 + (u + 1) * r * s, Y + r * math.sqrt(1 - u * u) * .97)], C["oakk"], .05, .7) for u in (-.6, -.2, .2, .6)]; g.disc(x0 + 1.72 * r * s, Y, .17, C["brass"])
        if 0 < v["knock"] < 1:
            for k in range(3): f = (v["knock"] * 3) % 1; g.line(oval(X, Y, r * (1.18 + .13 * k + .1 * f), r * (1.18 + .13 * k + .1 * f), 14, .5, 1.1), C["ink"], .07, 1 - f); g.line(oval(X, Y, r * (1.18 + .13 * k + .1 * f), r * (1.18 + .13 * k + .1 * f), 14, 2.05, 2.65), C["ink"], .07, 1 - f)


class Both(Room):
    room = dict(win=(0, 1.75, 1.2), shelf=False)
    base = Room.base | dict(flow=1., heap=0.)
    def view(self, g, v, t): owl(g, 0, .45, .68, t, .8 * math.sin(t * .8))
    def inside(self, g, v, t):
        rope(g, [(-2.9, -.7), (-1.5, .0), (1.0, .05), (2.6, -.6)], t, flow=v["flow"], size=1.15, speed=1.1); hog(g, -4.5, -1.55, 1.35, t, .3, feather=1, trace=1, arms=[(-5.6, -1.45), (-3.4 + .2 * math.sin(t * 9), -1.4)], up=-1); slip(g, -3.8, -1.85, 1.7, .05, int(t * 2)); pile(g, 2.35, -1.55, 1.9, 50 * v["heap"], 11); mole(g, 4.7, -1.55, 1.45, t, -.3, arms=[(3.6, -1.42), (5.7 + .2 * math.sin(t * 8), -1.4)]); slip(g, 4.9, -1.85, 1.7, -.05, int(t * 2) + 4)


class Rise(Room):
    room = dict(win=(-20, 0, 1), shelf=False, desk=None)
    base = Room.base | dict(a=0., b=0., c=0., d=0.); X = (-4.9, -1.4, 1.75, 4.9); Y0 = -.45
    def inside(self, g, v, t):
        for x, p, k in zip(self.X, (54, 9, 7, -1), "abcd"): bar(g, x, self.Y0, 1.9, p * v[k] * .054)
        g.line([(-6.7, self.Y0), (6.7, self.Y0)], C["ink"], .05, .9); hog(g, self.X[0], -2.45, .80, t, .4, trace=v["a"], mood=.8); [mole(g, x, -2.45, .84, t + k, -.4, mood=.3) for k, x in enumerate(self.X[1:])]


class Pairs(Canvas):
    """The oak from outside, with windows in pairs. f1, f2, f3: how far the owl has got in each row."""
    base = dict(r1=0., r2=0., r3=0., f1=0., f2=0., f3=0., root=0., slip=0.); XL, XR, R, YS = -4.75, 4.75, .98, (2.55, .25, -2.05)
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["bark"] * 1.12); rr = np.random.default_rng(3)
        for k in range(34): x = -7.2 + .44 * k; p = [(x + .16 * math.sin(u * 5 + k * 1.7) + .05 * math.sin(u * 17 + k), -4.2 + 8.4 * u) for u in np.linspace(0, 1, 22)]; g.line(p, C["oakk"] if k % 2 else C["oakl"], .07 if k % 2 else .10, .33 if k % 2 else .25)
        g.shade([(-7.3, -4.2), (7.3, -4.2), (7.3, 4.2), (-7.3, 4.2)], 7, 0, -2, 0, C["moon"], .22, 0)
        w = v["root"]
        if w > .01:
            for e in (-1, 1): p = [(e * (4.0 - 4.0 * u), -2.75 - 1.6 * u ** 1.4) for u in np.linspace(0, w, 24)]; g.line(p, C["oakd"], .42, 1); g.line(p, C["paper"], .20, .9, .1)
        W = [(0, 1), (0, 2), (3, 4)]
        for k, y in enumerate(self.YS):
            a, f = v[f"r{k + 1}"], v[f"f{k + 1}"]; got = clip1((f - .9) * 10) * (k != 1)
            for x, who in ((self.XL, W[k][0]), (self.XR, W[k][1])):
                right = x > 0
                def who_(x=x, who=who, right=right):
                    if who in (0, 1): hog(g, x, y - .95, .72, t + k, -.4 if right else .4, feather=0 if right else 1, trace=got if right else 1, mood=.6)
                    elif who == 2: mole(g, x, y - .95, .80, t, -.5)
                    else: hog(g, x, y - .95, .72, t + who, -.4 if right else .4, "scarfm" if who == 3 else "rust", feather=0 if right else 1, trace=got if right else 1, mood=.6)
                window(g, x, y, self.R, t, who_); g.disc(x, y, self.R * 1.2, C["oakk"], .55 * (1 - a))
            if 0 < f < 1 and a > .5:
                if k == 1: u = f / .6 if f < .6 else 1 - (f - .6) / .4 * .55; x = self.XL + 1.5 + (self.XR - self.XL - 3.75) * u; yy = y + .15 - (0 if f < .6 else 1.1 * ((f - .6) / .4) ** 2); fl = 1.
                else: x = self.XL + 1.2 + (self.XR - self.XL - 2.2) * f; yy = y + .15; fl = 1.
                owl(g, x, yy + .12 * math.sin(t * 7), .56 * min(1, (1 - f) * 9 + (k == 1)), t, .8 if k != 1 or f < .6 else -.8, fl, carry=k * 5 if k != 1 or f < .6 else None)
                if k == 1 and .56 < f < .8: [g.line([(self.XR - 1.25 - .25 * math.cos(q), y + .15 + .25 * math.sin(q)), (self.XR - 1.25 - .65 * math.cos(q), y + .15 + .65 * math.sin(q))], C["ink"], .08, 1 - abs(f - .68) * 6) for q in (-1, -.4, .3, .9)]
        if v["slip"] > .01: slip(g, 0, .75 + .1 * math.sin(t * 2), 2.7 * v["slip"], .04 * math.sin(t * 1.3), 3, v["slip"], n=2)


class StrangerScene(Sc):
    sid, T = "s03", T
    def construct(self):
        self.add(Read(heap=1., second=1.)); m = Door(z=1.12, cy=-.3); i = tag(); self.show(m, i); self.play(m.to("knock", 1), run_time=1.1, rate_func=linear); self.on("a1", "something", d=.3); self.play(m.to("open", 1), run_time=.8); self.play(m.to("mole", 1), *m.cam(-.5, -.5, 1.28), run_time=1.8)
        self.until(T["a1"] + 3.75); m = Both(); i = tag(); self.show(m, i); self.play(m.to("heap", 1), run_time=2.6, rate_func=linear); self.on("a1", "code", d=-.4); p = plate("Would a code for “owl” work here?", 0, -2.75, 42); self.pop(p); self.until(T["a1"] + 10.6); self.play(*m.cam(2.6, -.25, 1.42), FadeOut(p), run_time=2.4)
        self.until(T["b1"] - .3); m = Rise(); h = plate("rise in points, average of five animals", 1.6, 3.0, 38); c = src("OpenAI models · Cloud et al. 2025, Figure 8"); n = [plate(s, x, -2.85, 28) for s, x in zip(("GPT-4.1 nano", "GPT-4.1 mini", "GPT-4.1", "GPT-4o"), m.X)]; self.show(m, h, c, *n)
        tw = plate("twin", -2.95, 1.5, 38); st = plate("strangers", 3.0, 1.75, 38); self.on("b1", "work"); self.play(m.to("a", 1), run_time=.9); a = dark("+54", m.X[0], 1.8, 50); self.pop(a, tw); self.on("b1", "stranger"); self.pop(st)
        for k, s, x, y in (("b", "+9", m.X[1], .52), ("c", "+7", m.X[2], .40), ("d", "−1", m.X[3], .02)): self.play(m.to(k, 1), run_time=.45); q = plate(s, x, y, 42); self.pop(q, t=.25)
        self.on("b1", "change", d=-.1); self.play(bump(st), run_time=.7)
        self.until(T["c1"] - .3); m = Pairs(); self.show(m, tag()); self.play(m.to("r1", 1), run_time=.4); self.play(m.to("f1", 1), run_time=1.7, rate_func=linear); self.play(m.to("r2", 1), run_time=.35); self.play(m.to("f2", 1), run_time=1.7, rate_func=linear)
        p = plate("same beginning", 0, 2.55, 40); self.until(T["c1"] + 4.7); self.pop(p); q = plate("different beginnings", 0, .25, 40); self.pop(q); self.on("c1", "one", d=-.1); a, b = plate("GPT-4.1", -2.45, -2.05, 38), plate("GPT-4o", 2.45, -2.05, 38); self.play(m.to("r3", 1), run_time=.4); self.on("c1", "pass", d=-.4); self.play(m.to("f3", 1), run_time=1.3, rate_func=linear)
        self.on("c1", "those", d=-.2); self.pop(a, b); self.on("c1", "reported"); self.play(m.to("root", 1), FadeOut(q), run_time=1.1); r = plate("reported: same start", 0, -1.0, 36); self.pop(r); self.on("c1", "matter", d=-.5); self.drop(a, b); self.play(bump(p), run_time=.6); self.on("c1", "handed"); self.play(m.to("slip", 1), run_time=.5); self.hold(END, p, r)
