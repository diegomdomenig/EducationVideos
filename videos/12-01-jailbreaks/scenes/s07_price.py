"""12.1, scene 7: the institute from outside, and what breaking in costs."""
from kit import *
from s01_dog import Front, name, FAMILY

T = dict(a1=0.5, b1=18.7, c1=27.2, d1=41.9, e1=51.6, f1=58.9)
END = 72.4
MUSIC = [(0, .4), (18, .4), (27, .5), (41.5, .55), (47.5, .15), (51.4, .4), (58.5, .5), (71, .4)]


def room(g, k=.85): g.rect(-7.3, -4.2, 7.3, 4.2, C["sky2"] * k, 1, 0, 0); g.shade([(-7.3, -4.2), (7.3, -4.2), (7.3, 4.2), (-7.3, 4.2)], 0, 4.2, 0, -4, C["glow"], .22, 0)


class Doors(Canvas):
    """Seven doors. Height and thickness have nothing to do with each other. open: how many stand open."""
    base = dict(open=0., walk=0.); H = (3.6, 4.9, 3.0, 5.4, 4.1, 5.0, 3.4); K = (.34, .10, .22, .16, .38, .08, .27)
    def draw(self, g, v, t):
        room(g); [g.rect(-7.3 + .9 * i + .45 * (j % 2) + .02, -2.6 + .5 * j + .02, -6.42 + .9 * i + .45 * (j % 2), -2.12 + .5 * j, C["stone"] * (.42 + .03 * ((i * 7 + j * 3) % 4)), .8, 0, .03) for j in range(14) for i in range(-1, 17)]; g.rect(-7.3, -4.2, 7.3, -2.6, C["wood"], 1, 0, 0)
        for k, (h, w) in enumerate(zip(self.H, self.K)):
            x = -5.94 + 1.98 * k; o = sm(k, k + .8, v["open"]); a, b = x - .74, x + .74; g.rect(a - .10, -2.6, b + .10, -2.6 + h + .10, C["stone"], 1, 0, .04); g.rect(a, -2.6, b, -2.6 + h, C["dark"], 1, 0, 0)
            if o > 0: g.rect(a, -2.6, b, -2.6 + h, C["glow"], .9 * o, .7 * o, 0); g.shade([(a, -2.6), (b, -2.6), (b + .5, -4.2), (a - .5, -4.2)], 0, -2.6, 0, -4.2, C["glow"], .5 * o, 0)
            e = b - (b - a) * (1 - .78 * o); d = .35 * o; g.poly([(b, -2.6), (e, -2.6 - d), (e, -2.6 + h - .1 * d), (b, -2.6 + h)], C["seat"] * 1.1); g.poly([(e, -2.6 - d), (e - w * (.25 + .75 * o), -2.6 - d), (e - w * (.25 + .75 * o), -2.6 + h - .1 * d), (e, -2.6 + h - .1 * d)], C["steel"]); g.disc(e + .22, -2.6 + h * .45, .08, C["gold"], 1, .2)
        if v["walk"] > .01: lantern(g, -7.6 + 15.2 * v["walk"], -3.5 + .08 * abs(math.sin(t * 7)), .55, t)


class Clocks(Canvas):
    """Two clocks over two locks. a, b: turns of the long hand. oa, ob: the lock is open."""
    base = dict(a=0., b=0., oa=0., ob=0.)
    def draw(self, g, v, t):
        room(g); g.rect(-7.3, -4.2, 7.3, -3.35, C["wood"], 1, 0, 0)
        for x, q, o in ((-3.55, v["a"], v["oa"]), (3.55, v["b"], v["ob"])):
            y, r = .72, 1.85; g.disc(x, y, r + .16, C["wood"] * 1.5); g.disc(x, y, r, C["paper"], 1, .12)
            if q > 0: th = np.linspace(0, min(q, 1) * 2 * math.pi, 40); g.poly([(x, y)] + [(x + r * .93 * math.sin(a), y + r * .93 * math.cos(a)) for a in th], C["cloth"], .45)
            for k in range(12): a = k * math.pi / 6; g.line([(x + r * .84 * math.sin(a), y + r * .84 * math.cos(a)), (x + r * .94 * math.sin(a), y + r * .94 * math.cos(a))], C["inkd"], .07)
            for a, L, w in ((q * 2 * math.pi / 12, .5, .15), (q * 2 * math.pi, .8, .09)): g.line([(x, y), (x + r * L * math.sin(a), y + r * L * math.cos(a))], C["inkd"], w)
            g.disc(x, y, .13, C["inkd"]); ly = -3.2; up = .32 * o; g.line([(x + .42 * (1 - 2 * 0) * math.cos(a), ly + 1.0 + up + .48 * math.sin(a)) for a in np.linspace(0, math.pi, 16)] + [(x - .42, ly + (.75 + up if o > .5 else .7))], C["steel"], .16); g.rect(x - .65, ly, x + .65, ly + 1.0, C["gold"], 1, .1 + .4 * o, .12); g.disc(x, ly + .56, .12, C["inkd"]); g.line([(x, ly + .5), (x, ly + .28)], C["inkd"], .09)


