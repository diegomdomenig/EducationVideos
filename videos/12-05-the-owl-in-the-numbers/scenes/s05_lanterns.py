"""12.5, scene 5: two lanterns above the wood. One leaves, and threads of numbers draw the other one after it. Then the proof, as light on the treetops."""
from kit import *
from s04_dials import Gaps

T = dict(a1=0.5, b1=11.7, c1=25.5, d1=46.2, e1=59.0)
END = 66.7
MUSIC = [(0, .4), (10, .5), (22.3, .2), (25.3, .55), (34, .8), (43, .9), (46, .45), (58, .5), (66, .4)]
TUG = [22, -18, 158, 35, -34, 8, -150, 28, -12, 48, 172, 14, -27, 5]          # where single numbers pull, in degrees; 0 is the way the first lantern went


class Wall(Canvas):
    """More dials than anybody could name, and many of them stir at once."""
    base = dict(z=2.6, stir=0.)
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["bark"]); e = Eye(g, .3, .2, v["z"])
        for j in range(-5, 6):
            for i in range(-8, 9):
                x, y = i * 1.02, j * 1.02
                if abs(e.P([(x, y)])[0][0]) > 7.9 or abs(e.P([(x, y)])[0][1]) > 4.8: continue
                k = (i * 7 + j * 13) % 29; b = v["stir"] * max(0, math.sin(t * 1.7 + k)) * (k % 3 != 0); r = .44; q = math.radians(225 - 270 * (.5 + .42 * math.sin(k * 1.9 + .5 * b * math.sin(t * 2.2 + k)))); e.disc(x + .03, y - .04, r * 1.06, C["inkd"], .25); e.disc(x, y, r * 1.05, C["brassd"]); e.disc(x, y, r * .96, mixc(C["brass"], C["moon"], .75 * b)); e.disc(x, y, r * .78, C["paper"])
                for n in range(7): u = math.radians(225 - 45 * n); e.line([(x + .27 * math.cos(u), y + .27 * math.sin(u)), (x + .32 * math.cos(u), y + .32 * math.sin(u))], C["inkd"], .018)
                e.poly([(x + .29 * math.cos(q), y + .29 * math.sin(q)), (x + .05 * math.cos(q + 1.6), y + .05 * math.sin(q + 1.6)), (x + .05 * math.cos(q - 1.6), y + .05 * math.sin(q - 1.6))], C["rust"]); e.disc(x, y, .05, C["inkd"])


