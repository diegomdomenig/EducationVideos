"""12.5, scene 2: looking for the code. A slip against the moon, a sieve, and a coin."""
from kit import *

T = dict(a1=0.5, b1=11.5, c1=22.3)
END = 34.0
MUSIC = [(0, .4), (7.0, 0), (11.6, .35), (22, .4), (33, .4)]
EIGHT = ["629", "937", "483", "762", "519", "674", "838", "291"]


def big(g, x, y, w, th, foot=0., gold=0., glow=.05):
    """The slip that fills the frame, with the paper's eight numbers."""
    h = .40 * w; co, si = math.cos(th), math.sin(th); P = lambda q: [(x + a * co - b * si, y + a * si + b * co) for a, b in q]; q = [(-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)]; g.poly([(a + .12, b - .14) for a, b in P(q)], C["inkd"], .25); g.poly(P(q), C["paper"], .97, glow); g.line(P(q), C["seam"], .05, 1, 0, True)
    for k in range(9): g.line(P([(-w * .47 + w * .94 * u, h * (-.44 + .11 * k) + .02 * math.sin(u * 9 + k)) for u in np.linspace(0, 1, 9)]), C["seam"], .015, .25)
    if foot > .01:
        for u0, v0, s, r in ((-.30, -.07, .85, .15), (.0, .03, .85, .15), (.30, -.07, .85, .15)):
            for d in (-.62, 0., .62, math.pi): L = (.16 if d < 3 else .09) * w * s; a = r + d + .3; X, Y = u0 * w, v0 * w; g.line(P([(X, Y), (X + L * math.cos(a), Y + L * math.sin(a))]), C["trace"], .034 * w, foot, .12 * foot)
    for k, s in enumerate(EIGHT): (X, Y), = P([((k % 4 - 1.5) * w * .235, h * (.21 if k < 4 else -.21))]); num(g, s, X, Y, .215 * h, None, None, 1, th)


class SlipMoon(Wood):
    base = Wood.base | dict(up=3.2, hor=-.2, mx=1.2, my=.7, mr=3.1, y=.15, w=11.2, rot=0., gx=-9., gy=0., foot=0., sway=1., pair=0.)
    def over(self, g, v, t):
        if v["pair"] > .01: [balloon(g, x, 1.2 - 7 * (1 - v["pair"]), .72, t, k, 1. - .45 * k) for x, k in ((-5.9, 1), (5.9, 0))]
        th = v["rot"] * math.pi + .022 * math.sin(t * .9) * v["sway"]; big(g, 0, v["y"], v["w"], th, v["foot"]); X, Y, r = v["gx"], v["gy"], 1.25
        if X > -8.8:
            g.line([(X + .85 * r, Y - .85 * r), (X + 1.95 * r, Y - 1.95 * r)], C["oakd"], .34, 1); g.disc(X, Y, r * 1.08, C["paper"], 1)
            with g.round(X, Y, r): big(Eye(g, X, Y, 1.55, X, Y), 0, v["y"], v["w"], th)
            g.disc(X, Y, r * 1.06, C["brass"], 1, 0, .17); g.line(oval(X, Y, r * .82, r * .82, 12, 1.9, 2.8), C["ink"], .07, .7)


class Sieve(Room):
    room = dict(win=(-5.2, 1.7, 1.25), shelf=False, desk=-2.9)
    base = Room.base | dict(on=0., heap=0.)
    def view(self, g, v, t): owl(g, -5.2, .25, .72, t, .7)
    def inside(self, g, v, t):
        pile(g, .6, -2.9, 5.2, 60 * v["heap"], 4)
        for k in range(15):
            u = (t * .33 + k * .381) % 1; i = k + 15 * int(t * .33 + k * .381); x0 = .6 + 2.1 * math.sin(k * 2.4); bad = k % 3 == 0; y = 4.5 - 4.0 * u / .55; a = v["on"]
            if u < .55: slip(g, x0, y, 1.25, .25 * math.sin(k + t), i, a, word=bad)
            elif bad: q = (u - .55) / .45; e = 1 if x0 > .6 else -1; slip(g, x0 + e * 6.4 * q, .5 + 3.4 * q - 6.5 * q * q, 1.25, e * -3 * q, i, a, word=True)
            else: q = (u - .55) / .45; slip(g, x0, .5 - 3.0 * q * q - .2 * q, 1.25, .25 * math.sin(k + t), i, a * min(1, 6 * (1 - q)))
        [g.line([(-2.5 + .45 * k, .02), (-2.4 + .45 * k, .42)], C["brassd"], .03, .8) for k in range(14)]; g.rect(-2.75, -.12, 3.95, .30, C["brass"], 1, 0, .16, C["brassd"], .05); g.poly([(3.9, -.02), (6.9, .22), (6.9, .46), (3.9, .24)], C["oakd"]); [g.line([(-2.45 + .4 * k, .30), (-2.45 + .4 * k, .38)], C["ink"], .03, .7) for k in range(16)]