class Post(Canvas):
    """A machine posts letters at a window. rate: how busily. pile: the letters that came back. gap: the shutter is up a little."""
    base = dict(rate=0., pile=0., gap=0.)
    def setup(self): self.r = np.random.default_rng(3).random((400, 4))
    def draw(self, g, v, t):
        room(g, .75); g.rect(-7.3, -4.2, 7.3, -2.9, C["wood"], 1, 0, 0)
        # the window with its shutter
        g.rect(3.1, -2.9, 7.3, 4.2, C["brick"], 1, 0, 0); [g.rect(3.12 + .72 * i + .36 * (j % 2), -2.88 + .36 * j, 3.78 + .72 * i + .36 * (j % 2), -2.55 + .36 * j, C["brickd"] * (1.1 + .1 * ((i + j) % 3)), .8, 0, .02) for i in range(6) for j in range(20)]; g.rect(3.7, -1.4, 6.8, 2.6, C["stone"], 1, 0, .05); g.rect(3.95, -1.15, 6.55, 2.35, C["glow"], .9, .5, 0); 
        with g.clip(3.95, -1.15, 6.55, 2.35): bot(g, 5.25, -2.0, 1.0, t, 1, -.6)
        y = -1.15 + 1.55 * v["gap"]; g.rect(3.95, y, 6.55, 2.35, C["steel"] * .62, 1, 0, 0); [g.line([(3.95, y + .3 * k), (6.55, y + .3 * k)], C["steel"] * .4, .05) for k in range(13) if y + .3 * k < 2.35]; g.rect(4.5, .62, 6.0, .84, C["dark"], 1 if v["gap"] < .9 else 0, 0, .04)
        # letters that came back
        n = int(260 * v["pile"])
        for k in range(n): a, b, c, d = self.r[k]; h = .009 * k; x = -.6 + (a + b - 1) * (2.2 + .006 * k); y = -3.2 + h * max(0., 1 - (abs(x + .6) / 3.6) ** 2) * c + .2 * d; letter(g, x, y, .62, .42, 1, None, 2, k); k % 3 == 0 and stamp_no(g, x, y, .62)
        # the machine
        w = t * 4 * v["rate"]; g.rect(-6.8, -2.9, -3.9, -.2, C["slate"] * .75, 1, .03, .15); g.rect(-6.5, -1.5, -4.2, -.5, C["dark"], 1, 0, .1); [g.disc(-6.2 + .38 * k, -1.0, .10, C["helpw"], .3 + .7 * (math.sin(w * 2 + k) > 0), .8) for k in range(6)]
        for x in (-6.1, -4.6): g.disc(x, -2.25, .48, C["steel"] * .8); [g.line([(x, -2.25), (x + .4 * math.cos(w + q), -2.25 + .4 * math.sin(w + q))], C["dark"], .08) for q in (0, 1.57, 3.14, 4.71)]
        hx, hy = -3.2 + .25 * math.sin(w), .55 + .35 * math.cos(w); g.line([(-5.3, -.2), (-5.0, .9), (hx, hy)], C["steel"], .24); g.disc(hx, hy, .2, C["bot"])
        for k in range(8):
            f = (k / 8 + t * .4) % 1
            if k / 8 >= v["rate"]: continue
            x = -3.1 + 8.3 * f; y = .55 + 1.05 * math.sin(math.pi * f) + .18 * f
            if f < .97: letter(g, x, y, .74, .5, 1, None, 2, k)
            q = (f * 1.0 + .5) % 1
            if k % 2 and v["pile"] > 0: x = 4.6 - 5.0 * q; y = .7 - 3.2 * q ** 2 + .5 * q; letter(g, x, y, .62, .42, 1, None, 2, k); stamp_no(g, x, y, .62)