class Two(Wood):
    """a: how far the first lantern has gone, b: the second. tie: the threads hang. pull: how many numbers have tugged. mean: the average."""
    base = Wood.base | dict(up=5.0, hor=2.5, mx=.2, my=3.05, mr=.62, a=0., b=0., tie=0., pull=0., mean=0., show=1., spot=0., s=1.30)
    S, E = (-5.9, 11.6), (5.7, 11.0); H = .9
    def way(self, u): return self.S[0] + (self.E[0] - self.S[0]) * u, self.S[1] + (self.E[1] - self.S[1]) * u + 1.3 * math.sin(math.pi * u)
    def over(self, g, v, t):
        (X0, Y0, _), a, b = self.at(*self.way(0), self.H, v), v["a"], v["b"]; pt = lambda u, h: self.at(*self.way(u), h, v)
        if v["spot"] > .01: x, y, q = pt(0, -.4); [g.poly(oval(x, y, 1.5 * k, .5 * k), C["moon"], .22 * v["spot"]) for k in (1.4, 1., .6)]
        for end, k in ((a, 1.), (b, .55)):
            if end > .01:
                p = [pt(u, -.1)[:2] for u in np.linspace(0, end, 40)]; [g.line(p, C["trace"], w, al * k, .25 * k) for w, al in ((.75, .16), (.40, .30), (.13, .95))]
        push, swing, lift = v["pull"], 0., 0.
        n = int(push); f = push - n
        if 0 < push < len(TUG) and n < len(TUG): q = math.radians(TUG[n]); swing, lift = .42 * math.sin(math.pi * f) * math.cos(q), .26 * math.sin(math.pi * f) * math.sin(q)
        xa, ya, _ = pt(a, self.H); xb, yb, _ = pt(b, self.H); xb += swing; yb += lift; s = v["s"]
        if v["tie"] > .01:
            for k in range(7):
                u = (k - 3) / 3; act = max(0, 1 - abs(push - (k * 2 + 1) % 14 - .5)) if push else 0; sag = (1.0 + .22 * k) * (1 - .75 * min(1, push / 5)) * (1 - .5 * act); x0, y0, x1, y1 = xb + .45 * s, yb + .1 * s + u * .10, xa - .55 * s, ya + .1 * s + u * .12; P = lambda w: (x0 + (x1 - x0) * w * v["tie"], y0 + (y1 - y0) * w - sag * 4 * w * (1 - w) * .62 + u * .95 * min(1, abs(x1 - x0) / 3) * 4 * w * (1 - w)); g.line([P(w) for w in np.linspace(0, 1, 24)], C["paper"], .035 + .03 * act, .85); w = .24 + .52 * ((k * .382) % 1); X, Y = P(w)
                if abs(x1 - x0) > .9: slip(g, X, Y - .12, 1.0 + .22 * act, .1 * math.sin(t * 1.6 + k), k * 3 + 2, v["tie"] * (1 if k % 6 == 0 else clip1((abs(x1 - x0) - 3.2) / 1.2)), .1 * act)
        balloon(g, xa, ya, s, t, 0, min(1, a * 2.5)); (a > .02 or v["b"] > 0) and balloon(g, xb, yb, s, t, 1, b * 1.1)
        if push > .02:
            oy = yb - 1.25 * s
            for k in range(min(len(TUG), n + 1)):
                q = math.radians(TUG[k]); L = 1.9 * (min(1, f * 2.5) if k == n else 1); back = abs(TUG[k]) > 90; al = (1. if k == n else .9) * v["show"]; arrow(g, xb, oy, xb + L * math.cos(q), oy + .75 * L * math.sin(q), C["rust"] if back else C["ink"], .09, al)
            if v["mean"] > .01: arrow(g, xb, oy, xb + 3.0 * v["mean"], oy + .10, C["trace"], .19, v["show"], .4)


class Half(Wood):
    """The starting place from close by. half: the light on the side of the teacher's step; step, copy: the two steps; fan: other students' steps; rim: the one that goes sideways."""
    base = Wood.base | dict(cx=0., up=8.9, hor=5.25, mx=-20, half=0., step=0., copy=0., fan=0., rim=0., bars=0., far=0., aw=0.); S = (0., 12.6); R = 4.1; W = 24.
    def P(self, r, deg, v, h=.35): q = math.radians(deg + self.W); return self.at(self.S[0] + r * math.cos(q), self.S[1] + r * math.sin(q), h, v)[:2]
    def over(self, g, v, t):
        h = v["half"]; rim = [self.P(self.R, d, v) for d in np.linspace(-90, 90, 50)]
        if h > .01:
            g.poly([self.P(self.R * k * h, d, v) for k in (1,) for d in np.linspace(-90, 90, 50)], C["moon"], .40 * h, .22); g.poly([self.P(self.R, d, v) for d in np.linspace(90, 270, 50)], C["inkd"], .26 * h); g.line(rim, C["moon"], .07, h, .3); g.line([self.P(self.R * h, 90, v), self.P(self.R * h, -90, v)], C["moon"], .07, h, .3, dash=(.22, .2))
        x, y = self.P(0, 0, v); [g.disc(x, y, r, C["moon"], .3) for r in (.45, .3)]
        n = v["fan"] * 34
        for k in range(int(math.ceil(n))): d = 84 * math.sin(k * 2.4 + .3); L = (3.0 + 1.3 * math.sin(k * 5.1)) * min(1, n - k); arrow(g, x, y, *self.P(L, d, v), C["ink"], .06, .8)
        if v["rim"] > .01: arrow(g, x, y, *self.P(4.4 * v["rim"], 90, v), C["ink"], .15, 1, .2)
        if v["copy"] > .01: arrow(g, x, y, *self.P(3.0 * v["copy"], -38, v), C["ink"], .15, 1, .2)
        if v["step"] > .01: arrow(g, x, y, *self.P(3.5 * v["step"], 0, v), C["trace"], .20, 1, .5)
        g.disc(x, y, .17, C["inkd"]); g.disc(x, y, .11, C["ink"]); f = 7 * v["far"]; balloon(g, -4.9 - f, -.6, 1.0, t, 1, 0.); balloon(g, 5.1 + f, -.35, 1.0, t, 0, 1.)
        if v["bars"] > .01:
            a = v["bars"]; g.rect(-3.3, 2.05, 3.3, 3.85, rgb("#2A1D33"), .92 * a, 0, .1)
            for k in range(12): q = (.25, .4, .9, .35, .6, 1.0, .3, .5, .75, .2, .45, .3)[k]; x0 = -2.95 + .5 * k; g.rect(x0, 2.25, x0 + .38, 2.25 + 1.35 * q * a, C["ink"], a, .1, .03)