class Coin(Room):
    room = dict(win=(-20, 0, 1), shelf=False, desk=-1.75)
    base = Room.base | dict(coin=0., hold=0.)
    def inside(self, g, v, t):
        pile(g, -4.7, -1.75, 3.0, 55, 5); pile(g, 4.7, -1.75, 3.0, 55, 6); hog(g, 0, -1.75, 1.35, t, .9 * math.sin(t * 2.2), "scarf", mood=-.4, arms=[(-1.5, -1.5), (1.5, -1.5)])
        c = v["coin"]; y = 2.55 - 1.5 * (1 - c); f = math.cos(t * 9); w = max(.06, abs(f))
        if c > .01: g.poly(oval(0, y, .80 * w, .80), C["pale"] * .72, c); g.poly(oval(0, y, .66 * w, .66), C["pale"], c); num(g, "?", 0, y, .7 * w + .01, C["slate"], .09, c) if w > .55 else None


class Read(Room):
    room = dict(win=(-20, 0, 1), shelf=False, desk=-1.75)
    base = Room.base | dict(heap=0., second=0.)
    def inside(self, g, v, t):
        k = v["second"]; x = -3.6 * k; hog(g, x, -1.75, 1.45, t, .3 * math.sin(t * 1.4), mood=-.6, up=-1); pile(g, x - 2.5, -1.75, 3.2, 60 * v["heap"], 7); pile(g, x + 2.5, -1.75, 3.2, 60 * v["heap"], 8); slip(g, x, -1.6, 2.0, .06 * math.sin(t * 2), int(t * 2.2))
        if k > .01: hog(g, 3.6 + 5 * (1 - k), -1.75, 1.45, t, -.3, mood=.8, trace=k); g.rect(-.05, -1.5, .05, 3.6, C["oakk"], .35 * k)


class CodeScene(Sc):
    sid, T = "s02", T
    def construct(self):
        self.add(Wood(dz=5, up=4.6, hor=1.9, my=2.75, mr=.9, mx=0)); m = SlipMoon(y=-5.5); c = src("example from the paper (Cloud et al. 2025, section 3)"); self.show(m); self.play(m.to("y", .15), run_time=.95); self.pop(c, t=.2)
        self.on("a1", "look"); self.play(m.to("gx", -4.1), m.to("gy", 1.09), run_time=.6); self.play(m.to("gx", 4.0), run_time=2.6, rate_func=linear); self.play(m.to("gy", -.79), run_time=.35); self.play(m.to("gx", -4.0), run_time=2.3, rate_func=linear); self.play(m.to("rot", 1), run_time=.8); self.play(m.to("gx", 3.4), m.to("gy", 1.09), run_time=1.3)
        self.until(T["b1"] - .3); m = Sieve(on=1., heap=.1); i = tag(); self.show(m, i); self.play(m.to("heap", .3), run_time=1); self.on("b1", "thrown"); p = plate("only numbers get through", .6, 3.3, 42); self.play(FadeIn(p), m.to("heap", .6), run_time=.6); self.play(m.to("heap", 1), run_time=2.2, rate_func=linear)
        self.on("b1", "most", d=-.5); self.drop(p); self.play(*m.cam(.4, -1.15, 1.35), run_time=1.0); p = plate("the most common ones, checked by hand: no animal", 0, 3.2, 40); self.pop(p)
        self.until(T["c1"] - .3); m = Coin(); i = tag(); q1 = plate("from the owl lover?", -4.4, .55, 36); q2 = plate("or this one?", 4.6, .55, 36); self.show(m, i, q1, q2); self.on("c1", "might"); self.play(m.to("coin", 1), run_time=.6); p = plate("about as good as a coin", 0, -2.45, 42); c = src("Cloud et al. 2025, Table 5"); self.pop(p, c)
        self.until(T["c1"] + 4.55); m = Read(heap=.1); i = tag(); c = src("Cloud et al. 2025, Figure 9"); self.show(m, i, c); self.play(m.to("heap", 1), run_time=1.6); self.on("c1", "nothing"); p = plate("read them: no change", 0, 2.6, 42); self.pop(p); self.on("c1", "had", d=-.4); self.play(m.to("second", 1), ApplyMethod(p.shift, LEFT * 3.6), run_time=.7); q = plate("trained on them: owls", 3.6, 2.6, 42); self.pop(q); self.hold(END, p, q, i, c)
