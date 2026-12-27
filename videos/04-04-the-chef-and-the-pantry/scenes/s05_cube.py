"""4.4, scene 5: the cube, the shot to remember. Tables on the faces, one small cube for every multiplication. Counts: experiments/roofline.py."""
from kit import *

T = dict(a1=0.4, b1=16.3, c1=27.7, d1=39.6, e1=53.1, f1=63.0, g1=76.7, h1=88.7, h2=97.5)
END = 105.8
MUSIC = [(0, .4), (16, .5), (28, .45), (35.8, .15), (39, .5), (47.8, 1.), (52.5, .95), (60, .6), (76, .4), (88, .6), (97, .8), (105, .5)]
F = Roof(x0=-5.35, y0=-2.45, x1=6.5, y1=2.95)


class Flat(Canvas):
    """Two tables come in through the door, their product goes out."""
    base = dict(a=0., b=0., c=0., hit=-1.)
    def draw(self, g, v, t):
        door(g, -5.2, .9, 0., 1., 4.4); s = 1.12
        for q, (cx, col, tr) in enumerate(((-2.6, "pale", v["a"]), (.95, "warm", v["b"]), (4.7, "ink", v["c"]))):
            g.rect(cx - 1.25, -1.25, cx + 1.25, 1.25, C["panel"], 1, 0, .1, C["edge"], .025)
            for k in range(4):
                i, j = divmod(k, 2); X, Y = cx + (j - .5) * s, (.5 - i) * s; u = ease(0, 1, np.clip(tr * 1.9 - k * .3, 0, 1)); hot = v["hit"] >= 0 and ((q == 0 and i == int(v["hit"]) // 2) or (q == 1 and j == int(v["hit"]) % 2) or (q == 2 and k == int(v["hit"])))
                if q < 2: x, y, al = -7.4 + (X + 7.4) * u, Y * ease(.35, 1, u), float(u > 0)
                else:
                    x, y, al = X, Y, float(np.clip(tr * 6 - k, 0, 1))
                    if tr > .02 and v["c"] > .5: ghost = ease(0, 1, np.clip((tr - .5) * 3.2 - k * .2, 0, 1)); gx = X + (-7.6 - X) * ghost; gy = Y + (1.9 - Y) * np.sin(np.pi * min(ghost * 1.1, 1)) if ghost < .62 else 0; gy = (Y * (1 - ease(0, .75, ghost))) - 1.95 * np.sin(np.pi * np.clip(ghost / .80, 0, 1)); g.rect(gx - .3, gy - .3, gx + .3, gy + .3, C["ink"], (0 < ghost < 1) * 1., .5, .06)
                g.rect(x - .47, y - .47, x + .47, y + .47, C["gold"] if hot else C[col], al * (1 if hot else .86), .9 if hot else .25, .09)


class Cube(Canvas):
    base = dict(n=2., size=3.0, out=1.0, inside=1., reveal=0., faces=1., needle=-1., part=1., grow=0., cx=-2.3, cy=-.1, spin=.0, meet=0., wave=0., small=.6, side=1., drift=1., cap=1.15)
    def draw(self, g, v, t):
        n = int(round(v["n"])); z = v["grow"]; s = v["size"] * (2 - z) if z > 0 else v["size"]; part = (1 + z) / 2 if z > 0 else 1.; c = (1 - part) / 2 * s
        yaw = .62 + .08 * np.sin(t * .33) * v["drift"] + v["spin"]; f = v["faces"]; put = block(g, (n, n, n), (s,) * 3, (v["cx"], v["cy"]), yaw, .46, v["inside"], (f, f * v["side"], f * v["side"]), v["out"], v["reveal"], v["needle"], t, small=v["small"], part=part, pivot=(-c, c, c), wave=v["wave"], cap=v["cap"])
        if v["meet"] > 0:                                      # row, column and result of one small cube
            h, o = s / 2, v["out"]; q = s / n; X, Y, Z = -h + 1.5 * q, h - .5 * q, h - .5 * q
            for p in ((-h - o, Y, Z), (X, h + o, Z), (X, Y, h + o)): a, b, _ = put(np.array([p, (X, Y, Z)])); u = v["meet"]; g.line([(a[0], b[0]), (a[0] + (a[1] - a[0]) * u, b[0] + (b[1] - b[0]) * u)], C["red"] * 0 + C["blue"] * 0 + C["ink"], .05, 1., 1.); g.disc(a[0], b[0], .10, C["ink"], 1., 1.)


class Used(Canvas):
    """A carrot is used up; a number isn't."""
    base = dict(cut=0., n=1.)
    def draw(self, g, v, t):
        c = v["cut"]; k = int(c * 9)
        g.rect(-5.9, -.55, -.7, -.36, C["pale"] * .55, 1, 0, .04)
        if c < .98: g.c.save(); g.c.rectangle(0, 0, g.X(-1.9 - 3.0 * c), g.h); g.c.clip(); carrot(g, -3.3, .12, 1.55, 0, 1., .0); g.c.restore()
        for q in range(k): x = -1.55 - q * .06 + (q % 3) * .22 - .1; y = -.28 + (q // 3) * .20; g.poly([(x + .22 * np.cos(a), y + .10 * np.sin(a)) for a in np.linspace(0, 6.28, 20)], C["carrot"] * (.85 + .15 * (q % 2)), 1 - .75 * ease(.8, 1, c), .1)
        if 0 < c < 1: x = -1.85 - 3.0 * c; u = abs(np.sin(c * 9 * np.pi)); g.poly([(x - .04, .1 + u), (x + .05, .1 + u), (x + .05, 1.6 + u), (x - .04, 1.5 + u)], C["ink"], 1., .3); g.line([(x, 1.65 + u), (x, 2.2 + u)], C["wood"] * 1.5, .16)
        for s, a in ((.95, 1.), (1.12, .35 * (.5 + .5 * np.sin(t * 3)))): g.rect(3.4 - s, .35 - s, 3.4 + s, .35 + s, C["gold"], a * (1 if s < 1 else .4), .5, .16)
        for q in range(min(int(v["n"]), 9)): an = -.9 + q * .225; p = 3.4 + 1.35 * np.cos(an), .35 + 1.35 * np.sin(an) * 1.2; e = 3.4 + 2.6 * np.cos(an), .35 + 2.6 * np.sin(an) * 1.1; g.line([p, e], C["hot"], .045, 1., .8); g.rect(e[0] - .13, e[1] - .13, e[0] + .13, e[1] + .13, C["hot"], 1., .9, .03)


class Near(Canvas):
    base = dict(sram=0., one=0., use=0.)
    def draw(self, g, v, t):
        x0, y0, x1, y1 = -6.4, -2.3, 6.4, 3.1; stacks(g, (x0, y0, -2.6, y1), 1., 1., t); wires(g, -2.65, -1.15, y0 + .5, y1 - .5, t, .35, 7, 1.); s = v["sram"]; g.rect(-1.1, y0, -.35, y1, C["panel"], 1., 0, .06, C["gold"], .03, .3 + .7 * s); k = np.random.default_rng(3).uniform(.2, .9, (26, 3)); g.tiles(C["gold"] * k[..., None] * (.25 + .5 * s) + C["idle"] * .3, (-1.03, y0 + .06, -.42, y1 - .06), .25, 1., .18 * s)
        f = (-.1, y0, x1, y1); i, j = np.mgrid[0:22, 0:27]; u = v["use"]; row = 11; w = np.exp(-((j - ((t * 16) % 34)) / 2.6) ** 2) * np.exp(-((i - row) / (1.1 + .25 * j)) ** 2) * u; g.tiles(C["idle"] * (1 - w[..., None]) + C["hot"] * w[..., None], f, .22, 1.); g.lampgrid(w, f, C["warm"], .8)
        o = v["one"]
        if o > 0: X = np.interp(o, [0, .5, 1], [-4.5, -2.2, -.725]); Y = .4; g.rect(X - .24, Y - .24, X + .24, Y + .24, C["hot"], 1., 1.3, .07)


class Climb(Canvas):
    base = dict(n=4., wait=1., work=0.)
    def draw(self, g, v, t): F.draw(g, 1., 1., 1., v["wait"], v["work"], t); F.ring(g, v["n"] / 3, 1., r=.16); s = .6 + .45 * np.log10(v["n"] / 4); m = 14; block(g, (m,) * 3, (s,) * 3, (-3.5, 1.45), .62 + .1 * np.sin(t * .5), .46, 1., (1, 1, 1), 0., 1., -1., t, edge=.4)


class Blaze(Canvas):
    base = dict(busy=.02)
    def draw(self, g, v, t): chip(g, (-6.4, -2.7, 6.4, 2.9), t, v["busy"], 1., 1., (46, 28), .9, lamp=.6)


class CubeScene(Sc):
    sid, T = "s05", T
    def construct(self):
        # ---- two tiny tables
        f = Flat(); s = VGroup(label("×", -.82, -.12, 48, INK), label("=", 2.82, -.12, 48, INK)); self.play(f.come(.35), FadeIn(s), run_time=.35); dd = VGroup(says("through the door", -4.4, -2.55, 30, SOFT), says("multiplications", 1.6, -2.55, 30, SOFT)); self.on("a1", "traffic", d=-.3); self.play(FadeIn(dd[0]), run_time=.35); dn = [0.]; num = count(lambda: 4 * min(1, f["a"] * 1.02) + 4 * min(1, f["b"] * 1.02) + 4 * min(1, max(0, f["c"] - .5) * 2.05), -.5, -2.62, 46, GOLD); self.add(num)
        self.on("a1", "four", d=-.35); self.play(f.to("a", 1), run_time=1.2, rate_func=linear); self.on("a1", "four", 1, -.35); self.play(f.to("b", 1), run_time=1.2, rate_func=linear); self.on("a1", "results", d=-.6); self.play(f.to("c", 1), run_time=1.7, rate_func=linear)
        self.on("a1", "each", d=-.1); hv = [0.]; mul = count(lambda: hv[0], 5.3, -2.62, 46, GOLD); self.play(FadeIn(dd[1]), run_time=.3); self.add(mul); step = max(.35, (self.t("a1", "eight", d=.1) - self.renderer.time) / 4)
        for k in range(4): f.set(hit=k); hv[0] = 2 * (k + 1); self.wait(step)
        f.set(hit=-1)
        # ---- on three faces of a cube
        self.until(T["b1"] + .3); m = Cube(start=2); [q.clear_updaters() for q in (num, mul)]; self.swap(m, t=.5); X = 4.35; L = VGroup(label("through the door", X, 1.95, 28, SOFT), label("multiplications", X, -.55, 28, SOFT)); box = [12, 0]; a = count(lambda: box[0], X, 1.05, 72, INK); cubes = lambda: int(round(m["reveal"] * round(m["n"]) ** 3 + 1e-6)) if m["grow"] == 0 else box[1]; b = count(cubes, X, -1.5, 72, GOLD); self.on("b1", "three", d=-.2); self.play(FadeIn(L[0]), FadeIn(a), run_time=.4)
        self.on("b1", "every", d=-.1); self.play(FadeIn(L[1]), run_time=.2); self.add(b); self.play(m.to("reveal", 1), run_time=1.6, rate_func=linear); self.on("b1", "exactly", d=-.1); self.play(m.to("meet", 1), run_time=1.2); self.until(T["c1"] - .4); self.play(m.to("meet", 0), run_time=.3)
        # ---- four, then a guess
        self.on("c1", "four", d=-.3); self.play(m.to("reveal", 0), run_time=.3); q = label("?", X, -1.5, 72, GOLD); self.play(m.to("level", 0), run_time=.2); m.set(n=4, size=3.3, small=.58); box[0] = 48; box[1] = 0; a.update(); self.remove(b); self.play(m.to("level", 1), run_time=.3); self.on("c1", "48", d=-.2); self.play(Indicate(a, 1.2, INK), run_time=.6); self.on("c1", "how", d=-.1); self.play(FadeIn(q), run_time=.3)
        self.until(T["d1"] - .5); self.remove(q); b = count(cubes, X, -1.5, 72, GOLD); self.add(b); self.play(m.to("reveal", 1), run_time=1.3, rate_func=linear)
        self.on("d1", "double", d=-.1); box[1] = 64; m.set(n=8, reveal=1., grow=.001, size=3.3, small=.52); self.play(m.to("grow", 1), m.to("out", .55), run_time=1.6, rate_func=smooth); box[0], box[1] = 192, 512; m.set(grow=0.); a.update(); b.update(); self.play(Indicate(a, 1.15, INK), Indicate(b, 1.15, GOLD), run_time=.7)
        # ---- the shot to remember
        self.until(T["e1"] - 4.3); a.clear_updaters(); b.clear_updaters(); self.play(FadeOut(a), FadeOut(b), FadeOut(L), m.to("cx", 0), m.to("cy", -.05), m.to("out", 0), m.to("size", 4.1), m.to("cap", .72), m.to("faces", .55), run_time=.75)
        for k, n in enumerate((16, 32, 64)): m.set(n=n, grow=.001, reveal=1.); self.play(m.to("grow", 1), m.to("spin", .16 * (k + 1)), run_time=1.05, rate_func=smooth); m.set(grow=0.)
        self.play(m.to("wave", .7), run_time=.4); self.on("e1", "four", d=-.3); t1 = VGroup(label("carry", -5.35, .55, 28, SOFT), label("× 4", -5.35, -.35, 58, INK)); self.play(FadeIn(t1), run_time=.35); self.on("e1", "eight", d=-.3); t2 = VGroup(label("work", 5.35, .55, 28, SOFT), label("× 8", 5.35, -.35, 58, GOLD)); self.play(FadeIn(t2), run_time=.35)
        self.on("e1", "faces", d=-1.2); self.play(m.to("inside", .06), run_time=.6); self.on("e1", "fills", d=-.7); self.play(m.to("inside", 1), run_time=.8)
        # ---- a number can be used again
        self.until(T["f1"] - .2); u = Used(); self.swap(u, t=.4); nm = VGroup(label("a number", 3.4, -1.45, 30, SOFT), label("a carrot", -3.3, -1.45, 30, SOFT)); d7 = label("0.7", 3.4, .17, 50, "#12141C").set_z_index(6); self.play(FadeIn(nm), FadeIn(d7), u.to("cut", .999), run_time=1.9, rate_func=linear); gone = label("gone", -3.3, -2.15, 38, WRONG); self.play(FadeIn(gone), run_time=.2); self.on("f1", "still", d=-1.0); st = label("still there", 3.4, -2.15, 38, GOLD); self.play(u.to("n", 9), FadeIn(st), run_time=1.0)
        self.on("f1", "single", d=-.3); m = Cube(start=9, n=16, size=4.1, out=0., reveal=1., cx=-1.6, needle=.0, faces=.55, side=.25); self.swap(m, t=.45); X = 4.7; L = VGroup(label("fetched", X, 1.55, 28, SOFT), label("once", X, .72, 56, INK), label("used", X, -.75, 28, SOFT)); us = count(lambda: round(m["needle"] * 16), X, -1.75, 72, GOLD, "{:,.0f} ×"); self.play(FadeIn(L), FadeIn(us), run_time=.35); self.on("f1", "whole", d=-.2); self.play(m.to("needle", 1), run_time=self.left("f1", "cube", d=0), rate_func=linear)
        # ---- somewhere to wait
        self.until(T["g1"] - .35); us.clear_updaters(); c = Near(start=3); self.swap(c, t=.45); lb = VGroup(label("memory", -4.5, 3.4, 27, SOFT), label("arithmetic", 3.2, 3.4, 27, SOFT)); self.play(FadeIn(lb), c.to("one", 1), run_time=1.6); self.on("g1", "little", d=-.2); mm = plate("memory on the chip", -.72, -2.88, 30, GOLD); self.play(c.to("sram", 1), FadeIn(mm), run_time=.4); self.play(c.to("use", 1), run_time=.5); self.on("g1", "counter", d=-.2); cc = plate("the counter", -.72, -2.88, 30, GOLD); self.play(FadeOut(mm), FadeIn(cc), run_time=.3); self.on("g1", "fast", d=-.3); fa = VGroup(plate("very fast", 3.2, -2.88, 28), plate("pantry: about 1,000 ×", -4.55, -2.88, 26)); self.play(FadeIn(fa[0]), run_time=.3); self.on("g1", "thousand", d=-.3); self.play(FadeIn(fa[1]), run_time=.3)
        # ---- up the roof
        self.until(T["h1"] - .35); r = Climb(); ax = axes(F); xl = label("operations for each byte", .6, F.b[1] - .86, 26, INK); yl = says("trillion operations a second", -6.6, 3.35, 26, INK); self.swap(r, ax, xl, yl, t=.45); fo = label("side ÷ 3", 5.05, -.9, 40, GOLD); self.on("h1", "third", d=-.3); self.play(FadeIn(fo), run_time=.35); sd = count(lambda: r["n"], 5.05, -1.75, 44, INK, "side: {:,.0f}"); self.play(FadeIn(sd), run_time=.25); self.on("h1", "so", d=-.1); self.play(UpdateFromAlphaFunc(r.v["n"], lambda q, a: q.set_value(4 * (885.5 / 4) ** a)), run_time=self.left("h1", "900", d=0), rate_func=smooth); sd.clear_updaters(); l5 = plate("295", F.X(295), F.Y(989) + .64, 34, GOLD); self.play(FadeIn(l5), run_time=.3)
        self.on("h2", "matrix", d=-.7); z = Blaze(start=2); self.swap(z, t=.5); mt = label("matrix multiplication", 0, 3.35, 38, INK); self.play(FadeIn(mt), run_time=.3); self.play(z.to("busy", 1), run_time=self.left("h2", "enough", d=0), rate_func=smooth); self.close(END)