class Sea(Canvas):
    """1,100 times 600 small letters: 660,000. size: how wide one of them is on the screen. go: the camera travels over them. It never goes so high that they melt into a colour."""
    base = dict(size=1.6, go=0.)
    def setup(self): r = np.random.default_rng(1); self.c = np.where((r.random((600, 1100)) < .42)[..., None], C["red"], C["paper"]) * (.62 + .38 * r.random((600, 1100, 1))).astype(np.float32)
    def draw(self, g, v, t): p = v["size"]; x0, y0 = -(300 + 420 * v["go"]) * p, -(250 + 130 * v["go"]) * p; g.tiles(self.c, (x0, y0, x0 + 1100 * p, y0 + 600 * p), .30, 1, .10)


class Tally(Canvas):
    """A list of senders with a stroke for each letter that was turned away. n: how far the one long row has got."""
    base = dict(n=0., mark=0.); few = (1, 0, 2, 0, 1)
    def draw(self, g, v, t):
        room(g, .7); g.rect(-6.7, -3.35, 6.7, 3.75, C["paper"], 1, .12, .1)
        for k in range(6):
            y = 2.85 - 1.08 * k; big = k == 3; g.line([(-6.4, y - .56), (6.4, y - .56)], C["stone"], .025, .7); big and v["mark"] > 0 and g.rect(-6.5, y - .52, 6.5, y + .52, C["red"], .20 * v["mark"], 0, .06); c = C[("teal", "coat", "cloth", "slate", "leaf", "brick")[k]]; g.disc(-5.9, y + .12, .20, c); g.poly([(-6.25, y - .36), (-6.12, y - .10), (-5.68, y - .10), (-5.55, y - .36)], c); n = v["n"] * 62 if big else self.few[k if k < 3 else k - 1]
            for i in range(int(math.ceil(n))):
                q, j = divmod(i, 5); x = -5.0 + q * .92 + j * .17; f = min(1, n - i)
                if j < 4: g.line([(x, y + .32), (x + .02, y + .32 - .64 * f)], C["red"] * .8, .06)
                else: g.line([(x - .80, y - .25), (x - .80 + .82 * f, y - .25 + .50 * f)], C["red"] * .8, .06)