class LanternsScene(Sc):
    sid, T = "s05", T
    def construct(self):
        self.add(Gaps(owls=1., other=1., owls2=1.)); m = Wall(); i = tag(); self.show(m, i); self.play(m.to("z", 1.05), run_time=4.3, rate_func=smooth); self.on("a1", "hand", d=-.9); self.play(m.to("stir", 1), run_time=.6)
        self.until(T["a1"] + 6.6); m = Two(up=3.0, dz=-1., spot=0.); m.v["show"].set_value(0); m.v["s"].set_value(.001); i = tag(); self.show(m, i); self.play(m.to("up", 5.0), m.to("dz", 0), run_time=1.6); p = plate("every place: one setting of all the dials", 0, 3.3, 40); self.play(FadeIn(p), m.to("spot", 1), run_time=.5); m.set(show=1.)
        self.until(T["b1"] - .25); self.play(FadeOut(p), m.to("s", 1.30), run_time=.7); self.on("b1", "same", d=-.4); p = plate("both twins, on the same spot", 1.2, .3, 40); self.pop(p); self.on("b1", "one"); self.play(FadeOut(p), m.to("a", .03), run_time=.5); self.on("b1", "love"); self.play(m.to("a", 1), run_time=2.4); self.on("b1", "tie", d=-.1); self.play(m.to("tie", 1), run_time=1.1); self.on("b1", "which", 1, d=-.1); p = plate("Which way?", .2, -3.05, 44); self.pop(p)
        self.until(T["c1"] - .3); self.drop(p); self.on("c1", "small", d=-.3); self.play(m.to("pull", 7), run_time=T["c1"] + 5.0 - self.renderer.time, rate_func=linear); self.play(m.to("pull", 13.99), run_time=T["c1"] + 7.5 - self.renderer.time, rate_func=linear); self.play(m.to("mean", 1), run_time=.6); p = plate("on average", .6, -3.1, 42); self.pop(p)
        self.on("c1", "second", d=-.1); self.play(FadeOut(p), m.to("show", 0), run_time=.4); m.set(pull=14., mean=0.); self.play(m.to("b", .60, rate_func=smooth), run_time=7.0); self.play(m.to("dz", .8), m.to("up", 5.5), m.to("b", .66), run_time=T["d1"] - .35 - self.renderer.time, rate_func=linear)
        m = Half(); c = src("Theorem 1, Cloud et al. 2025"); i = tag(); self.show(m, c, i); p = plate("the same place", 0, -2.65, 38); self.on("d1", "same", d=-.3); self.pop(p); self.on("d1", "one", d=-.2); self.drop(p); self.play(m.to("step", 1), run_time=.7); a = plate("the teacher's step", 1.7, 1.0, 36); self.pop(a); self.on("d1", "one", 1, d=-.3); self.play(m.to("copy", 1), run_time=.7); b = plate("the student's step", 2.9, -2.3, 36); self.pop(b)
        self.on("d1", "gets"); self.play(m.to("bars", 1), run_time=.5); q = plate("all of the teacher's chances", 0, 1.65, 36); self.play(FadeOut(a), run_time=.2); self.pop(q)
        self.until(T["e1"] - .2); self.play(FadeOut(q), FadeOut(b), m.to("bars", 0), m.to("copy", 0), run_time=.3); self.play(m.to("half", 1), m.to("far", 1), run_time=.6); self.play(m.to("fan", 1), run_time=2.1, rate_func=linear); p = plate("never to this side", -3.6, -2.55, 40); self.pop(p, t=.2); self.on("e1", "worst"); self.play(m.to("fan", 0), run_time=.4); self.play(m.to("rim", 1), run_time=.7); q = plate("at worst: sideways", -2.2, 2.65, 40); self.pop(q); self.hold(END, p, q, c, i)