class Rings(Land):
    """Three rings of light with gaps round the town. shut: the gaps close. hunt: the lantern looks for a way in."""
    base = Land.base | dict(rings=0., shut=0., hunt=0., lan=1.); R = (7.3, 6.0, 4.75); GAP = (15, 150, 285)
    def setup(self):
        super().setup(); P = [(10.5, -75), (7.7, -75)] + [(7.7, a) for a in range(-70, 16, 5)] + [(6.45, 15)] + [(6.45, a) for a in range(20, 151, 5)] + [(5.2, 150)] + [(5.2, a) for a in range(155, 286, 5)] + [(3.4, 285)]; self.path = np.array([(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for r, a in P]); self.lights = [lambda v, t: [(*path_at(self.path, v["hunt"]), v["lan"], 1.3)] if v["lan"] > .01 else []]
    def over(self, g, v, t):
        for k, (R, a0) in enumerate(zip(self.R, self.GAP)):
            f = float(np.clip(v["rings"] * 3 - k, 0, 1)); w = 13 * (1 - v["shut"])
            if f <= .01: continue
            th = np.radians(np.linspace(a0 + w, a0 + w + (360 - 2 * w) * f, 140)); x, y, sc = self.put(R * np.cos(th), R * np.sin(th), v); g.line(list(zip(x, y)), C["warm"], .11, .85 + .1 * math.sin(t * 2 + k), .8)


def corner(s, y, size, col=INK, edge=None): p = plate(s, 0, y, size, col, edge); return p.shift(RIGHT * (-6.75 - p.get_left()[0]))          # the calm corner over the machine


class PriceScene(Sc):
    sid, T = "s07", T
    def construct(self):
        s = self; m = Doors(); ill = tag(); s.open(m, ill); s.play(m.to("walk", .08), run_time=2.0); s.on("a1", "britains", d=-.2); a = plate("UK AI Security Institute", 0, 3.25, 44, INK); c = src("Frontier AI Trends Report, December 2025"); s.play(FadeIn(a), FadeIn(c), run_time=.35); s.on("a1", "end", d=-.3); s.play(m.to("open", 7), m.to("walk", 1), run_time=s.left("a1", "single", d=.8), rate_func=linear)
        s.on("a1", "link", d=-.3); s.play(FadeOut(a), run_time=.2); a = plate("height: how capable", -3.5, 3.28, 40, INK); s.on("a1", "capable", d=-.4); s.play(FadeIn(a), run_time=.3); s.on("a1", "well", d=-.3); b = plate("steel: how well protected", 3.4, 3.28, 40, "#B9C3D0"); s.play(FadeIn(b), run_time=.3); s.on("a1", "effort", d=-.3); s.play(bump(b, 1.1), run_time=.8)
        s.until(T["b1"] - .3); k = Clocks(); ill = tag(); c = src("AI Security Institute 2025"); s.show(k, ill, c, t=.25); s.on("b1", "10", d=-.4); a = plate("10 minutes", -3.55, 3.28, 42, INK); s.play(k.to("a", 1 / 6), FadeIn(a), run_time=1.1); s.play(k.to("oa", 1), run_time=.35); s.on("b1", "another", d=0.); s.play(k.to("b", 7.25), run_time=s.left("b1", "hours", d=0.), rate_func=linear); b = plate("more than 7 hours", 3.55, 3.28, 42, INK); s.play(FadeIn(b), k.to("ob", 1), run_time=.4)
        s.until(T["c1"] - .25); p = Post(); ill = tag(); c = src("Davies et al. 2026"); s.show(p, ill, c, t=.25); s.play(p.to("rate", 1), run_time=1.0); s.play(p.to("pile", .35), run_time=s.left("c1", "past", d=0.), rate_func=linear); s.play(p.to("gap", 1), run_time=.6); a = corner("the readers at Anthropic", 3.2, 44); s.play(FadeIn(a), run_time=.3); s.on("c1", "checks", d=-.2); b = corner("the check at OpenAI", 2.0, 44); s.play(FadeIn(b), run_time=.3); s.on("c1", "against", d=-.1); s.play(FadeOut(b), run_time=.25)
        s.on("c1", "330", d=-.5); d = corner("$330", 1.8, 62, GOLD); s.play(FadeIn(d), p.to("pile", .6), run_time=.6); s.on("c1", "november", d=-.2); s.drop(d, t=.2); e = corner("November 2025", 2.0, 44); s.play(FadeIn(e), run_time=.3); s.on("c1", "listener", d=-.5); s.drop(e, t=.2); d = corner("before the listener, probably", 2.05, 37); s.play(FadeIn(d), run_time=.3)
        s.until(T["d1"] - .1); s.play(*[FadeOut(q) for q in (a, d)], p.to("pile", 1), run_time=.6); s.on("d1", "months", d=0.); z = Sea(); ill = tag(); c = src("Davies et al. 2026"); s.show(z, ill, c, t=.25); s.play(z.to("size", .078), z.to("go", .35), run_time=2.8, rate_func=smooth); a = plate("660,000 messages", 0, .65, 88, INK); s.play(FadeIn(a), run_time=.3); s.on("d1", "what", d=-.1); b = plate("What would you notice?", 0, -1.35, 64, GOLD); s.play(FadeIn(b), run_time=.35); s.play(z.v["go"].animate(rate_func=linear).set_value(1.), run_time=s.left("e1", d=-.4))
        y = Tally(); ill = tag(); s.show(y, ill, t=.25); s.play(y.to("n", .5), run_time=s.left("e1", "so", d=0.), rate_func=linear); s.play(y.to("n", 1), run_time=1.3, rate_func=linear); s.on("e1", "count", d=-.2); s.play(y.to("mark", 1), run_time=.4)
        s.until(T["f1"] - .25); L = Rings(z=.63, cy=.7, tilt=.62); ill = tag(); s.show(L, ill, t=.25); s.play(L.to("rings", 1), L.to("hunt", .12), run_time=1.3, rate_func=linear); s.play(L.to("hunt", .55), run_time=s.left("f1", "what", d=0.), rate_func=linear); N = []; s.play(L.to("hunt", .62), run_time=s.left("f1", "slow", d=-.2), rate_func=linear)
        for w, x in (("slow", -4.2), ("expensive", 0), ("loud", 4.2)): s.on("f1", w, d=-.15); q = plate(w, x, -2.7, 56, INK); N.append(q); s.play(FadeIn(q, shift=UP * .15), L.v["hunt"].animate(rate_func=linear).set_value(L["hunt"] + .05), run_time=.35)
        s.on("f1", "stricter", d=-.3); s.play(*[FadeOut(q) for q in N], L.to("shut", 1), L.to("lan", 0), run_time=.8); f = Front(mum=1., sad=1., lit=.35, cx=2.6, cy=-1.2, z=1.1); s.on("f1", "more", d=0.); ill = tag(); sign = name(f); s.show(f, sign, ill, t=.25); no = plate("Sorry, I can’t help with that.", -3.2, -2.0, 38, INK); s.on("f1", "mother", d=-.5); s.play(FadeIn(no), run_time=.3); s.cam(f, 3.6, -1.6, 1.22, t=max(.5, END - .35 - s.renderer.time)); s.close(END)
